import csv, json
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.linewidth':0.6,'xtick.major.width':0.6,'ytick.major.width':0.6,'pdf.fonttype':42})
S='/home/claude/jermap/search/'
res={r['analysis']:r for r in csv.DictReader(open(S+'results_primary_secondary.csv',encoding='utf-8-sig'))}
pooled=json.load(open(S+'pooled_results.json'))
def row(label,key,group):
    r=res[key]; return (label,float(r['delta']),float(r['lo']),float(r['hi']),f"{r['R_x']}/{r['R_n']} vs {r['A_x']}/{r['A_n']}",group)
rows=[
 row('Primary: classification error (K/B)','Primary: K/B among decision maps','P'),
 ('Single post-accident K/B study recoded C',0.167,-0.006,0.319,'6/36 vs 0/22','S'),
 row('Strict D0 rule (clause i only)','Sensitivity: strict D0 (clause i only)','S'),
 row('This journal only','Sensitivity: this journal only','S'),
 row('Other journals only (no events)','Sensitivity: other journals only','S'),
 row('Missed maps, point FN rate','Sensitivity: FN scenario (point FN rate)','S'),
 row('Missed maps, upper FN rate','Sensitivity: FN scenario (upper FN rate)','S'),
 row('Published after 2011','Secondary: published >2011','2'),
 row('Exceedance probability (D3 = 3)','Secondary: exceedance probability (D3=3)','2'),
 ('Pooled, all purposes: K/B',pooled['KB'][2],pooled['KB'][3],pooled['KB'][4],'weighted','D'),
 ('Pooled, all purposes: D3 = 3',pooled['D3=3'][2],pooled['D3=3'][3],pooled['D3=3'][4],'weighted','D'),
]
dec=list(csv.DictReader(open(S+'final_decision_set.csv',encoding='utf-8-sig')))
nd=[r for r in csv.DictReader(open(S+'pooled_nondecision_codes.csv',encoding='utf-8-sig')) if r['ELIG']=='include']
groups=[('Radon\ndecision',[r for r in dec if r['community']=='R']),
        ('Chernobyl\ndecision',[r for r in dec if r['accident_sub']=='CH']),
        ('Fukushima\ndecision',[r for r in dec if r['community']=='A' and r['accident_sub']=='FK']),
        ('Radon\nnon-decision*',[r for r in nd if r['community']=='R']),
        ('Accident\nnon-decision*',[r for r in nd if r['community']=='A']),
        ('Gamma',[r for r in csv.DictReader(open(S+'gamma_codes.csv',encoding='utf-8-sig')) if r['ELIG']=='include'])]
OI={'blue':'#0072B2','orange':'#E69F00','green':'#009E73','verm':'#D55E00','sky':'#56B4E9','grey':'#999999','yellow':'#F0E442','purple':'#CC79A7'}
FS=10; FM=9.5   # base and minimum font size (pt) at final 190 mm width
fig=plt.figure(figsize=(190/25.4,112/25.4))
ax=fig.add_axes([0.405,0.20,0.44,0.70])
n=len(rows); y=list(range(n))[::-1]
col={'P':'black','S':OI['blue'],'2':OI['verm'],'D':OI['grey']}
mk={'P':'D','S':'o','2':'s','D':'^'}
XMAX=0.62
ax.axvspan(0.20,XMAX,color=OI['green'],alpha=0.08,lw=0)
ax.axvline(0,color='k',lw=0.7); ax.axvline(0.20,color=OI['green'],lw=1.0,ls='--')
for yi,(lab,d,lo,hi,cnt,g) in zip(y,rows):
    ax.plot([lo,hi],[yi,yi],color=col[g],lw=1.8 if g=='P' else 1.2,solid_capstyle='butt')
    ax.plot(d,yi,marker=mk[g],color=col[g],ms=8 if g=='P' else 6,mec='white',mew=0.6)
    ax.annotate(cnt,xy=(1.02,yi),xycoords=('axes fraction','data'),va='center',ha='left',fontsize=FM,color='0.25',annotation_clip=False)
ax.annotate('R vs A',xy=(1.02,n-0.4),xycoords=('axes fraction','data'),fontsize=FM,fontweight='bold',color='0.25',annotation_clip=False)
ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows],fontsize=FS)
gseq=[r[5] for r in rows]
for i in range(1,n):
    if gseq[i]!=gseq[i-1]: ax.axhline(y[i]+0.5,color='0.75',lw=0.6,ls=':')
ax.get_yticklabels()[0].set_fontweight('bold')
ax.set_xlim(-0.40,XMAX); ax.set_ylim(-0.6,n+0.3)
ax.set_xticks([-0.4,-0.2,0,0.2,0.4,0.6]); ax.tick_params(labelsize=FS)
ax.set_xlabel('Δ = radon − post-accident proportion (95% CI)',fontsize=FS)
ax.text(0.215,n-0.05,'support threshold\n(Δ ≥ 0.20, lower CI > 0)',fontsize=FM,color=OI['green'],va='bottom')
for s_ in ('top','right'): ax.spines[s_].set_visible(False)
from matplotlib.lines import Line2D
leg=[Line2D([],[],marker=mk[k],color=col[k],ls='-',lw=1.2,ms=6,label=l) for k,l in (('P','Primary'),('S','Sensitivity'),('2','Secondary'),('D','Pooled, design-weighted'))]
fig.legend(handles=leg,loc='center',bbox_to_anchor=(0.5,0.035),fontsize=FM,frameon=False,ncol=4,handlelength=1.8,columnspacing=1.2)
def stack(axx,key,cats,colors,names,title,letter):
    ys=list(range(len(groups)))[::-1]
    left=[0]*len(groups)
    for c,cl,nm in zip(cats,colors,names):
        v=[sum(r[key]==c for r in g)/len(g) for _,g in groups]
        axx.barh(ys,v,left=left,color=cl,height=0.7,edgecolor='white',lw=0.5,label=nm)
        for yy,l_,vv in zip(ys,left,v):
            if vv>=0.15: axx.text(l_+vv/2,yy,f"{vv:.0%}".replace('%',''),ha='center',va='center',fontsize=FM,color='white' if cl not in('#DDDDDD',OI['sky']) else 'black')
        left=[l+vv for l,vv in zip(left,v)]
    axx.set_yticks(ys); axx.set_yticklabels([f"{l} ({len(g)})" for l,g in groups],fontsize=FM)
    axx.set_xlim(0,1); axx.set_xticks([0,0.5,1]); axx.set_xticklabels(['0','50','100'],fontsize=FM); axx.set_xlabel('Share of maps (%)',fontsize=FM)
    for s_ in ('top','right'): axx.spines[s_].set_visible(False)
    axx.legend(fontsize=FM,frameon=False,loc='lower left',bbox_to_anchor=(-0.08,1.01),ncol=2,handlelength=1,columnspacing=0.8,handletextpad=0.4)
short=['Radon, decision','Chernobyl, decision','Fukushima, decision','Radon, non-dec.†','Accident, non-dec.†','Terr. gamma‡']
groups=[(sh,g) for sh,(l,g) in zip(short,groups)]
fig.savefig('fig2.pdf'); fig.savefig('fig2.png',dpi=200)
fig=plt.figure(figsize=(190/25.4,92/25.4))
bx=fig.add_axes([0.235,0.27,0.245,0.47]); cx=fig.add_axes([0.725,0.27,0.245,0.47])
stack(bx,'D2',['N','C','K','B'],[OI['grey'],OI['sky'],OI['orange'],OI['verm']],['N none','C continuous','K classification','B both'],'Evaluation metric (D2)','b')
stack(cx,'D3',['0','1','2','3'],['#DDDDDD',OI['sky'],OI['blue'],OI['purple']],['0 none','1 global','2 per-location','3 exceed. prob.'],'Uncertainty display (D3)','c')
# stretch b and c to use the left margin (panel a needs it for long labels, b/c do not)
fig.text(0.005,0.94,'a',fontweight='bold',fontsize=12); fig.text(0.035,0.94,'Evaluation metric (D2)',fontweight='bold',fontsize=FS)
fig.text(0.50,0.94,'b',fontweight='bold',fontsize=12); fig.text(0.53,0.94,'Uncertainty display (D3)',fontweight='bold',fontsize=FS)
fig.text(0.01,0.012,'† random sample of eligible non-decision maps (unweighted shares)\n‡ full-text census of terrestrial gamma maps in this journal (none decision-oriented)',fontsize=9,color='0.25',va='bottom')
fig.savefig('fig3dist.pdf'); fig.savefig('fig3dist.png',dpi=200)
