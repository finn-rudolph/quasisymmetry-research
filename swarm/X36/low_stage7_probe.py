"""Bounded linear extension test of the rational stage-six low data."""
import json
import sys
from pathlib import Path
import sympy as sp
from flint import fmpq
from line_model import LineModel

stage=int(sys.argv[sys.argv.index('--stage')+1]) if '--stage' in sys.argv else 7
M=LineModel(stage,['1','0','1','0','0','0','0'],0,())
for lev in range(3,7):M.line_step(lev)
free4='--free4' in sys.argv
fixed={n:fmpq(0) for n in M.names if n.startswith(('k3',) if free4 else ('k3','k4'))}
fixed['k3v1']=fmpq(63)
if not free4:fixed['k4v3']=fmpq(54171,59)
M.eqs += [M.ctx.gen(M.names.index(n))-v for n,v in fixed.items()]
M.eliminate(6);M.compact()
print('AFTER_FIXED',len(M.eqs),flush=True)
for lev in range(7,stage+1):info=M.line_step(lev)
print('SPECIALIZED_REMAINING',len(M.eqs),[str(f) for f in M.eqs],flush=True)
M.export(Path(f'swarm/X36/runs/low{stage}_free4' if free4 else f'swarm/X36/runs/low{stage}_specialized'),True)
if all(f.total_degree()<=1 for f in M.eqs):
    syms=sp.symbols(M.names);eqs=[sp.sympify(str(f).replace('^','**'),locals=dict(zip(M.names,syms))) for f in M.eqs]
    sol=sp.linsolve(eqs,syms) if eqs else 'All remaining coordinates free'
    print('EXACT_LINEAR_SOLUTION',str(sol),flush=True)
else:print('NONLINEAR_CORE_EXPORTED; no linear solve attempted',flush=True)
