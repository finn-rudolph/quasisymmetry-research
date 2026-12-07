"""M145: checker for hierarchy.md (the near-axis hierarchy, levels 2-5, in X60's tube-operator form).

Every printed line starts with the number of the equation of hierarchy.md that it checks. Order:
  (3)  h's Taylor coefficients from (D), recursion (3) of the text, orders <= 4
  (8)  Laplace degree by degree: q_n = P_n + (X_n Zb^n + Xb_n Z^n)/2
  (10) degree bookkeeping: where the multipole X_n first enters F, G, H, W
  (12) the multipole lemma: pure coefficient of X_n in S_{n-2} is -2n(n-1) i Kb^2; X_n solved
  (11) level 2: F_1, G_1, R_0 = R_1 = S_0 = 0, w_0 = 2i(K gb - Kb g) with D w_0 = 0
  (4)  the transport identity B.grad S = h_G S + {F, R} - w_G R at fibre degrees 0..3 (engine's own series)
  (15) the leading parts: R_2 proportional to F_1^2; S_2 = w11 Z Zb after the octupole
  (16) the transport identity at degrees 1, 2, 3 with SYMBOLS for the rows: linear in the rows, top-row coefficients
       equal to the hand formula, Lambda_2 = [F_2, R_2] - w0 omG R_2; the solved forms of the text (sympy)
  (17) W12, W21, H22 built with the quintupole X_5 left free contain no X_5
  --- only from here on are the row files read ---
  (13) C3 and the twelve rows of res_L45.json against the engine, symbolically; sigma-symmetry of the files
  (16) the identity of (16) with the FILE rows substituted for the symbols: exactly zero at degrees 1, 2, 3
  (17) the X_5-free W12, W21, H22 equal the files

Self-contained: imports no code, row or multipole of M126, X64 or X73. Exact: coefficients a + I b with a, b in
Q[jets] (python-flint fmpq_mpoly), u = 1/K, ub = 1/Kb reduced by K u = Kb ub = 1.

Usage: swarm/sw run M145 swarm/M145/hierarchy_check.py [--neg hFFGG|laplace|area|row]
  negative controls: hFFGG (h_FFGG from (D) plus 1), laplace (drop -<k, d_v chi> in (8)), area (drop G_s [chi, F] in
  W), row (add one monomial to the file row L5_H13). Each must make the run fail at the places stated in the text.
"""
import sys, json, math, time, hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq

T0 = time.time()
ROOT = Path(__file__).resolve().parents[2]
NEG = sys.argv[sys.argv.index('--neg') + 1] if '--neg' in sys.argv else None
assert NEG in (None, 'hFFGG', 'laplace', 'area', 'row')
FAIL = []


def log(*a):
    print(f'[{time.time() - T0:5.1f}s]', *a, flush=True)


def check(ok, tag, msg_ok, msg_bad):
    log(tag, msg_ok if ok else 'FAIL: ' + msg_bad)
    if not ok:
        FAIL.append(tag + ' ' + msg_bad)
    return ok


MAXL = 5
NQ = 10
CONSTS = ['hF', 'hFF', 'hFFF', 'hFFFF', 'omF', 'omG', 'lFF', 'lFG', 'lGG', 'mFFF', 'mFFG', 'mFGG', 'mGGG']
MULT = ['X3', 'Xb3', 'X4', 'Xb4', 'X5', 'Xb5']
# symbols standing for the rows (used only in step (16)); 'd' = arclength derivative
ROWS = ['rC3', 'rC3d', 'rW11', 'rW11d', 'rH30', 'rH21', 'rH12', 'rH03', 'rW21', 'rW21d', 'rW12', 'rW12d',
        'rH40', 'rH31', 'rH22', 'rH13', 'rH04']
names = ['K', 'Kb', 'u', 'ub', 'g', 'gb'] + CONSTS + [f'Q{j}' for j in range(NQ)] + [f'Qb{j}' for j in range(NQ)]
names += MULT + ['DUMMY'] + ROWS + ['DUMMY2']
ctx = fmpq_mpoly_ctx.get(tuple(names))
gens = ctx.gens()
V = dict(zip(names, gens))
ix = {n: j for j, n in enumerate(names)}
iK, iKb, iu, iub = ix['K'], ix['Kb'], ix['u'], ix['ub']
ZERO, ONE = ctx.constant(0), ctx.constant(1)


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
    """a + I b, a and b in Q[jets]"""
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
        return C(s.a * o, s.b * o)          # rational scalar or real jet polynomial (no I)

    def iszero(s):
        return s.a.is_zero() and s.b.is_zero()

    def __len__(s):
        return len(s.a.coeffs()) + len(s.b.coeffs())

    def deriv(s, name):
        return C(s.a.derivative(ix[name]), s.b.derivative(ix[name]))

    def has(s, *nms):
        js = [ix[n] for n in nms]
        return any(e[j] for e in s.a.monoms() + s.b.monoms() for j in js)


def cr(p):
    return C(p, ZERO)


CZERO, CI = cr(ZERO), C(ZERO, ONE)

# ---------- the derivation: (L2) and Q_j' = Q_{j+1}; Z, Zb parallel (dot Z = dot Zb = 0)
Kj, Kbj, gj, gbj, Q0, Qb0, hF = (V[n] for n in ('K', 'Kb', 'g', 'gb', 'Q0', 'Qb0', 'hF'))
RULES = {'K': gj - 2 * Kbj * Q0, 'Kb': gbj - 2 * Kj * Qb0, 'g': hF * Kj - 2 * gbj * Q0, 'gb': hF * Kbj - 2 * gj * Qb0}
RULES['u'] = -V['u'] ** 2 * RULES['K']
RULES['ub'] = -V['ub'] ** 2 * RULES['Kb']
for st in ('Q', 'Qb'):
    for j in range(NQ - 1):
        RULES[f'{st}{j}'] = V[f'{st}{j + 1}']
for n_ in MULT:          # an unsolved multipole: its derivative is marked and must not reach what solves it
    RULES[n_] = V['DUMMY']
for r in ROWS:           # row symbols: first derivatives only where step (16) needs them; others marked
    RULES[r] = V[r + 'd'] if r + 'd' in ROWS else V['DUMMY2']
RULES = {ix[k]: v for k, v in RULES.items()}
TOP = (ix[f'Q{NQ - 1}'], ix[f'Qb{NQ - 1}'])


def Dp(p):
    out = ZERO
    for j, r in RULES.items():
        dp = p.derivative(j)
        if not dp.is_zero():
            out += dp * r
    for e in p.monoms():
        assert e[TOP[0]] == 0 and e[TOP[1]] == 0, 'raise NQ'
    return lnorm(out)


def Dc(c):
    return C(Dp(c.a), Dp(c.b))


# complex conjugation sigma: swap the barred jets, I -> -I, Z <-> Zb (constants are fixed)
SW = list(range(len(names)))
for l, r in [('K', 'Kb'), ('u', 'ub'), ('g', 'gb'), ('X3', 'Xb3'), ('X4', 'Xb4'), ('X5', 'Xb5')] + \
        [(f'Q{j}', f'Qb{j}') for j in range(NQ)]:
    SW[ix[l]], SW[ix[r]] = ix[r], ix[l]
SWG = [gens[SW[j]] for j in range(len(names))]


def sig(p):
    return p.compose(*SWG)


def csig(c):
    return C(sig(c.a), -sig(c.b))


# ---------- fibre series {(deg Z, deg Zb): C}
def s_add(*As):
    out = {}
    for A in As:
        for k, v in A.items():
            out[k] = out[k] + v if k in out else v
    return {k: v for k, v in out.items() if not v.iszero()}


def s_scale(A, c):        # c: rational, jet polynomial or C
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


def s_eq(A, B):
    D_ = s_add(A, s_neg(B))
    return not D_


def s_len(A):
    return sum(len(v) for v in A.values())


def s_has(A, *nms):
    return any(v.has(*nms) for v in A.values())


def s_dZ(A):
    return {(p - 1, q): v * p for (p, q), v in A.items() if p}


def s_dZb(A):
    return {(p, q - 1): v * q for (p, q), v in A.items() if q}


def s_dot(A):             # (6): horizontal derivative = d/ds at fixed Z, Zb (parallel frame)
    out = {k: Dc(v) for k, v in A.items()}
    return {k: v for k, v in out.items() if not v.iszero()}


def s_cj(A):
    return {(q, p): csig(v) for (p, q), v in A.items()}


def inner(A, B, N):        # (6): <d_v a, d_v b> = 2 (a_Z b_Zb + a_Zb b_Z)
    return s_scale(s_add(s_mul(s_dZ(A), s_dZb(B), N), s_mul(s_dZb(A), s_dZ(B), N)), 2)


def area(A, B, N):         # (6): [a, b] = omega(d_v a, d_v b) = 2 i (a_Zb b_Z - a_Z b_Zb)
    return s_scale(s_add(s_mul(s_dZb(A), s_dZ(B), N), s_neg(s_mul(s_dZ(A), s_dZb(B), N))), C(ZERO, 2 * ONE))


def lap(A):                # (6): Delta_v = 4 d_Z d_Zb
    return s_scale(s_dZ(s_dZb(A)), 4)


def invlap(A):             # the preimage under Delta_v divisible by Z Zb
    return {(p + 1, q + 1): v * fmpq(1, 4 * (p + 1) * (q + 1)) for (p, q), v in A.items()}


ONE_S = {(0, 0): cr(ONE)}
P = {(0, 1): cr(Kj * fmpq(1, 2)), (1, 0): cr(Kbj * fmpq(1, 2))}        # (5): P = <k, xi> = (K Zb + Kb Z)/2


def harmonic(X, n):        # (X Zb^n + sigma(X) Z^n)/2
    X = X if isinstance(X, C) else cr(X)
    return {(0, n): X * fmpq(1, 2), (n, 0): csig(X) * fmpq(1, 2)}


def inv_a(N):              # 1/a = 1/(1 - P)
    out, pk = dict(ONE_S), dict(ONE_S)
    for _ in range(N):
        pk = s_mul(pk, P, N)
        out = s_add(out, pk)
    return out


# ---------- (3): h's Taylor coefficients from (D), by the recursion of the text
# h = sum h_ab f^a G^b/(a! b!), L = log(w/w0) = sum L_ab f^a G^b/(a! b!), f = F - 1, L_00 = 0, h_00 = 0;
# h_{a,b+1} = b L_{a+1,b-1} + sum_{a'<=a, b'<=b} C(a,a') C(b,b') h_{a'b'} L_{a-a', b-b'+1}
Lsym = {(1, 0): 'omF', (0, 1): 'omG', (2, 0): 'lFF', (1, 1): 'lFG', (0, 2): 'lGG',
        (3, 0): 'mFFF', (2, 1): 'mFFG', (1, 2): 'mFGG', (0, 3): 'mGGG'}
Lc = {k: V[v] for k, v in Lsym.items()}
Hc = {(0, 0): ZERO, (1, 0): V['hF'], (2, 0): V['hFF'], (3, 0): V['hFFF'], (4, 0): V['hFFFF']}
for d in range(1, 5):                       # order of the new coefficient h_{a,b+1}, a + b + 1 = d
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
if NEG == 'hFFGG':
    Hc[(2, 2)] = Hc[(2, 2)] + ONE
hand3 = {(0, 1): ZERO, (1, 1): V['hF'] * V['omG'], (0, 2): V['omF'],
         (2, 1): V['hFF'] * V['omG'] + 2 * V['hF'] * V['lFG'],
         (1, 2): V['lFF'] + V['hF'] * V['omG'] ** 2 + V['hF'] * V['lGG'],
         (0, 3): 2 * V['lFG'] + V['omF'] * V['omG']}
check(all(Hc[k] == v for k, v in hand3.items()), '(3)', 'orders 1-3 of h from (D) equal the hand list of (3)',
      'h from (D) differs from the hand list')
for k in sorted(Hc, key=lambda k: (sum(k), k[1])):
    if k[1] > 0 and sum(k) == 4:
        log('(3)', f'h_({k[0]},{k[1]}) =', str(Hc[k]))
HR = {k: cr(v) for k, v in Hc.items() if not v.is_zero()}
HGR = {(a, b - 1): v for (a, b), v in HR.items() if b >= 1}          # coefficients of h_G
LR = {k: cr(v) for k, v in Lc.items()}
LGR = {(a, b - 1): v for (a, b), v in LR.items() if b >= 1}          # coefficients of L_G


def compose(f, G, coeffs, N):
    """sum c_ab f^a G^b/(a! b!) to fibre degree N; f, G without constant term"""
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
    """(7): the fields of chi = s + qs in the tube, F, G, H to fibre degree N, W to N - 1."""

    def __init__(s, qs, N, need_H=True):
        s.qs, s.N = qs, N
        s.ia = inv_a(N)
        s.chis = s_add(ONE_S, s_dot(s_tr(qs, N)))
        s.u1 = s_mul(s.chis, s.ia, N)              # chi_s / a
        s.u2 = s_mul(s.u1, s.ia, N)                # chi_s / a^2
        s.F = s_add(s_mul(s.u1, s.u1, N), inner(qs, qs, N))
        s.G = s.bgrad(s.F, N)
        s.H = s.bgrad(s.G, N) if need_H else None
        s.W = s.det(s.F, s.G, N - 1)

    def bgrad(s, f, N):                            # B.grad f = (chi_s/a^2) f_s + <d_v chi, d_v f>
        return s_add(s_mul(s.u2, s_dot(f), N), inner(s.qs, f, N))

    def det(s, f, g, N):                           # {f, g} = det(grad f, grad g, B); a{f,g} = chi_s[f,g] + f_s[g,chi] + g_s[chi,f]
        t = s_add(s_mul(s.chis, area(f, g, N), N), s_mul(s_dot(f), area(g, s.qs, N), N),
                  {} if NEG == 'area' else s_mul(s_dot(g), area(s.qs, f, N), N))
        return s_mul(s.ia, t, N)

    def profiles(s):
        N = s.N
        s.f = s_add(s.F, s_neg(ONE_S))
        s.w0 = s.W.get((0, 0), CZERO)
        s.hFG = compose(s.f, s.G, HR, N)
        s.L = compose(s.f, s.G, LR, N - 1)
        s.wFG = s_scale(expo(s.L, N - 1), s.w0)                 # (2): w = w0 exp L
        s.R = s_add(s.H, s_neg(s.hFG)) if s.H is not None else None
        s.S = s_add(s.W, s_neg(s.wFG))
        s.hG = compose(s.f, s.G, HGR, N - 1)                    # h_G(F, G)
        s.wG = s_mul(s.wFG, compose(s.f, s.G, LGR, N - 1), N - 1)   # w_G(F, G) = w L_G
        return s

    def transport(s, Rs, Ss, m):
        """degree m of  B.grad S - h_G S - {F, R} + w_G R   ((4); zero for the true R, S)"""
        out = s_add(s.bgrad(Ss, m), s_neg(s_mul(s.hG, Ss, m)), s_neg(s.det(s.F, Rs, m)), s_mul(s.wG, Rs, m))
        return s_part(out, m)


# ---------- (8), (10), (12): build chi degree by degree
q = {2: harmonic(V['Q0'], 2)}          # (8) at degree 0: Delta_v q_2 = 0
free5 = None
for n in range(3, MAXL + 1):
    qs = s_add(*q.values())
    N = n - 1
    T = Tube(qs, N, need_H=False)       # Laplace (8) at degree n - 2 uses chi_s / a from the lower q only
    E = s_add(s_dot(T.u1), s_mul(s_add(ONE_S, s_neg(P)), lap(qs), N),
              {} if NEG == 'laplace' else s_neg(inner(P, qs, N)))
    E = s_tr(E, N)
    assert not any(k[0] + k[1] < n - 2 for k in E), f'Laplace fails below degree {n - 2}'
    Pn = invlap(s_neg(s_part(E, n - 2)))
    Xn, Xbn = f'X{n}', f'Xb{n}'
    T = Tube(s_add(qs, Pn, harmonic(V[Xn], n)), N, need_H=(n == MAXL)).profiles()
    # (10): where the free multipole X_n enters
    low = [(nm, m) for nm, A in (('F', T.F), ('G', T.G), ('H', T.H or {}), ('W', T.W)) for m in range(N + 1)
           if s_has(s_part(A, m), Xn, Xbn, 'DUMMY')]
    expect = [('G', n - 1), ('W', n - 2)] + ([('H', n - 1)] if n == MAXL else [])
    check(sorted(low) == sorted(expect), '(10)', f'n={n}: X_{n} first enters G_{n - 1}, W_{n - 2}'
          + (f', H_{n - 1}' if n == MAXL else '') + ' (none of F_<=' + str(N) + ')', f'X_{n} enters {low}')
    S = T.S
    mixed = {k: v for k, v in s_part(S, n - 2).items() if k[0] and k[1]}
    check(not s_has(s_part(S, n - 2), 'DUMMY') and not s_has(mixed, Xn, Xbn), '(10)',
          f'n={n}: S_{n - 2} has no derivative of X_{n}; its mixed parts have no X_{n}', 'X_n in mixed S or DUMMY')
    if n == MAXL:
        free5 = T
    pure = S[(0, n - 2)]
    alpha = pure.deriv(Xn)
    rest = pure - C(alpha.a * V[Xn], alpha.b * V[Xn])
    assert not rest.has(Xn) and not pure.has(Xbn), 'pure part not linear in X_n alone'
    piv = C(ZERO, -2 * n * (n - 1) * Kbj ** 2)
    check((alpha - piv).iszero(), '(12)', f'n={n}: coefficient of X_{n} in the Zb^{n - 2} part of S_{n - 2} '
          f'= {-2 * n * (n - 1)} i Kb^2', f'pivot {alpha.a} + I {alpha.b}')
    sol = rest * C(ZERO, V['ub'] ** 2 * fmpq(1, -2 * n * (n - 1)))    # X_n = -rest/(-2n(n-1) i Kb^2)
    q[n] = s_add(Pn, harmonic(sol, n))
    S2 = Tube(s_add(qs, q[n]), N, need_H=False).profiles().S
    check((0, n - 2) not in S2 and (n - 2, 0) not in S2, '(12)', f'n={n}: both pure parts of S_{n - 2} vanish; '
          f'P_{n}: {s_len(Pn)} terms, X_{n}: {len(sol)} terms', 'pure parts not killed')

qs = s_add(*q.values())
T = Tube(qs, MAXL - 1).profiles()
F, G, H, W, R, S = T.F, T.G, T.H, T.W, T.R, T.S
log('fields:', {nm: s_len(A) for nm, A in (('F', F), ('G', G), ('H', H), ('W', W), ('R', R), ('S', S))})

# ---------- (11): level 2
F1, G1 = s_part(F, 1), s_part(G, 1)
check(s_eq(F1, s_scale(P, 2)) and s_eq(G1, {(0, 1): cr(gj), (1, 0): cr(gbj)}) and s_eq(s_part(H, 1), s_scale(F1, cr(hF))),
      '(11)', 'F_1 = 2P, G_1 = g Zb + gb Z, H_1 = h_F F_1 under (L2)', 'level-2 jets')
w0 = W[(0, 0)]
check((w0 - C(ZERO, 2 * (Kj * gbj - Kbj * gj))).iszero() and Dc(w0).iszero(), '(11)',
      'W_0 = 2i(K gb - Kb g), D W_0 = 0 under (L2)', 'W_0')
check(not any(sum(k) < 2 for k in R) and not any(sum(k) < 1 for k in S), '(11)',
      'R_0 = R_1 = 0 and S_0 = 0 identically', 'R or S below level 3')
check(s_eq(s_cj(R), R) and s_eq(s_cj(S), S), '(13)', 'R and S are sigma-invariant (real)', 'sigma')

# ---------- (4): the transport identity on the engine's own series
for m in range(0, MAXL - 1):
    t = T.transport(R, S, m)
    check(not t, '(4)', f'degree {m}: B.grad S - h_G S - {{F,R}} + w_G R = 0', f'degree {m}: {s_len(t)} terms')

# ---------- (15): the shapes
F1sq = s_mul(F1, F1, 2)
C3e = R[(1, 1)] * C(Kj * Kbj)                                  # C3 := K Kb (Z Zb coefficient of R_2)
check(s_eq(s_part(R, 2), s_scale(F1sq, C3e * cr(V['u'] ** 2 * V['ub'] ** 2 * fmpq(1, 2)))), '(15)',
      'R_2 = C3 F_1^2 / (2 K^2 Kb^2)', 'R_2 not proportional to F_1^2')
mixedS2 = {k: v for k, v in s_part(S, 2).items()}
check(list(mixedS2) == [(1, 1)], '(15)', 'S_2 = w11 Z Zb (pure parts solved)', 'S_2 shape')

# ---------- (16): the transport identity written on the FILE rows
# R^f = C3 F_1^2/(2K^2Kb^2) + sum H_ab Z^a Zb^b (degrees 3, 4), S^f = W11 Z Zb + W21 Z^2 Zb + W12 Z Zb^2, first with
# symbols for the rows; the coefficients of the symbols are then multiplied by the file rows (and their D-derivatives)
Vr = {r: cr(V[r]) for r in ROWS}
Rsym = s_add(s_scale(F1sq, Vr['rC3'] * cr(V['u'] ** 2 * V['ub'] ** 2 * fmpq(1, 2))),
             {(a, 3 - a): Vr[f'rH{a}{3 - a}'] for a in range(4)},
             {(a, 4 - a): Vr[f'rH{a}{4 - a}'] for a in range(5)})
Ssym = {(1, 1): Vr['rW11'], (2, 1): Vr['rW21'], (1, 2): Vr['rW12']}
TOPROWS = {1: [], 2: ['rH30', 'rH21', 'rH12', 'rH03', 'rW11', 'rW11d'],
           3: ['rH40', 'rH31', 'rH22', 'rH13', 'rH04', 'rW21', 'rW12', 'rW21d', 'rW12d']}
LOWER = {1: ['rC3'], 2: ['rC3', 'rC3d'], 3: ['rC3', 'rC3d', 'rH30', 'rH21', 'rH12', 'rH03', 'rW11', 'rW11d']}
# hand coefficients (16): [F_1, R] = 2i(K d_Z - Kb d_Zb) R and  D S = S' + 2(Qb Z d_Zb + Q Zb d_Z) S, so the
# Z^a Zb^b coefficient of  D S_m - [F_1, R_{m+1}]  is, in the top rows:
Kc, Kbc, Qc, Qbc = cr(Kj), cr(Kbj), cr(Q0), cr(Qb0)
I2 = C(ZERO, 2 * ONE)


def hand_top(m):
    """{(a, b): {row symbol: coefficient}} of D S_m - [F_1, R_{m+1}] in the top rows"""
    out = {}
    if m == 1:
        return out
    Rt = {(a, m + 1 - a): f'rH{a}{m + 1 - a}' for a in range(m + 2)}
    St = {(1, 1): 'rW11'} if m == 2 else ({(2, 1): 'rW21', (1, 2): 'rW12'} if m == 3 else {})

    def add(k, r, c):
        out.setdefault(k, {})
        out[k][r] = out[k].get(r, CZERO) + c
    for (a, b), r in Rt.items():            # -2i K a Z^(a-1) Zb^b + 2i Kb b Z^a Zb^(b-1)
        if a:
            add((a - 1, b), r, -(I2 * Kc) * a)
        if b:
            add((a, b - 1), r, I2 * Kbc * b)
    for (a, b), r in St.items():            # S' + 2 Qb b Z^(a+1) Zb^(b-1) + 2 Q a Z^(a-1) Zb^(b+1)
        add((a, b), r + 'd', cr(ONE))
        if b:
            add((a + 1, b - 1), r, Qbc * (2 * b))
        if a:
            add((a - 1, b + 1), r, Qc * (2 * a))
    return out


TS = {}
for m in (1, 2, 3):
    t = T.transport(Rsym, Ssym, m)
    used = sorted({r for v in t.values() for r in ROWS if v.has(r)})
    assert not s_has(t, 'DUMMY', 'DUMMY2'), 'a derivative not provided reached (16)'
    zero_part = all(C(v.a.compose(*[ZERO if nm in ROWS else gens[j] for j, nm in enumerate(names)]),
                      v.b.compose(*[ZERO if nm in ROWS else gens[j] for j, nm in enumerate(names)])).iszero()
                    for v in t.values())
    check(zero_part and set(used) <= set(TOPROWS[m] + LOWER[m]), f'(16)',
          f'degree {m}: (4) on symbolic rows is linear in the rows; rows used: {used}', f'rows {used}')
    ht = hand_top(m)
    okh = True
    for k, v in t.items():
        for r in TOPROWS[m]:
            c_eng = v.deriv(r)
            c_hand = ht.get(k, {}).get(r, CZERO)
            okh &= (c_eng - c_hand).iszero()
    for k, dct in ht.items():
        for r, c in dct.items():
            okh &= (t.get(k, CZERO).deriv(r) - c).iszero()
    lam = 0                                  # Lambda: what remains of (4) after the top rows
    for k, v in t.items():
        for r in TOPROWS[m]:
            v = v - ht.get(k, {}).get(r, CZERO) * Vr[r]
        lam += len(v)
    check(okh, '(16)', f'degree {m}: top-row coefficients = 2i(K d_Z - Kb d_Zb) and S\' + 2(Qb Z d_Zb + Q Zb d_Z) '
          f'(hand); the lower-row remainder Lambda has {lam} terms',
          'top-row coefficients differ from the hand formula')
    if m == 2:                              # the hand form of Lambda_2 = [F_2, R_2] - w0 omG R_2
        R2s = s_part(Rsym, 2)
        lam2 = s_add(area(s_part(F, 2), R2s, 2), s_neg(s_scale(R2s, w0 * cr(V['omG']))))
        top = {}
        for k in set(t) | set(ht):
            acc = CZERO
            for r in TOPROWS[m]:
                acc = acc + ht.get(k, {}).get(r, CZERO) * Vr[r]
            top[k] = acc
        check(s_eq(s_add(top, s_neg(t)), lam2), '(16)', 'degree 2: Lambda_2 = [F_2, R_2] - w0 omG R_2, '
              'a multiple of C3 alone', 'Lambda_2')
    TS[m] = (t, used)

# ---------- (16): the solved forms printed in the text (pure algebra on the hand coefficients)
import sympy as sp
K_, Kb_, Q_, Qb_, W11_, W11d_, W12_, W21_, W12d_, W21d_, H03_, H22_, Z_, Zb_ = sp.symbols(
    'K Kb Q Qb W11 W11d W12 W21 W12d W21d H03 H22 Z Zb')
I_ = sp.I
H12_ = 3 * Kb_ / K_ * H03_ - I_ / K_ * Q_ * W11_
H21_ = Kb_ / K_ * H12_ - I_ / (4 * K_) * W11d_
H30_ = (Kb_ * H21_ - I_ * Qb_ * W11_) / (3 * K_)
H13_ = (2 * K_ * H22_ + I_ / 2 * (W12d_ + 4 * Q_ * W21_)) / (3 * Kb_)
H04_ = (K_ * H13_ + I_ * Q_ * W12_) / (4 * Kb_)
H31_ = (2 * Kb_ * H22_ - I_ / 2 * (W21d_ + 4 * Qb_ * W12_)) / (3 * K_)
H40_ = (Kb_ * H31_ - I_ * Qb_ * W21_) / (4 * K_)
eqs = [2 * Q_ * W11_ - 2 * I_ * (K_ * H12_ - 3 * Kb_ * H03_), W11d_ - 4 * I_ * (K_ * H21_ - Kb_ * H12_),
       2 * Qb_ * W11_ - 2 * I_ * (3 * K_ * H30_ - Kb_ * H21_),
       2 * Q_ * W12_ - 2 * I_ * (K_ * H13_ - 4 * Kb_ * H04_), W12d_ + 4 * Q_ * W21_ - 2 * I_ * (2 * K_ * H22_ - 3 * Kb_ * H13_),
       W21d_ + 4 * Qb_ * W12_ - 2 * I_ * (3 * K_ * H31_ - 2 * Kb_ * H22_), 2 * Qb_ * W21_ - 2 * I_ * (4 * K_ * H40_ - Kb_ * H31_)]
ok = all(sp.simplify(e) == 0 for e in eqs)
F1_ = K_ * Zb_ + Kb_ * Z_
z0 = {W11_: 0, W11d_: 0, W12_: 0, W21_: 0, W12d_: 0, W21d_: 0}
R3_ = sp.Poly(sp.expand(H03_ / K_ ** 3 * F1_ ** 3), Z_, Zb_)
R4_ = sp.Poly(sp.expand(H22_ / (6 * K_ ** 2 * Kb_ ** 2) * F1_ ** 4), Z_, Zb_)
ok &= all(sp.simplify(R3_.coeff_monomial(Z_ ** a * Zb_ ** (3 - a)) - [H03_, H12_, H21_, H30_][a].subs(z0)) == 0
          for a in range(4))
ok &= all(sp.simplify(R4_.coeff_monomial(Z_ ** a * Zb_ ** (4 - a)) - [H04_, H13_, H22_, H31_, H40_][a].subs(z0)) == 0
          for a in range(5))
check(ok, '(16)', 'the solved forms for H12, H21, H30, H13, H04, H31, H40 satisfy (16) with Lambda = 0 and give '
      'R_3 = (H03/K^3) F_1^3, R_4 = H22/(6K^2Kb^2) F_1^4 when the W rows vanish', 'solved forms')

# ---------- (17): the genuine rows without the quintupole (the comparison with the files follows below)
Rf, Sf = free5.R, free5.S
g5 = {'L5_W12': Sf.get((1, 2), CZERO), 'L5_W21': Sf.get((2, 1), CZERO), 'L5_H22': Rf.get((2, 2), CZERO)}
check(all(not v.has('X5', 'Xb5', 'DUMMY') for v in g5.values()), '(17)',
      'W12, W21, H22 built with X_5 left free contain no X_5 and no derivative of it', 'genuine rows contain X_5')
dep = {k: sorted(n_ for n_ in ('X5', 'Xb5', 'DUMMY') if Rf.get(kk, CZERO).has(n_))
       for k, kk in (('H04', (0, 4)), ('H13', (1, 3)), ('H31', (3, 1)), ('H40', (4, 0)))}
log('(17)', 'with X_5 free (DUMMY = its derivative):', dep)

# =====================================================================================================
# ---------- the row files, read only now
NAMEMAP = {'K0': 'K', 'Kb0': 'Kb', 'u0': 'u', 'ub0': 'ub', 'g0': 'g', 'gb0': 'gb'}


def from_terms(terms):
    re_, im_ = ZERO, ZERO
    for num, den, mon in terms:
        m = ONE
        isI = False
        for v, k in mon:
            if v == 'I':
                assert k == 1
                isI = True
            else:
                m = m * V[NAMEMAP.get(v, v)] ** k
        if isI:
            im_ += m * fmpq(num, den)
        else:
            re_ += m * fmpq(num, den)
    return C(lnorm(re_), lnorm(im_))


def parse_c3(txt):
    """C3.txt: a sum of terms  [+-] [num[/den]*] var[^e]*...  over Q (no I)"""
    txt = txt.replace(' ', '').replace('\n', '')
    out, i, sgn = ZERO, 0, 1
    terms, cur = [], ''
    for ch in txt:
        if ch in '+-' and cur and cur[-1] not in '^*/':
            terms.append(cur)
            cur = ch
        else:
            cur += ch
    terms.append(cur)
    for t in terms:
        s = -1 if t.startswith('-') else 1
        t = t.lstrip('+-')
        coef, mono = fmpq(1), ONE
        for f in t.split('*'):
            if f[0].isdigit():
                nd = f.split('/')
                coef *= fmpq(int(nd[0]), int(nd[1]) if len(nd) > 1 else 1)
            else:
                v, _, e = f.partition('^')
                mono *= V[NAMEMAP.get(v, v)] ** (int(e) if e else 1)
        out += mono * coef * s
    return lnorm(out)


FILES = ('swarm/X64/lane/polys/C3.txt', 'swarm/X73/brief/res_L45.json')
for f_ in FILES:
    log('input', f_, 'sha256', hashlib.sha256((ROOT / f_).read_bytes()).hexdigest())
C3f = cr(parse_c3((ROOT / FILES[0]).read_text()))
rows = {k: from_terms(v) for k, v in json.loads((ROOT / FILES[1]).read_text()).items()}
if NEG == 'row':
    rows['L5_H13'] = rows['L5_H13'] + cr(Kj * Q0)
log('files:', {k: len(v) for k, v in [('C3', C3f)] + list(rows.items())}, 'terms')

# ---------- (13): the engine against the files
check((C3e - C3f).iszero(), '(13)', f'C3 agrees symbolically ({len(C3f)} terms)',
      f'C3 differs by {len(C3e - C3f)} terms')
mine = {'L4_W11': S.get((1, 1), CZERO)}
for a in range(4):
    mine[f'L4_H{a}{3 - a}'] = R.get((a, 3 - a), CZERO)
mine['L5_W12'], mine['L5_W21'] = S.get((1, 2), CZERO), S.get((2, 1), CZERO)
for a in range(5):
    mine[f'L5_H{a}{4 - a}'] = R.get((a, 4 - a), CZERO)
assert set(mine) == set(rows), (set(mine) ^ set(rows))
for k in mine:
    d = mine[k] - rows[k]
    check(d.iszero(), '(13)', f'{k} agrees symbolically ({len(rows[k])} terms)', f'{k} differs by {len(d)} terms')
check((0, 3) not in S and (3, 0) not in S, '(13)', 'W03, W30 vanish after the quintupole', 'W03/W30')
pairs = [('L4_H03', 'L4_H30'), ('L4_H12', 'L4_H21'), ('L5_W12', 'L5_W21'), ('L5_H04', 'L5_H40'),
         ('L5_H13', 'L5_H31'), ('L4_W11', 'L4_W11'), ('L5_H22', 'L5_H22')]
ok = all((csig(rows[a]) - rows[b]).iszero() for a, b in pairs) and (csig(C3f) - C3f).iszero()
check(ok, '(13)', 'files: sigma(H03) = H30, sigma(H12) = H21, sigma(W12) = W21, sigma(H04) = H40, '
      'sigma(H13) = H31; C3, W11, H22 sigma-invariant', 'sigma-symmetry of the files')

fileval = {'rC3': C3f, 'rW11': rows['L4_W11'], 'rW21': rows['L5_W21'], 'rW12': rows['L5_W12']}
for a in range(4):
    fileval[f'rH{a}{3 - a}'] = rows[f'L4_H{a}{3 - a}']
for a in range(5):
    fileval[f'rH{a}{4 - a}'] = rows[f'L5_H{a}{4 - a}']
for r in ('rC3', 'rW11', 'rW21', 'rW12'):
    fileval[r + 'd'] = Dc(fileval[r])
# ---------- (16) on the files: substitute the file rows (and their D-derivatives) for the row symbols
for m in (1, 2, 3):
    t, used = TS[m]
    tot = {}
    for k, v in t.items():
        acc = CZERO
        for r in used:
            acc = acc + v.deriv(r) * fileval[r]
        if not acc.iszero():
            tot[k] = acc
    check(not tot, '(16)', f'degree {m}: (4) holds exactly on the file rows (C3.txt, res_L45.json)',
          f'degree {m}: {s_len(tot)} terms on the files')

# ---------- (17): with the files
ok = all((v - rows[k]).iszero() for k, v in g5.items())
check(ok, '(17)', 'W12, W21, H22 built with X_5 left free agree with the files', 'genuine rows differ from the files')
gen = [('C3', C3f), ('W11', rows['L4_W11']), ('H03', rows['L4_H03']), ('W12', rows['L5_W12']),
       ('H22', rows['L5_H22'])]
log('(17)', 'genuine rows up to sigma:', {k: len(v) for k, v in gen}, 'total', sum(len(v) for _, v in gen),
    'terms; all thirteen rows:', len(C3f) + sum(len(v) for v in rows.values()))

import resource
log('maxrss', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024, 'MB')
log('ALL CHECKS PASS' if not FAIL else f'{len(FAIL)} CHECKS FAIL: ' + '; '.join(FAIL))
sys.exit(0 if not FAIL else 1)
