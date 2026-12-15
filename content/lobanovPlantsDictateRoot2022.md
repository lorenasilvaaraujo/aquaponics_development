---
title: "Plants Dictate Root Microbial Composition in Hydroponics and Aquaponics"
citekey: "lobanovPlantsDictateRoot2022"
year: 2022
type: experiment
doi: "10.3389/fmicb.2022.848057"
url: "https://doi.org/10.3389/fmicb.2022.848057"
trials: 3
tags:
  - Type/Experiment
  - Region/Europe
  - Fish/Tilapia
  - Plant/Lettuce
---

# Plants Dictate Root Microbial Composition in Hydroponics and Aquaponics

## Metadata

* **Cite key:** lobanovPlantsDictateRoot2022
* **Item type:** Journal Article
* **Authors:** [[V. Lobanov]], [[K.J. Keesman]], [[A. Joyce]]
* **Affiliation:** Department of Marine Sciences, University of Gothenburg, Gothenburg, Sweden (Lobanov, Joyce); Mathematical and Statistical Methods Group – Biometris, Wageningen University & Research, Wageningen, Netherlands (Keesman)
* **Journal:** Frontiers in Microbiology 13 (2022) Article 848057
* **Date:** 04/2022
* **DOI:** [10.3389/fmicb.2022.848057](https://doi.org/10.3389/fmicb.2022.848057)
* **Funding:** FORMAS (AJ 2017-00242), the Lamm Foundation and the WUR WIMEK Mobility Program
* **URL:** https://doi.org/10.3389/fmicb.2022.848057

## Abstract

The role of the microbial community in mediating fish and plant co-culture is often considered the black box of aquaponics. Despite widespread recognition regarding the dependency of plants on their rhizosphere, the extent to which upstream aquaculture influences downstream hydroponic root communities has been poorly described in the literature. In this study we performed a taxonomic survey (16S rRNA metabarcoding) of microbial communities originating in the facility water source, hydroponic nutrient solution (HNS) sump, nutrient supplemented biofilter effluent (BF) sump, and recirculating aquaculture system tanks stocked with Nile tilapia (Oreochromis niloticus). Lettuce (Lactuca sativa) was then grown using the HNS and BF effluent under sterilized or mature (prior aquaponics/hydroponics lettuce culture water) conditions, likewise, the influence of probiotic addition or inoculation with soil-grown lettuce rhizosphere was assessed. Compositional similarities across treatments suggest that under soil-less conditions, plants are able to exert a stronger discriminatory influence on their rhizosphere composition than is done by colonization from upstream sources. Furthermore, cluster dendrograms grouped the sterilized and unsterilized treatments more consistently together than hydroponics and aquaponics treatments.

## Summary

The authors ran a decoupled aquaponic/hydroponic system at Wageningen UR (Bleiswijk, NL) with Nile tilapia and Batavian lettuce, and used 16S rRNA metabarcoding to ask whether the source of irrigation water (aquaculture-derived biofilter effluent vs. commercial hydroponic nutrient solution) determines the bacterial community that colonizes lettuce roots. Lettuce was grown in self-contained floating hydroponic boxes (3 plants/box, 3 replicate boxes per treatment) under seven water-source/treatment combinations: mature or sterilized biofilter effluent, mature or sterilized commercial nutrient solution, biofilter effluent or nutrient solution amended with a Bacillus amyloliquefaciens probiotic, and sterilized nutrient solution inoculated with soil-grown lettuce rhizosphere. Root DNA was sequenced and analyzed with hierarchical clustering (Ward's method, bootstrap-supported via pvclust), PCA, dissimilarity matrices, and co-occurrence networks across genus/family/order taxonomic ranks. Clustering did not separate aquaponic from hydroponic treatments, or sterilized from unsterilized (mature) treatments, at any taxonomic rank; instead, most experimental treatments diverged together from the environmental controls (facility water, RAS tank water, biofilter sump, HNS sump, soil), while probiotic-amended and soil-inoculated treatments formed their own less-cohesive clusters. The authors conclude that the plant itself, rather than the upstream microbial source (aquaculture vs. hydroponic, sterile vs. mature), is the dominant force shaping rhizosphere community composition under soil-less cultivation, with implications for prioritizing plant health over water sterilization as a disease-management strategy. No plant growth/yield data or water-chemistry trial means are reported; the paper is a community-composition study, not a productivity comparison.

---

> [!info] Experiment data
> - **Location:** Wageningen UR Greenhouse Horticulture Unit, Bleiswijk, Netherlands
> - **Design:** Decoupled (unidirectional-flow) aquaponics/hydroponics system; lettuce grown in self-contained floating hydroponic boxes under 7 treatments (HNS.m, HNS.s, BF.m, BF.s, Probio.s, Probio.m, Soil.inoc) plus environmental controls (WS, RAS, BF, HNS, Soil, HNS.aqueous, BF.aqueous); 3 replicate boxes (3 plants/box) per treatment, technical replicates pooled for DNA extraction
> - **Replicates / n:** 3 boxes per treatment (28 total samples including controls, per Results p.4)
> - **Duration:** 6 weeks (42 days) from seeding to harvest
> - **Organisms:** [[Lactuca sativa]] (Batavian lettuce, cv. Exaudio RZ 79-43) / [[Oreochromis niloticus]] (Nile tilapia, RAS component, no growth data reported)
> - **Statistics:** Hellinger-transformed OTU abundance; Ward's minimum-variance hierarchical clustering with pvclust bootstrap (au/bp) p-values; principal component analysis; dissimilarity matrix; co-occurrence network analysis (R: vegan, ade4, labdsv, pvclust, vegclust, vegsoup, picante, corrplot, gclus, dendextend, ggplot2)
> - **[[Rhizosphere microbial community]]:** no divisive split between aquaponic (BF) and hydroponic (HNS) treatments, nor between sterilized and mature (unsterilized) treatments, at genus/family/order rank — cophenetic correlation 0.93 (p. 5)
> - **[[Principal component analysis]]:** dimension 1 = 23.8%, dimension 2 = 15.5% of variance, separating environmental controls from experimental (HNS.m/HNS.s/BF.m/BF.s) treatments (p. 4)

---

## Design and treatments

**This paper:** Seven plant-growing treatments were tested (Figure 1, p.4; Materials and Methods p.2-3): mature biofilter effluent (BF.m) and sterilized biofilter effluent (BF.s) — both aquaponic, nutrient-supplemented, unidirectional from the RAS/biofilter; mature commercial hydroponic nutrient solution (HNS.m) and sterilized commercial hydroponic nutrient solution (HNS.s) — both purely hydroponic; a Bacillus amyloliquefaciens probiotic added to unsterilized BF (Probio.m, aquaponic) or to sterilized HNS (Probio.s, hydroponic); and sterilized HNS inoculated with soil-grown lettuce rhizosphere (Soil.inoc, hydroponic, no aquaponic counterpart). Environmental/control samples (WS, RAS, BF, HNS, Soil, HNS.aqueous, BF.aqueous) were sequenced but not grown-plant treatments.

**Compared with:**
- [[Wielgosz et al. 2017]] — concluded RAS-effluent benefits to plant growth are conferred via microbial exudates rather than direct colonization, unaffected by sterilization; this paper's clustering results (no mature/sterile split) are cited as supporting that hypothesis (p. 9).
- [[Bartelme et al. 2019]] — facility conditions strongly dictate microbial populations in RAS/aquaponic systems; cited as the basis for interpreting the facility-specific microbiome found here (p. 8).
- [[Schreiter et al. 2014]] — lettuce rhizobiome reported consistent across varying soil types, used as a cross-system parallel (p. 8).
- [[Edmonds et al. 2020]] — aeroponic rhizosphere microbiome distinct from circulating nutrient solution after 12 days; parallel soil-less system finding (p. 8).
- [[Lobanov et al. 2021]] — companion study on trace-nutrient uptake in aquaponics, referenced for the broader argument that plant nutritional needs (not water source) should be prioritized (p. 9).

## Rhizosphere community composition (qualitative findings only)

No numeric relative-abundance, diversity-index, or OTU-count values are stated in running text or tables anywhere in the paper — all compositional results are conveyed exclusively through cluster dendrograms (Figure 2, Supplementary Figs. 1-2), a dissimilarity heatmap (Figure 3), PCA biplots (Figure 4), and co-occurrence network diagrams (Figure 5, Supplementary Figs. 3-4).

Qualitative findings (p. 4-9): a core microbiome was noted as present in "9-10 out of 28 treatments" (p.4, this is a count of treatments sharing OTUs, not an abundance value); aquaculture-impacted (BF) and probiotic-supplemented treatments were each more internally similar than to other groups; soil-inoculated treatments did not cluster consistently; probiotic treatments were the least internally consistent group; the facility water supply (WS) was described as relatively enriched in several phyla (Bacillariophyta, Chlamydiae, Aquificae, Candidatus Saccharibacteria) compared to RAS/BF, and RAS/BF were enriched in Fusobacteria, Nitrospirae, and Lentisphaerae (p.9) — again, no percentages or counts given.

## Data Tables


### Trial Parameters

#### lobanovPlantsDictateRoot2022-T1

**Fish**

| Field | Value |
|---|---|
| Fish | Nile tilapia (Oreochromis niloticus) |

**Water**

| Field | Value |
|---|---|
| pHOptimal | 6-7 |

**Plant**

| Field | Value |
|---|---|
| Plant | Lettuce (Lactuca sativa), Batavian, cultivar Exaudio RZ 79-43 (Rijk Zwaan, Netherlands) |
| Details | Mature treatments: BF.m = aquaponic biofilter effluent from >=2 full prior crop cycles (unsterilized); paired hydroponic control HNS.m = commercial hydroponic nutrient solution from >=2 full prior crop cycles (unsterilized) (p.3) |

**System & Setup**

| Field | Value |
|---|---|
| System type | Deep-water culture / floating raft, self-contained hydroponic boxes (Styrofoam sheet floating on nutrient solution) (p.2) |
| Media Details | 2% w/v agar-agar in sheared-tip microcentrifuge tubes, seeds immersed in agar, inserted into floating Styrofoam sheet (p.2) |
| Biological system already in use | Y (Nutrient-supplemented biofilter (BF) effluent sump of the decoupled recirculating aquaculture system; 'mature' BF/HNS = derived from prior aquaponics/hydroponics lettuce culture water (p.3)) |
| Iron supplemented | Y (Fe target 20.0 umol/L maintained in nutrient solution recipe alongside Mn 7.0, Zn 5.0, B 20.0, Cu 0.5, Mo 0.1 umol/L (p.2)) |
| Climate control | Y (Wageningen UR Greenhouse Horticulture Unit (Bleiswijk, NL); temperature controlled at 16degC -- location (water vs. room) not specified, (p.3)) |
| Artificial Lighting | Y (Broad spectrum lighting at 200 umol/s/m2 for 16 h/day for all trials; not used in trial 2 due to adequate summer irradiation (p.3)) |
| Nutrient supplemented | Y (Target macronutrients (mmol/L): 15.0 NO3, 1.5 NH4, 5.0 K, 1.5 Na, 3.0 Ca, 1.5 Mg, 0.1 Si, 0.1 Cl, 1.5 SO4, 0.5 HCO3, 0.5-1.0 P; trace elements (umol/L): 20.0 Fe, 7.0 Mn, 5.0 Zn, 20.0 B, 0.5 Cu, 0.1 Mo; pH set to 6-7, EC set to 2.0-2.5 dS/m; kept constant across AP and HYD treatments to avoid confounding nutrient loading with plant health (p.2-3). These are stated targets/set points maintained via weekly supplementation, not reported as measured trial-mean values, hence left NR in the dedicated water-quality columns.) |
| Equipment | DNeasy PowerSoil Kit (Qiagen); 16S rDNA V3-V4 universal bacterial primers (Table 1); MiSeq sequencing via BaseClear B.V.; hydroponic boxes with floating Styrofoam sheets; microcentrifuge tube seed-agar inserts (p.3) |
| Control Parameters | pH 6-7; EC 2.0-2.5 dS/m; temperature controlled at 16degC (water vs room unclear); DO kept saturated (no numeric value given); light 200 umol/s/m2, 16 h/day (trial 2 unsupplemented) (p.2-3) |

**Site**

| Field | Value |
|---|---|
| Region | Europe |
| Country | Netherlands |

**Results & Statistics**

| Field | Value |
|---|---|
| Statistic Details | Hellinger-transformed OTU abundance; Ward's minimum-variance hierarchical clustering with pvclust bootstrap (au/bp) p-values; PCA; correlation plot; co-occurrence network analysis (R packages vegan, ade4, labdsv, pvclust, vegclust, vegsoup, picante, corrplot, gclus, dendextend, ggplot2) (p.3) |
| Statistically analysed | Y |
| Replicates (n) | 3 |

#### lobanovPlantsDictateRoot2022-T2

**Fish**

| Field | Value |
|---|---|
| Fish | Nile tilapia (Oreochromis niloticus) |

**Water**

| Field | Value |
|---|---|
| pHOptimal | 6-7 |

**Plant**

| Field | Value |
|---|---|
| Plant | Lettuce (Lactuca sativa), Batavian, cultivar Exaudio RZ 79-43 (Rijk Zwaan, Netherlands) |
| Details | Sterilized treatments: BF.s = aquaponic biofilter effluent, freshly made and filter-sterilized (0.22 um) before use; paired hydroponic control HNS.s = commercial hydroponic nutrient solution, freshly made and filter-sterilized (0.22 um) (p.3) |

**System & Setup**

| Field | Value |
|---|---|
| System type | Deep-water culture / floating raft, self-contained hydroponic boxes (Styrofoam sheet floating on nutrient solution) (p.2) |
| Media Details | 2% w/v agar-agar in sheared-tip microcentrifuge tubes, seeds immersed in agar, inserted into floating Styrofoam sheet (p.2) |
| Biological system already in use | Y (Nutrient-supplemented biofilter (BF) effluent sump of the decoupled recirculating aquaculture system; 'mature' BF/HNS = derived from prior aquaponics/hydroponics lettuce culture water (p.3)) |
| Iron supplemented | Y (Fe target 20.0 umol/L maintained in nutrient solution recipe alongside Mn 7.0, Zn 5.0, B 20.0, Cu 0.5, Mo 0.1 umol/L (p.2)) |
| Climate control | Y (Wageningen UR Greenhouse Horticulture Unit (Bleiswijk, NL); temperature controlled at 16degC -- location (water vs. room) not specified, (p.3)) |
| Artificial Lighting | Y (Broad spectrum lighting at 200 umol/s/m2 for 16 h/day for all trials; not used in trial 2 due to adequate summer irradiation (p.3)) |
| Nutrient supplemented | Y (Target macronutrients (mmol/L): 15.0 NO3, 1.5 NH4, 5.0 K, 1.5 Na, 3.0 Ca, 1.5 Mg, 0.1 Si, 0.1 Cl, 1.5 SO4, 0.5 HCO3, 0.5-1.0 P; trace elements (umol/L): 20.0 Fe, 7.0 Mn, 5.0 Zn, 20.0 B, 0.5 Cu, 0.1 Mo; pH set to 6-7, EC set to 2.0-2.5 dS/m; kept constant across AP and HYD treatments to avoid confounding nutrient loading with plant health (p.2-3). These are stated targets/set points maintained via weekly supplementation, not reported as measured trial-mean values, hence left NR in the dedicated water-quality columns.) |
| Equipment | DNeasy PowerSoil Kit (Qiagen); 16S rDNA V3-V4 universal bacterial primers (Table 1); MiSeq sequencing via BaseClear B.V.; hydroponic boxes with floating Styrofoam sheets; microcentrifuge tube seed-agar inserts (p.3) |
| Control Parameters | pH 6-7; EC 2.0-2.5 dS/m; temperature controlled at 16degC (water vs room unclear); DO kept saturated (no numeric value given); light 200 umol/s/m2, 16 h/day (trial 2 unsupplemented) (p.2-3) |

**Site**

| Field | Value |
|---|---|
| Region | Europe |
| Country | Netherlands |

**Results & Statistics**

| Field | Value |
|---|---|
| Statistic Details | Hellinger-transformed OTU abundance; Ward's minimum-variance hierarchical clustering with pvclust bootstrap (au/bp) p-values; PCA; correlation plot; co-occurrence network analysis (R packages vegan, ade4, labdsv, pvclust, vegclust, vegsoup, picante, corrplot, gclus, dendextend, ggplot2) (p.3) |
| Statistically analysed | Y |
| Replicates (n) | 3 |

#### lobanovPlantsDictateRoot2022-T3

**Fish**

| Field | Value |
|---|---|
| Fish | Nile tilapia (Oreochromis niloticus) |

**Water**

| Field | Value |
|---|---|
| pHOptimal | 6-7 |

**Plant**

| Field | Value |
|---|---|
| Plant | Lettuce (Lactuca sativa), Batavian, cultivar Exaudio RZ 79-43 (Rijk Zwaan, Netherlands) |
| Details | Probiotic treatments: Probio.m = unsterilized (mature) biofilter effluent amended with Bacillus amyloliquefaciens (DSMZ stock, ~5x10^11 CFU/g, applied to a final concentration of 2 mg/L); paired hydroponic control Probio.s = sterilized commercial hydroponic nutrient solution amended with the same probiotic (p.3) |

**System & Setup**

| Field | Value |
|---|---|
| System type | Deep-water culture / floating raft, self-contained hydroponic boxes (Styrofoam sheet floating on nutrient solution) (p.2) |
| Media Details | 2% w/v agar-agar in sheared-tip microcentrifuge tubes, seeds immersed in agar, inserted into floating Styrofoam sheet (p.2) |
| Biological system already in use | Y (Nutrient-supplemented biofilter (BF) effluent sump of the decoupled recirculating aquaculture system; 'mature' BF/HNS = derived from prior aquaponics/hydroponics lettuce culture water (p.3)) |
| Iron supplemented | Y (Fe target 20.0 umol/L maintained in nutrient solution recipe alongside Mn 7.0, Zn 5.0, B 20.0, Cu 0.5, Mo 0.1 umol/L (p.2)) |
| Climate control | Y (Wageningen UR Greenhouse Horticulture Unit (Bleiswijk, NL); temperature controlled at 16degC -- location (water vs. room) not specified, (p.3)) |
| Artificial Lighting | Y (Broad spectrum lighting at 200 umol/s/m2 for 16 h/day for all trials; not used in trial 2 due to adequate summer irradiation (p.3)) |
| Nutrient supplemented | Y (Target macronutrients (mmol/L): 15.0 NO3, 1.5 NH4, 5.0 K, 1.5 Na, 3.0 Ca, 1.5 Mg, 0.1 Si, 0.1 Cl, 1.5 SO4, 0.5 HCO3, 0.5-1.0 P; trace elements (umol/L): 20.0 Fe, 7.0 Mn, 5.0 Zn, 20.0 B, 0.5 Cu, 0.1 Mo; pH set to 6-7, EC set to 2.0-2.5 dS/m; kept constant across AP and HYD treatments to avoid confounding nutrient loading with plant health (p.2-3). These are stated targets/set points maintained via weekly supplementation, not reported as measured trial-mean values, hence left NR in the dedicated water-quality columns.) |
| Equipment | DNeasy PowerSoil Kit (Qiagen); 16S rDNA V3-V4 universal bacterial primers (Table 1); MiSeq sequencing via BaseClear B.V.; hydroponic boxes with floating Styrofoam sheets; microcentrifuge tube seed-agar inserts (p.3) |
| Control Parameters | pH 6-7; EC 2.0-2.5 dS/m; temperature controlled at 16degC (water vs room unclear); DO kept saturated (no numeric value given); light 200 umol/s/m2, 16 h/day (trial 2 unsupplemented) (p.2-3) |

**Site**

| Field | Value |
|---|---|
| Region | Europe |
| Country | Netherlands |

**Results & Statistics**

| Field | Value |
|---|---|
| Statistic Details | Hellinger-transformed OTU abundance; Ward's minimum-variance hierarchical clustering with pvclust bootstrap (au/bp) p-values; PCA; correlation plot; co-occurrence network analysis (R packages vegan, ade4, labdsv, pvclust, vegclust, vegsoup, picante, corrplot, gclus, dendextend, ggplot2) (p.3) |
| Statistically analysed | Y |
| Replicates (n) | 3 |

