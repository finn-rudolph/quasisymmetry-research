"""Exclude all planar order4/5 extensions of a lower-data neighborhood.
Uses the proved rank bound / two local gauges in order4_affinity.md.
"""
import json,time
from decimal import Decimal,getcontext,localcontext,ROUND_CEILING
import numpy as np
from flint import arb,arb_mat
from exact_tower import Tower,harms
from arb_tower import ArbTower
from cached_extension import remap
from decimal_linear import solve

digits=240;getcontext().prec=digits
cert=json.load(open('swarm/X1/runs/certificate_control_K75.json'));assert cert['passed']
data=json.load(open(cert['source']));old=Tower(4,data['K'],0,True)
tw=ArbTower(5,14,True,digits=digits);original=np.array([Decimal(v) for v in data['xf']],dtype=object)
center=remap(old,np.array([arb(str(v)) for v in original],dtype=object),tw)
high_names={'g4','c4','P3','lam4','c5','j5'}
high={i for name in high_names for i in range(tw.sl[name].start,tw.sl[name].stop)}
vary=[int(i) for i in tw.ifree if i not in high]
for i in high:center[i]=arb(0)
unknown=list(range(tw.sl['g4'].start+1,tw.sl['g4'].start+7))
unknown += [tw.sl['c4'].start+j for j,h in enumerate(harms(4,kmin=1)) if h[1]=='s']
unknown += [tw.sl['P3'].start];assert len(unknown)==9
D=np.zeros((tw.nfull,9));D[unknown,np.arange(9)]=1
r,J=tw.residual(center,D)
rows=[i for i,label in enumerate(tw.labels) if label[0] in ('phi5','phi6')]
def dec(v):return Decimal(v.mid().str(digits+5,radius=False,more=True))
A=np.array([[dec(v) for v in row] for row in J[rows]],dtype=object)
b=np.array([dec(v) for v in r[rows]],dtype=object)
rs=np.array([Decimal(1)/max(Decimal(1),abs(bb),max(abs(v) for v in row)) for row,bb in zip(A,b)],dtype=object)
cs=np.array([Decimal(1)/max(abs(v) for v in col) for col in (A*rs[:,None]).T],dtype=object)
aug=np.column_stack([A*rs[:,None]*cs[None,:],b*rs])
_,rank,piv=solve(aug.T,np.full(10,Decimal(0),dtype=object),True,threshold=Decimal('1e-80'))
assert rank==10,('point augmented rank',rank)
selected=[rows[i] for i in piv];selected_rs=rs[piv]
print('SELECTED AUGMENTED MINOR',dict(rank=rank,rows=[tw.labels[i] for i in selected]),flush=True)
relevant_old=set()
for name,sl in old.sl.items():
    if name not in tw.sl:continue
    ns=tw.sl[name]
    for j in range(min(sl.stop-sl.start,ns.stop-ns.start)):
        if ns.start+j in vary:relevant_old.add(sl.start+j)
with localcontext() as dc:
    dc.rounding=ROUND_CEILING
    old_radius=max(max(Decimal(1),original[i].copy_abs())*Decimal(cert['radius'])
        for i in cert['selected_full_columns'] if i in relevant_old)
records=[];start=time.monotonic()
for radius in ('1e-100','1e-80','1e-60','1e-40','1e-30','1e-25','1e-20','1e-18'):
    box=center.copy();ball=tw.r.scalar(['-'+radius,radius])
    for i in vary:box[i]+=ball
    r,J=tw.residual(box,D)
    matrix=[[J[i,j]*arb(str(scale))*arb(str(cs[j])) for j in range(9)]+[r[i]*arb(str(scale))]
        for i,scale in zip(selected,selected_rs)]
    det=arb_mat(matrix).det();passed=0 not in det
    denom=arb(0)
    for omit,scale in enumerate(selected_rs):
        cofactor=arb_mat([row[:9] for i,row in enumerate(matrix) if i!=omit]).det()
        denom+=cofactor.abs_upper()*arb(str(scale))
    bound=(det.abs_lower()/denom.abs_upper()).lower() if passed else arb(0)
    record=dict(radius=radius,passed=passed,determinant=str(det),
        determinant_lower_binary=[str(v) for v in det.lower().man_exp()],
        determinant_upper_binary=[str(v) for v in det.upper().man_exp()],
        raw_residual_lower_bound=str(bound),lower_bound_binary=[str(v) for v in bound.man_exp()],
        contains_S4_box=old_radius<Decimal(radius),seconds=time.monotonic()-start)
    records.append(record);print(json.dumps(record),flush=True)
    if not passed:break
with open('swarm/X1/runs/certificate_all_order4_failure.json','w') as f:
    json.dump(dict(source=cert['source'],N=5,K=14,digits=digits,lower_varying_columns=vary,
        unrestricted_names=sorted(high_names),gauge_fixed=['g4_0','lam4'],
        affine_columns=unknown,selected_rows=[tw.labels[i] for i in selected],trials=records),f,indent=2)
