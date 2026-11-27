# Last updated 2026-11-27 01:00 by X45
"""A restrictive stage-10 sample of the single low pole, without strict contraction."""
import pickle
from functools import lru_cache
from flint import nmod_mpoly_ctx,Ordering
from qslib import msolve
from audit import LANE,P

H,S=3,7
with (LANE.parent/'M79/scratch/tmp/evencore_q.pkl').open('rb') as f:
    E=pickle.load(f)
with (LANE/'scratch/low_pole_slopes.pkl').open('rb') as f:
    src,slopes=pickle.load(f)
elim={n:(num,pv) for n,num,pv in E['elim']}
core=E['core_vars']
ctx=nmod_mpoly_ctx.get(tuple(core),P,Ordering.degrevlex)
base=dict(zip(core,ctx.gens()))
base.update(ph=ctx.constant(H),ps=ctx.constant(S),pg=ctx.constant(0))

def evaluate(data,names):
    out=ctx.constant(0)
    for e,c in data.items():
        if e[names.index('pg')]:
            continue
        val=ctx.constant(int(c.numerator)*pow(int(c.denominator),-1,P)%P)
        for n,d in zip(names,e):
            if d:
                val*=value(n)**d
        out+=val
    return out

@lru_cache
def value(n):
    if n in base:
        return base[n]
    num,pivot=elim[n]
    pv=evaluate(pivot,E['names'])
    assert pv.is_constant() and pv
    return evaluate(num,E['names'])/pv

a,b,c,d=(value(f'e3_{i}') for i in range(4))
ell=2*d+H*H
kap=-120*(3*a-c+(H-S)*ell)
p5=(H-S)*ell**2+2*(3*a-c)*ell-H*ell-value('e4_0')+value('e4_1')
fs=[evaluate(row,E['names']) for row in E['core']]+[evaluate(row,src) for row in slopes]+[p5]
p=LANE/'scratch/low_pole_37.ms'
inp=msolve.write_input(p,fs,P,core,guards=[kap])
r=msolve.run_msolve(p,mode='g2',linalg=2,threads=4,timeout=35,max_rss_gb=2.5)
print('row term counts',list(map(len,fs)),flush=True)
print(r.summary(),inp.sha256,r.answer.vdim() if r.answer.status!=msolve.NO_ANSWER else r.answer.reason,flush=True)
