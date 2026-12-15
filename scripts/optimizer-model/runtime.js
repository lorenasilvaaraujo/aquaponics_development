// Spreadsheet runtime for the generated aquaponics model (see build.py).
// Values: number | string | boolean | null (empty cell) | error {e:'#N/A'} | array {r,c,i|d}.
// A range is {r, c, i: Int32Array of cell slots}; a computed array is {r, c, d: [...]}.
let V = null;                                   // current value store, set by the engine before each calculation
const ERR = {};
const E = c => ERR[c] || (ERR[c] = Object.freeze({ e: c }));
const isErr = x => x !== null && typeof x === 'object' && x.e !== undefined;
const isArr = x => x !== null && typeof x === 'object' && x.r !== undefined;
const at = (a, k) => (a.i ? V[a.i[k]] : a.d[k]);
const tr = x => (typeof x === 'number' ? x !== 0 : x === true);
const first = a => (isArr(a) ? at(a, 0) : a);

function num(x) {
  if (typeof x === 'number') return x;
  if (x === null || x === undefined) return 0;
  if (typeof x === 'boolean') return x ? 1 : 0;
  if (typeof x === 'string') {
    const t = x.trim();
    if (t === '') return E('#VALUE!');
    const n = Number(t);
    return Number.isNaN(n) ? E('#VALUE!') : n;
  }
  return isErr(x) ? x : E('#VALUE!');
}
function ar2(a, b, f) {
  a = num(a); if (isErr(a)) return a;
  b = num(b); if (isErr(b)) return b;
  return f(a, b);
}
const fin = x => (Number.isFinite(x) ? x : E('#NUM!'));
const add = (a, b) => (typeof a === 'number' && typeof b === 'number' ? a + b : ar2(a, b, (x, y) => x + y));
const sub = (a, b) => (typeof a === 'number' && typeof b === 'number' ? a - b : ar2(a, b, (x, y) => x - y));
const mul = (a, b) => (typeof a === 'number' && typeof b === 'number' ? a * b : ar2(a, b, (x, y) => x * y));
const divf = (x, y) => (y === 0 ? E('#DIV/0!') : x / y);
const div = (a, b) => (typeof a === 'number' && typeof b === 'number' ? divf(a, b) : ar2(a, b, divf));
const pow = (a, b) => ar2(a, b, (x, y) => fin(Math.pow(x, y)));
const neg = a => (typeof a === 'number' ? -a : ar2(a, 0, x => -x));
const pct = a => div(a, 100);

function str(x) {
  if (typeof x === 'string') return x;
  if (x === null || x === undefined) return '';
  if (typeof x === 'boolean') return x ? 'TRUE' : 'FALSE';
  if (typeof x === 'number') return String(Number(x.toPrecision(15)));
  return x;
}
function cat(a, b) {
  a = str(a); if (isErr(a)) return a;
  b = str(b); if (isErr(b)) return b;
  return a + b;
}
// Excel ordering: numbers < text < booleans; an empty cell takes the type of the other side.
const rank = x => (typeof x === 'number' ? 0 : typeof x === 'string' ? 1 : 2);
function cmp(a, b) {
  if (a === null || a === undefined) a = typeof b === 'string' ? '' : typeof b === 'boolean' ? false : 0;
  if (b === null || b === undefined) b = typeof a === 'string' ? '' : typeof a === 'boolean' ? false : 0;
  const ra = rank(a), rb = rank(b);
  if (ra !== rb) return ra < rb ? -1 : 1;
  if (ra === 1) { a = a.toLowerCase(); b = b.toLowerCase(); }
  return a < b ? -1 : a > b ? 1 : 0;
}
const rel = f => (a, b) => (isErr(a) ? a : isErr(b) ? b : f(cmp(a, b)));
const eq = rel(c => c === 0), ne = rel(c => c !== 0), lt = rel(c => c < 0);
const gt = rel(c => c > 0), le = rel(c => c <= 0), ge = rel(c => c >= 0);

// ---- arrays ----
function bro(f, a, b) {
  const A = isArr(a), B = isArr(b);
  const ra = A ? a.r : 1, ca = A ? a.c : 1, rb = B ? b.r : 1, cb = B ? b.c : 1;
  const r = Math.max(ra, rb), c = Math.max(ca, cb), d = new Array(r * c);
  for (let i = 0; i < r; i++) for (let j = 0; j < c; j++) {
    const x = A ? at(a, (ra === 1 ? 0 : i) * ca + (ca === 1 ? 0 : j)) : a;
    const y = B ? at(b, (rb === 1 ? 0 : i) * cb + (cb === 1 ? 0 : j)) : b;
    d[i * c + j] = f(x, y);
  }
  return { r, c, d };
}
function map1(f, a) {
  if (!isArr(a)) return f(a);
  const n = a.r * a.c, d = new Array(n);
  for (let k = 0; k < n; k++) d[k] = f(at(a, k));
  return { r: a.r, c: a.c, d };
}
function IFA(c, a, b) {
  const t = bro((cv, av) => [cv, av], c, a);
  return bro((p, bv) => (isErr(p[0]) ? p[0] : tr(p[0]) ? p[1] : bv), t, b);
}
const IFERRORA = (a, b) => bro((x, y) => (isErr(x) ? y : x), a, b);

// Iterate the numbers of a list of arguments the way SUM/AVERAGE/MAX do: text and booleans inside ranges are
// skipped, direct scalar arguments are coerced. Returns an error if one is met.
function nums(args, out) {
  for (let n = 0; n < args.length; n++) {
    const a = args[n];
    if (isArr(a)) {
      const len = a.r * a.c;
      for (let k = 0; k < len; k++) {
        const x = at(a, k);
        if (typeof x === 'number') out.push(x); else if (isErr(x)) return x;
      }
    } else if (a !== null && a !== undefined) {
      const x = num(a);
      if (isErr(x)) return x;
      out.push(x);
    }
  }
  return null;
}
function agg(f, emptyVal) {
  return args => {
    const o = [], e = nums(args, o);
    if (e) return e;
    return o.length ? f(o) : emptyVal;
  };
}
const SUM = agg(o => { let s = 0; for (let k = 0; k < o.length; k++) s += o[k]; return s; }, 0);
const MAX = agg(o => { let m = o[0]; for (let k = 1; k < o.length; k++) if (o[k] > m) m = o[k]; return m; }, 0);
const MIN = agg(o => { let m = o[0]; for (let k = 1; k < o.length; k++) if (o[k] < m) m = o[k]; return m; }, 0);
const AVERAGE = agg(o => { let s = 0; for (let k = 0; k < o.length; k++) s += o[k]; return s / o.length; }, E('#DIV/0!'));
const COUNT = agg(o => o.length, 0);
const STDEV = agg(o => {
  if (o.length < 2) return E('#DIV/0!');
  let s = 0; for (const x of o) s += x; const m = s / o.length;
  let q = 0; for (const x of o) q += (x - m) * (x - m);
  return Math.sqrt(q / (o.length - 1));
}, E('#DIV/0!'));
function quant(o, p) {
  o.sort((x, y) => x - y);
  const h = (o.length - 1) * p, lo = Math.floor(h), hi = Math.ceil(h);
  return o[lo] + (o[hi] - o[lo]) * (h - lo);
}
const MEDIAN = agg(o => quant(o, 0.5), E('#NUM!'));
function PERCENTILE(a, p) { const o = [], e = nums([a], o); if (e) return e; p = num(p); return isErr(p) ? p : o.length ? quant(o, p) : E('#NUM!'); }
function LARGE(a, k) {
  const o = [], e = nums([a], o); if (e) return e;
  k = num(k); if (isErr(k)) return k;
  if (k < 1 || k > o.length) return E('#NUM!');
  o.sort((x, y) => y - x);
  return o[Math.round(k) - 1];
}
function AND(args) {
  let res = true;
  for (const a of args) {
    const n = isArr(a) ? a.r * a.c : 1;
    for (let k = 0; k < n; k++) { const x = isArr(a) ? at(a, k) : a; if (isErr(x)) return x; if (typeof x !== 'string' && x !== null && !tr(x)) res = false; }
  }
  return res;
}
function OR(args) {
  let res = false;
  for (const a of args) {
    const n = isArr(a) ? a.r * a.c : 1;
    for (let k = 0; k < n; k++) { const x = isArr(a) ? at(a, k) : a; if (isErr(x)) return x; if (tr(x)) res = true; }
  }
  return res;
}
function SUMPRODUCT(args) {
  const a0 = args[0];
  if (!isArr(a0)) { let p = 1; for (const a of args) { const x = num(a); if (isErr(x)) return x; p *= x; } return p; }
  const n = a0.r * a0.c;
  for (const a of args) if (!isArr(a) || a.r * a.c !== n) return E('#VALUE!');
  let s = 0;
  for (let k = 0; k < n; k++) {
    let p = 1;
    for (let j = 0; j < args.length; j++) {
      const x = at(args[j], k);
      if (isErr(x)) return x;
      p *= typeof x === 'number' ? x : 0;
    }
    s += p;
  }
  return s;
}

// ---- lookups ----
const same = (a, b) => (typeof a === 'number' ? a === b : typeof a === 'string' ? typeof b === 'string' && a.toLowerCase() === b.toLowerCase() : a === b);
function VLOOKUP(key, t, col, approx) {
  if (isErr(key)) return key;
  col = num(col); if (isErr(col)) return col;
  if (!isArr(t)) return E('#N/A');
  if (col < 1 || col > t.c) return E('#REF!');
  if (key === null) key = 0;
  let hit = -1;
  if (approx === undefined || tr(approx)) {
    for (let r = 0; r < t.r; r++) { const x = at(t, r * t.c); if (x === null || rank(x) !== rank(key)) continue; if (cmp(x, key) <= 0) hit = r; else break; }
  } else {
    for (let r = 0; r < t.r; r++) if (same(key, at(t, r * t.c))) { hit = r; break; }
  }
  return hit < 0 ? E('#N/A') : at(t, hit * t.c + Math.trunc(col) - 1);
}
// Exact lookups in ranges of fixed values (k: 1, set by build.py) use an index, rebuilt after every calc().
let GEN = 0;
const lkey = x => (typeof x === 'string' ? 's' + x.toLowerCase() : x);
function exactIndex(a) {
  const c = a._c;
  if (c && c.V === V && c.g === GEN) return c.m;
  const m = new Map();
  for (let k = a.r * a.c - 1; k >= 0; k--) m.set(lkey(at(a, k)), k);
  a._c = { V, g: GEN, m };
  return m;
}
function MATCH(key, a, type) {
  if (isErr(key)) return key;
  if (!isArr(a)) return same(key, a) ? 1 : E('#N/A');
  const n = a.r * a.c;
  type = type === undefined ? 1 : num(type);
  if (type === 0 && a.k) { const h = exactIndex(a).get(lkey(key)); return h === undefined ? E('#N/A') : h + 1; }
  if (type === 0) { for (let k = 0; k < n; k++) if (same(key, at(a, k))) return k + 1; return E('#N/A'); }
  let hit = -1;
  for (let k = 0; k < n; k++) {
    const x = at(a, k);
    if (x === null || rank(x) !== rank(key)) continue;
    const c = cmp(x, key);
    if (type > 0 ? c <= 0 : c >= 0) hit = k; else break;
  }
  return hit < 0 ? E('#N/A') : hit + 1;
}
function INDEX(a, row, col) {
  if (!isArr(a)) return a;
  row = row === undefined || row === null ? 0 : num(row); if (isErr(row)) return row;
  col = col === undefined || col === null ? 0 : num(col); if (isErr(col)) return col;
  row = Math.trunc(row); col = Math.trunc(col);
  if (a.r === 1 && col === 0) { col = row; row = 1; }
  if (a.c === 1 && col === 0) col = 1;
  if (a.r === 1 && row === 0) row = 1;
  if (row > a.r || col > a.c || row < 0 || col < 0) return E('#REF!');
  if (row > 0 && col > 0) return at(a, (row - 1) * a.c + col - 1);
  if (row === 0) { const d = []; for (let r = 0; r < a.r; r++) d.push(at(a, r * a.c + col - 1)); return { r: a.r, c: 1, d }; }
  const d = []; for (let c = 0; c < a.c; c++) d.push(at(a, (row - 1) * a.c + c)); return { r: 1, c: a.c, d };
}

// ---- criteria functions ----
function crit(c) {
  if (typeof c === 'string') {
    const m = /^(<=|>=|<>|<|>|=)(.*)$/.exec(c);
    if (m) {
      const t = m[2], n = t.trim() !== '' && !Number.isNaN(Number(t)) ? Number(t) : t, op = m[1];
      return x => {
        if (op === '=') return same(n, x) || (n === '' && x === null);
        if (op === '<>') return !(same(n, x) || (n === '' && x === null));
        if (x === null || rank(x) !== rank(n)) return false;
        const k = cmp(x, n);
        return op === '<' ? k < 0 : op === '>' ? k > 0 : op === '<=' ? k <= 0 : k >= 0;
      };
    }
    const n = c.trim() !== '' && !Number.isNaN(Number(c)) ? Number(c) : c;
    return x => same(n, x);
  }
  return x => same(c, x);
}
function COUNTIF(a, c) { const f = crit(c); let n = 0; const len = a.r * a.c; for (let k = 0; k < len; k++) if (f(at(a, k))) n++; return n; }
function COUNTIFS(pairs) {
  const fs = []; for (let j = 0; j < pairs.length; j += 2) fs.push([pairs[j], crit(pairs[j + 1])]);
  let n = 0; const len = pairs[0].r * pairs[0].c;
  for (let k = 0; k < len; k++) {
    let ok = true;
    for (const [rg, f] of fs) if (!f(at(rg, k))) { ok = false; break; }
    if (ok) n++;
  }
  return n;
}
function AVERAGEIFS(avg, pairs) {
  const fs = []; for (let j = 0; j < pairs.length; j += 2) fs.push([pairs[j], crit(pairs[j + 1])]);
  let s = 0, n = 0; const len = avg.r * avg.c;
  for (let k = 0; k < len; k++) {
    let ok = true;
    for (const [rg, f] of fs) if (!f(at(rg, k))) { ok = false; break; }
    if (!ok) continue;
    const x = at(avg, k);
    if (isErr(x)) return x;
    if (typeof x === 'number') { s += x; n++; }
  }
  return n ? s / n : E('#DIV/0!');
}
const AVERAGEIF = (rg, c, avg) => AVERAGEIFS(avg === undefined ? rg : avg, [rg, c]);
function SUMIFS(sum, pairs) {
  const fs = []; for (let j = 0; j < pairs.length; j += 2) fs.push([pairs[j], crit(pairs[j + 1])]);
  let s = 0; const len = sum.r * sum.c;
  for (let k = 0; k < len; k++) {
    let ok = true;
    for (const [rg, f] of fs) if (!f(at(rg, k))) { ok = false; break; }
    if (!ok) continue;
    const x = at(sum, k);
    if (isErr(x)) return x;
    if (typeof x === 'number') s += x;
  }
  return s;
}
const SUMIF = (rg, c, sum) => SUMIFS(sum === undefined ? rg : sum, [rg, c]);

// ---- maths ----
const f1 = f => a => { a = num(a); return isErr(a) ? a : f(a); };
const ABS = f1(Math.abs);
const SQRT = f1(x => (x < 0 ? E('#NUM!') : Math.sqrt(x)));
const EXP = f1(x => fin(Math.exp(x)));
const LN = f1(x => (x <= 0 ? E('#NUM!') : Math.log(x)));
const LOG10 = f1(x => (x <= 0 ? E('#NUM!') : Math.log10(x)));
const INT = f1(Math.floor);
const SIN = f1(Math.sin), COS = f1(Math.cos), TAN = f1(Math.tan);
const ACOS = f1(Math.acos), ASIN = f1(Math.asin), ATAN = f1(Math.atan);
const RADIANS = f1(x => x * Math.PI / 180), DEGREES = f1(x => x * 180 / Math.PI);
// Round like Excel (half away from zero, on the decimal representation rather than the binary one).
function rnd(x, d, mode) {
  const p = Math.pow(10, d), y = Math.abs(x) * p, t = Number(y.toPrecision(15));
  const r = mode === 0 ? Math.round(t) : mode > 0 ? Math.ceil(t) : Math.floor(t);
  return Math.sign(x) * r / p;
}
const ROUND = (a, d) => ar2(a, d === undefined ? 0 : d, (x, y) => rnd(x, Math.trunc(y), 0));
const ROUNDUP = (a, d) => ar2(a, d === undefined ? 0 : d, (x, y) => rnd(x, Math.trunc(y), 1));
const ROUNDDOWN = (a, d) => ar2(a, d === undefined ? 0 : d, (x, y) => rnd(x, Math.trunc(y), -1));
const MOD = (a, b) => ar2(a, b, (x, y) => (y === 0 ? E('#DIV/0!') : x - y * Math.floor(x / y)));
const POWER = pow;
const ISNUMBER = a => typeof a === 'number';
const ISBLANK = a => a === null;
const ISERROR = a => isErr(a);
const ISTEXT = a => typeof a === 'string';
const NA = () => E('#N/A');

// Inverse of the standard normal distribution: Wichura (1988), algorithm AS 241 (about 16 significant digits).
function ppnd(p) {
  const q = p - 0.5;
  let r, x;
  if (Math.abs(q) <= 0.425) {
    r = 0.180625 - q * q;
    return (((((((2.5090809287301226727e+3 * r + 3.3430575583588128105e+4) * r + 6.7265770927008700853e+4) * r
      + 4.5921953931549871457e+4) * r + 1.3731693765509461125e+4) * r + 1.9715909503065514427e+3) * r
      + 1.3314166789178437745e+2) * r + 3.3871328727963666080e+0) * q
      / (((((((5.2264952788528545610e+3 * r + 2.8729085735721942674e+4) * r + 3.9307895800092710610e+4) * r
      + 2.1213794301586595867e+4) * r + 5.3941960214247511077e+3) * r + 6.8718700749205790830e+2) * r
      + 4.2313330701600911252e+1) * r + 1.0);
  }
  r = Math.sqrt(-Math.log(q <= 0 ? p : 1 - p));
  if (r <= 5) {
    r -= 1.6;
    x = (((((((7.74545014278341407640e-4 * r + 2.27238449892691845833e-2) * r + 2.41780725177450611770e-1) * r
      + 1.27045825245236838258e+0) * r + 3.64784832476320460504e+0) * r + 5.76949722146069140550e+0) * r
      + 4.63033784615654529590e+0) * r + 1.42343711074968357734e+0)
      / (((((((1.05075007164441684324e-9 * r + 5.47593808499534494600e-4) * r + 1.51986665636164571966e-2) * r
      + 1.48103976427480074590e-1) * r + 6.89767334985100004550e-1) * r + 1.67638483018380384940e+0) * r
      + 2.05319162663775882187e+0) * r + 1.0);
  } else {
    r -= 5;
    x = (((((((2.01033439929228813265e-7 * r + 2.71155556874348757815e-5) * r + 1.24266094738807843860e-3) * r
      + 2.65321895265761230930e-2) * r + 2.96560571828504891230e-1) * r + 1.78482653991729133580e+0) * r
      + 5.46378491116411436990e+0) * r + 6.65790464350110377720e+0)
      / (((((((2.04426310338993978564e-15 * r + 1.42151175831644588870e-7) * r + 1.84631831751005468180e-5) * r
      + 7.86869131145613259100e-4) * r + 1.48753612908506148525e-2) * r + 1.36929880922735805310e-1) * r
      + 5.99832206555887937690e-1) * r + 1.0);
  }
  return q < 0 ? -x : x;
}
// standard normal distribution: Hart (1968) algorithm 5666 as given by West (2005), accurate to double precision
function ncdf(x) {
  const a = Math.abs(x);
  let c = 0;
  if (a <= 37) {
    const e = Math.exp(-a * a / 2);
    if (a < 7.07106781186547) {
      let b = 3.52624965998911e-2 * a + 0.700383064443688;
      b = b * a + 6.37396220353165; b = b * a + 33.912866078383; b = b * a + 112.079291497871;
      b = b * a + 221.213596169931; b = b * a + 220.206867912376;
      c = e * b;
      b = 8.83883476483184e-2 * a + 1.75566716318264;
      b = b * a + 16.064177579207; b = b * a + 86.7807322029461; b = b * a + 296.564248779674;
      b = b * a + 637.333633378831; b = b * a + 793.826512519948; b = b * a + 440.413735824752;
      c /= b;
    } else {
      let b = a + 0.65; b = a + 4 / b; b = a + 3 / b; b = a + 2 / b; b = a + 1 / b;
      c = e / b / 2.506628274631;
    }
  }
  return x > 0 ? 1 - c : c;
}
function NORM_S_DIST(z, cum) {
  z = num(z); if (isErr(z)) return z;
  return tr(cum) ? ncdf(z) : Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI);
}
function NORMINV(p, m, s) {
  p = num(p); if (isErr(p)) return p;
  m = num(m); if (isErr(m)) return m;
  s = num(s); if (isErr(s)) return s;
  if (!(p > 0 && p < 1) || s <= 0) return E('#NUM!');
  return m + s * ppnd(p);
}

// ---- finance ----
function flat(args) { const o = [], e = nums(args, o); return e || o; }
function npvOf(rate, o) { let s = 0, f = 1; for (let k = 0; k < o.length; k++) { f *= 1 + rate; s += o[k] / f; } return s; }
function NPV(rate, args) {
  rate = num(rate); if (isErr(rate)) return rate;
  const o = flat(args); if (isErr(o)) return o;
  return npvOf(rate, o);
}
function IRR(a, guess) {
  const o = flat([a]); if (isErr(o)) return o;
  if (!o.some(x => x > 0) || !o.some(x => x < 0)) return E('#NUM!');
  const f = r => { let s = 0, d = 1; for (let k = 0; k < o.length; k++) { s += o[k] / d; d *= 1 + r; } return s; };
  const df = r => { let s = 0, d = 1 + r; for (let k = 1; k < o.length; k++) { s -= k * o[k] / (d * Math.pow(1 + r, k - 1)); } return s; };
  let r = guess === undefined ? 0.1 : num(guess);
  for (let it = 0; it < 100; it++) {
    const y = f(r), dy = df(r);
    if (!Number.isFinite(y) || !Number.isFinite(dy) || dy === 0) break;
    const r2 = r - y / dy;
    if (!(r2 > -1)) break;
    if (Math.abs(r2 - r) < 1e-13) return r2;
    r = r2;
  }
  // Newton failed: bracket the root and bisect.
  let lo = -0.999999, hi = 10, flo = f(lo), fhi = f(hi);
  if (!(flo * fhi < 0)) return E('#NUM!');
  for (let it = 0; it < 200; it++) {
    const mid = (lo + hi) / 2, fm = f(mid);
    if (flo * fm <= 0) { hi = mid; fhi = fm; } else { lo = mid; flo = fm; }
    if (hi - lo < 1e-13) break;
  }
  return (lo + hi) / 2;
}
function MIRR(a, fr, rr) {
  const o = flat([a]); if (isErr(o)) return o;
  fr = num(fr); rr = num(rr); if (isErr(fr)) return fr; if (isErr(rr)) return rr;
  const n = o.length;
  let pos = 0, negv = 0;
  for (let k = 0; k < n; k++) { if (o[k] > 0) pos += o[k] / Math.pow(1 + rr, k + 1); else negv += o[k] / Math.pow(1 + fr, k + 1); }
  if (pos === 0 || negv === 0) return E('#DIV/0!');
  return fin(Math.pow((-pos * Math.pow(1 + rr, n)) / (negv * (1 + fr)), 1 / (n - 1)) - 1);
}

// ---- text ----
function TEXT(v, fmt) {
  if (isErr(v)) return v;
  if (typeof v !== 'number') return str(v);
  let m = /^(#,##)?0(?:\.(0+))?(%?)$/.exec(fmt);
  if (m) {
    const x = m[3] ? v * 100 : v, d = m[2] ? m[2].length : 0;
    let s = Math.abs(rnd(x, d, 0)).toFixed(d);
    if (m[1]) s = s.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    return (rnd(x, d, 0) < 0 ? '-' : '') + s + m[3];
  }
  return str(v);
}
const HYPERLINK = (url, name) => (name === undefined ? url : name);
const UPPER = a => (isErr(a) ? a : str(a).toUpperCase());
const LOWER = a => (isErr(a) ? a : str(a).toLowerCase());
const TRIM = a => (isErr(a) ? a : str(a).trim().replace(/ +/g, ' '));
const LEN = a => (isErr(a) ? a : str(a).length);
const LEFT = (a, n) => (isErr(a) ? a : str(a).slice(0, n === undefined ? 1 : num(n)));
const RIGHT = (a, n) => { if (isErr(a)) return a; const s = str(a), k = n === undefined ? 1 : num(n); return k <= 0 ? '' : s.slice(-k); };
const MID = (a, s, n) => (isErr(a) ? a : str(a).substr(num(s) - 1, num(n)));

// ---- random numbers: the Mersenne Twister of Python's random.Random(seed), to reproduce the workbook's draws ----
function MT(seed) {
  const mt = new Uint32Array(624); let idx = 624;
  mt[0] = 19650218;
  for (let k = 1; k < 624; k++) { const s = mt[k - 1] ^ (mt[k - 1] >>> 30); mt[k] = (Math.imul(s, 1812433253) + k) >>> 0; }
  const key = []; let sd = Math.abs(seed);
  do { key.push(sd % 4294967296 >>> 0); sd = Math.floor(sd / 4294967296); } while (sd > 0);
  let i = 1, j = 0;
  for (let k = Math.max(624, key.length); k > 0; k--) {
    const s = mt[i - 1] ^ (mt[i - 1] >>> 30);
    mt[i] = ((mt[i] ^ Math.imul(s, 1664525)) + key[j] + j) >>> 0;
    i++; j++; if (i >= 624) { mt[0] = mt[623]; i = 1; } if (j >= key.length) j = 0;
  }
  for (let k = 623; k > 0; k--) {
    const s = mt[i - 1] ^ (mt[i - 1] >>> 30);
    mt[i] = ((mt[i] ^ Math.imul(s, 1566083941)) - i) >>> 0;
    i++; if (i >= 624) { mt[0] = mt[623]; i = 1; }
  }
  mt[0] = 0x80000000;
  function next() {
    if (idx >= 624) {
      for (let k = 0; k < 624; k++) {
        const y = (mt[k] & 0x80000000) | (mt[(k + 1) % 624] & 0x7fffffff);
        mt[k] = mt[(k + 397) % 624] ^ (y >>> 1) ^ (y & 1 ? 0x9908b0df : 0);
      }
      idx = 0;
    }
    let y = mt[idx++];
    y ^= y >>> 11; y ^= (y << 7) & 0x9d2c5680; y ^= (y << 15) & 0xefc60000; y ^= y >>> 18;
    return y >>> 0;
  }
  return () => ((next() >>> 5) * 67108864 + (next() >>> 6)) / 9007199254740992;
}

// ---- dates (Excel serial numbers, valid from 1 March 1900) ----
const toDate = s => new Date(Date.UTC(1899, 11, 30) + Math.floor(s) * 86400000);
const toSerial = d => Math.round((d.getTime() - Date.UTC(1899, 11, 30)) / 86400000);
const DATE = (y, m, d) => { y = num(y); m = num(m); d = num(d); return isErr(y) ? y : isErr(m) ? m : isErr(d) ? d : toSerial(new Date(Date.UTC(y, m - 1, d))); };
const DAY = f1(s => toDate(s).getUTCDate());
const MONTH = f1(s => toDate(s).getUTCMonth() + 1);
const YEAR = f1(s => toDate(s).getUTCFullYear());
const EOMONTH = (s, n) => ar2(s, n, (x, k) => { const d = toDate(x); return toSerial(new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + Math.trunc(k) + 1, 0))); });
const N = a => (typeof a === 'number' ? a : a === true ? 1 : isErr(a) ? a : 0);
