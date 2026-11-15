"""Bounded low-stage Q inspection of the umbilic slice; no nonlinear solve."""
import json,time
from pathlib import Path
import sympy as sp
from inv_model import InvariantModel
start=time.time()
M=InvariantModel(7,['1','0','1','1','1'],prime=0,localize_rank=True)
M.span=True
for n in range(3,8):
    M.step(n)
    if n==3:M.use_rank_chart()
M.export('swarm/X29/runs/h0_lowQ_L7')
w=sp.Symbol('rankW');y=sp.Symbol('k5v4')
rows=[]
for f in M.eqs:
    F=sp.sympify(str(f).replace('^','**'))
    coefficient=sp.factor(sp.diff(F,y))
    special=sp.factor(F.subs(w,-2))
    rows.append(dict(equation=str(F),highest_variable_coefficient=str(coefficient),Wminus2=str(special)))
    print('PIVOT',coefficient,flush=True)
    print('W=-2',special,flush=True)
# Eliminate the common top coordinate without dividing a variable.
F,G=[sp.sympify(str(f).replace('^','**')) for f in M.eqs]
A=sp.diff(F,y);B=sp.diff(G,y)
reduced=sp.factor(B*F-A*G)
print('CROSS_RELATION',reduced,flush=True)
result=dict(second_jet=[1,0,1,1,1],stage=7,rows=rows,
            elimination_relation=str(reduced),seconds=time.time()-start)
values=[M.scalar(0) for _ in M.names]
for name,value in {'rankW':'-2','iv_rankW':'-1/2','k4v1':'1','k4v2':'-43/3'}.items():
    values[M.names.index(name)]=M.scalar(value)
assert not any(f(*values) for f in M.eqs)
jet=[f(*values) for f in M.X]
raw=[M.scalar(0) for _ in M.S.rows]
for (row,cc,uc),coefficient in M.terms.items():
    raw[row]+=M.scalar(coefficient)*jet[cc]*jet[uc]
for row,col,coefficient in M.linear:raw[row]+=M.scalar(coefficient)*jet[col]
raw[M.S.rows.index(('dot',1,0,M.S.R.idx[(0,0,0)]))]-=1
assert not any(raw)
result['Wminus2_real_stage7_point']={name:str(value) for name,value in zip(M.names,values) if value}
result['stage7_original_rows_at_point_zero']=True
print('W=-2 REAL STAGE7 POINT CHECKED',flush=True)
Path('swarm/X29/runs/h0_lowQ_inspect.json').write_text(json.dumps(result,indent=2))
print('DONE',time.time()-start,flush=True)
