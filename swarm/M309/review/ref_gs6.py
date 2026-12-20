"""M309 referee (extension of ref_gs.py to shape degree 6: psi_7, map degree 6, b_6 with the first |grad Psi_p|^2 and
F corrections): Grad-Shafranov at iota(0) = 0 != iota'(0) on the Boozer disk through shape degree 5, exact and
symbolic in the profiles (own code, python-flint; degree by degree with numeric pivots).

GS for psi = toroidal flux / 2 pi, Psi_p' = iota:  iota^2 Delta* psi + iota iota_psi |grad psi|^2 + R^2 p_psi + F F_psi = 0,
R = 1 - a, Z = c, Delta* = d_aa + d_cc + (1/R) d_a.  Scaling: GS is invariant under (iota, p_psi, FF_psi) ->
(l iota, l^2 p_psi, l^2 FF_psi) with psi(R, Z) fixed, so i1 = 1 loses nothing (F = 1 + O(rho^6) is the only
change, and it is not read below).  iota = psi + i2 psi^2 + i3 psi^3, p_psi = P2 q^2 + P3 q^3 + P4 q^4,
F F_psi = F2 q^2 + F3 q^3 + F4 q^4 (q = 2 psi; p_psi(0) = (p_psi)_q(0) = 0 and FF likewise are forced at degrees
0-3; F2 from degree 4; F3, F4 from the existence of the Boozer angle).
Boozer disk (u, v): u^2 + v^2 = 2 psi and d(u, v)/d(a, c) = R B^2/(G + iota I) = 1/R + O(rho^6)
[G = F; R^2 B^2 = F^2 + iota^2 |grad psi|^2; iota I = O(rho^6) since I2 = 0; F = 1 + O(rho^6)].
|B| = (F/R)(1 + O(rho^6)) = 1/R + O(rho^6); binormal component of X = Z = c.  Gauge: up-down symmetric
(u even, v odd in c); the kernel in the general gauge is checked to be the rotation theta_B -> theta_B + t(psi).
I(psi) = (iota/2 pi) int_{u^2+v^2<2 psi} Delta* psi / F du dv  (Stokes + divergence theorem; da dc = (R/F) du dv).
Usage (repo root): SW_CORES=6-7 swarm/sw run M309 swarm/M309/review/ref_gs.py
Writes scratch/M309_ref/gs_mine6.json: b_2..b_6, f_2..f_6, I4, I6, I8 as polynomials in (i2, i3, P2, P3, P4).
"""
import json
import os
import time
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

t0 = time.time()
TOPPSI = 7
A = {j: [f"A{j}_{i}" for i in range(j + 1)] for j in range(3, TOPPSI + 1)}
UV = {j: ([f"U{j}_{i}" for i in range(j + 1)], [f"V{j}_{i}" for i in range(j + 1)]) for j in range(2, 7)}
prof = "i2 i3 P2 P3 P4 F3 F4".split()
names = ["a", "c", "x", "y"] + prof + sum(A.values(), []) + sum((U + V for U, V in UV.values()), [])
ctx = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ctx.gens()))
a, c, x, y = g["a"], g["c"], g["x"], g["y"]
zero, one = ctx.constant(0), ctx.constant(1)
F2 = -one - g["P2"]           # GS at degree 4 (checked below)


def conv(p, r, d):
    return sum((p[i]*r[d - i] for i in p if (d - i) in r), zero)


def mul(p, r, top):
    out = {}
    for d in range(top + 1):
        s = conv(p, r, d)
        if s != 0:
            out[d] = s
    return out


def add(*ps):
    out = {}
    for p in ps:
        for d, s in p.items():
            out[d] = out.get(d, zero) + s
    return out


def scal(k, p):
    return {d: k*s for d, s in p.items()}


def deriv(p, var):
    out = {}
    for d, s in p.items():
        t = s.derivative(var)
        if t != 0:
            out[d - 1] = t
    return out


def form(nms, d, X=a, Y=c):
    return sum((g[nm]*X**(d - i)*Y**i for i, nm in enumerate(nms)), zero)


def coeff_list(p, d, X="a", Y="c"):
    """coefficients of X^(d-i) Y^i (i = 0..d) of a form of degree d in (X, Y)."""
    ix, iy = names.index(X), names.index(Y)
    out = [zero]*(d + 1)
    for mon, co in p.to_dict().items():
        assert mon[ix] + mon[iy] == d, (mon, d)
        e = list(mon)
        e[ix] = e[iy] = 0
        out[mon[iy]] += ctx.from_dict({tuple(e): co})
    return out


def linsolve(eqs, unk):
    """eqs: polynomials, linear in the unknown generators unk with RATIONAL coefficients. Returns dict, rank."""
    rows, rhs = [], []
    for e in eqs:
        row = []
        rest = e
        for nm in unk:
            co = e.derivative(nm)
            assert co.is_constant(), f"non-numeric pivot for {nm}"
            row.append(sp.Rational(int(co.constant_coefficient().p), int(co.constant_coefficient().q))
                       if hasattr(co, 'constant_coefficient') else co)
            rest = rest - co*g[nm]
        for nm in unk:
            assert rest.derivative(nm) == 0, "nonlinear in unknowns"
        rows.append(row)
        rhs.append(-rest)
    M = sp.Matrix(rows)
    rk = M.rank()
    # pick independent rows
    pick = []
    for i in range(len(rows)):
        if sp.Matrix([rows[k] for k in pick + [i]]).rank() > len(pick):
            pick.append(i)
    return M, rhs, rk, pick


def numeric(co):
    d = co.to_dict()
    assert all(sum(k) == 0 for k in d), "pivot not numeric"
    val = d.get(tuple([0]*len(names)), fmpq(0))
    return sp.Rational(int(val.p), int(val.q))


def solve_linear(eqs, unk, label):
    rows, rhs = [], []
    for e in eqs:
        row, rest = [], e
        for nm in unk:
            co = e.derivative(nm)
            row.append(numeric(co))
            rest = rest - co*g[nm]
        assert all(rest.derivative(nm) == 0 for nm in unk), "nonlinear"
        rows.append(row)
        rhs.append(-rest)
    M = sp.Matrix(rows)
    rk = M.rank()
    assert rk == len(unk), (label, rk, len(unk))
    pick = []
    for i in range(len(rows)):
        if sp.Matrix([rows[k] for k in pick + [i]]).rank() > len(pick):
            pick.append(i)
        if len(pick) == len(unk):
            break
    Minv = sp.Matrix([rows[k] for k in pick]).inv()
    solv = {}
    for ii, nm in enumerate(unk):
        val = zero
        for jj, k in enumerate(pick):
            e = Minv[ii, jj]
            if e != 0:
                val += rhs[k]*fmpq(int(e.p), int(e.q))
        solv[nm] = val
    # consistency of all equations
    for e in eqs:
        assert subs(e, solv) == 0, f"{label}: inconsistent"
    return solv, rk


def subs(p, sol):
    if not sol:
        return p
    keys = list(sol)
    vals = [sol[k] for k in keys]
    gens = [g[nm] if nm not in sol else sol[nm] for nm in names]
    return p.compose(*gens)


def subs_dict(P, sol):
    return {d: subs(s, sol) for d, s in P.items()}


def gs_series(psi, top):
    q = scal(2, psi)
    psi2 = mul(psi, psi, top)
    psi3 = mul(psi2, psi, top)
    iota = add(psi, scal(g["i2"], psi2), scal(g["i3"], psi3))
    iotap = add({0: one}, scal(2*g["i2"], psi), scal(3*g["i3"], psi2))
    invR = {n: a**n for n in range(top + 1)}
    dstar = add(deriv(deriv(psi, "a"), "a"), deriv(deriv(psi, "c"), "c"), mul(invR, deriv(psi, "a"), top))
    grad2 = add(mul(deriv(psi, "a"), deriv(psi, "a"), top), mul(deriv(psi, "c"), deriv(psi, "c"), top))
    q2 = mul(q, q, top)
    q3 = mul(q2, q, top)
    q4 = mul(q3, q, top)
    pps = add(scal(g["P2"], q2), scal(g["P3"], q3), scal(g["P4"], q4))
    FF = add(scal(F2, q2), scal(FVAL.get("F3", g["F3"]), q3), scal(FVAL.get("F4", g["F4"]), q4))
    R2 = {0: one, 1: -2*a, 2: a*a}
    return add(mul(mul(iota, iota, top), dstar, top), mul(mul(iota, iotap, top), grad2, top),
               mul(R2, pps, top), FF), dstar


sol = {}
FVAL = {}
psi = {2: (a*a + c*c)*fmpq(1, 2)}
gs, _ = gs_series(psi, 4)
for d in range(5):
    assert subs(gs.get(d, zero), sol) == 0, d
print("GS degrees 0-4 hold with psi_2 round, F2 = -1 - P2", flush=True)


def gs_stage(j):
    psi[j] = form(A[j], j)
    gs, _ = gs_series(psi, j + 2)
    eqs = [e for e in coeff_list(gs[j + 2], j + 2) if e != 0]
    s, rk = solve_linear(eqs, A[j], f"psi_{j}")
    psi[j] = subs(psi[j], s)
    print(f"psi_{j}: GS degree {j + 2}: {len(eqs)} equations, rank {rk} = {j + 1} unknowns  "
          f"({time.time() - t0:.1f} s)", flush=True)


U = {1: a}
V = {1: c}


def map_stage(j, extra):
    Un, Vn = UV[j]
    # general gauge: rank and kernel
    U[j], V[j] = form(Un, j), form(Vn, j)
    UU = mul(U, U, j + 1)
    VV = mul(V, V, j + 1)
    e1 = coeff_list(UU.get(j + 1, zero) + VV.get(j + 1, zero) - 2*psi[j + 1], j + 1)
    J = add(mul(deriv(U, "a"), deriv(V, "c"), j - 1), scal(-1, mul(deriv(U, "c"), deriv(V, "a"), j - 1)))
    e2 = coeff_list(J.get(j - 1, zero) - a**(j - 1), j - 1)
    eqs = [e for e in e1 + e2 if e != 0]
    unk_all = Un + Vn
    M = sp.Matrix([[numeric(e.derivative(nm)) for nm in unk_all] for e in eqs])
    ker = M.nullspace()
    rot = None
    if j % 2 == 1:
        # rotation theta -> theta + t q^((j-1)/2): dU = -t q^.. c, dV = t q^.. a
        qq = (a*a + c*c)**((j - 1)//2)
        dU, dV = coeff_list(-qq*c, j), coeff_list(qq*a, j)
        rot = sp.Matrix([numeric(z) for z in dU] + [numeric(z) for z in dV])
    print(f"map degree {j}: {len(eqs)} equations in {len(unk_all)} unknowns, rank {M.rank()}; kernel dim "
          f"{len(ker)}" + ("" if rot is None else f"; kernel = rotation: {len(ker) == 1 and (M*rot).is_zero_matrix}"),
          flush=True)
    # symmetric gauge
    sym = {Un[i]: zero for i in range(1, j + 1, 2)}
    sym.update({Vn[i]: zero for i in range(0, j + 1, 2)})
    eqs_s = [subs(e, sym) for e in eqs]
    eqs_s = [e for e in eqs_s if e != 0]
    unk = [nm for nm in unk_all if nm not in sym] + extra
    s, rk = solve_linear(eqs_s, unk, f"map_{j}")
    s.update(sym)
    U[j], V[j] = subs(U[j], s), subs(V[j], s)
    return {k_: s[k_] for k_ in extra}


gs_stage(3)
gs_stage(4)
map_stage(2, [])
f3 = map_stage(3, ["F3"])
print("toroidal-flux compatibility: F3 =", f3["F3"], flush=True)
for dct in (psi, U, V):
    for kk in dct:
        dct[kk] = subs(dct[kk], f3)
sol.update(f3)
FVAL["F3"] = f3["F3"]
gs_stage(5)
gs_stage(6)
map_stage(4, [])
f4 = map_stage(5, ["F4"])
print("toroidal-flux compatibility: F4 =", f4["F4"], flush=True)
for dct in (psi, U, V):
    for kk in dct:
        dct[kk] = subs(dct[kk], f4)
sol.update(f4)
FVAL["F4"] = f4["F4"]
gs_stage(7)
map_stage(6, [])

# full checks: GS through degree 8, map conditions through degree 6 / Jacobian through 4
gs, dstar = gs_series(psi, 9)
gs = subs_dict(gs, sol)
assert all(gs.get(d, zero) == 0 for d in range(10)), "GS residual"
UU = add(mul(U, U, 7), mul(V, V, 7))
assert all(UU.get(d, zero) - 2*psi.get(d, zero) == 0 for d in range(2, 8))
J = add(mul(deriv(U, "a"), deriv(V, "c"), 5), scal(-1, mul(deriv(U, "c"), deriv(V, "a"), 5)))
assert all(J.get(d, zero) == a**d for d in range(6))
print(f"checks: GS = 0 through degree 9; u^2 + v^2 = 2 psi through 7; Jacobian = 1/R through 5  "
      f"({time.time() - t0:.1f} s)", flush=True)

# inverse map (a, c)(x, y) through degree 5
TOP = 6


def compose(P, ainv, cinv, top):
    """P: dict of forms in (a, c); returns dict of forms in (x, y) through top."""
    apow = {0: {0: one}}
    cpow = {0: {0: one}}
    for n in range(1, top + 1):
        apow[n] = mul(apow[n - 1], ainv, top)
        cpow[n] = mul(cpow[n - 1], cinv, top)
    out = {}
    ia, ic = names.index("a"), names.index("c")
    for d, s in P.items():
        for mon, co in s.to_dict().items():
            m, n = mon[ia], mon[ic]
            e = list(mon)
            e[ia] = e[ic] = 0
            k = ctx.from_dict({tuple(e): co})
            term = mul(apow[m], cpow[n], top)
            for dd, tt in term.items():
                out[dd] = out.get(dd, zero) + k*tt
    return out


ainv, cinv = {1: x}, {1: y}
Uh = {d: s for d, s in U.items() if d >= 2}
Vh = {d: s for d, s in V.items() if d >= 2}
for it in range(TOP):
    ca = compose(Uh, ainv, cinv, TOP)
    cc = compose(Vh, ainv, cinv, TOP)
    ainv = add({1: x}, scal(-1, ca))
    cinv = add({1: y}, scal(-1, cc))
    ainv = {d: s for d, s in ainv.items() if s != 0}
    cinv = {d: s for d, s in cinv.items() if s != 0}
chk_u = add(compose(U, ainv, cinv, TOP))
chk_v = add(compose(V, ainv, cinv, TOP))
assert all(chk_u.get(d, zero) == (x if d == 1 else zero) for d in range(1, TOP + 1))
assert all(chk_v.get(d, zero) == (y if d == 1 else zero) for d in range(1, TOP + 1))
# b = sqrt(F^2 + iota^2 |grad psi|^2)/R; F^2 = 1 + sum_k F_k q^(k+1)/(k+1); through degree 6 the correction is
# (F2/3 + 1/4) q^3 inside the square root (iota = q/2 + ..., |grad psi|^2 = q + O(rho^3))
bser = {0: one}
pw = {0: one}
for n in range(1, TOP + 1):
    pw = mul(pw, ainv, TOP)
    bser = add(bser, pw)
qxy = x*x + y*y
corr6 = (F2*fmpq(1, 3) + fmpq(1, 4))*qxy**3*fmpq(1, 2)      # sqrt(1 + e) = 1 + e/2 + O(e^2), e = O(rho^6)
# check the correction from its definition in (a, c), composed with the inverse map
grad2 = add(mul(deriv(psi, "a"), deriv(psi, "a"), 6), mul(deriv(psi, "c"), deriv(psi, "c"), 6))
iota_ac = add(psi, scal(g["i2"], mul(psi, psi, 6)))
e_ac = add(mul(mul(iota_ac, iota_ac, 6), grad2, 6), scal(F2*fmpq(1, 3), mul(mul(scal(2, psi), scal(2, psi), 6), scal(2, psi), 6)))
e_xy = compose({d: subs(s_, sol) for d, s_ in e_ac.items()}, ainv, cinv, 6)
assert all(e_xy.get(d, zero) == 0 for d in range(6)) and e_xy[6] == 2*corr6, "correction"
bser[6] = bser[6] + corr6
out = {}
for d in range(2, TOP + 1):
    cl = coeff_list(bser[d], d, "x", "y")
    out.update({f"b{d}_{i}": str(cl[i]) for i in range(d + 1)})
    cf = coeff_list(cinv.get(d, zero), d, "x", "y") if d in cinv else [zero]*(d + 1)
    out[f"f{d}"] = str(cf[0])
assert bser[1] == x
# I(psi)
D_xy = compose({d: subs(s_, sol) for d, s_ in dstar.items() if d <= 4}, {k_: v_ for k_, v_ in ainv.items() if k_ <= 4}, {k_: v_ for k_, v_ in cinv.items() if k_ <= 4}, 4)
Q = sp.Symbol("Q")


def dfact(n):
    o = 1
    while n > 1:
        o *= n
        n -= 2
    return o


integral = sp.Integer(0)       # (1/2pi) int over the disk of radius sqrt(Q)
for d, s in D_xy.items():
    if d % 2:
        continue
    cl = coeff_list(s, d, "x", "y")
    for i, co in enumerate(cl):
        if i % 2 == 0 and (d - i) % 2 == 0 and co != 0:
            mth = sp.Rational(dfact(d - i - 1)*dfact(i - 1), dfact(d))
            integral += sp.sympify(str(co).replace("^", "**"))*mth*Q**sp.Rational(d + 2, 2)/(d + 2)
i2s, i3s = sp.symbols("i2 i3")
iota_Q = Q/2 + i2s*Q**2/4 + i3s*Q**3/8
Iser = sp.expand(iota_Q*integral)
for kq in (1, 2, 3, 4):
    out[f"I{2*kq}"] = str(sp.factor(Iser.coeff(Q, kq)))
out["F3"], out["F4"] = str(sol["F3"]), str(sol["F4"])
os.makedirs("scratch/M309_ref", exist_ok=True)
json.dump(out, open("scratch/M309_ref/gs_mine6.json", "w"), indent=0)
for kk, vv in out.items():
    print(f"   {kk} = {vv}")
print(f"done ({time.time() - t0:.1f} s)")
