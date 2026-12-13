"""Single serial run of the independent X160 referee checks."""
from disk import equations, det
from scaling import Weights
from conic import test
from timepole import verify

def critical(w,rows):
    # The (b,s)=(1,2) initial monomial at R=1, Z0 normalized to 1.
    # Linearize in P and 2 P Q. u^2 measures comparability of the two jets.
    # The u^2 coefficient is the new K^6 source in critical.md.
    u,e,R,a,b,t=w.get('u e Ac a1 b1 d1')
    p,q=w.one,-w.one/96
    dp,dq=a,b/2+a/96
    env=dict(S=1-e,A=w.one,F=w.zero,T=w.zero)
    for i in range(8):
        env['P'+str(i)]=p+t*dp
        env['Q'+str(i)]=q+t*dq
        h,j=-2*(i+1),6-2*i
        dp,dq=(R+h)*dp+a*h*p,(R+j)*dq+a*j*q
        p,q=h*p,j*q
    def diff(p,key):
        return p.derivative(w.names.index(key))
    mat=[]
    for name in 'QCM':
        y=w.move(rows[name].subs(dict(z=0,v=0)),w.names,env)
        assert not y.subs(dict(u=0,d1=0))
        var=diff(y,'d1').subs(dict(u=0,d1=0))
        source=diff(diff(y,'u'),'u').subs(dict(u=0,d1=0))/2
        mat.append((diff(var,'a1'),diff(var,'b1'),source))
    assert [m[2] for m in mat]==[-w.one/72,w.one/48,-w.one/24]
    minor=mat[0][0]*mat[1][1]-mat[0][1]*mat[1][0]
    assert minor==R**2*(R+4)*(R**2+2*R-16)/36
    aug=det(*mat).subs(dict(Ac=8))
    assert aug==-512*w.one/9
    print('Critical determinant from the (1,2) face',aug)

if __name__=='__main__':
    try:
        if not __debug__:
            raise RuntimeError('Assertions must be enabled.')
        r,source=equations()
        w=Weights(r)
        rows=w.rows(source)
        w.compare(rows,source)
        critical(w,rows)
        for d0 in (0,1): test(w,rows,d0)
        verify(r,source)
        print('All referee checks passed.')
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
