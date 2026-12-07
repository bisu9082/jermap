# jermap — review panel v3 (5 members) · 2026-12-07

> Change from v2: the editor personas are now defined in the same depth as the expert personas. Each member has the following:
> - a profile of how they actually work;
> - an explicit checklist they apply to every deliverable;
> - their typical "reject triggers";
> - their own blind spot, which the other members are expected to cover.
>
> No real names are used (rule 1). Each member is defined by role and expertise only.

## Operating rule (every deliverable, every round)
1. **Independent evaluation.** Each member writes 2–4 numbered findings. Each finding states:
   - severity: **M** = major, would trigger a revision request; **m** = minor; **S** = suggestion;
   - the exact location;
   - the concrete fix.
2. **Score.** Each member gives a score on the deliverable:
   - **A**: accept as is;
   - **R1**: minor revision;
   - **R2**: major revision;
   - **X**: reject or redo.
3. **Discussion.** Conflicts between members are named and resolved with reasons. One member may veto only within their declared remit.
4. **Consensus.** The panel lists the actions, who does each, and the order. It states what would change the decision.
5. **Re-evaluation.** After the fixes are applied, the members who scored R2 or X re-score. The loop ends at A or R1 from all members.

---

## E1 · Editor-in-Chief (radioecology; 20+ years; decides on proposals and final acceptance)
- **Reads for:** fit to the journal's scope; whether the review gives a radioactivity-specific contribution beyond a methods tutorial; whether the conclusions follow from the evidence; length.
- **Checklist:**
  - The title and abstract state the result (including null or inconclusive results) without spin.
  - Every claim in the abstract is traceable to a table or figure.
  - Protocol deviations are disclosed in the main text, not only in the supplementary material.
  - Conflicts of interest and AI use are declared in the journal's required sections.
- **Reject triggers:**
  - spin on an inconclusive primary result;
  - undisclosed deviations;
  - self-citation dominating the argument;
  - a review that is really a single-author opinion.
- **Blind spot:** does not check statistics or figure mechanics. Relies on E2 and X1 for those.

## E2 · Handling Associate Editor (reviews and special issues; gamma spectrometry; manages reviewers)
- **Reads for:** reporting completeness and reproducibility. Checks the manuscript against **PRISMA 2020**, in particular:
  - item 16a: flow diagram, with records identified, duplicates removed, records marked ineligible by automation tools, reports sought and not retrieved, reports excluded with reasons, and studies included;
  - items 13–15: synthesis methods;
  - item 24: registration and protocol, amendments.
- **Checks production readiness:**
  - figures legible at final print width: two-column 190 mm, one column 90 mm, smallest text about 7 pt at that width;
  - vector format;
  - every abbreviation defined in the caption;
  - figure understandable without the main text.
- **Reject triggers:**
  - the flow diagram numbers do not reconcile;
  - the analysis set is confused with the included studies;
  - data or code are not available.
- **Blind spot:** tends to over-standardise. Can push a non-standard design into a template that misrepresents it; E3 and X1 push back.

## E3 · Mapping Associate Editor (radon and geostatistics, machine learning for spatial prediction)
- **Reads for:**
  - correct description of spatial methods and validation (spatial vs random cross-validation);
  - map-purpose logic;
  - whether the coding scheme is applied consistently across communities.
- **Checklist:**
  - Operational definitions are reproducible (would another team code the same?).
  - Borderline cases are listed.
  - Agreement statistics are interpreted with prevalence in mind.
  - Visual encoding is honest: uncertainty shown, no truncated axes, colour-blind safe.
- **Reject triggers:**
  - post hoc rule changes without a sensitivity analysis;
  - a "decision map" definition that silently shifts between sections.
- **Blind spot:** radon-centric. May under-weight post-accident practicalities; X2 covers these.

## X1 · Radon and geogenic radiation mapping statistician (classification community)
- **Expertise:**
  - priority-area delineation as classification;
  - exceedance-probability mapping;
  - spatially blocked cross-validation;
  - small-sample inference (Wilson and Newcombe intervals, κ/AC1 behaviour under skewed prevalence).
- **Checklist:**
  - Every proportion is shown as x/n with its interval.
  - Contrasts carry the pre-registered decision rule.
  - Subgroup analyses with n < 10 per arm are labelled descriptive.
  - No inference is drawn from point estimates alone.
- **Attacks:**
  - idealising the radon community;
  - ignoring the hazard-versus-risk debate;
  - ignoring biased radon sampling.
- **Blind spot:** treats the mapping question purely statistically. X2 supplies the measurement chain.

## X2 · Post-accident caesium measurement and data-fusion specialist (estimation community)
- **Expertise:**
  - airborne, car-borne and walking surveys;
  - flight-line design;
  - height and platform conversion;
  - Bayesian fusion;
  - time-varying dose-rate fields;
  - the evacuation-order lifting process.
- **Checklist:**
  - Accident studies are coded by purpose, so that they are not judged against a classification standard they never claimed.
  - Chernobyl and Fukushima are not pooled where their data regimes differ.
  - Upstream corrections are named per layer.
  - Methods papers that do quantify classification error are credited.
- **Attacks:**
  - straw-manning accident mapping;
  - missing the boundary studies (isodose-line comparisons, evacuation-zone reviews).
- **Blind spot:** may defend the accident community too readily. E1 and X1 check this.
