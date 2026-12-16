"""Short summaries shown in a coloured box under each topic heading of the
claims and research-needs pages. Written by reading the items of each topic;
re-read them when the notes change a lot. {papers} is filled in with the
number of papers in the topic; the yield-comparison counts come from
data/yield_direction.json (one direction per paper, judged from its note)."""
import json, os
from paths import DATA

CLAIMS = {
'Economics, markets and policy':
 "{papers} papers. Profitability is the main question, and the answers differ. Feasibility studies of one farm in one setting often find a positive NPV, while surveys and case studies report that many commercial farms are not profitable or only marginally so. Labour is most often the largest operating cost, plants bring in most of the revenue, and results are most sensitive to the produce price. Larger farms tend to have lower unit costs. Evidence on a price premium is mixed: some consumer surveys find willingness to pay more, but bidding experiments found the aquaponic label did not raise bids. Where both were costed, hydroponics was usually more profitable than aquaponics at equal prices.",
'Environmental impact, water and energy use':
 "{papers} papers. Aquaponics recovers feed nutrients that a stand-alone fish farm would discharge and cuts mineral fertiliser use. Whether it beats hydroponics on environmental impact depends on the functional unit, the water discharge assumed and the energy source. Electricity for heating, cooling, oxygen and lighting is the main impact in most life cycle assessments. Water-use results disagree: some trials found aquaponics used less water than hydroponics, others two to three times more.",
'Decoupled and multi-loop systems':
 "{papers} papers. Most say decoupling lets fish and plant conditions (pH, nutrients) be set separately. With fertiliser added to the plant loop, decoupled aquaponics yields as much as hydroponics, sometimes more, while using less fertiliser. Without supplements its solution is short of phosphorus, potassium and iron and yields less. Mineral fertiliser remains the main nutrient source in these systems.",
'Microbes, biofiltration and plant health':
 "{papers} papers. Nitrification works best at pH 7 or above, higher than most plants prefer, so many systems run at a compromise near pH 7. Plants and raft tanks can take over part of the biofiltration. Microbes and dissolved organic matter in fish water are proposed as reasons plants sometimes grow better than the nutrient levels predict, but trials with sterilised water gave mixed results. Chemical pesticides cannot be used, so pest control has to be biological or physical. Where food safety was checked, no added microbial risk was found.",
'Fish, stocking and feeding':
 "{papers} papers. Fish usually grow as well in aquaponics as in a fish-only system, with similar feed conversion; coupling rarely harms the fish. Tilapia is the most common species. Stocking density and feeding rate set the nutrient supply to the plants; the usual guide is the UVI feed rate ratio of about 60–100 g of feed per m² of plants per day. Many items are fish-nutrition background: protein needs by size, and replacing fishmeal with plant or insect protein.",
'pH and water chemistry':
 "{papers} papers. pH is the central conflict: plants prefer about 5.5–6.5, nitrifying bacteria and fish 7 or higher. Raising a mineral solution to pH 7 cuts lettuce growth, while fish water at pH 7 often does better than mineral solution at the same pH. Aquaponic water has a much lower EC than hydroponic solution, and sodium and chloride build up from feed, bases used for pH control and make-up water. Low alkalinity makes pH unstable.",
'Product quality and food safety':
 "{papers} papers. Most find aquaponic produce comparable in quality to hydroponic produce, often with less leaf nitrate and sometimes more antioxidants or phenolics, which several papers link to mild nutrient stress. Chlorophyll is sometimes lower in aquaponics because of iron or nitrogen shortage. Cultivar and harvest stage often matter more than the growing system. One sensory test rated greenhouse aquaponic lettuce below soil-grown lettuce.",
'Nutrients and supplementation':
 "{papers} papers. The most consistent finding: fish water alone is short of potassium, phosphorus and iron, and often calcium, magnesium and manganese, compared with hydroponic solutions. Adding these, to the water or as a foliar spray, closes most of the yield gap. Leaf nutrient levels often stay within sufficiency ranges even when solution concentrations are low. Which nutrient limits first differs by crop and system.",
'Climate, light and greenhouse':
 "{papers} papers. Light is the main driver of greenhouse yield: 1% less light gives about 0.5–1% less yield. Heat above about 30 °C harms fruit set and leafy growth, and root-zone temperature can be managed apart from air temperature. Heating the fish water in cold climates and cooling in hot ones are large energy items. Production efficiency is higher at low latitudes with less seasonal variation.",
'System design, media and sizing':
 "{papers} papers. The fish and plant parts have to be sized to each other; the UVI system used about 7 m² of plant area per m² of fish tank. Comparisons of hydroponic subsystems (NFT, raft, media beds, vertical walls) find different winners for different crops, and the subsystem design can matter more than whether the water comes from fish. Solids on roots are a problem in biofloc aquaponics.",
'Modelling, sensing and research methods':
 "{papers} papers, mostly on sensing and control: image-based growth measurement, sensor networks and model-based climate control. Meta-analyses note high variation between studies and poor reporting of variance.",
'Plant growth and physiology':
 "{papers} papers. Cultivar choice changes how well a crop does in aquaponics, sometimes more than the system itself. Aquaponic plants short of nutrients scale back photosynthesis rather than being damaged.",
}

YIELD = 'Plant yield: aquaponics compared with hydroponics'

def yield_summary(keys):
    d = json.load(open(os.path.join(DATA, 'yield_direction.json'), encoding='utf8'))
    keys = set(keys)
    e, l, m = (len(keys & set(d[x])) for x in ('equal_or_higher', 'lower', 'depends'))
    return (f"Of the {e+l+m} papers here that compare aquaponic and hydroponic (or mineral-fertilised) yield directly, "
            f"**{e} report equal or higher yield in aquaponics**, **{l} report lower yield**, and **{m} find it depends** "
            "on supplementation, system age, crop or cultivar. Lower yields are mostly linked to unsupplemented fish water "
            "(short of potassium, phosphorus and iron) and to young systems; supplemented and decoupled aquaponics usually "
            "matches hydroponics. Several papers say fruiting crops are harder to match than leafy greens and herbs. "
            f"The other {len(keys)-e-l-m} papers in this topic report yields without a direct comparison.")

RESEARCH = {
'Economics, markets and policy':
 "The most frequent request: economic studies at commercial scale with real costs and returns, plus better certification and labelling routes for aquaponic products.",
'Environmental impact, water and energy use':
 "Life cycle assessments, lower energy and water use, and turning fish sludge into plant fertiliser are the main requests.",
'Longer, larger and broader trials':
 "Many trials were short and small. Authors ask for multi-cycle, year-round and commercial-scale trials to test long-term stability and nutrient build-up.",
'Decoupled and multi-loop systems':
 "More direct comparisons of decoupled aquaponics with hydroponics and with coupled systems, and standard rules for adjusting nutrients in the plant loop.",
'Microbes, biofiltration and plant health':
 "Which microbes live in the root zone and biofilter, how they change as a system matures, how they affect plant growth, and the disease and food-safety risks between fish and plants.",
'Fish, stocking and feeding':
 "Fish feeds designed for aquaponics (less fishmeal, protein and phosphorus; more of the nutrients plants lack), and stocking and feeding rates matched to plant needs.",
'pH and water chemistry':
 "Ways to control pH without adding sodium, and safe limits for sodium, chloride and sulphate building up in long-running systems.",
'Product quality and food safety':
 "Sensory, nutritional and safety data for aquaponic produce, and quality standards as a basis for commercial sales.",
'Plant yield: aquaponics compared with hydroponics':
 "Few requests here: the nutrient response of each crop in aquaponics, and how the solids-removal method affects plant performance.",
'Nutrients and supplementation':
 "The largest group: rules for supplementation (which nutrient, how much, when), feeds formulated to match plant needs, and continuous monitoring of nutrients in the water.",
'Climate, light and greenhouse':
 "Year-round and seasonal trials, and system designs matched to the local climate, light and heating.",
'System design, media and sizing':
 "Design coefficients such as the fish-to-plant ratio for each crop, better grow-bed and substrate designs, and data from commercial-scale systems.",
'Modelling, sensing and research methods':
 "Models and controllers validated on real systems, better sensors, and reporting of variance so studies can be pooled.",
'Crops, cultivars and plant growth':
 "More cultivars and species, and the effect of seedling age and planting density.",
}

def box(text):
    return ['> [!summary] In short', '> ' + text, '']
