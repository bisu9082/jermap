"""Pre-specified agreement statistics (A4.1 §7).

Input: a CSV with columns study_id, item, fp, hu, ai (codes; blank = not coded).
Output: printed table and agreement_results.csv.
"""
import csv, sys, random
from math import sqrt
from collections import Counter
import krippendorff
from sklearn.metrics import cohen_kappa_score

SEED = 20261206
ORD = {'D1': ['0', '1', '2'], 'D3': ['0', '1', '2', '3']}


def wilson(x, n, z=1.959964):
    if n == 0:
        return (float('nan'),) * 3
    p = x / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, c - h, c + h


def kappa(a, b, item):
    if len(set(a) | set(b)) < 2:
        return float('nan')
    if item in ORD:
        lab = ORD[item]
        return cohen_kappa_score([lab.index(x) for x in a], [lab.index(x) for x in b],
                                 weights='quadratic', labels=list(range(len(lab))))
    return cohen_kappa_score(a, b)


def ac1(a, b):
    cats = sorted(set(a) | set(b))
    q = len(cats)
    n = len(a)
    if q < 2:
        return float('nan')
    pa = sum(x == y for x, y in zip(a, b)) / n
    pi = [(a.count(c) + b.count(c)) / (2 * n) for c in cats]
    pe = sum(p * (1 - p) for p in pi) / (q - 1)
    return (pa - pe) / (1 - pe)


def pabak(a, b):
    pa = sum(x == y for x, y in zip(a, b)) / len(a)
    return 2 * pa - 1


def boot(f, a, b, item, B=2000):
    rng = random.Random(SEED)
    n = len(a)
    v = []
    for _ in range(B):
        idx = [rng.randrange(n) for _ in range(n)]
        try:
            k = f([a[i] for i in idx], [b[i] for i in idx], item)
        except Exception:
            continue
        if k == k:
            v.append(k)
    v.sort()
    if not v:
        return (float('nan'), float('nan'))
    return v[int(0.025 * len(v))], v[int(0.975 * len(v)) - 1]


def fleiss(rows):
    cats = sorted({x for r in rows for x in r})
    n = len(rows[0])
    N = len(rows)
    P = [(sum(r.count(c) ** 2 for c in cats) - n) / (n * (n - 1)) for r in rows]
    pj = [sum(r.count(c) for r in rows) / (N * n) for c in cats]
    Pb = sum(P) / N
    Pe = sum(p * p for p in pj)
    return (Pb - Pe) / (1 - Pe) if Pe < 1 else float('nan')


def kalpha(rows, item):
    if item in ORD:
        lab = ORD[item]
        data = [[lab.index(r[k]) if r[k] else float('nan') for r in rows] for k in range(3)]
        lvl = 'ordinal'
    else:
        cats = sorted({x for r in rows for x in r if x})
        data = [[cats.index(r[k]) if r[k] else float('nan') for r in rows] for k in range(3)]
        lvl = 'nominal'
    try:
        return krippendorff.alpha(reliability_data=data, level_of_measurement=lvl)
    except Exception:
        return float('nan')


def run(path, out='agreement_results.csv'):
    D = list(csv.DictReader(open(path, encoding='utf-8-sig')))
    res = []
    for item in sorted({d['item'] for d in D}):
        R = [d for d in D if d['item'] == item]
        for p, q in (('fp', 'hu'), ('fp', 'ai'), ('hu', 'ai')):
            S = [(d[p], d[q]) for d in R if d[p] and d[q]]
            if len(S) < 3:
                continue
            a = [x for x, _ in S]
            b = [y for _, y in S]
            ag = sum(x == y for x, y in S)
            pa, lo, hi = wilson(ag, len(S))
            k = kappa(a, b, item)
            kl, kh = boot(kappa, a, b, item)
            res.append([item, f'{p}-{q}', len(S), f'{pa:.2f} [{lo:.2f},{hi:.2f}]', f'{k:.2f} [{kl:.2f},{kh:.2f}]',
                        f'{ac1(a, b):.2f}', f'{pabak(a, b):.2f}' if len(set(a) | set(b)) <= 2 else ''])
        T = [(d['fp'], d['hu'], d['ai']) for d in R if d['fp'] and d['hu'] and d['ai']]
        if len(T) >= 3:
            res.append([item, '3-coder', len(T), '', f'Fleiss {fleiss([list(t) for t in T]):.2f}',
                        f'Kalpha {kalpha([list(t) for t in T], item):.2f}', ''])
    hdr = ['item', 'pair', 'n', 'agreement [95%CI]', 'kappa [95%CI]', 'AC1 / alpha', 'PABAK']
    with open(out, 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.writer(fh)
        w.writerow(hdr)
        w.writerows(res)
    for r in [hdr] + res:
        print(' | '.join(str(x) for x in r))


if __name__ == '__main__':
    run(*sys.argv[1:])
