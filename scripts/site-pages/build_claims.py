import re,os,sys,collections
sys.path.insert(0,os.path.dirname(__file__)); from topics import theme,THEMES
from names import label
from paths import CONTENT as C, DATA
keys={f[:-3].lower():f[:-3] for f in os.listdir(C) if f.endswith('.md')}
# source: claims grouped by paper, as extracted from the original notes
t=open(os.path.join(DATA,'claims_by_paper.md'),encoding='utf8').read()
cur=None; claims=collections.OrderedDict(); bad=[]
for ln in t.split('\n'):
    m=re.match(r'\*\*\[(.*)\]\(/([^)]+)\)\*\*$',ln)
    if m:
        k=keys.get(m.group(2).lower()); cur=k
        if not k: bad.append(m.group(2))
        continue
    m=re.match(r'- (.+)',ln)
    if m and cur: claims.setdefault(m.group(1).strip(),[]).append(cur)
def short(k):
    m=re.match(r'([a-z\-]+)[A-Z].*?(\d{4}[a-z]?)$',k)
    a=m.group(1).replace('-',' ').title() if m else k
    return f'{a} {m.group(2)}' if m else k
by=collections.defaultdict(list)
from overrides import override
for c,ks in claims.items(): by[override(c) or theme(c)].append((c,list(dict.fromkeys(ks))))
order=[n for n,_ in THEMES]+['Other']
out=['---','title: Claims by topic','enableToc: true','unlisted: true','---','',
 f'The main claims drawn from {len({k for ks in claims.values() for k in ks})} papers, grouped by topic. Each claim links to the paper (or papers) it comes from. A claim is the paper\'s own finding as summarised in its note; open the note for the numbers and conditions behind it.','']
for n in order:
    if not by.get(n): continue
    out+=[f'## {n}','']
    for c,ks in sorted(by[n],key=lambda x:x[0].lower()):
        out.append(f'- {c} ({"; ".join(f"[[{k}|{label(k)}]]" for k in ks)})')
    out.append('')
open(C+'claims.md','w',encoding='utf8',newline='\n').write('\n'.join(out))
print('claims',len(claims),'unmatched paper links',bad)
for n in order: print(n,len(by.get(n,[])))
