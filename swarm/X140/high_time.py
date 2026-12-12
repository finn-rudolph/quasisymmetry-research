"""An energy pole over a higher time pole with zero shear and m -> M nonzero.
First two orders, at which the x^2 and other t-terms cannot yet contribute.
"""
import sys
import flint as fl
import pole_time as pt
from pole_time import Jet

ctx=fl.fmpq_mpoly_ctx.get(('C','D','G','Yj','Wj'),'degrevlex')
C,D,G,Yj,Wj=ctx.gens()
zero,one=ctx.constant(0),ctx.constant(1)
pt.ctx,pt.zero,pt.one=ctx,zero,one
pt.N=2
z=Jet(1).shift(1)
U=1-49*z
L=fl.fmpq(1,147)
K=6*L*L

def inverse(f):
    q=Jet(1)
    assert f[0]==1
    for i in range(1,pt.N+1):
        q[i]=-(q*f)[i]
    assert not any(f*q-1)
    return q

def derive():
    W,Y=Jet(1),Jet(1)
    def rhs():
        I=inverse(W)
        v=Y*I
        def d(j,q):
            return v*(j*q-q.dot())
        X=d(5,W)*I/2
        R=Y*Y
        E=R+3*z*W/2
        S=(E+R)*Y
        A=W*(d(3,Y)/4-X*Y)
        H=2*E*E+9*z*z*W*W/4-4*R*R
        B=d(7,H*I)*I/36-z*Y*A*I*I/3+U*R*I/3+z*(-3*C*U+3*D*U*U/2+G*U*U*U/2-13*U/8)
        n=164*one/27-6*U*U-49*z*(4*S+8*E*Y)*I*I/12
        test=d(9,S)-18*U*W*Y-6*z*A
        return (d(6,E)-6*W*U,
                d(7,A)-147*z*W*(C-D*U-G*U*U/2)+49*R/4,
                d(1,B)+3*n/4,
                test)
    for j in range(1,pt.N+1):
        Y[j],W[j]=Yj,Wj
        q,t,_,_=rhs()
        a,b,c,d=18-2*j,-12,j*j+7*j-49,49+14*j-2*j*j
        f,g=q[j]-a*Yj-b*Wj,4*t[j]-c*Yj-d*Wj
        assert not any(h.derivative(k) for h in (f,g) for k in (3,4))
        det=a*d-b*c
        assert det==4*j**3-52*j**2+238*j+294
        Y[j]=(b*g-d*f)/det
        W[j]=(c*f-a*g)/det
    p,q,r,s=rhs()
    assert not any(p[:]+q[:]+s[:]+r[:1])
    print('PASS recurrence through',pt.N)
    return r[1:]

def main():
    obs=derive()
    def sub(f,i,p):
        return sum((ctx.from_dict({a[:i]+(0,)+a[i+1:]:c})*p**a[i]
                    for a,c in f.to_dict().items()),zero)
    for i in range(1):
        f=obs[i]
        print('constraint',i+1,f)
        den=f.derivative(i)
        assert den and den.is_constant()
        num=ctx.gens()[i]*den-f
        val=num/den
        print('forces',ctx.gens()[i],'=',val)
        obs=[sub(p,i,val) for p in obs]
    assert not obs[0]
    print('order 2 obstruction',obs[1])
    assert obs[1]==-40058047*one/8
    print('PASS inconsistent at order two')

if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
