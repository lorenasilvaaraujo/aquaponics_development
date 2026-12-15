import re,os,json,glob,unicodedata
import sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from paths import CONTENT as C, ZOTERO_NOTES as Z, DATA
def norm(s): return re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip()
site={}
for f in glob.glob(C+'*.md'):
    t=open(f,encoding='utf8').read()
    m=re.search(r'^citekey:\s*"?([^"\n]+)',t,re.M)
    if not m: continue
    title=re.search(r'^title:\s*"?(.*?)"?\s*$',t,re.M).group(1)
    doi=(re.search(r'^doi:\s*"?([^"\n]*)',t,re.M) or [None,''])[1].lower().strip()
    site[m.group(1)]=dict(title=title,doi=doi,file=os.path.basename(f),text=t)
bydoi={v['doi']:k for k,v in site.items() if v['doi']}
bytitle={norm(v['title'])[:70]:k for k,v in site.items()}
_m=json.load(open(os.path.join(DATA,'zotero_site_map.json'),encoding='utf8'))
zmap=_m['map']
conv={f:zmap.get(f) for f in _m['converted']}
def stated(text):
    m=re.search(r'\*\*Stated by the authors\*\*[^\n]*\n(.*?)(?=\n\*\*My reading\*\*|\Z)',text,re.S)
    return m.group(1).strip() if m else ''
def sections(body):
    out={}
    for part in re.split(r'(?m)^(?=## )',body):
        m=re.match(r'## (.*)\n',part)
        if m: out[m.group(1).strip()]=part[m.end():].strip()
    return out
def collect():
    rows=[]
    for f in sorted(os.listdir(Z)):
        if not f.endswith('.md'): continue
        raw=open(Z+f,encoding='utf8').read()
        m=re.match(r'---\n(.*?)\n---\n',raw,re.S)
        if not m: continue
        fm,body=m.group(1),raw[m.end():]
        doi=(re.search(r'^doi:\s*"?([^"\n]*)',fm,re.M) or [None,''])[1].lower().strip()
        title=(re.search(r'^title:\s*"?(.*?)"?\s*$',fm,re.M) or [None,''])[1]
        key=(bydoi.get(doi) if doi else None) or conv.get(f) or zmap.get(f) or bytitle.get(norm(title)[:70])
        alt=conv.get(f) or zmap.get(f)
        if alt and key!=alt: print('CONFLICT',f[:60],'map:',alt,'doi:',key)
        if key not in site: key=None
        sec=sections(body)
        lim=stated(sec.get('Limitations','')); nxt=stated(sec.get('Next research needs',''))
        tags=re.findall(r'^  - (topic/[^\n]+)',fm,re.M)
        rows.append(dict(file=f,key=key,converted=f in conv,lim=lim,nxt=nxt,topics=tags,year=(re.search(r'^year:\s*(\S+)',fm,re.M) or [0,''])[1],authors=re.findall(r'^  - "([^"]+)"',fm.split('year:')[0],re.M)))
    return rows

if __name__=='__main__':
    rows=collect()
    onsite=[r for r in rows if r['key']]
    print('zotero notes',len(rows),'on site',len(onsite),'site notes',len(site))
    print('with stated research needs (on site):',sum(1 for r in onsite if r['nxt'] and not re.match(r'(- )?None',r['nxt'])))
    miss_lim=[r for r in onsite if r['converted'] and r['lim'] and '## Limitations (stated' not in site[r['key']]['text'] and not re.match(r'(- )?None',r['lim'])]
    miss_nxt=[r for r in onsite if r['converted'] and r['nxt'] and '## Next research needs' not in site[r['key']]['text'] and not re.match(r'(- )?None',r['nxt'])]
    print('converted notes missing limitations:',len(miss_lim),' missing research needs:',len(miss_nxt))
    items=sum(len(re.findall(r'(?m)^- ',r['nxt'])) for r in onsite)
    print('research items',items)
