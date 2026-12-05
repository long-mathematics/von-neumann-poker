#!/usr/bin/env python3
"""Plot preserved numerical evidence; no additional poker sweep is run."""
from pathlib import Path
import argparse
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output-dir',type=Path,default=root,
                    help='Destination for PNG/PDF; data are read beside the script')
output=parser.parse_args().output_dir
output.mkdir(parents=True,exist_ok=True)
d=json.loads((root/'sqrt2_40m.json').read_text())
rows=[r for r in d['prefixes'] if r['N']>=10000]
n=np.array([r['N'] for r in rows],dtype=float)
mean=np.array([r['mean'] for r in rows])
cdf=np.array([r['cdf_counts'][24]/(r['N']-1) for r in rows])
b=np.sqrt(2);D=(b+1)*(b+4);delta=(3-b)/4+1/4
small2=(b*1.5**2/D)/2**(2/3)
error=(small2+3*delta*(n**(1/3)-2**(1/3)))/(n-1)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,(ax,ay)=plt.subplots(2,1,figsize=(9,6.7),sharex=True,gridspec_kw={'height_ratios':[1.15,1]})
ax.plot(n,mean,color='#235789',lw=2,label=r'Mean of $Q_n/(D n^{2/3})$')
ax.fill_between(n,mean-error,mean,color='#235789',alpha=.18,label=r'Bound on correction to mean of $W_1(n)/n^{2/3}$')
ax.set_ylabel('Empirical mean')
ax.set_ylim(.3858,.3921)
ax.legend(loc='upper right',frameon=False,fontsize=9)
ax.set_title(r'Quadratic bet $b=\sqrt{2}$: persistent dependence on logarithmic scale',fontsize=13,pad=14)
for phase,color,marker,label in [(1000,'#be4b39','o','Phase A'),(4000,'#26835a','s','Phase B')]:
    x=float(phase);xs=[]
    while x<=d['N']:
        if x>=10000:xs.append(round(x))
        x*=(1+b)**3
    look={r['N']:r for r in d['prefixes']}
    ax.scatter(xs,[look[k]['mean'] for k in xs],color=color,s=28,marker=marker,zorder=5)
    ay.scatter(xs,[look[k]['cdf_counts'][24]/(k-1) for k in xs],color=color,s=28,marker=marker,zorder=5,label=label)
ay.plot(n,cdf,color='#235789',lw=2)
ay.set_ylabel(r'Proxy empirical CDF at $z=0.6$')
ay.set_ylim(.837,.870)
ay.legend(loc='lower right',frameon=False)
ay.set_xlabel(r'Largest deck size $N$ (logarithmic axis)')
for a in (ax,ay):
    a.set_xscale('log');a.grid(axis='both',alpha=.18)
fig.text(.11,.012,'All 2 ≤ n ≤ 40,000,000 evaluated. Markers advance by (1 + √2)³ ≈ 14.071.\nQₙ/D is the stable exact-formula proxy; floating-point roundoff is not enclosed by the shaded band.',fontsize=8.5,color='#444444')
fig.tight_layout(rect=(0,.065,1,1))
fig.savefig(output/'sqrt2_log_scale_oscillation.png',dpi=200)
fig.savefig(output/'sqrt2_log_scale_oscillation.pdf')
print('Saved PNG and PDF research figures.')
