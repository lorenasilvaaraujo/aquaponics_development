---
title: "Let-Us Investigate; A Meta-Analysis of Influencing Factors on Lettuce Crop Yields within Controlled-Environment Agriculture Systems"
citekey: "gargaroLetUsInvestigate2023"
year: 2023
type: meta-analysis
doi: "10.3390/plants12142623"
url: "https://doi.org/10.3390/plants12142623"
trials: 0
tags:
  - Type/Meta-analysis
  - Region/Global
---

# Let-Us Investigate; A Meta-Analysis of Influencing Factors on Lettuce Crop Yields within Controlled-Environment Agriculture Systems

## Metadata
* **Cite key:** gargaroLetUsInvestigate2023
* **Item type:** Journal Article
* **Authors:** [[M. Gargaro]], [[R.J. Murphy]], [[Z.M. Harris]]
* **Affiliation:** Centre for Environment and Sustainability, University of Surrey, Guildford GU2 7XH, UK
* **Journal:** Plants 12(14) (2023) 2623
* **Date:** 07/2023
* **DOI:** [10.3390/plants12142623](https://doi.org/10.3390/plants12142623)
* **Funding:** Z.M.H. was funded by NERC (NE/R013314/2).
* **URL:** https://doi.org/10.3390/plants12142623

## Abstract

Climate change-related impacts have hampered the productivity of agricultural lands in recent times, affecting food security globally. Novel technology-based agricultural production systems such as controlled-environment agriculture (CEA) are a way to reduce the impact of climatic variation and pests that harm current global crop production and ensure consistent crop development. These systems often use artificial lighting and soilless mediums to produce crops. This meta-analysis has investigated the key influencing factors on crop production within these systems, using previous studies on lettuce (the most cultivated crop in these systems) to understand what affects yield within CEA. This analysis has found that on average, CEA systems yield twice that of field-based agriculture (3.68 kg m−2 vs. 1.88 kg m−2), with the most influencing factors being the variety of cultivars grown, the season, the nutrient delivery method, and the lighting type. The cultivation time for this study was 40 days, with 94% of papers having trial periods of 70 days or less, much lower than field-based agriculture (60–120 days). Vertical farming (stacked vertical CEA cultivation) studies were found to especially drive up yield per area (6.88 kg m−2). The results of this meta-analysis are useful for starting to understand the key influencing factors on CEA growth and highlight the breadth of research ongoing in the CEA industry.

## Summary

The authors ran a PRISMA-style systematic search across four databases (42,260 records) to build a dataset of lettuce-in-CEA yield studies, ending with 121 papers and 979 extracted observations. Using random-effects meta-analysis (R, `meta`/`metafor` packages, REML), they pooled a global yield estimate for CEA lettuce and compared it against FAO field-lettuce yield, then ran subgroup analyses and meta-regression on lettuce variety, building type, season, lighting type, nutrient/watering system, and time-to-harvest to see which factors best explain the very high between-study heterogeneity (I² = 100%). They found CEA lettuce yields roughly double field yields, that vertical farming and aquaponic nutrient delivery produce the highest per-area yields of any subgroup, and that nutrient delivery system, season, cultivar, and lighting type formed the best-fit AIC model explaining heterogeneity. The paper is explicit that high heterogeneity limits how far single point estimates (e.g. the 6.73 kg m⁻² aquaponic figure) should be trusted, and flags major evidence gaps for aeroponics (only 10 usable observations from one study). It closes with a call for more standardised reporting of variance/error terms in primary CEA yield studies, since data-quality issues forced exclusion of over 100 of the ~233 initially eligible papers.

---

> [!info] Experiment data
> - **Location:** Global systematic review; primary studies from 36 nations, Italy (n=199 observations), USA (n=160), China (n=137) most represented
> - **Design:** PRISMA systematic search (Science Direct, Web of Science, Scopus, MDPI, 2009–2022) + random-effects meta-analysis + subgroup analysis + meta-regression + AIC model selection
> - **Duration:** Search covered publications 2009–2022 (12 Feb 2022 acceptance cutoff); mean cultivation time-to-harvest across pooled studies was 40 days (abstract) / 40.4 days (§3.2.1)
> - **Organisms:** [[Lettuce (Lactuca sativa)]] — variety groups: butterhead, batavia, iceberg, looseleaf, multileaf, cos, other
> - **Statistics:** Random-effects model (inverse-variance weighting, REML for Tau²), heterogeneity via Cochrane's Q and I², meta-regression (mixed-effects model) for continuous/categorical moderators, AIC for model selection; R v4.1.2, `meta` and `metafor` packages, effect sizes via `METAMEAN`
> - **[[Yield]]:** Global pooled mean 3.68 kg m⁻², 95% CI (3.38–3.98) ** vs. FAO field-lettuce benchmark 1.88 kg m⁻² (1.8773 kg m⁻² precise, §3.1) *[secondary, cites FAOSTAT]*
> - **[[Yield]]:** Vertical farming subgroup 6.88 kg m⁻² (n=144)
> - **[[Yield]]:** Nutrient/watering-system subgroup — aquaponics 6.73 kg m⁻² (n=50), soilless culture 5.70 kg m⁻² (n=38), hydroponics 3.43 kg m⁻² (n=881), aeroponics 2.40 kg m⁻² (n=10, one study only)
> - **[[Yield]]:** Watering/nutrient technology subgroup — Ebb & Flow 8.12 kg m⁻², Deep Water Culture 7.36 kg m⁻²
> - **[[Yield]]:** Variety subgroup — iceberg highest (7.45 kg m⁻², n=41, 41 days to harvest), looseleaf lowest (2.58 kg m⁻², n=266, 37 days to harvest)
> - **[[Yield]]:** Building-type subgroup — greenhouse 5.11 kg m⁻² (n=415), outdoor covered/polytunnel 3.28 kg m⁻² (n=19), controlled-environment space 2.65 kg m⁻² (n=508, lowest)
> - **[[Yield]]:** Season subgroup — winter 8.93 kg m⁻² (highest), spring 5.11, summer 3.95, autumn 3.43 kg m⁻² (n=417 total)
> - **Model fit:** Best-fit AIC model (season × nutrient delivery × cultivar × lighting interaction) carried 69% of cumulative model weight, R²=82.28%; nutrient delivery system identified as single most influential moderator (removing it roughly halves R²)

---

## Aquaponics vs. hydroponics yield comparison

**This paper:** Aquaponics was the highest-yielding overall watering/nutrient-delivery category in the pooled analysis (6.73 kg m⁻², n=50 observations), ahead of soilless culture (5.70 kg m⁻², n=38) and hydroponics (3.43 kg m⁻², n=881, ~90% of all observations). The authors describe this as "a nearly 100% increase in yield between the two technologies" (p.13) and attribute it to organic nutrient supplementation from aquaculture effluent allowing comparable or better yields at lower nutrient concentration, EC, and pH than standard hydroponic solutions. They caution this is based on a small fraction of total observations (n=50/967) drawn from a handful of underlying aquaponic-lettuce studies, so the 6.73 kg m⁻² figure is a pooled estimate across a thin evidence base, not a robust population parameter.

**Compared with:**
- [[Monsees Suhl Paul Kloas Dannehl Wurtz 2019]] — decoupled aquaponic lettuce (Salanova) matching conventional hydroponic yield/quality with drastically lower GHG emissions and up to 63% fertiliser savings (ref [29], cited p.13).

## Vertical farming and building type

**This paper:** Vertical (stacked) systems pooled to 6.88 kg m⁻² (n=144), more than 3.5× the FAO field benchmark and considerably higher than the 3.68 kg m⁻² global CEA pooled mean, though the authors note many of the underlying studies used only two-layer growth chambers, understating commercial vertical-farm potential. Greenhouses were the highest-yielding *building type* subgroup (5.11 kg m⁻², n=415), attributed partly to 81% of greenhouse studies being sited in "high-sun" locations; counter-intuitively, purpose-built "controlled environment" spaces were the *lowest*-yielding building type (2.65 kg m⁻², n=508) — the authors attribute this to that subgroup being dominated by the four lowest-yielding lettuce varieties (88% of trials) and shorter-than-average trial durations (35.5 vs 40.4 days).

**Compared with:**
- [[Touliatos Dodd McAinsh 2016]] — side-by-side vertical vs. horizontal hydroponic lettuce trial, cited repeatedly (ref [17]) as the paper's key illustrative case: vertical yield per occupied floor area ~14× higher than horizontal (95 kg m⁻² vs. 6.9 kg m⁻²) despite lower per-plant shoot fresh weight. *[secondary, cites Touliatos et al. 2016]*

## Time, lighting, and other moderators

**This paper:** Time-to-harvest showed only a mild positive correlation with yield (Pearson r=0.38) and explained ~15% of heterogeneity; mean time-to-harvest was 40 days (40.4 days in §3.2.1), with 94% of pooled studies ≤70 days — much shorter than the 60–120 day field-lettuce benchmark cited from a University of Arizona extension source [13]. Lighting type showed only a weak relationship with yield (~12% of heterogeneity): "artificial AND supplementary" lighting pooled highest (6.02 kg m⁻², n=5, one study) but natural lighting alone was very close (5.68 kg m⁻², n=378) with a far larger evidence base; the authors explicitly discount the artificial+supplementary result given n=5. Season and time interaction jointly explained ~37% of heterogeneity — the largest single moderator interaction reported. Nutrient delivery system was identified via AIC removal as the single most influential moderator overall (removing it "almost halv[es]" R²).

**Compared with:**
- [[Frasetya Harisman Ramdaniah 2021]] — nutrient formulation effects on lettuce growth (ref [57]), cited on marketable lettuce quality.
- [[Casey Freeman Francis Brychkova McKeown Spillane Bezrukov Zaworotko Styles 2022]] — comparative LCA of hydroponic CEA vs. field lettuce supply chains (ref [58]), cited for CO2-eq figures (17.8 kg CO2-eq/kg lettuce for non-renewable-powered CEA vs. 10 kg CO2-eq/kg for air-freighted field lettuce; 0.48 kg CO2-eq/kg for renewable-powered closed systems accounting for land-use carbon opportunity). *[secondary, cites Casey et al. 2022]*

