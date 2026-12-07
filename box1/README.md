# Box 1 — public Fukushima demonstration

Data: `data/nra_emdb_item96_FY2011.csv`, downloaded 2026-12-07 from the Nuclear Regulation Authority
"Database for Radioactive Substance Monitoring Data" (https://radioactivity.nra.go.jp/emdb/),
item 96 (air dose rate, distribution survey), fiscal year 2011, English, UTF-8
(`/emdb/download/zip/96/2011/1/1`). Source: Environmental Radiation Monitoring Information Site
since the Great East Japan Earthquake (NRA). SHA-256 889f04bc…7a208f.

Scripts: `box1_analysis.py` (CV; `BS=20 TAG=_block20` for the 20 km sensitivity),
`box1_bootstrap.py` (block bootstrap), `box1_fig.py` (figure → manuscript/figs/box1.pdf).
Seed 20261207.
