"""Nonzero characteristic-zero norm witnesses on monic number-field quotients."""
from flint import nmod_poly
from level4 import read_basis,unipoly
from nf_poly import Field
import sympy as sp


def residue(v,a,p):
    def rat(x):return (int(x.p)*pow(int(x.q),-1,p))%p
    z=0
    for t in reversed(list(v)):z=(a*z+rat(t))%p
    return z


def exact_witness(K,P,others):
    # For monic P integral at this prime, res(P,Q) is the determinant
    # of multiplication by Q in K[h]/P. A nonzero reduction proves its
    # nonvanishing in K without reconstructing the large rational value.
    P=K.monic(P)
    if len(P)<=1:return True
    for prime in (65521,65497,65519,65479,65449,65393,65381,65371,65357):
        try:
            q=nmod_poly([residue(type(K.one)([v]),0,prime) for v in K.mod],prime)
            for f,e in q.factor()[1]:
                if f.degree()!=1:continue
                a=(-int(f[0])*pow(int(f[1]),-1,prime))%prime
                def image(row):return nmod_poly([residue(v,a,prime) for v in row],prime)
                A=image(P);assert A.degree()==len(P)-1 and int(A.leading_coefficient())==1
                ys=[image(row) for row in others]
                for j in range(12):
                    B=sum((y*pow(j,i,prime) for i,y in enumerate(ys)),nmod_poly([],prime))
                    det=int(A.resultant(B))
                    if det:
                        print("exact norm nonzero: prime",prime,"rate image",a,"monic h degree",len(P)-1,
                              "combination",j,"determinant residue",det,flush=True)
                        return True
        except (ValueError,ZeroDivisionError):continue
    return False


def generic_witness(K,P,others,guard,source):
    u,h=sp.symbols("u h")
    basis=read_basis(source)
    q=next(f for f in basis if f.free_symbols=={u})
    q=unipoly(u,q)
    if q%K.mod:return False
    H=next(f for f in basis if f.free_symbols<={h,u} and h in f.free_symbols)
    assert sp.degree(H,h)==1
    v=sp.cancel(-H.subs(h,0)/H.diff(h))
    hn,hd=sp.fraction(v)
    h0=(unipoly(u,hn)*K.inv(unipoly(u,hd)))%K.mod
    # Verify that u is the first rate itself in this representation.
    r=sp.Symbol("r");R=next(f for f in basis if f.free_symbols<={r,u} and r in f.free_symbols)
    assert not (unipoly(u,R.subs(r,u))%K.mod)
    bad=[-h0,K.one]
    assert not K.divmod(guard,bad)[1]
    n=0
    while len(P)>1:
        Q,rem=K.divmod(P,bad)
        if rem:break
        P=Q;n+=1
    print("r degree",K.mod.degree(),"exact forbidden linear root removed with multiplicity",n,flush=True)
    return exact_witness(K,P,others)
