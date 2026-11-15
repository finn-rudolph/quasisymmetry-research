"""M11's exact GS critical/shear data, accelerated exact ranks; X6 saturation proof supplies all-curves containment.
All imports read-only. The source module prints exact ranks/defects; we add augmented-rank and file checks.
"""
import sys,os,runpy,time
import numpy as np
sys.path.insert(0,'swarm/M8')
import zj
import flint
P=zj.P

def fm(A):
    return flint.nmod_mat(A.shape[0],A.shape[1],[int(x)%P for x in A.flat],P)
def rank(A): return fm(A).rank()
def rref(A):
    F,rk=fm(A).rref(); R=np.array(F.tolist(),dtype=np.int64).reshape(A.shape)
    piv=[int(np.flatnonzero(R[j])[0]) for j in range(rk)]
    return rk,piv,R
# Keep M8's kernel basis convention, but accelerate its underlying rref.
zj.rank=rank;zj.rref=rref
seed=sys.argv[1] if len(sys.argv)>1 else '21'
sys.argv=['swarm/M11/zgp0.py',seed,'1','4','full']
t0=time.time(); ob=runpy.run_path('swarm/M11/zgp0.py',run_name='__main__')
A=ob['Afull'];Q=ob['Qc'];D=ob['Dsp'];O=ob['Oc'];rq=ob['rQ'];U=ob['U'];topr=ob['topr'];topc=ob['topc']
rd=rank(D); ro=rank(O)
assert rd=={'crit':6,'sigma':2}[os.environ.get('MODE','crit')]
assert rank(np.hstack([D,O]))==rd+ro
# Choose independent defect columns and lift from coker coordinates to full row coordinates.
_,pivs,_=rref(D)
D=D[:,pivs]
E=np.zeros((A.shape[0],D.shape[1]),dtype=np.int64)
E[topr]=U[:,rq:].dot(D)%P
aug=np.hstack([A,E])
ra=rank(aug)
assert ra==472,(ra,rank(A),rd)
# Six universal Killing columns + the 310-dimensional saturated top image imply
# an upper bound 162+310=472 on this augmented image. Its 472-minor certifies injectivity
# of all lower terms modulo Killing at this exact stratum point.
print('CERT prime',P,'mode',os.environ.get('MODE','crit'),'seed',seed,
      'rankA',rank(A),'rankQ',rq,'E',rd,'O',ro,'augmented rank',ra,'seconds',time.time()-t0,flush=True)
# Record rational-family input parameters as residue representatives; the two defining
# equations are to be solved over Q (not by treating solved residues as exact rational roots).
import json
with open(f'swarm/X6/runs/cert_{os.environ.get("MODE","crit")}_{P}_{seed}.json','w') as f:
    json.dump(dict(prime=P,seed=seed,mode=os.environ.get('MODE','crit'),parameters=ob['par'],rankA=rank(A),rankQ=rq,E=rd,O=ro,augmented_rank=ra),f,indent=2)
# Non-degeneracy of the frame-invariant denominators used in the symbolic saturation.
sys.path.insert(0,'swarm/M11')
from theta import jets_from_arrays
from zj import S3
from seeds import local_vars,poly2
B0,D1,D2=jets_from_arrays([bb.a for bb in ob['Bc']],P)
beta=int(B0.dot(B0))%P;assert beta
Pr=(np.eye(3,dtype=object)-np.outer(B0,B0)*pow(beta,P-2,P))%P
Tn=(Pr.dot((D1+D1.T)*pow(2,P-2,P)).dot(Pr))%P
Tn=(Tn-int(np.trace(Tn))*pow(2,P-2,P)*Pr)%P
sn=int(np.trace(Tn.dot(Tn)))%P
ac=Pr.dot(D1.dot(B0))%P;an=int(ac.dot(ac))%P
mode=os.environ.get('MODE','crit')
assert (mode=='crit' and sn!=0 and not any(ac)) or (mode=='sigma' and an!=0 and not any(Tn.flat))
print('denominators: beta',beta,'shear norm',sn,'curvature numerator norm',an,flush=True)
if mode=='crit':
    # Total-pressure Hessian in the physical (R,Z) orbit coordinates.
    n=ob['Bc'][0].n; X,Y,U1,U2=local_vars(n,ob['R0'],ob['Z0'])
    rho=U1+ob['R0']*ob['R0']%P
    phys=[bb*rho.inv() for bb in ob['Bc']]
    phi=ob['gs_phi'](n+2,ob['R0'],ob['fco'],ob['gco'],ob['pco'],ob['qco'])
    psi=poly2(phi.a,U1,U2,n)
    pres=S3.const(0,n)
    for j,co in reversed(list(enumerate(ob['pco']))):pres=pres*psi+int(co)*pow(j+1,P-2,P)%P
    pres=pres*psi
    total=pres+sum((bb*bb for bb in phys),S3.const(0,n))*pow(2,P-2,P)
    assert all(int(total.d(j).a[0,0,0])%P==0 for j in range(3))
    h00=int(total.d(0).d(0).a[0,0,0]);h01=int(total.d(0).d(2).a[0,0,0]);h11=int(total.d(2).d(2).a[0,0,0])
    det=(h00*h11-h01*h01)%P
    print('total-pressure transverse Hessian determinant',det,flush=True)
    assert det!=0
