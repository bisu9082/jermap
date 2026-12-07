"""Pre-specified secondary and sensitivity analyses on the final adjudicated decision set."""
import csv, json
from math import sqrt
from collections import Counter

def nw(x1, n1, x2, n2, z=1.959964):
    def w(x, n):
        p = x / n; dd = 1 + z * z / n; cc = (p + z * z / (2 * n)) / dd
        h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / dd
        return p, cc - h, cc + h
    p1, l1, u1 = w(x1, n1); p2, l2, u2 = w(x2, n2); D = p1 - p2
    lo = D - sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2); hi = D + sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
    v = 'supported' if D >= 0.20 and lo > 0 else ('not supported' if hi < 0.20 else 'inconclusive')
    return round(D, 3), round(lo, 3), round(hi, 3), v

rows = list(csv.DictReader(open('final_decision_set.csv', encoding='utf-8-sig')))
clause = {}
try:
    clause = {r['id']: r['clause'] for r in csv.DictReader(open('clause_tags.csv', encoding='utf-8-sig'))}
except FileNotFoundError:
    pass
kb = lambda r: r['D2'] in ('K', 'B')
d3 = lambda r: r['D3'] == '3'
isJ = lambda r: r['set'].startswith('JER') or r['id'][0] in 'JS'
R = [r for r in rows if r['community'] == 'R']; A = [r for r in rows if r['community'] == 'A']
out = []
def add(name, r_, a_, f=kb, xr=None, xa=None, nr=None, na=None):
    xr = sum(map(f, r_)) if xr is None else xr; xa = sum(map(f, a_)) if xa is None else xa
    nr = len(r_) if nr is None else nr; na = len(a_) if na is None else na
    out.append([name, xr, nr, xa, na, *nw(xr, nr, xa, na)] if nr and na else [name, xr, nr, xa, na, '', '', '', 'n/a'])
add('Primary: K/B among decision maps', R, A)
add('Secondary: exceedance probability (D3=3)', R, A, f=d3)
CH = [r for r in A if r['accident_sub'] == 'CH']; FK = [r for r in A if r['accident_sub'] == 'FK']
add('Secondary: Chernobyl vs Fukushima (within A; R columns = Chernobyl, A columns = Fukushima)', CH, FK)
add('Secondary: published <=2011', [r for r in R if int(r['year']) <= 2011], [r for r in A if int(r['year']) <= 2011])
add('Secondary: published >2011', [r for r in R if int(r['year']) > 2011], [r for r in A if int(r['year']) > 2011])
add('Sensitivity: this journal only', [r for r in R if isJ(r)], [r for r in A if isJ(r)])
add('Sensitivity: other journals only', [r for r in R if not isJ(r)], [r for r in A if not isJ(r)])
if clause:
    add('Sensitivity: strict D0 (clause i only)', [r for r in R if clause.get(r['id']) == 'i'], [r for r in A if clause.get(r['id']) == 'i'])
# A3 false-negative scenario: missed non-JER decision maps carry the K/B share of audited non-decision maps
ndA, ndR = 185 - 18, 0      # non-JER A abstract-level non-decision not checked in full text (18 audited); non-JER R random sample fully checked in full text
sA, sR = 1 / 18, 0 / 8      # K/B share among audited non-decision maps (A: S04; R: none)
for lab, fA, fR in (('point', 0.13, 0.20), ('upper', 0.47, 0.51)):
    mA, mR = round(fA * ndA), round(fR * ndR)
    add(f'Sensitivity: FN scenario ({lab} FN rate)', R, A, xr=sum(map(kb, R)) + round(mR * sR), nr=len(R) + mR,
        xa=sum(map(kb, A)) + round(mA * sA), na=len(A) + mA)
hdr = ['analysis', 'R_x', 'R_n', 'A_x', 'A_n', 'delta', 'lo', 'hi', 'verdict']
with open('results_primary_secondary.csv', 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.writer(fh); w.writerow(hdr); w.writerows(out)
for o in out:
    print(f'{o[0]:48s} R {o[1]}/{o[2]}  A {o[3]}/{o[4]}  {o[5]} [{o[6]}, {o[7]}] {o[8]}')
