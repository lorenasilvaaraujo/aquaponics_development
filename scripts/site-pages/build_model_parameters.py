import re,os,sys,json,unicodedata,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from names import label
from paths import CONTENT as C, S1_XLSX
import openpyxl
_wb=openpyxl.load_workbook(S1_XLSX,read_only=True,data_only=True)
rows=[list(r[:11]) for r in _wb['Parameter_Sources'].iter_rows(min_row=5,values_only=True)]
asc=lambda s: unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode()
bydoi={}; bysy={}
for f in glob.glob(C+'*.md'):
    t=open(f,encoding='utf8').read()
    m=re.search(r'^citekey:\s*"?([^"\n]+)',t,re.M)
    if not m: continue
    k=m.group(1); d=re.search(r'^doi:\s*"?([^"\n]+)',t,re.M)
    if d: bydoi[d.group(1).lower().strip()]=k
    km=re.match(r'([a-z\-]+)[A-Z0-9].*?(\d{4})[a-z]?$',k)
    if km: bysy.setdefault((km.group(1).replace('-',''),km.group(2)),[]).append(k)
bysy[('engle','2015')]=['engleEconomicsAquaponics2016']
DOI=re.compile(r'10\.\d{4,9}/[^\s,;|)\]]+')
CITE=re.compile(r"([A-ZÀ-Ž][A-Za-zÀ-ž'\-]+(?: [a-z]{1,3} [A-Z][A-Za-zÀ-ž\-]+)?)(?: et al\.?| (?:&|and) [A-ZÀ-Ž][A-Za-zÀ-ž'\-]+)?,? \(?((?:19|20)\d\d)[a-z]?\)?")
SKIPW={'Table','Figure','Fig','Chapter','Appendix','Section','Previous','Second','Formula','Check','Mean','Cycle','Density','Temperatures','No','In','The','From','Was','Also','Source','Since','Until','Version','Release','Accessed','January','February','March','April','May','June','July','August','September','October','November','December','Brazil','Brasil','Plano','Safra','CEAGESP','IBGE','FAO','USDA','ANTT','ANEEL','ANP','BNDES','NASA','ERA5','ECOCROP','Lei','Decreto','PTAX','BCB','Portaria','Jan','Feb','Mar','Apr','Jun','Jul','Aug','Sep','Sept','Oct','Nov','Dec','Focus','Municipal','Wholesale','Row','Retail','Price','Prices','Annual','Week','Semana','Census','Survey'}
def doi_of(s): 
    m=DOI.search(s or ''); return m.group(0).rstrip('.').lower() if m else None
def cites(text):
    out=[]
    for m in CITE.finditer(text or ''):
        name=m.group(1).split()[0] if ' ' in m.group(1) and m.group(1).split()[1] not in ('da','de','van','von','dos','del') else m.group(1)
        if name in SKIPW: continue
        key=(re.sub(r'[^a-z]','',asc(m.group(1)).lower()),m.group(2))
        ks=bysy.get(key) or bysy.get((re.sub(r'[^a-z]','',asc(name).lower()),m.group(2)))
        out.append((m.group(0).strip(' (),'),ks[0] if ks and len(ks)==1 else None))
    return out
def esc(s): return str(s).replace('|','/').replace('\n',' ').strip()
def fmtval(v):
    if v is None or v=='': return ''
    if isinstance(v,(int,float)) or re.fullmatch(r'-?\d+(\.\d+)?(e-?\d+)?',str(v)):
        x=float(v); 
        if x==int(x) and abs(x)<1e9: return f'{int(x):,}'
        return f'{x:.4g}'
    return esc(v)
def clause(txt):
    txt=txt.strip()
    if txt.startswith('No source found in the folder'): return 'No published source found'
    m=re.match(r'([^:]{1,40}):\s*(.+)',txt)
    if m and re.match(r'(Temperatures?|Wholesale|Retail|Second source|Cycle|Density|Check|Mean|Source|Proxy|Previous|Min/max|Cycle/yield|Cycle/mass|Formula|Also|Row now holds \w+)\b',m.group(1)): txt=m.group(2)
    return re.split(r'[;(—–]| - |: |, optimal',txt)[0].strip().rstrip('.,')[:80]
def host(u):
    m=re.match(r'https?://(?:www\.)?([^/]+)',u); return m.group(1) if m else u
def sources(r):
    src1,l1,src2,l2=r[6],r[7],r[8],r[9]
    links=[];seen=set()
    def add(x):
        if x not in seen: seen.add(x); links.append(x)
    for txt,lk in ((src1,l1),(src2,l2)):
        txt=str(txt or ''); lk=str(lk or '')
        if not txt and not lk: continue
        found=False
        for d in filter(None,[doi_of(lk)]+[x.group(0).rstrip('.').lower() for x in DOI.finditer(txt)]):
            if d in bydoi: add(f'[[{bydoi[d]}\\|{label(bydoi[d])}]]'); found=True
        cs=cites(txt)
        for c,k in cs:
            if k: add(f'[[{k}\\|{label(k)}]]'); found=True
        d=doi_of(lk)
        if d and d not in bydoi:
            nm=next((c for c,k in cs if not k),None) or clause(txt) or 'DOI'
            add(f'[{esc(nm)}](https://doi.org/{d})'); found=True
        elif lk.startswith('http') and not d:
            nm=clause(txt) or host(lk)
            add(f'[{esc(nm)}]({lk})'); found=True
        if not found and txt:
            nm=next((c for c,k in cs if not k),None) or clause(txt)
            if nm: add(esc(nm))
    if not links:
        for c,k in cites(str(r[5] or '')):
            if k: add(f'[[{k}\\|{label(k)}]]')
        if not links: links.append('Calculated in the model')
    return '; '.join(links)
out=['---','title: Model parameters','enableToc: true','unlisted: true','---','',
 'Every input of the bioeconomic model and where its value comes from. Values are those of the model as submitted ([download the Excel model](/aquaponics_npv_model_s1.xlsx), sheet *Parameter_Sources*). Sources link to their paper note on this site when there is one, otherwise to the DOI or web page. Prices are in USD for Votuporanga, São Paulo, Brazil.','']
table=False; n=0; linked=set()
for r in rows:
    r=(r+[None]*11)[:11]
    a=str(r[0] or '').strip()
    rest=[x for x in r[1:] if x not in (None,'')]
    if not a and not rest: continue
    if a in ('How to use this sheet',) : continue
    if re.match(r'\d+[a-z]?\. ',a) and not rest:
        out+=['',f'## {a}','']; table=False; continue
    if not rest:
        if a.startswith(('Every input of the model','Not modelled on purpose')): continue
        out+=['',f'*{esc(a)}*','']; table=False; continue
    if not table:
        out+=['| Parameter | Item | Value | Unit | What it means | Source |','|---|---|---|---|---|---|']; table=True
    s=sources(r); linked.update(re.findall(r'\[\[([^\\\]]+)',s))
    out.append(f'| `{esc(a)}` | {esc(r[2] or "")} | {fmtval(r[3])} | {esc(r[4] or "")} | {esc(r[5] or "")} | {s} |'); n+=1
FIX={'[Row now holds BRAZIL]':'[Neoenergia Elektro tariffs, ANEEL REH 3.510/2025]','[No Brazilian wholesale price for carp]':'[CEAGESP quotations (tilapia price as proxy)]',
 '[No Brazilian wholesale price for African catfish]':'[CEAGESP quotations (tilapia price as proxy)]','[DOI]':'[Source]'}
txt='\n'.join(out)+'\n'
for a,b in FIX.items(): txt=txt.replace(a,b)
txt=re.sub(r'(?<!\\)\$', r'\\$', txt)
out=txt.rstrip('\n').split('\n')
open(C+'model-parameters.md','w',encoding='utf8',newline='\n').write('\n'.join(out)+'\n')
print('parameters',n,'notes linked',len(linked))
