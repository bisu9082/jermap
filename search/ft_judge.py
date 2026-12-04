# full-text D0 (X1 for R, X2 for A). codes: dec | nd (not decision) ; flag=1 -> needs human check
F={}
def put(s):
    for tok in s.split():
        p=tok.split(":"); F[int(p[0])]=(p[1], p[2] if len(p)>2 else "")
put("1:nd 2:nd 3:nd 4:dec 5:nd 6:nd 7:dec 8:dec 9:dec 10:dec 11:dec 12:dec:elig? 13:nd:flag 14:nd 15:nd:flag 16:dec")
put("17:dec 18:dec 19:dec 20:dec 21:dec 22:dec 23:dec 24:dec 25:dec 26:nd:flag 27:nd 28:dec 29:dec 30:dec 31:dec 32:dec 33:nd:elig? 34:dec")
put("35:dec 36:dec 37:nd:flag 38:dec 39:dec 40:nd:flag 41:dec 42:dec 43:dec 44:dec 45:dec 46:dec:elig? 48:dec:elig? 49:nd 51:dec 52:dec")
put("54:nd 55:nd 56:dec 57:dec:elig? 58:dec 59:nd:flag 61:dec 62:dec 63:nd:inelig 64:dec 65:dec 66:dec 67:dec 68:dec 69:dec")
put("71:nd:flag 72:dec 74:dec 75:dec 76:dec 77:dec 78:nd 80:nd 81:nd 82:nd 84:dec 86:dec 87:nd 88:nd 89:nd 90:dec 91:nd 92:dec 93:dec 94:nd 95:nd 96:nd:flag")
if __name__=="__main__":
    import csv,collections
    C=list(csv.DictReader(open("/home/claude/jermap/search/fulltext_candidates.csv",encoding="utf-8-sig")))
    miss={47,50,53,60,70,73,79,83,85}
    rows=[]
    for r in C:
        n=int(r["no"])
        if n in miss: d,f="NOTRETRIEVED",""
        else: d,f=F[n]
        sub="R" if "R" in r["set"].split("-")[1:2] or r["set"].endswith("R") or "-R" in r["set"] else "A"
        rows.append(dict(no=n,set=r["set"],id=r["id"],doi=r["doi"],d0_prov=r["d0_prov"],d0_fulltext=d,flag=f,community=("R" if "-R" in r["set"] else "A")))
    assert len(F)==87,len(F)
    with open("/home/claude/jermap/search/fulltext_d0.csv","w",newline="") as fo:
        w=csv.DictWriter(fo,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    for s in ["JER-R","JER-A","nonJER-A","nonJER-R-rand"]:
        sub=[r for r in rows if r["set"]==s]
        print(s,len(sub),dict(collections.Counter(r["d0_fulltext"] for r in sub)), "flags",sum(bool(r["flag"]) for r in sub))
    for c in "RA":
        sub=[r for r in rows if r["community"]==c]
        dec=[r for r in sub if r["d0_fulltext"]=="dec"]
        print(c,"dec total",len(dec),"of which elig?",sum(r["flag"]=="elig?" for r in dec))
