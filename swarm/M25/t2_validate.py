"""Validation of linesys.py against a direct Cartesian computation (sympy, exact rationals).
chi := Re sum a_{m,j} |w|^{2j} c_m^{(2j)}(x) w^m with random polynomial c_1, c_3, c_5, c_7 (complex rational coefficients);
T = det(grad F, grad G, grad H), D = grad W . (grad F x grad G) computed in (x,y,z); their Taylor coefficients in
(w, wbar) at (x0,0,0) are compared with c_1^P cbar_1^Q * (polynomials of linesys evaluated at the invariant jets)."""
import sympy as sp, random, sys, time
from linesys import *
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
NT = int(sys.argv[2]) if len(sys.argv) > 2 else 1
Nchi = NT + 4
x, y, z = sp.symbols('x y z', real=True)
I = sp.I
w = y + I*z; wb = y - I*z
def rpoly(deg):
    return sum((sp.Rational(random.randint(-3, 3), random.randint(1, 3)) + I*sp.Rational(random.randint(-3, 3), random.randint(1, 3)))*x**k for k in range(deg + 1))
cs = {1: 1 + sp.Rational(1, 3)*I + x*rpoly(3), 3: rpoly(2), 5: rpoly(1), 7: rpoly(1)}
chi = 0
for m in range(1, Nchi + 1, 2):
    for j in range(0, (Nchi - m)//2 + 1):
        a = a_coef(m, j)
        chi += sp.Rational(a.numerator, a.denominator)*(w*wb)**j*sp.diff(cs[m], x, 2*j)*w**m
chi = sp.expand(sp.re(sp.expand(chi)))
# NB chi truncated: harmonic only modulo normal degree > Nchi; fine for the Taylor coefficients we compare
X = (x, y, z)
grad = lambda f: [sp.diff(f, v) for v in X]
B = grad(chi)
F = sp.expand(sum(b*b for b in B))
G = sp.expand(sum(b*d for b, d in zip(B, grad(F))))
H = sp.expand(sum(b*d for b, d in zip(B, grad(G))))
gF, gG = grad(F), grad(G)
cr = [gF[1]*gG[2] - gF[2]*gG[1], gF[2]*gG[0] - gF[0]*gG[2], gF[0]*gG[1] - gF[1]*gG[0]]
x0 = sp.Rational(1, 5)
def taylor_w(expr, n):
    """coefficients of w^p wb^q, p+q <= n, at (x0,0,0): expr(y,z) with y = (w+wb)/2, z = (w-wb)/(2i)"""
    W_, Wb_ = sp.symbols('W_ Wb_')
    e = expr.subs(x, x0)
    # truncate in (y,z) first
    P = sp.Poly(e, y, z)
    e2 = sum(c*y**a*z**b for (a, b), c in P.terms() if a + b <= n)
    e3 = sp.expand(e2.subs({y: (W_ + Wb_)/2, z: (W_ - Wb_)/(2*I)}))
    P2 = sp.Poly(e3, W_, Wb_)
    return {(a, b): sp.nsimplify(sp.simplify(c)) for (a, b), c in P2.terms()}
t0 = time.time()
def trunc_yz(e, n):
    P = sp.Poly(e, y, z)
    return sum(c*y**a*z**b for (a, b), c in P.terms() if a + b <= n)
# truncate early for speed
gH = grad(H)
crt = [trunc_yz(sp.expand(c), NT + 1) for c in cr]
gHt = [trunc_yz(sp.expand(c), NT + 1) for c in gH]
Bt = [trunc_yz(sp.expand(c), NT + 2) for c in B]
T = sp.expand(sum(a*b for a, b in zip(gHt, crt)))
crt2 = [trunc_yz(sp.expand(c), NT + 2) for c in cr]
Wf = trunc_yz(sp.expand(sum(a*b for a, b in zip(Bt, crt2))), NT + 1)
Dd = sp.expand(sum(a*b for a, b in zip(grad(Wf), crt)))
Tc = taylor_w(T, NT); Dc = taylor_w(Dd, NT); Wc = taylor_w(Wf, 0)
print('direct done', time.time() - t0, flush=True)
# invariant jets at x0
S = build(Nchi)
R = S['R']
c1 = cs[1]; c1b = sp.conjugate(c1)
def conjx(f):   # conjugate of a polynomial in real x with complex coefficients
    return sp.expand(sp.conjugate(f))
c1b = conjx(c1)
lam = sp.diff(c1, x)/c1; lamb = sp.diff(c1b, x)/c1b
vals = {}
for j in range(R.nlam + 1):
    vals['L%d' % j] = sp.nsimplify(sp.simplify(sp.diff(lam, x, j).subs(x, x0)))
    vals['M%d' % j] = sp.nsimplify(sp.simplify(sp.diff(lamb, x, j).subs(x, x0)))
for m in R.ngam:
    gm = cs[m]*c1b**((m - 1)//2)/c1**((m + 1)//2)
    gmb = conjx(cs[m])*c1**((m - 1)//2)/c1b**((m + 1)//2)
    for j in range(R.ngam[m] + 1):
        vals['G%d_%d' % (m, j)] = sp.nsimplify(sp.simplify(sp.diff(gm, x, j).subs(x, x0)))
        vals['K%d_%d' % (m, j)] = sp.nsimplify(sp.simplify(sp.diff(gmb, x, j).subs(x, x0)))
def ev(f):
    tot = 0
    for mon, co in f.to_dict().items():
        t = sp.Rational(int(co.p), int(co.q))
        for e, n in zip(mon, R.names):
            if e:
                t *= vals[n]**e
        tot += t
    return sp.nsimplify(sp.simplify(sp.expand(tot)))
c10 = c1.subs(x, x0); c1b0 = c1b.subs(x, x0)
ok = True
def cmp(name, ser, direct, fac):
    global ok
    for (p, q), v in sorted(ser.c.items()):
        if p + q > NT: continue
        P2 = ser.d + p - q - ser.e; Q2 = ser.d - p + q + ser.e
        mine = sp.simplify(sp.expand(c10**(P2//2)*c1b0**(Q2//2)*ev(v)*fac))
        dv = direct.get((p, q), 0)
        good = sp.simplify(mine - dv) == 0
        ok = ok and good
        print(name, (p, q), 'match' if good else 'MISMATCH', sp.N(mine, 8), sp.N(dv, 8))
cmp('W  (Om = iW)', S['Om'], Wc, -I)
cmp('T  (Th = iT)', S['Th'], Tc, -I)
cmp('D           ', S['Dn'], Dc, 1)
print('ALL OK' if ok else 'FAILED', time.time() - t0)
