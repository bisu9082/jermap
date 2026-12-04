import re,sys
pat=re.compile(r"[Mm]isclassif|[Cc]onfusion|[Ff]alse (positive|negative)|[Ss]ensitivity|[Ss]pecificity|[Cc]orrectly classif|[Cc]lassification (accuracy|error|rate)|\bAUC\b|\bROC\b|[Uu]nder-?protect|[Oo]ver-?protect|[Kk]appa|[Hh]it rate|[Aa]greement (of|between|in) (zone|class|categor)|exceed\w* .{0,40}(agree|match|correct)|threshold.{0,60}(%|percent)")
for n in map(int,sys.argv[1:]):
    t=re.sub(r"\s+"," ",open(f"txt/{n:02d}.txt",errors="ignore").read()); k=t.rfind("References"); t=t[:k] if k>len(t)*0.5 else t
    hits=[m.start() for m in pat.finditer(t)]
    print(f"## {n} K-hits={len(hits)}")
    last=-999
    for h in hits:
        if h-last<250: continue
        last=h; print("  ~", t[max(0,h-130):h+170])
        if sum(1 for _ in [0])and h==hits[-1]: pass
    print()
