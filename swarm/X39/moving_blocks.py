# Last updated 2026-11-21 14:39 by X39 (Codex)
"""Exact point ranks of combined high-jet fibres across a=0.
Run: swarm/sw run X39 swarm/X39/moving_blocks.py.
Uses X39's independent sparse PDE definitions, no canonical column assumptions.
Backgrounds solve through4 only; ranks concern the affine high-level block.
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

for av,h,g,s in [(0,2,3,5),(Q(1,10),2,3,5),(1,2,3,5),(-1,2,3,5),(0,2,12,-1),(Q(1,10),2,12,-1),(0,4,3,-5),(Q(1,10),4,3,-5),(0,2,3,0),(Q(1,10),2,3,0)]:
    a,h,g,s=map(Q,(av,h,g,s))
    X,Y,Z,one=E.X,E.Y,E.Z,E.ONE
    constant=(Z,[{},E.scale(a,one),one])
    bg=(E.add(Z,E.scale(h,E.mul(X,Y)),E.mul(X,Z)),
        [E.add(E.scale(h-g/2,Y),E.scale(1+a*h,Z)),
         E.add(E.scale(a,one),E.scale(2*s-h+g/2,X)),
         E.add(one,E.scale(-1-a*h,X))])
    for n in [3,4]:bg=E.solve(constant,bg,[n],nonlin=True,seed_free=True)
    assert not E.rows(E.nonlinear(bg),range(1,5))
    chi,u=bg; B=E.grad(chi); F=E.dot(B,B)
    def phi(direction,dg):
        f,w=direction
        raw=E.add(E.dot(w,E.grad(F)),E.dot(u,E.grad(E.scale(2,E.dot(B,E.grad(f))))))
        return {m:c for m,c in E.lap(raw).items() if sum(m)==dg}
    log('BACKGROUND a,h,g,s',a,h,g,s)
    for L in [9,10,11]:
        levels=list(range(L-3,L)); unks=E.unknowns(levels)
        raw=[E.rows(E.linear(bg,E.unit(unk)),levels) for unk in unks]
        keys=sorted(set().union(*(set(c) for c in raw)))
        M=matrix(raw,keys); K=null(M)
        pcols=[phi(E.unit(unk),L-4) for unk in unks]
        mon=[m for m in E.mons(L-4) if (m[1]+m[2])%2==1]
        P=matrix(pcols,mon); A=P*K
        zrows=[i for i,m in enumerate(mon) if m[2]>0]
        Az=Mat(len(zrows),A.ncols(),[A[i,j] for i in zrows for j in range(A.ncols())])
        log('L',L,'free-high',K.ncols(),'full rows',len(mon),'image rank',A.rank(),'coker',len(mon)-A.rank(),
            'zrows',len(zrows),'zrank',Az.rank())
log('DONE')
