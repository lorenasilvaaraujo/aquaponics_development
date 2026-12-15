import re,os
from paths import CONTENT as C
_cache={}
def label(k):
    if k in _cache: return _cache[k]
    t=open(C+k+'.md',encoding='utf8').read()
    year=(re.search(r'^year:\s*(\d{4})',t,re.M) or [0,''])[1]
    m=re.search(r'^\* \*\*Authors?:\*\*\s*(.+)$',t,re.M)
    lab=None
    if m:
        auth=[a.strip() for a in re.split(r',\s*(?=\[\[|[A-Z])|;\s*',re.sub(r'\[\[([^\]|]+)(\|[^\]]*)?\]\]',r'\1',m.group(1))) if a.strip()]
        # names like "M. Abbey", "Daniel Vandam", "Carole R Engle"
        names=re.findall(r'\[\[([^\]|]+)',m.group(1)) or auth
        first=names[0].strip()
        if ',' in first: sur=first.split(',')[0]
        else:
            parts=first.split(); sur=parts[-1] if parts else first
            # keep particles: "da Silva", "de Villiers", "van ..."
            if len(parts)>=2 and parts[-2].lower() in ('da','de','van','von','del','dos','di','le','la'): sur=parts[-2]+' '+parts[-1]
            if sur.isupper() and len(sur)<=3 and len(parts)>1: sur=parts[0]   # "Silva EDB" style
        n=len(names)
        lab=f"{sur}{' et al.' if n>2 else (' & '+names[1].split()[-1] if n==2 else '')} {year}".strip()
    if not lab:
        m=re.match(r'([a-z\-]+)[A-Z]',k); lab=f"{m.group(1).title() if m else k} {year}"
    lab=re.sub(r'\b(De|Da|Van|Von|Del|Di) ([a-zà-ž])',lambda m:m.group(1)+' '+m.group(2).upper(),lab)
    _cache[k]=lab; return lab
