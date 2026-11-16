"""Standalone clean-checkout generator; no downloads or outside-lane writes."""
import argparse,sys
from pathlib import Path
sys.path.insert(0,'swarm/X32')
from mhs_model import MHSModel,ROOT
from reduced_model import ReducedModel

ap=argparse.ArgumentParser()
ap.add_argument('--case',choices=['generic','beta0','beta0_sub','rline','simple'],required=True)
ap.add_argument('--prime',type=int,default=32003)
ap.add_argument('--stage',type=int,default=12)
ap.add_argument('--reduce',action='store_true')
a=ap.parse_args()
cases={'simple':('1,0,1,0,0,0,1',[]),
       'generic':('1,2,1,1,2,1,3',[]),
       'beta0':('1,0,-1,0,0,0,0',[]),
       'beta0_sub':('1,1/2,-1,0,0,0,0',[]),
       'rline':('1,2,1,1,2,1,3',['r'])}
pars,free=cases[a.case]
M=(ReducedModel if a.reduce else MHSModel)(a.stage,pars.split(','),a.prime,free)
assert not any(M.residual(2,True)[1])
for lev in range(3,a.stage+1):
    M.step(lev,lev==a.stage)
    stem=ROOT/'runs'/('cluster_'+a.case+('_red' if a.reduce else '')+f'_p{a.prime}_L{lev}')
    M.export(stem,savejet=(lev==a.stage))
    if any(e.is_constant() and e for e in M.eqs):
        print('EARLY_UNIT '+str(stem)+'.json',flush=True);break
print('FINAL_MODEL '+str(stem)+'.json',flush=True)
