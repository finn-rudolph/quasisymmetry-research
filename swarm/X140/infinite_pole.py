"""Mixed branch without a sign assumption: test m' -> 1 at an infinite time pole.

Series in z=1/(sqrt(b)*m), after rescaling m' to approach one.
Coefficients are polynomials over Q[A]/(4A^2-19A+19) in C,D,h,b.
"""
import sys
from flint import fmpq_mpoly_ctx

ctx=fmpq_mpoly_ctx.get(('A','C','D','h','b'),'lex')
A,C,D,h,b=ctx.gens()
one=ctx.constant(1)
zero=ctx.constant(0)
relation=A*A-19*A/4+19*one/4
G=(9-2*A)/2

def red(f):
    return (f*one) % relation

def inv(q):
    q=red(q)
    p=q.derivative(0)
    conj=q+p*(19*one/4-2*A)
    d=red(q*conj)
    assert d and d.is_constant()
    return conj/d

def subst(q,k,p):
    return red(sum((ctx.from_dict({v[:k]+(0,)+v[k+1:]:c})*p**v[k]
                    for v,c in q.to_dict().items()),zero))

N=8
class Jet(list):
    def __init__(self,q=0):
        if not isinstance(q,list):
            q=[q]+[zero]*N
        super().__init__([red(p) for p in q])
        assert len(self)==N+1

    def __add__(self,q):
        if not isinstance(q,Jet): q=Jet(q)
        return Jet([p+t for p,t in zip(self,q)])
    __radd__=__add__
    def __neg__(self):
        return Jet([-p for p in self])
    def __sub__(self,q):
        return self+(-q)
    def __rsub__(self,q):
        return (-self)+q
    def __mul__(self,q):
        if not isinstance(q,Jet): return Jet([p*q for p in self])
        return Jet([sum((p*q[i-j] for j,p in enumerate(self[:i+1]) if p),zero)
                    for i in range(N+1)])
    __rmul__=__mul__
    def __truediv__(self,q):
        return self*inv(q)
    def inverse(self):
        q=inv(self[0])
        t=[q]
        for i in range(1,N+1):
            t.append(red(-q*sum((self[k]*t[i-k] for k in range(1,i+1)),zero)))
        return Jet(t)
    def dot(self):
        return Jet([i*p for i,p in enumerate(self)])

z=Jet([0,1]+[0]*(N-1))
z2=z*z
z4=z2*z2
z6=z4*z2

def equations(W,Y):
    U=W.inverse()
    v=2*Y*U+A
    def d(n,q):
        return v*(n*q-q.dot())
    X=d(2,W)*U/2
    X1=d(-1,X)
    Y1=d(2,Y)
    R=Y*Y+z6*b*X*X
    E=R+z2*W/4
    S=z6*b*(X*Y1-Y*X1)+(E+R)*Y
    a=-Y*(z4*b*(d(-2,X1)+2*X*X1)+W*X)+z4*b*X*d(1,Y1)+(z4*2*b*X*X+W/4)*Y1+z4*3*b*X
    P=z6*b*X1-2*Y*Y
    Q=Y1+2*X*Y
    H=2*E*E+z4*W*W/16-P*P-z6*b*Q*Q
    B=U*d(6,H*U)-2*z2*U*U*Y*a-3*z2*C+3*z*D/2+G/2+z6*b*(z*D+G)*U*U/2
    B=B-13*z2/8+2*R*U+z6*b*(2*X1*U+2*Y1*U*U+3*U*X*A)
    n=z2*h-6-(4*S+8*E*Y+2*z6*b)*U*U
    return (d(4,E)-W,
            z2*d(3,a)-W*(z2*C-z*D-G/2)+z6*b*G*U/2+R/2+W*Y*A,
            d(3,B)+3*n/4,
            d(6,S)-3*W*Y+3*z6*b*X-z2*a)

def derive():
    r=inv(1-A)
    w=red(r*r)
    y=r/2
    W,Y=Jet(w),Jet(y)
    dets=[]
    for i in range(1,N+1):
        q,t,_,_=equations(W,Y)
        m11=red(2*y*(4-i)+8*y*y*inv(w))
        m12=red(-8*y**3*inv(w)**2-1)
        m21=red(y+A*w)
        m22=red(G/2+A*y)
        dets.append(red(m11*m22-m12*m21))
        assert dets[-1]==(i-22)*A/8+(274-15*i)*one/32
        I=inv(dets[-1])
        Y[i]=red((m12*t[i]-m22*q[i])*I)
        W[i]=red((m21*q[i]-m11*t[i])*I)
    q,t,r,test=equations(W,Y)
    assert not any(q[:]+t[:]+test[:])
    print('PASS energy, a equation and definition. Pivots',dets)
    return r

def main():
    r=derive()
    assert not r[0]
    for i,k in [(1,2),(4,1),(2,3),(6,4)]:
        print('coefficient',i,r[i])
        val=red(-subst(r[i],k,zero)*inv(r[i].derivative(k)))
        print('forces',ctx.gens()[k],'=',val)
        r=[subst(t,k,val) for t in r]
        assert not r[i]
    assert not any(r[:8])
    print('coefficient 8',r[8])
    inv(r[8])
    print('PASS inconsistent at order eight')

if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
