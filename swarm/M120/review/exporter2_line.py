"""M120 referee: lane/exporter2.py (sha256 below) patched to a line (a, b) = (A g, B1 g) of the parameter space,
so that the line systems written by the astra-AX exporter with a and b substituted (raw_i_m7_L101.json,
raw_i_m7_Lm201.json, raw_m7_bg.json, raw_m7_b-g4.json) are compared with a second program on all their groups.
Only three changes: the variable list has g only; gen["b"] = B1 g and gen["a"] = A g; U_1 always carries a.
Usage: python3 exporter2_line.py M REFERENCE.json A B1
"""
"""M120: a second implementation of the selected finite-stage equations of swarm/M112/astra/PROOF.md, Sec. 1-2
(a = -2 s0 = 0), in python-flint; compared with the exporter's output (lane/raw29.json for M = 6, lane/raw_m7.json for
M = 7).  It is written from the formulas of PROOF.md, not from verify.py's Singular program:

  B_1 = (y + b z, x, b x),  U_1 = (y + c z, -x, -c x),  c = b + g                                   [(2), a = 0]
  for k >= 2:  Q = sum_{d=1}^{k-1} U_d . B_{k-d},  (E_x, 2A, E_z) = -2 sum S_{U_d} B_{k-d},  P = -d_y Q - A
  chi_{k+1} = I_y^2 P + C([P]_0, b_k x^k z) + y C([d_y P]_0, -r_k x^k - [Q]_l),   B_k = grad chi_{k+1}     [(4)]
  C(f, h) = sum_d (-I_z^2 d_x^2)^d (h - I_z^2 f)
  U_{k,y} = -d_y chi_{k+1} - Q;  [U_{k,x}]_0 = X_k = sum_{l odd} t_{k,l} x^(k-l) z^l;
  [U_{k,z}]_0 = i_k x^k - I_z([A]_0 + d_x X_k);  U_{k,d} = [U_{k,d}]_0 + I_y(E_d - d_d U_{k,y})  (d = x, z)   [(3), (5)]
  Sec. 2: at each 4 <= k <= M + 1 the coefficients of x^(k-3-l) z^l (l odd) of Delta P eliminate t_{k-1,l+2}
  (constant pivots); the selected equations are the coefficients of x^(k-3-j-l) y^j z^l of Delta P, j >= 1, j + l odd,
  with d = k - 2 - floor((j-1)/2) <= M; truncation by the weights (x, y, z) -> (2, 1, 2): n = 2M + 2, y-components
  of U, B and Q through n, x- and z-components and A through n - 1, E_x, E_z through n - 2, chi through n + 1.

Output: the equations grouped by d, each list sorted by (k, j, l), compared as polynomials with the reference file.

`--afree` keeps a (the systems of part (i), e.g. lane/raw_i_m6.json): only U_1 changes, U_{1,z} = (a - c) x.

Usage: swarm/sw run M120 swarm/M120/lane/exporter2.py M [REFERENCE.json] [--low] [--afree]
"""
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

import flint

M = int(sys.argv[1])
ref_path = Path(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else None
LOW = "--low" in sys.argv          # set the unknowns of level > M to 0 (less memory; then the comparison only shows
                                   # that the selected coefficients AT these zeros are the reference polynomials)
last = 2 * M
AFREE = "--afree" in sys.argv      # keep a = -2 s0 as a variable: U_1 = (y + c z, -x, (a - c) x)   [(2) of PROOF.md]
names = ["x", "y", "z", "g"]
LA, LB = Fraction(sys.argv[3]), Fraction(sys.argv[4])
AFREE = True
for k in range(2, (M + 1) if LOW else last):
    names += [f"b{k}", f"r{k}", f"i{k}"] + [f"t{k}j{l}" for l in range(1, k + 1, 2)]
ctx = flint.fmpq_mpoly_ctx.get(tuple(names), "degrevlex")
gen = dict(zip(names, ctx.gens()))
gen["b"] = gen["g"] * flint.fmpq(LB.numerator, LB.denominator)
gen["a"] = gen["g"] * flint.fmpq(LA.numerator, LA.denominator)
X, Y, Z = 0, 1, 2
x, y, z = gen["x"], gen["y"], gen["z"]
zero = ctx.from_dict({})
nvar = len(names)


def jet(f, bound):
    """Terms of weight 2 deg_x + deg_y + 2 deg_z <= bound."""
    return ctx.from_dict({m: c for m, c in f.to_dict().items() if 2 * m[X] + m[Y] + 2 * m[Z] <= bound})


def at0(f, var):
    """f with the variable set to 0."""
    return ctx.from_dict({m: c for m, c in f.to_dict().items() if m[var] == 0})


def d(f, var):
    return f.derivative(var)


def integ(f, var):
    return f.integral(var)


def lap(f):
    return d(d(f, X), X) + d(d(f, Y), Y) + d(d(f, Z), Z)


def cauchy(f, h):
    """C(f, h): the solution of (d_z^2 + d_x^2) C = -f with Cauchy data h at z = 0 (h of z-degree <= 1)."""
    term = h - integ(integ(f, Z), Z)
    total = term
    while True:
        t2 = d(d(term, X), X)
        if t2 == zero:
            return total
        term = -integ(integ(t2, Z), Z)
        total = total + term


def coeff_yz(f, j, l):
    """The coefficient of y^j z^l, with x set to 1: a polynomial in the parameters."""
    out = {}
    for m, c in f.to_dict().items():
        if m[Y] == j and m[Z] == l:
            key = (0, 0, 0) + tuple(m[3:])
            out[key] = out.get(key, 0) + c
    return ctx.from_dict(out)


def substitute(f, var, repl):
    """f with the generator number `var` replaced by the polynomial repl."""
    parts = {}
    for m, c in f.to_dict().items():
        e = m[var]
        key = m[:var] + (0,) + m[var + 1:]
        parts.setdefault(e, {})[key] = c
    total = zero
    for e, dd in parts.items():
        total = total + ctx.from_dict(dd) * repl ** e
    return total


n = 2 * M + 2
c = gen["b"] + gen["g"]
B = {1: [y + gen["b"] * z, x, gen["b"] * x]}
U = {1: [y + c * z, -x, ((gen["a"] - c) if AFREE else -c) * x]}


def stage(k):
    Q = A = Ex = Ez = zero
    for dd in range(1, k):
        u, v = U[dd], B[k - dd]
        Q = Q + u[0] * v[0] + u[1] * v[1] + u[2] * v[2]
        # (S_u v)_i = (1/2) sum_j (d_j u_i + d_i u_j) v_j
        Sx = (2 * d(u[0], X)) * v[0] + (d(u[0], Y) + d(u[1], X)) * v[1] + (d(u[0], Z) + d(u[2], X)) * v[2]
        Sy = (d(u[1], X) + d(u[0], Y)) * v[0] + (2 * d(u[1], Y)) * v[1] + (d(u[1], Z) + d(u[2], Y)) * v[2]
        Sz = (d(u[2], X) + d(u[0], Z)) * v[0] + (d(u[2], Y) + d(u[1], Z)) * v[1] + (2 * d(u[2], Z)) * v[2]
        Ex = Ex - Sx                       # E_x = -2 (S_u v)_x, and Sx above is 2 (S_u v)_x
        A = A - Sy / 2                     # 2A = -2 (S_u v)_y
        Ez = Ez - Sz
    Q = jet(Q, n); A = jet(A, n - 1); Ex = jet(Ex, n - 2); Ez = jet(Ez, n - 2)
    return Q, A, Ex, Ez, -d(Q, Y) - A


t0 = time.time()
selected = []                      # (group, k, j, l, polynomial)
for k in range(2, last + 1):
    Q, A, Ex, Ez, P = stage(k)
    if 4 <= k <= M + 1:
        compat = lap(P)
        for l in range(1, k - 2, 2):
            name = f"t{k - 1}j{l + 2}"
            v = names.index(name)
            ec = coeff_yz(compat, 0, l)
            pivot = d(ec, v)
            assert pivot != zero and pivot.total_degree() == 0, f"plane pivot at k = {k}, l = {l}"
            repl = gen[name] - ec / pivot.leading_coefficient()
            U[k - 1][0] = substitute(U[k - 1][0], v, repl)
            U[k - 1][2] = substitute(U[k - 1][2], v, repl)
            compat = substitute(compat, v, repl)
        Q, A, Ex, Ez, P = stage(k)
    compat = lap(P)
    for j in range(1, k - 2):
        group = k - 2 - (j - 1) // 2
        if group > M:
            continue
        for l in range((j + 1) % 2, k - 2 - j, 2):
            selected.append((group, k, j, l, coeff_yz(compat, j, l)))
    if k == last:
        break
    hi = LOW and k > M
    bk, rk, ik = (zero, zero, zero) if hi else (gen[f"b{k}"], gen[f"r{k}"], gen[f"i{k}"])
    chi = integ(integ(P, Y), Y) + cauchy(at0(P, Y), bk * x ** k * z) \
        + y * cauchy(at0(d(P, Y), Y), -rk * x ** k - at0(at0(Q, Y), Z))
    chi = jet(chi, n + 1)
    Bk = [d(chi, X), d(chi, Y), d(chi, Z)]
    Uy = jet(-Bk[1] - Q, n)
    ux0 = zero
    for l in range(1, k + 1, 2):
        if not hi:
            ux0 = ux0 + gen[f"t{k}j{l}"] * x ** (k - l) * z ** l
    uz0 = ik * x ** k - integ(at0(A, Y) + d(ux0, X), Z)
    Ux = jet(ux0 + integ(Ex - d(Uy, X), Y), n - 1)
    Uz = jet(uz0 + integ(Ez - d(Uy, Z), Y), n - 1)
    B[k] = Bk
    U[k] = [Ux, Uy, Uz]
    print(f"  step {k} done ({time.time() - t0:.0f} s)", flush=True)
selected.sort(key=lambda t: t[:4])
groups = {}
for group, k, j, l, f in selected:
    groups.setdefault(group, []).append(f)
print(f"M = {M}{' (unknowns of level > M set to 0)' if LOW else ''}: equations per group {[len(groups[g]) for g in sorted(groups)]}; {time.time() - t0:.0f} s")


def canon(f):
    return {tuple(sorted((names[i], e) for i, e in enumerate(m) if e)): Fraction(int(cf.p), int(cf.q))
            for m, cf in f.to_dict().items()}


if ref_path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lane")); import maccert
    ref = json.loads(ref_path.read_text())
    rn = ref["names"]
    same, total = 0, 0
    for g in sorted(groups):
        theirs = ref["groups"].get(str(g), [])
        if len(theirs) != len(groups[g]):
            print(f"group {g}: {len(groups[g])} equations here, {len(theirs)} in the reference")
        for mine, text in zip(groups[g], theirs):
            total += 1
            p = maccert.parse(text, rn)
            cp = {tuple(sorted((rn[i], e) for i, e in enumerate(m) if e)): cf for m, cf in p.items()}
            if canon(mine) == cp:
                same += 1
            else:
                print(f"group {g}: an equation differs ({len(canon(mine))} terms here, {len(cp)} in the reference)")
    print(f"RESULT: {same} of {total} selected equations are identical to those of {ref_path.name}"
          + (" (ALL)" if same == total == sum(len(v) for v in ref["groups"].values()) else ""))
