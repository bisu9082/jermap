# Protocol amendment A1 (pre-coding)

- Date: 2026-12-01 23:35 KST. Approved by Ku Kang before any D1–D6 coding.
- Frozen codebook S1 v2.0 (sha256 e557c04e…3d3) is unchanged; this file amends the sampling section only.

## Reason
Abstract-level triage of the JER census (240 records) gave 152 eligible/uncertain records, already above the
coding cap of 150, while community A yielded only 2–8 decision-oriented maps (R: 18–36). Following the original
sampling text would either breach the cap or leave A far below 20 decision-oriented maps.

## Changes
1. Eligibility + D0 classification is a census of all title/abstract-included records; the 150 cap applies only to full D1–D6 coding.
2. Full coding set = all D0 = decision maps (R ≥ 20; A = all found) + G ≥ 15 + random fill of non-decision R/A up to the cap.
3. Non-JER A records (342) are triaged at abstract level in seeded random order (seed 20261201, shuffled within decade);
   decision candidates go to full-text confirmation first; stop at 20 confirmed or when exhausted (consistent with the original "pool exhausted" clause).
4. Add a random sample of 20 non-JER R records (same seed).
5. Add a sensitivity analysis of the primary contrast by journal (JER vs non-JER).

Primary estimand (Δ among decision maps) is unchanged.
