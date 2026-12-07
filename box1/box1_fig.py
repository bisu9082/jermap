"""Figure for Box 1 (three panels)."""
import json, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 7.5, 'axes.linewidth': 0.6,
                     'xtick.major.width': 0.6, 'ytick.major.width': 0.6, 'axes.spines.top': False,
                     'axes.spines.right': False, 'pdf.fonttype': 42})
COL = {'NN': '#D55E00', 'IDW': '#E69F00', 'OK': '#0072B2', 'RF': '#009E73'}
M = ['NN', 'IDW', 'OK', 'RF']
NAME = {'NN': 'Nearest neighbour', 'IDW': 'IDW', 'OK': 'Ordinary kriging', 'RF': 'Random forest'}
P = np.load('box1_preds.npz'); X, z = P['X'], P['z']
R = pd.read_csv('box1_results.csv', index_col=[0, 1])
Bt = json.load(open('box1_bootstrap.json'))
INK, MUTED, GRID = '#222222', '#666666', '#dddddd'

fig = plt.figure(figsize=(190 / 25.4, 118 / 25.4))
G = fig.add_gridspec(2, 2, width_ratios=[1.31, 1.0], height_ratios=[1, 1.1], wspace=0.24, hspace=0.5, left=0.085, right=0.985, top=0.95, bottom=0.08)
gs = [G[:, 0], G[0, 1], G[1, 1]]

# (a) map of measured classes
ax = fig.add_subplot(gs[0])
v = np.round(10 ** z, 4)
cls = [(v < .23, '#c6dbef', '<0.23', 'o', 6), ((v >= .23) & (v < 3.8), '#4292c6', '0.23–3.8', 'o', 6),
       (v >= 3.8, '#08306b', '≥3.8', 's', 9)]
for g in np.arange(-200, 210, 10):
    ax.axvline(g, color=GRID, lw=0.3, zorder=0); ax.axhline(g, color=GRID, lw=0.3, zorder=0)
for m, c, lab, mk, s in cls:
    ax.scatter(X[m, 0], X[m, 1], s=s, c=c, marker=mk, lw=0.25, edgecolors='white', label=f'{lab} (n = {m.sum()})', zorder=2)
ax.plot(0, 0, marker='*', ms=9, color='white', mec=INK, mew=0.8, zorder=3)
ax.annotate('FDNPP', (0, 0), (7, -3), textcoords='offset points', fontsize=6.5, color=INK, ha='left', va='center')
ax.set_aspect('equal'); ax.set_anchor('N'); ax.set_xlim(X[:,0].min()-4, 22); ax.set_ylim(X[:,1].min()-4, X[:,1].max()+4)
ax.set_xlabel('Easting from FDNPP (km)'); ax.set_ylabel('Northing from FDNPP (km)')
ax.legend(title='Measured, µSv h$^{-1}$', loc='lower left', fontsize=6, title_fontsize=6.2, frameon=True,
          framealpha=0.9, edgecolor='none', handletextpad=0.2, borderpad=0.3, markerscale=1.6)
axA = ax

# (b) three criteria, same methods
sub = gs[1].subgridspec(1, 3, wspace=0.14)
crit = [('R2', '$R^2$ (log$_{10}$)', 'R2', (0.70, 0.97)), ('mis_0.23', 'Misclassified\nat 0.23 µSv h$^{-1}$', 'mis_0.23', (0.08, 0.195)),
        ('mis_3.8', 'Misclassified\nat 3.8 µSv h$^{-1}$', 'mis_3.8', (0.0, 0.05))]
for j, (k, lab, bk, xl) in enumerate(crit):
    a = fig.add_subplot(sub[j])
    for i, m in enumerate(M):
        yb = 3 - i
        lo, hi = Bt[f'{bk}|{m}']; est = R.loc[('blocked', m), k]
        a.plot([lo, hi], [yb, yb], color=COL[m], lw=1.6, solid_capstyle='round')
        a.plot(est, yb, 'o', ms=5, color=COL[m], mec='white', mew=0.8, zorder=3)
        a.plot(R.loc[('random', m), k], yb + 0.28, 'o', ms=3.6, mfc='white', mec=COL[m], mew=0.9, zorder=3)
        rk = int(R.loc[('blocked', m), 'rank_R2' if k == 'R2' else 'rank_' + k.replace('mis', 'mis')])
        a.text(xl[1], yb - 0.02, f'{rk}', ha='right', va='center', fontsize=6.3, color=MUTED)
    a.set_xlim(*xl); a.set_ylim(-0.6, 3.7)
    a.set_yticks([3, 2, 1, 0]); a.set_yticklabels(M if j == 0 else [])
    a.tick_params(axis='y', length=0)
    a.grid(axis='x', color=GRID, lw=0.4); a.set_axisbelow(True)
    a.set_xlabel(lab, fontsize=6.8)
    a.locator_params(axis='x', nbins=3)
    if j == 0:
        a.text(-0.42, 1.08, 'b', transform=a.transAxes, fontweight='bold', fontsize=9, va='baseline')
        a.text(-0.15, 1.08, '● blocked CV, 95% CI   ○ random CV   number = rank',
               transform=a.transAxes, fontsize=6.3, color=MUTED, va='baseline')

# (c) misclassification vs distance to the 0.23 threshold
ax = fig.add_subplot(gs[2])
lt = np.log10(0.23); d = z - lt
edges = np.log10([1 / 4, 1 / 2.5, 1 / 1.6, 1 / 1.25, 1, 1.25, 1.6, 2.5, 4])
mid = (edges[:-1] + edges[1:]) / 2
for m in M:
    zp = P[f'blocked_{m}']; wrong = (z >= lt) != (zp >= lt)
    rate = [wrong[(d >= edges[i]) & (d < edges[i + 1])].mean() for i in range(len(mid))]
    ax.plot(10 ** mid, rate, '-o', color=COL[m], lw=1.6, ms=3.5, mec='white', mew=0.6, label=m)
ax.axvline(1, color=MUTED, lw=0.6, ls=(0, (3, 2)))
ax.set_xscale('log'); ax.set_xticks([0.25, 0.5, 1, 2, 4]); ax.set_xticklabels(['0.25', '0.5', '1', '2', '4'])
ax.minorticks_off(); ax.set_ylim(0, 0.6)
ax.set_xlabel('Measured / 0.23 µSv h$^{-1}$'); ax.set_ylabel('Share misclassified')
ax.grid(axis='y', color=GRID, lw=0.4); ax.set_axisbelow(True)
ax.legend(fontsize=6.2, frameon=False, ncol=2, loc='upper right', handlelength=1.4, columnspacing=0.8)
cnt = [((d >= edges[i]) & (d < edges[i + 1])).sum() for i in range(len(mid))]
ax.text(-0.13, 1.04, 'c', transform=ax.transAxes, fontweight='bold', fontsize=9)
ax.text(0.0, 1.04, 'Threshold 0.23 µSv h$^{-1}$; %d–%d locations per bin' % (min(cnt), max(cnt)), transform=ax.transAxes, fontsize=6.3, color=MUTED)

# align panel a with the panel-b label line
bpos = fig.axes[1].get_position(); yb = bpos.y0 + 1.08 * bpos.height
p0 = axA.get_position()
axA.set_position([p0.x0, 0.08, 0.5, yb - 0.022 - 0.08]); axA.set_anchor('NW')
fig.canvas.draw(); pa = axA.get_position()
fig.text(0.012, yb, 'a', fontweight='bold', fontsize=9, va='baseline')
fig.text(pa.x0, yb, 'n = %d; 10 km grid = CV blocks' % len(z), fontsize=6.3, color=MUTED, va='baseline')
print('a', [round(v, 3) for v in pa.bounds], 'yb', round(yb, 3))
fig.savefig('../manuscript/figs/box1.pdf'); fig.savefig('box1.png', dpi=200)
print(cnt)
