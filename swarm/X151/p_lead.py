from p_extra import *
from flint import fmpz_mat,nmod_mat,fmpq_mat,fmpq_mpoly_ctx
from math import gcd,lcm
from functools import lru_cache
def pols(G,rows,case=2):
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    R=rows["R"][6]
    W0=4*R/3+W
    hc=W0.derivative(G.idx['h'])
    d0=2 if case==1 else 1
    out={}
    for key,arr in rows.items():
        for i,f in enumerate(arr):
            if not f:continue
            u=f.compose(X,Y,B,V,A,C,W0,d,h)
            if case==2:
                q,r=divmod(u.derivative(G.idx['h']),hc)
                assert not r,(key,i,r)
                u=u-q*W0
            if case==1:u=u.subs(dict(V=0))
            if not u:continue
            def mon(m):
                m=list(m)
                m[0]-=d0*m[7];m[1]-=m[7]
                assert min(m)>=0,(key,i,m)
                return tuple(m)
            u=G.ctx.from_dict({mon(t):z for t,z in u.to_dict().items()})
            assert set(group(G,u,X=1,Y=1,B=1,A=2,V=2,d=d0+1))=={i}
            out[(i,key)]=u
    return out
def ints(h):
    L=lcm(*(int(v.q) for v in h.values()))
    u={m:int(v*L) for m,v in h.items()}
    f=gcd(*u.values())
    return {m:v//f for m,v in u.items()}
def mul(m,d):
    return {tuple(x+y for x,y in zip(t,m)):v for t,v in d.items()}
@lru_cache(None)
def mons(weights,r):
    if r==0:return [(0,)*len(weights)]
    if not weights:return []
    n=weights[0]
    if n==0:return [(0,)+t for t in mons(weights[1:],r)]
    return [(i,)+t for i in range(r//n+1) for t in mons(weights[1:],r-n*i)]
def mac(pols,s,wt):
    return [(k,t,mul(t,f)) for k,f in pols.items() if k[0]<=s for t in mons(wt,s-k[0])]
def rank_rules(pol,case=2,degree=9):
    wt=(1,1,1,2 if case==2 else 0,2,0,0,2 if case==2 else 3,0)
    pp={k:ints(u.to_dict()) for k,u in pol.items()}
    for i in range(4,degree+1):
        rr=mac(pp,i,wt)
        cc=mons(wt,i)
        ix={m:j for j,m in enumerate(cc)}
        p=65521
        M=nmod_mat(len(rr),len(cc),p)
        for j,(key,t,row) in enumerate(rr):
            for m,b in row.items():M[j,ix[m]]=b%p
        T=M.transpose()
        T,r=T.rref(inplace=True)
        z=0
        piv=[]
        for j in range(r):
            while not T[j,z]:z+=1
            piv.append(rr[z][0])
        print(i,len(rr),len(cc),r,[k for k in piv if k[0]==i],flush=True)
def go(case=2,N=9):
    G,rows=series(*prepared(),N)
    p=pols(G,rows,case)
    for k,h in p.items():
        if k[1] in 'AB' and k[0]<=7:print(k,h.factor(),flush=True)
    rank_rules(p,case,N)
if __name__=='__main__':go(*map(int,sys.argv[1:]))
