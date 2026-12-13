"""Normal to the angular graph of X153 in the chart of X152 W for J_* a unit."""
from boundary import sp
from end2 import Lift
from flint import fmpq_mpoly_ctx, fmpq
from functools import lru_cache

def base(second=False):
    q=Lift('u')
    q.lift(True)
    g=q.g
    x,t,a,b,s,Y,r,l,U,w,n,ni,j,I,d,b20,b02=(g[k] for k in
        'x v a b s y c m u K n ni J I2 d b20 b02'.split())
    P=(b-2*t)**2-(3*Y**2+16*Y+32)*t**2/16+(Y+4)**2/8
    S=(Y/4-2)*b-t*(Y*Y/16+Y)
    pp=2-4*b20+2*b02-d
    # Signed form of X151's first corrected equation for the angular graph.
    H=-j*((2*b-4*t)*I-Y*((b+t/2)*I-ni*pp*b/2)-t*Y*Y*(I-ni*pp/2)/4)
    lam=a-b*t
    F=dict(q.FF,u=(2-x-2*a-3*lam)*U)
    R=q.R0+2*U
    sub=dict(a=a-Y/4,s=s+S)
    def normal(h):return q.map(h,**sub)
    def restrict(h):
        return h.subs(dict(x=0,a=0,s=0,u=0,c=0,m=0,K=0))
    def divide(h):
        co=q.zero
        while h.degrees()[q.idx['b']]>=2:
            y,z=divmod(h,b*b)
            h=q.red(z+y*(b*b-P))
            co+=y
        return co,h
    def rem(h):return divide(h)[1]
    def split(f):
        f=normal(f)
        co,u=divide(restrict(f))
        assert not u,u
        def der(name):
            return restrict(f.derivative(q.idx[name]))
        co1,u=divide(q.red(der('c')-H*co))
        assert not u,u
        assert not rem(der('m')),rem(der('m'))
        row=[rem(der(k)) for k in ['x','a','s']]+[rem(co),rem(der('u'))]
        if second:
            d2=restrict(f.derivative(q.idx['c']).derivative(q.idx['c']))/2
            row.extend([rem(der('K')),rem(q.red(d2-H*co1))])
        return row
    # columns x, a+Y/4, s-S, P+Hr, U, j ell J_*.
    Z=[x,a+Y/4,s-S,P+H*r,U]
    add=[q.zero,q.zero,q.one/2,q.zero,-2*t,8*t-2*b]
    M=[]
    if second:Z.extend([w,r*r])
    for i,f in enumerate([q.D(z,F) for z in Z]+[R]):
        M.append(split(f)+([] if second else [add[i]]))
    L=M.pop()
    if not second:M.append([q.zero]*5+[2*Y/4+3*(Y/4+b*t)])
    V=[rem(restrict(normal(F[k]))) for k in ('b','v','y')]
    if second:return q,M,L,V,rem
    C=fmpq_mpoly_ctx.get(['b','t','Y'])
    B,T,y=C.gens()
    def convert(f):
        val={'v':T,'b':B,'y':y}
        assert all(z<=0 or k in val for z,k in zip(f.degrees(),q.names)),f
        return f.compose(*(val.get(k,C.constant(0)) for k in q.names))
    A=[[convert(f) for f in row] for row in M]
    l=[convert(f) for f in L]
    D=[convert(f) for f in V]
    P=convert(P)
    print('P',P,flush=True)
    for i,f in enumerate(A+[l]):print(i,f,flush=True)
    print('field',D,flush=True)
    return A,l,D,P

def determinant(rows,P):
    @lru_cache(None)
    def det(cols):
        i=len(cols)-1
        if not i:return rows[0][cols[0]]
        y=sum(((-1)**(i+j)*rows[i][c]*det(cols[:j]+cols[j+1:]) for j,c in enumerate(cols)),0)
        return divmod(y,P)[1]
    return det(tuple(range(len(rows))))

def test():
    M,l,D,P=base()
    b,t,Y=P.context().gens()
    def red(h):return divmod(h,P)[1]
    def delta(h):return red(sum(f*h.derivative(i) for i,f in enumerate(D)))
    assert not delta(P)
    rows=[l]
    for k in range(7):
        rows.append([red(delta(l[j])+sum(v*m[j] for v,m in zip(l,M))) for j in range(6)])
        l=rows[-1]
    def norm(f):
        return red(f*(f+(4*t-2*b)*f.derivative(0)))
    env=dict(t=3,Y=0,b=10)
    first=determinant([row[1:] for row in rows[:5]],P)
    print('cofactor',first.subs(env),flush=True)
    assert first.subs(env)
    for n in (5,6):
        z=determinant(rows[:n],P)
        print('det',n,len(z),list(z.degrees()),flush=True)
        assert z
        dy,r=divmod(z,Y*Y)
        assert not r and dy.subs(dict(t=3,Y=0,b=10))
        for v in [Y,t-1,Y+4]:
            f=z
            k=0
            while not divmod(f,v)[1]:
                f=f//v
                k+=1
            print(v,'order',k,'residue',f.subs(dict(t=3,Y=0,b=10)),flush=True)
        for t0,y0,b0 in [(fmpq(3,2),4,fmpq(-1,2)),(fmpq(3),0,fmpq(10)),(1,4,1),(1,4,3)]:
            env=dict(t=t0,Y=y0,b=b0)
            assert not P.subs(env)
            print(env,z.subs(env),flush=True)
            if n==6 and not z.subs(env):
                mat=sp.Matrix([[sp.Rational(str(f.subs(env))) for f in row] for row in rows])
                print('rank', mat.rank(), 'kernel', [list(g) for g in mat.nullspace()],flush=True)
                if not y0:
                    print('Y derivative', z.derivative(2).subs(env), z.derivative(0).subs(env),flush=True)
        if n==5:
            f=norm(z)
            print('norm',len(f),list(f.degrees()),flush=True)
            assert f.degrees()[0]==0
            d=f.gcd(f.derivative(1)).gcd(f.derivative(2))
            u=f//d
            print('radical',len(u),list(u.degrees()),flush=True)
            g=u.gcd(norm(delta(u)))
            assert not divmod(Y*(Y+4)*(t*t-1),g)[1]
            print('invariant divisors',g.factor(),flush=True)
if __name__=='__main__':test()
