---
title: "GEOFOOD - Validation of an energy model for recirculating aquaculture systems"
citekey: "boedijnGEOFOODValidationEnergy2022"
year: 2022
type: report
doi: "10.18174/562195"
url: "https://doi.org/10.18174/562195"
tags:
  - Type/Report
  - Topic/Energy
  - Topic/RAS
  - Topic/Modelling
  - Fish/Tilapia
  - Region/Europe
---

# GEOFOOD - Validation of an energy model for recirculating aquaculture systems

## Metadata

* **Cite key:** boedijnGEOFOODValidationEnergy2022
* **Item type:** Report
* **Authors:** Alexander Boedijn, Marcel Raaphorst, Eric Poot, Carlos Espinal, Rob van de Ven
* **Institution:** Wageningen Plant Research (Business Unit Greenhouse Horticulture), Bleiswijk; Landing Aquaculture
* **Report number:** WPR-1108
* **Date:** 2022
* **DOI:** [10.18174/562195](https://doi.org/10.18174/562195)
* **URL:** https://research.wur.nl/en/publications/9f8c31fe-1328-4100-9d49-a1c7fc99f247

## Abstract

This report contains a description and validation of the energy model for recirculating aquaculture systems (RAS), which was developed within the EU project GEOFOOD. The model has been validated using data that was collected from the fish farming system at the research facilities of Wageningen University & Research in Bleiswijk, the Netherlands. Project partner Landing Aquaculture designed and built the system in 2019. The validated model can be used to simulate the energy demand of RAS for different climates, system designs and fish species. Evaluation of the use of geothermal (residual) energy for heating RAS also falls under the model's applications.

## Summary

| Item | Detail |
|---|---|
| Study type | Validation of a RAS heat-demand model (MATLAB, hourly) against measured data; GEOTHERMICA project GEOFOOD |
| Heat balance | Qdemand = Qbuilding loss + Qwater exchange + Qevaporation + Qventilation − Qfish − Qequipment (− Qradiation in the validation), all in W per m2 of RAS floor |
| Sub-models | Building loss through cover, floor perimeter (Timmons et al. 2018) and infiltration; water exchange heating to tank temperature; evaporation from open water by the ASHRAE (2004) equation, (0.089 + 0.0782 v)(Pwater − Pair); ventilation driven by evaporation; fish heat from feeding rate, feed-to-oxygen and oxygen-to-heat ratios; equipment heat from power and efficiency |
| Facility | RAS built by Landing Aquaculture in a 144 m2 greenhouse compartment in Bleiswijk, Netherlands (January–May 2019), part of a decoupled aquaponic system: about 55 m3 of water (36 m3 in fish tanks), 34 m2 water surface, flow 60–80 m3/h, 30–60 min retention in tanks |
| Equipment | Fingerling, on-growing and grow-out tanks; drum filter; nitrifying biofilter; CO2 degasser; heat exchanger; oxygen cone; ozone generator; pH dosing; denitrification and mineralisation reactors |
| Fish | Tilapia, full cycle reaching more than 80 kg/m3 and a feeding load of 20 kg/day |
| Data period | 16 September 2019 to 29 May 2020 (257 days) |
| Assumptions for the greenhouse site | Ventilation fixed at 800 m3/h; infiltration 0.05 volumes/h plus 0.1 per m/s of wind; roof R-value 0.6 m2·K/W (slope 26°), walls 0.7 m2·K/W with outside air + 6 °C (min. 17 °C) beyond them; 15% of global radiation absorbed |
| Fit | Calculated vs measured daily heat demand: R2 = 85%, MSE 172; sum of inflows vs outflows: R2 = 88% |
| Heating | Mostly through the heat exchanger on the fish water, some by pipe heating of the air; supply at 35–45 °C |

## Key findings

Paraphrased from the report.

1. The model predicts the right order of magnitude of RAS heat demand.
2. Evaporation is the largest heat loss and stays fairly constant through the year, including summer.
3. Building losses depend more on outdoor climate, but fluctuate less than in a greenhouse.
4. Heating at 35–45 °C was enough, so a RAS can use residual heat from a greenhouse heating system rather than high-temperature geothermal heat.
5. Fish tanks took about 22% of the floor (32 of 144 m2); in a commercial farm fish and RAS tanks may cover 30–35%, raising evaporation, ventilation and water-exchange losses per m2.
6. Reducing evaporation (for example with tank covers) and ventilation losses, or recovering heat from them, is the main route to energy-efficient indoor aquaculture.
7. In an earlier GEOFOOD scenario, the residual heat of a 5 ha geothermally heated tomato greenhouse could sustain a 6,500 m2 RAS, raising geothermal energy use by 31%.

## Limitations (stated by the authors)

- The RAS was built in a greenhouse compartment instead of an insulated building, so roof and wall R-values, temperatures beyond the walls and absorbed radiation were estimated; floor losses may be over-estimated.
- Infiltration did not account for the pressure effect of the exhaust fan.
- Only total heat demand was validated, not the individual flows, so the fit could be right for the wrong reasons.
- Fish heat could not be measured and was estimated from the feeding schedule.
- The model is not suited to hourly precision without exact feeding times and amounts.

## Next research needs (stated by the authors)

- Validation with data from other RAS facilities.
- Integration of management actions such as feeding times for hourly simulations.
