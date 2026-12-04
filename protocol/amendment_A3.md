# Protocol amendment A3 (approved)

- Date proposed: 2026-12-05; approved by Ku Kang 2026-12-05 05:52 KST
- Trigger: full-text audit of abstract-level D0 judgements (search/sensitivity_fulltext_d0.csv)

## Findings that motivate A3
- Targeted audit (15; 12 retrieved): 0 decision-oriented maps; 1 method paper (Masoudi et al. 2020) reports a classification error at a threshold.
- Random audit (20; 18 retrieved): abstract "non-decision" turned out decision-oriented in 2/10 R and 1/8 A (false-negative rate R 0.20 [0.06, 0.51], A 0.13 [0.02, 0.47], Wilson).
- Citation tracking (5): 0 decision-oriented maps; one off-pool paper uses Kappa on thresholded features (eligibility unresolved).

## Proposed changes
1. The three decision-oriented maps found by the audit (S18, S20, S32) join the decision set and are coded like the others.
2. **JER census completed at full-text level for D0**: all remaining JER records judged non-decision from the abstract (70 unaudited: R ~37, A ~33) are checked in full text for D0, honouring the JER census.
3. Non-JER records: no further full-text D0 screening; the false-negative rate is reported, and the primary contrast is re-estimated under a sensitivity scenario in which missed decision maps carry the K/B share observed among audited non-decision maps.
4. Methods papers that quantify classification error without a stated decision use (e.g., Masoudi 2020) are reported in the pooled all-D0 analysis and discussed in §4; they do not enter the primary estimand.
