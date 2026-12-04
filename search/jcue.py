import re,sys,csv
L={int(r['no'][1:]):r for r in csv.DictReader(open('/home/claude/jermap/search/jer_fulltext_d0_list.csv',encoding='utf-8-sig'))}
D=re.compile(r"decision[- ]?mak\w*|decision support|policy[- ]?makers?|authorit(?:y|ies)\b|regulat\w+|designat\w+|priority area|radon[- ]prone area|action level|reference level|zon(?:ing|ation)|delineat\w+|evacuation (?:order|zone)|lift\w* (?:of )?(?:the )?evacuation|countermeasure|decontamination (?:plan|target|priorit|area)|remediation plan|land[- ]use (?:restriction|decision|planning)|misclassif\w*|false (?:positive|negative)|classification error|exceedance probab|probability of exceed",re.I)
def sents(t):
    t=re.sub(r"-\n(\w)",r"\1",t); t=re.sub(r"\s+"," ",t)
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])",t) if 40<len(s)<380]
for n in map(int,sys.argv[1:]):
    try: t=open(f"J{n:02d}.txt",errors="ignore").read()
    except FileNotFoundError: print(f"#J{n:02d} MISSING\n"); continue
    k=t.rfind("References"); t=t[:k] if k>len(t)*0.5 else t
    S=[s for s in sents(t) if D.search(s)]
    seen=[];[seen.append(s) for s in S if s[:50] not in [x[:50] for x in seen]]
    r=L[n]; print(f"#J{n:02d} [{r['community']} jid={r['jid']}] {r['title'][:85]} ({len(S)} hits)")
    for s in seen[:5]: print("  - "+s[:260])
    print()
