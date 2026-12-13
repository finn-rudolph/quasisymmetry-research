"""Boundary system at u=-1/2, y=0, ell=0 on H1."""
from hnormal import *
def edge(pt=fmpq(-1,2)):
 q=Horizon().extend()
 j,u,v,a,b,s,y,w,d=[q.g[k] for k in 'J u v a b s y K d'.split()]
 a0=-pt/(1+4*pt);b0=a0+2*pt;s0=a0-4*pt*pt
 mp=dict(u=u+pt,v=-j*(v+pt),a=a+a0,b=j*(b+b0),s=j*(s+s0))
 vrs='u v a b s y K'.split()
 q.wt={k:1 for k in vrs}
 def shift(n,f):return q.map(f,**mp)*1 if n not in ['b','s','v'] else q.red(q.map(f,**mp)*(j if n=='v' else -j))
 ff={k:shift(k,f) for k,f in q.field.items()}
 R=q.map(q.R,**mp)
 for k,f in {**ff,'R':R}.items():assert min(q.parts(f),default=1)>=1,(k,q.parts(f).get(0))
 M=sp.Matrix([[expr(q,q.parts(ff[k])[1].derivative(q.idx[h]),{'J':sp.I}) for h in vrs] for k in vrs])
 L=sp.Matrix([[expr(q,q.parts(R)[1].derivative(q.idx[h]),{'J':sp.I}) for h in vrs]])
 print('M',M,'R',L,flush=True)
 print('spec',M.eigenvals(),flush=True)
 for lam,m,V in M.eigenvects():
    print('eig',lam,'m',m,'basis',[(list(h),sp.factor((L*h)[0])) for h in V],flush=True)
if __name__=='__main__':edge()
