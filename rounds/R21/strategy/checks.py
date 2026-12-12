"""Small symbolic checks for S5.  Run from the repository root with
SW_CORES=0-3 SW_ULIMIT=1 SW_THREADS=1 SW_MEM_GB=2 taskset -c 0-3 swarm/sw run S5 rounds/R21/strategy/checks.py
Checks identities only. This does not solve the disk equation, check the external
PDE lemma or test numerical convergence of a candidate equilibrium.
"""
import sys
import sympy as s

def check(name, expr):
    residual = s.factor(s.cancel(expr))
    if residual != 0:
        raise ArithmeticError(f"{name}: residual {residual}")
    print("PASS", name, flush=True)


def field_check():
    # Use scaled partials to compute curl/div directly in cylindrical components.
    x, y, e = s.symbols("x y e", real=True)
    R = s.exp(e*x)
    A = s.Function("A")(x, y)
    f = s.Function("f")
    psi = e**2 * f(A)
    I = s.Subs(s.diff(f(x),x),x,A).doit()
    radial = lambda g: s.diff(g, x)/(e*R)
    vertical = lambda g: s.diff(g, y)/e
    br, bp, bz = -vertical(psi)/R, I/R, radial(psi)/R
    jr, jp, jz = -vertical(bp), vertical(br)-radial(bz), radial(R*bp)/R
    alpha = s.diff(I, x)/(e**2*I*A.diff(x))
    T = R**(-2) * A.diff(x)**2 + A.diff(y)**2
    L = (A.diff(x,2)-2*e*A.diff(x))/R**2 + A.diff(y,2)
    check("div B", radial(R*br)/R + vertical(bz))
    check("radial curl", jr-alpha*br)
    check("vertical curl", jz-alpha*bz)
    check("azimuthal curl reduction", -R*(jp-alpha*bp) - I*(L+alpha*(1+e**2*T)))
    check("strength formula", br**2+bp**2+bz**2-I**2*(1+e**2*T)/R**2)
    check("dx/dphi", br/(e*R)/(bp/R) + A.diff(y))
    check("dy/dphi", bz/e/(bp/R)-A.diff(x))
    check("B cross K, radial", -R*bz+radial(psi))
    check("B cross K, vertical", R*br+vertical(psi))
    # Verify the linearized disk equation in Eulerian variables.
    t = s.Symbol("t")
    v = s.Function("v")(x,y)
    a = R**(-2)
    div = lambda B: s.diff(B[0],x) + s.diff(B[1],y)
    grad = lambda g: s.Matrix([s.diff(g,x), s.diff(g,y)])
    matrix = s.diag(a,1)
    disk_D = lambda g: 1+e**2*grad(g).dot(matrix*grad(g))
    E = lambda g: div(matrix*grad(g))/disk_D(g)
    D = disk_D(A)
    drift = matrix*grad(D)/D**2-2*e**2*E(A)*matrix*grad(A)/D
    check("Eulerian derivative of disk equation",
          s.diff(E(A+t*v),t).subs(t,0) - div(matrix*grad(v)/D)-drift.dot(grad(v)))
    # First nonzero determinant, independent of the first variation of the disk map.
    F1 = 1-2*e*x
    G1 = -y*s.diff(F1,x)+x*s.diff(F1,y)
    check("leading rank determinant", s.Matrix([F1,G1]).jacobian([x,y]).det()+4*e**2)


def profile_check():
    # Original Jacobi web potentials near the real section.  Quadratic Taylor
    # data are exact jet variables, kept through the second derivative.
    z, A, D, P, E, U1, V1, U2, V2, D2 = s.symbols("z A D P E U1 V1 U2 V2 D2")
    Du, Dv = s.symbols("Du Dv")
    h = E/P
    bz, ez, Az = z*U1, z*V1, A-z**2*(U2+V2)/2
    F = (bz**2-2*h*bz*ez+ez**2+Az**2)/(D+z**2*D2/2)
    Fu, Fv = 2*A*U1/D-A**2*Du/D**2, 2*A*V1/D-A**2*Dv/D**2
    check("single-section tangential derivative",
          (V1*Fu+U1*Fv)*D**2/A-4*D*U1*V1+A*(V1*Du+U1*Dv))
    rhs = F.diff(z,2).subs(z,0)+(U1-h*V1)*Fu/A+(V1-h*U1)*Fv/A
    t, r, level = s.symbols("t r level")
    pole = {A:2*t+level, U1:-t**2/r,V1:-t**2/r,U2:2*t**3/r**2,V2:2*t**3/r**2}
    leading = s.expand(s.cancel((P*D*rhs).subs(pole))).coeff(t,4)
    check("parallel case, t^4 coefficient", leading+8*(P+E)/r**2)

    # Complex-phase family.  Only the final comparison is algebraic.
    S, a, eps, k, lam = s.symbols("S a eps k lambda")
    C2 = lambda q: 4*k**4*(4*q**2+eps**2)/lam**2
    check("sheared family mismatch of squared constants", C2(S+a)-C2(S-a)-64*k**4*S*a/lam**2)

    # Top Fourier mode of 1/F in the polynomial Lopez map.
    j, b, K = s.symbols("j b K")
    U, V = K/2, K/(2*s.I)
    xi = b*V/(s.I*j)
    speed = (s.I*j*U-a*V)**2 + (s.I*j*V+a*U+b*xi)**2
    check("top inverse strength coefficient", speed-K**2*((j+a-b**2/j)**2-(j+a)**2)/4)

    # Laurent variable w = exp(it), q = exp(i alpha).
    w, q = s.symbols("w q")
    odd = -eps*r**2*((w**3+w**-3)/2+(w**5-w**-5)/(2*s.I))*(w**4*q**2+w**-4/q**2)/2
    check("de Lacy and Sato ninth coefficient", s.expand(odd).coeff(w,9)+eps*r**2*q**2/(4*s.I))


def beltrami_check():
    """Differentiate the covariant components in the ellipsoidal web.
    Q1, Q2 and H are the separated primitives.  Keep their partials formal
    until after taking the exterior derivative, then test B tangent to s.
    """
    q1, q2, H, a, b, lam, E, P, Hp = s.symbols("Q1 Q2 H a b lam E P Hp")
    A1, A2 = a*s.exp(-lam*H), b*s.exp(lam*H)
    c1, c2 = s.cos(lam*q1), s.cos(lam*q2)
    bu, bv = A1*s.sin(lam*q1), -A2*s.sin(lam*q2)
    K = A1*c1 + A2*c2
    du = lambda f: (E-Hp)*s.diff(f,q1)+P*s.diff(f,q2)
    dv = lambda f: P*s.diff(f,q1)+(E-Hp)*s.diff(f,q2)
    dz = lambda f: Hp*s.diff(f,H)
    check("Beltrami web curl u", dv(-K)-dz(bv)-lam*(P*bu-E*bv))
    check("Beltrami web curl v", dz(bu)+du(K)-lam*(P*bv-E*bu))
    check("Beltrami web curl zeta", du(bv)-dv(bu)+lam*P*K)
    label = (A1+A2)**2-K**2
    check("Beltrami web flux derivative", s.trigsimp(s.expand(dz(label)-2*lam*Hp*(bv**2-bu**2))))
    check("Beltrami web tangency", (P*bu-E*bv)*du(label)+(P*bv-E*bu)*dv(label)
          -P*K*2*lam*Hp*(bv**2-bu**2))
    check("Beltrami web strength numerator", s.trigsimp(s.expand(
        K**2+bu**2+bv**2-2*E*bu*bv/P-A1**2-A2**2
        -2*a*b*(c1*c2+E*s.sin(lam*q1)*s.sin(lam*q2)/P))))


def vacuum_check():
    R, phi, z, lam, p = s.symbols("R phi z lam p")
    H = s.Function("H")(R,phi,z)
    F = (lam*H.diff(R))**2 + ((1+lam*H.diff(phi))/R)**2 + (lam*H.diff(z))**2
    G = lam*H.diff(R)*F.diff(R)+(1+lam*H.diff(phi))/R**2*F.diff(phi)+lam*H.diff(z)*F.diff(z)
    check("linearized vacuum G", G.diff(lam).subs(lam,0)-2*(H.diff(phi,2)-R*H.diff(R))/R**4)
    h = s.Function("h")(R,z)
    lap = lambda f: f.diff(R,2)+f.diff(z,2)
    cycl = lambda f: f.diff(R)/R-p*f/R**2
    oblique = lambda f: R*f.diff(R)+p*f
    W = oblique(h)
    check("vacuum mode commutator", lap(W)-cycl(W)-oblique(lap(h)+cycl(h))-2*p*(p-1)*h/R**2)
    A, B = s.symbols("A B")
    # Rename R,z to X,Z in the scaled meridional disk.
    check("scaled Dirichlet response", lap((R**2+z**2-1)*(A/4+B*z/8))-A-B*z)
    n = s.Symbol("n")
    nu = n-s.Rational(1,2)
    ell = nu*(nu+1)
    f = s.sqrt(R)*h
    L = lambda u: R**2*lap(u)
    residual = L(f)-ell*f
    check("hyperbolic field equation", residual-R**s.Rational(5,2)*(lap(h)+cycl(h).subs(p,n**2)))
    v, w = f/R, -f.diff(R)
    up, um = (nu+1)*v+w, nu*v-w
    # Commuting -partial_R with L also contributes 2 residual/R off shell.
    check("hyperbolic eigenfunction plus", L(up)-(nu+1)*(nu+2)*up
          -(nu+3)*residual/R+residual.diff(R))
    check("hyperbolic eigenfunction minus", L(um)-(nu-1)*nu*um
          -(nu-2)*residual/R-residual.diff(R))
    check("oblique trace splits", W.subs(p,n**2)/s.sqrt(R)-((n-1)*up+(n+1)*um)/2)


if __name__ == "__main__":
    try:
        print("SymPy",s.__version__)
        field_check()
        profile_check()
        beltrami_check()
        vacuum_check()
    except Exception as err:
        print(f"INCOMPLETE: {err}",file=sys.stderr)
        sys.exit(3)
    print("All listed symbolic identities passed.")
