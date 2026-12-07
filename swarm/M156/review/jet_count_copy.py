"""M156: jet-order count for the C^k interface of (C1)-(C3) (levels <= 5).

Engine: a copy of M145's tube engine (swarm/M145/hierarchy_check.py; M145's files are not imported or edited):
Bishop frame, chi = s + sum_n q_n, the fields F, G, H, W of hierarchy.md (7), R = H - h(F,G), S = W - w(F,G),
h's Taylor coefficients from (D) (recursion (3)). K' and g' are eliminated by (L2) exactly as in M145
(K' = g - 2 Kb Q is the definition of g; g' = h_F K - 2 gb Q is level 2). By hand: K enters the tube through
a = 1 - P only, and a is differentiated at most twice (in H), so K needs at most 2 s-derivatives (K in C^(k-1): k >= 3).

Three tubes are built.
  q-free : q_2 = (Q Zb^2 + Qb Z^2)/2 (Laplace at degree 0), q_3, q_4, q_5 GENERAL real homogeneous polynomials whose
           coefficients are free derivative chains Y{n}_{ab}_i. This is the classical raw identity: q_j is the j-th
           fibre Taylor coefficient of chi, in C^(k+1-j) for B in C^k, whatever Laplace says about it.
  c-free : as M145 (P_n from Laplace (8)), but the multipoles c_3, c_4, c_5 left free as chains X{n}_i, Xb{n}_i.
  solved : M145's sequential solve c_n -> c_n* (pure parts of S_{n-2}); the rows after substitution.
Requirement used for k: q_j (j >= 2; q_2 <-> Q) in C^(k+1-j), so a coefficient in which q_j occurs with i
s-derivatives needs k >= i + j - 1. Field floor (by hand): R_m, S_m are degree-m fibre Taylor coefficients of
H, W in C^(k-2), with h, w in C^(k-2): k >= m + 2.

Usage: SW_MEM_GB=1 swarm/sw run M156 swarm/M156/count/jet_count.py
"""
import sys, math, time, hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq

T0 = time.time()
ROOT = Path(__file__).resolve().parents[3]
FAIL = []


def log(*a):
    print(f'[{time.time() - T0:5.1f}s]', *a, flush=True)


def need(ok, msg):
    if not ok:
        FAIL.append(msg)
        log('FAIL:', msg)


MAXL, NQ, NC = 5, 14, 12          # levels <= 5; Q0..Q13; chains of length 12 (tops guarded)
CONSTS = ['hF', 'hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG']
CH = {'Q': [f'Q{j}' for j in range(NQ)], 'Qb': [f'Qb{j}' for j in range(NQ)]}
for n in (3, 4, 5):
    for b in ('X', 'Xb'):
        CH[f'{b}{n}'] = [f'{b}{n}_{i}' for i in range(NC)]
    for a in range(n + 1):
        CH[f'Y{n}_{a}{n - a}'] = [f'Y{n}_{a}{n - a}_{i}' for i in range(NC)]
names = ['K', 'Kb', 'u', 'ub', 'g', 'gb'] + CONSTS + [v for c in CH.values() for v in c]
ctx = fmpq_mpoly_ctx.get(tuple(names))
gens = ctx.gens()
V = dict(zip(names, gens))
ix = {n: j for j, n in enumerate(names)}
iK, iKb, iu, iub = ix['K'], ix['Kb'], ix['u'], ix['ub']
ZERO, ONE = ctx.constant(0), ctx.constant(1)
# groups of chains whose orders are reported, with the index j of q_j they belong to
GROUPS = {'Q': (2, ['Q', 'Qb']), 'c3': (3, ['X3', 'Xb3']), 'c4': (4, ['X4', 'Xb4']), 'c5': (5, ['X5', 'Xb5']),
          'q3': (3, [c for c in CH if c.startswith('Y3_')]), 'q4': (4, [c for c in CH if c.startswith('Y4_')]),
          'q5': (5, [c for c in CH if c.startswith('Y5_')])}


def lnorm(p):
    """normal form in Q[...]/(K u - 1, Kb ub - 1)"""
    d = p.to_dict()
    if not any((e[iK] and e[iu]) or (e[iKb] and e[iub]) for e in d):
        return p
    out = {}
    for e, c in d.items():
        e = list(e)
        m = min(e[iK], e[iu]); e[iK] -= m; e[iu] -= m
        m = min(e[iKb], e[iub]); e[iKb] -= m; e[iub] -= m
        e = tuple(e)
        out[e] = out.get(e, 0) + c
    return ctx.from_dict({e: c for e, c in out.items() if c != 0})


class C:
    """a + I b, a and b in Q[jets] (as M145)"""
    __slots__ = ('a', 'b')

    def __init__(s, a=ZERO, b=ZERO):
        s.a, s.b = a, b

    def __add__(s, o):
        return C(s.a + o.a, s.b + o.b)

    def __sub__(s, o):
        return C(s.a - o.a, s.b - o.b)

    def __neg__(s):
        return C(-s.a, -s.b)

    def __mul__(s, o):
        if isinstance(o, C):
            return C(lnorm(s.a * o.a - s.b * o.b), lnorm(s.a * o.b + s.b * o.a))
        return C(s.a * o, s.b * o)

    def iszero(s):
        return s.a.is_zero() and s.b.is_zero()

    def __len__(s):
        return len(s.a.coeffs()) + len(s.b.coeffs())

    def deriv(s, name):
        return C(s.a.derivative(ix[name]), s.b.derivative(ix[name]))

    def degs(s):
        da = s.a.degrees() if not s.a.is_zero() else (0,) * len(names)
        db = s.b.degrees() if not s.b.is_zero() else (0,) * len(names)
        return [max(x, y) for x, y in zip(da, db)]


def cr(p):
    return C(p, ZERO)


CZERO = cr(ZERO)
# ---------- the derivation: (L2), and every chain v_i -> v_{i+1}; the top of each chain must never occur
Kj, Kbj, gj, gbj, Q0, Qb0, hF = (V[n] for n in ('K', 'Kb', 'g', 'gb', 'Q0', 'Qb0', 'hF'))
RULES = {'K': gj - 2 * Kbj * Q0, 'Kb': gbj - 2 * Kj * Qb0, 'g': hF * Kj - 2 * gbj * Q0, 'gb': hF * Kbj - 2 * gj * Qb0}
RULES['u'] = -V['u'] ** 2 * RULES['K']
RULES['ub'] = -V['ub'] ** 2 * RULES['Kb']
TOPS = []
for c in CH.values():
    for v, w in zip(c, c[1:]):
        RULES[v] = V[w]
    TOPS.append(ix[c[-1]])
RULES = {ix[k]: v for k, v in RULES.items()}


def Dp(p):
    if p.is_zero():
        return p
    dg = p.degrees()
    assert not any(dg[t] for t in TOPS), 'a chain top was reached: raise NQ / NC'
    out = ZERO
    for j, r in RULES.items():
        if dg[j]:
            out += p.derivative(j) * r
    return lnorm(out)


def Dc(c):
    return C(Dp(c.a), Dp(c.b))


# sigma: swap barred jets, I -> -I, Z <-> Zb; Y{n}_{ab} <-> Y{n}_{ba} (Y{n}_{aa} real)
SW = list(range(len(names)))
pairs = [('K', 'Kb'), ('u', 'ub'), ('g', 'gb')] + list(zip(CH['Q'], CH['Qb']))
for n in (3, 4, 5):
    pairs += list(zip(CH[f'X{n}'], CH[f'Xb{n}']))
    for a in range(n + 1):
        if a < n - a:
            pairs += list(zip(CH[f'Y{n}_{a}{n - a}'], CH[f'Y{n}_{n - a}{a}']))
for l, r in pairs:
    SW[ix[l]], SW[ix[r]] = ix[r], ix[l]
SWG = [gens[SW[j]] for j in range(len(names))]


def csig(c):
    return C(c.a.compose(*SWG), -c.b.compose(*SWG))


# ---------- fibre series {(deg Z, deg Zb): C} (as M145)
def s_add(*As):
    out = {}
    for A in As:
        for k, v in A.items():
            out[k] = out[k] + v if k in out else v
    return {k: v for k, v in out.items() if not v.iszero()}


def s_scale(A, c):
    return {k: (v * c) for k, v in A.items()}


def s_neg(A):
    return {k: -v for k, v in A.items()}


def s_mul(A, B, N):
    out = {}
    for (p1, q1), a in A.items():
        for (p2, q2), b in B.items():
            k = (p1 + p2, q1 + q2)
            if k[0] + k[1] > N:
                continue
            t = a * b
            out[k] = out[k] + t if k in out else t
    return {k: v for k, v in out.items() if not v.iszero()}


def s_tr(A, N):
    return {k: v for k, v in A.items() if k[0] + k[1] <= N}


def s_part(A, d):
    return {k: v for k, v in A.items() if k[0] + k[1] == d}


def s_dZ(A):
    return {(p - 1, q): v * p for (p, q), v in A.items() if p}


def s_dZb(A):
    return {(p, q - 1): v * q for (p, q), v in A.items() if q}


def s_dot(A):             # horizontal derivative d/ds at fixed Z, Zb (parallel frame)
    out = {k: Dc(v) for k, v in A.items()}
    return {k: v for k, v in out.items() if not v.iszero()}


def inner(A, B, N):        # <d_v a, d_v b> = 2 (a_Z b_Zb + a_Zb b_Z)
    return s_scale(s_add(s_mul(s_dZ(A), s_dZb(B), N), s_mul(s_dZb(A), s_dZ(B), N)), 2)


def area(A, B, N):         # [a, b] = 2 i (a_Zb b_Z - a_Z b_Zb)
    return s_scale(s_add(s_mul(s_dZb(A), s_dZ(B), N), s_neg(s_mul(s_dZ(A), s_dZb(B), N))), C(ZERO, 2 * ONE))


def lap(A):                # Delta_v = 4 d_Z d_Zb
    return s_scale(s_dZ(s_dZb(A)), 4)


def invlap(A):             # the preimage under Delta_v divisible by Z Zb
    return {(p + 1, q + 1): v * fmpq(1, 4 * (p + 1) * (q + 1)) for (p, q), v in A.items()}


ONE_S = {(0, 0): cr(ONE)}
P = {(0, 1): cr(Kj * fmpq(1, 2)), (1, 0): cr(Kbj * fmpq(1, 2))}        # P = <k, xi> = (K Zb + Kb Z)/2


def harmonic(X, n):        # (X Zb^n + sigma(X) Z^n)/2
    X = X if isinstance(X, C) else cr(X)
    return {(0, n): X * fmpq(1, 2), (n, 0): csig(X) * fmpq(1, 2)}


def general(n):            # sum_{a+b=n} Y{n}_{ab} Z^a Zb^b, real (Y_{ba} = sigma Y_{ab})
    return {(a, n - a): cr(V[f'Y{n}_{a}{n - a}_0']) for a in range(n + 1)}


def inv_a(N):              # 1/a = 1/(1 - P)
    out, pk = dict(ONE_S), dict(ONE_S)
    for _ in range(N):
        pk = s_mul(pk, P, N)
        out = s_add(out, pk)
    return out


# ---------- h's Taylor coefficients from (D) (recursion (3) of hierarchy.md)
Lsym = {(1, 0): 'omF', (0, 1): 'omG', (2, 0): 'lFF', (1, 1): 'lFG', (0, 2): 'lGG',
        (3, 0): 'mFFF', (2, 1): 'mFFG', (1, 2): 'mFGG', (0, 3): 'mGGG'}
Lc = {k: V[v] for k, v in Lsym.items()}
Hc = {(0, 0): ZERO, (1, 0): V['hF'], (2, 0): V['hFF'], (3, 0): V['hFFF'], (4, 0): V['hFFFF']}
for d in range(1, 5):
    for b in range(0, d):
        a = d - 1 - b
        val = b * Lc.get((a + 1, b - 1), ZERO) if b >= 1 else ZERO
        for a1 in range(a + 1):
            for b1 in range(b + 1):
                hv = Hc[(a1, b1)]
                if hv.is_zero():
                    continue
                val += math.comb(a, a1) * math.comb(b, b1) * hv * Lc.get((a - a1, b - b1 + 1), ZERO)
        Hc[(a, b + 1)] = val
HR = {k: cr(v) for k, v in Hc.items() if not v.is_zero()}
LR = {k: cr(v) for k, v in Lc.items()}


def compose(f, G, coeffs, N):
    fp, Gp = [ONE_S], [ONE_S]
    for _ in range(N):
        fp.append(s_mul(fp[-1], f, N))
        Gp.append(s_mul(Gp[-1], G, N))
    out = {}
    for (a, b), c in coeffs.items():
        if a + b <= N:
            out = s_add(out, s_scale(s_mul(fp[a], Gp[b], N), c * fmpq(1, math.factorial(a) * math.factorial(b))))
    return out


def expo(L, N):
    ex, Lk, fac = dict(ONE_S), dict(ONE_S), 1
    for k in range(1, N + 1):
        Lk = s_mul(Lk, L, N)
        fac *= k
        ex = s_add(ex, s_scale(Lk, fmpq(1, fac)))
    return ex


class Tube:
    """F, G, H to fibre degree N, W to N - 1; R = H - h(F,G), S = W - w(F,G) (as M145)."""

    def __init__(s, qs, N, need_H=True):
        s.qs, s.N = qs, N
        s.ia = inv_a(N)
        s.chis = s_add(ONE_S, s_dot(s_tr(qs, N)))
        s.u1 = s_mul(s.chis, s.ia, N)
        s.u2 = s_mul(s.u1, s.ia, N)
        s.F = s_add(s_mul(s.u1, s.u1, N), inner(qs, qs, N))
        s.G = s.bgrad(s.F, N)
        s.H = s.bgrad(s.G, N) if need_H else None
        s.W = s.det(s.F, s.G, N - 1)

    def bgrad(s, f, N):
        return s_add(s_mul(s.u2, s_dot(f), N), inner(s.qs, f, N))

    def det(s, f, g, N):
        t = s_add(s_mul(s.chis, area(f, g, N), N), s_mul(s_dot(f), area(g, s.qs, N), N),
                  s_mul(s_dot(g), area(s.qs, f, N), N))
        return s_mul(s.ia, t, N)

    def profiles(s):
        N = s.N
        s.f = s_add(s.F, s_neg(ONE_S))
        s.w0 = s.W.get((0, 0), CZERO)
        s.hFG = compose(s.f, s.G, HR, N)
        s.L = compose(s.f, s.G, LR, N - 1)
        s.wFG = s_scale(expo(s.L, N - 1), s.w0)
        s.R = s_add(s.H, s_neg(s.hFG)) if s.H is not None else None
        s.S = s_add(s.W, s_neg(s.wFG))
        return s


def laplace_residual(qs, N):  # (8): (chi_s/a)_s + (1 - P) Delta_v chi - <k, d_v chi>, to fibre degree N
    T = Tube(qs, N, need_H=False)
    return s_tr(s_add(s_dot(T.u1), s_mul(s_add(ONE_S, s_neg(P)), lap(qs), N), s_neg(inner(P, qs, N))), N)


def ords(c):
    """{group: highest chain index present} (-1 if absent)"""
    dg = c.degs()
    out = {}
    for gname, (_, chs) in GROUPS.items():
        o = -1
        for ch in chs:
            for i, v in enumerate(CH[ch]):
                if dg[ix[v]]:
                    o = max(o, i)
        out[gname] = o
    return out


def kjets(o, groups):
    """least k with order(q_j) <= k + 1 - j for the groups given (k >= order + j - 1)"""
    return max([o[g] + GROUPS[g][0] - 1 for g in groups if o[g] >= 0] + [0])


def fmt(o, groups):
    return ' '.join(f'{g}:{o[g]:>2d}' if o[g] >= 0 else f'{g}: -' for g in groups)


QG, CG, YG = ['Q'], ['c3', 'c4', 'c5'], ['q3', 'q4', 'q5']
LEVEL = {('R', 1): 2, ('S', 0): 2, ('R', 2): 3, ('S', 1): 3, ('R', 3): 4, ('S', 2): 4, ('R', 4): 5, ('S', 3): 5}

# =========================================================================================== q-free tube
log('q-free tube: q_2 = (Q Zb^2 + Qb Z^2)/2; q_3, q_4, q_5 general with free coefficient chains')
qf = s_add(harmonic(V['Q0'], 2), general(3), general(4), general(5))
Tq = Tube(qf, MAXL - 1).profiles()
log('item 2a: the raw identities R_m = 0, S_m = 0 with q_j free (classical form). Orders = highest s-derivative.')
log('   k_jets = max_j (order(q_j) + j - 1);  k_field = m + 2 (H, W, h, w in C^(k-2) to fibre degree m)')
kq_level = {}
for (nm, m), lev in sorted(LEVEL.items(), key=lambda t: (t[1], t[0])):
    A = s_part(Tq.R if nm == 'R' else Tq.S, m)
    tot = {g: -1 for g in GROUPS}
    for (a, b) in sorted(A):
        o = ords(A[(a, b)])
        need(o['c3'] < 0 and o['c4'] < 0 and o['c5'] < 0, 'q-free tube contains an X chain')
        for g in GROUPS:
            tot[g] = max(tot[g], o[g])
        log(f'   level {lev}  {nm}_{m} [Z^{a} Zb^{b}]  {fmt(o, QG + YG)}   k_jets = {kjets(o, QG + YG)}')
    kj = kjets(tot, QG + YG)
    kf = m + 2
    kq_level[lev] = max(kq_level.get(lev, 0), kj, kf)
    log(f'   level {lev}  {nm}_{m} ALL          {fmt(tot, QG + YG)}   k_jets = {kj}, k_field = {kf}  -> k = {max(kj, kf)}')
E = laplace_residual(qf, MAXL - 2)
for m in range(MAXL - 1):
    tot = {g: -1 for g in GROUPS}
    for v in s_part(E, m).values():
        o = ords(v)
        for g in GROUPS:
            tot[g] = max(tot[g], o[g])
    log(f'   Laplace (8) at fibre degree {m} (fixes q_{m + 2} - harmonic part): {fmt(tot, QG + YG)}   '
        f'k_jets = {kjets(tot, QG + YG)}')

# =========================================================================================== c-free tube
log('c-free tube: P_n from Laplace (8), multipoles c_3, c_4, c_5 free chains (as M145 with X_n unsolved)')
q = {2: harmonic(V['Q0'], 2)}
Pfree = {}
for n in range(3, MAXL + 1):
    qs = s_add(*q.values())
    E = laplace_residual(qs, n - 1)
    need(not any(k[0] + k[1] < n - 2 for k in E), f'Laplace fails below degree {n - 2}')
    Pfree[n] = invlap(s_neg(s_part(E, n - 2)))
    q[n] = s_add(Pfree[n], harmonic(V[f'X{n}_0'], n))
Tc = Tube(s_add(*q.values()), MAXL - 1).profiles()
for n in range(3, MAXL + 1):
    tot = {g: -1 for g in GROUPS}
    for v in Pfree[n].values():
        o = ords(v)
        for g in GROUPS:
            tot[g] = max(tot[g], o[g])
    log(f'   P_{n} (c free): {fmt(tot, QG + CG)}')
log('item 2b: the raw identities with P_n substituted, c_j free. k_jets = max(order(Q) + 1, order(c_j) + j - 1)')
kc_level = {}
for (nm, m), lev in sorted(LEVEL.items(), key=lambda t: (t[1], t[0])):
    A = s_part(Tc.R if nm == 'R' else Tc.S, m)
    tot = {g: -1 for g in GROUPS}
    for (a, b) in sorted(A):
        o = ords(A[(a, b)])
        for g in GROUPS:
            tot[g] = max(tot[g], o[g])
        log(f'   level {lev}  {nm}_{m} [Z^{a} Zb^{b}]  {fmt(o, QG + CG)}   k_jets = {kjets(o, QG + CG)}')
    kj = kjets(tot, QG + CG)
    kc_level[lev] = max(kc_level.get(lev, 0), kj, m + 2)
    log(f'   level {lev}  {nm}_{m} ALL          {fmt(tot, QG + CG)}   k_jets = {kj}, k_field = {m + 2}  -> k = {max(kj, m + 2)}')

# pre-cancellation Q-order of c_n*: the pure Zb^{n-2} part of S_{n-2} is -2n(n-1) i Kb^2 c_n + rest(Q, c_<n)
preQ = {}
for n in range(3, MAXL + 1):
    pure = Tc.S[(0, n - 2)]
    alpha = pure.deriv(f'X{n}_0')
    rest = pure - C(alpha.a * V[f'X{n}_0'], alpha.b * V[f'X{n}_0'])
    need((alpha - C(ZERO, -2 * n * (n - 1) * Kbj ** 2)).iszero(), f'pivot of c_{n}')
    o = ords(rest)
    need(o[f'c{n}'] < 0, f'rest of the pure part still has c_{n}')
    preQ[n] = max([o['Q']] + [o[f'c{l}'] + preQ[l] for l in range(3, n) if o[f'c{l}'] >= 0])


def pre_order(c):
    o = ords(c)
    return max([o['Q']] + [o[f'c{l}'] + preQ[l] for l in range(3, MAXL + 1) if o[f'c{l}'] >= 0])


# =========================================================================================== solved tube
log('solved tube: c_n -> c_n* sequentially (M145 (12))')
q = {2: harmonic(V['Q0'], 2)}
for n in range(3, MAXL + 1):
    qs = s_add(*q.values())
    E = laplace_residual(qs, n - 1)
    Pn = invlap(s_neg(s_part(E, n - 2)))
    Xn = f'X{n}_0'
    S = Tube(s_add(qs, Pn, harmonic(V[Xn], n)), n - 1, need_H=False).profiles().S
    pure = S[(0, n - 2)]
    alpha = pure.deriv(Xn)
    rest = pure - C(alpha.a * V[Xn], alpha.b * V[Xn])
    need((alpha - C(ZERO, -2 * n * (n - 1) * Kbj ** 2)).iszero() and ords(rest)[f'c{n}'] < 0, f'solve c_{n}')
    sol = rest * C(ZERO, V['ub'] ** 2 * fmpq(1, -2 * n * (n - 1)))
    q[n] = s_add(Pn, harmonic(sol, n))
    oP = max([ords(v)['Q'] for v in Pn.values()] + [-1])
    log(f'item 3: c_{n}*: {len(sol)} terms, highest Q-order {ords(sol)["Q"]} (before cancellation {preQ[n]}); '
        f'P_{n} after substitution: highest Q-order {oP}')
Ts = Tube(s_add(*q.values()), MAXL - 1).profiles()
need(not any(sum(k) < 2 for k in Ts.R) and not any(sum(k) < 1 for k in Ts.S), 'R_0, R_1, S_0 not zero')
need(set(s_part(Ts.S, 1)) == set() and set(s_part(Ts.S, 2)) == {(1, 1)}, 'S_1 = 0, S_2 = W11 Z Zb shape')

ROWDEF = [('C3', 'R', (1, 1)), ('L4_W11', 'S', (1, 1))] + [(f'L4_H{a}{3 - a}', 'R', (a, 3 - a)) for a in (0, 1, 2, 3)] \
    + [('L5_W12', 'S', (1, 2)), ('L5_W21', 'S', (2, 1))] + [(f'L5_H{a}{4 - a}', 'R', (a, 4 - a)) for a in (0, 1, 2, 3, 4)]
# the brief's transcript (rows read from the files M145 matches)
jp = ROOT / 'swarm/M156/brief/jet_orders.txt'
log(jp.relative_to(ROOT), hashlib.sha256(jp.read_bytes()).hexdigest())
filed = {}
for line in jp.read_text().splitlines():
    w = line.split()
    if len(w) > 4 and w[1:4] == ['max', 'Q-jet', 'order']:
        filed[w[0]] = int(w[4])
log('item 4: rows after c_j -> c_j*, c_j^(i) -> D^i c_j*. Columns: Q-order after substitution (engine), the same')
log('   from the files (brief transcript), Q-order needed before cancellation (raw c-free row with each c_j^(i)')
log('   counted as order(c_j* before cancellation) + i), and the k at which that is classical without bootstrap')
for nm, which, key in ROWDEF:
    v = (Ts.R if which == 'R' else Ts.S).get(key, CZERO)
    vc = (Tc.R if which == 'R' else Tc.S).get(key, CZERO)
    o = ords(v)
    need(all(o[g] < 0 for g in CG + YG), f'{nm}: a multipole survived substitution')
    pq = pre_order(vc)
    need(filed.get(nm) == o['Q'], f'{nm}: engine Q-order {o["Q"]} != file transcript {filed.get(nm)}')
    log(f'   {nm:7s}  after {o["Q"]}   files {filed.get(nm)}   before cancellation {pq}   (Q in C^{pq}: k >= {pq + 1})')

def cum(d, n):
    return max(v for l, v in d.items() if l <= n)


log(f'SUMMARY (q-free, the classical raw identities): k needed for levels <= 3, 4, 5: '
    f'{cum(kq_level, 3)}, {cum(kq_level, 4)}, {cum(kq_level, 5)}')
log(f'SUMMARY (c-free, P_n expanded by Laplace): k needed for levels <= 3, 4, 5: '
    f'{cum(kc_level, 3)}, {cum(kc_level, 4)}, {cum(kc_level, 5)}')
kraw = max(kq_level.values())
if FAIL:
    log('FAILED:', FAIL)
    sys.exit(3)
log(f'k_raw = {kraw}')
log('JET COUNT DONE')
