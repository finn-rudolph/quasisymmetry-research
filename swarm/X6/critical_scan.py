"""Scan third-order GS data on the critical stratum. Evidence only; no universal identity inference."""
import sys,os,time,json
sys.path.insert(0,'swarm/M8');sys.path.insert(0,'swarm/L3');sys.path.insert(0,'swarm/P1');sys.path.insert(0,'swarm/M11')
import numpy as np
from zj import P,Layout,build,inv_mod,S3
from serp import Ser,P as PP
from gs_seed import gs_phi
from seeds import axi,local_vars,poly2
from theta import jets_from_arrays,shear
from fast_limits import get
assert P==PP
rng=np.random.default_rng(6107);rr=lambda:int(rng.integers(1,P));n=8;L=8;lay=Layout(8)
fc=[1,0,rr(),rr(),rr(),rr(),rr(),rr()];gc=[1,0,rr(),rr(),rr(),rr(),rr(),rr()];pc=[1,1,0];qc=[1,2,0];R0=1;f0=2

def field(fs,gs):
    phi=gs_phi(n,R0,fs,gs,pc,qc);In=Ser.const(0,n)
    for j in reversed(range(len(qc))):In=In*phi+Ser.const(qc[j]*inv_mod(j+1)%P,n)
    F=(Ser.const(f0*f0%P,n)+2*In*phi).sqrt(f0)
    B=axi(L-1,R0,0,phi.a,F.a)
    return B,phi

def crit(x,y):
    fs=list(fc);gs=list(gc);fs[1]=x;gs[1]=y;B,_=field(fs,gs)
    # physical B = Btil/rho, rho0=1; derivative along B adds -(B.grad rho)Btil.
    B0,D1,_=jets_from_arrays([bb.a for bb in B],P)
    vv=(D1.dot(B0)-2*B0[0]*B0)%P
    return np.array([int(vv[0]),int(vv[2])],dtype=np.int64)
f=crit(0,0);J=np.column_stack([(crit(1,0)-f)%P,(crit(0,1)-f)%P]);det=int(J[0,0]*J[1,1]-J[0,1]*J[1,0])%P
sol=np.array([[J[1,1],-J[0,1]],[-J[1,0],J[0,0]]]).dot(-f)%P*inv_mod(det)%P
fc[1],gc[1]=map(int,sol);assert not crit(*sol).any()
print('critical second data',list(sol),flush=True)
if os.environ.get('HIGH_ZERO'):
    fc[2:]=[0]*(len(fc)-2);gc[2:]=[0]*(len(gc)-2)
tag='_zero' if os.environ.get('HIGH_ZERO') else ''
if 'ONLY_F3' in os.environ:tag += '_point'
X,Y,U1,U2=local_vars(L-1,R0,0);rho=U1+1
start=time.time();counts=dict(regular=0,nontransverse=0,deep=0,uncertified=0);bad=[];hd0=0
limit=int(os.environ.get('GRID_LIMIT',str(P)))
for xx in ([int(os.environ['ONLY_F3'])] if 'ONLY_F3' in os.environ else range(limit)):
    for yy in ([int(os.environ['ONLY_G2'])] if 'ONLY_G2' in os.environ else range(P)):
        fs=list(fc);gs=list(gc);fs[2]=xx;gs[2]=yy;B,phi=field(fs,gs)
        A,_=build(B,L,lay)
        ob=get(A,B,lay,seed=6107+xx*P+yy)
        if os.environ.get('NORMALIZED_CHECK'):
            from normalized_saturation import normalized,saturated_columns
            from fast_limits import rank
            bn=normalized(B);an,_=build(bn,L,lay);wn=saturated_columns(bn,lay)
            assert rank(np.hstack([an,wn]))==ob['augmented_rank']
            print('normalized saturation direct rank',rank(np.hstack([an,wn])),flush=True)
        # Total-pressure Hessian; orbit-space x,z components.
        ps=poly2(phi.a,U1,U2,L-1);pres=S3.const(0,L-1)
        for j,co in reversed(list(enumerate(pc))):pres=pres*ps+co*inv_mod(j+1)%P
        total=pres*ps+sum((bb*bb for bb in [bi*rho.inv() for bi in B]),S3.const(0,L-1))*inv_mod(2)
        assert all(int(total.d(j).a[0,0,0])%P==0 for j in range(3))
        h0=int(total.d(0).d(0).a[0,0,0]);h1=int(total.d(0).d(2).a[0,0,0]);h2=int(total.d(2).d(2).a[0,0,0]);hd=(h0*h2-h1*h1)%P
        hd0+=int(hd==0)
        kind='uncertified' if not ob['certified'] else ('deep' if ob['low_deficit'] else ('nontransverse' if ob['intersection'] else 'regular'))
        counts[kind]+=1
        if kind!='regular':
            item=dict(f3=xx,g2=yy,hessian_det=hd,**ob);bad.append(item);print('BAD',item,flush=True)
    print('row',xx,'counts',counts,'Hessian zeros',hd0,'seconds',round(time.time()-start,1),flush=True)
out=dict(prime=P,counts=counts,hessian_zeros=hd0,bad=bad,parameters=dict(fc=fc,gc=gc,pc=pc,qc=qc))
with open(f'swarm/X6/runs/critical_scan_p{P}{tag}.json','w') as f:json.dump(out,f,indent=2)
print('FINAL',out,flush=True)
