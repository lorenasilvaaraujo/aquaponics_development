---
title: "Enhanced and cost-effective techniques used for plant growth in vertical agriculture"
citekey: "sangeethaEnhancedCosteffectiveTechniques2020"
year: 2020
type: technical-note
doi: "10.1016/j.matpr.2020.11.557"
url: "https://doi.org/10.1016/j.matpr.2020.11.557"
trials: 0
tags:
  - Type/Technical-Note
  - Region/South-Asia
---

# Enhanced and cost-effective techniques used for plant growth in vertical agriculture

> [!warning] This article has been WITHDRAWN by the publisher (retraction dated 2020-12-31)
> Crossref lists the title as "WITHDRAWN: Enhanced and cost-effective techniques used for plant growth in vertical agriculture" with a retraction record dated 2020-12-31. The paper was never assigned a volume or pages in Materials Today: Proceedings ("Article in Press"). The withdrawal covers the whole Proceedings of the International Conference on Emerging Trends in Materials Science, Technology and Engineering (ICMSTE2K21), not this paper alone.

## Metadata

* **Cite key:** sangeethaEnhancedCosteffectiveTechniques2020
* **Item type:** Conference Paper (Materials Today: Proceedings — Emerging Trends in Materials Science, Technology and Engineering, ICMSTE2K21)
* **Authors:** [[T. Sangeetha]], [[P. Ezhumalai]]
* **Affiliation:** CSE, J.N.N Institute of Engineering, Chennai, Tamil Nadu 601102, India (Sangeetha); R.M.D Engineering College, Kavaraipettai, Chennai, Tamil Nadu 601206, India (Ezhumalai)
* **Journal:** Materials Today: Proceedings, "Article in Press" — never assigned a final volume/page before the whole proceedings was withdrawn (2020-12-31); PDF header prints "Materials Today: Proceedings xxx (xxxx) xxx" throughout
* **Date:** Received 11 November 2020; Accepted 17 November 2020; "Available online xxxx" (never resolved to a final publication date on the PDF itself; Crossref's `published` field gives 12/2020)
* **DOI:** [10.1016/j.matpr.2020.11.557](https://doi.org/10.1016/j.matpr.2020.11.557)
* **Funding:** [not reported] — no funding/acknowledgements section anywhere in the 6-page PDF (only a CRediT authorship statement and a competing-interests declaration)
* **URL:** https://doi.org/10.1016/j.matpr.2020.11.557

## Abstract

As the population of India increases, the most of the land occupied for constructions and industrial works for their comforts. Due to this, the agriculture land is decreasing that results less food production and cannot supply necessary food for the increased population. The people already experience this problem during COVID-19 pandemic. The vertical agriculture is ideal solution that introduced to ensure food security. In this form of soilless agriculture, we use controlling environment to monitor plant growth, to record pH and EC levels daily, to test for disease detections, to supply water with required nutrients and to check CO2 concentration. In this paper, we observed that plant intakes changing at various stages such as germination, vegetative, reproduction and maturity stages. We proposed enhanced and cost-effective techniques for supplying all essentials of plants as much as they required according to their stage. We introduced two methods 1. To identify the vegetative stage based on plant height 2. To identify the reproduction stage using R-CNN algorithm. This helps to inform the farmer let to know the changes in plant stages in right time.

## Summary

This is a short (6-page) proceedings paper proposing an IoT-based monitoring system for indoor/vertical hydroponic farming, framed around the observation that a tomato plant's nutrient (NPK), CO2, and light needs change across germination, vegetative, reproduction, and maturity stages. The authors describe a sensing/control/notification architecture (humidity-temperature, pH, EC, CO2, and light sensors feeding an Arduino/Raspberry Pi stack, with alerts pushed to a "Farmer Assistant" smartphone app) and propose two specific automated stage-detection techniques: an ultrasonic (HC-SR04) sensor that flags the onset of the vegetative stage once measured plant height crosses a fixed 12 cm threshold, and a Faster R-CNN image-detection pipeline (ResNet50 backbone, trained on 500+ camera images) that flags the onset of the reproduction stage by detecting flowers. Neither technique is validated with a dataset, accuracy metric, or statistical test in this paper — each is illustrated with a single example smartphone-notification screenshot. The paper also tabulates general target environmental ranges (pH, EC, temperature, humidity, CO2, light hours) and stage-specific NPK ratios, presented as background design parameters rather than values measured by the authors' own system. No biological outcome (yield, growth rate, survival, tissue composition) of any kind is reported.

---

> [!info] Review scope
> - **Region / system covered:** Indoor/vertical soilless (hydroponic) tomato cultivation; a lab/prototype-scale demonstration system built by the authors (location within India not further specified beyond the Chennai-area author affiliations). Aquaponics named once, in passing, as one of three soilless-farming categories — not itself a covered system.
> - **Argument:** An IoT sensing/control/notification architecture — ultrasonic plant-height threshold (12 cm) to flag vegetative-stage onset, and a Faster R-CNN flower-detection model to flag reproduction-stage onset — can reduce labor and cost in vertical farming by alerting a (typically time-poor, urban) farmer exactly when to adjust nutrient ratios, CO2, and lighting as the crop moves between growth stages.
> - **Evidence base:** No original experiment, dataset, or statistical test. Tables 1-3 give environmental and nutrient parameter ranges without an inline citation for the specific numbers. The two proposed detection techniques are each demonstrated with one anecdotal single-instance screenshot (Figs. 6, 8), not a validation dataset.
> - **Typologies or frameworks introduced:** A three-part system architecture (sensing -> control/threshold-regulation -> mobile notification); an ultrasonic height-threshold rule for vegetative-stage detection (`x = h - d`, `d = (s * t)/2`); a Faster R-CNN pipeline (region-proposal network -> CNN feature extraction -> SVM classification -> bounding-box regression -> non-maxima suppression) for flower/reproduction-stage detection.
> - **Key figures cited:** pH 5.5-6.4, EC 2.0-3.5 mS, temperature 65-80°F, humidity 60-70%, CO2 800-1500 ppm, LED light 16-18 h/day (Table 1, target ranges — *[unclear source: not tied to a specific in-text citation next to the numbers themselves]*); vegetative-stage NPK ratio 7-9-5, reproduction-stage NPK ratio 5-15-14 (running text, p.3, same sourcing caveat).

---

## Proposed system architecture

**This paper:** Describes a three-part vertical-farming monitoring system: (1) sensing — DHT11 (humidity/temperature), a pH sensor, a TDS meter (EC), an infrared CO2 sensor, a LUX FC light-intensity sensor, and an HC-SR04 ultrasonic sensor, wired through an Arduino microcontroller and a Raspberry Pi board; (2) a control layer intended to keep each parameter within the Table 1 target ranges; (3) a "Farmer Assistant" mobile app receiving alerts via ThingSpeak cloud logging when a growth-stage transition is detected. No circuit diagram, bill of materials cost, or system-level test/uptime data is given — the "cost-effective" framing in the title is not quantified anywhere in the paper (no dollar/rupee figures for any component or for a baseline manual-monitoring comparison).

**Compared with:**
- [[Ruengittinun, Phongsamsuan, and Sureeratanakorn 2017]] — applied IoT for a smart hydroponic farming ecosystem (HFE), cited as a precedent for the mobile-notification architecture used here *(ref [5], p.2)*.
- [[Sihombing, Zarlis, and Herriyance 2019]] — Automatic Nutrition Detection System (ANDES) for hydroponic monitoring via microcontroller and Android smartphone, cited as a precedent for the sensing/app architecture *(ref [6], p.5)*.
- [[Abhiram, Kuppili, and Manga 2020]] — Smart Farming System using IoT for efficient crop growth, cited alongside this paper's sensor stack *(ref [8], p.2)*.
- [[Gour, Reddy, Sridhar, Vishuvardhan, and Ram 2020]] — IoT-based farming techniques in indoor environments, a brief survey, cited as general background *(ref [9], p.2)*.

## Vegetative-stage detection (plant height)

**This paper:** An HC-SR04 ultrasonic sensor mounted above the plant emits a 40 kHz sound pulse and times its reflection off the plant canopy to estimate height: `x = h - d` where `h` is sensor mounting height and `d = (s * t)/2` is the distance travelled (`s` = speed of sound, `t` = travel time). A fixed threshold of 12 cm triggers a "Vegetative Stage Begins" push notification to the farmer's phone (Fig. 6), logged via Arduino + Python + ThingSpeak cloud. No accuracy, false-positive/negative rate, or comparison against manual height measurement is reported — Fig. 6 shows one notification on one seedling tray as a proof-of-concept, not a validated test.

**Compared with:** (no external literature comparison given for the height-threshold method's accuracy specifically — refs [7]/[8] are cited earlier for ultrasonic sensing generally, not for this method's validation)

## Reproduction-stage detection (Faster R-CNN flower detection)

**This paper:** A Raspberry Pi camera captures images sent to cloud storage and then to a mobile device running an on-device TF-Lite inference model (Fig. 7 flowchart). The underlying detection pipeline (Section 4.1) is a Faster R-CNN: Selective Search region proposals -> ResNet50 (50-layer) feature extraction -> a fully-connected Region Proposal Network -> SVM classification -> bounding-box regression -> non-maxima suppression to collapse overlapping boxes. Training data: "more than 500 images" (JPEG, 3264x1832 px, Canon PowerShot camera) — no train/validation split, epoch count, loss curve, or accuracy/precision/recall metric is reported anywhere. A positive flower detection triggers a "Reproductive Stage Begins" notification (Fig. 8), again illustrated with a single example screenshot rather than a quantified validation run.

**Compared with:**
- [[Uijlings, van de Sande, Gevers, and Smeulders 2013]] — Selective Search for object recognition, the region-proposal algorithm this paper's R-CNN pipeline is built on *(ref [1], p.4)*.
- [[Oppenheim, Shani, and Edan]] — Tomato flower detection using Deep Learning, listed under "Further Reading" (not integrated into this paper's own method description, numbers, or a stated comparison — appears to be a citation of relevance rather than a benchmark this paper measures against) *(p.6)*.

## NPK, CO2, and light requirements across plant growth stages

**This paper:** Table 3 gives qualitative ideal NPK levels by stage (Vegetative: N High / P Medium / K High; Reproduction: N Low / P High / K High), and running text (p.3) gives numeric ratios: 7-9-5 (N-P-K) for the vegetative stage, 5-15-14 for the reproductive stage. CO2 targets: ambient ~400 ppm (0.04%) is described as sufficient only at germination; 800-1500 ppm is needed at vegetative/flowering stages (Fig. 3); CO2 is reduced once growth stops at maturity, and the paper separately warns that "excess supply of CO2 severely causes plant damages" without giving an upper safety limit. Light: 8-10 h/day at seedling stage, 16-18 h light + 8 h darkness at vegetative stage, tapering to 10 h at the reproductive stage; the LED temperature range for germination/growth is given as 71-80°F. None of these numbers are attributed to a measurement taken on the authors' own prototype system — they read as general/ideal design targets for hydroponic tomato, restated from the sensor/hydroponics literature the paper cites elsewhere, without a specific citation attached to each individual figure.

**Compared with:** (no external literature comparison given for these specific numeric ranges — see Review scope's "Key figures cited" sourcing caveat)

