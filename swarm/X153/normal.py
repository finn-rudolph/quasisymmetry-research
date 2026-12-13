"""Weights for the section equations using W = m c. Keep the exact relation c²=m(u²+v²)."""
from basis import *
class Normal:
 def __init__(self,names):
    self.names=['m','c','u','v','W','P']+[j for j in names if j not in {'m','c','u','v'}]
    self.idx={s:i for i,s in enumerate(self.names)}
    self.ctx=fmpq_mpoly_ctx.get(self.names)
    self.g=g=dict(zip(self.names,self.ctx.gens()))
    self.im=[g[s] for s in names]
    c,m,u,v,W,P,Pi=[g[j] for j in "c m u v W P Pi".split()]
    self.rules=[c*m-W,m*(u*u+v*v)-c*c,c**3-W*(u*u+v*v)]
    self.wt=dict(c=1,u=1,v=1,H=2,W=2,P=5)
    self.extra=c*c*W*Pi-P
 def red(self,f,p=False):
    while True:
        F=f
        for r in self.rules:f=divmod(f,r)[1]
        if p:f=divmod(f,self.extra)[1]
        if F==f:return f
 def convert(self,f,p=False):
    return self.red(f.compose(*self.im),p)
 def parts(self,f):
    return group(self,f,**self.wt)
 def initial(self,f):
    return f.subs(dict(m=0,c=0))
 def report(self,f,minw=0,maxw=6):
    for i,h in sorted(self.parts(f).items()):
        if i<minw or i>maxw:continue
        a=self.initial(h)
        print(' w',i,len(h),'initial',len(a),sy.factor(as_sy(self,a)) if len(a)<=24 else '...')
        if len(h)<25 and len(a)<len(h):print('  rest',sy.factor(as_sy(self,h-a)))
def rref3(B):
    def sort(k):return (amp(k),3*k['H']+k['m']*2+k['c'],k['m'],k['H'])
    B.rref(sort,lambda k:amp(k)<=3)
    return [sum((h*fmpq(int(co.p),int(co.q)) for co,h in zip(row,B.rows)),B.ctx.constant(0)) for row in B.trans.tolist()]
def build(d=3,N=10,limit=20):
    B=Basis(d,N,limit=limit)
    V=rref3(B)
    Q=Normal(B.names)
    R=[Q.convert(f) for f in V]
    g=Q.g
    H=g['H']
    Z=H*H+g['d']**2*g['W']**2*g['n']**2/144
    C=[]
    for i,f in enumerate(R):
        h=sum((p for j,p in group(Q,f,u=1,v=1,H=1,c=1,W=1).items() if j==3),Q.ctx.constant(0))
        if i>=2:
            m,rem=divmod(h,Z)
            if not rem:
                f=Q.red(f-m*R[0])
            else:print('no rem reduction',i,len(h))
        C.append(Q.red(f,p=True))
    return Q,C
def show(d=3,N=12,limit=20):
    q,V=build(d,N,limit)
    for i,h in enumerate(V):
        print('---',i,len(h),flush=True)
        q.report(h)
if __name__=='__main__':
    import sys
    show(*map(int,sys.argv[1:]))
