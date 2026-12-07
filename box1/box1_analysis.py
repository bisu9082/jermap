"""Box 1: does the ranking of mapping methods change with the evaluation criterion?

Data: NRA Database for Radioactive Substance Monitoring Data (emdb), item 96
("air dose rate measured in the distribution survey"), FY2011 download, ambient dose
equivalent rate at 1 m, outdoor. Only the first campaign (June-July 2011) is used.
Download: https://radioactivity.nra.go.jp/emdb/download/zip/96/2011/1/1

Interpolators: nearest neighbour (NN), inverse distance weighting (IDW, p = 2, 12
neighbours), ordinary kriging of log10 dose rate (OK), random forest on coordinates (RF).
Evaluation: 5-fold cross-validation, random and spatially blocked (10 km blocks),
R^2 and RMSE on log10 scale, and misclassification at 0.23 and 3.8 uSv/h.
"""
import json, numpy as np, pandas as pd
from scipy.spatial import cKDTree
from sklearn.ensemble import RandomForestRegressor
from pykrige.ok import OrdinaryKriging

SEED = 20261207
import os; BS = float(os.environ.get('BS', 10)); TAG = os.environ.get('TAG', '')
T = (0.23, 3.8)
d = pd.read_csv('data/nra_emdb_item96_FY2011.csv')
d = d[d['Correction base date'].str[:7].isin(['2011/06', '2011/07'])].copy()
d = d[(d['Unit'] == 'μSv/h') & (d['Value'] > 0)]
d = d.groupby(['Latitude', 'Longitude'], as_index=False)['Value'].mean()  # duplicate coordinates
lat0, lon0 = 37.4214, 141.0325  # FDNPP
x = (d['Longitude'] - lon0) * 111.32 * np.cos(np.radians(lat0))
y = (d['Latitude'] - lat0) * 110.57
X = np.c_[x, y]
z = np.log10(d['Value'].values)
n = len(z)

def nn(Xtr, ztr, Xte):
    return ztr[cKDTree(Xtr).query(Xte, 1)[1]]

def idw(Xtr, ztr, Xte, k=12, p=2):
    dist, idx = cKDTree(Xtr).query(Xte, k)
    w = 1 / np.maximum(dist, 1e-6) ** p
    return (w * ztr[idx]).sum(1) / w.sum(1)

def ok(Xtr, ztr, Xte):
    m = OrdinaryKriging(Xtr[:, 0], Xtr[:, 1], ztr, variogram_model='exponential',
                        nlags=20, enable_plotting=False)
    zp, ss = m.execute('points', Xte[:, 0], Xte[:, 1], backend='C', n_closest_points=32)
    return np.asarray(zp)

def rf(Xtr, ztr, Xte):
    def feats(A):
        a = [A[:, 0], A[:, 1]]
        for t in np.radians([30, 60, 120, 150]):
            a.append(A[:, 0] * np.cos(t) + A[:, 1] * np.sin(t))
        a.append(np.hypot(A[:, 0], A[:, 1]))
        return np.c_[tuple(a)]
    m = RandomForestRegressor(500, min_samples_leaf=3, random_state=SEED, n_jobs=-1)
    return m.fit(feats(Xtr), ztr).predict(feats(Xte))

METHODS = {'NN': nn, 'IDW': idw, 'OK': ok, 'RF': rf}

def folds(kind):
    rng = np.random.default_rng(SEED)
    if kind == 'random':
        f = rng.permutation(np.arange(n) % 5)
    else:
        b = (np.floor(X[:, 0] / BS).astype(int) * 1000 + np.floor(X[:, 1] / BS).astype(int))
        ub = np.unique(b); fb = dict(zip(ub, rng.permutation(np.arange(len(ub)) % 5)))
        f = np.array([fb[v] for v in b])
    return f

def metrics(zt, zp):
    r2 = 1 - ((zt - zp) ** 2).sum() / ((zt - zt.mean()) ** 2).sum()
    out = {'R2': r2, 'RMSE': float(np.sqrt(((zt - zp) ** 2).mean()))}
    for t in T:
        lt = np.log10(t); a, b = zt >= lt, zp >= lt
        out[f'mis_{t}'] = float((a != b).mean())
        out[f'fnr_{t}'] = float((a & ~b).sum() / max(a.sum(), 1))       # missed exceedances
        near = np.abs(zt - lt) <= np.log10(2)                             # within a factor of 2
        out[f'misnear_{t}'] = float((a[near] != b[near]).mean())
        out[f'n_exceed_{t}'] = int(a.sum()); out[f'n_near_{t}'] = int(near.sum())
    return out

res, preds = {}, {}
for kind in ('random', 'blocked'):
    f = folds(kind)
    for name, fn in METHODS.items():
        zp = np.empty(n)
        for k in range(5):
            te = f == k
            zp[te] = fn(X[~te], z[~te], X[te])
        res[(kind, name)] = metrics(z, zp); preds[(kind, name)] = zp

df = pd.DataFrame(res).T
df.index.names = ['cv', 'method']
for kind in ('random', 'blocked'):
    s = df.loc[kind]
    df.loc[kind, 'rank_R2'] = s['R2'].rank(ascending=False).values
    for t in T:
        df.loc[kind, f'rank_mis_{t}'] = s[f'mis_{t}'].rank(method='min').values
df.to_csv(f'box1_results{TAG}.csv', float_format='%.4f')
np.savez(f'box1_preds{TAG}.npz', X=X, z=z, **{f'{k}_{m}': v for (k, m), v in preds.items()})
meta = dict(n=n, dates='2011-06/2011-07', exceed_023=int((z >= np.log10(.23)).sum()),
            exceed_38=int((z >= np.log10(3.8)).sum()), seed=SEED,
            range_uSv=[float(10 ** z.min()), float(10 ** z.max())],
            max_dist_km=float(np.hypot(X[:, 0], X[:, 1]).max()))
json.dump(meta, open(f'box1_meta{TAG}.json', 'w'), indent=1)
pd.set_option('display.width', 200)
print(meta); print(df.round(3))
