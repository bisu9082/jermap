# PRISMA stage 1 — identification and title/abstract pre-screen (2026-12-01)

Source: OpenAlex, `title_and_abstract.search`, articles 1990–2026 (strings in `search_strings.json`).
Pre-screen: rule-based, AI-assisted (`screen.py`), reason code for every exclusion. Records without an abstract go to full-text check.

| | Radon (R) | Terrestrial gamma (G) | Post-accident (A) | Total |
|---|---|---|---|---|
| Identified | 2253 | 295 | 425 | 2973 |
| After de-duplication (assigned to one community) | 2245 | 246 | 425 | 2916 |
| Excluded at title/abstract | 681 | 10 | 42 | 733 |
| Included at title/abstract | 925 | 167 | 237 | 1329 |
| No abstract → full-text check | 639 | 69 | 146 | 854 |
| JER records (include + full-text check) | 126 | 25 | 77 | 228 |

A subgroups (included at T/A): Fukushima 137, Chernobyl 100.

Exclusion reasons — R: Radon-transform/imaging 349, no map 123, non-English 103, radon in water only 70, review 19, marine 9, model-only 8. G: non-English 4, model-only 3, review 2, marine 1. A: marine 21, non-English 17, model-only 3, other 1.

Known gap: OpenAlex lacks abstracts for most Elsevier (incl. JER) records; Crossref also lacks them; Semantic Scholar requires an API key. Abstracts to be completed from a Scopus export.

## Scopus strings (to run via institutional access)
R: TITLE-ABS-KEY(radon AND (map OR mapping OR "priority area*" OR "prone area*" OR "radon potential" OR "hazard index")) AND PUBYEAR > 1989 AND DOCTYPE(ar)
G: TITLE-ABS-KEY(("terrestrial gamma" OR "gamma dose rate" OR "ambient dose rate" OR "absorbed dose rate in air" OR "external dose rate") AND (map OR mapping)) AND NOT TITLE-ABS-KEY(fukushima OR chernobyl OR chornobyl) AND PUBYEAR > 1989 AND DOCTYPE(ar)
A: TITLE-ABS-KEY((fukushima OR chernobyl OR chornobyl) AND (caesium OR cesium OR radiocesium OR radiocaesium OR "dose rate" OR "137Cs") AND (map OR mapping OR interpolation OR kriging OR "spatial distribution")) AND PUBYEAR > 1989 AND DOCTYPE(ar)
Export: CSV, fields "Citation information" + "Abstract & keywords".
