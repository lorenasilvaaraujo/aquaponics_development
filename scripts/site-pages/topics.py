import re
R=lambda p: re.compile(p,re.I)
PERF=R(r'yield|growth|grow|biomass|outperform|outyield|perform|productiv|weight|heav|production|produced|mass|tall|fruits|leaves')
CMP=R(r'hydropon|conventional|soil|than|match|equivalent|similar|converge|approach|comparable|exceed|versus|vs\.?\b|\bHP\b|\bCAP\b|\bDCAP\b|below|above|differ|between (the )?systems|lower|higher|highest|best|least|field crop|control')
THEMES=[
 ('Economics, markets and policy', R(r'econom|profit|cost|financ|price|\bmarkets?\b(?! size)|marketing|consumer|\bNPV\b|\bIRR\b|capital|residual value|interest rate|premium|wholesal|elasticit|household|purchas|demand for|weakness|start-ups|start small|starting small|viab|feasible|unfavourable|RAS outcomes|manuals|revenue|income|economic feasib|feasibility|invest(?!igat)|revenue|labou?r|business|willingness|income|\bROI\b|payback|certif|regulat|policy|education|(?-i:STEM)|province|industriali')),
 ('Environmental impact, water and energy use', R(r'\bLCA\b|life cycle|environment|carbon|emission|footprint|energy|water use|water-use|water consumption|freshwater|evapor|sustainab|discharge|sludge|desalin|N2O|water per|L of water|used (more|less|the least|two|three)[^.]*water|electricity|greenhouse gas|remineral|reverse osmosis|saline (groundwater|aquaponic)|microbial fuel')),
 ('Decoupled and multi-loop systems', R(r'decoupl|multi-?loop|single-loop|two-loop|separat\w* (fish|loop|circuit|compartment)|isolat\w* the plant|independent (circuit|optimi|nutrient)')),
 ('Microbes, biofiltration and plant health', R(r'microb|bacteri|nitrif|biofilt|biofilm|probiotic|PGPM|inocul|pathogen|disease|pest|aphid|fung|Pythium|Bacillus|Chlorella')),
 ('Fish, stocking and feeding', R(r'\bfish (growth|perform|welfare|health|blood|survival|stock|co-culture)|physiological stress|FCR|stocking|tilapia|catfish|trout|\bcarp\b|\bkoi\b|crayfish|prawn|shrimp|\beel\b|perch|feed (dose|rate|conversion|loss)|feeding|fish feed|IMTA|aquatic species|fish-only|aquaculture control|digestib|survival|grow-out|fishmeal|fish oil|insect meal|protein (requirement|level)|diet|barramundi|tambaqui|pangasius|O2/kg|fish yield|fish biomass')),
 ('pH and water chemistry', R(r'\bpH\b|alkalin|buffer|bicarbonate|carbonate|dissolved oxygen|water quality|ammoni|\bTAN\b|\bNH4|nitrite|sodium|salin|\bEC\b|conductiv|struvite|off-flavor|GSM')),
 ('Product quality and food safety', R(r'quality|phytochem|antioxid|polyphenol|phenol|flavon|vitamin|chlorophyll|SPAD|sensory|taste|shelf|food safety|leaf nitrate|tissue nitrate|nitrate accumul|metabolite|essential oil|volatile|nutritional value|carotenoid|proximate|blossom-end')),
 ('Plant yield: aquaponics compared with hydroponics', lambda t: PERF.search(t) and CMP.search(t)),
 ('Nutrients and supplementation', R(r'nutrient|potassium|phosph|nitrate|nitrogen|iron|\bFe\b|calcium|magnes|micronutr|supplement|fertili|deficien|urea|mineral|chelat|biostimul|uptake|tissue|\bK\b|copper|zinc|manganese|boron|fulvic|effluent')),
 ('Climate, light and greenhouse', R(r'light|LED|photoperiod|\bDLI\b|radiation|shad|greenhouse|season|climate|latitude|temperature|cool|heat|winter|summer|\bCEA\b|etiolat')),
 ('System design, media and sizing', R(r'design|siz|ratio|PFRM|plant-to-fish|fish-to-plant|media|medium|substrate|raft|\bNFT\b|DWC|deep water|grow bed|flow|retention|density|spacing|scale|commercial|wetland|biofloc|FLOCponic|bioponic|vertical|gravel|channel')),
 ('Modelling, sensing and research methods', R(r'model|simulat|optimi[sz]|meta-?analy|heterogen|review|bibliometric|disentangle|confound')),
 ('Plant growth and physiology', R(r'.')),
]
def theme(text):
    for n,r in THEMES:
        if (r(text) if callable(r) else r.search(text)): return n
    return 'Other'
