"""M277. Check P4 on every entry of components.json, exact modulo a prime, at random points.

Run from the repository root:
    swarm/sw run M277 swarm/M277/families.py [label ...] [--seed N] [--prime P]
Labels: killing m23 x31 helical arc t_second t_first   (default: all)

For each family: random F_P parameters and a random orbit point; the axis data are expanded as power
series; the Riccati equation is checked; the constants are solved from the linear systems of p4lib
(so the printed ranks show how many constants the orbit fixes); the closed forms of the source lanes,
where quoted in components.json, are compared; finally Q2, C32, Q3 are evaluated at fresh orbit points.
Exit status 0 only if every requested family passes.
"""
import json
import random
import sys

sys.path.insert(0, "swarm/M277")
import p4lib as L  # noqa: E402

args = [a for a in sys.argv[1:]]
seed, prime = 1, 1000003
if "--seed" in args:
    i = args.index("--seed"); seed = int(args[i + 1]); del args[i:i + 2]
if "--prime" in args:
    i = args.index("--prime"); prime = int(args[i + 1]); del args[i:i + 2]
L.setprime(prime)
P = prime
assert P % 4 == 3, "use a prime = 3 mod 4 (square roots by one power)"
random.seed(seed)
M = 14          # series order
ORDER = 9       # jets passed to the rows
inv, frac = L.inv, L.frac


def sqrt_mod(a):
    a %= P
    r = pow(a, (P + 1) // 4, P)
    return r if r * r % P == a else None


def rnd():
    return random.randrange(2, P - 1)


def circle_point():
    while True:
        t = rnd()
        if (1 + t * t) % P:
            d = inv(1 + t * t)
            return (1 - t * t) * d % P, 2 * t * d % P


def conic_series(A, e, om, J, c0, s0):
    """K = A + e cos(phi), phi = 2 om l; sigma = K'/(2 om K); tau = J - om/K."""
    c, s = L.cos_sin(c0, s0, 2 * om % P, M)
    K = L.sadd(L.sconst(A, M), L.sscale(e, c))
    Ki = L.sinv(K)
    sigma = L.sscale(inv(2 * om), L.smul(L.sder(K), Ki))
    # sder loses the top order: recompute sigma exactly as -e sin(phi)/K
    sigma = L.sscale(-e % P, L.smul(s, Ki))
    tau = L.ssub(L.sconst(J, M), L.sscale(om, Ki))
    return K, sigma, tau, c, s


def conic_samples(A, e, om, J, n, I2, count, pair=None):
    """pair: function (c0, s0, K0) -> dict of pair values at that point."""
    samples, pairs = [], []
    while len(samples) < count:
        c0, s0 = circle_point()
        K0 = (A + e * c0) % P
        k = sqrt_mod(K0)
        if not k:
            continue
        K, sigma, tau, c, s = conic_series(A, e, om, J, c0, s0)
        jets = L.axis_jets(K, sigma, tau, n, I2, ORDER)
        assert not any(jets["riccati"][:M - 3]), "Riccati fails on the conic"
        samples.append((k, jets))
        pairs.append(pair(c0, s0, K0) if pair else None)
    return samples, (pairs if pair else None)


def report(label, sol, res, extra=""):
    ok = sol["ok2"] and sol["ok3"] and all(not any(r) for r in res)
    print(f"[{label}] Q2 system: consistent {sol['ok2']}, rank {sol['rank2']}, free {sol['free2']}; "
          f"C32+Q3 system: consistent {sol['ok3']}, rank {sol['rank3']}, free {sol['free3']}")
    for vec in sol["kernel3"]:
        print(f"[{label}]   free direction (level 3): " + ", ".join(f"{u}:{v}" for u, v in vec.items() if v))
    print(f"[{label}] residuals at fresh points all zero: {all(not any(r) for r in res)} {extra}")
    print(f"[{label}] {'PASS' if ok else 'FAIL'}", flush=True)
    return ok


def rand_Ae():
    q = rnd()
    return (q + inv(q)) * inv(2) % P, (q - inv(q)) * inv(2) % P


# ------------------------------------------------------------------ families
def killing():
    """Constant k, sigma, tau.  Riccati fixes I2; the three rows are three affine conditions on constants."""
    while True:
        k, sig, tau, n = rnd(), rnd(), random.choice([0, rnd()]), rnd()
        K = k * k % P
        x = -n * sig % P
        T = (-K * (x * x + n * n * (1 - inv(K) ** 2))) % P * inv(2 * n) % P
        I2 = (tau + n * inv(K) - T) % P
        if tau == 0:  # circles.md (S1): 2 I2 / n = K (1 + sigma^2) + 1/K
            assert (2 * I2 * inv(n) - K * (1 + sig * sig) - inv(K)) % P == 0
        jets = dict(K=K, x=x, P=[x] + [0] * ORDER, T=[T] + [0] * ORDER)
        fixed = dict(pp=rnd(), b11=rnd(), b02=rnd(), c30=rnd(), c21=rnd(), c12=rnd(), c03=rnd())
        sol = L.solve_constants([(k, jets)], n, I2, fixed=fixed)
        res = L.residuals([(k, jets)], n, sol["consts"])
        return report("killing" + (" (circle)" if tau == 0 else " (helix)"), sol, res,
                      "| pp, b11, b02, c30, c21, c12, c03 prescribed at random; b20 then I4, j2 solved")


def m23():
    A, e = rand_Ae()
    n, I2 = rnd(), rnd()
    samples, _ = conic_samples(A, e, n, I2, n, I2, 12)
    nu = n
    # On G = 0 the row Q2 leaves pp free (rank 3); Q3 fixes it.  Prescribe Theorem 6's value, and
    # check as a control that another value fails.
    pp = nu * (2*A*A*I2*I2*nu - A*nu - 2*I2*I2*nu + 4*I2) % P * inv(2) % P
    free = L.solve_constants(samples[:8], n, I2, fixed=dict(c03=0))
    bad = L.solve_constants(samples[:8], n, I2, fixed=dict(c03=0, pp=(pp + 1) % P))
    print(f"[m23] Q2 alone: rank {free['rank2']}, free {free['free2']}; control pp + 1: level-3 consistent "
          f"{bad['ok3']} (must be False)")
    sol = L.solve_constants(samples[:8], n, I2, fixed=dict(c03=0, pp=pp))
    c = sol["consts"]
    # M23 Theorem 6 closed forms
    b02 = -(2*A*A*I2*I2*nu*nu + 2*A*I2*I2 - A*nu*nu - 2*I2*I2*nu*nu + 4*I2*nu - 1) * inv(4) % P
    j2 = -nu * (2*A*I2*I2 - 1) % P * inv(4) % P
    c12 = (8*A**3*I2**4*nu + 6*A**3*I2**2*nu**3 - 8*A**2*I2**3*nu**2 - 8*A**2*I2**2*nu - 3*A**2*nu**3
           - 8*A*I2**4*nu - 6*A*I2**2*nu**3 + 12*A*I2*nu**2 + 2*A*nu + 8*I2**3*nu**2 - 8*I2**2*nu + 8*I2
           + 2*nu**3) % P * inv(16 * A * nu) % P
    I4 = (4*A**3*I2**4*nu - 2*A**2*I2**3*nu**2 - 4*A**2*I2**2*nu - 4*A*I2**4*nu - 4*A*I2**3 + A*I2*nu**2
          + A*nu + 2*I2**3*nu**2 - 4*I2**2*nu + 6*I2) % P * inv(8) % P
    want = dict(b11=0, b02=b02, b20=(b02 + inv(2)) % P, pp=pp, j2=j2, c12=c12, c30=(c12 + inv(6)) % P,
                I4=I4, c21=0, c03=0)
    same = all(c[s] == v for s, v in want.items())
    res = L.residuals(samples[8:], n, c)
    return report("m23", sol, res, f"| equals M23 Thm 6 constants: {same}") and same and not bad["ok3"]


def x31():
    import sympy as sp
    from flint import nmod_poly
    data = json.load(open("swarm/X31/runs/pressure_frequency_solutions.json"))
    As, Js, nus, oms = sp.symbols("A J nu om")
    forms = {k: sp.sympify(v) for blk in ("Q2", "Q3") for k, v in data[blk].items()}
    H = sp.sympify(data["residuals"][0])

    def modq(v):
        v = sp.Rational(v)
        return int(v.p) % P * inv(int(v.q)) % P

    def md(expr, vals):
        num, den = sp.fraction(sp.together(expr))
        return modq(sp.expand(num).subs(vals)) * inv(modq(sp.expand(den).subs(vals))) % P

    while True:
        n, om, J = rnd(), rnd(), rnd()
        poly = sp.Poly(sp.expand(H.subs({nus: n, oms: om, Js: J})), As)
        rts = [int(r) for r, _ in nmod_poly([modq(c) for c in reversed(poly.all_coeffs())], P).roots()]
        rts = [a for a in rts if sqrt_mod(a * a - 1)]
        if rts:
            A = rts[0]
            e = sqrt_mod(A * A - 1)
            break
    I2 = (J + (n - om) * A) % P
    samples, _ = conic_samples(A, e, om, J, n, I2, 12)
    sol = L.solve_constants(samples[:8], n, I2, fixed=dict(c03=0))
    c = sol["consts"]
    vals = {As: A, Js: J, nus: n, oms: om}
    want = {k: md(v, vals) for k, v in forms.items()}
    same = all(c[s] == v for s, v in want.items()) and c["c21"] == 0
    res = L.residuals(samples[8:], n, c)
    ok = report("x31", sol, res, f"| equals X31 JSON constants: {same} | (n, om, J, A) = {(n, om, J, A)}")
    # control: off H = 0 the level-3 system must be inconsistent
    A2, e2 = rand_Ae()
    I2b = (J + (n - om) * A2) % P
    s2, _ = conic_samples(A2, e2, om, J, n, I2b, 8)
    sol2 = L.solve_constants(s2, n, I2b, fixed=dict(c03=0))
    print(f"[x31] control off H = 0: Q2 consistent {sol2['ok2']}, C32+Q3 consistent {sol2['ok3']} (must be False)")
    return ok and same and sol2["ok2"] and not sol2["ok3"]


def helical():
    """k = k0, T = T0 constant, x' = x^2 + C.  1685d63f: R0 = R3 = 0."""
    while True:
        k0, T0 = rnd(), rnd()
        K = k0 * k0 % P
        # I2 from R0, then R3 is a quadratic in nu
        # R0: 13 I2 K - 14 T0 K - 37 nu = 0
        # R3: -36 I2^2 K^2 - 30 I2 T0 K^2 + 171 I2 K nu + 78 T0^2 K^2 + 52 T0 K nu + 7 K^3 - 25 K^2 nu^2 - 227 nu^2
        # put I2 = (14 T0 K + 37 nu)/(13 K) = al + be nu
        al, be = 14 * T0 * inv(13) % P, 37 * inv(13 * K) % P
        c2 = (-36 * be * be * K * K + 171 * be * K - 25 * K * K - 227) % P
        c1 = (-72 * al * be * K * K - 30 * be * T0 * K * K + 171 * al * K + 52 * T0 * K) % P
        c0 = (-36 * al * al * K * K - 30 * al * T0 * K * K + 78 * T0 * T0 * K * K + 7 * K ** 3) % P
        disc = sqrt_mod(c1 * c1 - 4 * c2 * c0)
        if disc is None or not c2:
            continue
        nu = (-c1 + disc) * inv(2 * c2) % P
        if nu:
            break
    I2 = (al + be * nu) % P
    Cc = (nu * nu * (1 - inv(K) ** 2) + 2 * nu * T0 * inv(K)) % P
    tau = (T0 + I2 - nu * inv(K)) % P
    samples = []
    for _ in range(14):
        x0 = rnd()
        x = [x0] + [0] * M
        for i in range(M):  # x' = x^2 + C
            sq = L.smul(x, x)
            x[i + 1] = (sq[i] + (Cc if i == 0 else 0)) * inv(i + 1) % P
        sigma = L.sscale(-inv(nu), x)
        jets = L.axis_jets(L.sconst(K, M), sigma, L.sconst(tau, M), nu, I2, ORDER)
        assert not any(jets["riccati"][:M - 3])
        samples.append((k0, jets))
    pp = rnd()
    sol = L.solve_constants(samples[:9], nu, I2, fixed=dict(pp=pp, c03=0))
    res = L.residuals(samples[9:], nu, sol["consts"])
    c = sol["consts"]
    return report("helical", sol, res, f"| pp free (random), b11 = {c['b11']}, c21 = {c['c21']} (c03 = 0 gauge)")


def arc():
    """X151's constant-Y arc: (n, t, I2) from the degree-21 polynomial (brief/cone_point.py)."""
    import sympy as sp
    from sympy.ntheory import nthroot_mod
    from flint import nmod_poly
    sys.path.insert(0, "swarm/X151")
    import cone_cert as cc
    t, n, I = sp.symbols("t n I")
    r, b, z = sp.symbols("r b z")
    rws = cc.cone(4)
    (P1, Q, H), sols = cc.low(rws)
    B1 = sp.solve(P1, b)[0]
    Qz, Hz = [sp.fraction(sp.cancel(e_.subs(b, B1)))[0] for e_ in (Q, H)]
    res = sp.resultant(Qz, Hz, r)
    Gz = sp.Poly(sp.cancel(res / ((4*z - 1)**2 * (4*z + 7)**2)), z).primitive()[1]
    assert Gz.degree() == 21

    def modq(v):
        v = sp.Rational(v)
        return int(v.p) % P * inv(int(v.q)) % P

    def fp_roots(expr, var):
        cs = [modq(v) for v in reversed(sp.Poly(expr, var).all_coeffs())]
        return [int(rt) for rt, _ in nmod_poly(cs, P).roots()]

    for z0 in fp_roots(Gz.as_expr(), z):
        common = sorted(set(fp_roots(sp.expand(Qz.subs(z, z0)), r)) & set(fp_roots(sp.expand(Hz.subs(z, z0)), r)))
        if len(common) != 1:
            continue
        r0 = common[0]
        num, den = sp.fraction(sp.together(B1))
        b0 = modq(num.subs({r: r0, z: z0})) * inv(modq(den.subs({r: r0, z: z0}))) % P
        tt = nthroot_mod(z0 * inv(b0 * b0) % P, 4, P)
        if tt is None:
            continue
        tv = tt % P; nv = b0 * pow(tv, 3, P) % P; Iv = r0 * tv % P
        gv = tv * (tv * tv - 4 * nv * nv) % P * inv(8 * nv) % P
        samples = []
        while len(samples) < 14:
            p0 = rnd()
            p = [p0] + [0] * M
            for i in range(M):  # Dp = p^2/2 + 3 t^2/8 + n^2/2
                sq = L.smul(p, p)
                p[i + 1] = (sq[i] * inv(2) + ((3 * tv * tv * inv(8) + nv * nv * inv(2)) if i == 0 else 0)) * inv(i + 1) % P
            Gs = L.sadd(L.smul(p, p), L.sconst(tv * tv, M))
            if not Gs[0]:
                continue
            K = L.sscale(inv(gv), Gs)
            k = sqrt_mod(K[0])
            if not k:
                continue
            x = L.sadd(L.sscale(inv(2), p), L.sscale(nv * gv % P * inv(tv) % P, L.smul(p, L.sinv(Gs))))
            sigma = L.sscale(-inv(nv), x)
            tau = L.ssub(L.sconst((tv + Iv) % P, M), L.sscale(nv, L.sinv(K)))
            jets = L.axis_jets(K, sigma, tau, nv, Iv, ORDER)
            assert not any(jets["riccati"][:M - 3]), "Riccati fails on the arc"
            assert jets["T"][0] == tv and not any(jets["T"][1:ORDER]) and jets["P"][0] == p0
            samples.append((k, jets))
        sol = L.solve_constants(samples[:9], nv, Iv, fixed=dict(c03=0))
        resd = L.residuals(samples[9:], nv, sol["consts"])
        return report("arc", sol, resd, f"| (n, t, I2) = {(nv, tv, Iv)} mod {P}, z0 = n^2/t^2 = {z0}")
    print(f"[arc] no usable F_P root of the degree-21 polynomial at the prime {P}: try --prime (unfinished)")
    return None


def t_second():
    """M23's conic on a plateau (j2 = 0) with the second pair (c, d) = V (K sigma, K - A),
    V = (n/4)(1 - 2 A I2^2)  [= M23's j2 with the sign changed]; X165 helix.md, second pair."""
    A, e = rand_Ae()
    n, I2 = rnd(), rnd()
    V = n * inv(4) % P * (1 - 2 * A * I2 * I2) % P

    def pair(c0, s0, K0):
        # K sigma = -e sin(phi), K - A = e cos(phi)
        return dict(a=0, b=0, c=V * (-e * s0) % P, d=V * e * c0 % P)

    samples, pairs = conic_samples(A, e, n, I2, n, I2, 12, pair)
    pp = n * (2*A*A*I2*I2*n - A*n - 2*I2*I2*n + 4*I2) % P * inv(2) % P   # M23's value (Q2 leaves pp free on G = 0)
    sol = L.solve_constants(samples[:8], n, I2, plateau=True, pairs_at=pairs[:8], fixed=dict(pp=pp))
    res = L.residuals(samples[8:], n, sol["consts"], plateau=True, pairs_at=pairs[8:])
    c = sol["consts"]
    ok = report("t_second", sol, res, "| pp prescribed = M23's value")
    # control: without the pair the plateau system must fail (j2 = 0 is not M23's shear)
    sol0 = L.solve_constants(samples[:8], n, I2, plateau=True, pairs_at=[dict(a=0, b=0, c=0, d=0)] * 8,
                             fixed=dict(pp=pp))
    print(f"[t_second] control without the pair: C32+Q3 consistent {sol0['ok3']} (must be False)")
    return ok and not sol0["ok3"]


def t_first():
    """Conic with om = -n/2 on a plateau with the first pair (a, b) = n v (-K sigma, K - A);
    X165 helix.md, first pair: 1/n^2 = D*/56, D* = 7A(3A-2r)^2 + 81A + 108r, I2 = r n; v solved here."""
    while True:
        A, e = rand_Ae()
        r = rnd()
        Ds = (7 * A * (3 * A - 2 * r) ** 2 + 81 * A + 108 * r) % P
        n = sqrt_mod(56 * inv(Ds)) if Ds else None
        if n:
            break
    om = -n * inv(2) % P
    I2 = r * n % P
    J = (I2 - (n - om) * A) % P
    # the amplitude v enters Q2 linearly and Q3 at most quadratically: scan by interpolation
    def run(v):
        def pair(c0, s0, K0):
            # phi = 2 om l = -n l: K sigma = -e sin(phi) = e sin(n l); K - A = e cos(phi)
            return dict(a=n * v % P * (e * s0) % P, b=n * v % P * e * c0 % P, c=0, d=0)
        state = random.getstate()
        random.seed(12345)
        samples, pairs = conic_samples(A, e, om, J, n, I2, 12, pair)
        random.setstate(state)
        sol = L.solve_constants(samples[:8], n, I2, plateau=True, pairs_at=pairs[:8])
        return samples, pairs, sol

    # find v: the level-3 system is consistent for one value; detect it from the residual of one
    # fixed left-null combination, which is a polynomial in v of low degree
    def defect(v):
        samples, pairs, sol = run(v)
        if not sol["ok2"]:
            return None
        # residual of Q3 at an unused point after a least-rank solve of the level-3 constants
        res = L.residuals(samples[8:], n, sol["consts"], plateau=True, pairs_at=pairs[8:])
        return res[0][2] if not any(r[1] for r in res) else res[0][2]

    vs = [1, 2, 3, 4, 5]
    ds = [defect(v) for v in vs]
    if any(d is None for d in ds):
        print("[t_first] Q2 inconsistent at trial amplitudes: FAIL")
        return False
    # finite differences: if the defect is affine in v the second differences vanish
    d2 = [(ds[i + 2] - 2 * ds[i + 1] + ds[i]) % P for i in range(3)]
    if any(d2):
        print("[t_first] defect not affine in v; second differences", d2, "FAIL")
        return False
    slope = (ds[1] - ds[0]) % P
    v = (1 - ds[0] * inv(slope)) % P
    samples, pairs, sol = run(v)
    res = L.residuals(samples[8:], n, sol["consts"], plateau=True, pairs_at=pairs[8:])
    ok = report("t_first", sol, res, f"| (A, r, n, v) = {(A, r, n, v)}; amplitude nonzero: {v != 0}")
    return ok and v != 0


FAM = dict(killing=killing, m23=m23, x31=x31, helical=helical, arc=arc, t_second=t_second, t_first=t_first)
todo = args or list(FAM)
results = {}
for name in todo:
    results[name] = FAM[name]()
print("SUMMARY", {k: ("PASS" if v else ("UNFINISHED" if v is None else "FAIL")) for k, v in results.items()},
      "prime", P, "seed", seed)
sys.exit(0 if all(v for v in results.values()) else 3)
