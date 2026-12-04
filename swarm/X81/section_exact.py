"""Char-zero rank exclusions at all aspect ratios for two different cuts.

Column operations regular at the chosen prime handle aspect ratios whose
p-adic reduction is zero or infinity. Ordinary polynomial minors handle the
remaining residues. The two cuts need not individually work at every ratio.
"""
import argparse
from math import comb
from random import Random
from flint import fmpq,fmpq_mat,nmod_mat,nmod_poly
from bound_two import polynomials
from section_module import matrix

def take(M,I,J,kind=fmpq_mat,p=None):
    arr=[M[i,j] for i in I for j in J]
    if p is None:return kind(len(I),len(J),arr)
    return kind(len(I),len(J),arr,p)

def piv(M):
    A,r=M.rref()
    return [next(j for j in range(A.ncols()) if A[i,j]) for i in range(r)]

def mod(M,p):
    return nmod_mat(M.nrows(),M.ncols(),[int(v.p)*pow(int(v.q),-1,p)%p for v in M.entries()],p)

def coefficients(mat,nc,point):
    tops=[max(k for f in row.values() for k in f) for row in mat]
    out=[fmpq_mat(len(mat),nc) for _ in range(max(tops)+1)]
    for i,row in enumerate(mat):
        for j,f in row.items():
            for k,v in f.items():
                if point=='infinity':out[tops[i]-k][i,j]=v
                elif point=='zero':out[k][i,j]=v
                else:
                    for h in range(k+1):
                        out[h][i,j]+=v*comb(k,h)*point**(k-h)
    return out

def endpoint(mat,nc,p,point):
    A=coefficients(mat,nc,point)
    Iall=range(len(mat))
    order=0
    for iteration in range(61):
        a=mod(A[0],p)
        J=piv(a)
        print('endpoint',point,'step',iteration,'rank',len(J),
              'of',nc,'total divisions',order,flush=True)
        if len(J)==nc:return
        free=sorted(set(range(nc))-set(J))
        I=piv(a.transpose())
        P=take(A[0],I,J)
        b=take(A[0],I,free)
        X=P.solve(b,algorithm='dixon') if J else fmpq_mat(0,len(free))
        # Without this rational identity dividing a column by the local
        # parameter could introduce a pole at the endpoint.
        assert take(A[0],Iall,J)*X==take(A[0],Iall,free)
        assert all(int(v.q)%p for v in X.entries())
        for k in range(len(A)):
            N=(take(A[k+1],Iall,free)-take(A[k+1],Iall,J)*X
               if k+1<len(A) else fmpq_mat(len(mat),len(free)))
            for i in Iall:
                for jj,j in enumerate(free):A[k][i,j]=N[i,jj]
        order+=len(free)
    raise RuntimeError('endpoint rank unfinished')

def eval_mod(mat,nc,x,p):
    deg=max(k for row in mat for f in row.values() for k in f)
    vals=[pow(x,k,p) for k in range(deg+1)]
    M=nmod_mat(len(mat),nc,p)
    for i,row in enumerate(mat):
        for j,f in row.items(): M[i,j]=sum(vals[k]*int(c) for k,c in f.items())%p
    return M

def interpolate(values,p):
    # P(x)=sum Δ^j P(0)*binomial(x,j) at consecutive nodes.
    out=nmod_poly([],p)
    factor=nmod_poly([1],p)
    ds=list(values)
    for j in range(len(values)):
        out+=factor*ds[0]
        ds=[(b-a)%p for a,b in zip(ds,ds[1:])]
        factor*=nmod_poly([-j,1],p)*pow(j+1,-1,p)
    return out

def minors(mat,nc,p,cut):
    # Several row subsets, each independent at the test ratio.
    rng=Random(1369+cut)
    M=eval_mod(mat,nc,2,p)
    sets=[]
    for _ in range(4):
        perm=list(range(len(mat)));rng.shuffle(perm)
        a=take(M,perm,range(nc),nmod_mat,p)
        I=[perm[i] for i in piv(a.transpose())]
        assert len(I)==nc
        sets.append(I)
    degs=[sum(max(k for f in mat[i].values() for k in f) for i in I) for I in sets]
    print('cut',cut,'square size',nc,'universal degree bounds',degs,flush=True)
    values=[[] for _ in sets]
    for x in range(max(degs)+1):
        M=eval_mod(mat,nc,x,p)
        for i,I in enumerate(sets):
            if x<=degs[i]:
                values[i].append(int(take(M,I,range(nc),nmod_mat,p).det()))
    det=[interpolate(y,p) for y in values]
    for x in (1142,2003):
        M=eval_mod(mat,nc,x,p)
        for f,I in zip(det,sets):
            assert f(x)==take(M,I,range(nc),nmod_mat,p).det()
    result=det[0]
    for d in det[1:]:result=result.gcd(d)
    print('minor degrees',[f.degree() for f in det],'gcd factors',result.factor(),flush=True)
    return result

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--degree',type=int,default=13)
    ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--part',choices=['both','endpoints','finite'],default='both')
    ap.add_argument('--endpoint',choices=['both','zero','infinity','special'],default='both')
    a=ap.parse_args()
    if a.part in ('both','endpoints'):
        _,rows=polynomials(0,3)
        cs,mat=matrix(rows,a.degree)
        for q in (['zero','infinity'] if a.endpoint=='both' else
                  [fmpq(7,96)] if a.endpoint=='special' else [a.endpoint]):
            endpoint(mat,len(cs),a.prime,q)
    if a.part in ('both','finite'):
        results=[]
        for cut in (3,4):
            _,rows=polynomials(a.prime,cut)
            cs,mat=matrix(rows,a.degree)
            results.append(minors(mat,len(cs),a.prime,cut))
        g=results[0].gcd(results[1])
        print('combined minor gcd',g.factor(),flush=True)
        assert all(f==nmod_poly([0,1],a.prime) for f,_ in g.factor()[1])
    print('PASS')
