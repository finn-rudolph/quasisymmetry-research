"""Check the candidate triangular solves and every reported residual
directly in the unsheared disk x,y and the unit Frenet frame T,N,L.
No use of Disk's metric, frame derivative, moving-coordinate velocity,
volume or curl routines in the checks themselves. Equality holds even
off the lower equations, with only the terminal solves substituted.
"""
from flint import fmpq_mpoly_ctx
from disk import Disk


class FixedDiskCheck:
    def __init__(self,mode):
        # L2 includes the additional pure cubic in the slice calculation.
        class Local(Disk):
            def make_H(self):
                super().make_H()
                self.H[3]+=self.g['j']*(self.z-self.s*self.x)**3/6
        if mode=='L2':r=Local('L',2)
        elif mode=='L':r=Disk('L',4)
        elif mode=='V':r=Disk('V',4,bc=1)
        else:raise ValueError(mode)
        r.run()
        self.r=r
        self.mode=mode
        self.top=r.top
        self.names=['k','ik','x','y']+[j for j in r.names if j not in ('K','r','x','z','X','b','ib')]
        self.ctx=ctx=fmpq_mpoly_ctx.get(self.names)
        self.g=g=dict(zip(self.names,ctx.gens()))
        self.idx={k:i for i,k in enumerate(self.names)}
        self.zero=ctx.constant(0)
        self.one=ctx.constant(1)
        k,ik,x,y,s=g['k'],g['ik'],g['x'],g['y'],g['s']
        self.rule=k*ik-1
        # s is an independent tilt in both charts.
        self.B=b=self.zero if r.L else self.one
        self.H=h=g['h'] if r.L else self.zero
        env={**g,'K':k*k,'r':ik*ik,'z':y+s*x,'X':-b*s,'b':b,'ib':b,'h':h}
        self.image=lambda f:self.red(f.compose(*[env[j] for j in r.names]))
        p,t,I=g['p0'],g['t0'],g['I']
        L=p+b*s
        tau=t+I-b*ik**2
        self.tau=tau
        # S6 tilt equation expressed using actual torsion.
        self.velocity={'k':k*L,'ik':-ik*L,
            's':self.red(-h-b*(s*s+ik**4)-2*ik**2*(tau-I))}
        for j in ['p','t']:
            for i in range(9):
                self.velocity[j+str(i)]=g[j+str(i+1)]
        if r.L:
            for i in range(2,r.top+1):
                a='f'+str(i)
                self.velocity[a]=self.image(r.der[a])

    def red(self,v):
        return divmod(v,self.rule)[1] if v else self.zero

    def D(self,v):
        d=v.degrees()
        assert d[self.idx['p9']]<=0 and d[self.idx['t9']]<=0
        return self.red(sum((v.derivative(self.idx[k])*a for k,a in self.velocity.items()
                             if d[self.idx[k]]>0),self.zero))

    def ck(self,name,f):
        v=self.red(f)
        assert not v,(name,len(v),str(v)[:200])

    def run(self):
        g,r,n,O,Z=self.g,self.r,self.top,self.one,self.zero
        k,ik,x,y,s,I,P,a,d,e,j=[g[i] for i in 'k ik x y s I P a d e j'.split()]
        h,b=self.H,self.B
        # Truncated homogeneous polynomials are tuples of exact polynomials.
        # Product and disk derivatives here act directly on these tuples.
        def const(c):return (c,)+(Z,)*n
        def mul(*args):
            if len(args)==1:return args[0]
            A,B=args[0],mul(*args[1:])
            return tuple(self.red(sum((A[l]*B[t-l] for l in range(t+1)),Z)) for t in range(n+1))
        def add(*args):return tuple(self.red(sum(q,Z)) for q in zip(*args))
        def scale(t,A):return tuple(t*v for v in A)
        def diff(A,i):return tuple(a0.derivative(self.idx[i]) for a0 in A[1:n+2])+(Z,)*(n+1-len(A[1:n+2]))
        def jetck(name,A,z=n):
            for i,f in enumerate(A[:z+1]):self.ck((name,i),f)
        def image(H):return tuple(self.image(H[i]) for i in range(n+1))

        H2=(h*x*x+b*y*y)/2
        if self.mode=='V':a=Z
        if self.mode=='L':j=Z
        H3=(a*x**3+3*d*x*x*y+3*e*x*y*y+j*y**3)/6
        H=(Z,Z,H2,H3)+tuple(sum(g[f'H{i-m}{m}']*x**(i-m)*y**m for m in range(i+1)) for i in range(4,n+2))
        for t in range(2,n+2):self.ck('H',self.image(r.H[t])-H[t])
        Hx,Hy=diff(H,'x'),diff(H,'y')
        H=H[:n+1]
        Hsq=mul(H,H)
        # Check sources by their defining equations, undo every division by F.
        F=(O,2*x,x*x)+(Z,)*(n-2)
        xx=(Z,x)+(Z,)*(n-1)
        yy=(Z,y)+(Z,)*(n-1)
        a0=add(const(O),scale(-2*I-P,H),scale(g['A1']/2,Hsq))
        ah=add(const(-2*I-P),scale(g['A1'],H),scale(g['A2'],Hsq))
        ph=add(const(P),scale(g['P1'],H),scale(g['P2'],Hsq))
        lam,q=image(r.Lam),image(r.q)
        curlam=tuple((i+2)*z for i,z in enumerate(lam))
        jetck('radial force',add(mul(F,add(curlam,mul(q,ah))),ph))
        jetck('longitudinal',add(mul(a0,q),mul(lam,add(mul(xx,Hx),mul(yy,Hy))),const(-O)))

        # Position minus the axis, in T,N,L order. Unit-frame derivatives.
        A=[(Z,)+tuple(self.image(r.vec[i][m]) for i in range(1,n+1)) for m in (2,0,1)]
        T,N,B=A[0],scale(ik,A[1]),scale(k,A[2])
        X=(T,N,B)
        Xx,Xy=([diff(p,u) for p in X] for u in ('x','y'))
        Dl=lambda A:tuple(self.D(z) for z in A)
        tau=self.tau
        Xl=[add(const(O),Dl(T),scale(-k,N)),add(Dl(N),scale(k,T),scale(-tau,B)),add(Dl(B),scale(tau,N))]
        W=[add(mul(q,l),scale(-1,mul(Hy,u)),mul(Hx,v)) for l,u,v in zip(Xl,Xx,Xy)]
        def dot(A,B):return add(*(mul(u,v) for u,v in zip(A,B)))
        def cross(A,B):return [add(mul(A[i-2],B[i-1]),scale(-1,mul(A[i-1],B[i-2]))) for i in range(3)]
        jetck('norm',add(mul(F,dot(W,W)),const(-O)))
        jetck('volume',add(mul(F,dot(Xl,cross(Xx,Xy))),const(-O)),n-1)
        jetck('radial pairing',add(mul(xx,dot(W,Xx)),mul(yy,dot(W,Xy))))
        # Cleared curl of physical pair. Mixed derivatives of the embedding cancel.
        Wx,Wy=([diff(f,u) for f in W] for u in ('x','y'))
        C=add(dot(Wx,Xy),scale(-1,dot(Wy,Xx)))
        wanted=tuple(self.image(sum((r.rows.get((m,t),r.zero)*r.x**(m-1-t)*r.z**t for t in range(m)),r.zero))
                     for m in range(1,n+1))+(Z,)
        F1=(O,x)+(Z,)*(n-1)
        jetck('curl',add(mul(F,F,add(C,scale(-1,wanted))),scale(-1,mul(F,curlam)),scale(2,mul(xx,F1,lam))),n-1)
        print(self.mode,'source, norm, volume, radial pair and free curl through R'+str(n),'verified',
              [len(p) for p in wanted[:n]],flush=True)


if __name__=='__main__':
    import sys
    for mode in sys.argv[1:] or ['L2','L','V']:
        FixedDiskCheck(mode).run()
    print('FIXED DISK CHECK PASS')
