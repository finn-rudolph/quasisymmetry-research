"""Referee calculations for the two successive limits in G and the
second comparison near pure T in P. Work over Q, including all guards.
"""
import sympy as sy
from Gscaled import Face
from compact import Chart
from hnormal import expr


def infinity():
    q=Face()
    q.cached()
    h,w,x,d,g,z=sy.symbols('h w x d g Z')
    # The signed jet multipliers at the second place, with the small
    # factor g kept as a free symbol. Extract leading powers of x by
    # scaling both jets in a common auxiliary variable.
    def at(mode):
        large,small=sy.Integer(2),g/2
        env={'x':x if mode!=2 else 0}
        for i in range(6):
            env['R'+str(i)],env['q'+str(i)]=large,small
            if mode==1:
                large*=(i+1)*x
                small*=(1-x)*h+(i-1)*x
            elif mode==2:
                large*=(1+i)*w
                small*=h+(i-1)*w
            else:
                large*=(w+i)*x
                small*=(i-w-h)*x
        # Every q-dependent coefficient is independent of Z.
        return [sy.expand(expr(q,q.F[name],env)) for name in 'QCMN']
    def require(fs,vs,goals,mp=None):
        basis=sy.groebner([f.subs(mp or {}) for f in fs],*vs,order='lex',domain=sy.QQ)
        for y in goals:
            assert not basis.reduce(sy.expand(y))[1]
    for mode in (1,2,3):
        polys=at(mode)
        assert all(not f.diff(g,2) and not f.diff(g,z) for f in polys)
        if mode==2:
            assert all(not f.diff(z) for f in polys)
        if mode==3:
            fs=[f.coeff(x,m) for m,f in enumerate(polys,2)]
            assert fs[0].subs(g,0)==d/3
            assert all(not f.subs({d:0,g:0}) and not f.diff(z) for f in fs)
            low=[f.coeff(x,m-1).subs({g:0,z:0,d:0}) for m,f in enumerate(polys,2)]
            require([a.subs(d,0)+b for a,b in zip(fs,low)],[h,w,g],[sy.S.One])
            assert sy.expand(fs[1]-g*(h-2)*(h+2*w)*(2*h-7)/4)==0
            assert sy.expand(fs[2].subs(h,2)+3*g*w*(w+2))==0
            print('III finite gx obstruction, C and M factors PASS')
        else:
            fs=polys
            require(fs,[x,d] if mode==1 else [w],[sy.S.One],{z:0,g:0})
        if mode==1:
            require(fs,[d,x,g],[(4*g+1)**2,x**2],{z:0,h:2})
            require([f.diff(g) for f in fs],[h,x],[3*h-2])
        elif mode==2:
            require(fs,[w,g],[(4*g+1)**2,(w*(w+1)*(w+2))**2],{z:0,h:2})
            require([f.diff(g) for f in fs],[h,w],[h,w+2])
        else:
            require(fs,[g,d,w],[g*w*(w+2)],{z:0,h:2})
            require([f.diff(g) for f in fs],[h,w],[h,w])
        print('G type',mode,'all three g limits PASS')
    # Large angular velocity when X=O(p), scaled lambda=1.
    # h here is the growth exponent of Dp/p over p.
    large,small=sy.Integer(2),g/2
    env={}
    for i in range(4):
        env['R'+str(i)],env['q'+str(i)]=large,small
        large*=(1+i*h)*w
        small*=(-1+i*h)*w
    assert sy.expand(expr(q,q.F['C'],env)).coeff(w,3)==2*g*h*h
    print('large angular rate C PASS')


def isolated():
    q=Chart('v')
    r,x,u,a,L,P,Z,M=sy.symbols('r x u a L P Z M')
    # Independent scaling on the open y chart. Eliminate c and m
    # at the outset and inspect the terms contributing after division.
    y,n=sy.symbols('y n')
    c=y*Z*r*r/n
    sub=dict(c=c,m=c*c/(1+u*u*r*r),n=n,ni=1/n,z=Z*r*r,x=r*x,u=r*u,a=r*a,
             b=r*r*sy.Symbol('B'),s=r**3*sy.Symbol('S'))
    def part(f,power):
        return sy.expand(expr(q,f,sub)).coeff(r,power)
    B,S=sy.symbols('B S')
    f=part(q.R,2)
    assert f.diff(B)==8
    b2=sy.expand(B-f/8)
    s2=part(q.field['s'],2)
    assert sy.expand(s2+5*x*x/2+13*x*a/2+5*Z)==0
    assert not part(q.R,3) and not part(q.field['s'],3)
    vs=(x,u,a,Z)
    flow=[sy.expand(part(q.field[j],order).subs(B,b2))
          for j,order in zip('xuaz',(2,2,2,3))]
    def lie(f):
        return sy.expand(sum(v*f.diff(t) for t,v in zip(vs,flow)))
    def obs(f,op):
        seq=[f]
        for i in range(6):
            seq.append(op(seq[-1]))
        return seq
    assert list(sy.groebner([f.subs(x,1) for f in obs(s2,lie)],u,a,Z,domain=sy.QQ))==[1]
    # delta x = x^2 - (a+ub)x + 2z + n^2 c^2 - z^2,
    # so all higher pieces vanish for x=z=0.
    assert not q.field['x'].subs(dict(x=0,z=0,c=0,m=0))
    pure={x:0,Z:0}
    assert flow[0].subs(pure)==flow[3].subs(pure)==0
    assert part(q.field['b'],3)==S-a*B
    s3=lie(b2)+a*b2
    residue=sy.expand((part(q.field['s'],4).subs({B:b2,S:s3})-lie(s3)).subs(pure))
    assert not residue.free_symbols-{u,a}
    print('isolated T quartic',residue)
    # Work in the actual polynomial ring, taking a monomial quotient
    # after each derivative, with constant M=r^2.
    monoms=[x*x,x*a,Z,M]
    drop=sy.groebner([j*k for j in monoms for k in (x,Z,M)],x,a,Z,M,u,domain=sy.QQ)
    def action(f):
        return drop.reduce(lie(f))[1]
    rows=obs(s2+M*residue,action)
    out=[]
    for f in rows:
        q0=sy.Poly(f,x,Z,M)
        px=q0.coeff_monomial(x)
        assert not px.subs(a,0)
        values=[q0.coeff_monomial(x*x),sy.cancel(px/a),q0.coeff_monomial(Z),q0.coeff_monomial(M)]
        assert not sy.expand(f-sum(v*m for v,m in zip(values,monoms)))
        out.append(values)
    mat=sy.Matrix(out)
    det=mat[:4,:].subs({u:1,a:0}).det()
    # The quotient kills x^2*a, so its L coefficient is defined at a=0.
    submat=mat[:,1:].subs(a,1)
    gcd=sy.gcd_list([submat[[0,1,i],:].det() for i in range(2,7)])
    print('second comparison det and gcd',det,gcd)
    assert det==-880588800 and gcd.is_Rational and gcd
    print('isolated T comparison PASS')


if __name__=='__main__':
    infinity()
    isolated()
