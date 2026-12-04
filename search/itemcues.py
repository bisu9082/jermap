import re,sys,csv
C={int(r["no"]):r for r in csv.DictReader(open("/home/claude/jermap/search/fulltext_candidates.csv",encoding="utf-8-sig"))}
D={int(r["no"]):r for r in csv.DictReader(open("/home/claude/jermap/search/fulltext_d0.csv"))}
P={
"D1":r"(\d[\d.,]*\s?(Bq\s?/?\s?m[-−]?3|Bq\s?m[-−–]\s?3|Bq/m3|kBq\s?/?\s?m[-−]?2|kBq\s?m[-−]2|Bq/kg|Bq\s?kg|μSv/h|µSv/h|μSv h|mSv|Ci/km|pCi/L))[^.]{0,60}(reference|action|threshold|limit|level|criterion|exceed)|(reference level|action level|threshold)[^.]{0,40}\d",
"D2K":r"[Mm]isclassif|[Cc]onfusion matri|[Ss]ensitivity (of|and|was|=)|[Ss]pecificity|[Ff]alse (positive|negative|alarm)|[Tt]rue positive|[Cc]orrectly classif|[Cc]lassification (accuracy|error|rate|performance)|[Kk]appa|\bROC\b|\bAUC\b|[Hh]it rate|[Oo]mission|[Cc]ommission|[Uu]nder-?protect|[Oo]ver-?protect|[Ww]rongly classif|[Pp]robability of (being )?(wrong|error)",
"D2C":r"\bR\s?2\b|R²|\bRMSE\b|[Rr]oot[- ]mean[- ]square|\bMAE\b|\bME\b|[Mm]ean (absolute )?error|[Cc]orrelation coefficient|[Cc]ross[- ]validation (result|error|statistic)|\bNSE\b",
"D3":r"kriging (variance|standard)|standard error map|prediction interval|posterior|probability of exceed|exceedance probab|probability (map|that)|uncertainty map|conditional simulation|sequential (gaussian|indicator) simulation|confidence interval",
"D4":r"cross[- ]validation|leave[- ]one[- ]out|hold[- ]?out|independent (data|validation|test)|validation (set|data|sample)|test set|spatial(ly)? block|synthetic",
"D5":r"calibrat|thoron|conversion (factor|coefficient)|height|altitude correction|decay[- ]correct|corrected for decay|seasonal (correction|factor|adjust)|represent(ative|ativeness)|road bias|shielding|self-absorption|attenuation",
"D6":r"regular grid|grid of|systematic|random(ly)? (selected|sampl)|stratified|volunteer|convenience|opportunistic|adaptive|sampling design|sampling (density|strategy)|measurement points were",
"MAP":r"(this|the present|our) (study|paper|work)[^.]{0,30}(map|aim|propose|present)|we (map|produce|present|propose|develop)|was mapped|maps? (of|were|was) (produced|generated|created|constructed)",
}
def sents(t):
    t=re.sub(r"-\n(\w)",r"\1",t); t=re.sub(r"\s+"," ",t)
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(])",t) if 30<len(s)<450]
for n in map(int,sys.argv[1:]):
    t=open(f"txt/{n:02d}.txt",errors="ignore").read()
    k=t.rfind("References"); t=t[:k] if k>len(t)*0.5 else t
    S=sents(t); c=C[n]
    print(f"##### {n} [{c['set']} {c['id']}] {c['year']} {c['journal'][:30]} | {c['title'][:100]}  flag={D[n]['flag']} words={len(t.split())}")
    for it,p in P.items():
        rx=re.compile(p, 0 if it in ("D2K","D2C") else re.I); hits=[];seen=set()
        for s in S:
            if rx.search(s) and s[:60] not in seen: seen.add(s[:60]); hits.append(s)
        lim={"D1":4,"D2K":3,"D2C":2,"D3":2,"D4":2,"D5":3,"D6":2,"MAP":2}[it]
        print(f" {it}({len(hits)}): "+" || ".join(h[:190] for h in hits[:lim]))
    print()
