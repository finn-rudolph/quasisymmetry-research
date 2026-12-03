"""Finite-degree Q[G] velocity syzygies by exact integer linear algebra."""
import argparse
from collections import defaultdict
from itertools import combinations
from math import lcm
from flint import fmpz_mat,nmod_mpoly_ctx
from sympy import sqrt_mod

from proj6_syzygies import boundary,affine_velocity_basis,DEG,NAMES
from proj6 import polynomials,run_check,hilbert_polynomial
from qslib import singular


def monomials(d):
    for cuts in combinations(range(d+3),3):
        x,y,z=cuts
        yield (x,y-x-1,z-y-1,d+2-z)


def relations(P,degree,max_g,prime):
    """Return homogeneous leading G=0 vectors generating known liftable relations."""
    names=list(P)
    cols=[]
    for k,(name,j) in enumerate(names):
        n=degree-DEG[NAMES.index(name)]-j
        if n<0:continue
        for mon in monomials(n):
            for gg in range(max_g+1):cols.append((k,(*mon,gg)))
    if not cols:return []
    tab=defaultdict(dict)
    for j,(k,m) in enumerate(cols):
        for ex,co in P[names[k]].terms():
            e=tuple(x+y for x,y in zip(m,ex))
            tab[e][j]=co
    M=fmpz_mat(len(tab),len(cols))
    for i,line in enumerate(tab.values()):
        den=lcm(*(int(z.q) for z in line.values()))
        for j,co in line.items(): M[i,j]=int(co.p)*(den//int(co.q))
    K,dim=M.nullspace()
    assert (M*K).is_zero()
    print('total degree',degree,'G cap',max_g,'integer matrix',M.nrows(),M.ncols(),'kernel',dim,flush=True)
    result=[]
    for j in range(dim):
        alpha=defaultdict(dict)
        for i,(k,m) in enumerate(cols):
            if m[-1]==0:
                co=int(K[i,j])%prime
                if co:alpha[k][m[:4]]=co
        if alpha:result.append(alpha)
    return result


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--prime',type=int,default=65537)
    ap.add_argument('--order',type=int,default=2)
    ap.add_argument('--maxdeg',type=int,default=8)
    ap.add_argument('--gcap',type=int,default=1)
    n=ap.parse_args()
    p=n.prime; im=int(sqrt_mod(-1,p))
    P=boundary(n.order)
    ro,fr=polynomials(p,n.order,(1,3,5),level=5)
    R,F=affine_velocity_basis(fr,ro,im,p)
    U=[]
    for k,f in P.items():
        initial=R.from_dict({(*m[:4],0):int(co.p)*pow(int(co.q),-1,p) %p for m,co in f.terms() if m[4]==0})
        full=F[k]
        at0=R.from_dict({m:int(co) for m,co in full.terms() if m[-1]==0})
        m,coef=next(iter(initial.terms()))
        ratio=int(at0.to_dict()[m])*pow(int(coef),-1,p)%p
        # Row units and Taylor factorials are common to the full row and its leading form.
        assert ratio and initial*ratio==at0,k
        U.append(full*pow(ratio,-1,p))
    new=list(F.values())
    for d in range(4,n.maxdeg+1):
        added=0
        for rel in relations(P,d,n.gcap,p):
            v=R.constant(0)
            for k,terms in rel.items():
                coeff=R.from_dict({(*m,0):c for m,c in terms.items()})
                v+=coeff*U[k]
            if v:
                assert all(m[-1]>0 for m,c in v.terms())
                new.append(R.from_dict({(*m[:-1],m[-1]-1):int(c) for m,c in v.terms()}))
                added+=1
        if not added:continue
        src=singular.ring(p,R.names())+'\n'+singular.ideal(new,variables=R.names(),char=p)+'\n'
        src+='ideal G=std(I); ideal B=I,h; ideal GB=std(B);\n'
        for k,expr in [('dim','dim(G)'),('hilb','hilb(G,2)'),('bdim','dim(GB)'),('bhilb','hilb(GB,2)')]:
            src+=singular.emit(k,expr)+'\n'
        res=run_check(src)
        def hp(dim,co):
            return hilbert_polynomial(co) if dim=='2' else sum(map(int,co.split(','))) if dim=='1' else 0
        print('corrections at degree',d,'added',added,
              'whole',hp(res['dim'],res['hilb']),'boundary',hp(res['bdim'],res['bhilb']),flush=True)

if __name__=='__main__':main()
