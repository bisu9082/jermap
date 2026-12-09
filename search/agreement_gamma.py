"""AI-AI agreement for the terrestrial gamma set (D2, D3 among records both coders included; ELIG all 21)."""
import csv, sys
sys.path.insert(0, '.')
from agreement_stats import wilson, kappa, ac1, boot
A = {r['RID']: r for r in csv.DictReader(open('/home/claude/blind4/prior/out_c1.csv'))}
B = {r['RID']: r for r in csv.DictReader(open('/home/claude/blind4/prior/out_c2.csv'))}
out = []
for item, sub in (('ELIG', sorted(A)), ('D2', [k for k in A if A[k]['ELIG'] == B[k]['ELIG'] == 'include']),
                  ('D3', [k for k in A if A[k]['ELIG'] == B[k]['ELIG'] == 'include'])):
    a = [A[k][item].strip() for k in sub]; b = [B[k][item].strip() for k in sub]
    x = sum(i == j for i, j in zip(a, b)); p, lo, hi = wilson(x, len(a))
    k = kappa(a, b, item); klo, khi = boot(kappa, a, b, item)
    out.append([item, len(a), f'{100*p:.0f} ({100*lo:.0f}--{100*hi:.0f})', f'{k:.2f} ({klo:.2f}--{khi:.2f})' if k == k else 'n/a', f'{ac1(a, b):.2f}'])
    print(out[-1])
with open('agreement_gamma_AI2.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['item', 'n', 'agreement_pct_CI', 'kappa_CI', 'AC1']); w.writerows(out)
