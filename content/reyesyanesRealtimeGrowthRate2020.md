---
title: "Real-time growth rate and fresh weight estimation for little gem romaine lettuce in aquaponic grow beds"
citekey: "reyesyanesRealtimeGrowthRate2020"
year: 2020
type: methods
doi: "10.1016/j.compag.2020.105827"
url: "https://doi.org/10.1016/j.compag.2020.105827"
trials: 0
tags:
  - Type/Methods
  - Region/NorthAmerica
  - Plant/Lettuce
---

# Real-time growth rate and fresh weight estimation for little gem romaine lettuce in aquaponic grow beds

## Metadata

* **Cite key:** reyesyanesRealtimeGrowthRate2020
* **Item type:** Journal Article
* **Authors:** [[A. Reyes-Yanes]], [[P. Martinez]], [[R. Ahmad]]
* **Affiliation:** Laboratory of Intelligent Manufacturing, Design, and Automation (LIMDA), Department of Mechanical Engineering, University of Alberta, Edmonton, AB T6G 2G8, Canada (Reyes-Yanes, Martinez, Ahmad); Department of Civil and Environmental Engineering, University of Alberta, Edmonton, AB T6G 2W2, Canada (Martinez, second affiliation)
* **Journal:** Computers and Electronics in Agriculture 179 (2020) 105827
* **Date:** 12/2020; "Available online 14 October 2020," received 10 April 2020, revised 30 September 2020, accepted 7 October 2020
* **DOI:** [10.1016/j.compag.2020.105827](https://doi.org/10.1016/j.compag.2020.105827)
* **Funding:** Council on Science and Technology (CONACYT), Mexico (File No. 2018-000039-01EXTF-00050); Transportes Pitic Scholarship; Natural Sciences and Engineering Research Council of Canada (NSERC) (Grant File No. ALLRP 545537-19 and RGPIN-2017-04516)
* **URL:** https://doi.org/10.1016/j.compag.2020.105827

## Abstract

Computer vision systems' interest in food grading has been increasing and adopted due to the non-destructive and contactless features of the process. Aquaponics technique, on the other hand, is a farming method that combines a recirculating aquaculture system and soilless hydroponics agriculture promising to be one of the answers to sustainability in the food industry. Lack of intelligent real-time approaches to monitor and track plant growth is hindering the transition of aquaponic systems towards automation and commercialization. Computer vision can promote further contributions in smart applications in aquaponics; therefore, a methodology is proposed to measure in real-time the growth rate and fresh weight of crops in multi-instance setups. The proposed system uses image-processing techniques, deep learning, and regression analysis to estimate the size of the crops as they grow using image segmentation. Then, a correlation between the size of the crops and their fresh weight is modelled. For common little gem romaine lettuce, the size of crops and fresh weight is estimated with an overall error of 30 mm (18.7%) and 0.5 g (8.3%), respectively.

## Summary

The authors built a multi-instance MASK-RCNN model to segment leafy-vegetable plants from top- and side-view camera images and used the resulting masks to estimate two "key performance metrics": a real-time growth rate (from frame-to-frame change in segmented leaf area) and fresh weight (from a linear regression on image-derived height, depth, width, and side/top area). The segmentation model was trained on 1,350 images (3,150 labelled instances) pooled from the authors' own photos and Google Image searches, covering several leafy species (lettuce, spinach, basil, etc.), so it would generalize beyond the target crop. The method was then validated on three Little Gem Romaine lettuce plants grown together in a single CropKing NFT Desktop hydroponic system, photographed by two fixed webcams every 30 minutes and manually measured (width, depth, height, weight) twice daily as ground truth. Estimated dimensions tracked manual measurements reasonably well early in growth but diverged later, mainly because adjacent leaves began to occlude one another (plants 1 and 2) starting around day 11, adding roughly 10% extra error relative to the unoccluded plant 3. The best fresh-weight regression model (all extracted features except volume) achieved an RMSE of 0.42 g. The paper reports no biological treatment comparison of any kind — it is a technique-validation study using a single monitoring run, not an experiment with aquaponic vs. hydroponic or any other treatment arms.

---

> [!info] Experiment data
> - **Location:** Laboratory of Intelligent Manufacturing, Design, and Automation (LIMDA), Department of Mechanical Engineering, University of Alberta, Edmonton, Alberta, Canada — an indoor bench-top setup (wooden structure with a polyethylene humidity cover), not a greenhouse or production facility.
> - **Design:** No treatments, no comparison groups. Two sequential phases: (1) **Model building** — MASK-RCNN trained on a pooled image database (1,350 images / 3,150 labelled instances, mixed sources, multiple leafy species) using the Abdulla (n.d.) Keras/TensorFlow implementation; (2) **Model validation** — a single hydroponic NFT run of 3 Little Gem Romaine lettuce plants (one CropKing NFT Desktop System, 3 plants per image), monitored with two calibrated webcams (top + side view, 1920x1080 px, one image pair every 30 min from 06:00-18:00) and twice-daily manual ground-truth measurements (width, depth, height via calliper, 0.01 mm resolution; weight via digital scale, 0.01 g resolution, corrected for rockwool moisture).
> - **Replicates / n:** 3 plants total (not a replicated treatment design — this is the paper's entire validation sample). 750 total images collected during validation (375 top-view + 375 side-view).
> - **Duration:** Results (Section 4, opening sentence) states the validation batch "are monitored for 15 days." Methods (Section 3.2.1) separately states manual measurements were taken twice daily "during the same period (21 days)."
> - **Statistics:** No hypothesis test, ANOVA, or treatment comparison (there are no treatments). Root Mean Squared Error (RMSE) used to quantify segmentation-vs-manual-measurement discrepancy (dimensions, Table 2) and weight-prediction error (Table 5); ordinary least-squares linear regression (scikit-learn, Python), 70%/30% train/validation split, for the fresh-weight model.
> - **[[Plant dimension estimation]]:** Manual-vs-model RMSE (Table 2) — Plant 1: height 11.31 mm, depth 30.22 mm, width 28.70 mm; Plant 2: height 10.61 mm, depth 24.53 mm, width 21.81 mm; Plant 3: height 14.71 mm, depth 22.34 mm, width 12.31 mm.
> - **[[Growth Rate (crop imaging)]]:** Average growth rate per plant (Table 3, area-based, Eq. 8) — Plant 1: 18.17% (side view) / 18.09% (top view); Plant 2: 16.21% / 16.31%; Plant 3: 21.06% / 19.93%. Literature comparison figure cited by the authors: ~21% average reported growth rate for the same crop *[secondary, cites J.Y. Lu et al. 2019]*.
> - **Fresh weight model (Table 5-6):** Best RMSE = 0.42 g using all extracted features except Volume (vs. 0.52 g all-parameters, 0.54 g excl. Depth, 0.66 g excl. Width). Regression coefficients: Height -0.000859, Depth +0.001044, Width +0.005135, Side Area -0.000007, Top Area +0.000042, Intercept +0.246012.
> - **Headline validation error (Abstract/Conclusion):** overall crop size (length/width) estimated within 30 mm (18.7%) of manual measurement; fresh weight estimated within 0.5 g (8.3%).

---

## Growth rate estimation

**This paper:** Growth rate is computed per plant per image as the percentage change in segmented leaf area between consecutive time points (Eq. 8, `GR = a_i*100/a_{i-1}`), not from a linear dimension. Averaged over the validation run, the three plants' growth rates ranged 16.2-21.1% (side view) and 16.3-19.9% (top view) (Table 3), tracking each plant's individual vigor rather than a treatment effect — there is no treatment being tested. A degree-4 polynomial fit (Eq. 12, coefficients in Table 4) is offered as a smoothed area-vs-time growth curve, presented as a reusable "real-time" indicator a grower could act on, though the paper does not validate the polynomial fit itself against an independent dataset.

**Compared with:**
- [[Lu et al. 2019]] (J.-Y. Lu, C.-L. Chang, Y.-F. Kuo) -- MASK-RCNN-based lettuce growth-rate monitoring in NFT channels; this paper's own literature benchmark, cited as "reported growth rates in literature are around 21% on average" for the same crop *(p.6)*. This paper's own Plant 3 side-view rate (21.06%) matches closely; Plants 1-2 (16-18%) are lower.
- [[Yeh et al. 2014]] -- automated growth-measurement system for leafy vegetables in a hydroponic system, camera moving along channels, contour-based area/height growth curves; cited as an earlier precedent for image-based growth curves *(p.2)*.
- [[Zhang et al. 2020]] -- CNN-based growth monitoring of greenhouse lettuce, addressing noise interference versus traditional computer-vision approaches *(p.2)*.

## Fresh weight estimation

**This paper:** Fresh weight is predicted by ordinary linear regression on image-derived features (height, depth, width, side-view area, top-view area), calibrated against manual digital-scale weights corrected for rockwool moisture. Volume (computed from height x depth x width) was tested as a candidate predictor but excluded from the best model — including it worsened RMSE (0.52 g vs. 0.42 g, Table 5), which the authors attribute to Volume's correlation with the other geometric features (redundant information) rather than to Volume being a poor predictor per se; this reasoning is the authors' own interpretation, not separately tested.

**Compared with:**
- [[Jung et al. 2015]] -- two image-processing methods correlating hydroponic lettuce leaf-area images with weight via regression; direct methodological precedent for this paper's approach *(p.2)*.
- [[Mortensen et al. 2018]] -- lettuce segmentation in coloured 3D point clouds for fresh-weight estimation; cited as a 3D alternative to this paper's 2D moment-based approach *(p.2)*.
- [[Campillo et al. 2008]] -- using digital images to characterize canopy coverage/light interception in processing tomato; cited as establishing fresh-weight/area correlation as a metric the agricultural community wants *(p.2)*.

## Model architecture and validation design

**This paper:** Leaf segmentation uses the MASK-RCNN framework (He et al. 2017, Abdulla n.d. implementation), trained for 30 epochs (training loss 0.21, validation loss 0.31, Fig. 3) on a pooled 1,350-image / 3,150-instance database spanning multiple leafy species so the model generalizes beyond the target crop. Camera calibration (Zhang, 2004 method) corrects radial/tangential distortion before feature extraction; image moments (via Green's theorem / OpenCV contour-following, Suzuki and Be 1985) yield area, centroid, and — combined with bounding-box coordinates — height/width/depth per plant per frame.

**Compared with:**
- [[Paturkar et al. 2020]] -- non-destructive 3D reconstruction of chilli plants from a single camera for outdoor growth monitoring; cited as an alternative single-camera 3D approach *(p.2)*.
- [[Cavallo et al. 2019]] -- computer-vision quality classification of table grapes by colour-level image processing, contactless food-grading precedent motivating this paper's framing *(p.2)*.
- [[Bai et al. 2018]] -- rice-spike detection via SVM + CNN cascade, cited as a precedent for combining classical image processing with deep learning to reduce false positives *(p.2)*.

