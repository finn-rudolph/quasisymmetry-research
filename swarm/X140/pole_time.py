"""Reproduce the finite-pole contradiction in arclength, bypassing (34).

Assume (33), scale bM=1 and set h=M^-2, V=M*y(0), G=g*M^3.
Series are in t, the primitive of the arclength differential, and truncated
mod t^(N+1). Dots denote t d/dt. The names E, A and S in this code denote
t*E, t*M*a and t*M*S, respectively. X=t*x, Y=M*y, Q=-t^2/(4*u), Z=1/Q.
"""
import sys
import flint as fl

ctx = fl.fmpq_mpoly_ctx.get(("A1", "S1", "E1", "V", "G", "h"), "degrevlex")
A1, S1, E1, V, G, h = ctx.gens()
zero = ctx.constant(0)
one = ctx.constant(1)
C = 8*V + fl.fmpq(1,8) - G/2
D = 24*V + 1 - G
N = 10

class Jet(list):
    def __init__(self, a=0):
        if isinstance(a, list):
            super().__init__(a)
        else:
            super().__init__([one*a] + [zero]*N)
        assert len(self)==N+1

    def __add__(self, b):
        if not isinstance(b, Jet):
            b = Jet(b)
        return Jet([p+q for p,q in zip(self,b)])

    __radd__ = __add__

    def __neg__(self):
        return Jet([-p for p in self])

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return (-self) + b

    def __mul__(self, b):
        if not isinstance(b, Jet):
            return Jet([p*b for p in self])
        return Jet([sum((p*b[j-i] for i,p in enumerate(self[:j+1]) if p), zero)
                    for j in range(N+1)])

    __rmul__ = __mul__

    def __truediv__(self, d):
        return self*fl.fmpq(1,d)

    def dot(self):
        return Jet([j*p for j,p in enumerate(self)])

    def shift(self, k):
        assert k>=0 and k<=N
        if not k: return self
        return Jet([zero]*k + self[:N+1-k])


def derive(order=8):
    global N
    N = order+2
    t = Jet(1).shift(1)
    Q = Jet(1)
    Z = Jet(1)
    X = Jet(-1)
    U = Jet(1)
    Y = Jet(V)
    E = Jet(4)
    S = Jet(12*V)
    A = Jet(4*(C-D-G/2) + fl.fmpq(1,2) - 8*V)

    def rhs():
        return [
            (E-Y*Y*h*t)*t + Q - X*X, 2*(1+X)*Q - Q.dot(),
            1-Q*Z, 2*t - (Z*Y*h).shift(3)/2 - U.dot(),
            X*Y.dot()+(X-X.dot()+2*t*E+Q)*Y - t*S,
            E-4*U*Q-E.dot(),
            A-4*Q*(Jet(C)-U*D-(U*U+(Z*Z*h).shift(4)/16)*G/2)
                -(t*E+Q)/2+8*Q*Y-A.dot(),
            S+t*A-12*Q*U*Y-3*t*X-S.dot()]

    for j in range(1,N+1):
        # Solve the 2 x 2 linear block, then scalar equations.
        p,q = [r[j] for r in rhs()[:2]]
        Q[j] = (q-p)/(j+1)
        X[j] = (-p-Q[j])/2
        Z[j] = rhs()[2][j]
        U[j] = rhs()[3][j]/j
        Y[j] = rhs()[4][j]/j
        if j==1:
            E[j], A[j], S[j] = E1, A1, S1
        else:
            E[j], A[j], S[j] = [r[j]/(j-1) for r in rhs()[5:]]
    for k,r in enumerate(rhs()):
        for j,f in enumerate(r):
            if f:
                raise ArithmeticError(("nonzero arclength residual",k,j,f))
    p = X.dot()-X-2*(Y*Y*h).shift(2)
    q = Y.dot()+2*X*Y
    H = 2*(E*E).shift(2)+Q*Q-p*p-(q*q*h).shift(2)
    # B is t times calligraphic B of (31), dropping -k0. The omitted
    # h0/M in n'/M can affect only coefficient zero of the final residual.
    B = (Z*((Z*H).dot()-2*Z*H)/16
         + (Z*Z*(Y.dot()-Y*A)*h).shift(4)/8
         + t*(-3*U*C+(3*U*U*D+U*U*U*G)/2
               + ((U*G+D)*Z*Z*h).shift(4)/32 - 13*U/8
               - U*Z*(t*E+Q+X.dot()-X)/2 - 3*t*Z*X/2))
    DN = -6*U*U-(Z*Z*(4*S+8*E*Y+2*t)*h).shift(3)/16
    R = B.dot()-B+(3*DN).shift(2)/4
    assert R[0]==R[1]==0
    return R[2:]


def main():
    vals = derive()
    print('PASS arclength recurrence through', N)
    for j,p in enumerate(vals):
        print(j,len(p),p.degrees())
        if 1<=j<=4: print(p)
    print('Done.')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
