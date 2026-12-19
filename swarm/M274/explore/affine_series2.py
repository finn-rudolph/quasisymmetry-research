"""Exploration (lane M274), truncated arithmetic. See affine_series.py for the equations.
Normal form: psi = x^2 + 4 z^2 + ..., (ii) 4(1+x)psi_x^2 + psi_z^2 = 16 psi + x A(psi), (i) 4(1+x)psi_xx + psi_zz =
(1+x) alpha(psi) + beta(psi). Solves degree by degree; prints the forced values and any inconsistency.
Usage: affine_series2.py N [sym]   (sym: assume psi even in z; default no)"""
import sys, sympy as sp
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
K = N // 2 + 1
A = sp.symbols("A0:%d" % (K + 1)); al = sp.symbols("al0:%d" % (K + 1)); be = sp.symbols("be0:%d" % (K + 1))
# A(0) = 0 by (ii) at degree 1; (i) at degree 0 reads 4*2 + 8 = al0 + be0
sol = {A[0]: sp.Integer(0), be[0]: 16 - al[0]}

def norm(c):
    return sp.cancel(sp.sympify(c).subs(sol))

def add(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + s * v
    return {k: v for k, v in r.items() if v != 0}

def mul(p, q, n):
    r = {}
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            if i + j + k + l <= n:
                r[(i + k, j + l)] = r.get((i + k, j + l), 0) + a * b
    return {k: sp.expand(v) for k, v in r.items() if sp.expand(v) != 0}

def dx(p): return {(i - 1, j): i * a for (i, j), a in p.items() if i > 0}
def dz(p): return {(i, j - 1): j * a for (i, j), a in p.items() if j > 0}
def shift(p, n): return {(i + 1, j): a for (i, j), a in p.items() if i + j + 1 <= n}
def scal(p, c): return {k: sp.expand(c * v) for k, v in p.items()}
def deg(p, n): return {k: v for k, v in p.items() if k[0] + k[1] == n}
def subs_all(p): return {k: sp.expand(norm(v)) for k, v in p.items() if sp.expand(norm(v)) != 0}

def powers(psi, n):
    out = [{(0, 0): sp.Integer(1)}]
    for k in range(1, n // 2 + 1):
        out.append(mul(out[-1], psi, n))
    return out

psi = {(2, 0): sp.Integer(1), (0, 2): sp.Integer(4)}
for n in range(3, N + 1):
    # (ii) at degree n fixes psi_n
    px, pz = dx(psi), dz(psi)
    sq = mul(px, px, n)
    lhs = add(add(scal(sq, 4), scal(shift(sq, n), 4)), mul(pz, pz, n))
    pw = powers(psi, n)
    Af = {}
    for k in range(1, len(pw)):
        Af = add(Af, scal(pw[k], A[k]))
    res = deg(add(add(lhs, scal(psi, 16), -1), shift(Af, n), -1), n)
    psi = add(psi, scal(res, sp.Rational(-1, 16 * (n - 1))))
    psi = subs_all(psi)
    # (i) at degree m = n - 2
    m = n - 2
    pxx, pzz = dx(dx(psi)), dz(dz(psi))
    pw = powers(psi, m)
    alf, bef = {}, {}
    for k in range(0, len(pw)):
        alf = add(alf, scal(pw[k], al[k])); bef = add(bef, scal(pw[k], be[k]))
    e = add(add(scal(pxx, 4), scal(shift(pxx, m), 4)), pzz)
    e = add(add(add(e, alf, -1), shift(alf, m), -1), bef, -1)
    eqs = [sp.expand(norm(v)) for v in deg(e, m).values()]
    eqs = [q for q in eqs if q != 0]
    if eqs:
        syms = sorted(set().union(*[q.free_symbols for q in eqs]), key=str)
        s = sp.solve(eqs, syms, dict=True)
        print("degree", m, ":", len(eqs), "equations in", syms, "->", s, flush=True)
        if not s:
            print("INCONSISTENT at degree", m)
            for q in eqs:
                print("   ", sp.factor(q))
            break
        if len(s) > 1:
            print("   several branches, taking the first")
        sol = {k: sp.cancel(v.subs(s[0])) for k, v in sol.items()}
        sol.update(s[0])
        psi = subs_all(psi)
    else:
        print("degree", m, ": no new equation", flush=True)
print("forced:", {k: v for k, v in sorted(sol.items(), key=lambda kv: str(kv[0]))})
print("psi:", sp.expand(sum(v * sp.Symbol("x")**i * sp.Symbol("z")**j for (i, j), v in sorted(subs_all(psi).items()))))
# For psi~ = h(psi) with toroidal profile F: |B|^2 q = h'^2 (q A + 16 psi - A) + F^2, and by Grad-Shafranov
# d/dpsi [F^2 + h'^2 (16 psi - A)] = h'^2 (16 - A' - 2 beta). The coefficients of 16 - A' - 2 beta:
t = sp.Symbol("t")
Aser = sum(sol.get(A[k], A[k]) * t**k for k in range(1, K + 1))
bser = sum(sol.get(be[k], be[k]) * t**k for k in range(0, K + 1))
comb = sp.expand(16 - sp.diff(Aser, t) - 2 * bser)
known = [k for k in range(0, K) if not (sp.sympify(sol.get(A[k + 1], A[k + 1])).free_symbols
                                        or sp.sympify(sol.get(be[k], be[k])).free_symbols)]
print("coefficients of 16 - A' - 2 beta at the orders where both are forced:",
      {k: comb.coeff(t, k) for k in known})
