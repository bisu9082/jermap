"""Block bootstrap (10 km blocks, B = 2000) of between-method differences under blocked CV."""
import numpy as np, json
P = np.load('box1_preds.npz'); X, z = P['X'], P['z']
b = np.floor(X[:, 0] / 10).astype(int) * 1000 + np.floor(X[:, 1] / 10).astype(int)
ub, inv = np.unique(b, return_inverse=True); groups = [np.where(inv == i)[0] for i in range(len(ub))]
M = ['NN', 'IDW', 'OK', 'RF']; pr = {m: P[f'blocked_{m}'] for m in M}
def stats(idx):
    zt = z[idx]; o = {}
    for m in M:
        zp = pr[m][idx]
        o[m] = dict(R2=1 - ((zt - zp)**2).sum() / ((zt - zt.mean())**2).sum(),
                    **{f'mis_{t}': ((zt >= np.log10(t)) != (zp >= np.log10(t))).mean() for t in (0.23, 3.8)},
                    fnr_38=((zt >= np.log10(3.8)) & (zp < np.log10(3.8))).sum() / max((zt >= np.log10(3.8)).sum(), 1))
    return o
rng = np.random.default_rng(20261207); B = 2000; boot = []
for _ in range(B):
    idx = np.concatenate([groups[i] for i in rng.integers(0, len(groups), len(groups))]); boot.append(stats(idx))
out = {}
for k in ('R2', 'mis_0.23', 'mis_3.8', 'fnr_38'):
    for m in M:
        v = np.array([s[m][k] for s in boot]); out[f'{k}|{m}'] = [round(float(np.percentile(v, q)), 3) for q in (2.5, 97.5)]
    for m in ('NN', 'IDW', 'RF'):
        v = np.array([s['OK'][k] - s[m][k] for s in boot]); out[f'{k}|OK-{m}'] = [round(float(np.percentile(v, q)), 3) for q in (2.5, 97.5)]
# probability that each method ranks first, per criterion
for k, best in (('R2', max), ('mis_0.23', min), ('mis_3.8', min)):
    win = [best(M, key=lambda m: s[m][k]) for s in boot]
    out[f'pfirst|{k}'] = {m: round(win.count(m) / B, 3) for m in M}
json.dump(out, open('box1_bootstrap.json', 'w'), indent=1)
for k, v in out.items(): print(k, v)

# near-threshold misclassification (within a factor of 2), block bootstrap CI
near = {}
for t in (0.23, 3.8):
    lt = np.log10(t)
    for m in M:
        vals = []
        rng2 = np.random.default_rng(20261209)
        for _ in range(B):
            idx = np.concatenate([groups[i] for i in rng2.integers(0, len(groups), len(groups))])
            zt, zp = z[idx], pr[m][idx]; nr = np.abs(zt - lt) <= np.log10(2)
            vals.append(((zt[nr] >= lt) != (zp[nr] >= lt)).mean())
        nr = np.abs(z - lt) <= np.log10(2)
        est = ((z[nr] >= lt) != (pr[m][nr] >= lt)).mean()
        near[f'{t}|{m}'] = [round(float(est), 3)] + [round(float(np.percentile(vals, q)), 3) for q in (2.5, 97.5)]
json.dump(near, open('box1_near_ci.json', 'w'), indent=1)
print(near)
