#!/usr/bin/env python3
"""
build.py - turn Aquaponics_NPV_Model.xlsx into the JavaScript engine of the investment dashboard.

The Excel workbook stays the single source of the model. This script reads its formulas, translates them to
JavaScript and writes content/optimizer-model.js, which content/optimizer.htm loads. Nothing is rewritten by hand,
so after editing the workbook (and saving it in Excel, so the stored values are current) run:

    python scripts/optimizer-model/build.py "C:/path/to/S1_Aquaponics_NPV_Model.xlsx"   (needs openpyxl and numpy)
    node   scripts/optimizer-model/verify.mjs

verify.mjs recalculates the base case in JavaScript and compares every formula cell, and the Monte Carlo NPVs,
with the values Excel stored in the workbook.

What is translated: the sheets in CORE, plus the definitions of the uncertain inputs in Risk_Analysis. Reference
sheets (price series, parameter sources) are read as fixed values. The Monte Carlo data table itself is not
translated: the dashboard redraws the same random numbers (same seeds) and recalculates the model once per run.
"""
import argparse, datetime, json, os, random, re, sys
import openpyxl
from openpyxl.formula import Tokenizer
from openpyxl.utils import get_column_letter, column_index_from_string
from openpyxl.worksheet.formula import ArrayFormula, DataTableFormula

HERE = os.path.dirname(os.path.abspath(__file__))
CORE = ['Framework', 'Revenues', 'Costs', 'Investment', 'Funding', 'Energy', 'System_Parameters', 'Location_Data']
RISK = 'Risk_Analysis'
RISK_ROWS = list(range(7, 22)) + [33, 34]   # the uncertain inputs
RISK_COLS = (1, 11)            # A:K name, what, distribution, min, mode, max, SD, source, uniform, multiplier, in MC
PRICE_DEV = (38, 47, 3, 4)     # C38:D47 yearly crop and fish price deviations (PRICE_DEV_CROP / PRICE_DEV_FISH)
MC_RUN_CELL = (RISK, 4, 3)     # C4, MC_RUN: 0 in the base case, the run number inside the data table
U_ROWS = (3, 5002)             # stored uniform numbers of the 5,000 runs ...
U_COLS = (21, 57)              # ... in U:BE (U:AI 15 inputs, AJ MC_NUTR, AK:AT crop prices yr 1-10, AU:BD fish, BE rent)
CUR_ROW = 2                    # row 2 of U:BE (empty in the workbook) holds the uniform numbers of the current run
MC_NPV = (3, 14)               # N3:N5002, NPV of each run (data table)
SEED_MAIN, SEED_ADDED, SEED_MARGIN, N_MAIN = 20261106, 20261108, 20261109, 13   # random.Random, as in release/aquaponics_mc.py
SEED_NUMPY, N_NUMPY, SEED_RENT = 20261113, 21, 20261117   # numpy default_rng (MC_NUTR + 20 yearly prices), random.Random


class BuildError(Exception):
    pass


# ---------------------------------------------------------------------------------------------- references
REF = re.compile(r"^(?:(?:'((?:[^']|'')+)'|([A-Za-z0-9_.]+))!)?\$?([A-Z]{1,3})\$?(\d+)(?::\$?([A-Z]{1,3})\$?(\d+))?$")
COLREF = re.compile(r"^(?:(?:'((?:[^']|'')+)'|([A-Za-z0-9_.]+))!)?\$?([A-Z]{1,3}):\$?([A-Z]{1,3})$")


def a1(r, c):
    return f'{get_column_letter(c)}{r}'


class Book:
    def __init__(self, path):
        self.wb = openpyxl.load_workbook(path)
        self.wv = openpyxl.load_workbook(path, data_only=True)
        self.names = {}
        for k, d in self.wb.defined_names.items():
            self.names[k.upper()] = d.attr_text
        for ws in self.wb:                                   # sheet-level names
            for k, d in getattr(ws, 'defined_names', {}).items():
                self.names.setdefault(k.upper(), d.attr_text)

    def formula(self, sheet, r, c):
        """Formula text of a cell (without '='), or None for a constant."""
        v = self.wb[sheet].cell(r, c).value
        if isinstance(v, ArrayFormula):
            return v.text.lstrip('='), True
        if isinstance(v, DataTableFormula):
            return None, False
        if isinstance(v, str) and v.startswith('=') and len(v) > 1:
            return v[1:], False
        return None, False

    def cached(self, sheet, r, c):
        v = self.wv[sheet].cell(r, c).value
        if isinstance(v, datetime.datetime):
            v = (v - datetime.datetime(1899, 12, 30)).total_seconds() / 86400
        elif isinstance(v, datetime.date):
            v = (v - datetime.date(1899, 12, 30)).days
        elif isinstance(v, datetime.time):
            v = (v.hour * 3600 + v.minute * 60 + v.second) / 86400
        return v

    def parse_ref(self, text, sheet):
        """-> ('cell', sheet, r, c) | ('range', sheet, r1, c1, r2, c2) | None"""
        m = REF.match(text)
        if m:
            sh = (m.group(1) or m.group(2) or sheet).replace("''", "'")
            c1, r1 = column_index_from_string(m.group(3)), int(m.group(4))
            if m.group(5):
                c2, r2 = column_index_from_string(m.group(5)), int(m.group(6))
                r1, r2, c1, c2 = min(r1, r2), max(r1, r2), min(c1, c2), max(c1, c2)
                if (r1, c1) != (r2, c2):
                    return ('range', sh, r1, c1, r2, c2)
            return ('cell', sh, r1, c1)
        m = COLREF.match(text)
        if m:
            sh = (m.group(1) or m.group(2) or sheet).replace("''", "'")
            c1, c2 = column_index_from_string(m.group(3)), column_index_from_string(m.group(4))
            return ('range', sh, 1, min(c1, c2), self.wb[sh].max_row, max(c1, c2))
        return None


# ---------------------------------------------------------------------------------------------- parser
class Parser:
    """Excel formula -> syntax tree. Precedence: comparison < & < + - < * / < ^ < unary minus < %."""

    def __init__(self, book, sheet, text):
        self.book, self.sheet = book, sheet
        tok = Tokenizer('=' + text)
        self.t = [x for x in tok.items if x.type != 'WHITE-SPACE']
        self.i = 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def take(self):
        x = self.t[self.i]
        self.i += 1
        return x

    def parse(self):
        n = self.cmp()
        if self.peek() is not None:
            raise BuildError(f'unexpected token {self.peek().value!r}')
        return n

    def binary(self, sub, ops):
        n = sub()
        while self.peek() is not None and self.peek().type == 'OPERATOR-INFIX' and self.peek().value in ops:
            op = self.take().value
            n = ('bin', op, n, sub())
        return n

    def cmp(self):
        return self.binary(self.concat, ('=', '<>', '<', '>', '<=', '>='))

    def concat(self):
        return self.binary(self.addsub, ('&',))

    def addsub(self):
        return self.binary(self.muldiv, ('+', '-'))

    def muldiv(self):
        return self.binary(self.power, ('*', '/'))

    def power(self):
        return self.binary(self.unary, ('^',))

    def unary(self):
        p = self.peek()
        if p is not None and p.type == 'OPERATOR-PREFIX':
            self.take()
            n = self.unary()
            return ('neg', n) if p.value == '-' else n
        n = self.primary()
        while self.peek() is not None and self.peek().type == 'OPERATOR-POSTFIX':
            self.take()
            n = ('pct', n)
        return n

    def primary(self):
        x = self.take()
        if x.type == 'OPERAND':
            if x.subtype == 'NUMBER':
                return ('num', float(x.value))
            if x.subtype == 'TEXT':
                return ('str', x.value[1:-1].replace('""', '"'))
            if x.subtype == 'LOGICAL':
                return ('bool', x.value.upper() == 'TRUE')
            if x.subtype == 'ERROR':
                return ('err', x.value)
            return self.operand(x.value)
        if x.type == 'PAREN' and x.subtype == 'OPEN':
            n = self.cmp()
            self.take()
            return n
        if x.type == 'FUNC' and x.subtype == 'OPEN':
            name = x.value[:-1].upper().replace('_XLFN.', '').replace('_XLWS.', '').replace('.', '_')
            args = []
            if self.peek().type == 'FUNC' and self.peek().subtype == 'CLOSE':
                self.take()
                return ('func', name, args)
            while True:
                p = self.peek()
                if p.type == 'SEP' or (p.type == 'FUNC' and p.subtype == 'CLOSE'):
                    args.append(('missing',))
                else:
                    args.append(self.cmp())
                p = self.take()
                if p.type == 'FUNC' and p.subtype == 'CLOSE':
                    return ('func', name, args)
        if x.type == 'ARRAY' and x.subtype == 'OPEN':
            rows, row = [], []
            while True:
                p = self.take()
                if p.type == 'ARRAY' and p.subtype == 'CLOSE':
                    rows.append(row)
                    return ('arr', rows)
                if p.type == 'SEP':
                    if p.subtype == 'ROW':
                        rows.append(row)
                        row = []
                    continue
                self.i -= 1
                row.append(self.cmp())
        raise BuildError(f'cannot parse token {x.value!r} ({x.type})')

    def operand(self, text, depth=0):
        ref = self.book.parse_ref(text, self.sheet)
        if ref:
            return ref
        target = self.book.names.get(text.upper())
        if target is None or depth > 3:
            raise BuildError(f'unknown name {text!r}')
        target = target.lstrip('=')
        ref = self.book.parse_ref(target, self.sheet)
        if ref:
            return ref
        try:
            return ('num', float(target))
        except ValueError:
            pass
        if target.upper() in self.book.names:
            return self.operand(target, depth + 1)
        return Parser(self.book, self.sheet, target).parse()        # a name defined by a formula


def walk(n):
    yield n
    if n[0] in ('bin',):
        yield from walk(n[2])
        yield from walk(n[3])
    elif n[0] in ('neg', 'pct'):
        yield from walk(n[1])
    elif n[0] == 'func':
        for a in n[2]:
            yield from walk(a)
    elif n[0] == 'arr':
        for row in n[1]:
            for a in row:
                yield from walk(a)


def current_run(n):
    """INDEX(Risk_Analysis!U3:BE5002, MC_RUN, k) -> the cell of row CUR_ROW that holds run MC_RUN's number, so the
    5,000-row table is not part of the engine: the dashboard puts the numbers of each run there."""
    t = n[0]
    if t == 'func':
        name, args = n[1], n[2]
        if (name == 'INDEX' and args and args[0][0] == 'range' and args[0][1] == RISK
                and (args[0][2], args[0][4]) == U_ROWS and args[0][3] >= U_COLS[0] and args[0][5] <= U_COLS[1]):
            if args[1] != ('cell',) + MC_RUN_CELL:
                raise BuildError('INDEX into the stored random numbers with a row other than MC_RUN')
            k = 1
            if len(args) > 2:
                if args[2][0] != 'num':
                    raise BuildError('INDEX into the stored random numbers with a computed column')
                k = int(args[2][1])
            col = args[0][3] + k - 1
            if col > args[0][5]:
                raise BuildError('INDEX column outside the stored random numbers')
            return ('cell', RISK, CUR_ROW, col)
        return ('func', name, [current_run(a) for a in args])
    if t == 'bin':
        return ('bin', n[1], current_run(n[2]), current_run(n[3]))
    if t in ('neg', 'pct'):
        return (t, current_run(n[1]))
    if t == 'arr':
        return ('arr', [[current_run(a) for a in row] for row in n[1]])
    return n


# ---------------------------------------------------------------------------------------------- model
class Model:
    def __init__(self, book):
        self.b = book
        self.slot = {}            # (sheet, r, c) -> index in the value array
        self.cells = [None]       # index -> (sheet, r, c); slot 0 is the shared empty cell
        self.ast = {}             # (sheet, r, c) -> syntax tree, for formula cells
        self.is_array = {}        # formula entered as array formula
        self.const = {}           # (sheet, r, c) -> value, for constants
        self.ranges = {}          # (sheet, r1, c1, r2, c2) -> index in the range table
        self.range_list = []

    def live(self, key):
        """Is this cell recalculated (True) or read as a stored value (False)?"""
        sheet, r, c = key
        if sheet in CORE:
            return True
        if sheet == RISK:
            return ((r in RISK_ROWS and RISK_COLS[0] <= c <= RISK_COLS[1])
                    or (PRICE_DEV[0] <= r <= PRICE_DEV[1] and PRICE_DEV[2] <= c <= PRICE_DEV[3]))
        return False

    def add(self, key):
        """Register a cell and, if it is a live formula, everything it depends on."""
        stack = [key]
        while stack:
            k = stack.pop()
            if k in self.slot:
                continue
            sheet, r, c = k
            ftext, arr = self.b.formula(sheet, r, c) if self.live(k) else (None, False)
            if ftext is None:
                v = self.b.cached(sheet, r, c)
                if sheet == RISK and r == CUR_ROW and U_COLS[0] <= c <= U_COLS[1]:
                    v = 0.5                       # uniform number of the current run (an input of the engine)
                if isinstance(v, str) and v.startswith('#'):
                    v = {'e': v}
                if v is None and not (sheet in CORE or sheet == RISK):
                    self.slot[k] = 0          # empty cell of a reference sheet: shared empty slot
                    continue
                self.slot[k] = len(self.cells)
                self.cells.append(k)
                self.const[k] = v
                continue
            try:
                tree = current_run(Parser(self.b, sheet, ftext).parse())
            except BuildError as e:
                raise BuildError(f'{sheet}!{a1(r, c)}: {e}\n    ={ftext}')
            self.slot[k] = len(self.cells)
            self.cells.append(k)
            self.ast[k] = tree
            self.is_array[k] = arr
            for n in walk(tree):
                if n[0] == 'cell':
                    stack.append((n[1], n[2], n[3]))
                elif n[0] == 'range':
                    _, sh, r1, c1, r2, c2 = n
                    if (sh, r1, c1, r2, c2) not in self.ranges:
                        self.ranges[(sh, r1, c1, r2, c2)] = len(self.range_list)
                        self.range_list.append((sh, r1, c1, r2, c2))
                        for rr in range(r1, r2 + 1):
                            for cc in range(c1, c2 + 1):
                                stack.append((sh, rr, cc))

    def deps(self, key):
        out = set()
        for n in walk(self.ast[key]):
            if n[0] == 'cell':
                out.add((n[1], n[2], n[3]))
            elif n[0] == 'range':
                _, sh, r1, c1, r2, c2 = n
                for rr in range(r1, r2 + 1):
                    for cc in range(c1, c2 + 1):
                        out.add((sh, rr, cc))
        return out

    def order(self):
        """Formula cells in calculation order."""
        deps = {k: [d for d in self.deps(k) if d in self.ast] for k in self.ast}
        state, out = {}, []
        for root in self.ast:
            if root in state:
                continue
            stack = [(root, iter(deps[root]))]
            state[root] = 1
            while stack:
                k, it = stack[-1]
                for d in it:
                    if d not in state:
                        state[d] = 1
                        stack.append((d, iter(deps[d])))
                        break
                    if state[d] == 1:
                        raise BuildError(f'circular reference through {d[0]}!{a1(d[1], d[2])} and {k[0]}!{a1(k[1], k[2])}')
                else:
                    state[k] = 2
                    out.append(k)
                    stack.pop()
        return out, deps


# ---------------------------------------------------------------------------------------------- code generation
BINOP = {'+': 'add', '-': 'sub', '*': 'mul', '/': 'div', '^': 'pow', '&': 'cat',
         '=': 'eq', '<>': 'ne', '<': 'lt', '>': 'gt', '<=': 'le', '>=': 'ge'}
SCALAR1 = {'ABS', 'SQRT', 'EXP', 'LN', 'LOG10', 'INT', 'SIN', 'COS', 'TAN', 'ACOS', 'ASIN', 'ATAN', 'RADIANS',
           'DEGREES', 'ISNUMBER', 'ISBLANK', 'ISERROR', 'ISTEXT', 'UPPER', 'LOWER', 'TRIM', 'LEN', 'DAY', 'MONTH', 'YEAR', 'N'}
SCALARN = {'ROUND', 'ROUNDUP', 'ROUNDDOWN', 'MOD', 'POWER', 'NORMINV', 'TEXT', 'HYPERLINK', 'LEFT', 'RIGHT', 'MID',
           'DATE', 'EOMONTH', 'NORM_S_DIST'}
LISTAGG = {'SUM', 'MAX', 'MIN', 'AVERAGE', 'COUNT', 'STDEV', 'MEDIAN', 'AND', 'OR', 'SUMPRODUCT'}
USED = set()


class Gen:
    def __init__(self, model):
        self.m = model
        self.key = None

    def js(self, v):
        if v is None:
            return 'null'
        if isinstance(v, bool):
            return 'true' if v else 'false'
        if isinstance(v, (int, float)):
            return repr(float(v)) if isinstance(v, float) and v != int(v) else str(int(v)) if abs(v) < 1e15 else repr(float(v))
        if isinstance(v, dict):
            return f'E({json.dumps(v["e"])})'
        return json.dumps(str(v))

    def scalar(self, n):
        """Compile a node that must give one value."""
        js, kind = self.expr(n)
        if kind == 'S':
            return js
        if kind == 'R':                     # implicit intersection with the formula's own row or column
            _, sh, r1, c1, r2, c2 = n
            sheet, r, c = self.key
            if c1 == c2 and r1 <= r <= r2:
                return f'V[{self.m.slot[(sh, r, c1)]}]'
            if r1 == r2 and c1 <= c <= c2:
                return f'V[{self.m.slot[(sh, r1, c)]}]'
            if self.m.is_array[self.key]:
                return f'first({js})'
            return "E('#VALUE!')"
        return f'first({js})'

    def any(self, n):
        return self.expr(n)[0]

    def array(self, n):
        js, kind = self.expr(n)
        return js

    def expr(self, n):
        t = n[0]
        if t == 'num':
            return self.js(n[1]), 'S'
        if t == 'str':
            return json.dumps(n[1]), 'S'
        if t == 'bool':
            return ('true' if n[1] else 'false'), 'S'
        if t == 'err':
            return f'E({json.dumps(n[1])})', 'S'
        if t == 'missing':
            return 'undefined', 'S'
        if t == 'cell':
            return f'V[{self.m.slot[(n[1], n[2], n[3])]}]', 'S'
        if t == 'range':
            return f'R[{self.m.ranges[n[1:]]}]', 'R'
        if t == 'arr':
            rows = n[1]
            d = ','.join(self.scalar(a) for row in rows for a in row)
            return f'{{r:{len(rows)},c:{len(rows[0])},d:[{d}]}}', 'A'
        if t == 'neg':
            js, k = self.expr(n[1])
            return (f'neg({js})', 'S') if k == 'S' else (f'map1(neg,{js})', 'A')
        if t == 'pct':
            js, k = self.expr(n[1])
            return (f'pct({js})', 'S') if k == 'S' else (f'map1(pct,{js})', 'A')
        if t == 'bin':
            (a, ka), (b, kb) = self.expr(n[2]), self.expr(n[3])
            f = BINOP[n[1]]
            if ka == 'S' and kb == 'S':
                return f'{f}({a},{b})', 'S'
            if not self.m.is_array[self.key] and not self.in_array_fn:
                # ordinary formula: ranges intersect with the formula's row or column
                return f'{f}({self.scalar(n[2])},{self.scalar(n[3])})', 'S'
            return f'bro({f},{a},{b})', 'A'
        if t == 'func':
            return self.func(n[1], n[2])
        raise BuildError(f'unknown node {t}')

    in_array_fn = 0

    def arr_args(self, args):
        self.in_array_fn += 1
        try:
            return [self.any(a) for a in args]
        finally:
            self.in_array_fn -= 1

    def func(self, name, args):
        USED.add(name)
        S = self.scalar
        if name == 'IF':
            c, kc = self.expr(args[0])
            a = args[1] if len(args) > 1 and args[1][0] != 'missing' else ('num', 0.0)
            b = args[2] if len(args) > 2 and args[2][0] != 'missing' else ('bool', False)
            kinds = {kc, self.expr(a)[1], self.expr(b)[1]}
            if kinds == {'S'} or not (self.m.is_array[self.key] or self.in_array_fn):
                return f'(isErr(_t={S(args[0])})?_t:tr(_t)?{S(a)}:{S(b)})', 'S'
            return f'IFA({c},{self.any(a)},{self.any(b)})', 'A'
        if name == 'IFERROR':
            a, ka = self.expr(args[0])
            b, kb = self.expr(args[1])
            if (ka == 'S' and kb == 'S') or not (self.m.is_array[self.key] or self.in_array_fn):
                return f'(isErr(_t={S(args[0])})?{S(args[1])}:_t)', 'S'
            return f'IFERRORA({a},{b})', 'A'
        if name in ('IFNA',):
            return f'(isErr(_t={S(args[0])})?{S(args[1])}:_t)', 'S'
        if name == 'SINGLE':
            return S(args[0]), 'S'
        if name in SCALAR1 or name in SCALARN:
            if (self.m.is_array[self.key] or self.in_array_fn) and any(self.expr(a)[1] != 'S' for a in args):
                if len(args) == 1:                      # e.g. SUMPRODUCT(ABS(range - range))
                    return f'map1({name},{self.any(args[0])})', 'A'
                if len(args) == 2:
                    return f'bro({name},{self.any(args[0])},{self.any(args[1])})', 'A'
                raise BuildError(f'{name} over an array with {len(args)} arguments')
            return f'{name}({",".join(S(a) for a in args)})', 'S'
        if name in LISTAGG:
            return f'{name}([{",".join(self.arr_args(args))}])', 'S'
        if name == 'PI':
            return 'Math.PI', 'S'
        if name == 'NA':
            return "E('#N/A')", 'S'
        if name == 'TRUE':
            return 'true', 'S'
        if name == 'FALSE':
            return 'false', 'S'
        if name == 'COLUMN' or name == 'ROW':
            if args and args[0][0] in ('cell', 'range'):
                return str(args[0][3] if name == 'COLUMN' else args[0][2]), 'S'
            if not args:
                return str(self.key[2] if name == 'COLUMN' else self.key[1]), 'S'
            raise BuildError(f'{name} of an expression')
        if name == 'VLOOKUP':
            tbl = self.arr_args([args[1]])[0]
            rest = ''.join(',' + S(a) for a in args[2:])
            return f'VLOOKUP({S(args[0])},{tbl}{rest})', 'S'
        if name == 'MATCH':
            arr = self.arr_args([args[1]])[0]
            rest = ''.join(',' + S(a) for a in args[2:])
            return f'MATCH({S(args[0])},{arr}{rest})', 'S'
        if name == 'INDEX':
            arr = self.arr_args([args[0]])[0]
            rest = [a for a in args[1:]]
            whole = any(a[0] == 'missing' or (a[0] == 'num' and a[1] == 0) for a in rest) and len(rest) == 2
            js = f'INDEX({arr}{"".join("," + S(a) for a in rest)})'
            return js, ('A' if whole else 'S')
        if name in ('LARGE', 'PERCENTILE'):
            return f'{name}({self.arr_args([args[0]])[0]},{S(args[1])})', 'S'
        if name == 'COUNTIF':
            return f'COUNTIF({self.arr_args([args[0]])[0]},{S(args[1])})', 'S'
        if name in ('AVERAGEIF', 'SUMIF'):
            rg = self.arr_args([args[0]] + args[2:3])
            return f'{name}({rg[0]},{S(args[1])}{"," + rg[1] if len(rg) > 1 else ""})', 'S'
        if name == 'COUNTIFS':
            pairs = []
            for j in range(0, len(args), 2):
                pairs.append(self.arr_args([args[j]])[0])
                pairs.append(S(args[j + 1]))
            return f'COUNTIFS([{",".join(pairs)}])', 'S'
        if name in ('AVERAGEIFS', 'SUMIFS'):
            first = self.arr_args([args[0]])[0]
            pairs = []
            for j in range(1, len(args), 2):
                pairs.append(self.arr_args([args[j]])[0])
                pairs.append(S(args[j + 1]))
            return f'{name}({first},[{",".join(pairs)}])', 'S'
        if name == 'NPV':
            return f'NPV({S(args[0])},[{",".join(self.arr_args(args[1:]))}])', 'S'
        if name == 'IRR':
            return f'IRR({self.arr_args([args[0]])[0]}{"".join("," + S(a) for a in args[1:])})', 'S'
        if name == 'MIRR':
            return f'MIRR({self.arr_args([args[0]])[0]},{S(args[1])},{S(args[2])})', 'S'
        raise BuildError(f'function {name} is not supported yet (add it to runtime.js and build.py)')

    def cell(self, key):
        self.key = key
        self.in_array_fn = 0
        try:
            return self.scalar(self.m.ast[key])
        except BuildError as e:
            raise BuildError(f'{key[0]}!{a1(key[1], key[2])}: {e}')


# ---------------------------------------------------------------------------------------------- Monte Carlo
def uniforms(n_runs):
    """The uniform numbers of Risk_Analysis!U:BE, redrawn from the same seeds (as release/aquaponics_mc.py): U:AI
    the 13 first inputs from SEED_MAIN (run by run, input by input), the fertiliser share from SEED_ADDED and the sales
    margin from SEED_MARGIN, all clipped to 1e-6..1-1e-6 and rounded to 6 decimals; AJ:BD the rows of
    numpy.random.default_rng(SEED_NUMPY).random((runs, 21)), rounded to 10 decimals; BE the land rent from SEED_RENT
    (clipped, 6 decimals)."""
    import numpy as np
    clip = lambda x: round(min(max(x, 1e-6), 1 - 1e-6), 6)
    rng = random.Random(SEED_MAIN)
    U = [[clip(rng.random()) for _ in range(N_MAIN)] for _ in range(n_runs)]
    for seed in (SEED_ADDED, SEED_MARGIN):
        rng = random.Random(seed)
        for row in U:
            row.append(clip(rng.random()))
    g = np.random.default_rng(SEED_NUMPY).random((n_runs, N_NUMPY))
    rng = random.Random(SEED_RENT)
    for i, row in enumerate(U):
        row.extend(round(float(x), 10) for x in g[i])
        row.append(clip(rng.random()))
    return U


# ---------------------------------------------------------------------------------------------- dashboard lists
ISO2 = dict(ALB='AL', AGO='AO', ATG='AG', ARG='AR', ARM='AM', AUT='AT', AZE='AZ', BHS='BS', BGD='BD', BEL='BE',
            BLZ='BZ', BEN='BJ', BTN='BT', BOL='BO', BIH='BA', BWA='BW', BRA='BR', BGR='BG', BFA='BF', BDI='BI',
            CHN='CN', COL='CO', COM='KM', CRI='CR', HRV='HR', CYP='CY', CZE='CZ', DOM='DO', EGY='EG', EST='EE',
            SWZ='SZ', FJI='FJ', FIN='FI', FRA='FR', GMB='GM', GEO='GE', DEU='DE', GRC='GR', GTM='GT', GUY='GY',
            HND='HN', HUN='HU', ISL='IS', IND='IN', IDN='ID', IRL='IE', ISR='IL', ITA='IT', JOR='JO', KEN='KE',
            KOR='KR', KGZ='KG', LVA='LV', LSO='LS', LTU='LT', LUX='LU', MDG='MG', MYS='MY', MDV='MV', MLT='MT',
            MUS='MU', MEX='MX', MDA='MD', MNG='MN', MNE='ME', MOZ='MZ', MMR='MM', NAM='NA', NLD='NL', NZL='NZ',
            NGA='NG', NOR='NO', PAK='PK', PAN='PA', PRY='PY', PER='PE', PRT='PT', QAT='QA', ROU='RO', RUS='RU',
            RWA='RW', WSM='WS', SMR='SM', SYC='SC', SVK='SK', SVN='SI', ZAF='ZA', ESP='ES', SUR='SR', CHE='CH',
            TZA='TZ', THA='TH', TLS='TL', TON='TO', UKR='UA', USA='US', URY='UY', UZB='UZ', VNM='VN', ZMB='ZM',
            GBR='GB', CAN='CA', AUS='AU', JPN='JP', CHL='CL', ECU='EC', SWE='SE', DNK='DK', POL='PL', TUR='TR',
            SAU='SA', ARE='AE', PHL='PH', SGP='SG', LKA='LK', NPL='NP', GHA='GH', ETH='ET', UGA='UG', MAR='MA',
            TUN='TN', DZA='DZ', SEN='SN', CMR='CM', CIV='CI', ZWE='ZW', VEN='VE', CUB='CU', JAM='JM', HTI='HT',
            NIC='NI', SLV='SV', TTO='TT', BRB='BB', SRB='RS', MKD='MK', BLR='BY', KAZ='KZ', IRN='IR', IRQ='IQ',
            LBN='LB', KWT='KW', OMN='OM', BHR='BH', KHM='KH', LAO='LA', PNG='PG', HKG='HK', TWN='TW', LIE='LI')
# Named parameters that are not offered in the "Advanced inputs" panel: set elsewhere in the page, physical
# constants, or reference sizes.
PARAM_SKIP = {'TOTAL_AREA', 'EQUITY', 'WATER_DENSITY', 'WATER_SPECIFIC_HEAT', 'KWH_TO_J', 'AIR_CP', 'AIR_DENSITY',
              'OXYCALORIFIC_COEF', 'PAR_MOL_PER_MJ', 'CAPEX_REF_AREA', 'MC_RUN'}
# Calculated cells that may still be typed over.
PARAM_EXTRA = {'COUNTRY_INFLATION': 'Expected inflation', 'COUNTRY_FX': 'Exchange rate (local currency per US$)',
               'MARKET_POP': 'Population within 100 km'}
SHEET_TITLE = {'Revenues': 'Sales', 'Costs': 'Costs and labour', 'Investment': 'Investment', 'Funding': 'Financing',
               'Energy': 'Energy and climate control', 'System_Parameters': 'System sizing and biology',
               'Location_Data': 'Country', 'Framework': 'Farm'}
SPECIES_PARAMS = {'crop': ['CROP_CYCLE_DAYS', 'CROP_DENSITY', 'CROP_MASS', 'CROP_TMIN', 'CROP_TMAX', 'CROP_TIDEAL'],
                  'fish': ['FISH_CYCLE_DAYS', 'FISH_DENSITY', 'FISH_MASS', 'FISH_TMIN', 'FISH_TMAX', 'FISH_TIDEAL',
                           'FCR_FISH']}
SPECIES_LABEL = {'CYCLE_DAYS': ('Growing cycle', 'days'), 'CROP_DENSITY': ('Plants', 'per m²'),
                 'FISH_DENSITY': ('Fish at harvest', 'per m³'), 'MASS': ('Harvest mass', 'kg each'),
                 'TMIN': ('Minimum temperature', '°C'), 'TMAX': ('Maximum temperature', '°C'),
                 'TIDEAL': ('Ideal temperature', '°C'), 'FCR_FISH': ('Feed conversion ratio', 'kg feed / kg gain')}
WORDS = {'gh': 'greenhouse', 'led': 'LED', 'ras': 'RAS', 'cop': 'COP', 'fcr': 'FCR', 'ga': 'G&A', 'it': 'IT',
         'co2': 'CO₂', 'o2': 'O₂', 'kc': 'Kc', 'kp': 'Kp', 'pf': 'PF', 'tan': 'TAN', 'cp': 'crude protein',
         'peri': 'periphyton', 'hydro': 'hydroponic', 'dli': 'DLI', 'ppfd': 'PPFD', 'umol': 'µmol',
         'pfrm': 'plant : fish mass ratio', 'hp': 'heat pump', 'eps': 'EPS', 'kwh': 'kWh', 'req': 'requirement',
         'exp': 'exponent', 'exch': 'exchange', 'surch': 'surcharge', 'maint': 'maintenance', 'eff': 'efficiency',
         'u': 'U', 'r': 'R', 'kg': 'kg', 'm2': 'm²', 'h': 'hours', 'me': '(micro company)', 'epp': '(small company)'}


def pretty(name):
    w = ' '.join(WORDS.get(x, x) for x in name.lower().split('_'))
    return w[:1].upper() + w[1:]


def rc(a):
    mm = re.match(r'([A-Z]+)(\d+)$', a)
    return int(mm.group(2)), column_index_from_string(mm.group(1))


def build_meta(book, m, workbook_name):
    wb, wv = book.wb, book.wv

    def rng(name):
        ref = book.parse_ref(book.names[name].lstrip('='), CORE[0])
        if ref[0] == 'cell':
            return ref[1], ref[2], ref[3], ref[2], ref[3]
        return ref[1:]

    def val(sheet, r, c):
        return book.cached(sheet, r, c)

    def species(list_name, cols):
        sh, r1, c1, r2, _ = rng(list_name)
        out = []
        for r in range(r1, r2 + 1):
            name = val(sh, r, c1)
            if not name:
                continue
            item = dict(name=name, sci=val(sh, r, c1 + 1), i=r - r1)
            for key, nm in cols.items():
                s2, a1r, a1c, a2r, _ = rng(nm)
                rows = [rr for rr in range(a1r, a2r + 1) if val(s2, rr, 2) == name]
                if not rows:
                    raise BuildError(f'{name} not found in the rows of {nm}')
                item[key] = f'{s2}!{a1(rows[0], a1c)}'
            out.append(item)
        return out

    crops = species('CROP_LIST', dict(price='CROP_PRICE', seedling='CROP_SEEDLING_COST',
                                      substrate='CROP_SUBSTRATE_COST', system='CROP_SYSTEM'))
    fish = species('FISH_LIST', dict(price='FISH_PRICE', fingerling='FISH_FINGERLING_COST', feed='FISH_FEED_COST'))
    for c in crops:
        sh, cell = c['system'].split('!')
        c['system'] = val(sh, *rc(cell))

    # climate sites: blocks of rows keyed "site|variable" in Location_Data
    ws = wv['Location_Data']
    sites, r = {}, 32
    while isinstance(ws.cell(r, 1).value, str) and '|' in ws.cell(r, 1).value:
        name, var = ws.cell(r, 1).value.split('|')
        s = sites.setdefault(name, dict(name=name, rows={}))
        s['rows'][var] = r
        if var == 'T':
            s.update(lat=ws.cell(r, 15).value, lon=ws.cell(r, 16).value, country=ws.cell(r, 18).value,
                     pop=ws.cell(r, 19).value)
        r += 1
    # 3-hour climate statistics of each site (Climate_Hourly, keys "site|statistic|block"; used for air heating)
    wh = wv['Climate_Hourly']
    for r in range(2, wh.max_row + 1):
        key = wh.cell(r, 1).value
        if isinstance(key, str) and key.count('|') == 2 and key.split('|')[0] in sites:
            sites[key.split('|')[0]].setdefault('hourly', {})[key.split('|', 1)[1]] = r
    for s in sites.values():
        if len(s.get('hourly', {})) != 40:
            print(f'  note: {s["name"]} has {len(s.get("hourly", {}))} of the 40 rows of 3-hour statistics')
    ratio = []
    for s in sites.values():
        for c in range(3, 15):
            par, rs = ws.cell(s['rows']['PAR'], c).value, ws.cell(s['rows']['RS'], c).value
            if par and rs:
                ratio.append(par / rs)
    countries, r = [], 101
    while ws.cell(r, 1).value:
        iso3 = ws.cell(r, 1).value
        if iso3 not in ISO2:
            print(f'  note: no two-letter code known for {iso3}; a searched city there will ask for the country')
        countries.append(dict(iso3=iso3, iso2=ISO2.get(iso3), name=ws.cell(r, 2).value, region=ws.cell(r, 3).value,
                              ccy=ws.cell(r, 12).value))
        r += 1
    sh, r1, c1, r2, _ = rng('REGION_TARIFFS')        # region, electricity low/avg/high, water low/avg/high
    regions = [dict(name=val(sh, r, c1), energy=f'{sh}!{a1(r, c1 + 2)}', water=f'{sh}!{a1(r, c1 + 5)}')
               for r in range(r1, r2 + 1) if val(sh, r, c1)]

    # equipment list of the Investment sheet
    sh, r1, c1, r2, _ = rng('EQUIP_SELECTED')
    inv, group, sub, equipment = wb[sh], '', '', []
    for r in range(r1 - 2, r2 + 1):
        b, d = inv.cell(r, 2).value, inv.cell(r, c1).value
        if b is None:
            continue
        if d is None:
            if b.upper() == b:
                group, sub = b.capitalize().replace('(ras)', '(RAS)'), ''
            else:
                sub = b
            continue
        cost, power, factor = inv.cell(r, 3).value, inv.cell(r, 6).value, val(sh, r, 8)
        if cost is None and power is None and factor in (None, 1):
            continue                                        # placeholder row without data
        equipment.append(dict(row=r, ref=f'{sh}!{a1(r, c1)}', name=b.strip(), group=group, sub=sub,
                              auto=isinstance(d, str) and d.startswith('='), default=1 if val(sh, r, c1) else 0,
                              factor=factor if isinstance(factor, (int, float)) else 1))

    # named parameters: numbers go to the Advanced panel, texts become option lists (every value a formula
    # compares the parameter with, plus the hint written next to the cell)
    formulas = [(k, book.formula(*k)[0]) for k in m.ast]
    lists = {}                                        # cell -> options of an Excel drop-down list
    for sheet in CORE:
        for dv in wb[sheet].data_validations.dataValidation:
            f1 = dv.formula1 or ''
            if dv.type != 'list' or not f1.startswith('"'):
                continue
            for cr in str(dv.sqref).split():
                for row in wb[sheet][cr] if ':' in cr else ((wb[sheet][cr],),):
                    for c in row:
                        lists[(sheet, c.row, c.column)] = [x.strip() for x in f1.strip('"').split(',') if x.strip()]
    params, choices = [], []
    for name in sorted(book.names):
        ref = book.parse_ref(book.names[name].lstrip('='), CORE[0])
        if not ref or ref[0] != 'cell' or ref[1] not in CORE or name in PARAM_SKIP or name.startswith('_'):
            continue
        key = (ref[1], ref[2], ref[3])
        if key not in m.slot:
            continue
        v = val(*key)
        has_refs = key in m.ast and any(n[0] in ('cell', 'range') for n in walk(m.ast[key]))
        row_label = wb[ref[1]].cell(ref[2], 2).value
        row_label = row_label if isinstance(row_label, str) and not row_label.startswith('=') else ''
        right = wb[ref[1]].cell(ref[2], ref[3] + 1).value
        unit = right if isinstance(right, str) and not right.startswith('=') and len(right) <= 48 else ''
        cell = f'{ref[1]}!{a1(ref[2], ref[3])}'
        if isinstance(v, str) and not has_refs:
            opts = {v}
            pat = re.compile(r'(?<![A-Z_])(' + re.escape(name) + r'|\$?' + get_column_letter(ref[3]) + r'\$?'
                             + str(ref[2]) + r')="([^"]+)"', re.I)
            for k, f in formulas:
                for hit in pat.finditer(f):
                    if hit.group(1).upper() == name or k[0] == ref[1]:
                        opts.add(hit.group(2))
            if isinstance(right, str) and len(right) < 40 and (' / ' in right or ' or ' in right):
                opts.update(x.strip() for x in re.split(r' / | or ', right))
            # the rows of a lookup table keyed by the cell: MATCH(cell, range, 0)
            mpat = re.compile(r'MATCH\((?:' + re.escape(name) + r'|(?:' + re.escape(ref[1]) + r'!)?\$?'
                              + get_column_letter(ref[3]) + r'\$?' + str(ref[2]) + r'),(\$?[A-Z]+\$?\d+:\$?[A-Z]+\$?\d+),0\)', re.I)
            for k, f in formulas:
                for hit in mpat.finditer(f):
                    if name not in hit.group(0).upper() and k[0] != ref[1] and ref[1] + '!' not in hit.group(0):
                        continue
                    lr = book.parse_ref(hit.group(1), k[0])
                    if lr and lr[0] == 'range' and (lr[3] == lr[5] or lr[2] == lr[4]):
                        for rr in range(lr[2], lr[4] + 1):
                            for cc in range(lr[3], lr[5] + 1):
                                x = val(lr[1], rr, cc)
                                if isinstance(x, str) and x.strip():
                                    opts.add(x)
            if key in lists:
                opts = [v] + [o for o in lists[key] if o != v]
            else:
                opts = [v] + sorted(o for o in opts if o != v)
            if len(opts) > 1:
                choices.append(dict(name=name, ref=cell, label=pretty(name), help=row_label, value=v, options=opts))
            continue
        if not isinstance(v, (int, float)) or isinstance(v, bool):
            continue
        if has_refs and name not in PARAM_EXTRA:
            continue
        params.append(dict(name=name, ref=cell, label=PARAM_EXTRA.get(name, pretty(name)), help=row_label,
                           unit=unit, value=v, group=SHEET_TITLE.get(ref[1], ref[1])))

    sp = {}
    for kind, names in SPECIES_PARAMS.items():
        sp[kind] = []
        for nm in names:
            s2, a1r, a1c, _, _ = rng(nm)
            lab = next(v for k, v in SPECIES_LABEL.items() if nm.endswith(k))
            sp[kind].append(dict(name=nm, sheet=s2, col=get_column_letter(a1c), row=a1r, label=lab[0], unit=lab[1]))

    return dict(workbook=workbook_name, crops=crops, fish=fish, sites=list(sites.values()), countries=countries,
                regions=regions, equipment=equipment, params=params, choices=choices, speciesParams=sp,
                parShare=round(sum(ratio) / len(ratio), 4))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('workbook')
    ap.add_argument('--out', default=os.path.join(HERE, '..', '..', 'content', 'optimizer-model.js'))
    ap.add_argument('--verify-out', default=os.path.join(HERE, 'verify-data.json'))
    a = ap.parse_args()

    book = Book(a.workbook)
    m = Model(book)
    for sheet in CORE:
        ws = book.wb[sheet]
        for row in ws.iter_rows():
            for c in row:
                if c.value is not None:
                    m.add((sheet, c.row, c.column))
    for r in RISK_ROWS:
        for c in range(RISK_COLS[0], RISK_COLS[1] + 1):
            m.add((RISK, r, c))
    for r in range(PRICE_DEV[0], PRICE_DEV[1] + 1):
        for c in range(PRICE_DEV[2], PRICE_DEV[3] + 1):
            m.add((RISK, r, c))

    order, deps = m.order()
    gen = Gen(m)
    code = {k: gen.cell(k) for k in order}

    # cells that change from one Monte Carlo run to the next: everything downstream of MC_RUN and the current run's
    # random numbers
    u_keys = [(RISK, CUR_ROW, c) for c in range(U_COLS[0], U_COLS[1] + 1)]
    dirty = {MC_RUN_CELL} | set(u_keys)
    for k in order:
        if any(d in dirty for d in m.deps(k)):
            dirty.add(k)
    npv_key = ('Framework', 18, 19)                      # Framework!S18
    need = {npv_key}
    for k in reversed(order):
        if k in need:
            need.update(d for d in deps[k])
    mc_cells = [k for k in order if k in dirty and k in need]
    if MC_RUN_CELL not in m.slot:
        raise BuildError('MC_RUN is not used by the model any more; update the Monte Carlo part of build.py')

    # --- Monte Carlo data of the workbook
    ws = book.wv[RISK]
    n_cols = U_COLS[1] - U_COLS[0] + 1
    stored_u, stored_npv = [], []
    for r in range(U_ROWS[0], U_ROWS[1] + 1):
        stored_u.append([ws.cell(r, U_COLS[0] + j).value for j in range(n_cols)])
        stored_npv.append(ws.cell(r, MC_NPV[1]).value)
    n_runs = len(stored_u)
    redrawn = uniforms(n_runs)
    seeded = all(abs(a - b) < 1e-9 for ra, rb in zip(redrawn, stored_u) for a, b in zip(ra, rb))
    print(f'Monte Carlo: {n_runs} runs x {n_cols} random numbers; reproduced from the seeds: {seeded}')

    # --- write the engine
    def addr(k):
        return f'{k[0]}!{a1(k[1], k[2])}'

    init = ['null'] + [gen.js(m.const[k]) if k in m.const else 'null' for k in m.cells[1:]]
    ranges, roots = [], {MC_RUN_CELL} | set(u_keys)
    for (sh, r1, c1, r2, c2) in m.range_list:
        keys = [(sh, rr, cc) for rr in range(r1, r2 + 1) for cc in range(c1, c2 + 1)]
        fixed = ',k:1' if not any(k in m.ast or k in roots for k in keys) else ''
        idx = [m.slot[k] for k in keys]
        ranges.append(f'{{r:{r2 - r1 + 1},c:{c2 - c1 + 1}{fixed},i:new Int32Array([{",".join(map(str, idx))}])}}')
    names = {}
    for name, target in book.names.items():
        ref = book.parse_ref(target.lstrip('='), CORE[0])
        if ref and ref[0] == 'cell' and (ref[1], ref[2], ref[3]) in m.slot:
            names[name] = m.slot[(ref[1], ref[2], ref[3])]
    cells = {addr(k): i for i, k in enumerate(m.cells) if i}

    def body(keys):
        return '\n'.join(f'P[{m.slot[k]}]||(V[{m.slot[k]}]={code[k]});' for k in keys)

    with open(os.path.join(HERE, 'runtime.js'), encoding='utf-8') as f:
        runtime = f.read()
    with open(os.path.join(HERE, 'api.js'), encoding='utf-8') as f:
        api = f.read()
    mc = dict(seeds=[SEED_MAIN, SEED_ADDED, SEED_MARGIN, SEED_NUMPY, SEED_RENT], nMain=N_MAIN, nNumpy=N_NUMPY,
              runs=n_runs, cols=n_cols, rows=RISK_ROWS, run=m.slot[MC_RUN_CELL], npv=m.slot[npv_key],
              u=[m.slot.get(k, -1) for k in u_keys],
              U=None if seeded else [round(x, 10) for row in stored_u for x in row])
    meta = build_meta(book, m, os.path.basename(a.workbook))
    out = [
        '// GENERATED by scripts/optimizer-model/build.py from ' + os.path.basename(a.workbook) + ' - do not edit.',
        '// The aquaponics investment model, translated formula by formula from the Excel workbook.',
        '(function(root){"use strict";',
        runtime,
        'let _t;',
        f'const INIT=[{",".join(init)}];',
        f'const R=[{",".join(ranges)}];',
        f'const CELLS={json.dumps(cells, separators=(",", ":"))};',
        f'const NAMES={json.dumps(names, separators=(",", ":"))};',
        f'const MC={json.dumps(mc, separators=(",", ":"))};',
        f'const META={json.dumps(meta, separators=(",", ":"), ensure_ascii=False)};',
        'function calcAll(P){\n' + body(order) + '\n}',
        'function calcRun(P){\n' + body(mc_cells) + '\n}',
        api,
        '})(typeof window!=="undefined"?window:globalThis);',
    ]
    with open(a.out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out) + '\n')

    # --- reference values for verify.mjs
    ref = {}
    for k in order:
        v = book.cached(*k)
        ref[addr(k)] = v
    with open(a.verify_out, 'w', encoding='utf-8') as f:
        json.dump(dict(cells=ref, npv=stored_npv, u_first=stored_u[0], u_last=stored_u[-1]), f)

    print(f'{len(order)} formulas, {len(m.const)} constants, {len(m.range_list)} ranges, '
          f'{len(mc_cells)} formulas per Monte Carlo run')
    print(f'dashboard lists: {len(meta["crops"])} crops, {len(meta["fish"])} fish, {len(meta["sites"])} sites, '
          f'{len(meta["countries"])} countries, {len(meta["equipment"])} equipment items, '
          f'{len(meta["params"])} advanced parameters, {len(meta["choices"])} option lists')
    print('functions used:', ' '.join(sorted(USED)))
    print(f'wrote {os.path.normpath(a.out)} ({os.path.getsize(a.out) / 1024:.0f} kB)')


if __name__ == '__main__':
    try:
        main()
    except BuildError as e:
        sys.exit(f'build failed: {e}')
