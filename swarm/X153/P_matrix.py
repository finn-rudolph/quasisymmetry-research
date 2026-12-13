"""Macaulay identity for the mixed sector after eliminating the monic A^2."""
from P_reduce import *
import time,math,hashlib
from flint import fmpz_mat,nmod_mat,fmpz
from functools import lru_cache
t0=time.monotonic()
def report(*args):
    print(round(time.monotonic()-t0,2),*args,flush=True)
@lru_cache(maxsize=None)
def monoms(n,wt):
    if not wt:return ((),) if n==0 else ()
    return tuple((i,)+m for i in range(n//wt[0]+1) for m in monoms(n-i*wt[0],wt[1:]))
def primitive(f):
    d=f.to_dict()
    scale=math.lcm(*(int(h.q) for h in d.values()))
    out={tuple(m):int(h.p)*(scale//int(h.q)) for m,h in d.items()}
    common=math.gcd(*out.values())
    if common>1:out={m:h//common for m,h in out.items()}
    return out,fmpq(scale,common)
def pivots(M):
    A,r=M.rref(True)
    j=0;ans=[]
    for i in range(r):
        while not A[i,j]:j+=1
        ans.append(j);j+=1
    return ans
class Matrix:
 def setup(self,G,case=2,deg=15,prime=65521):
    self.case=case;self.deg=deg;self.prime=prime
    self.vs=vs=['A','V','d','B','Y','X'] if case==2 else ['A','d','B','Y','X']
    self.wt=wt=(2,2,2,1,1,1) if case==2 else (2,3,1,1,1)
    self.ctx=ctx=fmpq_mpoly_ctx.get(vs)
    mp=dict(zip(vs,ctx.gens()))
    self.g=mp
    F=transformed(G,case)
    def convert(f):
        assert all(k in vs or j<=0 for k,j in zip(G.names,f.degrees()))
        return f.compose(*(mp.get(k,ctx.constant(0)) for k in G.names))
    self.pol=[convert(f) for f in F]
    self.base=u=self.pol[4]
    assert u.degrees()[0]==2
    self.monomials=mons=[m for m in monoms(deg,wt) if m[0]<2]
    self.idx=idx={m:i for i,m in enumerate(mons)}
    self.n=len(mons)
    self.columns=columns=[]
    self.slots=slots=[]
    def normal(f):return divmod(f,u)[1]
    for row,f in enumerate(self.pol):
        f=normal(f)
        if not f:continue
        ds={sum(v*w for v,w in zip(m,wt)) for m in f.to_dict()}
        assert len(ds)==1
        order=ds.pop()
        for m in monoms(deg-order,wt):
            if m[0]>1:continue
            prod=normal(f*ctx.from_dict({m:1}))
            data,scale=primitive(prod)
            columns.append({idx[mo]:h for mo,h in data.items()})
            slots.append((row,m,scale))
    report('shape',self.n,len(columns),'nnz',sum(map(len,columns)),'by row',[(i,len([v for v,w,s in slots if v==i])) for i in range(len(self.pol)) if any(v==i for v,w,s in slots)])
 def independent(self,target):
    p=self.prime
    N=len(self.columns)
    M=nmod_mat(self.n,N+1,p)
    for j,c in enumerate(self.columns):
        for i,v in c.items():M[i,j]=v%p
    for i,v in target.items():M[i,N]=v%p
    report('mod matrix filled')
    P=pivots(M)
    del M
    report('basis',len(P),'target inclusion',N not in P)
    if N in P:raise SystemExit(3)
    M=nmod_mat(len(P),self.n,p)
    for j,s in enumerate(P):
        for i,v in self.columns[s].items():M[j,i]=v%p
    Q=pivots(M)
    del M
    assert len(P)==len(Q)
    report('pivots found',len(Q))
    return P,Q
 def solve(self,mode=0):
    tar=(0,)*(len(self.vs)-2)+((2,self.deg-2) if self.case==2 else (7,self.deg-7))
    target={self.idx[tar]:1}
    P,Q=self.independent(target)
    if not mode:return
    n=len(P)
    idx={i:j for j,i in enumerate(Q)}
    M=fmpz_mat(n,n);b=fmpz_mat(n,1)
    for j,s in enumerate(P):
        for i,v in self.columns[s].items():
            if i in idx:M[idx[i],j]=v
    for i,v in target.items():
        if i in idx:b[idx[i],0]=v
    report('solve start',n)
    sol=M.solve(b)
    report('solution size',len(P))
    del M,b
    common=fmpz(1)
    for i in range(n):common=common.lcm(sol[i,0].q)
    report('den bits',common.bit_length())
    assert common
    ans=[fmpz(0) for i in range(self.n)]
    coeff=[{} for _ in self.pol]
    dig=hashlib.sha256()
    for j,q in enumerate(P):
        v=sol[j,0];v=v.p*(common//v.q)
        if not v:continue
        for i,h in self.columns[q].items():ans[i]+=v*h
        row,m,scale=self.slots[q]
        coeff[row][m]=v*scale
        dig.update(f'{row} {m} {v*scale}\n'.encode())
    for i,c in enumerate(ans):assert c==target.get(i,0)*common
    report('coefficient check PASS, multiplier sha256',dig.hexdigest())
    whole=sum((self.ctx.from_dict(c)*f for c,f in zip(coeff,self.pol) if c),self.ctx.constant(0))-self.ctx.from_dict({tar:common})
    quo,rem=divmod(whole,self.base)
    assert not rem and self.base*quo==whole
    report('full product identity PASS for',tar,'over QQ')
def test(n,case=2,deg=15,mode=0):
    G=remove(generate(n))
    T=Matrix()
    T.setup(G,case,deg)
    T.solve(mode)
if __name__=='__main__':test(*map(int,sys.argv[1:]))
