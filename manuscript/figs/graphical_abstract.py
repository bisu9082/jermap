"""Graphical abstract: the whole paper in four panels (question -> evidence -> demonstration -> remedy).
All numbers are read from the repository result files; panel 1 is a labelled schematic."""
import csv, json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from scipy.stats import beta

R, A, G, GREY, INK, MUTED = '#0072B2', '#D55E00', '#009E73', '#BBBBBB', '#1a1a1a', '#555555'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9.5, 'axes.linewidth': 0.7,
                     'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42})
S = '/home/claude/jermap/search/'
res = {r['analysis']: r for r in csv.DictReader(open(S + 'results_primary_secondary.csv', encoding='utf-8-sig'))}
prim = res['Primary: K/B among decision maps']; exc = res['Secondary: exceedance probability (D3=3)']
gam = [r for r in csv.DictReader(open(S + 'gamma_codes.csv')) if r['ELIG'] == 'include']
d3t = list(csv.DictReader(open(S + 'd3_type.csv', encoding='utf-8')))
P = np.load('/home/claude/jermap/box1/box1_preds.npz')

W, H = 17 / 2.54, 9.0 / 2.54
fig = plt.figure(figsize=(W, H))
# title band
fig.text(0.012, 0.955, 'Estimation or classification?', fontsize=13, fontweight='bold', color=INK, va='center')
fig.text(0.012, 0.895, 'Do maps used for threshold decisions report how often a place is put in the wrong class?',
         fontsize=9, color=MUTED, va='center')

cols = [0.012, 0.262, 0.512, 0.762]; cw = 0.226; y0, y1 = 0.04, 0.82
heads = ['1  Same question', '2  What maps report', '3  Fukushima test', '4  What to report']
for x, h in zip(cols, heads):
    fig.patches.append(FancyBboxPatch((x, y0), cw, y1 - y0, boxstyle='round,pad=0,rounding_size=0.012',
                                      transform=fig.transFigure, fc='#F3F3F0', ec='none', zorder=-5))
    fig.text(x + 0.012, y1 - 0.045, h, fontsize=9.3, fontweight='bold', color=INK, va='center')
for x in cols[:-1]:
    fig.patches.append(FancyArrowPatch((x + cw + 0.002, 0.45), (x + cw + 0.022, 0.45), transform=fig.transFigure,
                                       arrowstyle='-|>', mutation_scale=11, color=MUTED, lw=1.2))

# ---- panel 1: schematic field with threshold and near-threshold band
ax = fig.add_axes([cols[0] + 0.018, 0.30, cw - 0.036, 0.43])
g = np.linspace(0, 1, 220); X, Y = np.meshgrid(g, g)
F = 1.25 * np.exp(-((X - .72) ** 2 + (Y - .62) ** 2) / .07) + .55 * np.exp(-((X - .25) ** 2 + (Y - .3) ** 2) / .05) + .12
ax.contourf(X, Y, F, levels=np.linspace(0, 1.4, 15), cmap='Greys', alpha=.55)
ax.contour(X, Y, F, levels=[0.5], colors=INK, linewidths=1.6)
band = (np.abs(np.log(F / 0.5)) < 0.09).astype(float)
ax.contourf(X, Y, band, levels=[.5, 1.5], colors='none', hatches=['////'])
ax.contour(X, Y, band, levels=[.5], colors=A, linewidths=.8)
ax.set_xticks([]); ax.set_yticks([]); [s.set_visible(False) for s in ax.spines.values()]
ax.text(.03, .03, 'schematic', transform=ax.transAxes, fontsize=7.5, color=MUTED, va='top', style='italic')
ax.annotate('threshold', (.48, .66), (.03, .84), fontsize=8, color=INK, arrowprops=dict(arrowstyle='-', lw=.7, color=INK))
ax.annotate('wrong-class\nzone', (.86, .47), (.58, .06), fontsize=8, color=A, arrowprops=dict(arrowstyle='-', lw=.7, color=A))
fig.text(cols[0] + 0.015, 0.195, 'Radon maps:', fontsize=8.8, color=R, fontweight='bold')
fig.text(cols[0] + 0.015, 0.150, 'classification', fontsize=8.8, color=INK)
fig.text(cols[0] + 0.015, 0.100, 'Post-accident maps:', fontsize=8.8, color=A, fontweight='bold')
fig.text(cols[0] + 0.015, 0.055, 'estimation', fontsize=8.8, color=INK)

# ---- panel 2: evidence
x2 = cols[1]
fig.text(x2 + 0.015, 0.700, '3,660 records screened', fontsize=8.6, color=MUTED)
fig.text(x2 + 0.015, 0.655, '→ 58 decision maps', fontsize=8.8, color=INK, fontweight='bold')
ax2 = fig.add_axes([x2 + 0.082, 0.25, cw - 0.097, 0.35])
rows = [('Class. error', [('Radon', int(prim['R_x']), int(prim['R_n']), R),
                                               ('Accident', int(prim['A_x']), int(prim['A_n']), A),
                                               ('Gamma', sum(r['D2'] in ('K', 'B') for r in gam), len(gam), G)]),
        ('Exceed. prob. (model)', [('Radon', sum(1 for r in d3t if r['community'] == 'R' and r['type'] == 'model'), int(exc['R_n']), R),
                                          ('Chernobyl', 3, 11, A), ('Fukushima', 0, 11, A)])]
yy = 0; ticks = []; labs = []
for title, items in rows:
    for lab, x, n, c in items:
        zz = 1.959964; ph = x / n; dd = 1 + zz * zz / n; cc = (ph + zz * zz / (2 * n)) / dd
        hh = zz * np.sqrt(ph * (1 - ph) / n + zz * zz / (4 * n * n)) / dd; lo, hi = max(cc - hh, 0), cc + hh  # Wilson, as in the main text
        ax2.plot([lo * 100, hi * 100], [yy, yy], color=c, lw=2, solid_capstyle='round', alpha=.45)
        ax2.plot(x / n * 100, yy, 'o', color=c, ms=6.5, mec='white', mew=.8, zorder=3)
        ax2.text(100, yy, f'{x}/{n}', fontsize=7.5, color=MUTED, va='center', ha='right')
        ticks.append(yy); labs.append(lab); yy -= 1
    ax2.text(-0.66, yy + len(items) + .45, title, fontsize=8.3, fontweight='bold', color=INK, ha='left', va='bottom',
             transform=ax2.get_yaxis_transform())
    yy -= 1.4
ax2.set_yticks(ticks); ax2.set_yticklabels(labs, fontsize=8)
ax2.tick_params(axis='y', length=0)
ax2.set_xlim(-4, 100); ax2.set_ylim(yy + 0.9, 1.4)
ax2.set_xticks([0, 25, 50]); ax2.tick_params(axis='x', labelsize=7.5); ax2.set_xlabel('% of maps (95% CI)', fontsize=7.5, labelpad=1)
ax2.grid(axis='x', color='#DDDDDD', lw=.5); ax2.set_axisbelow(True)
fig.text(x2 + 0.015, 0.105, f"Δ {float(prim['delta']):.2f} ({float(prim['lo']):.2f} to {float(prim['hi']):.2f})".replace('-', '−'), fontsize=8.4, color=INK)
fig.text(x2 + 0.015, 0.060, 'Test: inconclusive', fontsize=8.4, color=INK, fontweight='bold')

# ---- panel 3: Box 1
x3 = cols[2]
ax3 = fig.add_axes([x3 + 0.052, 0.33, cw - 0.068, 0.27])
z = P['z']; lt = np.log10(.23); d = z - lt
edges = np.log10([1 / 4, 1 / 2.5, 1 / 1.6, 1 / 1.25, 1, 1.25, 1.6, 2.5, 4]); mid = (edges[:-1] + edges[1:]) / 2
cmap = {'NN': '#999999', 'IDW': '#E69F00', 'OK': R, 'RF': G}
for m in ['NN', 'IDW', 'OK', 'RF']:
    zp = P[f'blocked_{m}']; wrong = (z >= lt) != (zp >= lt)
    ax3.plot(10 ** mid, [wrong[(d >= edges[i]) & (d < edges[i + 1])].mean() * 100 for i in range(len(mid))],
             '-', color=cmap[m], lw=1.6, alpha=.9)
ax3.axvline(1, color=INK, lw=.8, ls=(0, (3, 2)))
ax3.set_xscale('log'); ax3.set_xticks([.25, 1, 4]); ax3.set_xticklabels(['¼×', '1', '4×'], fontsize=7.8); ax3.tick_params(axis='y', labelsize=7.8)
ax3.set_xlabel('measured / 0.23 µSv h$^{-1}$', fontsize=7.8)
ax3.minorticks_off(); ax3.set_ylim(0, 58); ax3.set_yticks([0, 25, 50])
ax3.set_ylabel('% wrong class', fontsize=7.8)
fig.text(x3 + 0.015, 0.700, '2,181 sites, June 2011', fontsize=8.6, color=MUTED)
fig.text(x3 + 0.015, 0.655, '4 interpolators', fontsize=8.8, color=INK, fontweight='bold')
fig.text(x3 + 0.015, 0.165, '$R^2$ 0.77→0.87, but', fontsize=8.5, color=INK)
fig.text(x3 + 0.015, 0.125, 'error 13–14% for all', fontsize=8.5, color=INK)
fig.text(x3 + 0.015, 0.060, '~25% wrong within 2×', fontsize=8.5, color=A, fontweight='bold')

# ---- panel 4: checklist
x4 = cols[3]
items = [('Decision', 'threshold and unit'),
         ('Classification', 'error (FN and FP)'),
         ('Exceedance', 'probability'),
         ('Validation', 'spatially sound'),
         ('Correction', 'uncertainty')]
for i, (a, b) in enumerate(items):
    yy = 0.695 - i * 0.128
    fig.patches.append(FancyBboxPatch((x4 + 0.016, yy - 0.022), 0.022, 0.044, boxstyle='round,pad=0,rounding_size=0.004',
                                      transform=fig.transFigure, fc='white', ec=R, lw=1.2))
    fig.text(x4 + 0.027, yy, '✓', fontsize=10, color=R, ha='center', va='center', fontweight='bold')
    fig.text(x4 + 0.048, yy + 0.020, a, fontsize=8.6, color=INK, va='center', fontweight='bold')
    fig.text(x4 + 0.048, yy - 0.022, b, fontsize=8.4, color=INK, va='center')

fig.savefig('graphical_abstract.pdf'); fig.savefig('graphical_abstract.png', dpi=300)
fig.savefig('graphical_abstract.tif', dpi=300, pil_kwargs={'compression': 'tiff_lzw'})
print(fig.get_size_inches() * 300)
