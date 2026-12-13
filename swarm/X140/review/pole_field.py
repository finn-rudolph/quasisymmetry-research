"""Rebuild the finite pole from unregularized Laurent expressions in (30),(31).
Hold y*m(0) as the torsion variable, alpha=2M, b=1/M, h=M^-2.
No imported recurrence. Compare the resulting polynomials to the arclength
elimination input only after the defining and compatibility checks.
"""
import sys
from flint import fmpq_mpoly_ctx as Ring, fmpq as Q
ring = Ring.get(('A1','S1','E1','V','G','h'), 'degrevlex')
a0,s0,e0,V,G,h = ring.gens()
zero = ring.constant(0)
C = 8*V+Q(1,8)-G/2
D = 24*V+1-G

# Raw coefficients t^j. The most singular intermediate below is t^-4.
# No term lost above +18 can feed orders <= 7.
class Laurent(dict):
    def __init__(self, value):
        if not isinstance(value,dict):
            value = {0:value}
        super().__init__((j,zero+c) for j,c in value.items() if c and j<=18)
    def __missing__(self,j): return zero
    def __neg__(self): return Laurent({j:-c for j,c in self.items()})
    def __add__(self,r):
        r=Laurent(r)
        return Laurent({j:self[j]+r[j] for j in self.keys()|r.keys()})
    __radd__=__add__
    def __sub__(self,r): return self+(-Laurent(r))
    def __rsub__(self,r): return -self+r
    def __mul__(self,r):
        out={}
        for j,c in Laurent(r).items():
            for i,f in self.items():
                if i+j<=18: out[i+j]=out.get(i+j,zero)+c*f
        return Laurent(out)
    __rmul__=__mul__
    def __pow__(self,n):
        if n==0: return Laurent(1)
        if n<0: raise ValueError('use reciprocal')
        return self*(self**(n-1))
    def __truediv__(self,n): return self*Q(1,n)
    def reciprocal(self):
        start=min(self)
        inv=Laurent({-start:1/self[start]})
        for j in range(1,15):
            inv[j-start]=-(self*inv)[j]/self[start]
        return Laurent(inv)
    def d(self): return Laurent({j-1:j*c for j,c in self.items()})

def derive():
    # Given x=w'/2w, solve directly for w, m/M and My by using
    # the energy, the torsion contribution to S and the two moments.
    w=Laurent({-2:-4})
    x=Laurent({-1:-1})
    Y=Laurent(V)
    m=Laurent(1)
    E=Laurent({-1:4,0:e0})
    S=Laurent({-1:12*V,0:s0})
    a=Laurent({-1:4*(C-D-G/2)+Q(1,2)-8*V,0:a0})
    def equations():
        u=w.reciprocal()
        r=x*x+h*Y*Y
        return (w.d()-2*x*w,E-r-w/4,m.d()-2-2*h*u*Y,
                S-x*Y.d()+Y*x.d()-(E+r)*Y,E.d()-m*w,
                S.d()-a-3*(w*m*Y-x),
                a.d()-w*(C-D*m-G*(m*m+h*u*u)/2-2*Y)+r/2)
    # First two rows give i*dw+8*dx and -dw/4+2*dx.
    # Row four has pivot i since x ~ -1/t and x' ~ r ~ t^-2.
    for i in range(1,12):
        r=equations()
        w[i-2]=(4*r[1][i-2]-r[0][i-3])/(i+1)
        x[i-1]=(w[i-2]/4-r[1][i-2])/2
        m[i]=-equations()[2][i-1]/i
        Y[i]=-equations()[3][i-2]/i
        sol=equations()
        if i>1:
            for unknown,eq in zip([E,S,a],sol[4:]):
                unknown[i-1]=-eq[i-2]/(i-1)
    for i,q in enumerate(equations()):
        bad=[j for j in q if j<=8]
        if bad: raise ArithmeticError(i,bad,min(bad),q[min(bad)])
    print('PASS unregularized field definitions, m, energy, S and a through t^8')
    u=w.reciprocal()
    H=2*E*E+w*w/16-(x.d()-2*h*Y*Y)**2-h*(Y.d()+2*x*Y)**2
    B=u*((u*H).d()-2*h*u*Y*a)-3*C*m+3*D*m*m/2+G*m**3/2
    B+=h*(D+G*m)*u*u/2-13*m/8+2*m*u*(x*x+h*Y*Y+x.d())+2*h*u*u*Y.d()+6*u*x
    dn=-6*m**2-h*u*u*(4*S+8*E*Y+2)
    return B.d()+3*dn/4

def main():
    raw=derive()
    import pole_time
    other=pole_time.derive(7)
    for j in range(1,8):
        if raw[j].to_dict()!=other[j].to_dict(): raise ArithmeticError(j)
        print('PASS residual',j,len(raw[j]),'terms')
    print('PASS all seven polynomials used by pole_tri')
if __name__=='__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        print('INCOMPLETE')
        sys.exit(3)
