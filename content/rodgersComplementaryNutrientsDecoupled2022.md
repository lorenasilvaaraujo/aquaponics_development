---
title: "Complementary Nutrients in Decoupled Aquaponics Enhance Basil Performance"
citekey: "rodgersComplementaryNutrientsDecoupled2022"
year: 2022
type: experiment
doi: "10.3390/horticulturae8020111"
url: "https://doi.org/10.3390/horticulturae8020111"
trials: 2
tags:
  - Type/Experiment
  - Region/North-America
  - Fish/Koi
  - Plant/Basil
---

# Complementary Nutrients in Decoupled Aquaponics Enhance Basil Performance

## Metadata

* **Cite key:** rodgersComplementaryNutrientsDecoupled2022
* **Item type:** Journal Article
* **Authors:** [[D. Rodgers]], [[E. Won]], [[M.B. Timmons]], [[N. Mattson]]
* **Affiliation:** Department of Natural Resources, Cornell University, Ithaca, NY (Rodgers); Department of Animal Science, Cornell University (Won); Department of Biological and Environmental Engineering, Cornell University (Timmons); School of Integrative Plant Science, Horticulture Section, Cornell University (Mattson)
* **Journal:** Horticulturae 8(2) (2022) article 111
* **Date:** 01/2022
* **DOI:** [10.3390/horticulturae8020111](https://doi.org/10.3390/horticulturae8020111)
* **Funding:** Cornell University Agricultural Experiment Station (Hatch/Multistate funds) and Cornell Cooperative Extension (Smith Lever funds), received via NIFA/USDA, Project No. 1237650; additional support from the Northeast Regional Aquaculture Center, Project No. 20183850028885
* **URL:** https://doi.org/10.3390/horticulturae8020111

## Abstract

Aquaponics combines raising fish and growing plants by recycling water and nutrients to reduce water consumption and reliance on chemical fertilizers. Coupled aquaponics systems recirculate water between fish and plant crops, whereas decoupled systems send mineralized fish effluent and wastewater unidirectionally to an independent hydroponic loop. Decoupling enables changes to the water, such as pH adjustments and complementary nutrient additions, to promote plant performance. In this study, basil, Ocimum basilicum (L.), was transplanted into 4 L containers filled with decoupled aquaponic (DAP), nutrient-complemented decoupled aquaponic (DAP+), or chemical-based conventional hydroponic (CON) nutrient solutions and grown for 21 days at pH 5.8. Plants grown in DAP+ and CON had greater biomass, height, and Soil Plant Analysis Development (SPAD) chlorophyll index and lower root:shoot biomass ratios than those in DAP. Shoot fresh and dry biomass was 11% greater for CON than DAP+, while height, SPAD chlorophyll index, and root:shoot ratio did not differ. We concluded that added nutrients in DAP+ enhanced performance compared to DAP, and the biologically derived nutrition in DAP+ enhanced performance to be similar, but not equal, to CON. We cannot recommend specific adjustments to the targeted blend of complementary nutrients tested, but findings suggest that complementary nutrients are effective in decoupled aquaponics.

## Summary

The authors grew Genovese basil in 4 L mini deep-water-culture buckets under three nutrient-solution treatments -- unsupplemented decoupled aquaponic solution (DAP, mineralized koi RAS effluent, pH-adjusted only), the same DAP solution complemented with 25% (by mass) of the chemical fertilizer used in the hydroponic control (DAP+), and a conventional hydroponic control (CON) -- across three sequential 21-day trials (June-August 2021) in a repeated Latin-square design, 12 plants/treatment/trial (n=36/treatment overall). They measured shoot fresh/dry biomass, height (including a height-over-time series), SPAD chlorophyll index, root:shoot dry-biomass ratio, and leaf-tissue mineral content, plus solution nutrient concentrations (N as nitrate-N, P, K, Ca, Mg, S, Fe, Mn, Zn, B, Cu, Mo) via ANOVA/Tukey HSD and linear mixed-effects models. DAP+ outperformed DAP on every measured parameter (e.g. 36% greater shoot fresh biomass, 53% greater dry biomass), supporting the hypothesis that complementary nutrients improve decoupled-aquaponic basil growth. DAP+ matched CON for height, SPAD index, and root:shoot ratio, but CON still produced 11% more shoot fresh and dry biomass than DAP+ -- so DAP+ approached but did not fully equal conventional hydroponic performance.

---

> [!info] Experiment data
> - **Location:** Kenneth Post Lab Greenhouses, Cornell University, Ithaca, NY, USA (glass greenhouse range, 7 x 10 x 7 m, east-west oriented)
> - **Design:** 3 treatment solutions (CON, DAP, DAP+) x 3 sequential, identical 21-day trials (8 Jun-29 Jun; 30 Jun-21 Jul; 22 Jul-12 Aug 2021), repeated Latin square (4 squares/trial, 3 blocks of 3 treatments each), 12 plants/treatment/trial in individual 4 L buckets (mini deep water culture); seedlings randomly assigned to bucket positions
> - **Replicates / n:** 12 plants (buckets) per treatment per trial; n=36 plants per treatment for the whole experiment (true experimental unit = individual bucket/plant, no sub-sampling)
> - **Duration:** 21 days after transplant per trial (3 trials total, non-overlapping, same protocol)
> - **Organisms:** [[Basil (Ocimum basilicum)]] cv. Genovese / [[Koi (Cyprinus carpio)]] (25 seven-year-old koi, water-source/mineralization-loop only, no fish growth data collected)
> - **Statistics:** Linear mixed-effects models (fixed effect: treatment; random effects: trial, block nested in trial) for harvest-day parameters; a separate mixed model (fixed: treatment x days-after-transplant interaction; random: trial, plant ID) for the height time series, via `lmerTest`, F-tests with Satterthwaite's method; Tukey HSD pairwise comparisons; ANOVA + Tukey HSD for solution/leaf-tissue nutrient concentrations; R 3.4.4 / RStudio
> - **Shoot biomass:** stated only as bar charts + relative percentages (Figure 1) -- CON 11% greater than DAP+ (fresh and dry); DAP+ 36% (fresh) / 53% (dry) greater than DAP. No absolute gram values given in text or table anywhere in the paper.
> - **Height / SPAD / root:shoot ratio:** CON ~ DAP+ > DAP (height, SPAD); CON ~ DAP+ < DAP (root:shoot ratio), all bar-chart only (Figure 2), no absolute values stated.
> - **Solution nutrients (Table 3, ppm, mean(SE)):** NO3-N: CON 138.6(4.05) a > DAP+ 102.6(6.95) b > DAP 81.3(5.1) c; Fe: DAP+ 3.37(0.25) b > CON 2.40(0.17) a > DAP 0(0) c -- the one nutrient where DAP+ exceeded CON.

---

## Trial design and the "no coupled arm" point

**This paper:** Three treatments only: CON (conventional hydroponic, calcium nitrate + Jack's 5-12-26 fertilizer), DAP (decoupled aquaponic, unsupplemented -- pH-adjusted mineralized koi-RAS effluent, no added fertilizer), and DAP+ (DAP complemented with 25% by mass of CON's fertilizer load, targeted at deficient macro/micronutrients per Table 1/2). There is no coupled aquaponic (CAP) treatment anywhere in the Methods, Results, or Discussion -- the RAS and the crop buckets are never directly recirculated to each other; fish-tank/settling-tank waste is collected and mineralized in a separate 210 L barrel before reaching the crop side (Methods 2.4).

**Compared with:**
- [[Roosta 2014]] -- basil, hydroponic:aquaponic irrigation ratio comparison; found similar performance to hydroponics only when the decoupled solution was complemented with more than one-third of the hydroponic fertilizer -- broadly consistent with this paper's finding that 25% supplementation narrows but does not close the gap (p.2, p.11)
- [[Pickens 2015]] -- tomato and cucumber, uncomplemented decoupled aquaponics performed worse than conventional hydroponics, directionally consistent with this paper's DAP (unsupplemented) result (p.11)

## Shoot biomass, height, chlorophyll, and root:shoot ratio

**This paper:** All growth-performance outcomes are reported exclusively as bar charts (Figures 1, 2, 3) with relative-percentage or ordinal ("greater than"/"not different") statements in running text -- no table anywhere in the paper gives an absolute shoot fresh/dry weight, height, SPAD value, or root:shoot ratio. DAP+ was significantly greater than DAP on every measured parameter (36% more shoot fresh mass, 53% more dry mass; taller; higher SPAD; lower root:shoot ratio). CON exceeded DAP+ significantly only on shoot fresh and dry biomass (11% each); height, SPAD, and root:shoot ratio did not differ between CON and DAP+.

**Compared with:**
- [[Gillespie et al. 2020]] -- basil, low hydroponic solution pH reduces growth, nutrient uptake, and increases root rot incidence; cited to support the general finding that higher nutrient concentration improves crop performance (p.3)

## Leaf tissue and solution nutrient status

**This paper:** Solution nutrient concentrations (Table 3, a genuine data table) differed significantly across treatments for NO3-N, P, Ca, Mg, S, Fe, Mn, Zn, B, Cu, and Mo, generally CON > DAP+ > DAP, except Fe and (single-measurement) B where DAP+ was highest, and P/Zn/Cu/Mo where DAP+ and DAP were statistically equal and both below CON. K did not differ across treatments. Leaf tissue nutrient concentrations (Figure 4, bar chart only, no data table) differed significantly only for Mg, Mn, and B: Mg and B were lower in DAP+ than DAP (CON not different from either), while Mn did not differ between DAP+ and CON but was lower in DAP; all other measured leaf elements (N, P, K, Ca, S, Fe, Zn, Cu, Mo) were not significantly different among treatments.

## Data Tables


### Trial Parameters

#### rodgersComplementaryNutrientsDecoupled2022-T1

**Fish**

| Field | Value |
|---|---|
| Fish | Koi (Cyprinus carpio L.) |
| Protein | 38 (Blackwater Creek Farms Max Growth Diet guaranteed analysis, Methods 2.4; single manufacturer spec, no SD/replicate stated) |
| Feed routine | Daily, fixed 100 g ration to the 25-koi RAS (Methods 2.4); not scaled to %body weight |
| Feed regime | 4 mm floating pellets, Blackwater Creek Farms Max Growth Diet, 38% crude protein / 8% crude fat, used within 6 months of mill date (Methods 2.4) |

**Water**

| Field | Value |
|---|---|
| Water volume in the system | 1500 L (total RAS: 1.5 m diameter x 0.5 m deep tank + 2 settling tanks + sump; individual component volumes not stated except tank diameter/depth, Methods 2.4) |
| Aq pH | 7.0 (RAS/fish system, adjusted daily with potassium carbonate, Methods 2.4, p.4) |
| pHOptimal | 5.8 (target maintained in all three crop-side solutions incl. CON, adjusted every 3-4 days, Methods 2.3, p.3) |
| NO3-N | 81.3 +/- 5.1 (DAP; ppm treated as mg/L for dilute aqueous solution; Table 3, mean(SE) not SD, p.8) |

**Plant**

| Field | Value |
|---|---|
| Plant | Basil (Ocimum basilicum L.) cv. Genovese |
| Details | 36 seedlings (of 200 available, 14-day-old, height SD=0.53 cm) transplanted randomly into 4 L DWC buckets; 12 plants/treatment/trial across 3 sequential 21-day trials (n=36/treatment total); repeated Latin square (4 squares/trial, 3 blocks x 3 treatments) |
| Days Plant after transplant | 21 |

**System & Setup**

| Field | Value |
|---|---|
| System type | Deep water culture (mini-DWC, 4 L buckets, 'representing mini deep water culture systems,' Methods 2.3) |
| Media Details | 3 cm rockwool cubes for seedling/transplant support in a 2.5 cm lid hole; no other substrate, roots suspended directly in aerated nutrient solution |
| Biological system already in use | Y (Mineralization tank 'functioned for over 6 months prior to trials to ensure stability in microbial activity' (Methods 2.4, p.4)) |
| Air supplement | Y (Each 4 L bucket aerated with a 2x4 cm airstone on a central air pump (all treatments incl. CON); mineralization tank aerated with a 4x4x20 cm airstone for vigorous mixing (Methods 2.3-2.4)) |
| Iron supplemented | N (DAP arm received no added fertilizer, pH adjustment only (unsupplemented decoupled solution); measured solution Fe = 0(0) ppm (Table 3). CON (comparison arm) uses Jack's 5-12-26 containing 0.30% chelated iron, target Fe 2.3 ppm (Table 2).) |
| Remineralization | Y (Siphoned fish wastewater/solid waste mineralized via aerobic microbial digestion + vigorous aeration in a 210 L HDPE barrel tank (59 cm diam x 88 cm depth); 6-12 h settling before collection, first 3-4 L discarded, tank running >6 months before trials (Methods 2.4)) |
| pH Buffers | Y (DAP solution pH-adjusted to 5.8 every 3-4 days using 0.73 M phosphoric acid (lower) or 0.72 M potassium carbonate (raise); same protocol applied to CON and DAP+ (Methods 2.3)) |
| Climate control | Y (Argus Titan monitoring/climate control system (heaters, evaporative cooling, supplemental lighting); mean temp 23.3+/-0.7C, mean DLI 24.7+/-2.8 mol/day (Methods 2.2)) |
| Artificial Lighting | Y (Supplemental lighting is part of the Argus Titan climate control system used to help regulate DLI (mean 24.7+/-2.8 mol/day); no lamp type, fixture, intensity, or photoperiod stated (Methods 2.2)) |
| Nutrient supplemented | N (DAP is the unsupplemented decoupled aquaponic arm by design -- no chemical fertilizer added, pH adjustment only (Methods 2.5)) |
| Equipment | Bluelab METCOM Combo pH/EC meter (calibrated weekly); Oakton ECTestr 11 conductivity meter (calibrated to 1413 uS/cm); Konica Minolta SPAD-502m chlorophyll meter; Argus Titan greenhouse monitoring/climate control system; AST XS-8000 bubble-bead biofilter; UV filter; 115V/1-phase/249W submerged utility pump (rated 113/57 Lpm); Cornell Nutrient Analysis Lab (Trial 1) / Dairy One (Trials 2-3) for solution+leaf tissue analysis (hot plate digestion + ICP-AES + C/N combustion) |
| Control Parameters | Crop solution pH target 5.8 (adjusted every 3-4 days, all 3 treatments); RAS pH target 7.0 (adjusted daily); greenhouse mean temp 23.3+/-0.7C; mean DLI 24.7+/-2.8 mol/day; fixed fish ration 100 g/day |
| Combination | Koi (Cyprinus carpio) RAS effluent mineralized in a separate barrel tank and fed, unsupplemented and pH-adjusted only, to a deep-water-culture basil (Ocimum basilicum) crop in a fully decoupled loop; this row = DAP vs CON comparison |

**Site**

| Field | Value |
|---|---|
| Region | North America |
| Country | USA |
| Average room Temperature | 23.3 +/- 0.7 C (mean for duration of experiment, Argus Titan climate control, Methods 2.2) |

**Results & Statistics**

| Field | Value |
|---|---|
| Measured Unit | g (shoot fresh/dry biomass, bar-chart only, not extracted); cm (height, bar-chart only); SPAD units (bar-chart only); ratio (root:shoot dry biomass, bar-chart only); ppm (solution nutrients, Table 3) |
| Statistic Details | Linear mixed-effects models (fixed: treatment; random: trial, block nested in trial) for harvest-day parameters; separate mixed model (fixed: treatment x days-after-transplant; random: trial, plant ID) for height-over-time; lmerTest package, F-tests with Satterthwaite's method; Tukey HSD pairwise comparisons; ANOVA + Tukey HSD for solution/leaf nutrient concentrations; R 3.4.4 / RStudio |
| Statistically analysed | Y |
| Replicates (n) | 36 |

#### rodgersComplementaryNutrientsDecoupled2022-T2

**Fish**

| Field | Value |
|---|---|
| Fish | Koi (Cyprinus carpio L.) |
| Protein | 38 (Blackwater Creek Farms Max Growth Diet guaranteed analysis, Methods 2.4; single manufacturer spec, no SD/replicate stated) |
| Feed routine | Daily, fixed 100 g ration to the 25-koi RAS (Methods 2.4); not scaled to %body weight |
| Feed regime | 4 mm floating pellets, Blackwater Creek Farms Max Growth Diet, 38% crude protein / 8% crude fat, used within 6 months of mill date (Methods 2.4) |

**Water**

| Field | Value |
|---|---|
| Water volume in the system | 1500 L (total RAS: 1.5 m diameter x 0.5 m deep tank + 2 settling tanks + sump; individual component volumes not stated except tank diameter/depth, Methods 2.4) |
| Aq pH | 7.0 (RAS/fish system, adjusted daily with potassium carbonate, Methods 2.4, p.4) |
| pHOptimal | 5.8 (target maintained in all three crop-side solutions incl. CON, adjusted every 3-4 days, Methods 2.3, p.3) |
| NO3-N | 102.6 +/- 6.95 (DAP+; ppm treated as mg/L for dilute aqueous solution; Table 3, mean(SE) not SD, p.8) |

**Plant**

| Field | Value |
|---|---|
| Plant | Basil (Ocimum basilicum L.) cv. Genovese |
| Details | 36 seedlings (of 200 available, 14-day-old, height SD=0.53 cm) transplanted randomly into 4 L DWC buckets; 12 plants/treatment/trial across 3 sequential 21-day trials (n=36/treatment total); repeated Latin square (4 squares/trial, 3 blocks x 3 treatments) |
| Days Plant after transplant | 21 |

**System & Setup**

| Field | Value |
|---|---|
| System type | Deep water culture (mini-DWC, 4 L buckets, 'representing mini deep water culture systems,' Methods 2.3) |
| Media Details | 3 cm rockwool cubes for seedling/transplant support in a 2.5 cm lid hole; no other substrate, roots suspended directly in aerated nutrient solution |
| Biological system already in use | Y (Mineralization tank 'functioned for over 6 months prior to trials to ensure stability in microbial activity' (Methods 2.4, p.4)) |
| Air supplement | Y (Each 4 L bucket aerated with a 2x4 cm airstone on a central air pump (all treatments incl. CON); mineralization tank aerated with a 4x4x20 cm airstone for vigorous mixing (Methods 2.3-2.4)) |
| Iron supplemented | Y (DAP+ complementary blend includes Sprint 330 (10% DTPA Fe), 1.5 g/50L (Table 1), specifically added to reach CON-level Fe; measured solution Fe = 3.37(0.25) ppm b, HIGHER than CON's 2.40(0.17) ppm a (Table 3) -- the one nutrient where DAP+ exceeded CON.) |
| Remineralization | Y (Siphoned fish wastewater/solid waste mineralized via aerobic microbial digestion + vigorous aeration in a 210 L HDPE barrel tank (59 cm diam x 88 cm depth); 6-12 h settling before collection, first 3-4 L discarded, tank running >6 months before trials (Methods 2.4)) |
| pH Buffers | Y (DAP+ solution pH-adjusted to 5.8 every 3-4 days using 0.73 M phosphoric acid (lower) or 0.72 M potassium carbonate (raise); same protocol applied to CON and DAP (Methods 2.3)) |
| Climate control | Y (Argus Titan monitoring/climate control system (heaters, evaporative cooling, supplemental lighting); mean temp 23.3+/-0.7C, mean DLI 24.7+/-2.8 mol/day (Methods 2.2)) |
| Artificial Lighting | Y (Supplemental lighting is part of the Argus Titan climate control system used to help regulate DLI (mean 24.7+/-2.8 mol/day); no lamp type, fixture, intensity, or photoperiod stated (Methods 2.2)) |
| Nutrient supplemented | Y (DAP+ = DAP solution complemented with 25% (by mass) of CON's fertilizer load, formulated as a targeted blend (Table 1: Ca(NO3)2 10 g, MgSO4.7H2O 7 g, Sprint 330 1.5 g, H3BO3 0.15 g, MnSO4.H2O 0.1 g per 50 L; total 18.75 g/50L, Methods 2.5)) |
| Equipment | Bluelab METCOM Combo pH/EC meter (calibrated weekly); Oakton ECTestr 11 conductivity meter (calibrated to 1413 uS/cm); Konica Minolta SPAD-502m chlorophyll meter; Argus Titan greenhouse monitoring/climate control system; AST XS-8000 bubble-bead biofilter; UV filter; 115V/1-phase/249W submerged utility pump (rated 113/57 Lpm); Cornell Nutrient Analysis Lab (Trial 1) / Dairy One (Trials 2-3) for solution+leaf tissue analysis (hot plate digestion + ICP-AES + C/N combustion) |
| Control Parameters | Crop solution pH target 5.8 (adjusted every 3-4 days, all 3 treatments); RAS pH target 7.0 (adjusted daily); greenhouse mean temp 23.3+/-0.7C; mean DLI 24.7+/-2.8 mol/day; fixed fish ration 100 g/day |
| Combination | Koi (Cyprinus carpio) RAS effluent mineralized in a separate barrel tank, then complemented with 25% (by mass of CON's fertilizer load) of a targeted chemical-fertilizer blend before reaching a deep-water-culture basil (Ocimum basilicum) crop in a fully decoupled loop; this row = DAP+ vs CON comparison |

**Site**

| Field | Value |
|---|---|
| Region | North America |
| Country | USA |
| Average room Temperature | 23.3 +/- 0.7 C (mean for duration of experiment, Argus Titan climate control, Methods 2.2) |

**Results & Statistics**

| Field | Value |
|---|---|
| Measured Unit | g (shoot fresh/dry biomass, bar-chart only, not extracted); cm (height, bar-chart only); SPAD units (bar-chart only); ratio (root:shoot dry biomass, bar-chart only); ppm (solution nutrients, Table 3) |
| Statistic Details | Linear mixed-effects models (fixed: treatment; random: trial, block nested in trial) for harvest-day parameters; separate mixed model (fixed: treatment x days-after-transplant; random: trial, plant ID) for height-over-time; lmerTest package, F-tests with Satterthwaite's method; Tukey HSD pairwise comparisons; ANOVA + Tukey HSD for solution/leaf nutrient concentrations; R 3.4.4 / RStudio |
| Statistically analysed | Y |
| Replicates (n) | 36 |

### Plant Measurements

| Trial | System | Category | Analyte | Value | Unit | Sig. | Location |
|---|---|---|---|---|---|---|---|
| rodgersComplementaryNutrientsDecoupled2022-T1 | AP | mineral | Nitrogen (N) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | HYD | mineral | Nitrogen (N) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | AP | mineral | Phosphorus (P) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | HYD | mineral | Phosphorus (P) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | AP | mineral | Potassium (K) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | HYD | mineral | Potassium (K) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | AP | mineral | Calcium (Ca) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | HYD | mineral | Calcium (Ca) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | AP | mineral | Magnesium (Mg) | NR | % (basis unclear -- see Notes) | p<0.05 | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | HYD | mineral | Magnesium (Mg) | NR | % (basis unclear -- see Notes) | p<0.05 | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | AP | mineral | Sulfur (S) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | HYD | mineral | Sulfur (S) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | AP | mineral | Iron (Fe) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | HYD | mineral | Iron (Fe) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | AP | mineral | Manganese (Mn) | NR | mg/kg (basis unclear -- see Notes) | p<0.05 | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | HYD | mineral | Manganese (Mn) | NR | mg/kg (basis unclear -- see Notes) | p<0.05 | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | AP | mineral | Zinc (Zn) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | HYD | mineral | Zinc (Zn) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | AP | mineral | Boron (B) | NR | mg/kg (basis unclear -- see Notes) | p<0.05 | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | HYD | mineral | Boron (B) | NR | mg/kg (basis unclear -- see Notes) | p<0.05 | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | AP | mineral | Copper (Cu) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | HYD | mineral | Copper (Cu) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | AP | mineral | Molybdenum (Mo) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T1 | HYD | mineral | Molybdenum (Mo) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | AP | mineral | Nitrogen (N) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | HYD | mineral | Nitrogen (N) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | AP | mineral | Phosphorus (P) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | HYD | mineral | Phosphorus (P) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | AP | mineral | Potassium (K) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | HYD | mineral | Potassium (K) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | AP | mineral | Calcium (Ca) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | HYD | mineral | Calcium (Ca) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | AP | mineral | Magnesium (Mg) | NR | % (basis unclear -- see Notes) | p<0.05 | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | HYD | mineral | Magnesium (Mg) | NR | % (basis unclear -- see Notes) | p<0.05 | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | AP | mineral | Sulfur (S) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | HYD | mineral | Sulfur (S) | NR | % (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | AP | mineral | Iron (Fe) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | HYD | mineral | Iron (Fe) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | AP | mineral | Manganese (Mn) | NR | mg/kg (basis unclear -- see Notes) | p<0.05 | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | HYD | mineral | Manganese (Mn) | NR | mg/kg (basis unclear -- see Notes) | p<0.05 | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | AP | mineral | Zinc (Zn) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | HYD | mineral | Zinc (Zn) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | AP | mineral | Boron (B) | NR | mg/kg (basis unclear -- see Notes) | p<0.05 | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | HYD | mineral | Boron (B) | NR | mg/kg (basis unclear -- see Notes) | p<0.05 | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | AP | mineral | Copper (Cu) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | HYD | mineral | Copper (Cu) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | AP | mineral | Molybdenum (Mo) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |
| rodgersComplementaryNutrientsDecoupled2022-T2 | HYD | mineral | Molybdenum (Mo) | NR | mg/kg (basis unclear -- see Notes) | ns | Figure 4, Results 3.5, p.8-9 |

