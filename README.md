# jermap

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25009468.svg)](https://doi.org/10.5281/zenodo.25009468)

Research compendium for the review

**Estimation or classification? What post-accident contamination mapping can learn from radon priority-area delineation**
Myeongsik Shin, Jihee Lee, Ku Kang (submitted to the *Journal of Environmental Radioactivity*).

The review tests a pre-specified hypothesis: decision-oriented post-accident radiocaesium maps report classification error at the decision threshold less often than radon priority-area maps. The protocol was frozen on 1 December 2026, before any study was coded.

| Folder | Content |
|---|---|
| `protocol/` | Codebook v2.0 (frozen; SHA-256 in `S1_codebook.sha256`) and dated amendments A1–A4 |
| `search/` | Search strings, identification counts, screening and sampling records, coding sheets, adjudicated codes, agreement statistics, analysis scripts (`secondary_analyses.py`, `agreement_stats.py`, `pooled_analysis.py`, `make_tableS3.py`, `agreement_gamma.py`) |
| `box1/` | Public Fukushima demonstration: NRA data (item 96, FY2011), cross-validation, block bootstrap and figure scripts |
| `manuscript/` | LaTeX source, bibliography (all DOIs verified), figure scripts (`figs/`), supplementary material |
| `references/` | BibTeX export |

Full texts of the reviewed articles are not included (copyright). Record identifiers in the coding files map to DOIs in `search/records_final.csv` and the full-text lists.

Reproduce the main numbers:
```
cd search && python3 secondary_analyses.py && python3 pooled_analysis.py && python3 agreement_stats.py
cd ../box1 && python3 box1_analysis.py && python3 box1_bootstrap.py && python3 box1_fig.py
```

Licence: CC BY 4.0 for data and documentation; MIT for code (see `LICENSE`). Cite as: Shin, M., Lee, J., Kang, K. (2026). jermap v1.0.0. Zenodo. https://doi.org/10.5281/zenodo.25009468
