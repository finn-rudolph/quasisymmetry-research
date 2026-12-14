"""X178 statement referee: exact checks behind three of the eight existence claims of the witnesses.

W20a  The first existence claim of ParticularAlgebraicity_witness at rational data.
W22a  The reflection used by the first claim of ParticularConics_witness (n < 0), on random data.
W23b  The P5 rows do not contain j4 or a quartic pair (second claim of QuarticRigidity_witness).

W20a in detail.

The definitions are those of rows_check.py (my transliteration of DiskPolynomial, PressureSources,
PressureShape, PressureRows, PressureProfiles and the conic of PressureArc), loaded from that file with the
series cap raised from 26 to 44. Coefficient functions are exact rational power series at l = 0.

Data: the full-speed conic a = 1 with A = 41/9, n = omega = 1/30, I2 = 3/80, l0 given by
cos(2 omega l0) = 4/5, sin(2 omega l0) = 3/5 and the root taken negative (a shift of the phase by pi), no
transported pair, pp = 0. These satisfy (A^2-1) r^2 n^2 + 2r - A/2 = 0 with r = I2/n = 9/8, which is the
value of pp forced by P4 on this conic (rows_check T6, X164 controls).

Claim tested: there are real profile constants for which Riccati, Q 2, C 3 2, Q 3 (that is P4) and C 4 3
vanish identically, with G_c = 0. With no pair of degree three, C (d.without 3) 4 3 = C d 4 3.
"Vanishes" below means: every tracked Taylor coefficient at l = 0 is zero; the number tracked is printed.

Run:  SW_CORES=0-3 SW_MEM_GB=4 swarm/sw run X178 -u swarm/X178/review/witness_checks.py
"""
import pathlib

_src = pathlib.Path(__file__).with_name("rows_check.py").read_text()
_head = _src.split('print("T1', 1)[0]
assert "CAP = 26" in _head
exec(compile(_head.replace("CAP = 26", "CAP = 44"), "rows_check_head", "exec"))

import sympy as sp

A, OM, I2 = fmpq(41, 9), fmpq(1, 30), fmpq(3, 80)
S, C0, S0 = fmpq(-40, 9), fmpq(4, 5), fmpq(3, 5)


def conic(b, **prof):
    assert A * A - 1 == S * S and C0 * C0 + S0 * S0 == 1 and A > 1
    th = fmpq_series([fmpq(0), 2 * OM])
    Ks = cs(A) + cs(S) * (cs(C0) * th.cos() + cs(S0) * th.sin())
    assert Ks.coeffs()[0] == 1
    k = Ks.sqrt()
    sigma = k.derivative() / k / cs(OM)
    tau = cs(I2) - cs(OM) / Ks
    d = Data(dict(b), OM, I2, 0, 0, 0, 0, 0, 0, 0, k, tau, sigma, {})
    return d.change(**prof) if prof else d


def coeff_list(f, n):
    c = list(f.coeffs())
    return (c + [fmpq(0)] * n)[:n]


def to_sp(c):
    return sp.Rational(int(c.p), int(c.q))


def to_q(c):
    c = sp.Rational(c)
    return fmpq(int(c.p), int(c.q))


def affine_solve(fun, names):
    """fun(theta) is a list of series, affine in theta. Solve fun = 0 on all tracked coefficients."""
    m = len(names)
    zero = [fmpq(0)] * m
    base = fun(zero)
    cols = []
    for i in range(m):
        e = list(zero)
        e[i] = fmpq(1)
        r = fun(e)
        cols.append([r[j] - base[j] for j in range(len(base))])
    th = [rat() for _ in range(m)]
    chk = fun(th)
    for j in range(len(base)):
        lin = base[j]
        for i in range(m):
            lin = lin + cs(th[i]) * cols[i][j]
        assert is_zero(chk[j] - lin), "not affine"
    rowsM, rhs, used = [], [], []
    for j in range(len(base)):
        nco = min([base[j].prec] + [c[j].prec for c in cols])
        used.append(nco)
        for r in range(nco):
            rowsM.append([to_sp(coeff_list(cols[i][j], nco)[r]) for i in range(m)])
            rhs.append(-to_sp(coeff_list(base[j], nco)[r]))
    seen = [n for i, n in enumerate(names) if any(rowsM[r][i] != 0 for r in range(len(rowsM)))]
    return sp.linsolve((sp.Matrix(rowsM), sp.Matrix(rhs)), sp.symbols(names)), used, seen


def pick(sol, names):
    (s,) = tuple(sol)
    free = sorted(set().union(*[e.free_symbols for e in s]), key=str)
    vals = [e.subs({f: 0 for f in free}) for e in s]
    return [to_q(v) for v in vals], [str(f) for f in free]


print("W20a  the zero-norm, zero-residual P4 witness of statement 20 at rational data", flush=True)
r, x = I2 / OM, OM * OM
ok("pp = n^2((A^2-1) r^2 n^2 + 2r - A/2) = 0 at A = 41/9, n = 1/30, I2 = 3/80",
   x * ((A * A - 1) * r * r * x + 2 * r - A / 2) == 0)
d0 = conic({})
ok("Riccati on the conic", is_zero(d0.riccati()))
ok("G_c = 0 on the conic (p_d = 0 and Y = 0 separately)", is_zero(d0.Gc()) and is_zero(d0.pD()) and is_zero(d0.Yc()))
ok("k is not constant: k'(0) != 0", d0.k.coeffs()[1] != 0)
ok("k > 0 on the whole line: A - sqrt(A^2-1) = 1/9 > 0", A + S == fmpq(1, 9))

N2 = ["b20", "b11", "b02"]
K2 = [(2, 0), (1, 1), (0, 2)]
sol2, used2, _ = affine_solve(lambda th: [Qrow(conic(dict(zip(K2, th))), 2)], N2)
print("     zero set of Q 2 in", N2, "at pp = 0:", sol2, " coefficients used:", used2, flush=True)
ok("Q 2 = 0 is solvable at pp = 0", sol2 != sp.EmptySet)
v2, free2 = pick(sol2, N2)
ok("the solution is unique, with b11 = 0 and b02 - b20 = -1/2",
   free2 == [] and v2[1] == 0 and v2[2] - v2[0] == fmpq(-1, 2))
b = dict(zip(K2, v2))

N3 = ["c30", "c21", "c12", "c03", "I4", "j2"]
K3 = [(3, 0), (2, 1), (1, 2), (0, 3)]


def rows3(th):
    bb = dict(b)
    bb.update(zip(K3, th[:4]))
    d = conic(bb, I4=th[4], j2=th[5])
    return [C(d, 3, 2), Qrow(d, 3)]


sol3, used3, _ = affine_solve(rows3, N3)
print("     zero set of (C 3 2, Q 3) in", N3, ":", sol3, " coefficients used:", used3, flush=True)
ok("C 3 2 = Q 3 = 0 is solvable", sol3 != sp.EmptySet)
v3, free3 = pick(sol3, N3)
ok("one free constant c03 (set to 0), c21 = c03, j2 = n(1 - 2 A I2^2)/4",
   free3 == ["c03"] and v3[1] == 0 and v3[5] == OM * (1 - 2 * A * I2 * I2) / 4)
b.update(zip(K3, v3[:4]))
prof = {"I4": v3[4], "j2": v3[5]}

N4 = ["e40", "e31", "e22", "e13", "e04", "I6", "pp2", "j4", "pp4"]
K4 = [(4, 0), (3, 1), (2, 2), (1, 3), (0, 4)]


def data4(th):
    bb = dict(b)
    bb.update(zip(K4, th[:5]))
    return conic(bb, I6=th[5], pp2=th[6], j4=th[7], pp4=th[8], **prof)


sol4, used4, seen4 = affine_solve(lambda th: [C(data4(th), 4, 3)], N4)
print("     C 4 3 depends on", seen4, flush=True)
print("     zero set of C 4 3 in", N4, ":", sol4, " coefficients used:", used4, flush=True)
ok("C 4 3 = 0 is solvable", sol4 != sp.EmptySet)
v4, free4 = pick(sol4, N4)
d = data4(v4)
print("     chosen constants (free ones set to 0: %s):" % ", ".join(free4), flush=True)
print("       b:", {key: str(val) for key, val in sorted(d.b.items())}, flush=True)
print("       n = %s, I2 = %s, I4 = %s, I6 = %s, j2 = %s, j4 = %s, pp = %s, pp2 = %s, pp4 = %s"
      % (d.n, d.I2, d.I4, d.I6, d.j2, d.j4, d.pp, d.pp2, d.pp4), flush=True)
rows = {"Riccati": d.riccati(), "Q 2": Qrow(d, 2), "C 3 2": C(d, 3, 2), "Q 3": Qrow(d, 3),
        "C 4 3": C(d, 4, 3), "C (without 3) 4 3": C(d.without(3), 4, 3)}
for name, f in rows.items():
    ok("%s vanishes on %d tracked coefficients" % (name, f.prec), f.prec >= 20 and is_zero(f))
ok("pp = 0 and no transported pair", d.pp == 0 and d.modes == {})

both, _, _ = affine_solve(lambda th: [C(data4(th), 4, 2), C(data4(th), 4, 3), Qrow(data4(th), 4)], N4)
print("     control: zero set of (C 4 2, C 4 3, Q 4), that is P5, at these (A, n, I2):", both, flush=True)
print("     (P5 on the full-speed conic needs the two scalar conditions of X164; the witness asks P4 only)",
      flush=True)

# =============== W22a: reflection of the rows through level five ===============
print("W22a  reflection: negate n, I2, I4, I6, j2, j4, sigma, tau and every b i j with j odd", flush=True)
P5ROWS = [("Q", 2), ("C", 3, 2), ("Q", 3), ("C", 4, 2), ("C", 4, 3), ("Q", 4)]
SIGNS = [1, -1, 1, -1, 1, 1]          # X151 level5, "(+,-,+,-,+,+)"
for trial in (1, 2):
    bb = {(i, m - i): rat() for m in (2, 3, 4) for i in range(m + 1)}
    dr = Data(bb, rat(), rat(), rat(), rat(), rat(), rat(), rat(), rat(), rat(),
              rseries(lead=fmpq(random.randint(2, 5), 3)), rseries(), rseries(), {})
    bm = {key: (-val if key[1] % 2 else val) for key, val in bb.items()}
    dm = Data(bm, -dr.n, -dr.I2, -dr.I4, -dr.I6, -dr.j2, -dr.j4, dr.pp, dr.pp2, dr.pp4,
              dr.k, cs(-1) * dr.tau, cs(-1) * dr.sigma, {})
    ok("trial %d: the Riccati expression is odd" % trial, is_zero(dr.riccati() + dm.riccati())
       and not is_zero(dr.riccati()))
    for r_, sg in zip(P5ROWS, SIGNS):
        f, g = row(dr, r_), row(dm, r_)
        ok("trial %d: %s of the reflected data = %+d times the row (nonzero, %d coefficients)"
           % (trial, " ".join(map(str, r_)), sg, min(f.prec, g.prec)),
           is_zero(g - cs(sg) * f) and not is_zero(f))
print("     so P5 is preserved; pp, pp2 are unchanged and HasConicOn 1 A omega 0 goes to HasConicOn 1 A (-omega) 0",
      flush=True)

# =============== W23b: what the P5 rows see ===============
print("W23b  P5 rows on random data: no dependence on j4, I6, pp4 or on the quartic pairs", flush=True)
bb = {(i, m - i): rat() for m in (2, 3, 4) for i in range(m + 1)}
n0 = rat()
base = Data(bb, n0, rat(), rat(), rat(), rat(), rat(), rat(), rat(), rat(),
            rseries(lead=fmpq(random.randint(2, 5), 3)), rseries(), rseries(), {})
quart = {(4, 2): oscillator(2, n0, rat(), rat()), (4, 4): oscillator(4, n0, rat(), rat())}
alt = base.change(j4=base.j4 + 1, I6=base.I6 + 1, pp4=base.pp4 + 1, modes=quart)
for r_ in P5ROWS:
    f, g = row(base, r_), row(alt, r_)
    ok("%s is unchanged (nonzero, %d coefficients)" % (" ".join(map(str, r_)), min(f.prec, g.prec)),
       is_zero(f - g) and not is_zero(f))
alt2 = base.change(j2=base.j2 + 1)
ok("control: Q 3 does see j2", not is_zero(row(base, ("Q", 3)) - row(alt2, ("Q", 3))))
ok("control: C 5 4 does see the quartic pairs", not is_zero(row(base, ("C", 5, 4)) - row(base.change(modes=quart), ("C", 5, 4))))

print("PASS: %d exact checks in %.0f s" % (passed, time.time() - t0))
