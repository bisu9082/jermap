# PRISMA stage 2 — OpenAlex + Scopus merged (2026-12-01)

| | Radon (R) | Terrestrial gamma (G) | Post-accident (A) | Total |
|---|---|---|---|---|
| OpenAlex identified | 2253 | 295 | 425 | 2973 |
| Scopus identified (exported) | 2055 | 307 (251 exported*) | 439 | 2801 |
| Unique after merge and de-duplication | 2801 | 282 | 577 | 3660 |
| Excluded at title/abstract | 1128 | 19 | 106 | 1253 |
| Included at title/abstract | 1577 | 256 | 441 | 2274 |
| No abstract → full-text check | 96 | 7 | 30 | 133 |
| JER records (all) | 154 | 29 | 121 | 304 |
| JER included at title/abstract | 112 | 25 | 95 | 232 |

Source overlap: both 1926, OpenAlex only 976, Scopus only 758.
A subgroups (included): Fukushima 223, Chernobyl 204, other 14.

\* Scopus displayed 307 hits for G; the CSV export contained 251 records. Recorded as a data note; G is descriptive (bridge) in the analysis plan.

Exclusion reasons — R: radon transform/imaging 445, no map 350, non-English 151, radon in water only 131, review 25, model-only 13, marine 13. G: non-English 8, model-only 6, no map 3, review 2. A: marine 43, non-English 33, no map 21, model-only 7, other 2.

Licensing: Scopus exports and abstracts are kept out of this public repository (`.gitignore`). `records_stage2.csv` holds identifiers and decisions only.

Pre-screen validation: 50 records (25 auto-included, 25 auto-excluded; seed 20261201) in `screen_validation_50_blind.csv` for human verification; key withheld.
