"""Complex large reciprocal velocity chart, exploratory algebra."""
import sympy as sym
import rankone_system as rs
from rankone_system import u,m,x,y,S,a,b,al,c,d,g,h0,k0,n
I=sym.I
E,z,v,W,h,A,N,t=sym.symbols("E z v W h A N t")
r=E-1/(4*u)
def chart(f):
    tmp=sym.cancel(f.subs({m:z+I*u,x:(v+r/v)/2,y:(v-r/v)/(2*I),S:h-3*I*b*z/(2*u),
                                   a:A+I*b*al/(2*u),n:N-2*I*u*u*E}))
    return sym.cancel(tmp.subs(v,W*u*r))

def coeffs(f):
    tmp=sym.Poly(sym.expand(f.as_numer_denom()[0]),W)
    dn=sym.factor(f.as_numer_denom()[1])
    return [(deg,sym.factor(sym.cancel(cf/dn))) for (deg,),cf in tmp.terms()]

if __name__ == "__main__":
    import sys
    try:
        for label,var in [('u',u),('z',m-I*u),('E',rs.E),('W',1/(u*(x-I*y))),
                          ('h',S+3*I*b*(m-I*u)/(2*u)),('A',a-I*b*al/(2*u)), ('N',n+2*I*u*u*rs.E)]:
            print(label, chart(rs.D(var)))
        for label,val in [('B',rs.B+3*b*n/4),('R',rs.constraint())]:
            print(label)
            sub=chart(val)
            for deg,cf in coeffs(sub):
                print(deg,cf)
    except Exception as exc:
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
