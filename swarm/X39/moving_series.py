# Last updated 2026-11-21 14:49 by X39 (Codex)
"""Exact transverse formal-family tests for high-block flat limits.
Only low-four-jet compatibility is imposed. Run through swarm/sw run X39.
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
    R,r=M.rref();n=M.ncols();piv=[next(j for j in range(n) if R[i,j]) for i in range(r)]
    free=[j for j in range(n) if j not in piv];out=Mat(n,len(free))
    for k,f in enumerate(free):
        out[f,k]=1
        for i,p in enumerate(piv):out[p,k]=-R[i,f]
    return out
def join(A,B):
    assert A.nrows()==B.nrows()
    return Mat(A.nrows(),A.ncols()+B.ncols(),[M[i,j] for i in range(A.nrows()) for M in (A,B) for j in range(M.ncols())])
def sub(M,rows,cols):return Mat(len(rows),len(cols),[M[i,j] for i in rows for j in cols])
def colbasis(M):
    R,r=M.rref();piv=[next(j for j in range(M.ncols()) if R[i,j]) for i in range(r)]
    return piv
def complete_rhs(bg,initial,extra):
    levels=[3,4];unks=E.unknowns(levels)
    rhs=E.rows([E.add(p,q) for p,q in zip(E.linear(bg,initial),extra)],levels)
    cols=[E.rows(E.linear(bg,E.unit(u)),levels) for u in unks]
    keys=sorted(set(rhs).union(*(set(c) for c in cols)))
    R,r=join(matrix(cols,keys),matrix([{k:-c for k,c in rhs.items()}],keys)).rref()
    xs=[Q(0)]*len(unks)
    for i in range(r):
        piv=next(j for j in range(len(unks)+1) if R[i,j]);assert piv<len(unks)
        xs[piv]=Q(str(R[i,len(unks)]))
    out=E.plus(initial,E.assemble(unks,xs))
    assert not E.rows([E.add(p,q) for p,q in zip(E.linear(bg,out),extra)],range(1,5))
    return out

ORDER=4
for h,g,s in [(2,3,5),(4,3,-5),(2,3,0)]:
    h,g,s=map(Q,(h,g,s));X,Y,Z,one=E.X,E.Y,E.Z,E.ONE
    constant=(Z,[{},{},one]);zero=({},[{},{},{}])
    bg=(E.add(Z,E.scale(h,E.mul(X,Y)),E.mul(X,Z)),
        [E.add(E.scale(h-g/2,Y),Z),E.scale(2*s-h+g/2,X),E.add(one,E.scale(-1,X))])
    for n in [3,4]:bg=E.solve(constant,bg,[n],nonlin=True,seed_free=True)
    bgs=[bg]
    for k in range(1,ORDER+1):
        initial=({},[E.scale(h,Z),one,E.scale(-h,X)]) if k==1 else zero
        extra=[{} for _ in range(6)]
        for j in range(1,k):
            p,q=E.linear(bgs[j],bgs[k-j]),E.linear(zero,bgs[k-j])
            extra=[E.add(v,E.scale(Q(1,2),E.add(a,E.scale(-1,b)))) for v,a,b in zip(extra,p,q)]
        bgs.append(complete_rhs(bg,initial,extra))
    log('BACKGROUND h,g,s',h,g,s,'formal a order',ORDER,'solves through4')
    Bs=[E.grad(bg[0]) for bg in bgs];us=[bg[1] for bg in bgs]
    Fs=[E.add(*(E.dot(Bs[j],Bs[i-j]) for j in range(i+1))) for i in range(ORDER+1)]
    def phi(v,dg,i):
        f,w=v;df=E.grad(f)
        raw=E.add(E.dot(w,E.grad(Fs[i])),*(E.dot(us[j],E.grad(E.scale(2,E.dot(Bs[i-j],df)))) for j in range(i+1)))
        return {m:c for m,c in E.lap(raw).items() if sum(m)==dg}
    for L in [9,10]:
        levels=list(range(L-3,L));unks=E.unknowns(levels);units=[E.unit(u) for u in unks];n=len(unks)
        raws=[]
        for i in range(ORDER+1):
            cols=[]
            for v in units:
                p=E.linear(bgs[i],v)
                if i:p=[E.add(a,E.scale(-1,b)) for a,b in zip(p,E.linear(zero,v))]
                cols.append(E.rows(p,levels))
            raws.append(cols)
        keys=sorted(set().union(*(set(c) for raw in raws for c in raw)))
        BB=[matrix(cols,keys) for cols in raws];K0=null(BB[0]);r0=BB[0].rank();q=K0.ncols()
        mon=[m for m in E.mons(L-4) if (m[1]+m[2])%2==1]
        PP=[matrix([phi(v,L-4,i) for v in units],mon) for i in range(ORDER+1)]
        I0=PP[0]*K0;rankI=I0.rank();KK=[K0]
        for k in range(1,ORDER+1):
            rhs=sum((BB[i]*KK[k-i] for i in range(1,k+1)),Mat(BB[0].nrows(),KK[0].ncols()))
            R,rr=join(BB[0],rhs).rref();old=KK[0].ncols()
            H=null(sub(R,list(range(r0,rr)),list(range(n,n+old))))
            new=Mat(n,H.ncols());top=sub(R,list(range(r0)),list(range(n,n+old)))*H
            for i in range(r0):
                piv=next(j for j in range(n) if R[i,j])
                for j in range(H.ncols()):new[piv,j]=-top[i,j]
            KK=[join(M*H,Mat(n,q)) for M in KK]+[join(new,K0)]
            for t in range(k+1):
                assert sum((BB[i]*KK[t-i] for i in range(t+1)),Mat(BB[0].nrows(),KK[0].ncols()))==Mat(BB[0].nrows(),KK[0].ncols())
            If=PP[0]*KK[0]
            dI=PP[0]*KK[1]+PP[1]*KK[0]
            gauge=dI*null(If)
            log('L',L,'order',k,'formal dims',KK[0].ncols(),'base ker',KK[0].rank(),
                'base image',If.rank(),'original image',rankI,'first-motion ambiguity',join(I0,gauge).rank()-rankI)
        # Choose a basis of the extendible crossing kernel, with its formal lifts.
        piv=colbasis(KK[0]);J=[sub(M,list(range(n)),piv) for M in KK]
        AA=[sum((PP[i]*J[k-i] for i in range(k+1)),Mat(len(mon),len(piv))) for k in range(ORDER+1)]
        # Formal column elimination: expose leading image coefficients by dividing a.
        # Truncation is tracked per column. This records a candidate saturated limit,
        # not an assertion that finite-order kernel lifts extend indefinitely.
        cols=[[ [A[i,j] for i in range(len(mon))] for A in AA] for j in range(len(piv))]
        basis=[]; valuations=[]
        def valuation(jet):return next((k for k,v in enumerate(jet) if any(v)),ORDER+1)
        while cols:
            idx=min(range(len(cols)),key=lambda j:valuation(cols[j]));nu=valuation(cols[idx])
            if nu>ORDER:break
            jet=cols.pop(idx)[nu:];row=next(i for i,c in enumerate(jet[0]) if c)
            # Divide by the entire pivot series, not just its constant term.
            inv=[1/jet[0][row]]
            for k in range(1,len(jet)):
                inv.append(-sum(jet[i][row]*inv[k-i] for i in range(1,k+1))/jet[0][row])
            unit=[[sum(inv[j]*jet[k-j][i] for j in range(k+1)) for i in range(len(mon))] for k in range(len(jet))]
            assert unit[0][row]==1 and all(not v[row] for v in unit[1:])
            basis.append((row,unit));valuations.append(nu)
            for cidx,col in enumerate(cols):
                assert valuation(col)>=nu
                coeff=[v[row] for v in col]
                cols[cidx]=[[col[k][i]-sum(coeff[j]*unit[k-j][i] for j in range(k+1) if k-j<len(unit))
                             for i in range(len(mon))] for k in range(ORDER+1)]
                assert all(not v[row] for v in cols[cidx])
        limit=Mat(len(mon),len(basis),[jet[0][i] for i in range(len(mon)) for _,jet in basis])
        log('L',L,'candidate saturated image rank',limit.rank(),'union with crossing',join(I0,limit).rank(),
            'valuations',valuations,'finite-order only')
log('DONE')
