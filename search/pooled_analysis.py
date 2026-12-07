"""Design-weighted pooled analysis (decision census + sampled non-decision maps).
Weights: decision maps 1; non-decision maps pool/sampled (R 54/35, A 66/42).
Stratified bootstrap (strata: community x decision/non-decision), B=4000, seed 20261206.
Sensitivity (X1): drop the single radon non-decision K/B record."""
import csv, json, numpy as np
W = {'R': 54/35, 'A': 66/42}
d = list(csv.DictReader(open('final_decision_set.csv', encoding='utf-8-sig')))
n = [r for r in csv.DictReader(open('pooled_nondecision_codes.csv', encoding='utf-8-sig')) if r['ELIG'] == 'include']

def arr(c, drop_kb_nd=False):
    D = [(r['D2'] in ('K', 'B'), r['D3'] == '3') for r in d if r['community'] == c]
    N = [(r['D2'] in ('K', 'B'), r['D3'] == '3') for r in n if r['community'] == c]
    if drop_kb_nd:
        N = [x for x in N if not x[0]]
    return np.array(D, float).reshape(-1, 2), np.array(N, float).reshape(-1, 2)

def prop(D, N, w, j):
    return (D[:, j].sum() + w * N[:, j].sum()) / (len(D) + w * len(N))

def run(drop=False, B=4000, seed=20261206):
    rng = np.random.default_rng(seed); out = {}
    R = arr('R', drop); A = arr('A', False)
    for j, name in ((0, 'KB'), (1, 'D3=3')):
        pr, pa = prop(*R, W['R'], j), prop(*A, W['A'], j)
        bs = []
        for _ in range(B):
            rs = [x[rng.integers(0, len(x), len(x))] for x in R]
            as_ = [x[rng.integers(0, len(x), len(x))] for x in A]
            bs.append(prop(*rs, W['R'], j) - prop(*as_, W['A'], j))
        lo, hi = np.percentile(bs, [2.5, 97.5])
        out[name] = [round(pr, 3), round(pa, 3), round(pr - pa, 3), round(lo, 3), round(hi, 3)]
    return out

if __name__ == '__main__':
    main = run(); sens = run(drop=True)
    print('main', main); print('drop radon ND K/B', sens)
    json.dump(main, open('pooled_results.json', 'w'))
    json.dump(sens, open('pooled_results_sens_dropRkb.json', 'w'))
