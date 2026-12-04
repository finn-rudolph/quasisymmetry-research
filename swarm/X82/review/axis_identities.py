"""Referee check of X82's axis identities (proof.md (2), (3), (5)) on exact jets of the pressure one-system.

Second route, from the equations on: the Cartesian residuals of statements/AXp.md Section 3.2 (u = (B + grad psi x B)/F,
curl B = -P(psi) u - l(psi) B, div B = 0, B.grad psi = 0, G.grad F = 0), but at a GENERIC axis-type point (no
stellarator symmetry, no parity), with B(0) = e_y, psi(0) = 0, grad psi(0) = 0 only. The conditions of degree <= L-2
are solved degree by degree (linear in B_{k+1}, psi_{k+1}, P_j, l_j at degree k) over Q, the free unknowns set to
random rationals. On the resulting exact jet:
  the axis is the field line gamma' = B(gamma) through 0 (Taylor series in the flow time t);
  kappa, tau, Frenet N, L at 0 and kappa'(0) (arclength), from gamma;
  A_ij = <nabla_{e_j} B, e_i>/b with (e_1, e_2) = (N, L);
  K = c(psi) u with c = exp(int l), Psi with dPsi = c dpsi; at 0: F_0 = g(B,K) = 1, a = |K| = 1, b = 1,
  Hess Psi = Hess psi, S_K = sym grad u.
Tested at 0 (each an exact equality, sqrt included):
  (2)  b (A21 - A12) = J_T = <curl B, T>
  (3a) nu    := tau + A12      = -Hess Psi(L, L) / F_0
  (3b) sigma := kappa'/kappa + A11 = -Hess Psi(N, L) / F_0
  (1)  W := det(grad H, grad G, B) = 4 b^6 kappa^2 nu       (H = |B|^2, G = B(H))
  (5a) S_K(N, N) = -a kappa'/kappa
  (5b) S_K(N, L) = -a sigma'/(2 nu),  sigma(s) = -Hess psi(N(s), L(s)) along the axis
Also reported: grad H(0) = 2 b^2 kappa N (force balance on the axis), and the AX_p-normalised forms where they apply.
Run: SW_CORES=0-3 swarm/sw run X82 swarm/X82/review/axis_identities.py L seed [sym]
  sym: a stellarator-symmetric crossing in the normal form of AXp.md 4.1; then also the lane's crossing dictionary
  (proof.md, 'Normalized crossing'): kappa = 1, N = e_x, L = -e_z, tau = g0/2 - h0 - p0 - l0, S(N,L) = s0,
  sigma' = -g0 s0, nu = g0/2.
"""
import sys
import random
import itertools
import sympy as sp

L = int(sys.argv[1]) if len(sys.argv) > 1 else 5
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
SYM = len(sys.argv) > 3 and sys.argv[3] == 'sym'   # stellarator-symmetric crossing in the normal form of AXp.md 4.1
rng = random.Random(seed)


def rr():
    return sp.Rational(rng.randint(-9, 9), rng.randint(1, 5))


X = sp.symbols('x y z')


def monos(d):
    return [m for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]


# ---- truncated polynomials: dict monomial -> sympy expr, all terms of degree <= TR
TR = L - 2


def add(*ps):
    out = {}
    for p in ps:
        for m, c in p.items():
            out[m] = out.get(m, 0) + c
    return out


def scal(a, p):
    return {m: a*c for m, c in p.items()}


def mul(p, q, tr=None):
    tr = TR if tr is None else tr
    out = {}
    for m1, c1 in p.items():
        if c1 == 0:
            continue
        for m2, c2 in q.items():
            if c2 == 0:
                continue
            m = (m1[0]+m2[0], m1[1]+m2[1], m1[2]+m2[2])
            if sum(m) <= tr:
                out[m] = out.get(m, 0) + c1*c2
    return out


def der(p, i):
    out = {}
    for m, c in p.items():
        if m[i] > 0:
            mm = list(m)
            mm[i] -= 1
            out[tuple(mm)] = out.get(tuple(mm), 0) + m[i]*c
    return out


def degpart(p, d):
    return {m: c for m, c in p.items() if sum(m) == d}


def compose_profile(coeffs, psi):
    # coeffs[j] * psi^j, truncated
    out = {}
    pw = {(0, 0, 0): sp.Integer(1)}
    for j, cj in enumerate(coeffs):
        out = add(out, scal(cj, pw))
        pw = mul(pw, psi)
    return out


# ---- unknowns
DEG = L - 1
Bsym = [{m: sp.Symbol(f'B{i}_{m[0]}{m[1]}{m[2]}') for d in range(DEG + 1) for m in monos(d)} for i in range(3)]
Psym = {m: sp.Symbol(f'psi_{m[0]}{m[1]}{m[2]}') for d in range(DEG + 1) for m in monos(d)}
NP = TR // 2 + 1
Pc = [rr()] + [sp.Symbol(f'P{j}') for j in range(1, NP)]
lc = [rr()] + [sp.Symbol(f'l{j}') for j in range(1, NP)]
p0, l0 = Pc[0], lc[0]
val = {}
# normal form: B(0) = e_y, psi(0) = 0, grad psi(0) = 0
val[Bsym[0][(0, 0, 0)]] = 0
val[Bsym[1][(0, 0, 0)]] = 1
val[Bsym[2][(0, 0, 0)]] = 0
val[Psym[(0, 0, 0)]] = 0
for m in monos(1):
    val[Psym[m]] = 0
if SYM:
    # parities of AXp.md 3.1 (B_x odd, B_y, B_z, psi even under (x,y,z) -> (x,-y,-z)) and (N2) d_x B_y(0) = 1
    for i, want_odd in ((0, True), (1, False), (2, False)):
        for m, c in Bsym[i].items():
            if ((m[1] + m[2]) % 2 == 1) != want_odd:
                val[c] = 0
    for m, c in Psym.items():
        if (m[1] + m[2]) % 2 == 1:
            val[c] = 0
    val[Bsym[1][(1, 0, 0)]] = 1


def residuals(Bp, Pp, Pcs, lcs):
    F = add(*[mul(Bp[i], Bp[i]) for i in range(3)])
    grad = [der(Pp, i) for i in range(3)]
    curl = [add(der(Bp[2], 1), scal(-1, der(Bp[1], 2))),
            add(der(Bp[0], 2), scal(-1, der(Bp[2], 0))),
            add(der(Bp[1], 0), scal(-1, der(Bp[0], 1)))]
    cross = [add(mul(grad[1], Bp[2]), scal(-1, mul(grad[2], Bp[1]))),
             add(mul(grad[2], Bp[0]), scal(-1, mul(grad[0], Bp[2]))),
             add(mul(grad[0], Bp[1]), scal(-1, mul(grad[1], Bp[0])))]
    G = [add(Bp[i], cross[i]) for i in range(3)]
    Pq = compose_profile(Pcs, Pp)
    lq = compose_profile(lcs, Pp)
    lF = mul(lq, F)
    R1 = [add(mul(F, curl[i]), mul(Pq, G[i]), mul(lF, Bp[i])) for i in range(3)]
    R2 = add(*[der(Bp[i], i) for i in range(3)])
    R3 = add(*[mul(Bp[i], grad[i]) for i in range(3)])
    gF = [der(F, i) for i in range(3)]
    F1 = add(*[mul(Bp[i], Bp[i], TR + 1) for i in range(3)])     # F to degree TR+1 for grad F to degree TR
    gF = [der(F1, i) for i in range(3)]
    R4 = add(*[mul(G[i], gF[i]) for i in range(3)])
    return R1 + [R2, R3, R4]


def current(k):
    """polys with known values substituted and unknowns of degree k+1 (B, psi) symbolic, higher dropped"""
    Bp = [{m: val.get(c, c) for m, c in Bsym[i].items() if sum(m) <= k + 1} for i in range(3)]
    Pp = {m: val.get(c, c) for m, c in Psym.items() if sum(m) <= k + 1}
    Pcs = [val.get(c, c) if isinstance(c, sp.Symbol) else c for c in Pc]
    lcs = [val.get(c, c) if isinstance(c, sp.Symbol) else c for c in lc]
    return Bp, Pp, Pcs, lcs


free_total = 0
for k in range(TR + 1):
    Bp, Pp, Pcs, lcs = current(k)
    Rs = residuals(Bp, Pp, Pcs, lcs)
    eqs = [sp.expand(c) for R in Rs for c in degpart(R, k).values()]
    eqs = [e for e in eqs if e != 0]
    unk = sorted({s for e in eqs for s in e.free_symbols}, key=str)
    for e in eqs:
        assert sp.Poly(e, *unk).total_degree() <= 1, ('nonlinear at degree', k) if unk else True
    if not unk:
        assert not eqs, ('inconsistent at degree', k, eqs[:3])
        continue
    M, rhs = sp.linear_eq_to_matrix(eqs, unk)
    sol = sp.linsolve((M, rhs), unk)
    if sol == sp.EmptySet:
        LK = M.T.nullspace()
        print('inconsistent at degree', k, [sp.factor((y.T*rhs)[0]) for y in LK], 'unknowns', unk)
        sys.exit(3)
    (tup,) = list(sol)
    params = sorted(set().union(*[sp.sympify(v).free_symbols for v in tup]) & set(unk), key=str)
    choice = {p: rr() for p in params}
    free_total += len(params)
    for s_, v in zip(unk, tup):
        val[s_] = sp.expand(sp.sympify(v).subs(choice))
    for p in params:
        val[p] = choice[p]
    print(f'degree {k}: {len(eqs)} equations, {len(unk)} unknowns, rank {M.rank()}, {len(params)} free (random)',
          flush=True)
# unknowns of B, psi of degree <= L-1 not reached stay 0 (they enter no condition of degree <= L-2)
for d in [Bsym[0], Bsym[1], Bsym[2], Psym]:
    for c in d.values():
        val.setdefault(c, 0)
for c in Pc[1:] + lc[1:]:
    val.setdefault(c, 0)

Bpoly = [sum(val[c]*X[0]**m[0]*X[1]**m[1]*X[2]**m[2] for m, c in Bsym[i].items()) for i in range(3)]
psi = sum(val[c]*X[0]**m[0]*X[1]**m[1]*X[2]**m[2] for m, c in Psym.items())
Pcv = [val.get(c, c) if isinstance(c, sp.Symbol) else c for c in Pc]
lcv = [val.get(c, c) if isinstance(c, sp.Symbol) else c for c in lc]
# exact residual check: all conditions of degree <= L-2 vanish
Bd = [{tuple(sp.Poly(Bpoly[i], *X).monoms()[j]): sp.Poly(Bpoly[i], *X).coeffs()[j]
       for j in range(len(sp.Poly(Bpoly[i], *X).coeffs()))} for i in range(3)]
Pd = dict(zip(sp.Poly(psi, *X).monoms(), sp.Poly(psi, *X).coeffs()))
bad = [c for R in residuals(Bd, Pd, Pcv, lcv) for c in R.values() if sp.simplify(c) != 0]
assert not bad, ('residual not zero', bad[:3])
print(f'jet: stage {L} (all conditions of degree <= {L-2} vanish exactly), p0 = {p0}, l0 = {l0}, '
      f'{free_total} free coefficients drawn at random (seed {seed})', flush=True)

O = {X[0]: 0, X[1]: 0, X[2]: 0}
Bv = sp.Matrix(Bpoly)
JB = Bv.jacobian(X)                    # JB[i, j] = d_j B_i
b = sp.sqrt(Bv.subs(O).dot(Bv.subs(O)))
T = Bv.subs(O) / b
# field line gamma' = B(gamma), Taylor series in t to order 4
t = sp.Symbol('t')
NT = 4
gam = sp.Matrix([0, 0, 0])
for n in range(NT):
    rhs = Bv.subs({X[i]: gam[i] for i in range(3)})
    rhs = rhs.applyfunc(lambda e: sp.series(sp.expand(e), t, 0, n + 1).removeO())
    gam = sp.Matrix([sp.integrate(rhs[i], t) for i in range(3)])
g1, g2, g3 = [gam.diff(t, n) for n in (1, 2, 3)]
sp_ = sp.sqrt(g1.dot(g1))                       # ds/dt
cr = g1.cross(g2)
kap_t = sp.sqrt(cr.dot(cr)) / sp_**3
at0 = {t: 0}
kap = sp.simplify(kap_t.subs(at0))
kap1 = sp.simplify((kap_t.diff(t) / sp_).subs(at0))     # d kappa / ds
tau = sp.simplify((cr.dot(g3) / cr.dot(cr)).subs(at0))
# Frenet frame along the curve (as functions of t), N = unit (component of d^2 gamma/ds^2 normal to T)
Tt = g1 / sp_
acc = g2 - (g2.dot(Tt))*Tt
Nt = acc / sp.sqrt(acc.dot(acc))
Lt = Tt.cross(Nt)
N0 = Nt.subs(at0).applyfunc(sp.simplify)
L0 = Lt.subs(at0).applyfunc(sp.simplify)
T0 = Tt.subs(at0).applyfunc(sp.simplify)
assert sp.simplify((T0 - T).norm()) == 0
JB0 = JB.subs(O)


def A(i, j):
    e = [N0, L0]
    return sp.simplify((e[i].T * JB0 * e[j])[0] / b)


A11, A12, A21 = A(0, 0), A(0, 1), A(1, 0)
Hpsi = sp.hessian(psi, X)
H0 = Hpsi.subs(O)
F0 = 1
a = 1


def hq(M, v, w):
    return sp.simplify((v.T * M * w)[0])


curlB0 = sp.Matrix([JB0[2, 1] - JB0[1, 2], JB0[0, 2] - JB0[2, 0], JB0[1, 0] - JB0[0, 1]])
J_T = sp.simplify(curlB0.dot(T0))
nu = sp.simplify(tau + A12)
sigma = sp.simplify(kap1 / kap + A11)
H = sp.expand(Bv.dot(Bv))
gH = sp.Matrix([H.diff(v) for v in X])
G = sp.expand(Bv.dot(gH))
gG = sp.Matrix([G.diff(v) for v in X])
W = sp.simplify(sp.Matrix.hstack(gH, gG, Bv).subs(O).det())
Fq = H
u = (Bv + sp.Matrix([psi.diff(v) for v in X]).cross(Bv)) / Fq
Ju = u.jacobian(X).subs(O)
S0 = (Ju + Ju.T) / 2
# sigma along the axis: -Hess psi(N(t), L(t)) at gamma(t); derivative in arclength at 0
Hpsi_t = Hpsi.subs({X[i]: gam[i] for i in range(3)})
sig_t = -(Nt.T * Hpsi_t * Lt)[0]
sig1 = sp.simplify((sig_t.diff(t) / sp_).subs(at0))
checks = {
    '(2) b(A21-A12) = J_T': b*(A21 - A12) - J_T,
    'J_T = -p0 - l0 (one-system at 0)': J_T - (-p0 - l0),
    'grad H(0) = 2 b^2 kappa N': (gH.subs(O) - 2*b**2*kap*N0).norm(),
    '(3a) nu = tau + A12 = -HessPsi(L,L)/F0': nu + hq(H0, L0, L0)/F0,
    '(3b) sigma = kappa\'/kappa + A11 = -HessPsi(N,L)/F0': sigma + hq(H0, N0, L0)/F0,
    '(1) W = 4 b^6 kappa^2 nu': W - 4*b**6*kap**2*nu,
    '(5a) S(N,N) = -a kappa\'/kappa': hq(S0, N0, N0) + a*kap1/kap,
    '(5b) S(N,L) = -a sigma\'/(2 nu)': hq(S0, N0, L0) + a*sig1/(2*nu),
    'S(T,.) = 0, tr S = 0': (S0*T0).norm() + abs(S0.trace()),
}
print(f'values at 0: b = {b}, kappa = {kap}, kappa\' = {kap1}, tau = {tau}, A11 = {A11}, A12 = {A12}, A21 = {A21}, '
      f'J_T = {J_T}, nu = {nu}, sigma = {sigma}, sigma\' = {sig1}, W = {W}', flush=True)
print(f'  -HessPsi(L,L) = {sp.simplify(-hq(H0, L0, L0))}, -HessPsi(N,L) = {sp.simplify(-hq(H0, N0, L0))}, '
      f'S(N,N) = {hq(S0, N0, N0)}, S(N,L) = {hq(S0, N0, L0)}', flush=True)
if SYM:
    h0 = -JB0[2, 0]
    g0 = -2*H0[2, 2]
    s0 = -(Ju[0, 2] + Ju[2, 0])/2
    ex, ez = sp.Matrix([1, 0, 0]), sp.Matrix([0, 0, 1])
    print(f'AX_p parameters of the jet: h0 = {h0}, g0 = {g0}, s0 = {s0}, p0 = {p0}, l0 = {l0}', flush=True)
    checks.update({
        'crossing: kappa = 1, N = e_x, L = -e_z': abs(kap - 1) + (N0 - ex).norm() + (L0 + ez).norm(),
        'crossing: tau = g0/2 - h0 - p0 - l0': tau - (g0/2 - h0 - p0 - l0),
        'crossing: nu = g0/2': nu - g0/2,
        'crossing: S(N,L) = s0': hq(S0, N0, L0) - s0,
        'crossing: sigma\' = -g0 s0': sig1 + g0*s0,
    })
allok = True
for name, e in checks.items():
    e = sp.radsimp(sp.simplify(e))
    if e == 0:
        print(f'  {name}: exact 0', flush=True)
        continue
    # sympy could not simplify to 0: report the value at 100 digits (numerical only, not counted as exact)
    v = sp.N(e, 100)
    print(f'  {name}: NOT simplified to 0; value {sp.N(e, 20)} (|.| at 100 digits: {abs(v)})', flush=True)
    allok = False
# controls: the vacuum form nu_vac = tau + A21 must differ from -HessPsi(L,L) when J_T != 0
ctrl = sp.simplify(tau + A21 + hq(H0, L0, L0))
print(f'control: tau + A21 + HessPsi(L,L) = {ctrl} (= J_T/b: {sp.simplify(ctrl - J_T/b) == 0})', flush=True)
print('ALL OK' if allok else 'FAILED', flush=True)
sys.exit(0 if allok else 1)
