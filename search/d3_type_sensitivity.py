import os
"""Sensitivity for D3 = 3 (exceedance display): separate model-based exceedance probability from a mapped
per-unit fraction of dwellings above a reference level (the conventional radon mapped quantity).
Classification of each D3 = 3 decision map from its full text (key phrase recorded in d3_type.csv)."""
import csv, math
def wilson(x, n, z=1.959964):
    p = x / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h
def newcombe(x1, n1, x2, n2):
    p1, p2 = x1 / n1, x2 / n2; l1, u1 = wilson(x1, n1); l2, u2 = wilson(x2, n2); d = p1 - p2
    return d, d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
T = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd3_type.csv'), encoding='utf-8')))
n = {'R': 36, 'A': 22}
for label, keep in (('all D3=3', {'model', 'fraction'}), ('model-based probability only', {'model'})):
    x = {c: sum(1 for r in T if r['community'] == c and r['type'] in keep) for c in 'RA'}
    d, lo, hi = newcombe(x['R'], n['R'], x['A'], n['A'])
    print(f"{label}: R {x['R']}/36, A {x['A']}/22, delta {d:.2f} ({lo:.2f} to {hi:.2f})")
