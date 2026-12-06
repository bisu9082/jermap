# Amendment A4: operational rules for D0, D1–D3 and eligibility

- Date proposed: 2026-12-06
- Approved by the corresponding author: 2026-12-06
- Trigger: verifier 1 returned the verification sheet. D0 agreement with the first pass was low (κ = 0.32, n = 19). The first pass coded statements of the same type inconsistently, for example "allows identification of radon-prone areas" (J46 decision vs #15 non-decision). Several included decision maps had no own map product.
- Timing: approved after verifier 1's results and before verifier 2's results. Verifier 1's interim scenarios were already visible when A4 was approved. Two safeguards are therefore reported:
  1. a strict-rule sensitivity analysis (clause i only);
  2. κ computed against the original codebook, before A4.

## 1. D0 = decision

The authors state, about **their own map**, either of the following.

- **(i) Purpose or use.** The map is used, or intended to be used, to designate, zone, prioritise, lift or remediate.
- **(ii) Decision category.** The map identifies or delineates areas belonging to a **named decision category**:
  - radon-prone, radon-affected or priority area;
  - evacuation, restriction or decontamination zone;
  - land-use suitability against a stated limit.

  Clause (ii) also covers a map that ranks areas for a **named action**, such as measurement priority or remediation priority. Hedged wording ("may", "can", "allows") qualifies under (ii).

Not decision:

- generic utility with no named category or action, e.g. "useful for decision-makers or authorities", "contributes to risk management";
- risk communication;
- input to another map;
- recommendations for further study or measurement;
- sentences describing another programme or policy as background rather than the paper's own map.

The statement may appear anywhere in the paper. For every decision map, the clause used is recorded as `d0_clause` = i or ii.

- **Primary analysis:** clauses (i) and (ii).
- **Sensitivity analysis:** clause (i) only.

## 2. D1–D3 clarifications

- **D1 = 2:** the numeric threshold applied to the map's decision classes is stated. Adopted national reference levels count. Thresholds mentioned only as context, e.g. another country's limit, give D1 = 1.
- **D2 = C:** requires a validation metric of the map. Relationship statistics between a predictor and the target do not count, e.g. R² or correlation between soil-gas radon and indoor radon.
- **D3 = 3:** includes the per-unit fraction above a reference level shown for mapping units (grid cell, postcode, geological unit). This is the per-unit exceedance probability already in the codebook. Confidence intervals of unit means alone give D3 = 2.

## 3. Eligibility (application of S1 "Inclusion / Exclusion")

A study is included only if it produces **its own** spatial map (continuous surface or zones) from measurements. The following are excluded:

- studies that use an existing map only as input, exposure or sampling frame, e.g. epidemiology, evaluation of building regulations, sample selection;
- statistical or methodological studies without a map product;
- point classifications without spatial prediction;
- survey statistics without a map;
- items that are not peer-reviewed articles, e.g. news features.

Excluded studies that quantify classification error at a stated threshold go to the A3 item 4 set: the pooled all-D0 analysis and the §4 discussion.

The criterion is applied to **all** included decision maps, not only to verified ones.

## 4. Verification

- κ is reported against the original codebook (first pass vs verifier), per verifier and pooled.
- κ is reported with and without the three Track A items whose first-pass codes were visible in the verifier's Track B sheet (V04, V17, V39).
- Disagreements are resolved under A4 by the corresponding author.
- Verifier 2's instructions are unchanged.

## 5. Deviation log

The human verifiers are two co-authors (신명식, 이지희), not the corresponding author (S1 §Coding and verification, item 2). This decision was recorded on 2026-12-05.

## 6. Addendum A4.1 — adjudication by majority (approved 2026-12-06)

- Three coders per verified paper: first pass (Claude), human verifier (co-author), blind AI recoder. The blind AI recoder is a separate agent with no access to earlier codes; it codes from the full text only, under S1 + A4.
- **Rule:** a code agreed by ≥ 2 of 3 coders is final.
- The corresponding author decides only:
  - three-way splits;
  - every disagreement on D2 ∈ {K, B} (the primary-estimand numerator);
  - the COI study (#8), decided by verifier 2 and confirmed by the corresponding author, outside the majority rule.
- Low-stakes AI-only calls (#10, #36, S01; no K/B impact) are resolved by first pass + blind AI recoder agreement. If the two disagree, the corresponding author decides.

## 7. Agreement statistics (pre-specified before verifier 2 and blind recode results)

For D0 (binary decision vs not), D1 (ordinal), D2 (nominal; K/B vs C/N also binary), F1 and D3 (ordinal), the following are reported.

**Pairwise** (first pass–human, first pass–AI, human–AI):
- percent agreement with Wilson 95% CI;
- Cohen's κ (weighted quadratic κ for D1 and D3) with bootstrap 95% CI (2000 resamples, seed 20261206);
- Gwet's AC1 (robust to skewed prevalence);
- PABAK for binary items.

**All three coders:**
- Fleiss' κ;
- Krippendorff's α (nominal for D0/D2/F1; ordinal for D1/D3) with bootstrap CI.

**Reporting conditions:**
- κ against the original codebook (first pass vs human), before A4 adjudication.
- κ with and without V04, V17, V39 (blinding breach).
- Per verifier and pooled.

**Interpretation bands** (Landis & Koch), quoted as descriptive only:
- < 0.40 poor–fair;
- 0.41–0.60 moderate;
- 0.61–0.80 substantial;
- > 0.80 almost perfect.
