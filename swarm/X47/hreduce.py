# Last updated 2026-11-27 00:04 by X47
"""Primitive leading rows of the exact implicit h-series; cancel in successive h-orders on the regular chart."""
import argparse,pickle
from pathlib import Path
from hnormal import chart_rows
from implicit import split,test
from flint import fmpq_mpoly_ctx

def run(src,out,nmax):
    ns,ctx,fs=chart_rows(src,'finite')
    # Expand in H=h/L², using w=(sum U_n H^n)/L, over the smaller exact coefficient ring.
    R=fmpq_mpoly_ctx.get(('x','z','s','a'),ordering='degrevlex')
    def project(f):
        return R.from_dict({tuple(int(m[i]) for i in (0,1,4,5)):c for m,c in f.terms()})
    polys=[{ij:project(c) for ij,c in split(f,ctx).items()} for f in fs]
    x,z,s,a=R.gens()
    guards=[s,z,8*z-1,24*z-1,32*z-1]
    r=polys[7];J=max(j for k,j in r);L=r[0,1]
    assert J==2 and max(j for k,j in r if k==0)==1
    W=[-r[0,0]];pows={}
    def power(j,n):
        if (j,n) not in pows:
            if j==0:v=R.constant(int(n==0))
            elif n==0:v=W[0]**j
            else:v=sum((W[k]*power(j-1,n-k) for k in range(min(n,len(W)-1)+1)),R.constant(0))
            pows[j,n]=v
        return pows[j,n]
    def cf(f,d,n,omit=False):
        return sum((v*power(j,n-k)*L**(d+J*k-j) for (k,j),v in f.items() if k<=n and not (omit and k==0)),R.constant(0))
    for n in range(1,nmax+1):
        W.append(-cf(r,0,n,True))
        pows.clear()
    series={i:[cf(f,max(j for k,j in f),n) for n in range(nmax+1)] for i,f in enumerate(polys) if i!=7}
    print('computed series through',nmax,flush=True)
    def primitive(f):
        q=f
        for u in guards:
            while not q%u:q=q/u
        return q/q.leading_coefficient()
    def simplify(S):
        nz=[f for f in S if f]
        if not nz:return []
        div=nz[0]/primitive(nz[0])
        for f in nz[1:]:
            div=div.gcd(f)
            if div.is_constant():break
        return [f/div if f else f for f in S]
    P=[];names=[]
    while series:
        items=[]
        for i,S in series.items():
            n=next((n for n,v in enumerate(S) if v),None)
            if n is not None:items.append((n,len(primitive(S[n])),i))
        if not items:break
        n,_,i=min(items)
        A=simplify(series.pop(i)[n:])
        lead=primitive(A[0])
        found=False
        for j,(B,b) in enumerate(P):
            if lead%b:continue
            # Clear the exact coefficient ratio. It differs from lead/b only by factors invertible on this chart.
            d=A[0].gcd(B[0]); m=B[0]/d; k=A[0]/d
            l=min(len(A),len(B))
            new=[m*A[v]-k*B[v] for v in range(l)]
            assert not new[0]
            series[i]=[R.constant(0)]*n+simplify(new)
            found=True;break
        if not found:
            print('pivot',i,'h order',n,'terms',len(lead),'degrees',lead.degrees(),flush=True)
            P.append((A,lead));names.append((i,n))
    rows=[b for _,b in P]
    data=[{tuple(map(int,m)):(int(c.p),int(c.q)) for m,c in f.terms()} for f in rows]
    Path(out).write_bytes(pickle.dumps((['x','z','s','a'],data)))
    print('unused through this depth',sorted(series),'pivots',names,flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('src');ap.add_argument('out');ap.add_argument('ms');ap.add_argument('--depth',type=int,default=5)
    a=ap.parse_args();run(a.src,a.out,a.depth);test(a.out,a.ms)
