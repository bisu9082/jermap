"""Title/abstract pre-screen (AI-assisted, rule-based). Every exclusion carries a reason code.
Records without an abstract are kept for full-text check (reason: NOABS) rather than excluded."""
import json, re
from collections import Counter

recs = {}
for k in ["R", "G", "A"]:
    for line in open(f"raw_{k}.jsonl"):
        r = json.loads(line)
        key = (r["doi"] or r["id"]).lower()
        if key in recs:
            recs[key]["sets"].add(k)
        else:
            r["sets"] = {k}
            recs[key] = r

def has(t, *pats):
    return any(re.search(p, t) for p in pats)

MAP = [r"\bmap", r"kriging", r"interpolat", r"geostatist", r"spatial (distribution|prediction|model)", r"priority area",
       r"prone area", r"zon(e|ing)", r"\bGIS\b", r"inverse distance", r"random forest", r"machine learning", r"surface"]
MEAS = [r"measur", r"survey", r"sampl", r"monitor", r"detector", r"spectromet", r"data"]

out = []
for key, r in recs.items():
    t = (r["title"] or "") + " " + (r["abstract"] or "")
    tl = t.lower()
    reason = None
    if r["lang"] and r["lang"] != "en":
        reason = "LANG"
    elif has(tl, r"radon transform", r"sinogram", r"tomograph", r"wafer", r"image reconstruction"):
        reason = "OFFTOPIC_RADONTRANSFORM"
    elif has(tl, r"\breview\b") and has((r["title"] or "").lower(), r"review", r"overview", r"state of the art"):
        reason = "REVIEW"
    elif has(tl, r"seawater", r"marine sediment", r"ocean", r"coastal water", r"fish") and not has(tl, r"soil", r"land", r"terrestrial", r"indoor"):
        reason = "MARINE"
    elif not r["abstract"]:
        reason = "NOABS"   # keep for full text
    elif not has(tl, *MAP):
        reason = "NOMAP"
    elif has(tl, r"atmospheric dispersion", r"source term", r"transport model", r"simulat") and not has(tl, *MEAS):
        reason = "MODELONLY"
    elif "R" in r["sets"] and has(tl, r"groundwater", r"drinking water", r"\bwell water") and not has(tl, r"indoor", r"soil gas", r"dwelling", r"house", r"building"):
        reason = "RADON_WATER"
    community = ("A" if "A" in r["sets"] else ("R" if "R" in r["sets"] else "G"))
    sub = ""
    if community == "A":
        sub = "CH" if has(tl, r"chernobyl", r"chornobyl") else ("FK" if "fukushima" in tl else "OT")
    out.append(dict(key=key, doi=r["doi"], title=r["title"], year=r["year"], journal=r["journal"], jer=r["source_id"] == "S76547072",
                    community=community, sub=sub, sets="".join(sorted(r["sets"])), screen=("INCLUDE" if reason is None else ("FULLTEXT" if reason == "NOABS" else "EXCLUDE")),
                    reason=reason or "", cites=r["cites"]))

json.dump(out, open("screen_ta.json", "w"), ensure_ascii=False, indent=0)
tot = Counter();
for x in out:
    tot[(x["community"], x["screen"])] += 1
print("after dedup", len(out), "| raw sum", sum(len(open(f'raw_{k}.jsonl').readlines()) for k in 'RGA'))
for c in "RGA":
    inc = [x for x in out if x["community"] == c and x["screen"] == "INCLUDE"]
    ft = [x for x in out if x["community"] == c and x["screen"] == "FULLTEXT"]
    print(c, "records", sum(1 for x in out if x["community"] == c), "| include", len(inc), "(JER", sum(x["jer"] for x in inc), ")",
          "| fulltext-check", len(ft), "(JER", sum(x["jer"] for x in ft), ")",
          "| excluded", Counter(x["reason"] for x in out if x["community"] == c and x["screen"] == "EXCLUDE").most_common())
    if c == "A":
        print("   A subgroups (include):", Counter(x["sub"] for x in inc))
    print("   by decade (include):", sorted(Counter((x["year"] // 10) * 10 for x in inc).items()))
