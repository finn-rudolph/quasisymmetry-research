# Last updated 2026-11-21 14:48 by X39 (Codex)
"""First-order continuation of combined high fibres through a=0, exact Q.
Run via swarm/sw run X39. This is a transverse two-jet deformation, not a
physical line trajectory and not a stage9 solution. No CF assumption.
"""
from pathlib import Path
from fractions import Fraction as Q
from flint import fmpq_mat as Mat, fmpq
from datetime import datetime
ns={'__name__':'independent_definitions'}
src=Path('swarm/X39/independent_admissible.py').read_text()
exec(compile(src.split('constant=(Z,')[0], 'independent_definitions','exec'),ns)
E=type('Sparse',(),ns)

def log(*a):print(datetime.now().strftime('%Y-%m-%d %H:%M:%S'),*a,flush=True)
def matrix(cols,keys):return Mat(len(keys),len(cols),[fmpq(str(c.get(k,0))) for k in keys for c in cols])
def null(M):
    R,r=M.rref(); n=M.ncols()
    piv=[next(j for j in range(n) if R[i,j]) for i in range(r)]
    free=[j for j in range(n) if j not in piv]
    out=Mat(n,len(free))
    for k,f in enumerate(free):
        out[f,k]=1
        for i,p in enumerate(piv):out[p,k]=-R[i,f]
    return out
def join(A,B):
    assert A.nrows()==B.nrows()
    return Mat(A.nrows(),A.ncols()+B.ncols(),
               [M[i,j] for i in range(A.nrows()) for M in (A,B) for j in range(M.ncols())])
def sub(M,rows,cols):return Mat(len(rows),len(cols),[M[i,j] for i in rows for j in cols])

for h,g,s in [(2,3,5),(2,12,-1),(4,3,-5),(2,3,0),(2,3,2)]:
    h,g,s=map(Q,(h,g,s)); X,Y,Z,one=E.X,E.Y,E.Z,E.ONE
    constant=(Z,[{},{},one]); zero=({},[{},{},{}])
    bg=(E.add(Z,E.scale(h,E.mul(X,Y)),E.mul(X,Z)),
        [E.add(E.scale(h-g/2,Y),Z),E.scale(2*s-h+g/2,X),E.add(one,E.scale(-1,X))])
    for n in [3,4]:bg=E.solve(constant,bg,[n],nonlin=True,seed_free=True)
    dbg=({},[E.scale(h,Z),one,E.scale(-h,X)])
    dbg=E.solve(bg,dbg,[3,4])
    assert not E.rows(E.linear(bg,dbg),range(1,5))
    chi,u=bg; B=E.grad(chi); F=E.dot(B,B)
    b=E.grad(dbg[0]); ub=dbg[1]; dF=E.scale(2,E.dot(B,b))
    def phi(direction,dg,derivative=False):
        f,w=direction; df=E.grad(f)
        if derivative:
            raw=E.add(E.dot(w,E.grad(dF)),E.dot(ub,E.grad(E.scale(2,E.dot(B,df)))),
                      E.dot(u,E.grad(E.scale(2,E.dot(b,df)))))
        else:
            raw=E.add(E.dot(w,E.grad(F)),E.dot(u,E.grad(E.scale(2,E.dot(B,df)))))
        return {m:c for m,c in E.lap(raw).items() if sum(m)==dg}
    log('BACKGROUND h,g,s',h,g,s,'valid tangent through4')
    for L in [9,10,11]:
        levels=list(range(L-3,L)); unks=E.unknowns(levels); units=[E.unit(unk) for unk in unks]
        raw=[E.rows(E.linear(bg,v),levels) for v in units]
        raw1=[E.rows([E.add(p,E.scale(-1,q)) for p,q in zip(E.linear(dbg,v),E.linear(zero,v))],levels) for v in units]
        keys=sorted(set().union(*(set(c) for c in raw+raw1)))
        B0,B1=matrix(raw,keys),matrix(raw1,keys); K0=null(B0); r0=B0.rank()
        Aaug=join(B0,B1*K0); Raug,ra=Aaug.rref()
        n=len(unks); q=K0.ncols()
        C=sub(Raug,list(range(r0,ra)),list(range(n,n+q))); H=null(C)
        Kflat=K0*H
        dK=Mat(n,H.ncols())
        rhs=sub(Raug,list(range(r0)),list(range(n,n+q)))*H
        for i in range(r0):
            piv=next(j for j in range(n) if Raug[i,j])
            for j in range(H.ncols()):dK[piv,j]=-rhs[i,j]
        assert B0*dK+B1*Kflat==Mat(B0.nrows(),H.ncols())
        mon=[m for m in E.mons(L-4) if (m[1]+m[2])%2==1]
        P0=matrix([phi(v,L-4) for v in units],mon)
        P1=matrix([phi(v,L-4,True) for v in units],mon)
        I0=P0*K0; If=P0*Kflat; dI=P1*Kflat+P0*dK
        rankI=I0.rank(); rankIf=If.rank()
        rel=null(If); gauge=dI*rel
        log('L',L,'domain',n,'rankB',r0,'ker',q,'firstloss',ra-r0,'first-flat dim',H.ncols(),
            'rankI',rankI,'flat image rank',rankIf,'union',join(I0,If).rank(),
            'motion rank modI',join(I0,dI).rank()-rankI,
            'kernel ambiguity modI',join(I0,gauge).rank()-rankI,
            'combined rank',r0+rankI)
log('DONE')
