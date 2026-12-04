"""Univariate polynomial row module for the two-input projective section.

Only y,u,v have a bounded multiplier degree. Ell remains a polynomial variable.
"""
import argparse
from itertools import product
from flint import nmod_mat
from bound_two import polynomials
from qslib import singular

def mons(d):
    return [(i,j,k) for k in range(d//3+1) for j in range((d-3*k)//2+1)
            for i in range((d-3*k-2*j)//2+1)]

def matrix(rows,d):
    coordinates=mons(d)
    idx={m:i for i,m in enumerate(coordinates)}
    mat=[]
    for f in rows:
        terms=f.to_dict()
        degree=max(2*e[0]+2*e[1]+3*e[2] for e in terms)
        if degree>d:continue
        for m in mons(d-degree):
            row={}
            for e,c in terms.items():
                j=idx[tuple(a+b for a,b in zip(e[:3],m))]
                row.setdefault(j,{})[e[3]]=c
            mat.append(row)
    return coordinates,mat

def evrank(coords,mat,p,x):
    M=nmod_mat(len(mat),len(coords),p)
    for i,row in enumerate(mat):
        for j,f in row.items():
            M[i,j]=sum(int(c)*pow(x,k,p) for k,c in f.items())%p
    return M.rank()

def module(coords,mat,prime,timeout):
    def pol(f):
        return '+'.join('('+str(c)+')'+('*ell^'+str(k) if k else '') for k,c in f.items())
    vectors=[]
    for row in mat:
        vectors.append('+'.join('('+pol(f)+')*gen('+str(j+1)+')' for j,f in row.items()))
    script=singular.ring(prime,['ell'])+'\nmodule M='+',\n'.join(vectors)+';\n'
    script+='module G=std(M); vector v=(ell^3*(96*ell-7))*gen(1);\n'
    ans=singular.run(script+singular.emit('result','reduce(v,G)')+'\n',timeout=timeout,max_rss_gb=1.4)
    if not ans.ok:
        print('UNFINISHED',ans.reason,ans.errors[:200],flush=True);return False
    value=ans.values['result']
    print('univariate module remainder',value[:250],flush=True)
    return value=='0' or all(c=='0' for c in value.split(','))

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--lo',type=int,default=13)
    ap.add_argument('--hi',type=int,default=20)
    ap.add_argument('--module',action='store_true')
    ap.add_argument('--timeout',type=int,default=35)
    a=ap.parse_args()
    _,rows=polynomials(a.prime)
    success=False
    for d in range(a.lo,a.hi+1):
        cs,M=matrix(rows,d)
        rank=evrank(cs,M,a.prime,2) if a.prime else -1
        print('weighted cutoff',d,'matrix',len(M),len(cs),'rank at ell=2',rank,flush=True)
        if a.module and (not a.prime or rank==len(cs)):
            if module(cs,M,a.prime,a.timeout):
                success=True;break
    if a.module and not success:
        print('UNFINISHED: no module identity at these cutoffs',flush=True);raise SystemExit(3)
    print('PASS')
