"""Referee test: X80's near-axis equations E, J, K on M126's level-<=4 flow at random non-helical points.

Independent engine: M126's field X on (K, g, Q, Q', J) as exported by X64 (swarm/X64/lane/r4_exact.json; graph
7f4c1a9f, 6ef55225, ACCEPTED), Bishop frame: K' = g - 2 Kb Q, g' = hF K - 2 gb Q, Q'' = Q2, J' from ImQQ3.
Every point of that 9-dimensional space starts a germ satisfying the level-3 equation and the third-order level-4
equation; the level-4 quadratic equation holds with h_FFF = Xi(point). So X80's E (level 3) and J must vanish at
every point, and X80's K must vanish with h0 = (4/3) Xi(point) (X80's normalisation h_F = -1).
Dictionary (derived in REVIEW.md): kappa = |K|, nu = Im(Kb g)/kappa^2, sigma = Re(Kb g)/kappa^2, C = 1/Im(Kb g),
tau = Im(K'/K), Frenet quadrupole Q K/Kb... alpha = 2 Re(Q Kb/K), l = -alpha;
A = 4 omF - 2, B = 4 omG, H = 2 hFF, a = 8 (omF^2 + lFF), b = 16 (omF omG + lFG), d0 = 8 (omG^2 + lGG),
h1 = 4 (hFF omG - 2 lFG), h2 = 4 (lFF - omG^2 - lGG), h3 = (4/3)(2 lFG + omF omG)  (from div B = 0, M126 Sec. 5).
Real data (Kb = conj K, ...), exact Gaussian-rational Taylor series along the flow, 3 derivatives.
Run: python3 generic_test.py [npoints]
"""
import json, os, random, sys
from fractions import Fraction as Fr
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import sympy as sp

class Cq:
    """Gaussian rational."""
    __slots__ = ('re', 'im')
    def __init__(s, re=0, im=0): s.re, s.im = Fr(re), Fr(im)
    def __add__(s, o): o = cq(o); return Cq(s.re + o.re, s.im + o.im)
    __radd__ = __add__
    def __sub__(s, o): o = cq(o); return Cq(s.re - o.re, s.im - o.im)
    def __neg__(s): return Cq(-s.re, -s.im)
    def __mul__(s, o): o = cq(o); return Cq(s.re*o.re - s.im*o.im, s.re*o.im + s.im*o.re)
    __rmul__ = __mul__
    def inv(s): n = s.re*s.re + s.im*s.im; return Cq(s.re/n, -s.im/n)
    def conj(s): return Cq(s.re, -s.im)
    def iszero(s): return s.re == 0 and s.im == 0
    def __repr__(s): return f'({s.re}+{s.im}i)'
def cq(x): return x if isinstance(x, Cq) else Cq(x)

N = 5  # series order: coefficients of s^0..s^(N-1)
def sadd(a, b): return [x + y for x, y in zip(a, b)]
def smul(a, b):
    out = [Cq() for _ in range(N)]
    for i in range(N):
        if a[i].iszero(): continue
        for j in range(N - i):
            out[i + j] = out[i + j] + a[i] * b[j]
    return out
def sinv(a):
    i0 = a[0].inv(); out = [i0] + [Cq() for _ in range(N - 1)]
    for k in range(1, N):
        acc = Cq()
        for j in range(1, k + 1): acc = acc + a[j] * out[k - j]
        out[k] = -(acc * i0)
    return out
def sconst(c): return [cq(c)] + [Cq() for _ in range(N - 1)]
def sint(a, c0):  # antiderivative with constant term c0
    return [cq(c0)] + [a[k] * Fr(1, k + 1) for k in range(N - 1)]

data = json.load(open('../../../X64/lane/r4_exact.json'))
STATE = ('K0', 'Kb0', 'g0', 'gb0', 'Q0', 'Qb0', 'Q1', 'Qb1', 'J')
INV = {'u0': 'K0', 'ub0': 'Kb0', 'q0': 'Q0', 'qb0': 'Qb0'}

def make_eval(terms, par):
    def ev(S):
        inv = {k: sinv(S[v]) for k, v in INV.items()}
        tot = sconst(0)
        for n, d, fac in terms:
            c = Cq(Fr(n, d))
            ser = None
            for v, e in fac:
                if v == 'I': c = c * pw(Cq(0, 1), e)
                elif v in par: c = c * pw(cq(par[v]), e)
                else:
                    base = inv[v] if v in INV else S[v]
                    for _ in range(e): ser = base if ser is None else smul(ser, base)
            term = [x * c for x in ser] if ser is not None else sconst(c)
            tot = sadd(tot, term)
        return tot
    return ev
def pw(x, e):
    r = Cq(1)
    for _ in range(e): r = r * x
    return r

syms = sp.symbols('C A B H a b d0 h0 h1 h2 h3 X Y v w S l l1 l2 l3 l4 l5 l6 T T1 T2 T3 T4 T5 T6 g t n nt')
loc = {str(s): s for s in syms}
def load(fn): return sp.sympify(open(fn).read().strip().replace('^', '**'), locals=loc)
EJK = {nm: load(fn) for nm, fn in (('E', 'E.txt'), ('J', 'J.txt'), ('K', 'K.txt'))}

def run(seed):
    rng = random.Random(seed)
    rq = lambda: Fr(rng.randint(-9, 9), rng.randint(1, 5))
    par = {'hF': Fr(-1), 'hFF': rq(), 'omF': rq(), 'omG': rq(), 'lFF': rq(), 'lFG': rq(), 'lGG': rq()}
    ev = {k: make_eval(v, par) for k, v in data.items()}
    # random real point; K real and positive WLOG (frame rotation), Im(Kb g) != 0
    K0 = Cq(Fr(rng.randint(1, 6), rng.randint(1, 4)))
    g0 = Cq(rq(), rq() or Fr(1)); Q0 = Cq(rq(), rq()); Q1 = Cq(rq(), rq()); J0 = Cq(rq())
    init = {'K0': K0, 'Kb0': K0.conj(), 'g0': g0, 'gb0': g0.conj(), 'Q0': Q0, 'Qb0': Q0.conj(),
            'Q1': Q1, 'Qb1': Q1.conj(), 'J': J0}
    S = {k: sconst(v) for k, v in init.items()}
    hF = cq(par['hF'])
    for it in range(N + 1):   # Picard iteration: exact through order N-1 after N steps
        Q2, Qb2, IQ3 = ev['Q2'](S), ev['Qb2'](S), ev['ImQQ3'](S)
        mi = Cq(0, Fr(-1, 2))  # 1/(2i)
        rhs = {'K0': sadd(S['g0'], [x * -2 for x in smul(S['Kb0'], S['Q0'])]),
               'Kb0': sadd(S['gb0'], [x * -2 for x in smul(S['K0'], S['Qb0'])]),
               'g0': sadd([x * hF for x in S['K0']], [x * -2 for x in smul(S['gb0'], S['Q0'])]),
               'gb0': sadd([x * hF for x in S['Kb0']], [x * -2 for x in smul(S['g0'], S['Qb0'])]),
               'Q0': S['Q1'], 'Qb0': S['Qb1'], 'Q1': Q2, 'Qb1': Qb2,
               'J': sadd(sadd([x * mi for x in smul(Q2, S['Qb1'])], [x * (Cq(0) - mi) for x in smul(Qb2, S['Q1'])]), IQ3)}
        S = {k: sint(rhs[k], init[k]) for k in STATE}
    # consistency: J = Im(Qb Q'') along the series, and reality
    Kb, K = S['Kb0'], S['K0']
    iK, iKb = sinv(K), sinv(Kb)
    Qt = smul(smul(S['Q0'], Kb), iK)              # Frenet quadrupole Q Kb/K
    Qtb = smul(smul(S['Qb0'], K), iKb)
    alpha = sadd(Qt, Qtb)                         # 2 Re
    Kp = sadd(S['g0'], [x * -2 for x in smul(Kb, S['Q0'])])
    Kbp = sadd(S['gb0'], [x * -2 for x in smul(K, S['Qb0'])])
    tau = [x * Cq(0, Fr(-1, 2)) for x in sadd(smul(Kp, iK), [x * -1 for x in smul(Kbp, iKb)])]
    kap2 = smul(K, Kb)
    Kbg = smul(Kb, S['g0']); Kgb = smul(K, S['gb0'])
    nu = smul([x * Cq(0, Fr(-1, 2)) for x in sadd(Kbg, [x * -1 for x in Kgb])], sinv(kap2))
    sig = smul([x * Fr(1, 2) for x in sadd(Kbg, Kgb)], sinv(kap2))
    fact = [1, 1, 2, 6, 24]
    def d(ser, k): return ser[k] * fact[k]
    val = lambda z: z.re if z.im == 0 else None
    for nmz, z in (('alpha', alpha), ('tau', tau), ('nu', nu), ('sigma', sig)):
        assert all(x.im == 0 for x in z), nmz
    Cc = 1 / val((Kbg[0] - Kgb[0]) * Cq(0, Fr(-1, 2)))
    # X80's level-2 relations (8) as a check of the dictionary: nu' = -2 (l + sigma) nu, sigma' = -sigma^2-1-nu^2+2 nu tau
    l0 = -val(alpha[0]); e0 = val(nu[1]) / (-2 * val(nu[0]))
    chk1 = (l0 - (e0 - val(sig[0])))
    chk2 = val(sig[1]) - (-val(sig[0])**2 - 1 - val(nu[0])**2 + 2 * val(nu[0]) * val(tau[0]))
    xi = ev['Xi']({k: sconst(v) for k, v in init.items()})[0]
    omF, omG, lFF, lFG, lGG, hFF = (par[k] for k in ('omF', 'omG', 'lFF', 'lFG', 'lGG', 'hFF'))
    sub = {'C': Cc, 'A': 4*omF - 2, 'B': 4*omG, 'H': 2*hFF, 'a': 8*(omF**2 + lFF), 'b': 16*(omF*omG + lFG),
           'd0': 8*(omG**2 + lGG), 'h0': Fr(4, 3) * val(xi), 'h1': 4*(hFF*omG - 2*lFG),
           'h2': 4*(lFF - omG**2 - lGG), 'h3': Fr(4, 3) * (2*lFG + omF*omG),
           'v': val(nu[0]), 'w': 1 / val(nu[0]), 'S': val(sig[0]), 'T': val(tau[0])}
    for k in range(4):
        sub['l' + (str(k) if k else '')] = -val(d(alpha, k))
        sub['T' + (str(k) if k else '')] = val(d(tau, k))
    sub = {loc[k]: sp.Rational(v.numerator, v.denominator) for k, v in sub.items()}
    out = {nm: sp.nsimplify(P.subs(sub)) for nm, P in EJK.items()}
    # negative controls: shift one constant or one jet entry; the equations must then fail
    ctl = []
    for key, nm in (('H', 'E'), ('l2', 'E'), ('a', 'J'), ('T3', 'J'), ('h0', 'K'), ('h2', 'K')):
        s2 = dict(sub); s2[loc[key]] = s2[loc[key]] + 1
        ctl.append(f'{nm}[{key}+1]={sp.N(EJK[nm].subs(s2), 4)}')
    # scale reference: size of the largest monomial value
    print(f'seed {seed}: (8) checks {chk1}, {chk2};  E = {out["E"]}, J = {out["J"]}, K = {out["K"]};'
          f'  e0 = {e0}, tau1 = {sub[loc["T1"]]}, l1 = {sub[loc["l1"]]}; controls: ' + ', '.join(ctl), flush=True)
    return out

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    for s in range(n): run(s)
