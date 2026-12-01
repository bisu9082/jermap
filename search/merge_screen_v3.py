"""Stage 2: merge OpenAlex + Scopus, de-duplicate, re-run the same title/abstract rules with the union of abstracts."""
import csv, json, re
from collections import Counter

csv.field_size_limit(10 ** 9)

def norm_doi(d):
    if not d:
        return ""
    return d.lower().replace("https://doi.org/", "").strip()

def norm_title(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())[:120]

recs = {}

def add(rec, src, comm):
    key = norm_doi(rec["doi"]) or ("t:" + norm_title(rec["title"]))
    if not key or key == "t:":
        return
    if key not in recs:
        alt = "t:" + norm_title(rec["title"])
        if alt in recs:
            key = alt
    r = recs.setdefault(key, dict(doi=norm_doi(rec["doi"]), title=rec["title"], year=rec["year"], journal=rec["journal"],
                                  lang=rec["lang"], abstract="", sources=set(), sets=set()))
    r["sources"].add(src)
    r["sets"].add(comm)
    if src == "scopus":
        r["lang"] = rec["lang"]
    if len(rec["abstract"] or "") > len(r["abstract"]):
        r["abstract"] = rec["abstract"]
    if not r["journal"] and rec["journal"]:
        r["journal"] = rec["journal"]
    if not r["doi"] and rec["doi"]:
        r["doi"] = norm_doi(rec["doi"])

for k in "RGA":
    for line in open(f"raw_{k}.jsonl"):
        x = json.loads(line)
        add(dict(doi=x["doi"], title=x["title"], year=x["year"], journal=x["journal"],
                 lang=("English" if x["lang"] in (None, "en") else x["lang"]), abstract=x["abstract"]), "openalex", k)
    with open(f"scopus/scopus_{k}.csv", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            ab = row.get("Abstract", "")
            if ab.strip().lower().startswith("[no abstract"):
                ab = ""
            add(dict(doi=row.get("DOI"), title=row.get("Title"), year=int(row.get("Year") or 0), journal=row.get("Source title"),
                     lang=row.get("Language of Original Document") or "English", abstract=ab), "scopus", k)

def has(t, *p):
    return any(re.search(x, t) for x in p)

MAP = [r"\bmap", r"kriging", r"interpolat", r"geostatist", r"spatial (distribution|prediction|model)", r"priority area",
       r"prone area", r"zon(e|ing)", r"\bgis\b", r"inverse distance", r"random forest", r"machine learning", r"surface",
       r"radon (potential|index|risk|hazard)", r"hazard index", r"\bprone\b", r"rank(ing)? .{0,40}territor", r"classif(y|ication) .{0,30}(area|territor|site)"]
RAD = [r"indoor", r"soil gas", r"geogenic", r"dwelling", r"\bhouse", r"building", r"222 ?rn", r"radon (concentration|exposure|potential|index|risk|hazard|level|survey|measurement)", r"priority area", r"prone area"]
GAM = [r"dose rate", r"gamma", r"radiometric", r"natural radioactivity", r"terrestrial radiation"]
HEALTH = [r"lung cancer", r"glioblastoma", r"genotox", r"cohort", r"case-control", r"incidence rate", r"mortality"]
MEAS = [r"measur", r"survey", r"sampl", r"monitor", r"detector", r"spectromet", r"data"]
JER = "journal of environmental radioactivity"

out = []
for key, r in recs.items():
    t = ((r["title"] or "") + " " + (r["abstract"] or "")).lower()
    reason = None
    lang = (r["lang"] or "English").lower()
    nonascii = sum(ord(c) > 127 for c in (r["title"] or "")) / max(1, len(r["title"] or ""))
    if ("scopus" in r["sources"] and "english" not in lang) or nonascii > 0.3:
        reason = "LANG"
    elif has(t, r"radon transform", r"sinogram", r"tomograph", r"wafer", r"image reconstruction"):
        reason = "OFFTOPIC_RADONTRANSFORM"
    elif has((r["title"] or "").lower(), r"review", r"overview", r"state of the art"):
        reason = "REVIEW"
    elif has(t, r"seawater", r"marine sediment", r"ocean", r"coastal water", r"\bfish") and not has(t, r"soil", r"land", r"terrestrial", r"indoor"):
        reason = "MARINE"
    elif not r["abstract"]:
        reason = "NOABS"
    elif not has(t, *MAP):
        reason = "NOMAP"
    elif r["sets"] == {"R"} and not has(t, *RAD):
        reason = "OFFTOPIC_NORADONENV"
    elif r["sets"] == {"G"} and not has(t, *GAM):
        reason = "OFFTOPIC_NOGAMMA"
    elif has(t, *HEALTH) and not has((r["title"] or "").lower(), r"\bmap", r"mapping", r"predict", r"vulnerab", r"zon", r"area", r"potential", r"spatial", r"geospatial", r"distribution"):
        reason = "HEALTH_USES_MAP"
    elif has(t, r"atmospheric dispersion", r"source term", r"transport model", r"simulat") and not has(t, *MEAS):
        reason = "MODELONLY"
    elif "R" in r["sets"] and has(t, r"groundwater", r"drinking water", r"\bwell water") and not has(t, r"indoor", r"soil gas", r"dwelling", r"house", r"building"):
        reason = "RADON_WATER"
    comm = "A" if "A" in r["sets"] else ("R" if "R" in r["sets"] else "G")
    sub = ("CH" if has(t, r"chernobyl", r"chornobyl") else ("FK" if "fukushima" in t else "OT")) if comm == "A" else ""
    out.append(dict(key=key, doi=r["doi"], title=r["title"], year=r["year"], journal=r["journal"],
                    jer=(r["journal"] or "").lower() == JER, community=comm, sub=sub, sources="+".join(sorted(r["sources"])),
                    screen=("INCLUDE" if reason is None else ("FULLTEXT" if reason == "NOABS" else "EXCLUDE")), reason=reason or "",
                    has_abstract=bool(r["abstract"]), abstract=r["abstract"]))

json.dump(out, open("screen_ta_v3.json", "w"), ensure_ascii=False)
print("unique records", len(out), "| by source", Counter(x["sources"] for x in out))
for c in "RGA":
    S = [x for x in out if x["community"] == c]
    inc = [x for x in S if x["screen"] == "INCLUDE"]
    ft = [x for x in S if x["screen"] == "FULLTEXT"]
    jer = [x for x in S if x["jer"]]
    print(f"{c}: records {len(S)} | include {len(inc)} (JER {sum(x['jer'] for x in inc)}) | no-abstract {len(ft)} (JER {sum(x['jer'] for x in ft)}) "
          f"| JER total {len(jer)} | excl {Counter(x['reason'] for x in S if x['screen']=='EXCLUDE').most_common()}")
    if c == "A":
        print("   A include subgroups", Counter(x["sub"] for x in inc))
