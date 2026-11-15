"""Numerical Jacobian cokernel/forcing audit on the certified S4 center.
This probes possible special-stratum compatibility; it proves no obstruction.
"""
import json,time
from decimal import Decimal,getcontext
import numpy as np
from flint import arb,arb_mat,ctx
from exact_tower import Tower
from arb_tower import ArbTower
from cached_extension import remap
from operator_jacobian import operator_jacobian,differential_orders
from decimal_linear import solve
getcontext().prec=180;ctx.dps=220
data=json.load(open('swarm/X1/runs/decimal_N4_K75_pl1_extended.json'))
old=Tower(4,75,0,True);xx=np.array([Decimal(v) for v in data['xf']],dtype=object)
records=[]
for K in (14,22):
    start=time.monotonic();tw=ArbTower(5,K,True,digits=220);x=remap(old,xx,tw)
    x=np.array([Decimal(v.mid().str(230,radius=False,more=True)) if hasattr(v,'mid') else Decimal(str(v)) for v in x],dtype=object)
    r,J=operator_jacobian(tw,x,orders=differential_orders(tw))
    r=np.array([Decimal(v.mid().str(190,radius=False,more=True)) for v in r],dtype=object)
    J=np.array([[Decimal(v.mid().str(190,radius=False,more=True)) for v in row] for row in J],dtype=object)
    sc=np.array([max(Decimal(1),abs(x[i])) for i in tw.ifree],dtype=object)
    A=J*sc[None,:];rs=np.array([Decimal(1)/max(Decimal(1),max(abs(v) for v in row)) for row in A],dtype=object);A=A*rs[:,None]
    zero=np.full(len(r),Decimal(0),dtype=object)
    _,rankall,_=solve(A,zero,True,threshold=Decimal('1e-50'))
    slots={'sig1':tw.sl['sig'].start+1,'kap0':tw.sl['kap'].start,'j1':tw.sl['j1'].start,'P1':tw.sl['P1'].start}
    lookup={int(i):j for j,i in enumerate(tw.ifree)};fixed={lookup[i] for i in slots.values()}
    cols=[j for j in range(tw.nx) if j not in fixed];B=A[:,cols]
    _,rank,piv=solve(B,zero,True,threshold=Decimal('1e-50'))
    record=dict(K=K,rows=len(r),full_rank=rankall,fixed_units_rank=rank,seconds=time.monotonic()-start)
    if rank==len(r)-1:
        U=B[:,piv];_,rk,rr=solve(U.T,np.full(rank,Decimal(0),dtype=object),True,threshold=Decimal('1e-50'))
        assert rk==rank;free=next(i for i in range(len(r)) if i not in rr)
        V=arb_mat([[arb(str(v)) for v in row] for row in U[rr]])
        q=V.transpose().solve(arb_mat([[arb(str(-v))] for v in U[free]]))
        w=np.full(len(r),Decimal(0),dtype=object);w[free]=1
        w[rr]=[Decimal(q[j,0].mid().str(190,radius=False,more=True)) for j in range(rank)]
        forcing=sum(w*r*rs);defect=max(abs(v) for v in w@B)
        ratios={nm:str(sum(w*rs*J[:,lookup[i]])/forcing) for nm,i in slots.items()} if forcing else {}
        record.update(forcing=str(forcing),left_null_defect=str(defect),unit_derivative_over_forcing=ratios)
    print(json.dumps(record),flush=True);records.append(record)
with open('swarm/X1/runs/phi6_defect.json','w') as f:json.dump(records,f,indent=2)
