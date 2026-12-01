import json, subprocess, urllib.parse, time

Q = json.load(open("search_strings.json"))
F = "from_publication_date:1990-01-01,to_publication_date:2026-12-31,type:article"
SEL = "id,doi,title,publication_year,primary_location,abstract_inverted_index,cited_by_count,language"


def get(u):
    for i in range(8):
        try:
            d = json.loads(subprocess.run(["curl", "-s", "-m", "90", u], capture_output=True, text=True).stdout)
            if "results" in d:
                return d
            print("bad", str(d)[:200], flush=True)
        except Exception as e:
            print("exc", e, flush=True)
        time.sleep(3 + i * 3)
    raise SystemExit("fail " + u[:120])


def ab(ii):
    if not ii:
        return ""
    return " ".join(w for p, w in sorted((p, w) for w, ps in ii.items() for p in ps))


summary = {}
for k, q in Q.items():
    page, recs = 1, []
    while True:
        u = ("https://api.openalex.org/works?filter=" + F + ",title_and_abstract.search:" + urllib.parse.quote(q)
             + "&per_page=200&page=" + str(page) + "&select=" + SEL)
        d = get(u)
        for w in d["results"]:
            src = ((w.get("primary_location") or {}).get("source") or {})
            recs.append(dict(id=w["id"], doi=w["doi"], title=w["title"], year=w["publication_year"],
                             journal=src.get("display_name"), source_id=(src.get("id") or "").split("/")[-1],
                             lang=w.get("language"), cites=w["cited_by_count"], abstract=ab(w.get("abstract_inverted_index"))))
        page += 1
        if not d["results"] or len(recs) >= d["meta"]["count"]:
            break
        time.sleep(1.0)
    with open(f"raw_{k}.jsonl", "w") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    summary[k] = dict(identified=len(recs), jer=sum(r["source_id"] == "S76547072" for r in recs),
                      with_abstract=sum(bool(r["abstract"]) for r in recs), with_doi=sum(bool(r["doi"]) for r in recs))
    print(k, summary[k], flush=True)
json.dump(summary, open("identification_counts.json", "w"), indent=1)
