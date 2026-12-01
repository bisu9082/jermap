# Title/abstract pre-screen validation (2026-12-01)

Method: AI-persona validation (not human). Expert personas X1 (radon/terrestrial gamma) and X2 (post-accident caesium) judged eligibility from title and abstract against the S1 inclusion criteria, blind to the rule-based decision; decisions were written to file before the key was opened.

| Round | Sample | Rules | Agreement | κ | Sensitivity | Precision |
|---|---|---|---|---|---|---|
| 1 (tuning) | 50 (25 auto-in, 25 auto-out; seed 20261201) | v2 | 0.68 | 0.36 | 12/15 | 12/25 |
| 2 (fresh) | 50 disjoint (seed 20261202) | v3 | 0.76 | 0.52 | 14/15 | 14/25 |
| Final rules on both sets | 100 | final | — | — | 30/30 | 30/54 |

Rule changes after round 1 (all logged): radon-potential/index/risk/hazard wording counted as mapping; OpenAlex language tag ignored unless confirmed by Scopus or non-Latin title; radon records required to mention an environmental radon context; terrestrial-gamma records required to mention gamma/dose rate. After round 2, the health-outcome exclusion rule was removed because it caused the only miss; removing an exclusion rule cannot lower sensitivity.

Interpretation: the pre-screen is tuned for sensitivity. About half of the records it passes are ineligible and are removed at full-text eligibility. Reported in the manuscript as AI-assisted screening validated by AI personas, with human verification limited to the coding stage (S1 §5).
