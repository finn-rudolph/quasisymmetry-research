from testhor import *
class Noniso(Table):
 def fill(self):
    self.Q=[]
    ix=self.s.idx
    for i,f in enumerate(self.S+[self.C0]):
        z=f.subs(dict(J=0))
        out={}
        for m,c in z.to_dict().items():
            w=list(m);w[ix['Y']]-=w[ix['d']]
            assert w[ix['Y']]>=0
            out[tuple(w)]=c
        self.Q.append(self.ctx.from_dict(out))
    self.Q[10]=self.Q.pop()
    self.Q[10]=self.Q[10]*fmpq(-3,4)
 def test1(self,mode=1,N=24,char=0,t=45):
    g=self.g
    A,B,W,J,Y,C,d,h=self.ctx.gens()
    gr=A*A+B*B
    P=[f for f in self.Q[8:N+1] if f]
    if mode==1:
        vs=['d','W','Y','A','B']
        pols=P+[gr-1]
    elif mode==2:
        vs=['W','d','Y','B','h']
        pols=[f.subs(dict(A=1)) for f in P]+[(1+B*B)*h-1]
    elif mode==3:
        vs=['W','d','Y','A','h']
        pols=[f.subs(dict(B=1)) for f in P]+[(1+A*A)*h-1]
    elif mode==4:
        vs=['W','d','Y']
        pols=[f.subs(dict(A=0,B=1)) for f in P]
    elif mode==5:
        vs=['W','d','Y','B']
        pols=[f.subs(dict(A=1)) for f in P]
    elif mode in [6,7,8]:
        # A=1. After reducing W² use X=B² and R=B*W
        L=[f.subs(dict(A=1)) for f in P]
        den=L[0]
        assert den.derivative(self.s.idx['W']).derivative(self.s.idx['W'])==2
        from flint import fmpq_mpoly_ctx
        order=[1]*len(self.s.names);order[self.s.idx['W']]=0
        ctx=fmpq_mpoly_ctx.get(['W']+[j for j in self.s.names if j!='W'])
        tgens=dict(zip(ctx.names(),ctx.gens()))
        def reduce(f):
            t0,den0=[r.compose(*(tgens[j] for j in self.s.names)) for r in (f,den)]
            res=divmod(t0,den0)[1]
            return res.compose(*(self.g[j] for j in ctx.names()))
        def proj(f):
            out={}
            for m,c in f.to_dict().items():
                w=list(m);w[self.s.idx['B']]-=w[self.s.idx['W']]
                assert w[self.s.idx['B']]>=0 and w[self.s.idx['B']]%2==0
                w[self.s.idx['B']]//=2
                out[tuple(w)]=c
            return self.ctx.from_dict(out)
        vs=['d','Y','B','W','h']
        pols=[proj(B**2*den)]+[proj(reduce(f)) for f in L[1:]]
        if mode==6:pols+=[(1+B)*h-1]
        if mode==7:vs=vs[:-1]
        if mode==8:pols+=[(1+B)*Y*h-1]
    else:raise ValueError(mode)
    print('mode',mode,'N',N,'size',list(map(len,pols)),flush=True)
    return run(pols,vs,char,t)
def tryall(N=24,char=0,t=15,*modes):
    Q=Noniso(N);Q.fill()
    for mode in modes or [4,6,1,2]:
        Q.test1(mode,N,char,t)
if __name__=='__main__':tryall(*map(int,sys.argv[1:]))
