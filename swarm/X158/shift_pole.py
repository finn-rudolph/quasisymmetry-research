"""The t pole with M=-2 and Y=-8, Gamma=1/4. Angular regular equations."""
from shift_angle import sp,setup


def system():
    S,V=setup()
    a,q,l,t,y,c,B,H,x=V
    w={B:2*y+8*a,H:sp.Rational(1,4)}
    S={k:sp.expand(v.subs(w)) for k,v in S.items()}
    rate=q*(1-x)
    f=[S['a'],l-(a-q)*q+q*rate,2*(1-a)*y,2*c-2-c*rate,-2*rate*x]
    z=[a,q,y,c,x,l]
    r=[1,3,-8,-2,0,-15]
    base=dict(zip(z,r))
    g=[S['l']+x*l*rate,S['R'],S['N']]
    assert all(p.subs(base)==0 for p in f+g)
    u=sp.Symbol('h')
    mat=sp.Matrix(f+g).jacobian(z).subs(base)
    mat[:5,:5]+=u*sp.eye(5)
    print('indicial -h, columns a,q,Y,c,x,l')
    print(mat,flush=True)
    d1=sp.factor(mat[:6,:].det())
    d2=sp.factor(mat[[0,1,2,3,6,7],:].det())
    assert sp.expand(d1-4*(u-6)*(u-3)*(u-1)**2)==0
    vals=[(-5*d2/192).subs(u,i) for i in (1,3,6)]
    assert vals==[112,-3600,-36288]
    print('first six rows',d1)
    print('first four rows and last two',d2)
    print('second determinant times -5/192 at 1,3,6',vals)
    assert sp.gcd(d1,d2)==1
    print('No indicial root')


if __name__=='__main__':
    system()
