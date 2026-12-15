---
title: "Dynamic modeling of the INAPRO aquaponic system"
citekey: "karimanziraDynamicModelingINAPRO2016"
year: 2016
type: modelling
doi: "10.1016/j.aquaeng.2016.10.004"
url: "https://doi.org/10.1016/j.aquaeng.2016.10.004"
tags:
  - Type/Modelling
  - Topic/Modelling
  - Topic/RAS
  - Topic/Greenhouse-Climate
  - Fish/Tilapia
  - Plant/Tomato
---

# Dynamic modeling of the INAPRO aquaponic system

## Metadata

* **Cite key:** karimanziraDynamicModelingINAPRO2016
* **Item type:** Journal Article
* **Authors:** Divas Karimanzira, Karel J Keesman, Werner Kloas, Daniela Baganz, Thomas Rauschenbach
* **Journal:** Aquacultural Engineering 75, 29-45
* **Date:** 2016
* **DOI:** [10.1016/j.aquaeng.2016.10.004](https://doi.org/10.1016/j.aquaeng.2016.10.004)
* **URL:** https://doi.org/10.1016/j.aquaeng.2016.10.004

## Abstract

No abstract available.

## Keywords

two player system; dynamic modeling; aquaponics; wastewater treatment

## Summary

| Item | Detail |
|---|---|
| Study type | Dynamic simulation built in VBA Excel; sub-models for fish, waste, RAS water treatment, plant storage tank, NFT, crop and greenhouse; 1-hour step, two years |
| System | INAPRO / ASTAF-PRO: two recirculating loops linked one way (fish water to the hydroponic tank; condensed plant water back to the fish side) |
| Fish tanks | Five tanks of 40 m3 each, 28 °C, flow 4.5 m3/s as listed, tilapia staggered; 1,329 fingerlings of 10 g into tank 1; fish moved on every 1,752 h; 8,760 h cycle; harvest minimum 790 g; mortality 14% a cycle; two feedings a day (06:00 and 18:00); 3% of feed lost |
| Fish growth | Ursin / Bolte bioenergetics: dW/dt = (1-a) b dR/dt - k W^n; the paper proposes a weight-dependent food assimilation efficiency b (sigmoid); temperature, oxygen, ammonia and BOD factors on feeding |
| Waste model | Four waste categories (uneaten feed, excreted, assimilated, respired) split into ASM1 components (COD fractions, N fractions, alkalinity, CO2, P) |
| Water treatment | Drum filter (80% particle removal); one-dimensional layered secondary clarifier (Takács settling function); biofilter as trickling or moving-bed type from ASM1 modified for aquaculture; pump sump with model predictive level control |
| Plants | NFT trough mass balances; nutrient adjustment calculator; crop and greenhouse models (parameters from regression on data from a tomato farm) |
| Result: fish | 1,143 fish of about 770 g (880,110 g in total) harvested per event; feed 480 g for 400 g gain at 7,000 h, an FCR of about 0.83 |
| Result: biofilter | Start-up reaches steady state in about 8 days; dissolved oxygen settles near 0.3 mg/L |
| Result: control | Nitrate-N is the limiting metabolite, capped at 300 g N/m3; water goes to the clarifier and is replaced when the limit is neared |
| Result: plants | Two tomato growth cycles a year with a winter break; nutrients accumulate in the plant tank when there are no crops |
| Inputs and controls | Fish feed, water, fertiliser, climate year; six controls (water temperature, flow rate, stocking density, ration, energy, feed protein quality) |

## Key findings

Paraphrased from the paper; page numbers are the printed ones (Aquac. Eng. 75, 29–45).

1. Aquaponic systems behave as two-player systems with feedback, so uncontrolled swings in concentrations are possible and dynamic models are needed to analyse and manage them (p. 29–30).
2. Fish, waste, filtration, greenhouse and hydroponic sub-models can be coupled in one spreadsheet model of the double-loop system (p. 29–31).
3. Waste production rises after each feeding, peaks and then falls, and drops sharply when large fish are replaced by fingerlings (p. 40).
4. Nitrate is the metabolite that limits the fish water, so water is held in the RAS as long as possible to give plants the best nutrient concentration, and diverted when the limit is near (p. 42).
5. Plant water use and nutrient uptake depend on plant size and climate, so the system needs a model that includes the greenhouse (p. 29, 42–43).
6. When there are no crops, nutrient water accumulates in the plant storage tank, and spills occur when the sump takes in fresh water (p. 43).

## Limitations (stated by the authors)

- Only the simulation part of the control scheme is treated; controllers are mentioned briefly (p. 30).
- Potassium cannot be supplied by the fish and is not modelled (p. 36).

## Next research needs (stated by the authors)

- The conclusion has no separate list of future work; it says the models can be used to test configurations and management strategies for larger-scale production (p. 43–44).
