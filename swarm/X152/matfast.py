"""Univariate projection using normed coefficient determinants."""
from elimh import *
from flint import fmpz, fmpz_poly, fmpz_mat, fmpq_poly
from math import factorial
import random


def columns(a,v,N):
    deg=int(v.degrees()[a.idx['W']])
    if deg>=N:return []
    assert all(d<=0 or s in ['W','D','g'] for s,d in zip(a.names,v.degrees()))
    mat=[]
    pol=[v,a.red(v*a.g0)]
    m=fmpz(1)
    tab={}
    for i,p in enumerate(pol):
        for z,y in p.to_dict().items():
            j,q,d=[int(z[a.idx[t]]) for t in ('g','W','D')]
            tab[i,j,q,d]=y
            m=m.lcm(y.q)
    for i in range(2):
        for j in range(2):
            row=[]
            for q in range(deg+1):
                z=fmpz_poly([int(tab.get((i,j,q,d),0)*m) for d in range(1+max(int(p.degrees()[a.idx['D']]) for p in pol))])
                row.append(z)
            mat.append(row)
    z=fmpz_poly([])
    p,q,r,s=mat
    out=[]
    for j in range(N-deg):
        pad=lambda row:[z]*j+row+[z]*(N-deg-j-1)
        out.append([pad(p)+pad(q),pad(r)+pad(s)])
    return out


def interpolate(vals):
    d=len(vals)-1
    v=vals[:]
    f=fmpz_poly([])
    b=fmpz_poly([1])
    for i in range(d+1):
        assert v[0]%factorial(i)==0
        f+=b*(v[0]//factorial(i))
        b*=fmpz_poly([-i,1])
        v=[y-x for x,y in zip(v,v[1:])]
    return f


def select(rows,N,seed):
    ids=list(range(len(rows)))
    if seed:random.Random(seed).shuffle(ids)
    out=[]
    prime=65521
    from flint import nmod_mat
    m=[]
    for i in ids:
        c=[[int(v(7)%prime) for v in row] for row in rows[i]]
        if nmod_mat(m+c,prime).rank()>len(m):
            m.extend(c)
            out.extend(rows[i])
        if len(m)==2*N:break
    print('rank',len(m),len(rows),'seed',seed,flush=True)
    return out


def calc(rows,N,seed):
    mat=select(rows,N,seed)
    if len(mat)<2*N:return None
    degree=sum(max(v.degree() for v in row) for row in mat)
    def value(b):
        return fmpz_mat([[v(b) for v in row] for row in mat]).det()
    vals=[value(i) for i in range(degree+1)]
    p=interpolate(vals)
    assert p and p.degree()<=degree and p(-2)==value(-2)
    print('deg',p.degree(),'bits',p.height_bits() if hasattr(p,'height_bits') else int(p.leading_coefficient().bit_length()),flush=True)
    return p//p.content()



