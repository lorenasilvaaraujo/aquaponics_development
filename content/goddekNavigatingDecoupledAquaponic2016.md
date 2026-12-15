---
title: "Navigating towards Decoupled Aquaponic Systems: A System Dynamics Design Approach"
citekey: "goddekNavigatingDecoupledAquaponic2016"
year: 2016
type: modelling
doi: "10.3390/w8070303"
url: "https://doi.org/10.3390/w8070303"
trials: 0
tags:
  - Type/Modelling
  - Region/Europe
  - Fish/Tilapia
  - Plant/Lettuce
---

# Navigating towards Decoupled Aquaponic Systems: A System Dynamics Design Approach

## Metadata
* **Cite key:** goddekNavigatingDecoupledAquaponic2016
* **Item type:** Journal Article
* **Authors:** [[S. Goddek]], [[C.A. Espinal]], [[B. Delaide]], [[M.H. Jijakli]], [[Z. Schmautz]], [[S. Wuertz]], [[K.J. Keesman]]
* **Affiliation:** Biobased Chemistry and Technology, Wageningen University, Wageningen, The Netherlands (Goddek, Keesman); Aquaponik Manufaktur GmbH, Issum, Germany (Goddek); LandIng Aquaculture, Oirschot, The Netherlands (Espinal); Integrated and Urban Plant Pathology Laboratory, Université de Liège, Gembloux, Belgium (Delaide, Jijakli); Institute for Natural Resource Sciences, Zurich University of Applied Science (ZHAW), Wädenswil, Switzerland (Schmautz); IGB, Ecophysiology and Aquaculture, Berlin, Germany (Wuertz)
* **Journal:** Water 8 (2016) Article 303, Issue 7
* **Date:** 07/2016
* **DOI:** [10.3390/w8070303](https://doi.org/10.3390/w8070303)
* **Funding:** Aquaponik Manufaktur GmbH and COST Action FA1305: The EU Aquaponics Hub - Realizing Sustainable Integrated Fish and Vegetable Production for the EU (Acknowledgments)
* **URL:** https://doi.org/10.3390/w8070303

## Abstract

The classical working principle of aquaponics is to provide nutrient-rich aquacultural water to a hydroponic plant culture unit, which in turn depurates the water that is returned to the aquaculture tanks. A known drawback is that a compromise away from optimal growing conditions for plants and fish must be achieved to produce both crops and fish in the same environmental conditions. The objective of this study was to develop a theoretical concept of a decoupled aquaponic system (DAPS), and predict water, nutrient (N and P), fish, sludge, and plant levels. This has been approached by developing a dynamic aquaponic system model, using inputs from data found in literature covering the fields of aquaculture, hydroponics, and sludge treatment. The outputs from the model showed the dependency of aquacultural water quality on the hydroponic evapotranspiration rate. This result can be explained by the fact that DAPS is based on one-way flows. These one-way flows results in accumulations of remineralized nutrients in the hydroponic component ensuring optimal conditions for the plants. The study also suggests to size the cultivation area based on P availability in the hydroponic component as P is an exhaustible resource and has been identified one of the main limiting factors for plant growth.

## Summary

The authors built an AnyLogic system-dynamics model of a three-loop decoupled aquaponic system (DAPS: RAS, hydroponics, and an anaerobic nutrient remineralization component/ANRC built around a UASB reactor), parameterized entirely from prior published literature (tilapia growth equations, lettuce nutrient uptake, UASB digestion rates, and a FAO Penman-Monteith evapotranspiration model driven by Köln-Bonn solar radiation data). The model simulates fish biomass, water flow, and N/P dynamics over 1000 simulated days for a four-tank RAS stocked with tilapia (target 50 kg/m3) feeding a lettuce DWC hydroponic unit. Key outputs: RAS nitrate accumulation is governed by the hydroponic evapotranspiration rate (higher ET -> more RAS water replacement -> lower RAS nitrate); under natural light in Central Europe, 100 m2 of lettuce cultivation area keeps RAS nitrate under the 200 mg/L tilapia threshold, while artificial lighting allows a much smaller area to achieve the same result. The authors propose sizing the hydroponic component by phosphorus availability (600 m2 was P-sufficient in their scenario) rather than by feed rate or nitrogen, since P is a finite, remineralization-limited resource, whereas N supplementation is cheap and abundant. No physical system was built or tested; the authors state outright that there is no empirical data on the hydroponic component's productivity and call for future validation.

---

> [!info] Experiment data
> - **Location:** Simulation study; solar radiation/evapotranspiration inputs from measured Köln-Bonn, Germany (50°47'N; 7°5'E) 2014 weather data [ref. 31]. No physical system built or tested for this paper.
> - **Design:** AnyLogic (software ref. [20]) system-dynamics model of a decoupled aquaponic system (DAPS) with three functional units (RAS, hydroponics, ANRC/UASB). Four-step modelling procedure: (1) parameter-variation experiment to size fish stock for a target 50 kg/m3 stocking density; (2) parameter-variation experiment sizing hydroponic cultivation area against RAS N-NO3 thresholds for trout (<40 mg/L) and tilapia (<200 mg/L) under natural vs. artificial light; (3) optimization step sizing the hydroponic area by P availability from RAS + ANRC inflow; (4) UASB reactor sizing from the resulting P/sludge flow.
> - **Replicates / n:** [not applicable] — deterministic simulation, no biological replicates.
> - **Duration:** Simulations run to 1000 simulated days (fish growth cycle within the model set at 200 days, harvested/re-stocked every 50 days; lettuce growth cycle set at 35 days).
> - **Organisms:** [[Oreochromis niloticus]] (Nile tilapia — model fish species) / [[Lactuca sativa]] (lettuce — model plant species, DWC).
> - **Statistics:** [not applicable] — no statistical hypothesis testing; parameter-variation and one optimization experiment (decision variable "amount of fish") conducted in AnyLogic.
> - **Fish stocking:** ~100 fingerlings (10 cm) needed to reach ~50 kg/m3 per tank (1 m3 tank) after 200 days (Figure 10); optimization suggested starting with 60 fingerlings per tank.
> - **RAS N-NO3, natural light:** stays under 200 mg/L with 100 m2 cultivation area (robust fish, e.g. tilapia) (Figure 12, Section 5.2).
> - **RAS N-NO3, artificial light:** a much smaller cultivation area achieves low, stable N-NO3 for both robust and sensitive fish species (Figure 13).
> - **P-based hydroponic sizing:** 600 m2 of lettuce (16 plants/m2) was supportable by combined RAS + ANRC P inflow over 1000 days; P deficit at start-up is corrected by ~day 150 (Figures 16-17).
> - **UASB sizing:** required reactor filling capacity ~140 L for the modelled sludge load at 60% sludge blanket, 3% TSS, 10-day HRT, 80-day SRT (Figure 18).

---

## Model structure and parametrization

**This paper:** Fish (tilapia) growth modelled via `Growth (cm/month) = (T - 18.3)/3.28` and `WT = 2.08 x L^3 / 3.28` (both from Timmons & Ebeling [32], not this study's own data). Optimal FCR assumed 1.1-1.3 for tilapia by growth stage [32], though FCRs of 1.7-1.8 "have been observed" in aquaponics [33] (secondary figures, not measured here). Feed protein content 35%, 9.2% of protein becomes TAN, 95% feed uptake rate, 10% passive denitrification — all sourced from [32]. Lettuce: 35-day growth cycle, 150 g head weight achievable 4 weeks after transplant [33,41], 16 plants/m2, 6 g N and 50 mg P uptake per plant per growth cycle [9] (Licamele 2009 PhD thesis). Table 2 compiles literature optimal-growth thresholds for tilapia (TAN <2.9 mg/L, NO2-N <0.5-1, NO3-N <100-200, T 27-29 degC, O2 4-6 mg/L, pH 6-9, photoperiod 18L:6D). Tables 3-4 compile optimal conditions across multiple fish (tilapia, rainbow trout, catfish, pike-perch) and plant (lettuce, tomato) species, and a hydroponic-vs-aquaponic nutrient solution gap table for lettuce (e.g., N-NO3 gap 74.4%, P-PO4 gap 94%, K gap 83.7% relative to hydroponic optimum) — all reused from cited sources [14,41,72], not generated by this study.

**Compared with:**
- [[Jijakli et al. 2016]] — observed 39% increased plant growth from supplementing hydroponic component with additional fertilizer in a lab-scale DAPS; cited as motivating evidence for DAPS growth advantages.
- [[Goddek 2016 conference]] (Three-loop Aquaponics Systems: Chances and challenges) — cited as showing anaerobic digestates increased plant growth.
- [[Kloas et al. 2015]] — presented a two-unit DAPS (RAS + hydroponics) with evapotranspiration-driven water replacement; this paper explicitly extends that concept to a third (remineralization) unit.
- [[Neto and Ostrensky 2013]] — N/P sludge partitioning data (Table 5) used to parametrize the ANRC/sludge model; this paper's own "personal observations" (RAS) values are compared against it in the same table.
- [[Mirzoyan and Gross 2013]] — UASB nitrate/nitrite removal efficiency and effluent TAN data used to parametrize the ANRC.
- [[Licamele 2009]] — PhD thesis; source of the lettuce N/P uptake-per-plant figures and the fish:plant sizing ratio (2.5 kg feed per 16 lettuce plants) used throughout.

## Nutrient and sludge partitioning (Table 5)

**This paper:** Reports both a literature figure and the authors' own unreferenced "personal observations" for N/P partitioning from Nile tilapia feed in RAS, feeding fish of 9.7% N and 1.7% P content: Neto and Ostrensky [10] (cage systems) — fish retention N 35%/P 28%, water N 33%/P 17%, total sludge N 31%/P 55% (of which feces 13%N/37%P, non-consumed feed 18%N/18%P). Personal observations (RAS, this study) — fish retention N 35-50%/P 60-70%, water N 20-30%/P 5-10%, total sludge N 15-25%/P 35-45%.

