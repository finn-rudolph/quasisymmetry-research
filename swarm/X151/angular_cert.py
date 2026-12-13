"""Invariant conic at inverse curvature zero, with exact first angular shift.
Columns x,A,S,P,w,n c ell,n² c² for p normalization."""
import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.append(str(Path("swarm/X153").resolve()))
from horizon import Horizon, fmpq
import sympy as sy
def start():
    q=Horizon("u").extend()
    setup(q)
    return q
def setup(q):
    g=q.g
    x,v,a,b,s,c,y,l,K=(g[t] for t in "x v a b s c y m K".split())
    P=(b+2*v)**2-(3*y**2+16*y+32)*v**2/16-(y+4)**2/8
    S=(y/4-2)*b+v*(y*y/16+y)
    ff=dict(q.F)
    h=q.Q
    assert h.derivative(q.idx["K"])==-3*x**3/4
    h=h.subs(dict(K=0))-3*K/4
    # Knew=Kold x^3, Riccati cross terms involving Kold use Kold*c^2 = Pi y^2*(1+v²)c/n, Kold*c*m=Pi*c^2*y/n
    n,ni,Pi=(g[k] for k in 'n ni Pi'.split())
    ff['K']+=3*K*(x-a+b*v)+3*x*x*Pi*ni*(n*n*c*y*y*(1+v*v)+2*v*n*c*c*y-n*n*c**3*y*l)
    def normal(h):
        return q.map(h,a=a-y/4,s=s+S)
    f={j:normal(z) for j,z in ff.items()}
    f['a']=normal(ff['a']+ff['y']/4)
    f['s']=normal(ff['s']-q.D(S,ff))
    q.field=f
    q.R=normal(h)
    q.P=P
    return P
def rem(q,f):
    g=q.g
    b=g["b"]
    while f.degrees()[q.idx["b"]]>=2:
        a,h=divmod(f,b*b)
        f=h+a*(b*b-q.P)
    return q.red(f)
def first_exact(q,h):
    g=q.g
    # Reduce by monic P* in b, keep first coefficient of P*.
    b,c,m,y,n,ni=(g[t] for t in 'b c m y n ni'.split())
    sub=dict(c=0,m=0,y=0,x=0,a=0,s=0,K=0)
    def rr(f):
        return rem(q,f).subs(dict(y=0))
    cols=[rr(h.derivative(q.idx[i]).subs(sub)) for i in ['x','a','s','K']]
    z=h.subs(dict(x=0,a=0,s=0,K=0))
    div=q.zero
    while z.degrees()[q.idx['b']]>=2:
        t,u=divmod(z,b*b)
        z=q.red(u+t*(b*b-q.H))
        div+=t
    cols.insert(3,rr(div.subs(sub)))
    # exact membership in (P*,x,A,S,w,c²,c ell)
    assert not z.subs(dict(c=0))
    assert not z.derivative(q.idx['c']).subs(dict(c=0,m=0))
    env=dict(y=0,c=0,m=0)
    v=rr(q.red(ni*z.derivative(q.idx['c']).derivative(q.idx['m']).subs(env)))
    t=rr(q.red(ni**2*z.derivative(q.idx['c']).derivative(q.idx['c']).subs(env)/2))
    return cols+[v,t]
def exact(q):
    g=q.g
    c,m,y,n,ni,I,d,b20,b02,v,b,s,a,x,w=[g[k] for k in 'c m y n ni I2 d b20 b02 v b s a x K'.split()]
    pp=2-4*b20+2*b02-d
    shift=(2*b+4*v)*I-y*((b-v/2)*I-ni*pp*b/2)+v*y*y*(I-ni*pp/2)/4
    q.H=q.P+shift*c+2*I*I*c*c
    hlist=[q.field[i] for i in ['x','a','s']]+[q.D(q.H),q.field['K'],q.D(n*c*m),q.D(n*n*c*c)]
    A=[first_exact(q,h) for h in hlist]
    r=first_exact(q,q.R)
    print('matrix and residual',flush=True)
    for row in A+[r]:
        print(row,flush=True)
        for u in row:
            assert all(e<=0 or s in ['v','b'] for s,e in zip(q.names,u.degrees()))
    def red(h):
        return rem(q,h).subs(dict(y=0))
    def deriv(h):
        return red(b*(1+v**2)*h.derivative(q.idx['v'])+b*(v*b-2)*h.derivative(q.idx['b']))
    vs=[r]
    for i in range(6):
        r=[red(deriv(r[j])+sum((t*g[j] for t,g in zip(r,A)),q.zero)) for j in range(7)]
        vs.append(r)
    for val in [fmpq(8,7),fmpq(-12,7)]:
        env=dict(v=fmpq(1,7),b=val)
        M=sy.Matrix([[sy.Rational(str(f.subs(env))) for f in row] for row in vs])
        print(val,'determinant',M.det(),flush=True)
        assert M.det()!=0
    print("angular lift impossible",flush=True)
if __name__=='__main__':exact(start())
