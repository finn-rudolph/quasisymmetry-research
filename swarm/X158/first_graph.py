"""Invariant graphs and the exceptional zero of b in the finite F chart."""
from first_p import First,expr,sp


def graphs():
    q=First('u')
    q.section(False,'N')
    y,t,a,b,s,U,F=[q.g[k] for k in q.vars]
    V=q.FF
    def test(data):
        def sub(f):
            return q.map(f,**data)
        for k,h in data.items():
            assert not sub(V[k]-q.D(h,V)),(k,sub(V[k]-q.D(h,V)))
        return sub
    P=(b-2*t)**2-(3*y*y+16*y+32)*t*t/16+(y+4)**2/8
    q0=4*b+t*y
    s0=(y/4-2)*b-t*(y*y/16+y)
    assert q.D(a+y/4,V)==(2-3*a+b*t)*(a+y/4)
    sub=test(dict(a=-y/4,s=s0,u=q.zero))
    assert sub(q.D(P,V))==(2*b*t+y)*P
    assert sub(q.D(q0,V))==(b*t+y/4-2)*q0
    assert sub(q.R0)==(4*t*b+y+16)*(q0*F-16*P)/16
    assert not divmod(sub(q.N0),q0*F-16*P)[1]
    print('angular graph, quartic, quintic pass')
    da=4*a-2*a*a+y/2
    sub=test(dict(v=q.one,b=2+a,s=da-2*(2+a),u=q.zero,z=24*(a+y/4)))
    assert sub(V['a'])==da
    assert not sub(q.R0) and not sub(q.N0)
    print('second graph pass')
    sub=test(dict(v=q.one,a=-y/4,b=2*q.one,s=-4-y/2,u=q.zero,z=q.zero))
    assert not sub(q.R0) and not sub(q.N0)
    print('B2 line pass')
    sub=test(dict(y=-4*q.one,a=q.one,s=3*(t-b),u=q.zero,z=4*(b-3*t)))
    assert not sub(q.R0) and not sub(q.N0)
    print('B3 graph pass')
    sub=test(dict(y=-4*q.one,a=q.one,s=q.zero,b=t,u=q.zero,z=q.g['c']*t))
    assert not sub(q.R0) and not sub(q.N0)
    print('B1 line with arbitrary first amplitude pass')


def isolated():
    q=First('u')
    q.section(False,'H')
    vs=q.vars
    y,t,a,b,s,U,F=[q.g[k] for k in vs]
    data=dict(y=0,v=sp.I,a=0,b=0,s=0,u=0,z=0)
    M=sp.Matrix([[expr(q,f.derivative(q.idx[k]),data) for k in vs]
        for f in [q.FF[k] for k in vs]+[q.R0,q.N0]])
    print('zero at i matrix',M,flush=True)
    print('spectrum',sp.factor(M[:7,:].charpoly().as_expr()))
    print('positive',[(l,list((M-l*sp.eye(9,7)).nullspace()))
        for l in M[:7,:].eigenvals() if l>0])
    print('R at rest',q.R0.subs(dict(a=0,v=0,b=0,s=0)),flush=True)


if __name__=='__main__':
    graphs()
    isolated()
