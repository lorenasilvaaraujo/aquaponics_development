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
n_claims=len(claims); claim_papers={k for ks in claims.values() for k in ks}
# key findings of the notes that have no claims (the notes merged from Zotero)
import glob
for f in sorted(glob.glob(C+'*.md')):
    k=os.path.basename(f)[:-3]
    if k in claim_papers: continue
    nt=open(f,encoding='utf8').read()
    if not re.search(r'^citekey:',nt,re.M): continue
    sec=re.search(r'^## Key findings\n(.*?)(?=^## |\Z)',nt,re.M|re.S)
    if not sec: continue
    for m in re.finditer(r'^\d+\. (.+)$',sec.group(1),re.M):
        c=m.group(1).strip()
        if re.match(r'(Not read|None (are|is) stated)',c): continue
        if c.endswith('.') and not c.endswith('al.'): c=c[:-1]
        claims.setdefault(c,[]).append(k)
def short(k):
    m=re.match(r'([a-z\-]+)[A-Z].*?(\d{4}[a-z]?)$',k)
    a=m.group(1).replace('-',' ').title() if m else k
    return f'{a} {m.group(2)}' if m else k
by=collections.defaultdict(list)
from overrides import override
from summaries import CLAIMS,YIELD,yield_summary,box
Y='Plant yield: aquaponics compared with hydroponics'
def place(c):
    th=override(c) or theme(c)
    if th=='Plant growth and physiology' and not override(c) and re.search(r'aquapon',c,re.I) and re.search(r'hydropon|soil|control|field',c,re.I): th=Y
    return th
for c,ks in claims.items(): by[place(c)].append((c,list(dict.fromkeys(ks))))
order=[n for n,_ in THEMES]+['Other']
out=['---','title: Claims by topic','enableToc: true','unlisted: true','---','',
 f'The main claims and findings of {len({k for ks in claims.values() for k in ks})} papers, grouped by topic. Each one links to the paper (or papers) it comes from and is the paper\'s own finding as summarised in its note; open the note for the numbers and conditions behind it. Page numbers refer to the paper.','']
for n in order:
    if not by.get(n): continue
    out+=[f'## {n}','']
    tk={k for _,ks in by[n] for k in ks}
    if n==YIELD: out+=box(yield_summary(tk))
    elif n in CLAIMS: out+=box(CLAIMS[n].format(papers=len(tk)))
    for c,ks in sorted(by[n],key=lambda x:x[0].lower()):
        out.append(f'- {c} ({"; ".join(f"[[{k}|{label(k)}]]" for k in ks)})')
    out.append('')
open(C+'claims.md','w',encoding='utf8',newline='\n').write('\n'.join(out))
print('claims',n_claims,'findings',len(claims)-n_claims,'papers',len({k for ks in claims.values() for k in ks}),'unmatched paper links',bad)
for n in order: print(n,len(by.get(n,[])))
