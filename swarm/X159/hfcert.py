"""Rational membership certificate in the Y*g mixed chart."""
from hfmixed import *
from P_matrix import (fmpz_mat,nmod_mat,primitive,monoms,pivots,report,fmpq_mpoly_ctx)
from math import gcd
def system(T,deg):
    ns=['d','V','Y','B']
    ctx=fmpq_mpoly_ctx.get(ns)
    g=dict(zip(ns,ctx.gens()))
    wt=(2,1,2,2)
    def degree(m):return sum(q*w for q,w in zip(m,wt))
    def sym(m):return int(m[1]+m[3])%2
    def mon(d,p):return [m[:-1] for m in monoms(d,wt+(1,)) if m[0]<2 and sym(m)==p]
    rows=mon(deg,0)
    idx={u:i for i,u in enumerate(rows)}
    pol=[]
    for f in T.rows:
        if not f:continue
        assert all(n in ns or v<=0 for n,v in zip(T.names,f.degrees()))
        pol.append(f.compose(*(g.get(k,ctx.constant(0)) for k in T.names)))
    base=pol[0]
    assert base.degrees()[0]==2 and base.derivative(0).derivative(0)==ctx.constant(fmpq(1,72))
    def red(f):return divmod(f,base)[1]
    columns=[];slots=[]
    for i,f in enumerate(pol):
        h=red(f)
        if not h:continue
        ps={sym(m) for m in h.to_dict()}
        assert len(ps)==1,ps
        p=ps.pop()
        D=max(degree(m) for m in h.to_dict())
        for mm in mon(deg-D,p):
            t=red(h*ctx.from_dict({mm:1}))
            z,scale=primitive(t)
            columns.append({idx[mo]:h for mo,h in z.items()})
            slots.append((i,mm,scale))
    targets=[]
    for j in range(deg//2):
        for k in range(j+1):
            f=(1+g['V']**2)**(j-k)*g['Y']**k
            targets.append((j-k,k,f))
    report('system',deg,len(rows),len(columns))
    return ctx,idx,pol,columns,slots,targets
def pick(data,prime=65521,check=False):
    ctx,idx,pol,columns,slots,targets=data
    L=len(columns)
    M=nmod_mat(len(idx),len(columns)+len(targets),prime)
    for j,c in enumerate(columns):
        for i,v in c.items():M[i,j]=v%prime
    tv=[]
    for j,(_,_,f) in enumerate(targets):
        tv.append({idx[m]:int(z.p) for m,z in f.to_dict().items()})
        for i,v in tv[-1].items():M[i,L+j]=v%prime
    N,r=M.rref(True);del M
    t=0;P=[]
    for i in range(r):
        while not N[i,t]:t+=1
        if t>=L:break
        P.append(t);t+=1
    hits=[j for j in range(len(tv)) if not any(N[i,L+j] for i in range(len(P),r))]
    del N
    report('prime',prime,'rank',len(P),'hits',len(hits),[targets[j][:2] for j in hits[:4]])
    if not hits:return False
    if not check:return True
    k=hits[0]
    M=nmod_mat(len(P),len(idx),prime)
    for j,s in enumerate(P):
        for i,v in columns[s].items():M[j,i]=v%prime
    Q=pivots(M);del M
    assert len(P)==len(Q)
    m=len(P);inv={i:j for j,i in enumerate(Q)}
    A=fmpz_mat(m,m);b=fmpz_mat(m,1)
    for j,s in enumerate(P):
        for i,v in columns[s].items():
            if i in inv:A[inv[i],j]=v
    for i,v in tv[k].items():
        if i in inv:b[inv[i],0]=v
    report('rational solve',m)
    sol=A.solve(b)
    mul=[{} for _ in pol]
    for j,s in enumerate(P):
        i,mo,sc=slots[s]
        mul[i][mo]=sol[j,0]*sc
    v=sum((ctx.from_dict(co)*f for co,f in zip(mul,pol)),ctx.constant(0))-targets[k][2]
    quot,rem=divmod(v,pol[0])
    assert not rem and quot*pol[0]==v
    report('verified exact product',targets[k][:2])
    return True
def main():
    depth,start,end=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
    T=mix(solve(depth,False),True)
    for d in range(start,end+1):
        data=system(T,d)
        if pick(data,check=True):
            assert pick(data,prime=65519,check=True)
            return
    raise RuntimeError('no membership within selected weights')
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

