"""X62 referee: REVIEW_2's elimination.py (swarm/X59/review2/, unchanged below except the new modes) run at the
special constants that X62's classification treats separately:
  neq1     d = g = 0, c != 0            (P linear, n = 1)
  kconst   c = d = g = 0, k != 0        (P constant nonzero: X62's "a_0 = 0, then H = 0, k = 0" step)
  triple   P(t) = -(g/2)(t - t0)^3      (a triple root)
  helixdec c = d = g = k = 0, and the guard w Q H x: is every invariant set inside {H = 0} or {x = 0}?
Original docstring follows.

Referee experiment (X59, turn 2): is the a_F = a_G = 0 system of finite type with algebraic orbits?

At a_F = a_G = 0 a closed solution has E constant, a_FFF = 0 and (10): S'' = Phi(mu), T' = Psi(mu). On a regular arc
(R > 0) the lane's identity (19), xH + (bR + Ey) b' = -(w/2)(T' + m S''), turns the real equation into a FIRST-order
equation b' = G(x, y, w, m, b) (where Q := bR + Ey != 0). The imaginary equation S'' = Phi with S' = R b' = R G is
then an extra condition C1 := (R G)' - Phi = 0 on the orbit of the 4-dimensional flow (E fixed)
    x' = (2y - b) y - w/4,  y' = (b - 2y) x,  m' = 2y/w,  b' = G,   w = 4(E - x^2 - y^2).
So every orbit lies in V = {C1 = C2 = C3 = ... = 0}, C_{j+1} = C_j'. If V has dimension <= 1, every orbit lies on an
algebraic curve, so w and w' are algebraically dependent, and the lane's algebraic theorem (result.md l. 418-467)
gives a circle.

This script builds the numerators N1, N2, N3 mod a prime p, at random constants (c, d, g, k) and E. A 2-dimensional
component Z of V would make some pair of coordinates algebraically independent on Z, so Z would project dominantly to
that coordinate plane. For each of the 6 coordinate pairs the script fixes the pair at random values in F_p and asks
Singular whether (N1, N2, N3, z w Q - 1) is the unit ideal in the remaining two variables and z (no solution over the
algebraic closure). Unit ideal for all 6 pairs: V has dimension <= 1 (for these constants, mod p; a random point
hits a lower-dimensional projection with probability ~ degree/p). Positive control: with (N1, N2) alone (expected
dimension 2) some pair must give a nonempty fibre.

The case Q = bR + Ey = 0 along an orbit (where (19) does not give b') is tested the same way: then b = -Ey/R, the
real equation is the algebraic condition A1 = NG = 0, and the imaginary one is A2 = (R b')' - Phi = 0 in (x, y, m).

One parameter point, one prime: evidence (CLAIM level), not a proof.

Usage: swarm/sw run X59 swarm/X59/review2/elimination.py [seed] [nconds] [generic|stell|gzero|helix|validate] [prime] [inv]

With "inv" it also asks whether V(N1, N2, N3) contains flow-invariant curves: fixing one coordinate at a random value
must leave finitely many points of V (V is a curve), and adding N4 = N3' must leave none (no invariant curve projects
onto that coordinate). Empty for all four coordinates: no non-stationary orbit with Q != 0 at these constants. The same
for the Q = 0 branch with A1'. Positive control: mode "helix" (c = d = g = k = 0), where helices are invariant lines.
"""
import random
import sys
import time

import flint

from qslib import singular

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
nconds = int(sys.argv[2]) if len(sys.argv) > 2 else 3
mode = sys.argv[3] if len(sys.argv) > 3 else "generic"  # generic | stell (d=k=0) | gzero (g=c=0) | helix | validate
PR = int(sys.argv[4]) if len(sys.argv) > 4 else 32003
rng = random.Random(seed)
ctx = flint.nmod_mpoly_ctx.get(("x", "y", "m", "b"), modulus=PR)
x, y, m, b = ctx.gens()
one = ctx.from_dict({(0, 0, 0, 0): 1})


def K(v):
    return one * (v % PR)


def inv(v):
    return pow(v % PR, PR - 2, PR)


E0, c, d, g, k = (rng.randrange(1, PR) for _ in range(5))
if mode == "validate":  # fixed rational constants, compared below with an independent series evaluation
    from fractions import Fraction as Fr
    RAT = dict(E=Fr(13, 5), c=Fr(2, 3), d=Fr(-5, 7), g=Fr(3, 4), k=Fr(1, 3))

    def modp(q):
        return q.numerator * pow(q.denominator, PR - 2, PR) % PR

    E0, c, d, g, k = (modp(RAT[n_]) for n_ in ("E", "c", "d", "g", "k"))
if mode == "stell":
    d = k = 0
elif mode == "gzero":
    g = c = 0
elif mode in ("helix", "helixdec"):  # positive control for the invariance test: D_0 = 0, c = k = 0, where helices
    c = d = g = k = 0  # (x = 0, y const, b const, m moving) form invariant lines
elif mode == "neq1":
    d = g = 0
elif mode == "kconst":
    c = d = g = 0
elif mode == "triple":
    t0_ = rng.randrange(1, PR)
    d = (-g * t0_) % PR
    c = (-g * t0_ * t0_ * pow(2, PR - 2, PR)) % PR
    k = (g * t0_ * t0_ * t0_ * pow(2, PR - 2, PR)) % PR
print(f"mode {mode}, prime {PR}, seed {seed}", flush=True)
half, quarter = inv(2), inv(4)
R = x * x + y * y
w = K(4) * (K(E0) - R)
Q = b * R + K(E0) * y
S = R * b + w * y * K(half)
H = K(2 * E0 * E0) - b * S
Pm = K(k) + K(3 * c) * m - K(3 * d * half) * m * m - K(g * half) * m * m * m
NG = w * w * K(half) * Pm - (K(d) + K(g) * m) * K(quarter) + x * H  # G = -NG/Q
# polynomial vector field Lt = w Q * (d/ds)
Lt = {"x": w * Q * ((K(2) * y - b) * y - w * K(quarter)),
      "y": w * Q * (b - K(2) * y) * x,
      "m": K(2) * y * Q,
      "b": -w * NG}


def Ltil(N):
    return sum((N.derivative(v) * Lt[v] for v in ("x", "y", "m", "b")), ctx.from_dict({}))


Lw, LQ = Ltil(w), Ltil(Q)


def reduce(N, i, j):
    while i > 0:
        qq, rr = divmod(N, w)
        if rr != 0:
            break
        N, i = qq, i - 1
    while j > 0:
        qq, rr = divmod(N, Q)
        if rr != 0:
            break
        N, j = qq, j - 1
    return N, i, j


def deriv(f):
    """f = N / (w^i Q^j)  ->  f' = (Lt(N) w Q - i N Lt(w) Q - j N Lt(Q) w) / (w^(i+2) Q^(j+2))."""
    N, i, j = f
    num = Ltil(N) * w * Q - K(i) * N * Lw * Q - K(j) * N * LQ * w
    return reduce(num, i + 2, j + 2)


# C1 = (R G)' - Phi,  R G = -R NG / Q,  Phi = (w^2 (c - d m - g m^2/2) - g/2) / w
RG = (-R * NG, 0, 1)
dRG = deriv(RG)
PhiN = w * w * (K(c) - K(d) * m - K(g * half) * m * m) - K(g * half)
# common denominator w^(i) Q^(j) with i >= 1
Nn, i, j = dRG
i2 = max(i, 1)
C1 = (Nn * w ** (i2 - i) - PhiN * w ** (i2 - 1) * Q ** j, i2, j)
C1 = reduce(*C1)
conds = [C1]
t0 = time.time()
for _ in range(nconds - 1):
    conds.append(deriv(conds[-1]))
for n, (N, i, j) in enumerate(conds, 1):
    print(f"N{n}: total degree {N.total_degree()}, {len(N)} terms, denominator w^{i} Q^{j}", flush=True)
print(f"built in {time.time() - t0:.1f} s; constants mod {PR}: E={E0} c={c} d={d} g={g} k={k}", flush=True)

if mode == "validate":
    # Independent evaluation: exact Taylor series of the reduced flow at a rational point, with b' = G written
    # from (10) and (19) directly, S from its smooth definition Z + (E+R)y, and C1 = S'' - Phi along the series.
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "review"))
    from tps import S as Ser
    Ev, cv, dv, gv, kv = (RAT[n_] for n_ in ("E", "c", "d", "g", "k"))
    P0 = dict(x=Fr(1, 3), y=Fr(-2, 5), m=Fr(3, 7), b=Fr(5, 4))
    NS = 6
    st = {n_: Ser.const(P0[n_], NS) for n_ in ("x", "y", "m", "b")}

    def rhs(st):
        X_, Y_, M_, B_ = st["x"], st["y"], st["m"], st["b"]
        R_ = X_ * X_ + Y_ * Y_
        W_ = (Ser.const(Ev, NS) - R_) * 4
        U_ = 1 / W_
        q_ = M_ * M_ + U_ * U_
        Phi_ = W_ * (cv - dv * M_ - gv * q_ * Fr(1, 2))
        Psi_ = W_ * (kv + 2 * cv * M_ - dv * q_ * Fr(1, 2))
        S_ = R_ * B_ + W_ * Y_ * Fr(1, 2)
        H_ = 2 * Ev * Ev - B_ * S_
        G_ = -(W_ * (Psi_ + M_ * Phi_) * Fr(1, 2) + X_ * H_) / (B_ * R_ + Y_ * Ev)
        return {"x": (Y_ * 2 - B_) * Y_ - W_ * Fr(1, 4), "y": (B_ - Y_ * 2) * X_, "m": Y_ * 2 * U_, "b": G_}

    for _ in range(NS + 2):
        f_ = rhs(st)
        st = {n_: f_[n_].integ(P0[n_]).trunc(NS) for n_ in st}
    X_, Y_, M_ = st["x"], st["y"], st["m"]
    R_ = X_ * X_ + Y_ * Y_
    W_ = (Ser.const(Ev, NS) - R_) * 4
    assert (R_ + W_ * Fr(1, 4) - Ev).is_zero()
    U_ = 1 / W_
    Ssm = X_ * Y_.d() - Y_ * X_.d() + (Ev + R_) * Y_  # smooth definition, E constant
    q_ = M_ * M_ + U_ * U_
    C1s = Ssm.d().d() - W_ * (cv - dv * M_ - gv * q_ * Fr(1, 2))
    vals_series = [C1s.c[0], C1s.c[1], 2 * C1s.c[2]]  # C1, C2 = C1', C3 = C1''
    pt = [modp(P0[n_]) for n_ in ("x", "y", "m", "b")]
    wv_, Qv_ = int(w(*pt)), int(Q(*pt))
    okv = True
    for n, ((N, i, j), vs) in enumerate(zip(conds, vals_series), 1):
        lhs_ = int(N(*pt)) * pow(pow(wv_, i, PR) * pow(Qv_, j, PR) % PR, PR - 2, PR) % PR
        print(f"C{n} at P0: flint {lhs_}, series {modp(Fr(vs))}, series value {vs}", flush=True)
        okv &= lhs_ == modp(Fr(vs))
    print("VALIDATION PASSED" if okv else "VALIDATION FAILED")
    sys.exit(0 if okv else 1)



def solve_unit(polys, fixed, guard):
    """polys, guard in ctx; fixed: dict var -> value. Unit ideal of (polys, z*guard - 1) after substitution?"""
    free = [v for v in names if v not in fixed]
    sub = [p.subs(fixed) for p in polys]
    gsub = guard.subs(fixed)
    ctx2 = flint.nmod_mpoly_ctx.get(tuple(free), modulus=PR)
    def conv(p):
        idx = [names.index(v) for v in free]
        return ctx2.from_dict({tuple(e[i] for i in idx): int(c) for e, c in zip(p.monoms(), p.coeffs())})
    sp_ = [conv(p) for p in sub]
    g2 = conv(gsub)
    script = "\n".join([
        singular.ring(PR, free + ["z"]),
        "ideal I = " + ",\n".join(str(q) for q in sp_) + ",\n z*(" + str(g2) + ") - 1;",
        "option(redSB);",
        "ideal G = std(I);",
        singular.emit("dim", "dim(G)"),
        singular.emit("vdim", "vdim(G)"),
    ])
    run = singular.run(script, timeout=1200, max_rss_gb=3.5, cores="0-7")
    if not run.ok:
        return None, run.summary() + " " + str(run.reason)
    return (int(run.values["dim"]), int(run.values["vdim"])), run.summary()


names = ["x", "y", "m", "b"]
if mode == "helixdec":
    guardH = w * Q * H * x
    polys = [N for N, _, _ in conds]
    N4 = deriv(conds[2])
    for var in ("x", "y", "b"):
        fixed = {var: rng.randrange(1, PR)}
        r3, s3 = solve_unit(polys, fixed, guardH)
        r4, s4 = solve_unit(polys + [N4[0]], fixed, guardH)
        print(f"helixdec fix {var}: (N1,N2,N3) off {{wQHx = 0}}: {r3};  with N4: {r4}  [{s4}]", flush=True)
        if r3 is None or r4 is None:
            print("NO ANSWER"); sys.exit(3)
    # positive control: without H in the guard the H = 0 surface must appear
    r5, _ = solve_unit(polys + [N4[0]], {"x": rng.randrange(1, PR)}, w * Q * x)
    print(f"helixdec control, guard wQx only, fix x: {r5}", flush=True)
    sys.exit(0)
pairs = [(a, bb) for ia, a in enumerate(names) for bb in names[ia + 1:]]
guard = w * Q
polys = [N for N, _, _ in conds]
allunit = True
anyfibre_control = False
for a, bb in pairs:
    fixed = {a: rng.randrange(1, PR), bb: rng.randrange(1, PR)}
    res, summ = solve_unit(polys, fixed, guard)
    print(f"fix {a},{bb} = {fixed[a]},{fixed[bb]}: N1..N{nconds}: (dim, vdim) = {res}  [{summ}]", flush=True)
    if res is None:
        print("NO ANSWER"); sys.exit(3)
    allunit &= res[0] == -1
    if nconds >= 3:
        res2, summ2 = solve_unit(polys[:2], fixed, guard)
        print(f"   control N1,N2 only: (dim, vdim) = {res2}", flush=True)
        if res2 is None:
            print("NO ANSWER"); sys.exit(3)
        anyfibre_control |= res2[0] >= 0
print("V(N1..N%d) has dimension <= 1 (all six fibres empty):" % nconds, allunit)
if nconds >= 3:
    print("control: V(N1,N2) has a nonempty fibre over some pair (dimension >= 2):", anyfibre_control)

# ---------------- the case Q = 0 along the orbit: b = -E y / R
ctx3 = flint.nmod_mpoly_ctx.get(("x", "y", "m"), modulus=PR)
x3, y3, m3 = ctx3.gens()
one3 = ctx3.from_dict({(0, 0, 0): 1})
K3 = lambda v: one3 * (v % PR)  # noqa: E731
R3 = x3 * x3 + y3 * y3
w3 = K3(4) * (K3(E0) - R3)
# b = -E y / R =: Bn / R ; work with numerators over powers of R and w
Bn = -K3(E0) * y3
# vector field times R w: x' = (2y - b) y - w/4 etc.
Lt3 = {"x": w3 * ((K3(2) * y3 * R3 - Bn) * y3 - w3 * K3(quarter) * R3),
       "y": w3 * (Bn - K3(2) * y3 * R3) * x3,
       "m": K3(2) * y3 * R3}


def L3(N):
    return sum((N.derivative(v) * Lt3[v] for v in ("x", "y", "m")), ctx3.from_dict({}))


def d3(f):
    """f = N/(R^i w^j) -> f' = (L3(N) - i N L3(R)/R - j N L3(w)/w) / (R^(i+1) w^(j+1))."""
    N, i, j = f
    LR, Lw3 = L3(R3), L3(w3)
    num = L3(N) * R3 * w3 - K3(i) * N * LR * w3 - K3(j) * N * Lw3 * R3
    return (num, i + 1 + 1, j + 1 + 1)


# NG with b = Bn/R:  S = R b + w y/2 = Bn + w y/2 ; H = 2E^2 - b S
S3 = Bn + w3 * y3 * K3(half)
# H R = 2E^2 R - Bn S3
HR = K3(2 * E0 * E0) * R3 - Bn * S3
Pm3 = K3(k) + K3(3 * c) * m3 - K3(3 * d * half) * m3 * m3 - K3(g * half) * m3 * m3 * m3
A1 = (w3 * w3 * K3(half) * Pm3 - (K3(d) + K3(g) * m3) * K3(quarter)) * R3 + x3 * HR  # NG * R
# A2: (R b')' - Phi,  b = Bn/R
bprime = d3((Bn, 1, 0))
RbN, i, j = bprime  # R b' = RbN / (R^(i-1) w^j)
Rb = (RbN, i - 1, j)
dRb = d3(Rb)
N, i, j = dRb
PhiN3 = w3 * w3 * (K3(c) - K3(d) * m3 - K3(g * half) * m3 * m3) - K3(g * half)  # Phi = PhiN3 / w
A2 = N - PhiN3 * R3 ** i * w3 ** (j - 1)
print(f"Q=0 case: A1 degree {A1.total_degree()} ({len(A1)} terms), A2 degree {A2.total_degree()} ({len(A2)} terms)")
names3 = ["x", "y", "m"]
allunit3 = True
for a, bb in [("x", "y"), ("x", "m"), ("y", "m")]:
    fixed = {a: rng.randrange(1, PR), bb: rng.randrange(1, PR)}
    free = [v for v in names3 if v not in fixed]
    subs = [P_.subs(fixed) for P_ in (A1, A2, R3 * w3)]
    ctx4 = flint.nmod_mpoly_ctx.get(tuple(free), modulus=PR)
    idx = [names3.index(v) for v in free]
    conv = lambda p: ctx4.from_dict({tuple(e[i] for i in idx): int(c_) for e, c_ in zip(p.monoms(), p.coeffs())})  # noqa: E731
    s1, s2, gg = (conv(P_) for P_ in subs)
    script = "\n".join([singular.ring(PR, free + ["z"]),
                        f"ideal I = {s1}, {s2}, z*({gg}) - 1;", "ideal G = std(I);",
                        singular.emit("dim", "dim(G)")])
    run = singular.run(script, timeout=600, max_rss_gb=3.5, cores="0-7")
    if not run.ok:
        print("NO ANSWER", run.reason); sys.exit(3)
    print(f"Q=0 case, fix {a},{bb}: dim {run.values['dim']}", flush=True)
    allunit3 &= int(run.values["dim"]) == -1
print("Q=0 case: V(A1, A2) has dimension <= 1 in (x, y, m):", allunit3)

# ---------------- invariance (argument 5 = "inv"): does V(N1,N2,N3) contain flow-invariant curves?
if len(sys.argv) > 5 and sys.argv[5] == "inv":
    N4 = deriv(conds[2])
    print(f"N4: total degree {N4[0].total_degree()}, {len(N4[0])} terms", flush=True)
    for var in names:
        fixed = {var: rng.randrange(1, PR)}
        r3, _ = solve_unit(polys, fixed, guard)
        r4, _ = solve_unit(polys + [N4[0]], fixed, guard)
        print(f"fix {var}: (N1,N2,N3): (dim, vdim) = {r3};  with N4: {r4}", flush=True)
        if r3 is None or r4 is None:
            print("NO ANSWER"); sys.exit(3)
    # Q = 0 branch: A1' along the reduced 3-dimensional flow
    A1d, i_, j_ = d3((A1, 0, 0))
    for var in names3:
        fixed = {var: rng.randrange(1, PR)}
        free = [v for v in names3 if v not in fixed]
        ctx4 = flint.nmod_mpoly_ctx.get(tuple(free), modulus=PR)
        idx = [names3.index(v) for v in free]
        conv = lambda p: ctx4.from_dict({tuple(e[i] for i in idx): int(c_) for e, c_ in zip(p.monoms(), p.coeffs())})  # noqa: E731
        res = []
        for plist in ((A1, A2), (A1, A2, A1d)):
            ss = [conv(P_.subs(fixed)) for P_ in plist]
            gg = conv((R3 * w3).subs(fixed))
            script = "\n".join([singular.ring(PR, free + ["z"]),
                                "ideal I = " + ", ".join(str(t_) for t_ in ss) + f", z*({gg}) - 1;",
                                "ideal G = std(I);", singular.emit("dim", "dim(G)"), singular.emit("vdim", "vdim(G)")])
            run = singular.run(script, timeout=600, max_rss_gb=3.5, cores="0-7")
            if not run.ok:
                print("NO ANSWER", run.reason); sys.exit(3)
            res.append((run.values["dim"], run.values["vdim"]))
        print(f"Q=0 case, fix {var}: (A1,A2): (dim, vdim) = {res[0]};  with A1': {res[1]}", flush=True)
