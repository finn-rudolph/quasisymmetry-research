"""Exact local and leading-order checks for the shear files of X144."""
import sympy as sp

def check(expr):
    ans = sp.cancel(expr)
    assert ans == 0, ans

def radial():
    # General oriented point frame with W vertical and A in the first
    # direction. V_t, V_theta = U_t, U_theta arbitrary subject to b_t=0.
    L,r,b,w,wx,ws = sp.symbols('L r b w wx ws')
    W = sp.Matrix([0,0,r])
    A = sp.Matrix([L,0,0])
    N = sp.Matrix([0,-1,0])
    d = 1+w*b
    V,U = (W-w*A)/d,(A+b*W)/d
    h = r**2/d
    def vec(s):
        return sp.Matrix(sp.symbols(s+'0:3'))
    P,S,D = vec('p'),vec('s'),vec('d')
    S[2] = b*P[2]-L*(P[0]+w*S[0])/r
    def derivative(Vi,Ui,wi):
        Wi = Vi+w*Ui+wi*U
        bi = sp.cancel((A.dot(Wi)+W.dot(Ui-b*Vi))/h)
        Ai = Ui-b*Vi-bi*V
        # Differentiate orthogonality to W and A, and unit length.
        Ni = -A*N.dot(Ai)/L**2-W*N.dot(Wi)/r**2
        return bi,Ai,Ni
    bt,At,Nt = derivative(P,S,0)
    bs,As,Ns = derivative(S,D,ws)
    check(bt)
    v,vt,vs,e,et,es,q,qt,qs = sp.symbols('v vt vs e et es q qt qs')
    Xxt = vt*V+v*P+et*A+e*At+qt*N+q*Nt
    Xxs = vs*V+v*S+es*A+e*As+qs*N+q*Ns
    bx = (A.dot(Xxt+w*Xxs+wx*U)+W.dot(Xxs-b*Xxt))/h
    rhs = (vs-b*vt+L**2/h*(et+w*es+(w**2*bs-ws)*e/d
                            -w*(vt+w*vs)/d+wx/d)
           -2*q/h*N.dot(At+w*As))
    check(bx-rhs)
    print("radial-shear (4) passed, arbitrary point jets with b_tau=0")

def force():
    # Coordinates tau, x, theta. dA_{ij} = partial_i A_j-partial_j A_i.
    R,H,k,g,rho,h,b,bx,bt,vt,vs = sp.symbols('R H k g rho h b bx bt vt vs')
    Rx = -g*H/R
    w = g*rho/(R*k)
    D = sp.Matrix([1,0,w])
    a,b1,c = R*vt-Rx,R*bt,R*bx+Rx*b-R*vs
    dA = sp.Matrix([[0,a,b1],[-a,0,c],[-b1,-c,0]])
    iD = D.T*dA
    check(iD[2]-R*bt)
    check(iD[0]+w*R*bt)
    # Deleting time derivatives and replacing h, vs by means is linear.
    check((-R/g*(iD[1]-g*h/R)).subs(vt,0)-
          (h-H+rho/k*(R*bx+Rx*b-R*vs)))
    print("force contraction, sign, and mean (3) passed")

def mean():
    k,C,K,L,D,Y,E,T,H,b,g,n = sp.symbols('k C K L D Y E T H b g n')
    a = g/C
    bx = k*L+a/(k*K)+g*T  # b_x - partial_theta mean(v)
    # Degree n variation of b_x, degree n+1 variation of mean(h).
    dbx = L-(n+1)*a/(k**2*K)
    dh = D/(n+1)-a*Y/k**2
    dmean = dh+(dbx/k-(bx-g*H*b)/k**2)/C
    multiplier = D/(n+1)-a*Y/k**2-(n+2)*a/(C*k**3*K)-g/(C*k**2)*(T-H*b)
    check(dmean-multiplier)
    first = k*D+a*Y/k+g*E+(bx-g*H*b)/(C*k)
    check(sp.diff(first,k)-multiplier.subs(n,0))
    print("radial-shear (8)-(10) passed, including n=0 derivative check")

def phases():
    j,k = sp.symbols('j k')
    bj = j*(j-1)/(j+3)
    ratio = bj.subs(j,4)*bj.subs(j,k+4)/k
    check(ratio-sp.Rational(12,7)*(1+12/(k*(k+7))))
    check(ratio.subs(k,5)-sp.Rational(72,35))
    # In the rotating orthonormal frame p,Jp, the two time-oscillatory
    # helicities have phases given by arbitrary real pairs.
    A,B,C,D,d0,e0 = sp.symbols('A B C D d0 e0')
    z = sp.Symbol('z')
    c,s = (z+1/z)/2,(z-1/z)/(2*sp.I)
    d = d0+(A*c+B*s)+(C*c-D*s)
    e = e0+(B*c-A*s)+(D*c+C*s)
    def T(f):
        return sp.I*z*sp.diff(f,z)
    def avg(f):
        return sp.expand(f).coeff(z,0)
    correction = avg(-e*T(d)+d*T(e)-2*(1+2*d)*T(e))
    check(correction-A**2-B**2+C**2+D**2)
    print("phase (3) including interference and bifurcation eigenvalue passed")

def rotating_frame():
    # Exact numerator formula in phase.md section 3, frame held fixed
    # except for planar rotation. The axial component follows from w.V=0.
    q,l,x,y,X,Y,xt,yt,ct = sp.symbols('q l x y X Y xt yt ct')
    c = -(x*X+y*Y)/l
    w = sp.Matrix([x,y,q*c])
    V = sp.Matrix([q*X,q*Y,l])
    Tw = sp.Matrix([xt-y,yt+x,q*ct])
    rhs = (l*w.dot(w)+l*(x*yt-y*xt)-q**2*c*(X*yt-Y*xt)
           -q**2*(x*Y-y*X)*ct)
    check(-w.cross(V).dot(Tw)-rhs)
    print("phase rotating numerator passed")

def cylinder():
    r,f,h,j,n,y = sp.symbols("r f h j n y")
    ft,ht,yt = sp.symbols("ft ht yt")
    q = j*h+n*f
    D = j**2/r**2+n**2
    F = q**2/(r*D)
    G = 2*j*h*q/(r**2*D)
    P = -F*yt+G*y
    bt = j*P/(r*q)-(r*ht+2*h)*y/r
    bz = n*P/q-ft*y/r
    div = ((j*ht+n*ft)*y+q*yt)/r+j*bt/r+n*bz
    check(div)
    # P' = -(F y')' + G' y + G y'. Eliminate (F y')' by (3).
    Vminus = (q**2-2*h*(r*ht+2*h))/r+4*j**2*h**2/(r**3*D)
    check(-Vminus*y+G*yt+q**2*y/r+2*h*bt)
    Gt = sp.diff(G,r)+ft*sp.diff(G,f)+ht*sp.diff(G,h)
    b = h/f
    btprime = ht/f-h*ft/f**2
    pp = -f*ft-2*r*h**2-r**2*h*ht
    check((Vminus+Gt).subs(n,-j*b)-2*b**2*pp/(1+r**2*b**2))
    F0 = ((j*ht+n*ft)**2/(r*D)).subs(n,-j*b)
    check(F0-r*f**2*btprime**2/(1+r**2*b**2))
    print("cylinder elimination and regular singular coefficients passed")

if __name__ == '__main__':
    radial()
    force()
    mean()
    phases()
    rotating_frame()
    cylinder()
    print('all shear algebra checks passed')

