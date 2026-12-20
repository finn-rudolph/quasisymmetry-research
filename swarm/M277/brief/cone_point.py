"""X151's real constant-T P4 arc (X151 constant_T.md, cone_cert.py; graph 3fc450df verdict):
T = t, g = t(t^2-4n^2)/(8n), K = (p^2+t^2)/g, x = p/2 + n g p/(t(p^2+t^2)), Dp = p^2/2+3t^2/8+n^2/2,
(n, t, I2) on a 0-dimensional set (degree-21 RUR). F_P point at a prime where the needed roots
exist; then the tower test of tower.py."""
import sys, random
import sympy as sp
from sympy.ntheory import sqrt_mod, nthroot_mod
sys.path.insert(0, "swarm/X151"); sys.path.insert(0, "swarm/M277/brief")
import cone_cert as cc
from tower import Engine, P, inv, report, CONST

t, n, D, E, B, u, I, p = sp.symbols("t n D E B u I p")
j, c, d, J = sp.symbols("j c d J")
r, b, z = sp.symbols("r b z")
rows = cc.cone(4)
(P1, Q, H), sols = cc.low(rows)
B1 = sp.solve(P1, b)[0]
Qz, Hz = [sp.fraction(sp.cancel(e.subs(b, B1)))[0] for e in (Q, H)]
res = sp.resultant(Qz, Hz, r)
Gz = sp.Poly(sp.cancel(res / ((4*z - 1)**2 * (4*z + 7)**2)), z).primitive()[1]
assert Gz.degree() == 21
from flint import nmod_poly
def modq(v):
    v = sp.Rational(v)
    return int(v.p) % P * inv(int(v.q) % P) % P
def fp_roots(poly_expr, var):
    cs = [modq(v) for v in reversed(sp.Poly(poly_expr, var).all_coeffs())]
    return [int(rt) for rt, e in nmod_poly(cs, P).roots()]
zroots = fp_roots(Gz.as_expr(), z)
print("F_P roots of the degree-21 polynomial:", len(zroots), flush=True)
random.seed(1)
done = False
for z0 in zroots:
    # r from Q, H at z0: common root mod P
    rq = set(fp_roots(sp.expand(Qz.subs(z, z0)), r)); rh = set(fp_roots(sp.expand(Hz.subs(z, z0)), r))
    common = sorted(rq & rh)
    if len(common) != 1:
        print("common r roots", common, "at z0", z0); continue
    r0 = common[0]
    num, den = sp.fraction(sp.together(B1))
    b0 = modq(num.subs({r: r0, z: z0})) * inv(modq(den.subs({r: r0, z: z0}))) % P
    # t^4 = z0 / b0^2, n = b0 t^3, I = r0 t
    q4 = z0 * inv(b0 * b0) % P
    tt = nthroot_mod(q4, 4, P)
    if tt is None:
        print("no fourth root at z0", z0); continue
    tv = tt % P; nv = b0 * pow(tv, 3, P) % P; Iv = r0 * tv % P
    assert (nv * nv * inv(tv * tv)) % P == z0
    vals = {t: tv, n: nv, I: Iv}
    def md(e):
        e = sp.together(sp.sympify(e).subs({sp.Symbol("c03"): 0, sp.Symbol("c21"): 0}))
        nu_, de_ = sp.fraction(e)
        return modq(sp.expand(nu_).subs(vals)) * inv(modq(sp.expand(de_).subs(vals))) % P
    for res_ in (P1, Q, H):
        pass
    S = {str(k): md(v) for k, v in sols.items()}
    Dv, Ev, ppv = S["D"], S["E"], S["u"]
    consts = dict(nu=nv, b20=(3 - 2*Dv - Ev - 3*ppv) * inv(6) % P, b02=(-Dv - 2*Ev - 3*ppv) * inv(6) % P,
                  b11=S["B"], pp=ppv, c12=S["d"], c30=S["c"], I4=S["J"], j2=S["j"], c21=0, c03=0, I2=Iv)
    gv = tv * (tv*tv - 4*nv*nv) % P * inv(8*nv) % P
    for _ in range(500):
        p0 = random.randrange(1, P)
        G0 = (p0*p0 + tv*tv) % P
        K = G0 * inv(gv) % P
        kk = sqrt_mod(K, P)
        if kk and G0:
            break
    x0 = (p0 * inv(2) + nv * gv * p0 % P * inv(tv * G0 % P)) % P
    Dp = (p0*p0*inv(2) + 3*tv*tv*inv(8) + nv*nv*inv(2)) % P
    D2p = p0 * Dp % P
    a0_ = p0 * Dp % P * inv(G0) % P
    b0_ = (-tv * Dp) % P * inv(G0) % P
    b1_ = ((-tv * D2p) % P * inv(G0) - 2 * a0_ * b0_) % P
    point = dict(k=kk, x=x0, p=p0, T=tv, a=a0_, b=b0_, b1=b1_)
    print("point z0", z0, "n", nv, "t", tv, "I2", Iv, flush=True)
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    Rs = Engine(m).run(point, consts)
    report("X151 constant-T arc", Rs, sorted({6, 10, 14, 18, m} & set(range(m + 1))))
    done = True
    break
print("done" if done else "no usable F_P point at this prime")
