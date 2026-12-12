"""Simple pole of the time differential at an energy pole with zero shear."""
import sys
import flint as fl
import pole_time as pt
from pole_time import Jet

ctx=fl.fmpq_mpoly_ctx.get(('V','t','Y1','D','G'),'degrevlex')
V,t,Y1,D,G=ctx.gens()
zero,one=ctx.constant(0),ctx.constant(1)
C=D+G/2-8*V
pt.ctx,pt.zero,pt.one=ctx,zero,one
pt.N=5
z=Jet(1).shift(1)

def derive():
    X,U,Y=Jet(2),Jet(1),Jet(V)
    def deriv(f,j=0):
        # z^j d/dL (z^-j f)
        return 2*X*(j*f-f.dot())
    def rhs():
        r=X*X+Y*Y*t
        E=Jet(1)/4+z*r
        S=z*(X*deriv(Y)-Y*deriv(X))+(E+z*r)*Y
        A=deriv(S,1)-3*U*Y+3*z*X
        H=2*E*E+Jet(1)/16-z*z*((deriv(X)-2*t*Y*Y)*(deriv(X)-2*t*Y*Y)+t*(deriv(Y)+2*X*Y)*(deriv(Y)+2*X*Y))
        B=deriv(H,1)-2*z*t*Y*A-3*U*C+3*D*U*U/2+G*U*U*U/2+z*z*t*(D+G*U)/2
        B=B-13*U/8+2*U*z*r+2*U*z*deriv(X)+2*t*z*z*deriv(Y)
        n=6-6*U*U-t*z*(4*S+8*E*Y+2*z)
        return (deriv(U)-2*t*z*Y,
                deriv(E,1)-U,
                deriv(A,1)-C+U*D+G*(U*U+t*z*z)/2+z*r/2,
                deriv(B)+3*n/4)
    for j in range(1,pt.N+1):
        U[j]=rhs()[0][j]/(4*j)
        X[j]=-2*rhs()[1][j]
        if j==1:
            Y[j]=Y1
        else:
            Y[j]=-rhs()[2][j]/(4*(j-1)*(2+j))
    p,q,r,s=rhs()
    assert not any(p[:]+q[:]+r[:1]+r[2:]+s[:1])
    print('PASS recurrence through',pt.N)
    print('a compatibility',r[1])
    print('B condition',s[1])
    print('B2',s[2])
    return r[1],s[1:]

def main():
    eq,obs=derive()
    def substitute(f,i,p,q):
        deg=int(f.degrees()[i])
        return sum((ctx.from_dict({a[:i]+(0,)+a[i+1:]:c})*p**a[i]*q**(deg-a[i])
                    for a,c in f.to_dict().items()),zero)
    guard=V*(48*V+1)
    def change(f):
        return substitute(substitute(f,1,64*one,guard),3,12*V+one/16-G,one)
    assert not change(eq) and not change(obs[0])
    polys=[change(p) for p in obs[1:]]
    quad=2048*V**2-288*V-7
    exceptional=[(192*V+7)*guard,(64*V+1)*(384*V+5)*(48*V+1)**2*(192*V+7)**2*V**3]
    pivots=[2*one,12*V+one/16]
    for i,k in [(0,2),(1,4)]:
        f=polys[i]
        assert f.degrees()[k]==1
        denom=f.derivative(k)
        num=ctx.gens()[k]*denom-f
        print('pivot',k,denom)
        assert denom==[-16,16384][i]*exceptional[i]
        common=num.gcd(denom)
        print('gcd',common)
        assert not (guard**3 % common)
        assert denom.gcd(quad).is_constant()
        assert not (num-denom*pivots[i])%quad
        polys=[substitute(p,k,num,denom) for p in polys]
    f=polys[2].gcd(polys[3])
    expected=(192*V+7)*quad*(48*V+1)**4*V**7
    assert f==expected/expected.leading_coefficient()
    print("gcd through 5",f)
    print("PASS remaining quadratic",quad,"forces Y1=2, G=12V+1/16")

if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
