"""Local Laurent equations at a pole of curvature for the mixed branch.

Exploratory. Uses rho=sqrt(-4u), v=d rho/dL -> 1.
Normalize b*M=1 where M=m(0), alpha=2M.
h=M^{-2}, G=g M^3=alpha*g/(2*b^2), C=c M, D=d M^2.
Y=M*y, U=m/M, Sigma=M*S, A=M*a.
"""
import sys
import flint as fl

ctx = fl.fmpq_mpoly_ctx.get(("A0", "S0", "E0", "C", "G", "h"), "degrevlex")
A0,S0,E0,C,G,h = ctx.gens()
Z = ctx.constant(0)
ONE = ctx.constant(1)
D = 3*C+G/2+fl.fmpq(5,8)
Y0 = (8*C+4*G-1)/64
BOUND = 14


class Series(dict):
    def __init__(self, data):
        if isinstance(data, dict):
            super().__init__({i:v for i,v in data.items() if v and i <= BOUND})
        else:
            super().__init__({0: ONE*data} if data else {})

    def __missing__(self, key):
        return Z

    def __add__(self, rhs):
        rhs = to_series(rhs)
        return Series({i:self[i]+rhs[i] for i in self.keys()|rhs.keys()})

    __radd__ = __add__

    def __sub__(self, rhs):
        return self+(-to_series(rhs))

    def __rsub__(self, lhs):
        return -self+lhs

    def __neg__(self):
        return Series({i:-v for i,v in self.items()})

    def __mul__(self, rhs):
        rhs = to_series(rhs)
        out = Series(0)
        for i,a in self.items():
            for j,b in rhs.items():
                if i+j <= BOUND:
                    out[i+j] = out[i+j]+a*b
        return Series(out)

    __rmul__ = __mul__

    def __truediv__(self, k):
        return self*fl.fmpq(1,k)

    def __pow__(self, k):
        if k < 0 and len(self)==1:
            (a,coef), = self.items()
            if coef==1:
                return Series({a*k:ONE})
        assert k>=0
        acc = Series(1)
        for _ in range(k):
            acc = acc*self
        return acc

    def d(self):
        return Series({i-1: i*a for i,a in self.items() if i})

    def inv1(self):
        assert self[0]==1 and min(self)==0
        out = Series(1)
        for k in range(1,BOUND+1):
            out[k] = -sum(a*out[k-i] for i,a in self.items() if 0<i<=k)
        return Series(out)


def to_series(f):
    return f if isinstance(f,Series) else Series(f)


def generate(limit=8):
    global BOUND
    BOUND = limit+6
    t = Series({1:ONE})
    v = Series(1)
    E = Series({-1:4*ONE, 0:E0})
    U = Series(1)
    Y = Series(Y0)
    Sigma = Series({-1:12*Y0,0:S0})
    A = Series({-1:4*(C-D-G/2)+fl.fmpq(1,2)-8*Y0, 0:A0})
    for i in range(1,limit+5):
        # Determine Y_i, v_i, U_i from earlier powers.
        Y[i] = ((2*t*E+t**2*E.d()/2)*Y-t*Sigma-t**2*E*Y.d())[i-1]/i
        v[i] = (t**2*(E-Y**2*h)-v**2)[i]/2
        iv = v.inv1()
        U[i] = (iv*(2-t**2*Y*h/2))[i-1]/i
        E_rhs = -4*t**-2*U*iv
        A_rhs = iv*(-4*t**-2*(C-U*D-(U**2+t**4*h/16)*G/2)
                    -(E+t**-2)/2+8*Y*t**-2)
        S_rhs = iv*(A-12*U*Y*t**-2)+3*t**-1
        if i==1:
            assert E_rhs[-1]==0 and A_rhs[-1]==0 and S_rhs[-1]==0
        else:
            E[i-1] = E_rhs[i-2]/(i-1)
            A[i-1] = A_rhs[i-2]/(i-1)
            Sigma[i-1] = S_rhs[i-2]/(i-1)
    u = -t**2/4
    x = -v*t**-1
    r = E+t**-2
    p = v*x.d()-2*Y**2*h
    q = v*Y.d()+2*x*Y
    H = 2*E**2+t**-4-p**2-q**2*h
    # Omit k0 (additive). N=n/M, H0=h0/M is also additive in N'.
    B = (u*(v*(u*H).d()-2*u*Y*A*h)
         -(3*U*C-3*U**2*D/2-U**3*G/2) + (U*G+D)*u**2*h/2
         -(13*U)/8+2*U*u*r+2*u*U*v*x.d()+2*u**2*v*Y.d()*h+6*u*x)
    Dn = -6*U**2-u**2*(4*Sigma+8*E*Y+2)*h
    R = v*B.d()+3*Dn/4
    # Direct equation residual checks using the other definitions.
    tests = dict(norm=v**2-1-t**2*(E-h*Y**2),
                 mu=U.d()*v-(2-t**2*Y*h/2), energy=E.d()*v+4*U*t**-2,
                 S=Sigma-(x*v*Y.d()-Y*v*x.d()+(E+r)*Y),
                 definition=A-(v*Sigma.d()+12*U*Y*t**-2-3*v*t**-1),
                 first=v*A.d()+4*t**-2*(C-U*D-(U**2+t**4*h/16)*G/2)
                 +r/2-8*Y*t**-2)
    for label,resid in tests.items():
        wrong = [(i,val) for i,val in resid.items() if i<=limit]
        if wrong:
            raise ArithmeticError((label,wrong[0]))
    return {j:R[j] for j in range(-2,limit+1)}


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--limit',type=int,default=8)
    ap.add_argument('--print-to',type=int,default=4)
    cfg = ap.parse_args()
    vals = generate(cfg.limit)
    print('PASS equations through',cfg.limit)
    for i,F in vals.items():
        print(i, 'terms', len(F), 'degrees', F.degrees(), flush=True)
        if i<=cfg.print_to:
            print(F,flush=True)
    print('Done.')


if __name__=="__main__":
    try:
        main()
    except Exception as exc:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE:', exc, file=sys.stderr)
        sys.exit(3)
