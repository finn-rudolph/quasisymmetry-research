"""Independent exact-rational vacuum equation assembly from X3's factorial formula."""
import sys
from fractions import Fraction
from math import comb,factorial
sys.path.insert(0,'swarm/M16')
from vj import Stage

def assemble(L):
    S=Stage(L); R=S.R; rows={r:i for i,r in enumerate(S.rows)}
    terms={}; linear=[]
    def term(row,c,u,v):
        if v:
            key=(row,c,u);terms[key]=terms.get(key,Fraction(0))+v
    for comp in range(3):
        for uc in S.u_cols[comp]:
            m=R.mons[S.cols[uc][3]]
            if m[comp]:
                n=list(m);n[comp]-=1
                row=rows.get(('div',sum(m)+1,0,R.idx[tuple(n)]))
                if row is not None:linear.append((row,uc,m[comp]))
    free=R.harmonic_basis()[2]
    for cc in S.chi_cols:
        a,b,c=free[S.cols[cc][2]]
        assert c in (0,1)
        polys=[]
        for i in range(a//2+1):
            for j in range(b//2+1):
                k=i+j
                h=Fraction((-1)**k*comb(k,i)*factorial(a)*factorial(b)*factorial(c),
                           factorial(a-2*i)*factorial(b-2*j)*factorial(c+2*k))
                polys.append(((a-2*i,b-2*j,c+2*k),h))
        for m,h in polys:
            for comp in range(3):
                if not m[comp]:continue
                bm=list(m);bm[comp]-=1;bv=h*m[comp]
                for uc in S.u_cols[comp]:
                    um=R.mons[S.cols[uc][3]];dm=tuple(bm[j]+um[j] for j in range(3));lev=sum(dm)+1
                    if lev<=L:term(rows[('dot',lev,0,R.idx[dm])],cc,uc,bv)
                for adv in range(3):
                    if bm[adv]:
                        hm=bm.copy();hm[adv]-=1
                        for uc in S.u_cols[adv]:
                            um=R.mons[S.cols[uc][3]];dm=tuple(hm[j]+um[j] for j in range(3));lev=sum(dm)+2
                            if lev<=L:term(rows[('br',lev,comp,R.idx[dm])],cc,uc,bv*bm[adv])
                for target in range(3):
                    for uc in S.u_cols[target]:
                        um=list(R.mons[S.cols[uc][3]])
                        if not um[comp]:continue
                        uv=um[comp];um[comp]-=1
                        dm=tuple(bm[j]+um[j] for j in range(3));lev=sum(dm)+2
                        if lev<=L:term(rows[('br',lev,target,R.idx[dm])],cc,uc,-bv*uv)
    return S,terms,linear
