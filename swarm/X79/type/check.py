"""Exact Cartesian prolongation check using independently assembled monomial rows.

For arbitrary quadratic slopes t, restrict V_(m+2) to jets starting in degree m,
then project to their degree-m part by taking a difference of ranks. Full-degree
maps are sparse over the integers, checked in two finite characteristics. At m=4
also check over Q with FLINT. Include the transverse shear and Gamma controls.
"""
from collections import defaultdict
import json
from flint import fmpz_mat, nmod_mat

def mons(m,n):
    return [(i,j,k-i-j) for k in range(m,n+1)
            for i in range(k+1) for j in range(k-i+1)]

def make(m,depth,params):
    n=m+depth
    cols=mons(m,n)
    dst=mons(m-1,n-1)
    ix={a:j for j,a in enumerate(dst)}
    # Direction (t1,t2,1), with longitudinal coordinate last.
    t1,t2=params
    director=[t1,t2,{(0,0,0):1}]
    a=[[0]*(3*len(cols)) for _ in range(4*len(dst))]
    for b in range(3):
        for j,coeff in enumerate(cols):
            for i in range(3):
                f=coeff[i]
                if not f:continue
                exp=list(coeff)
                exp[i]-=1
                def add(k, factor):
                    for e,v in factor.items():
                        k0=ix.get(tuple(c+d for c,d in zip(exp,e)))
                        if k0 is not None:
                            a[k*len(dst)+k0][b*len(cols)+j]+=f*v
                if b==i:add(3,director[2])    # divergence
                add(b,director[i])            # (Dv)B
                add(i,director[b])            # (Dv)^T B
    return a,3*len(cols)

def run():
    # Each case has k=(1,0). Common terms that are irrelevant to the two
    # scalar guards are deliberately nonzero.
    for name, M, c2 in [('ordinary',(1,2,3,4),0),
                        ('shear_free',(1,2,-2,1),1),
                        ('gamma_zero',(1,2,4,3),-3)]:
        p,q,r,u=M
        data=[{(0,0,1):1,(1,0,0):p,(0,1,0):q,(1,1,0):-1,
               (1,0,1):3,(0,0,2):2},
              {(1,0,0):r,(0,1,0):u,(2,0,0):1,(0,1,1):-2,
               (0,0,2):c2}]
        for m in (2,3,4,5,6):
            for prime in (40009,40031):
                def nullity(k,d):
                    if d<0:return 0
                    a,n=make(k,d,data)
                    return n-nmod_mat(a,prime).rank()
                dim=[nullity(m,d)-nullity(m+1,d-1) for d in range(3)]
                assert dim[:2]==[m+4,5]
                if name=='ordinary':
                    assert dim[2]<={2:4,3:2}.get(m,0)
                if m==4 and prime==40009:
                    ra,n=make(4,2,data)
                    rb,nb=make(5,1,data)
                    assert n-fmpz_mat(ra).rank()-nb+fmpz_mat(rb).rank()==dim[2]
                print(json.dumps(dict(case=name,m=m,prime=prime,dimensions=dim)),flush=True)
    print('PASS',flush=True)

if __name__=='__main__':run()
