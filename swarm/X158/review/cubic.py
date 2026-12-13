"""Independent free jets in complex coordinates, then a full Frenet period."""
from flint import fmpq, fmpq_mpoly_ctx, arb, ctx
from swarm.X160.review.disk import Disk
from swarm.X158.conic import Conic
from pathlib import Path
import sympy as sp


class FullDisk(Disk):
    def data(self):
        super().data()
        # Undo the phase gauge in the complex exporter. The new term is
        # odd at order 3, so the mean source and the order-4 mean are unchanged.
        diff = self.clean(-2*self.g['c03']*self.y**3)
        primitive = self.clean(sum(-self.j*self.g['h']*part/m
                                   for m,part in self.modes(diff*self.g['pp']).items()))
        assert not self.clean(self.g['n']*self.rot(primitive)-diff*self.g['pp'])
        for table in (self.S,self.GS):
            table[3] += diff
            table[4] += self.clean(-3*self.x*diff)
        self.rad[3] += primitive
        self.spin[3] += diff*self.g["I2"]


def check_conics():
    d=FullDisk()
    free=d.build()
    for lam in (fmpq(4,3),fmpq(2)):
        model=Conic(lam)
        names=['t']+model.r.names
        ring=fmpq_mpoly_ctx.get(names)
        env=dict(zip(names,ring.gens()))
        t,k,l,W,w,A,a,b=[env[z] for z in 't k L om omi A aC bC'.split()]
        K=k*k
        def red(p):
            return ((p%(t*t+K*K-2*A*K+1))%(k*l-1))%(W*w-1)
        def D(p):
            return red(W*(-t*l*p.derivative('k')+t*l**3*p.derivative('L')
                          +2*(K-A)*p.derivative('t')))
        zero=ring.constant(0)
        n=lam*W
        X=n*t*l**2
        p=(n-W)*t*l**2
        T=(n-W)*(l**2-A)
        assert not red(D(X)-X**2-n**2*(1-l**4)-2*n*T*l*l)
        sub=dict(env,X=X,n=n,h=w/lam,a=zero,b=zero,c=zero,d=zero,
                 a3=zero,b3=zero,c3=zero,d3=zero)
        for i in range(9):
            sub[f'P{i}'],sub[f'T{i}']=p,T
            p,T=D(p),D(T)
        # Evaluate the rotating pair by reconstructing sine from derivative.
        if lam==2:
            sub['a3']=u=a*(K-A)-b*t
            sub['b3']=-D(u)*w/2
            assert not red(D(D(u))+n*n*u)
        else:
            sub['c3']=u=red(a*((K-A)**2-t*t)-2*b*(K-A)*t)
            sub['d3']=-D(u)*w/4
            assert not red(D(D(u))+9*n*n*u)
        for level in range(2,5):
            for name,reference in model.geo.level(level).items():
                f=free[name]
                assert all(k0 in sub or a<=0 for k0,a in zip(d.names,f.degrees()))
                value=red(f.compose(*(sub.get(s,zero) for s in d.names)))
                target=red(reference.compose(*(-W*t*l if v=='w' else env[v]
                                               for v in model.r.names)))
                assert value==target,name
                print('complex free jets match',lam,name,len(value))


def inputs():
    # Re-isolate the positive solution from the checked two exact constraints.
    A,v=sp.symbols('A v')
    lines=Path('swarm/X158/conic_cert.txt').read_text().split('family 2 level 2')[1]
    F,G=[sp.sympify(row.split('* ( ',1)[-1].removesuffix(' )')) for row in lines.splitlines()
         if row.startswith(('F row','G row'))]
    poly=sp.Poly(sp.resultant(F,G,v),A).exquo(sp.Poly(A**7*(A*A-1)**4*(4*A*A+9),A))
    assert poly.degree()==28 and poly.count_roots(1,sp.oo)==1
    ab=sp.Poly(sp.subresultants(F,G,v)[-2],v).all_coeffs()
    ctx.prec=300
    (lo,hi),mult=next(row for row in poly.intervals(eps=sp.Rational(1,10**80)) if row[0][0]>1)
    assert mult==1 and poly.eval(lo)*poly.eval(hi)<0
    def ball(q):
        return arb(fmpq(int(q.p),int(q.q)))
    alpha=ball(lo)+arb(0,ball(hi-lo))
    def value(f):
        y=arb(0)
        for c in sp.Poly(f,A).all_coeffs():
            y=y*alpha+ball(c)
        return y
    v=-value(ab[1])/value(ab[0])
    W=1/(alpha*(v*v+5)+6*v).sqrt()
    print('isolating',alpha.str(22),v.str(22),W.str(22))
    return alpha,v,W


def period():
    # In t=W*s, propagate Frenet columns and actual position through pi.
    A,v,W=inputs()
    B=(A*A-1).sqrt()
    assert A-B>arb('0.26') and B<arb('1.8') and A+B<4
    assert 0<v<arb('1.18') and W>arb('0.223')
    # In the complex disc of radius 1/32 about any real time,
    # |K-K0| <= 1.8*(exp(1/16)-1) < .12. Hence .14<|K|<4.12.
    # Maximum column sum in Frenet matrix < 19, exp(19/32) < 2.
    # All frame entries bounded by 2 there, as are position increments.
    steps,N=256,64
    h=arb.pi()/steps
    assert 32*h<arb('0.4')
    error=arb(0,arb(4)*arb('0.4')**(N+1))
    F=[[arb(int(i==j)) for j in range(4)] for i in range(3)]
    def conv(a,b,j):
        return sum((a[i]*b[j-i] for i in range(j+1)),arb(0))
    for step in range(steps):
        t=2*h*step
        K=[B*t.cos(),-2*B*t.sin()]
        for i in range(2,N):
            K.append(-4*K[-2]/(i*(i-1)))
        K[0]+=A
        k=[K[0].sqrt()]
        inv=[1/K[0]]
        for i in range(1,N):
            k.append((K[i]-conv(k[1:],k[1:],i-2))/(2*k[0]))
            inv.append(-conv(K[1:],inv,i-1)*inv[0])
        k=[x/W for x in k]
        tors=[v-inv[0]]+[-x for x in inv[1:]]
        def advance(row):
            T,U,V,Y=([x] for x in row)
            for i in range(N):
                T.append(conv(k,U,i)/(i+1))
                U.append((conv(tors,V,i)-conv(k,T,i))/(i+1))
                V.append(-conv(tors,U,i)/(i+1))
                Y.append(T[i]/((i+1)*W))
            out=[]
            for series in (T,U,V,Y):
                a=arb(0)
                for f in reversed(series):
                    a=a*h+f
                out.append(a+error)
            return out
        F=[advance(row) for row in F]
    # Antisymmetric part of the return rotation supplies an invariant vector.
    axis=[F[2][1]-F[1][2],F[0][2]-F[2][0],F[1][0]-F[0][1]]
    norm=sum(x*x for x in axis).sqrt()
    distance=abs(sum(F[i][3]*axis[i] for i in range(3)))/norm
    print('rotation skew norm',norm.str(20))
    print('displacement per period along invariant unit vector',distance.str(20))
    assert norm>0 and distance>arb('0.766')


if __name__=='__main__':
    check_conics()
    period()
