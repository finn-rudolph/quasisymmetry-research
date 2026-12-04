"""Tilted rotational Jordan inverse recurrence in the scaled vertical coordinate y/b."""
import argparse
from fractions import Fraction as Q
from math import comb
from time import monotonic
from angular_pencil import Rat,simplify
from real_exponent import Poly,mon,setup,power,compose,inverse_radius
from pure_resultant import norm

def build(n,p,fixed=None,verify=True):
    fixed=fixed or {}
    names=[k for k in ('h','v','s','ell','t','r','g') if k not in fixed]
    raw,gens=setup(names,p);Rat.raw=staticmethod(raw);Rat.one=raw(1);cast=Rat.cast
    args=dict(zip(names,map(cast,gens)));args.update((k,cast(v)) for k,v in fixed.items())
    ell,t,r,g,H0,V0,S1=[args[k] for k in ('ell','t','r','g','h','v','s')]
    Poly.scalar=staticmethod(cast);Poly.degree=n
    W=mon(ell/2,2)+mon(t,1,1)+mon(t/2,0,2);Q2=Poly(W)
    A,C=mon(1)+mon(1,1),mon(2*r,1)-mon(1,0,1)
    S=[cast(0)]*n;V=S.copy();S[0]=-ell-1
    twist=ell-1+2*t*r;harmonic=1+t*r*r
    guards=[]
    def record(v):
        if not v.n.is_constant():guards.append(v.n)
    record(t);record(harmonic)
    def lap(F):return F.dx().dx()*t+F.dy().dy()
    def act(F):return (F.dx().dx()*t-F.dy().dy()+F.dx().dy()*(2*r*t))*2
    def poisson(m,source):
        F=Poly()
        for y in range(m-1):
            i=m-2-y
            z=source.get((i,y),cast(0))-F.get((i+2,y),cast(0))*((i+2)*(i+1))
            F+=mon((z*t/((y+2)*(y+1))).reduce(),i,y+2)
        return F
    out=[]
    for m in range(3,n+1):
        start=monotonic();j=m-2;Poly.degree=m
        R,Ri=mon(1)+mon(1,1),inverse_radius()
        def aux():
            q=W.dx();ry=W.dy();D=A.dy()+C.dx()*t
            T=q*D-ry*A.dx()*2
            U=q*C.dy()*(2*t)-ry*D
            N=(ry*ry*A.dx()-q*ry*D)*(1/t)+q*q*C.dy()
            return T,U,N
        def closure():
            T,U,_=aux()
            return simplify((T.dy()-U.dx()+U*Ri-Ri*Ri*(2*t*twist)).hom(j))
        _,_,N=aux()
        A+=simplify((R*N*g).hom(m-1))
        C+=simplify((-A.dx()-N*g).hom(j).int_y())
        q,ry=W.dx(),W.dy();slope=(q*q+ry*ry*(1/t))*g
        rho=(Ri*q-compose(S,W)*(1+slope)-compose(V,W)*(R*R-1-slope)).hom(j)
        W+=poisson(m,rho)
        src=-power(Q2,j//2)
        if m%2:src*=mon(2,1)
        F=closure();base=simplify(lap(F))
        hc=simplify(lap(mon(t*t*(m-1)*m,j)+mon(t*t*(m-1)*j,j-1,1)))
        pc=simplify(act(src)*t)
        def at(F,y):return F.get((j-2-y,y),cast(0))
        if m==3:H,f=H0,V0
        elif m==4:
            f=S1;hp=at(hc,0);record(hp)
            H=(-(at(base,0)+f*at(pc,0))/hp).reduce()
        else:
            hp=at(hc,1);record(hp)
            cols=sorted(range(j-1),reverse=True)
            slot=next((b for b in cols if b!=1 and at(pc,b)*hp-at(hc,b)*at(pc,1)),None)
            if slot is None:raise ValueError(f'resonant rank step {m}')
            pp=(at(pc,slot)*hp-at(hc,slot)*at(pc,1)).reduce();record(pp)
            f=((at(hc,slot)*at(base,1)-at(base,slot)*hp)/pp).reduce()
            H=(-(at(base,1)+f*at(pc,1))/hp).reduce()
        C+=mon(H,m-1);W+=simplify(poisson(m,src)*f)
        (V if m%2 else S)[j//2]=f
        F=closure()
        v0=F.get((j,0),cast(0))/(4*t*m*(m-1))
        v1=F.get((j-1,1),cast(0))/(4*t*m*(m-1)*j)
        fx=((-v0+r*v1)/harmonic).reduce();fy=((-v1-t*r*v0)/harmonic).reduce()
        tp=cast(1)
        for y in range(m+1):
            if y and y%2==0:tp*=t
            W+=mon((fx if y%2==0 else fy)*tp*((-1)**(y//2)*comb(m,y)),m-y,y)
        W=simplify(W);F=closure();final=simplify(lap(F))
        assert not F.get((j,0)) and not F.get((j-1,1))
        if m==4:assert not at(final,0)
        if m>=5:assert not at(final,1) and not at(final,slot)
        if verify:
            _,_,N=aux();q,ry=W.dx(),W.dy();slope=(q*q+ry*ry*(1/t))*g
            assert not (lap(W)+(-Ri*q+compose(S,W)*(1+slope)+compose(V,W)*(R*R-1-slope))*t).hom(j)
            assert not (A-R*(1+N*g)).hom(m-1)
            assert not (C.dy()+A.dx()+N*g).hom(j)
        for (_,y),z in sorted(final.items()):
            if z:out.append((m,y,norm(z.n,p)))
        print('degree',m,'rows',[(y,len(f),int(f.total_degree())) for a,y,f in out if a==m],
              'seconds',round(monotonic()-start,2),flush=True)
    u={}
    for f in guards:
        for z,_ in f.factor()[1]:u[str(z)]=z
    return names,out,list(u.values())

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=8);ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--fixed',default='');ap.add_argument('--no-verify',action='store_true');a=ap.parse_args()
    fixed={k:Q(v) for k,v in (z.split('=') for z in a.fixed.split(',') if z)}
    nm,rows,den=build(a.n,a.prime,fixed,not a.no_verify)
    print('names',nm,'pivots',list(map(str,den)),flush=True)
    print('PASS')
