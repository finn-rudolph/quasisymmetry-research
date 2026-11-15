"""Exact rational third-jet pencil on the critical GS stratum, targeting degree-5 leading terms.
A genuine rational rank drop proves failure of the saturated transversality criterion, not failure of P.
"""
import sys,pickle,time
import sympy as s
import flint
import numpy as np
sys.path.insert(0,'swarm/M8')
from zj import Layout
from reduced_top import x,y,z,params,a,b,p,q,r,t,c,d,modes,E
f4=s.symbols('f4');X=(x,y,z);start=time.time()

def trunc(v,n=3):
    po=s.Poly(s.expand(v),*X)
    return s.expand(sum(cc*x**m[0]*y**m[1]*z**m[2] for m,cc in po.terms() if sum(m)<=n))
S,Z=s.symbols('S Z')
# This is the integer lift of the p=19 test except the critical second derivatives,
# which are solved exactly over Q. Third data f3=0,g2=6; fourth g3=18; f4 is free.
phiZ=[S+s.Rational(1,20)*S*S+f4*S**4,1+s.Rational(1,10)*S+6*S*S+18*S**3]
for j in range(3):
    rhs=-4*(1+S)*s.diff(phiZ[j],S,2)-(3+S)*phiZ[j]-(2+S if j==0 else 0)
    phiZ.append(s.expand(rhs/((j+1)*(j+2))))
phi=s.expand(sum(sum(cc*S**ii for (ii,),cc in s.Poly(v,S).terms() if ii+j<=4)*Z**j for j,v in enumerate(phiZ)))
rho=(1+x)**2+y*y;ps=trunc(phi.subs({S:rho-1,Z:z}),3)
zz=s.symbols('zz');Fpol=s.series(s.sqrt(4+2*zz+2*zz*zz),zz,0,4).removeO();F=trunc(Fpol.subs(zz,ps))
psS=trunc(s.diff(phi,S).subs({S:rho-1,Z:z}));psZ=trunc(s.diff(phi,Z).subs({S:rho-1,Z:z}))
Bt=[trunc(-psZ*(1+x)-F*y),trunc(-psZ*y+F*(1+x)),trunc(2*rho*psS)]
H=s.Matrix([[2,2,-1],[2,-1,2],[-1,2,2]])/3
coords=H*s.Matrix(X);bc=[trunc(v.subs(dict(zip(X,coords)),simultaneous=True)) for v in Bt]
br=H.T*s.Matrix(bc);assert [v.subs(dict.fromkeys(X,0)) for v in br]==[0,0,3]
w=trunc(br[2]/3-1);iv=trunc((1-w+w*w-w**3)/3)
B=[trunc(v*iv) for v in br];assert B[2]==1
assert s.diff(B[0],z).subs(dict.fromkeys(X,0))==0 and s.diff(B[1],z).subs(dict.fromkeys(X,0))==0
print('rational normalized 3-jet built',round(time.time()-start,2),flush=True)
lay=Layout(8);tr=[i for i,m in enumerate(lay.rm*4) if sum(m)>=5];tc=list(np.flatnonzero(lay.coldeg>=6));rmap={v:i for i,v in enumerate(tr)}
Bco=[s.Poly(v,*X).as_dict() for v in B]
B2co=[{m:v for m,v in bb.items() if sum(m)<=2} for bb in Bco]
def fq(v):
    v=s.Rational(v);return flint.fmpq(int(v.p),int(v.q))

def rref(A):
    R,rk=A.rref();piv=[]
    for i in range(rk):
        for j in range(R.ncols()):
            if R[i,j]:piv.append(j);break
    return R,rk,piv

def null(A):
    R,rk,piv=rref(A);free=[j for j in range(A.ncols()) if j not in piv]
    out=flint.fmpq_mat(A.ncols(),len(free))
    for j,cj in enumerate(free):
        out[cj,j]=1
        for i,pc in enumerate(piv):out[pc,j]=-R[i,cj]
    return out

Q=flint.fmpq_mat(len(tr),len(tc))
for k,col in enumerate(tc):
    comp=col//lay.nc1;mon=lay.cm[col%lay.nc1]
    for der in range(3):
        fac=mon[der]
        if not fac:continue
        sig=list(mon);sig[der]-=1
        for eq,bcomp in [(der,comp),(comp,der)]:
            for mm,cv in B2co[bcomp].items():
                target=tuple(sig[j]+mm[j] for j in range(3))
                if sum(target)>7:continue
                row=eq*lay.nr1+lay.rtab[target]
                if row in rmap:Q[rmap[row],k]+=fq(fac*cv)
        if der==comp:
            row=3*lay.nr1+lay.rtab[tuple(sig)]
            if row in rmap:Q[rmap[row],k]+=fac
print('rational Q built',round(time.time()-start,2),flush=True)
obj=pickle.load(open('swarm/X6/runs/saturation.pkl','rb'))
co=lambda cc,mm:B2co[cc].get(mm,0)
sub={a:0,b:0,p:co(0,(1,0,0)),q:co(0,(0,1,0)),r:co(1,(1,0,0)),t:co(1,(0,1,0))}
ms=[(2,0,0),(1,1,0),(0,2,0),(1,0,1),(0,1,1),(0,0,2)]
for j,mm in enumerate(ms):sub[c[j]]=co(0,mm);sub[d[j]]=co(1,mm)
F=obj['F'].subs(sub)
W=flint.fmpq_mat(len(tr),16)
def source(mm,vec):
    target=(mm[0],mm[1],mm[2]+2);row=rmap[3*lay.nr1+lay.rtab[target]]
    for j,val in enumerate(vec):W[row,j]=-fq(val)/((mm[2]+1)*(mm[2]+2))
for j in range(5):
    vv=[0]*16;vv[j]=1;source((j,4-j,0),vv)
    vv=[0]*16;vv[5+j]=1;source((j,4-j,1),vv)
for j in range(4):source((j,3-j,2),list(F.row(j))+[0]*6)
for j in range(6):
    vv=[0]*16;vv[10+j]=1;source((j,5-j,0),vv)
QS=flint.fmpq_mat([Q.tolist()[i]+W.tolist()[i] for i in range(len(tr))])
left=null(QS.transpose()).transpose()
print('rational saturated Q rank',len(tr)-left.nrows(),'cokernel',left.nrows(),'seconds',round(time.time()-start,2),flush=True)
assert left.nrows()==30
Ac0=flint.fmpq_mat(len(tr),9);Ac1=flint.fmpq_mat(len(tr),9)
for j,mode in enumerate(modes(5)):
    er=E(mode,s.Matrix(B))
    for comp in range(3):
        for mm,cv in s.Poly(er[comp],*X).terms():
            if 5<=sum(mm)<=7:
                row=rmap[comp*lay.nr1+lay.rtab[mm]]
                cc=s.Poly(cv,f4)
                assert cc.degree()<=1
                Ac0[row,j]=fq(cc.coeff_monomial(1));Ac1[row,j]=fq(cc.coeff_monomial(f4))
M0=left*Ac0;M1=left*Ac1
print('projected map ranks constant/linear',rref(M0)[1],rref(M1)[1],flush=True)
_,rank0,rows=rref(M0.transpose())
assert rank0==9
N0=s.Matrix([[s.Rational(str(M0[i,j])) for j in range(9)] for i in rows])
N1=s.Matrix([[s.Rational(str(M1[i,j])) for j in range(9)] for i in rows])
poly=s.Poly((N0+f4*N1).det(method='domain-ge'),f4)
print('minor factorization',s.factor(poly.as_expr()),flush=True)
roots=s.polys.polytools.ground_roots(poly)
results=[]
for rt in roots:
    Mt=M0+M1*fq(rt);rk=rref(Mt)[1]
    print('candidate rational root',rt,'full projected rank',rk,flush=True)
    if rk<9:
        kv=null(Mt);vals=[str(kv[i,0]) for i in range(kv.nrows())]
        results.append(dict(root=str(rt),rank=rk,kernel=vals))
with open('swarm/X6/runs/rational_pencil.pkl','wb') as f:pickle.dump(dict(phi=phi,B=B,M0=M0.tolist(),M1=M1.tolist(),results=results),f)
print('RESULTS',results,'seconds',round(time.time()-start,2),flush=True)
# Exact nontransversality certificate, using the original (unsaturated) top image.
left_original=null(Q.transpose()).transpose()
assert left_original.nrows()==36
for item in results:
    rt=s.Rational(item['root']);kv=null(M0+M1*fq(rt));vec=kv[:,0:1] if False else flint.fmpq_mat([[kv[i,0]] for i in range(9)])
    source=(Ac0+Ac1*fq(rt))*vec
    assert not any(v for row in (left*source).tolist() for v in row)
    ordinary=left_original*source
    assert any(v for row in ordinary.tolist() for v in row)
    print('EXACT: leading degree5 witness has saturated obstruction zero, original obstruction NONZERO; dim E cap im O >=1',flush=True)
# Verify the physical equilibrium's total-pressure critical point is nondegenerate.
phys=[trunc(v*(1-2*x+3*x*x-y*y)) for v in Bt] # rho^-1 to degree2 suffices for its Hessian
Ptot=trunc(ps+ps*ps/2+sum(v*v for v in phys)/2,2)
grad=[s.expand(s.diff(Ptot,v)).subs(dict.fromkeys(X,0)) for v in X]
assert grad==[0,0,0]
HH=s.hessian(Ptot,(x,z)).subs(dict.fromkeys(X,0));hd=s.factor(HH.det())
print('physical total-pressure transverse Hessian',HH.tolist(),'determinant',hd,flush=True)
assert hd!=0 and not hd.free_symbols
# Record a small, readable witness rather than printing the full elimination matrices.
import json
with open('swarm/X6/runs/rational_counterexample.json','w') as fh:
    json.dump(dict(f1='1',f2='1/20',f3='0',f4=results[0]['root'],g0='1',g1='1/10',g2='6',g3='18',
        pressure_profile=['1','1'],FFprime_profile=['1','2'],R0='1',F0='2',hessian=[[str(v) for v in HH.row(i)] for i in range(2)],
        hessian_det=str(hd),witness=results[0],rankQ=304,rankSaturatedQ=310),fh,indent=2)
