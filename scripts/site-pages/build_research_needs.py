import re,os,sys,json,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from topics import theme,THEMES; from names import label
from paths import CONTENT as C
from zotero_notes import collect
from summaries import RESEARCH,box
rows=collect()
NONE=re.compile(r'^(None|No (further|future|specific)|Not stated|Nothing|Not read)',re.I)
SCALE=re.compile(r'longer|larger|long-term|long term|multi-?season|multi-?year|several (seasons|cycles|years)|replicat|commercial scale|pilot|full scale|validate|other (plants|crops|fish|species|system|cultivar|nutrient)|more (crops|species|cultivars)|different (crops|species|fish|plants|cultivars|systems)|wider range|scale-up|scaling',re.I)
EXTRA=[('Microbes, biofiltration and plant health',re.compile(r'microorganism|rhizobiome|omics|keystone|sterilis|organic compounds|growth promot|acute stress',re.I)),
 ('Fish, stocking and feeding',re.compile(r'fish biomass|plant.fish|fish species|crop and fish',re.I)),
 ('System design, media and sizing',re.compile(r'fouling|backwash|solids|recirculation|BFT|HBFT|complete, working systems|hydroponic systems$',re.I)),
 ('Modelling, sensing and research methods',re.compile(r'sensor|controller|occlusion|variance|standard deviation|measures of yield|non-invasive|hydrology|carrying capacity',re.I)),
 ('Economics, markets and policy',re.compile(r'subsid|credit|alliance|training|manual for farmers|Brazilian conditions|local conditions|each location|imported goods|multidisciplinary',re.I))]
RO={'Measure chloride as well as sodium':'pH and water chemistry','Root mass and nutrient content of leaves':'Nutrients and supplementation','The best ratio of fish to vegetable production':'System design, media and sizing','Monitor survival and growth of nursery seedlings':'Plant growth and physiology','Test planting densities above 380':'Plant growth and physiology','Transplant older seedlings':'Plant growth and physiology','Supplement aquaponic solution to reach marketable':'Nutrients and supplementation','Investigate fruit acidity':'Product quality and food safety',
'Investigate more plants to find':'Nutrients and supplementation','Whether batch culture of basil':'Plant growth and physiology',
'Test HFS above 15%':'System design, media and sizing','For designer diets':'Fish, stocking and feeding','Bioponics with DCAP':'Nutrients and supplementation',
'Treat and reuse the water and solids':'Environmental impact, water and energy use','Off-flavour compounds':'Product quality and food safety',
'Alkalising materials':'pH and water chemistry','Cultivar- and rootzone-specific salt':'pH and water chemistry','Test systems with higher recirculation, where salts':'pH and water chemistry',
'Public credit or subsidy':'Economics, markets and policy','Choose crops with lower light':'Climate, light and greenhouse',
'Larger fish units and higher-value species':'Economics, markets and policy','Longer and larger-scale experiments':'Longer, larger and broader trials','Pilot studies with other indigenous':'Longer, larger and broader trials'}
def ROV(l):
    for k,v in RO.items():
        if l.startswith(k): return v
# 1) put back missing sections in converted notes
fixed=[]
for r in rows:
    k=r['key']
    if not (k and r['converted'] and r['nxt']): continue
    items=[l for l in re.findall(r'(?m)^- .*',r['nxt']) if not NONE.match(l[2:])]
    if not items: continue
    p=C+k+'.md'; t=open(p,encoding='utf8').read()
    if '## Next research needs' in t: continue
    sec='\n## Next research needs (stated by the authors)\n\n'+'\n'.join(items)+'\n'
    if '\n## Related notes' in t: t=t.replace('\n## Related notes',sec+'\n## Related notes',1)
    elif '\n## Data Tables' in t: t=t.replace('\n## Data Tables',sec+'\n## Data Tables',1)
    else: t=t.rstrip('\n')+'\n'+sec
    open(p,'w',encoding='utf8',newline='\n').write(t); fixed.append(k)
print('sections added',len(fixed),fixed)
# 2) build page
by=collections.defaultdict(list); papers=set()
for r in rows:
    k=r['key']
    if not k or not r['nxt']: continue
    for l in re.findall(r'(?m)^- (.*)',r['nxt']):
        l=l.strip()
        if not l or NONE.match(l): continue
        th=ROV(l) or theme(l)
        if th.startswith('Plant growth') and not ROV(l):
            for n2,rx in EXTRA:
                if rx.search(l): th=n2; break
        if ROV(l) or th.startswith('Economics') or th.startswith('Environmental'): pass
        elif SCALE.search(l): th='Longer, larger and broader trials'
        by[th].append((l,k)); papers.add(k)
order=[n for n,_ in THEMES]; order.insert(2,'Longer, larger and broader trials'); order.append('Other'); order=[('Crops, cultivars and plant growth' if o=='Plant growth and physiology' else o) for o in order]; by['Crops, cultivars and plant growth']=by.pop('Plant growth and physiology',[])
out=['---','title: Next research needs','enableToc: true','unlisted: true','---','',
 f'What the authors of {len(papers)} papers say still needs to be researched, grouped by topic. Each item is the authors\' own statement, paraphrased, and links to the paper it comes from. Page numbers refer to the paper.','']
n_items=0
for n in order:
    if not by.get(n): continue
    out+=[f'## {n}','']
    if n in RESEARCH: out+=box(RESEARCH[n])
    for l,k in sorted(by[n],key=lambda x:x[0].lower()):
        l=l.rstrip(); l=l[:-1] if l.endswith('.') else l
        out.append(f'- {l} ([[{k}|{label(k)}]])'); n_items+=1
    out.append('')
open(C+'research-needs.md','w',encoding='utf8',newline='\n').write('\n'.join(out))
print('items',n_items,'papers',len(papers))
for n in order: print(n,len(by.get(n,[])))
