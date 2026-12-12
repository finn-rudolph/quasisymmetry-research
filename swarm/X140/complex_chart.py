"""Complex coordinates with rational real coefficients for (30) and (31)."""
import sympy as s
import sys

u, z, Z, l, h, f = state = s.symbols("u z Z l h f")
B, al, C, d, G, H0, k0 = s.symbols("B al C d G H0 k0")
# m=i M, alpha=i al, b=-i B, g=i G, c=i C, n=i N, S=-i T, a=-i A
x = (z+Z)/2
Y = (z-Z)/2
r = z*Z
w = 1/u
E = r+w/4
M = l*u/B
T = h*r-l/2
A = f+l*h
U = C-d*M-G*(u**2-M**2)/2+B*(u*r/2+al*Y)
du = -2*x*u
dz = s.expand(r-E*z/Z+h*z)
dZ = s.expand(r-E*Z/z+l/z-h*Z)
dl = s.expand(2*x*l+B*(al/u-2*Y))
dh = s.expand((A+3*l*Y-3*B*x+dl/2-h*(l-w*x/2))/r)
df = s.expand(-w*U-dl*h-l*dh)
dN = H0-6*B*M**2+u*u*(4*T+8*E*Y+2*B)
motion = (du,dz,dZ,dl,dh,df)


def D(q):
    return s.expand(sum(s.diff(q,v)*vel for v,vel in zip(state,motion)))


H = s.expand(2*E**2+h*h*r-h*(l+w*Y/2)+w*l*z/(4*r))
P = k0-3*C*M+3*d*M**2/2-G*M**3/2
calB = s.expand(u*(D(u*H)+2*u*Y*A)-P+(d-G*M)*u**2/2
                +B*(-13*M/8+2*M*u*r+2*u*M*D(x)-2*u*u*D(Y)+3*al*u*x))
R = s.expand(D(calB)+3*B*dN/4)


def check(q, label):
    ans=s.expand(q)
    if ans != 0:
        raise ValueError((label,ans))
    print('PASS',label,flush=True)


def check_all():
    check(D(M)-al+2*u*Y,'M')
    check(D(E)-l,'E')
    check(x*D(Y)-Y*D(x)+(E+r)*Y-T,'S')
    check(D(T)-(A+3*l*Y-3*B*x),'a definition')
    check(D(A)+w*U,'a evolution')
    p=D(x)+2*Y**2
    Q=D(Y)+2*x*Y
    check(H-(2*E**2+w**2/16-p**2+Q**2),'H')
    rem=s.Poly(s.expand(R/u**2-2*f*f/r-2*f*l**2/r**2+r*(z-Z)*h**3),h,f,l)
    allowed=[h*h*l,h*h,h*f,h*l**2,h*l,h,f*l,f,l**3,l*l,l,1]
    assert set(rem.monoms()) <= {s.Poly(t,h,f,l).monoms()[0] for t in allowed}
    print('PASS all monomials and three leading coefficients in (39)')


def pieces(q,vars):
    for mon,cf in s.Poly(q,*vars).terms():
        print(mon,s.factor(cf),flush=True)


def main():
    check_all()
    print('h prime',s.factor(dh))
    print('f prime')
    pieces(df,(h,f,l))
    print('B')
    pieces(calB,(h,f,l))
    print('R')
    pieces(R,(h,f,l))
    print('Done.')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        print('INCOMPLETE:',exc,file=sys.stderr)
        sys.exit(3)
