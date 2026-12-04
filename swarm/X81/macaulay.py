"""Small weighted Macaulay unit certificate over Q. A finite-prime pivot search
chooses one square rational linear solve; the resulting polynomial identity is verified.
"""
from itertools import product
from math import gcd,lcm
from flint import nmod_mat,fmpz_mat,fmpq_mat
from hashlib import sha256

def pivots(mat):
    A,r=mat.rref()
    return [next(j for j in range(A.ncols()) if A[i,j]) for i in range(r)]

def unit(polys,weights,maxdeg,p=40009,start=0):
    ps=[]
    for f in polys:
        if not f:continue
        den=lcm(*(int(c.q) for c in f.coeffs()))
        a={tuple(e):int(c*den) for e,c in f.to_dict().items()}
        content=gcd(*a.values())
        ps.append({e:c//content for e,c in a.items()})
    def weight(m):return sum(a*b for a,b in zip(weights,m))
    degs=[max(map(weight,row)) for row in ps]
    for d in range(max(start,min(degs)),maxdeg+1):
        mult=[m for m in product(*(range(1+d//w) for w in weights)) if weight(m)<=d]
        rows=[{tuple(i+j for i,j in zip(m,e)):c for e,c in f.items()} for f,df in zip(ps,degs)
              for m in mult if weight(m)+df<=d]
        support=sorted({e for r in rows for e in r})
        assert support[0]==tuple(0 for _ in weights)
        target=[1]+[0]*(len(support)-1)
        dense=[[r.get(e,0) for e in support] for r in rows]
        T=nmod_mat([[int(v%p) for v in row] for row in dense]+[target],p)
        ii=pivots(T.transpose())
        print('degree',d,'shape',(len(rows),len(support)),'augmented rank',len(ii),'mod membership',len(rows) not in ii,flush=True)
        if len(rows) in ii:continue
        g=nmod_mat([[v%p for v in dense[i]] for i in ii],p)
        jj=pivots(g)
        A=fmpq_mat([[dense[i][j] for i in ii] for j in jj])
        b=fmpq_mat([[target[j]] for j in jj])
        coeff=A.solve(b,algorithm='dixon')
        M=fmpq_mat([dense[i] for i in ii])
        witness=coeff.transpose()*M
        if witness!=fmpq_mat([target]):
            print('rational identity failed',flush=True);continue
        print('verified identity over Q, nonzero multipliers',sum(bool(v) for v in coeff.entries()),
              'sha256',sha256(str(coeff.entries()).encode()).hexdigest(),flush=True)
        return True
    return False
