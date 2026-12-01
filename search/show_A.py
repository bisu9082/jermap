import json, re, sys
P=json.load(open("nonjer_A_pool.json"))
cue=re.compile(r"zon|evacuat|resettl|return|decontam|remediat|countermeas|restrict|threshold|limit|exceed|classif|reference level|1 ?mSv|20 ?mSv|0\.23|3\.8|37 ?kBq|555|185|1480|lift|policy|decision|management|uncertaint|probab", re.I)
a,b=map(int,sys.argv[1:3])
for x in P[a-1:b]:
    ab=x.get("abstract") or ""
    head=ab[:220]
    rest=[s.strip() for s in re.split(r"(?<=[.;])\s+",ab[220:]) if cue.search(s)][:2]
    print(f'A{x["aid"]} {x["sub"]} {x["year"]} {(x.get("journal") or "")[:30]} | {x["title"][:120]}')
    print("   "+(head or "NO ABSTRACT")+(" …| "+" | ".join(r[:140] for r in rest) if rest else ""))
