---
title: "Aquaponics and the crossroads of profitability and sustainability viewed through sensitivity and risk modeling"
citekey: "lobanovAquaponicsCrossroadsProfitability2025"
year: 2025
type: lca
doi: "10.1016/j.jclepro.2025.146674"
url: "https://doi.org/10.1016/j.jclepro.2025.146674"
tags:
  - Type/Life-Cycle-Assessment
  - Topic/Techno-Economics
  - Topic/Modelling
  - Topic/LCA
---

# Aquaponics and the crossroads of profitability and sustainability viewed through sensitivity and risk modeling

## Metadata

* **Cite key:** lobanovAquaponicsCrossroadsProfitability2025
* **Item type:** Journal Article
* **Authors:** Victor Lobanov, Joe Pate, François Latrille, Alyssa Joyce
* **Journal:** Journal of Cleaner Production 528, 146674
* **Date:** 2025
* **DOI:** [10.1016/j.jclepro.2025.146674](https://doi.org/10.1016/j.jclepro.2025.146674)
* **URL:** https://doi.org/10.1016/j.jclepro.2025.146674

## Abstract

Aquaponics integrates aquaculture effluent with hydroponic crop production, offering a resource- and water-efficient alternative to conventional agriculture. However, its economic viability remains contested, with many commercial operations having short lifespans. This study develops a financial modelling framework to evaluate aquaponics profitability and sustainability by analyzing the sensitivity of Net Present Value (NPV) and Internal Rate of Return (IRR) to variations in aquaculture, hydroponics, and facility operational parameters. A 73-parameter financial model was built. Sensitivity and elasticity analyses ranked parameters by their influence on NPV and IRR over realistic ranges. Monte Carlo simulations estimated the likelihood of positive returns, while Latin Hypercube Sampling of truncated normal distributions identified parameter combinations yielding optimal outcomes. Life Cycle Analysis (LCA) and Green Asset Ratio (GAR) were applied to assess environmental impacts and eligibility for sustainable financing.

## Summary

| Item | Detail |
|---|---|
| Study type | Financial model in R: NPV and IRR over 5 years; sensitivity and elasticity analysis; Monte Carlo simulation and Latin hypercube sampling; life cycle analysis and EU Green Asset Ratio |
| Sizing rule | Starts from yearly crop production (base 10,000 kg plants a year); fish production is scaled so that fish waste covers the plants' nitrogen demand, with little added fertiliser |
| Sources of values | Peer-reviewed literature plus farm-level figures from Regen Aquaculture (cited as Pate 2025) |
| Main result (abstract) | Mean five-year NPV **−21,991** ± 54,800 US\$; IRR 4.8 ± 12.2%; only about 25% of simulations positive |
| Main drivers (abstract) | Labour, managerial efficiency, production yield and market price; plant revenue matters more than fish revenue |
| Environment (abstract) | Electricity is the largest contributor to global warming potential (about 20,000 kg CO2-eq a year, median), then infrastructure maintenance; Green Asset Ratio 46–94% |
| Fish assumptions (Table 1; base, range) | FCR 1.1 (0.8–1.5); feed 2.2 US\$/kg (1–4.4); feed protein 32% (28–45); feed P 1.2% (0.8–1.5); fingerlings 0.55 US\$ (0.1–2.5); fish price 10 US\$/kg (2.2–50); harvest size 1 kg (0.5–2.2); survival 0.95 (0.8–0.98); energy 2 kWh per kg fish a year (1–10); water 1,000 L per kg fish (333–2,000); oxygen 0.3757 m3 per kg feed; investment 2 US\$ per kg fish (1.5–3.98); surface productivity 20 kg fish/m2 (10–30); remineralisation 50% (5–95%) |
| Plant assumptions (Table 2; base, range) | Canopy productivity 100 kg/m2/yr (50–150); energy 10 kWh per kg plant a year (1–200); water 25 L per kg (0–250); plant price 17.5 US\$/kg (3–22.05); seeds 0.001 US\$ (0.0001–0.06); N in plants 4 g/kg (2.9–5.5); P 0.6 g/kg (0.3–1.2); investment 2 US\$ per kg plants (0.5–50); processing efficiency 0.95 (0.8–0.99) |
| Business assumptions (Table 4; base, range) | Building 25 US\$/m2 (10–200); construction 50 US\$/m2 (10–200); energy 0.10 US\$/kWh (0.01–0.3); labour 45,000 US\$ per FTE (30,000–60,000); manager 60,000 US\$ (45,000–120,000); land 20 US\$/m2 (0.5–50); discount rate 10% (7–48%); horizon 5 years (4–10); depreciation building 25 years, equipment 15 years; operating capital reserve 12 months (6–60); water 0.005 US\$/L |

## Key findings

Paraphrased from the paper; page numbers are the article's pages (J. Clean. Prod. 528, 146674).

1. The economic viability of aquaponics is contested and many commercial farms are short-lived (p. 1).
2. In the simulations only about a quarter of parameter combinations gave a positive NPV or IRR over five years (p. 1).
3. Labour, managerial efficiency, yield and market price drive profitability, and plant revenue has more influence than fish revenue (p. 1).
4. The literature disagrees on scale: some studies find small farms of about 100 m2 unprofitable and farms above 1,000 m2 profitable, others the opposite (p. 2).
5. Electricity price ranges widely (about 0.08–0.37 €/kWh for industrial users in the EU and USA) and weighs on energy-intensive controlled-environment farms (p. 2).
6. Existing models often ignore how the fish and plant units depend on each other, for example how production volume sets infrastructure needs (p. 2).

## Limitations (stated by the authors)

- The farm is theoretical and generalised; the growing system is not specified (p. 4).
- Calcium carbonate is charged to the fish side although calcium is also a plant nutrient (p. 4).

## Next research needs (stated by the authors)

- Use the ranked parameters to target research on cost reduction; apply the framework to other circular systems (p. 1, 3).

## Related notes

- [[quagrainieEconomicAnalysisAquaponics2018]]
- [[suhlAdvancedAquaponicsEvaluation2016]]
