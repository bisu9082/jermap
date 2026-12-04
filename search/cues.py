import re,sys,glob,csv
cand=list(csv.DictReader(open("/home/claude/jermap/search/fulltext_candidates.csv",encoding="utf-8-sig")))
cue=re.compile(r"\b(decision[- ]mak\w*|decision support|policy[- ]?makers?|authorit(y|ies)|regulat\w+|designat\w+|priority area|radon[- ]prone area|action level|reference level|zon(ing|es? (were|was|are) (defined|delineated|established))|delineat\w+|evacuation (order|zone)s?|lift\w*|resettle\w*|remediation plan\w*|countermeasure\w*|decontamination (plan|target|priorit)\w*|classif\w+ (of|into) (areas|municipalit|zones|grid)|land[- ]use (restriction|decision|planning)|national (radon )?(action )?plan|BSS|2013/59|misclassif\w+|false (positive|negative)|exceedance probability|probability of exceed\w*)", re.I)
def sents(t):
    t=re.sub(r"-\n(\w)",r"\1",t); t=re.sub(r"\s+"," ",t)
    return re.split(r"(?<=[.!?])\s+(?=[A-Z])",t)
a,b=map(int,sys.argv[1:3])
for r in cand[a-1:b]:
    n=int(r["no"]); f=f"txt/{n:02d}.txt"
    try: t=open(f,errors="ignore").read()
    except FileNotFoundError: print(f"#{n} [{r['set']} {r['id']}] MISSING\n"); continue
    t=t.split("References")[0] if t.count("References")==1 else t
    S=[s for s in sents(t) if cue.search(s) and 40<len(s)<400]
    seen=[];[seen.append(s) for s in S if s not in seen]
    print(f"#{n} [{r['set']} {r['id']} prov={r['d0_prov']}] {r['title'][:90]}  ({len(S)} hits)")
    for s in seen[:6]: print("  - "+s[:300])
    print()
