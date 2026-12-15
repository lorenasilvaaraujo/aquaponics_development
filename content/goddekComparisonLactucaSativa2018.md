---
title: "Comparison of Lactuca sativa growth performance in conventional and RAS-based hydroponic systems"
citekey: "goddekComparisonLactucaSativa2018"
year: 2018
type: quasi-experiment
doi: "10.1007/s10499-018-0293-8"
url: "https://doi.org/10.1007/s10499-018-0293-8"
trials: 1
tags:
  - Type/Quasi-experiment
  - Region/Europe
  - Plant/Lettuce
---

# Comparison of Lactuca sativa growth performance in conventional and RAS-based hydroponic systems

## Metadata
* **Cite key:** goddekComparisonLactucaSativa2018
* **Item type:** Journal Article
* **Authors:** [[S. Goddek]], [[T. Vermeulen]]
* **Affiliation:** Biobased Chemistry & Technology, Wageningen University & Research, P.O. Box 17, 6700 AA Wageningen, The Netherlands (Goddek); Greenhouse Horticulture, Wageningen University & Research, P.O. Box 20, 2665 ZG Bleiswijk, The Netherlands (Vermeulen)
* **Journal:** Aquaculture International 26 (2018) 1377-1386
* **Date:** 12/2018
* **DOI:** [10.1007/s10499-018-0293-8](https://doi.org/10.1007/s10499-018-0293-8)
* **Funding:** Aquaponik Manufaktur GmbH and the Dutch ministry of Economic Affairs
* **URL:** https://doi.org/10.1007/s10499-018-0293-8

## Abstract

A recent study related to aquaponics has shown that hydroponic lettuce grown in aquaculture-derived supplemented water grew significantly better than lettuce grown in a conventional hydroponic system. The principal objective of this study was to verify this finding in a larger setup. Even though the aquaculture water that was added to the aquaculture-based hydroponic system contained relatively high amounts of sodium, we were still able to observe an enhanced growth performance of the lettuce in that system compared to the lettuce grown in the conventional hydroponic nutrient solution. The lettuce final fresh weight was 7.9%, and its final dry weight even 33.2% higher than the one of the hydroponic control.

## Summary

The authors compared lettuce (cv. Cosmopolia, butterhead type) grown in two parallel NFT systems in a Bleiswijk (NL) greenhouse over a warm August-October 2016 season: one filled continuously with rain water ("conventional hydroponic," HP) and one filled with 30% water from a separate, pre-existing carp RAS system plus 70% rain water ("RAS-based hydroponic," RAS), both dosed daily with the same commercial nutrient solution and held at the same target EC and pH. This design directly follows up on Delaide et al. (2016), which reported a ~40% aquaponic yield advantage over hydroponics, and aims to test whether that advantage holds at a larger scale. Despite the RAS water carrying significantly more sodium (confirmed by a Kolmogorov-Smirnov test on the Na+ distributions), the RAS-fed lettuce still out-yielded the HP control: 7.9% higher fresh weight (n=20, ANOVA p=0.016) and a reported 33.2% higher dry weight (n=2 pooled samples, ANOVA p=0.280, not significant). Leaf tissue analysis (n=2) showed higher K, Na, Ca, Mg and P uptake but lower Zn and Mo uptake in the RAS-fed plants, and sodium did not accumulate in the RAS system to the degree the authors expected, which they tentatively attribute to increased plant uptake or a possible microbial interaction in the rhizosphere. The authors frame the result as broadly consistent with, though smaller in magnitude than, Delaide et al. (2016), and explicitly note the study's own lack of true system-level replication.

---

> [!info] Experiment data
> - **Location:** Plastic tunnel greenhouse, Bleiswijk, The Netherlands.
> - **Design:** Two parallel NFT systems (16 gullies of 7.7 m each, 2 blocks of 8 rows, cross-over drip irrigation, 250 L recirculation container each): one "conventional hydroponic" (HP, filled with rain water) and one "RAS-based hydroponic" (RAS, filled with 30% carp-RAS water + 70% rain water, +40 L RAS water added to the sump every 2 weeks). Both dosed daily with the same General Hydroponics nutrient solution (FloraMicro:FloraGrow:FloraBloom, 3:2:1) and held at EC ~1800 uS/cm and pH 5.0-6.0. Not independently replicated at the system level — one HP system and one RAS system, each servicing many gullies/plants (the authors' own caveat, see Opinion above).
> - **Replicates / n:** n=20 individually weighed shoots per system (fresh weight, Table 3); n=2 pooled samples per system (dry weight, Table 3, and leaf mineral content, Table 4); n=7 water samples per system (Tables 1-2).
> - **Duration:** 7 weeks (49 days) from transplant (23 Aug 2016) to harvest (11 Oct 2016).
> - **Organisms:** [[Lactuca sativa]] (butterhead lettuce, cv. Cosmopolia, RZ). No fish were grown as part of this study; RAS water was sourced from a separate, pre-existing carp RAS system in Wageningen.
> - **Statistics:** ANOVA in R (R Core Team 2013); two-sample Kolmogorov-Smirnov test on Na+ concentration distributions (D=0.857, p=0.01); principal component analysis of leaf nutrient composition in Genstat.
> - **Fresh weight:** HP 286.83 +/- 47.78 g/plant vs RAS 309.48 +/- 32.96 g/plant, ANOVA p=0.016 (n=20) (RAS 7.9% higher).

---

## Sodium behaviour

**This paper:** RAS water itself carried 8.62 +/- 2.37 mmol/L Na+ (Table 1, n=7), versus system-water means of HP 0.49 +/- 0.59 vs RAS 3.07 +/- 3.08 mmol/L Na+ (Table 2, n=7, ANOVA p=0.049 — the only water-panel parameter reaching significance). A two-sample KS test on the underlying Na+ distributions gave D=0.857, p=0.01. Despite repeated RAS-water additions, sodium in the RAS system did not accumulate to the degree the authors expected (Fig. 5); they suggest increased plant uptake as a partial explanation, calculating modelled uptake concentrations (Penman-Monteith evapotranspiration) of 0.04 mmol/L (HP) and 0.21 mmol/L (RAS), both below the 0.5-0.8 mmol/L uptake range reported elsewhere for high-sodium nutrient solutions (Sonneveld and Voogt 2009).

**Compared with:**
- [[Sonneveld and Voogt 2009]] — reports Na+ uptake concentrations of 0.5-0.8 mmol/L under high-sodium nutrient solutions, used as a benchmark for this paper's own calculated uptake figures.
- [[Mayak et al. 2004]] — plant growth-promoting bacteria conferring salt-stress resistance in tomato, cited as a possible (untested) mechanism for the RAS-water lettuce's enhanced growth despite higher sodium.

## Leaf nutrient composition and growth stage

**This paper:** Leaf tissue analysis (ICP-OES, Table 4, n=2 pooled samples per system) showed significantly higher K+, Na+, Ca2+, Mg2+ and Mn2+ in RAS-fed lettuce, significantly lower Zn2+ and Mo6+, and no significant difference in total N, P, Fe2+, B, or Cu2+. A PCA (Fig. 6) grouped the macronutrients (P, Mg, Ca, Na, K) with the RAS-system samples and the micronutrients (Cu, B, Mo, Zn) with the HP-system samples, with Fe and N behaving as comparatively independent variables. Separately, at harvest the RAS-system lettuce had reached the heading growth stage while the HP-system lettuce was still at the earlier cupping stage (Fig. 4) — a qualitative, non-tabulated observation.

**Compared with:**
- [[Suhl et al. 2016]] — Advanced aquaponics: intensive tomato production in aquaponics vs conventional hydroponics (Agric Water Manag 178:335-344); cited as a contrasting case that found no significant production advantage for aquaponics (tomato).
- [[Kloas et al. 2015]] — new concept for aquaponic systems (Aquac Environ Interact 7:179-192), cited as foundational work motivating decoupled multi-loop system design.
- [[Goddek et al. 2016]] — Navigating towards decoupled aquaponic systems (Water 8:303), cited alongside Kloas et al. 2015 for the decoupled multi-loop rationale.

## Water panel excluded from plant.csv

---
## Data Tables


### Trial Parameters

#### goddekComparisonLactucaSativa2018-T1

**Fish**

| Field | Value |
|---|---|
| Fish | Carp (species NR); RAS water sourced from a separate, pre-existing experimental carp RAS system in Wageningen, not co-located or measured in this study (p.4) |

**Water**

| Field | Value |
|---|---|
| Water volume in the system | 250 |
| Water type | RAS-based hydroponic (AP-type) tank: 30% RAS water (from a carp RAS system) + 70% rain water, plus 40 L additional RAS water added to the sump every 2 weeks (p.4); both systems dosed daily with the same General Hydroponics FloraMicro/FloraGrow/FloraBloom (3:2:1) nutrient solution |
| Aq pH | 5.86 +/- 0.91 (RAS system mean, Table 2, n=7; ANOVA vs HP p=0.105) |
| EC | 1.8 |

**Plant**

| Field | Value |
|---|---|
| Plant | Lettuce (Lactuca sativa, butterhead type, cv. Cosmopolia, RZ) |
| Details | Sown in 4x4 peat blocks and transplanted directly into the NFT system on 23 Aug 2016; harvested 7 weeks later (11 Oct 2016); 20 shoots randomly selected, harvested and weighed individually per system for fresh weight (n=20, Table 3); remaining lettuce heads per system cut, weighed, merged into paper bags (40x20x20 cm) and oven-dried (24 h at 103 degC) for dry weight (n=2 per system, Table 3); leaf tissue nutrient analysis by ICP-OES (n=2 pooled samples per system, Table 4) |
| Plant Category | Butterhead lettuce (p.4) |
| Days Plant after transplant | 49 |
| Plants/m2 | 12 |
| Plant fresh weight | 309.48 +/- 32.96 g/plant (RAS system, Table 3, n=20) |

**System & Setup**

| Field | Value |
|---|---|
| System type | Nutrient film technique (NFT), cross-over individual drip irrigation (2 L/h per plant); RAS-based hydroponic system vs conventional hydroponic system (paper's own terms, p.4) |
| Media Details | 4x4 peat blocks (seedling establishment) transplanted directly into NFT gullies; no other growing medium stated (p.4) |
| Biological system already in use | Y (RAS water taken from a pre-existing, already-running carp RAS system in Wageningen, hours before addition to the hydroponic system; not part of this study's own experimental design (p.4)) |
| pH Buffers | Y (pH measured daily and kept constant at pH 5.0-6.0 in both systems; adjustment reagent/method not stated (p.4)) |
| Nutrient supplemented | Y (Hydroponic nutrient solutions (General Hydroponics FloraMicro, FloraGrow, FloraBloom; 3:2:1 mixing ratio) added daily to both the HP and RAS tanks (p.4)) |
| Equipment | NFT gullies (16 x 7.7 m per system, 2 blocks of 8 rows, cross-over layout); individual drip-irrigation nozzles (2 L/h each); 250 L recirculation container per system; Groen Agro Control HPLC water analysis (ISO 17025 norm); ICP-OES leaf nutrient analysis (Groen Agro Control); R (R Core Team 2013) and Genstat software (p.2-4) |
| Control Parameters | EC held constant at ~1800 uS/cm (~1.8 dS/m); pH held at 5.0-6.0; both measured daily; water loss from evapotranspiration/leakage continuously replaced in the basin (p.4) |
| Combination | Butterhead lettuce (cv. Cosmopolia) x 2 hydroponic water sources (conventional rain-water-fed vs 30% carp-RAS-water-supplemented); NFT system; single greenhouse, Bleiswijk NL, Aug-Oct 2016 |

**Site**

| Field | Value |
|---|---|
| Region | Europe |
| Country | Netherlands |
| Average room Temperature | 17.7 (average day temperature, greenhouse, Results p.6) |

**Results & Statistics**

| Field | Value |
|---|---|
| Measured Unit | g/plant (fresh & dry weight, Table 3); mmol/kg dm or umol/kg dm (leaf mineral content, Table 4); mmol/L or umol/L (water ion composition, Tables 1-2) |
| Statistic Details | ANOVA (R, R Core Team 2013); two-sample Kolmogorov-Smirnov test on Na+ concentration distributions (D=0.857, p=0.01, Fig. 3); principal component analysis of leaf nutrient composition (Genstat, Fig. 6) |
| Statistically analysed | Y |
| Replicates (n) | 20 |
| AP | 309.48 |
| HYD | 286.83 |

### Plant Measurements

| Trial | System | Category | Analyte | Value | Unit | Sig. | Location |
|---|---|---|---|---|---|---|---|
| goddekComparisonLactucaSativa2018-T1 | HYD | mineral | K+ | 1808.00 | mmol/kg dm | p=0.000 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | AP | mineral | K+ | 2327.50 | mmol/kg dm | p=0.000 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | HYD | mineral | Na+ | 25.50 | mmol/kg dm | p=0.008 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | AP | mineral | Na+ | 91.90 | mmol/kg dm | p=0.008 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | HYD | mineral | Ca2+ | 325.00 | mmol/kg dm | p=0.038 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | AP | mineral | Ca2+ | 408.50 | mmol/kg dm | p=0.038 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | HYD | mineral | Mg2+ | 167.00 | mmol/kg dm | p=0.047 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | AP | mineral | Mg2+ | 206.50 ± 7.78 | mmol/kg dm | p=0.047 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | HYD | mineral | N (total) | 3708.00 | mmol/kg dm | ns (p=0.395) | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | AP | mineral | N (total) | 3909.50 | mmol/kg dm | ns (p=0.395) | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | HYD | mineral | P | 311.00 | mmol/kg dm | ns (p=0.075) | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | AP | mineral | P | 369.00 | mmol/kg dm | ns (p=0.075) | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | HYD | mineral | Fe2+ | 3.25 | mmol/kg dm | ns (p=0.403) | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | AP | mineral | Fe2+ | 3.70 | mmol/kg dm | ns (p=0.403) | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | HYD | mineral | Mn2+ | 3.55 | mmol/kg dm | p=0.038 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | AP | mineral | Mn2+ | 4.80 | mmol/kg dm | p=0.038 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | HYD | mineral | Zn2+ | 15.50 | mmol/kg dm | p=0.014 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | AP | mineral | Zn2+ | 7.35 | mmol/kg dm | p=0.014 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | HYD | mineral | B | 3.20 | mmol/kg dm | ns (p=0.095) | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | AP | mineral | B | 3.05 | mmol/kg dm | ns (p=0.095) | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | HYD | mineral | Mo6+ | 25.20 | umol/kg dm | p=0.022 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | AP | mineral | Mo6+ | 18.10 | umol/kg dm | p=0.022 | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | HYD | mineral | Cu2+ | 170.50 | umol/kg dm | ns (p=0.078) | Table 4 |
| goddekComparisonLactucaSativa2018-T1 | AP | mineral | Cu2+ | 148.50 | umol/kg dm | ns (p=0.078) | Table 4 |

