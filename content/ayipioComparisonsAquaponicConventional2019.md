---
title: "Comparisons between Aquaponic and Conventional Hydroponic Crop Yields: A Meta-Analysis"
citekey: "ayipioComparisonsAquaponicConventional2019"
year: 2019
type: meta-analysis
doi: "10.3390/su11226511"
url: "https://doi.org/10.3390/su11226511"
trials: 0
tags:
  - Type/Meta-analysis
  - Region/Global
---

# Comparisons between Aquaponic and Conventional Hydroponic Crop Yields: A Meta-Analysis

## Metadata

* **Cite key:** ayipioComparisonsAquaponicConventional2019
* **Item type:** Journal Article
* **Authors:** [[E. Ayipio]], [[D.E. Wells]], [[A. McQuilling]], [[A.E. Wilson]]
* **Affiliation:** Department of Horticulture, Auburn University, Auburn, AL, USA (Ayipio, Wells); CSIR-Savanna Agricultural Research Institute, Nyankpala-Tamale, Ghana (Ayipio, secondary affiliation); Department of Energy and Environment, Southern Research, Birmingham, AL, USA (McQuilling); School of Fisheries, Aquaculture, and Aquatic Sciences, Auburn University, Auburn, AL, USA (Wilson)
* **Journal:** Sustainability 11(22) (2019) 6511
* **Date:** 11/2019 (Received 22 October 2019; Accepted 11 November 2019; Published 19 November 2019)
* **DOI:** [10.3390/su11226511](https://doi.org/10.3390/su11226511)
* **Funding:** "This research received no external funding." Acknowledgments thank Adelia Grabowsky for input on initial drafts, Adelia Grabowsky and Claudine Jenda jointly for help fine-tuning literature-search terms, Carlo Nicoletto for responding to a request for study details, and three anonymous reviewers.
* **URL:** https://doi.org/10.3390/su11226511

## Abstract

Aquaponic is a relatively new system of farming, which has received much research attention due to its potential for sustainability. However, there is no consensus on comparability between crop yields obtained from aquaponics (AP) and conventional hydroponics (cHP). Meta-analysis was used to synthesize the literature on studies that compared crop yields of AP and cHP. Factors responsible for differences were also examined through subgroup analysis. A literature search was conducted in five databases with no time restriction in order to capture any publication on AP and cHP crop yield comparisons. The search was, however, limited to journal and conference articles published in English. Study characteristics and outcome measures of food crops were extracted. A natural log response ratio effect size measure was used to transform study outcomes. An unweighted meta-analysis was conducted through bootstrapping to calculate overall effect size and its confidence interval. Between-study heterogeneity (I²) was estimated using a random effects model. Subgroup and meta-regression were used to assess moderators, in an attempt to explain heterogeneity in the effect size. The results showed that although crop yield in AP was lower than conventional cHP, the difference was not statistically significant. However, drawing conclusions on the overall effect size must be done with caution due to the use of unweighted meta-analysis. There were statistically significant effects of aquatic organism, hydroponic system type, and nutrient supplementation used in the studies on crop yield comparisons. Nutrient supplementation, particularly, led to on average higher crop yield in AP relative to cHP. These findings are a vital information source for choosing factors to include in an AP study. These findings also synthesize the current trends in AP crop yields in comparison with cHP.

## Summary

The authors systematically searched five databases (Web of Science, CAB Abstracts, Agricola, ASFA, ProQuest Dissertations and Theses Global) for studies directly comparing aquaponic (AP) and conventional hydroponic (cHP) crop yield, screened them against PRISMA-style criteria, and pooled 50 effect sizes from 22 eligible studies (2009–2018) using the natural log response ratio (lnR = ln(YAp/YHp)) as the outcome measure. Because most primary studies did not report a variance measure, they used an unweighted, bootstrapped random-effects (REML) model to estimate the overall pooled effect and ran subgroup analyses plus meta-regression to explore the very high between-study heterogeneity (I²=100%). The headline finding is that pooled AP yield was somewhat lower than cHP but not statistically significantly so (overall log-scale effect size −0.19, 95% CI −0.43 to 0.067). Six of seven tested moderators (aquatic organism, age uniformity, aquaponic coupling type, hydroponic system type, grow media, crop species) had pooled response-ratio confidence intervals that included 1 (no clear net direction); only nutrient supplementation had a confidence interval that excluded 1, with supplemented systems averaging a substantially higher AP-to-cHP yield ratio than unsupplemented ones. A funnel plot and Rosenthal's fail-safe number (353, versus a stated inconsequential-bias threshold of 120) were used to check for publication bias. The paper's own conclusion is cautious rather than triumphant: pooled comparison across such heterogeneous, mostly unweighted studies is only a "rough idea of the trend," and the authors call for more consistent reporting of variance measures in future primary aquaponics-versus-hydroponics trials so a proper weighted meta-analysis becomes possible.

---

> [!info] Experiment data
> - **Location:** Not a sited trial — a global literature synthesis. Search executed by the authors at Auburn University (Auburn, AL, USA); underlying primary studies are not geographically restricted and are not individually geolocated in this paper.
> - **Design:** PRISMA-informed literature search (5 databases, search terms `"aquaponic* AND hydroponic* AND crop yield"` for Agricola/CAB Abstracts and `"(aquaponic* OR recirculat* aquaculture AND hydroponic*) AND TOPIC: (crop* yield OR crop* growth OR vegetable*)"` for Web of Science/ASFA/ProQuest, search began 4 March 2019, no publication-date limit, English-language only, reviews and editorials excluded) → PRISMA screening (4 inclusion criteria: compares AP with conventional HP; food crop; replicated controlled trial; reports a mean and sample size — variance measures not required) → random-effects meta-analysis of the natural log response ratio (Eq. 1, `lnR = ln(YAp/YHp)`), REML estimator, unweighted bootstrapped estimation of overall effect and 95% CI (1000 bootstraps, OpenMEE software) → subgroup analysis (OpenMEE + R `metafor`) on aquatic species, AP coupling type, HP system type, grow media, crop, nutrient-supplementation status → meta-regression (R `meta` package, `bubble` function) for the two continuous moderators only (fish mean stocking density, feed crude protein content).
> - **Duration:** Not a single trial duration — pooled primary studies were published 2009–2018 (per p.4's year distribution); literature search itself began 4 March 2019 with no end date stated in the main text.
> - **Organisms:** Aquatic species and crops vary across the 22 pooled primary studies and were not themselves raised or grown by these authors. Most-represented fish: tilapia (K=8), carp (K=6, includes koi); most-represented crop: lettuce, *Lactuca sativa* (K=10), with spinach, strawberry, tomato, basil, cucumber, eggplant and babyleaf also pooled in smaller numbers.
> - **Statistics:** Random-effects model with REML estimator; heterogeneity via I² (classified 0–25% small, 30–50% moderate, ≥75% substantial, per the authors' own bins, citing Higgins & Thompson 2002); publication-bias assessment via Rosenthal's fail-safe number and a sample-size-based funnel plot (both via R `metafor`); meta-regression (R `meta`, REML) for continuous moderators only.
> - **[[Effect size (statistics)]]:** Overall pooled effect size (log scale) = −0.19 (95% CI −0.43 to 0.067) — AP lower than cHP on average, but the CI spans zero, so **not statistically significant** (Figure 1, p.5).
> - **[[Effect size (statistics)]]:** Response-ratio subgroup means (linear scale, back-transformed, mean [95% CI], Figure 4 p.6): Aquatic Organism 0.94 [0.66, 1.33]; Age Uniformity 0.85 [0.32, 2.24]; Aquaponic (coupling) Type 0.77 [0.27, 2.20]; Hydroponic Type 0.73 [0.37, 1.44]; Grow media 1.01 [0.51, 1.99]; Crop 1.00 [0.63, 1.59]; **Nutrient Supplemented 2.96 [1.24, 7.08]** — the only subgroup mean whose CI excludes 1 (parity between AP and cHP).
> - **Publication bias:** Rosenthal's fail-safe number (FSN) = 353, against a stated "inconsequential bias" threshold of >120 (5k+10, k=22); funnel plot (Figure 3, p.6) built on sample size rather than standard error (because of the unweighted approach) and described by the authors as visibly asymmetric.

---

## Overall AP vs. cHP yield comparison and heterogeneity

**This paper:** Across all 50 pooled effect sizes, AP crop yield was on average lower than cHP but the difference was not statistically significant (log-scale effect size −0.19, 95% CI −0.43 to 0.067; Figure 1). The authors immediately qualify this: between-study heterogeneity was "substantial" by their own classification (I²=100%, not shown as a numeric CI), which they attribute to how idiosyncratic individual AP systems are — "no two AP systems are identical. Small modifications lead to substantial differences" (p.10) — and they state explicitly that "pooled comparison is not quite feasible, although has been attempted in the current study" (p.10), framing the headline effect size as a rough trend indicator rather than a precise population estimate. Effect sizes also varied considerably by publication year (Figure 2): apart from 2009 and 2017, every other study year favoured cHP over AP.

**Compared with:**
- [[Blidariu, Drasovean and Grozea 2013]] — phosphorus level in green lettuce, conventional vs. aquaponic (ref [10]), cited among studies finding AP crop yields lower than cHP.
- [[Roosta and Hamidpour 2013]] — tomato mineral nutrient content in aquaponic vs. hydroponic systems (ref [11]), cited among studies finding AP crop yields lower than cHP.
- [[Reyes-Flores et al. 2016]] — aquaponics nutrient concentration in effluent for tomato production (ref [12]), cited among studies finding AP crop yields lower than cHP.
- [[Alcarraz et al. 2018]] — lettuce (*Lactuca sativa*) quality in aquaponic and hydroponic systems (ref [15]), cited among studies finding higher or similar AP crop yield vs. cHP.

## Nutrient supplementation

**This paper:** Nutrient supplementation was the moderator with the clearest effect: supplemented systems had a pooled response ratio of 2.96 (95% CI 1.24–7.08, Figure 4), the only subgroup CI excluding 1, and it accounted for 29.43% of overall heterogeneity (p.9). Figure 8B shows supplemented studies (n=25 effect sizes) clustering above the null line and unsupplemented studies (n=25) clustering below it — i.e., unsupplemented AP tended to under-yield cHP while supplemented AP tended to match or exceed it. Of the 22 pooled studies, 13 did not supplement their aquaculture effluent at all (p.4). The authors frame this as expected, since aquaculture effluent is "usually low in essential crop nutrients required for optimum plant growth" (p.2), especially micronutrients, and note that at least chelated iron supplementation appears necessary for healthy AP plant biomass (p.11), while flagging that heavy reliance on synthetic supplementation could work against AP's own sustainability rationale (p.10).

**Compared with:**
- [[Goddek et al. 2018]] — nutrient mineralization and organic-matter reduction performance of RAS-based sludge in sequential UASB-EGSB reactors (ref [13]), cited as an alternative (anaerobic sludge digestion) route to recovering nutrients without external supplementation.
- [[Buhmann, Waller, Wecker and Papenbrock 2015]] — halophyte biofiltration for nutrient-rich saline water (ref [40]), cited re: chelated-iron supplementation being required for healthy AP plant biomass.
- [[Bittsánszky et al. 2016]] — nutrient supply of plants in aquaponic systems (ref [43]), cited to support that fish effluent is typically nutrient-poor, especially in micronutrients.
- [[Goddek et al. 2015]] — challenges of sustainable and commercial aquaponics (ref [44]), cited on the tension between nutrient supplementation and AP's sustainability goals.

## Hydroponic system type and grow media

**This paper:** Hydroponic system type accounted for 11.25% of total heterogeneity (p.6); pooled by system, deep-water culture (DWC, K=9 studies) showed the best average AP performance (mostly positive effect sizes beyond the null), media-based systems (K=6) were intermediate, and nutrient film technique (NFT, K=7) performed worst (Figure 5A). Grow media contributed comparatively little to heterogeneity (0.44%, p.6): pooled media-based AP performed poorly overall, but organic media specifically outperformed inorganic media types (Figure 5B) — light expanded clay aggregate (LECA, K=1 study) had a favourable response ratio, while perlite (K=3) performed worst among named media, and studies using no distinct grow media (DWC/NFT, grouped as "none," K=15) were intermediate.

**Compared with:**
- [[Sirakov et al. 2017]] — comparison of two production technologies and two substrate types in an experimental aquaponic system (ref [50]), cited re: lettuce performing better in raft (DWC) than LECA media-bed technology.
- [[Schmautz et al. 2016]] — tomato productivity/quality across three hydroponic methods in aquaponics (ref [51]), cited as a contrasting case where HP system type had no significant influence on tomato yield.
- [[Roosta and Afsharipoor 2012]] — cultivation-media effects on strawberry growth in hydroponic vs. aquaponic systems (ref [14]), cited re: organic/inorganic media-ratio effects on AP crop yield.

## Crop species

**This paper:** Lettuce (K=10 studies) generally showed similar or better AP performance relative to cHP than other crops (Figure 6), which the authors attribute to most lettuce trials using DWC and/or nutrient-supplemented effluent. Tomato (n=5 effect sizes), eggplant (n=1) and spinach (n=1) showed no clear AP/cHP difference, though the authors caution these are inconclusive given so few effect sizes per crop; the babyleaf result (n=13) is flagged as coming from a single study and therefore potentially subject to within-study bias rather than a genuine crop effect. Crop species overall was a comparatively weak moderator (pooled response ratio 1.00, 95% CI 0.63–1.59, i.e. essentially no net effect once pooled across crops), and the authors attribute crop-level differences to nutrient demand — fruiting crops like tomato and cucumber need more nutrients than most AP systems (especially unsupplemented ones) can supply.

**Compared with:**

## Aquatic organism / fish species and age composition

**This paper:** Tilapia (K=8) and carp (K=6, all carp types including koi pooled together) were the most-studied fish; rainbow trout and *Pangasius* each appeared in two studies, with crayfish and shrimp also represented. Effluent from tilapia, carp and *Pangasius* was associated with poorer relative AP-vs-cHP yield (Figure 7A); results for perch, crayfish, shrimp and catfish are described as inconclusive due to small sample sizes, and the *Pangasius* result is flagged as coming from a single study. Fish age composition also mattered: homogeneous-age fish populations (K=12) were associated with lower relative AP crop yield than heterogeneous-age populations (K=9), which the authors suggest is confounded by heterogeneous-age studies disproportionately using higher-effect-size taxa (crayfish, shrimp, catfish).

**Compared with:**
- [[Knaus and Palm 2017a]] — effects of fish biology on ebb-and-flow aquaponically cultured herbs in northern Germany (ref [32], *Aquaculture* 466), cited re: fish species influencing crop species choice and yield.
- [[Pinho, Lemos de Mello, Fitzsimmons and Emerenciano 2018]] — integrated pacu/red-tilapia production with scallion and parsley garnish (ref [33]), cited as a contrasting case finding no significant fish-species effect on crop yield.
- [[Knaus and Palm 2017b]] — effects of fish species choice on vegetables in aquaponics, spring–summer conditions, northern Germany (ref [53], *Aquaculture* 473), cited for the subgroup finding that tilapia and carp have similar effects on AP/cHP yield comparison.

## Aquaponic coupling type (recirculating vs. decoupled)

**This paper:** Both coupling types (recirculating/single-loop, K=20, and decoupled/multi-loop, K=1) showed lower relative AP crop yield than cHP (Figure 8A; pooled aquaponic-type response ratio 0.77, 95% CI 0.27–2.20). One study did not report coupling type. The authors caution strongly against generalizing the decoupled result, since it comes from a single study, and argue that coupling type alone does not determine yield outcomes — what matters is whether growth conditions (pH, nutrient concentration) are actively adjusted for the HP side, citing a case where a decoupled system underperformed cHP specifically because conditions were not adjusted.

**Compared with:**
- [[Pickens 2015]] — PhD thesis integrating RAS effluent with greenhouse cucumber and tomato production (ref [56]), cited for lower cucumber yield in a decoupled AP system vs. cHP fertilizer, attributed to unadjusted growth conditions.

## Stocking density and feed crude protein content (meta-regression)

**This paper:** Neither fish mean stocking density (range 0.5–~53 kg·m⁻³ across studies; 8 of 22 studies did not report it; most common values 7 kg·m⁻³ and 6.4 kg·m⁻³, K=3 each) nor feed crude protein content (range 30–48% across most studies, with one outlier study's feed CP estimated at 84% from its feed description) showed a significant relationship with effect size in meta-regression (Figure 9), and removing the identified outlier did not change the conclusion. The authors conclude that, within the range of practice represented in the pooled literature, increasing stocking density or feed protein content did not translate into higher AP crop yield relative to cHP.

**Compared with:** *(no external comparisons cited in this subsection beyond the paper's own meta-regression)*

## Publication bias

**This paper:** Publication bias was assessed via a funnel plot (built on sample size rather than standard error, because of the unweighted analytic approach) and Rosenthal's fail-safe number. The observed FSN of 353 exceeds the stated inconsequential-bias threshold of >120 (5k+10, k=22 studies), which the authors cite as evidence against publication bias being a major concern — while simultaneously noting the funnel plot itself appeared visibly asymmetric, and that the unweighted method and reliance on a formula from Brown and Sutton both limit how much weight to place on this reassurance.

**Compared with:** *(methodological reference only — no additional primary aquaponics studies)*

