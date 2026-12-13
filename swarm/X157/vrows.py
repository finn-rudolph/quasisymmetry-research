"""Transverse case b=1. Homogeneous extraction of X151's identities.
Use X151 variable names. pp denotes p_H(0), I2=C/2, j4 denotes
D4=H40-disk_d^2/8, b20=e/4, b11=j/3. See vcheck.py.
"""
import sys
from pathlib import Path
sys.path.append(str(Path('swarm/X151').resolve()))
from speed import raw,group
from reduced import reduce,step
from pole7 import lower,parse
from flint import fmpq_mpoly,fmpq

def wts():
    return dict(nu=3,k=1,ki=-1,ni=-3,x=1,I2=1,b11=2,b02=4,pp=4,
                **{f"{v}{k}":k+1 for v in 'PT' for k in range(13)},
                c30=0,c21=2,c12=4,c03=6,I4=5,j2=7,e31=2,e13=6,e22=4,e04=8,pp2=8,
                j4=2)

def make(top=4):
    a,Y=raw(top)
    F=reduce(a,Y)
    F['M']=step(a,F)
    del F['H']
    if top>=4:F['N']=lower(a,F,Y['C43'],'drop43')
    return a,Y,F

def extract(a,f,h):
    p=group(a,f,**wts()).get(h,a.zero)
    return p.subs(dict(nu=1,ni=1,b02=0,j2=0,c03=0))

def overrides(r):
    # The S6 phase is nilpotent in this chart.
    r.derivatives['x']=r.g['x']**2-r.ki**4+2*r.g['T0']*r.ki**2
    return r

def source(top=4,allrows=False,base=None):
    if base is None:base=make(top)
    r,Y,F=base
    overrides(r)
    wt=dict(Q=4,C=5,M=4,N=7)
    out={name:extract(r,f,wt[name]) for name,f in F.items()}
    g=r.g
    ep=g['pp']*(3-2*g['b20'])/4
    out['M']+=6*r.k**2*g['j4']+2*ep
    if 'N' in out:
        out['N']-=fmpq(12,5)*r.k**4*g['x']*g['j4']+fmpq(2,5)*r.k**2*(g['x']+2*g['P0'])*ep
    if allrows:
        out.update(Q2=out['Q'],C32=extract(r,Y['C32'],5),Q3=extract(r,Y['Q3'],4)+6*r.k**2*g['j4']+ep)
    return r,out

def sub(r,f,**kw):
    return r.red(f.compose(*[kw.get(n,v) if not isinstance(kw.get(n,v),int) else r.ctx.constant(kw[n]) for n,v in r.g.items()]))

def read_mult(r):
    ms={}
    for line in Path('swarm/X151/row_lifts.txt').read_text().splitlines():
        tag,_,h=line.partition(' ')
        if tag[:2] in ('CQ','MC','MQ'):
            ms[tag]=fmpq_mpoly(h,r.ctx)
    return ms
if __name__=='__main__':
    r,F=source()
    g=r.g
    print('Q',3*F['Q'])
    for name,f in F.items():
        print(name,len(f))
        tabs=group(r,f,k=1,ki=-1)
        h=max(tabs)
        print(h,tabs[h])
