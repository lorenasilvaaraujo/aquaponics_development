---
title: "A fully integrated simulation model of multi-loop aquaponics: A case study for system sizing in different environments"
citekey: "goddekFullyIntegratedSimulation2019"
year: 2019
type: modelling
doi: "10.1016/j.agsy.2019.01.010"
url: "https://doi.org/10.1016/j.agsy.2019.01.010"
trials: 0
tags:
  - Type/Modelling
  - Region/Europe
  - Region/Africa
  - Fish/Tilapia
  - Plant/Lettuce
  - Plant/Tomato
---

# A fully integrated simulation model of multi-loop aquaponics: A case study for system sizing in different environments

## Metadata
* **Cite key:** goddekFullyIntegratedSimulation2019
* **Item type:** Journal Article
* **Authors:** [[S. Goddek]], [[O. Körner]]
* **Affiliation:** Biobased Chemistry & Technology, Wageningen University, P.O. Box 17, 6700 AA Wageningen, the Netherlands (S. Goddek); Leibniz Institute of Vegetables and Ornamental Crops (IGZ), Theodor-Echtermeyer-Weg 1, 14979 Großbeeren, Germany (O. Körner)
* **Journal:** Agricultural Systems 171 (2019) 143-154
* **Date:** 05/2019
* **DOI:** [10.1016/j.agsy.2019.01.010](https://doi.org/10.1016/j.agsy.2019.01.010)
* **Funding:** Part of the research programme SUGI/Food-Water-Energy-Nexus "CITYFOOD" (project no. 438-17-402), partly financed by the Netherlands Organisation for Scientific Research (NWO). Authors also thank Desertfoods International GmbH and CITYFOOD (SUGI) for supporting the publication.
* **URL:** https://doi.org/10.1016/j.agsy.2019.01.010

## Abstract

Decoupled multi-loop aquaponics systems separate the recirculated aquaculture system (RAS) and hydroponic (HP) units from each another, creating detached ecosystems with inherent advantages for both plants and fish. This gives the advantage of improved crop and fish cultivation in combination, using the minimum resource input. Up to today, the focus of aquaponics systems is mainly on fish culture and treatment of RAS effluent for optimal use in HP, and systems are designed and sized with rule of thumbs of plant growth, evapotranspiration and nutrient needs, while taking the slow responses of RAS dynamics as basis. However, in order to create the optimal fit between RAS and HP, the different systems and differences in time responses of the underlying process need to be considered. Growth of fish and plants happen in hours or days and are slow processes while photosynthesis and transpiration in crops happen in seconds or minutes and are fast processes. As in a closed loop system the main water use is due to plant transpiration, the necessary sizes of system and sub-system depend on plant transpiration. We therefore aimed at creating an aquaponics-sizing simulator based on deterministic mathematical models and thus transferrable to various circumstances with simple parameterisation. We have combined a full-scale greenhouse simulator with a possible simulation time of min 1 min including HP, greenhouse construction and physics as well as a very detailed plant energy and growth model with a model for a multi-loop aquaponics system including distillation technologies and sumps. To illustrate the quality and wide applicability of our theoretical implementation of a multi-loop aquaponics system in greenhouse conditions we made scenario simulation studies at three different climate zones as sub-arctic cold, moderate and arid subtropical regions (i.e. Faroe Islands [66°N], The Netherlands [52°N], and Namibia [22.6°S]) using the same RAS size while simulating on the fitting HP area. For sizing, we used the element P as the most valuable macronutrient for plants. We simulated in a 1-min time steps for a 3-year duration using hourly input climate data for a complete year. Results clearly indicate the importance of transpiration dynamics on system and sub-system sizing, where e.g. the optimal HP size necessary was 11,250 m2, 10,250 m2 and 5250 m2 (tomato), or 15,750 m2, 14,000 m2 and 9250 m2 (lettuce), for Faroe Islands, The Netherlands, and Namibia, respectively.

## Summary

The authors couple a detailed, previously-validated deterministic greenhouse/crop simulator (MATLAB-based Unisim platform, tracking greenhouse microclimate, evapotranspiration, and photosynthesis-driven crop growth) with the multi-loop aquaponics sub-models (RAS, UASB mineralisation, and distillation/desalination) originally published in Goddek and Keesman (2018) and Goddek et al. (2016). The combined model is run as three-year, 1-minute-timestep scenario simulations under real hourly climate data for three contrasting sites — sub-arctic Faroe Islands, temperate Netherlands, and arid-subtropical Namibia — growing either tomato or lettuce in a hydroponic loop sized to balance a fixed 13-tank, 30 m3/tank tilapia RAS. Sizing is driven by phosphorus balance (chosen as the most valuable/limiting macronutrient) and by matching hydroponic area to the transpiration-driven water/nutrient flow needed to keep RAS nitrate below a tilapia-safe threshold. The main finding is that the necessary hydroponic area to balance a given RAS size varies substantially with climate and crop (from 5250 m2 tomato / 9250 m2 lettuce in Namibia up to 11,250 m2 tomato / 15,750 m2 lettuce in Faroe Islands), driven mainly by differences in crop transpiration and radiation across sites, and that annual energy-use efficiency (crop yield per unit heating/lighting energy) is highest in Namibia and lowest in the Faroe Islands. The paper also illustrates, via simulated distillation flow-rate scenarios (0-5000 L/h), how the desalination/distillation loop from the 2018 paper controls RAS nitrate accumulation regardless of location. All reported values are simulation outputs; the sub-models were validated in earlier publications.

---

> [!info] Experiment data
> - **Location:** Simulation study only; climate input data from Swakopmund (Namibia, 22.6°S; Meteoblue/HelioClim-3), De Bilt (The Netherlands, 52°N; Breuer and Van de Braak, 1989), and Tórshavn (Faroe Islands, 66°N; Meteoblue).
> - **Design:** Two coupled deterministic MATLAB (R2017a) sub-models — (1) a greenhouse/HP climate-and-crop model (Unisim platform, Körner and Holst 2017) and (2) an aquaculture model (RAS + UASB mineralisation + distillation, based on Goddek and Keesman 2018 and Goddek et al. 2016; fish tanks, drum filter, biofilter, gas exchange). Scenario simulations at three climate zones x two crops (tomato, lettuce, grown as monocultures, no intercropping) x hydroponic area stepped in 250 m2 increments to find the area that balances a fixed RAS size, run over 3 repeated years of hourly climate data at 1-min integration.
> - **Replicates / n:** Deterministic simulation; the 3 simulated years repeat one reference climate year per site.
> - **Duration:** 3 simulated years (36 months) per scenario; RAS fish grown in consecutive batches/cohorts to a 600 g harvest weight over a ~2-year illustrative period (Fig. 5).
> - **Organisms:** [[Oreochromis niloticus]] (Nile tilapia; growth coefficients fitted to empirical growth data "provided by AquaBioTech Group, Mosta, Malta") / [[Lactuca sativa]] (lettuce) / tomato.
> - **Statistics:** No hypothesis testing; scenario search in 250 m2 area steps to find the balanced hydroponic area for each climate x crop combination.
> - **Optimal HP area, tomato:** 11,250 m2 (Faroe Islands), 10,250 m2 (Netherlands), 5250 m2 (Namibia) (Table 6).
> - **Optimal HP area, lettuce:** 15,750 m2 (Faroe Islands), 14,000 m2 (Netherlands), 9250 m2 (Namibia) (Table 6).
> - **RAS system:** 13 tanks x 30 m3 = 390 m3 tank volume; stocking density cap 80 kg m−3 (Table 4); tilapia fingerling 55 g to harvest 600 g; water temp 29 °C.
> - **Average fish feed rate at steady state:** 165 kg day−1 (text, p.150, after "the system is totally cycled").
> - **Annual production efficiency (photosynthesis basis):** 10.9 (Namibia), 70.6 (Netherlands), 114.3 (Faroe Islands) kJ g−1 photosynthesis, i.e. 91.54, 14.16, 8.75 g MJ−1 heat energy respectively (text, p.152).
> - **Heat efficiency without supplementary lighting (Table 7, EH, g MJ−1):** tomato — 60 (Faroe, SUN), 93 (Netherlands, SUN), 401 (Namibia, SUN); lettuce — 381 (Faroe, SUN), 564 (Netherlands, SUN), 1372 (Namibia, SUN).
> - **Nutrient recovery in mineralisation loop (Table 4):** N 30% (Goddek et al. 2018), P 90%, K 90% (both Jung and Lovitt 2011).

---

## Model architecture and coupling

**This paper:** Two independently developed large model systems are combined in MATLAB: (1) the greenhouse/hydroponic climate-and-crop model, a further development of the open-source Unisim greenhouse simulator (Körner and Holst, 2017), calibrated/validated in prior published experiments (Körner, 2004; Körner and Challa, 2004; Körner et al., 2007, 2009); and (2) the aquaculture model, itself sub-divided into RAS (fish tanks, drum filter, MBBR biofilter, gas exchange; Goddek, 2017), a UASB mineralisation loop (Goddek et al., 2018), and a distillation/desalination unit (Goddek and Keesman, 2018). The greenhouse model runs at 1-min simulation steps; the RAS/aquaculture differential-equation system is solved numerically at a 5-min timestep. Fig. 1 (p.145) diagrams the full water-flow scheme: fish tanks -> drum filter -> RAS sump <-> (biofilter/gas exchange loop) and <-> (settling basin -> UASB reactors -> RFS -> mineralised flow to HP sump); HP sump <-> distillation unit <-> HP sump/RAS sump; HP sump -> plants -> evapotranspiration.

**Compared with:**
- [[Goddek and Keesman 2018]] — source of the RAS/mineralisation/distillation sub-model structure and the nitrate-threshold logic used here.
- [[Karimanzira et al. 2016]] — dynamic modelling of the INAPRO aquaponic system, cited in the introduction as an example of prior single-loop aquaponics mass-balance modelling.
- [[Cerozi and Fitzsimmons 2017]] — phosphorus dynamics modelling and mass balance in an aquaponics system (Agric. Syst. 153), cited alongside Karimanzira et al. as prior aquaponics mass-balance literature.

## System sizing and nutrient thresholds

**This paper:** Sizing was done for phosphorus as "the most valuable macronutrient (in terms of cost and availability) for crop production" (p.148), with the RAS system sized for P first and nitrogen balanced against it. Two operating thresholds are stated in Results (p.149): NO3-N in RAS "must be below a certain threshold < 200 mg L−1 for tilapia," while PO4-P in HP is "aimed to be as close as possible to the recommended concentration of 50 mg L−1." Table 1 gives the target irrigation-water nutrient concentrations used as simulation input: lettuce NO3-N 190 / PO4-P 50 / K 210 mg L−1; tomato NO3-N 177 / PO4-P 49 / K 379 mg L−1. Fig. 2 shows RAS NO3-N over 36 months for both crops at all three sites (sized HP areas from Table 6) with a common "start phase" of rising N over the first ~6 months, then location- and crop-dependent seasonal fluctuation — smallest in Namibia, most pronounced in Faroe Islands/Netherlands.

**Compared with:**
- [[König et al. 2018]] — analysis of aquaponics as an emerging technological innovation system, cited to support the claim that simple feed-based sizing rules of thumb carry "inherent risks for making false assumptions" in multi-loop systems.
- [[Knaus and Palm 2017]] / [[Licamele 2009]] — cited together as sources of the simple feed-input-based sizing rule of thumb used for one-loop systems.

## Fish growth and RAS parameters

**This paper:** The fish growth/metabolism sub-model follows Goddek et al. (2016)'s structure, but growth coefficients (αf, βf, γf = 0.0277, 0.4071, 0.0897 for Nile tilapia; Table 4) were newly fitted by the authors via non-linear curve fitting (MATLAB) to the Lupatsch and Kissil (1998) growth equation (Eq. 7) using "empirical data for Nile Tilapia... provided by AquaBioTech Group, Mosta, Malta". Table 4 lists the RAS design as 13 tanks x 30 m3, fingerling start weight 55 g, harvest target 600 g, water temperature 29 °C, stocking density cap 80 kg m−3, feed 38% protein / 1.2% P (Timmons and Ebeling 2013), 9.2% of feed protein becoming TAN (Timmons and Ebeling 2013). Sludge/excretion partitioning (Neto and Ostrensky 2013): 45% of feed P and 13% of feed N end up in RAS sludge; 16.7% of P and 33% of N are solubly excreted. Fig. 5 shows a 2-year simulation of 13 staggered tank cohorts reaching 600 g and harvested in sequence, at a maximum total biomass of 80 t (Fig. 5 caption, p.151), with feed rate rising to a steady ~165 kg day−1.


**Compared with:**
- [[Lupatsch and Kissil 1998]] — source of the fish growth equation (Eq. 7) whose coefficients were re-fitted here to Nile tilapia data.
- [[Timmons and Ebeling 2013]] — source of feed protein/P content, %TAN conversion, and RAS water temperature parameters (Table 4).
- [[Neto and Ostrensky 2013]] — source of sludge/soluble-excretion partitioning percentages for P and N (Table 4), and of the 55% sludge-P recovery figure cited in the Discussion.
- [[Jung and Lovitt 2011]] — source of the 90% P and K nutrient-recovery efficiencies used for the mineralisation loop (Table 4).

## Yield and energy efficiency across climates

**This paper:** Table 7 reports annual fresh yield (Wc,f), electric energy (UE), heat energy (UH), heat efficiency (EH), and total energy efficiency (ET) for tomato and lettuce at all three sites, each under supplementary LED lighting (DLI 10 mol day−1) or sun-only (SUN). Fish yield is stated to be "the same regardless location when optimal cultivation procedures are assumed" (p.152), i.e. climate only affects crop-side yield and energy use in this model, not fish growth (RAS conditions are climate-controlled and decoupled from ambient weather). Crop yield per m2 and energy-use efficiency are both highest in Namibia (least seasonal variation, most consistent high radiation), intermediate in the Netherlands, and lowest in the Faroe Islands; annual production efficiency (photosynthesis basis) was 10.9, 70.6, 114.3 kJ g−1 for Namibia/Netherlands/Faroe Islands respectively (text, p.152). Fig. 6 shows weekly heat energy, absorbed radiation, and net photosynthesis for lettuce across a full year at all three sites.

**Compared with:**
- [[Mirzoyan et al. 2012]] — anaerobic treatment of brackish-water aquaculture sludge, contrasted in the Discussion with Goddek et al. (2018)'s aerobic/anaerobic UASB approach used in this paper's mineralisation loop.
- [[Monsees et al. 2017]] — nutrient mobilisation from RAS-derived sludge under aerobic/anaerobic conditions, cited alongside Goddek et al. (2018) as supporting evidence that lower pH favours mineralisation of most macro/micronutrients.

