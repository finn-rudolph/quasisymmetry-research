"""M44 corner, order 5: Taylor coefficients (in z, at a base point) of the order-5 relation R along a solution of the
order-3 ODE f'''' = Phi, in exact rational arithmetic (python-flint fmpq_series).

Parameters at the base point: jets (f0, f1, f2, f3) and constants (a1, c1, P1) with a1 = sqrt2 A1, c1 = sqrt2 C1;
order-5 constants (a2, c2, P2), a2 = sqrt2 A2, c2 = sqrt2 C2, enter R affinely.
Pipeline (unreduced, so nothing depends on the big symbolic R of elim5.py):
   f series from the ODE -> v2 = V2[f,f',f'',f'''] -> v4 = -c0/c1 (E4) -> R = v4' - 3 f'/f v4 - src (C5).
matrix(pt, K) returns the (K+1) x 4 matrix of Taylor coefficients of (R_0, R_a2, R_c2, R_P2).
Self-test: compares R(z=0) with the symbolic R of ord5.pkl."""
import sympy as sp, pickle, sys
from flint import fmpq_series, fmpq, fmpq_mat, ctx

d3 = pickle.load(open('ord3.pkl', 'rb'))
d5 = pickle.load(open('ord5_raw.pkl', 'rb'))
names = {}


def sym(n):
    if n not in names:
        names[n] = sp.Symbol(n)
    return names[n]


def load(s):
    e = sp.sympify(s)
    # re-create symbols without assumptions
    return e.xreplace({x: sym(str(x)) for x in e.free_symbols})


Phi, V2 = load(d3['Phi']), load(d3['V2'])
v41, c1e, c0e = load(d5['v41']), load(d5['c1']), load(d5['c0'])
a1, cc1, a2, cc2 = sym('a1'), sym('c1'), sym('a2'), sym('c2')
s2 = sp.sqrt(2)
rat = {sym('A1'): a1 / s2, sym('C1'): cc1 / s2, sym('A2'): a2 / s2, sym('C2'): cc2 / s2}
fsy = [sym('f')] + [sym(f'f_{k}') for k in range(1, 9)]
v2sy = [sym('v2')] + [sym(f'v2_{k}') for k in range(1, 6)]
v4 = sym('v4')
src = sp.expand(v41 - 3 * fsy[1] / fsy[0] * v4)
assert v4 not in src.free_symbols
ARGS = fsy + v2sy + [a1, cc1, sym('P1'), a2, cc2, sym('P2')]


def numden(e):
    e = sp.together(sp.expand(e.xreplace(rat)))
    n, d = sp.fraction(e)
    n, d = sp.expand(n), sp.expand(d)
    assert not (n.has(s2) or d.has(s2)), 'sqrt(2) left'
    # integer coefficients
    pn = sp.Poly(n, *ARGS); pd = sp.Poly(d, *ARGS)
    ln = sp.ilcm(1, 1, *[sp.fraction(c)[1] for c in pn.coeffs()])
    ld = sp.ilcm(1, 1, *[sp.fraction(c)[1] for c in pd.coeffs()])
    n = sp.expand(n * ln * ld); d = sp.expand(d * ln * ld)
    return sp.lambdify(ARGS, n, modules=[{}]), sp.lambdify(ARGS, d, modules=[{}]), n, d


F = {k: numden(e) for k, e in dict(Phi=Phi, V2=V2, c0=c0e, c1=c1e, src=src).items()}


def ev(name, args):
    n, d = F[name][0](*args), F[name][1](*args)
    return n / d


BACK = {'mode': 'q'}


def num(x):
    if BACK['mode'] == 'q':
        return fmpq(x)
    from flint import arb
    return x if isinstance(x, arb) else arb(x)


def ser(coeffs, prec):
    if BACK['mode'] == 'q':
        return fmpq_series([fmpq(c) for c in coeffs], prec=prec)
    from flint import arb_series
    return arb_series([num(c) for c in coeffs], prec=prec)


def fact(n):
    out = 1
    for i in range(2, n + 1):
        out *= i
    return out


def solve_f(f0, f1, f2, f3, a1v, c1v, P1v, N):
    """Taylor series of f to O(z^N) from f'''' = Phi."""
    cs = [num(f0), num(f1), num(f2) / 2, num(f3) / 6]
    zero = num(0)
    for m in range(4, N):
        fs_ = ser(cs, m)
        js = [fs_]
        for k in range(1, 4):
            js.append(js[-1].derivative())
        args = js + [zero] * 5 + [zero] * 6 + [num(a1v), num(c1v), num(P1v), zero, zero, zero]
        ph = ev('Phi', args)
        cs.append(ph[m - 4] / (m * (m - 1) * (m - 2) * (m - 3)))
    return ser(cs, N)


def R_series(pt, N, o5):
    """R as a series for the order-5 constants o5 = (a2, c2, P2). pt = (f0, f1, f2, f3, a1, c1, P1)."""
    f0, f1, f2, f3, a1v, c1v, P1v = pt
    ctx.cap = N + 2
    fs_ = solve_f(f0, f1, f2, f3, a1v, c1v, P1v, N)
    js = [fs_]
    for k in range(1, 9):
        js.append(js[-1].derivative())
    zero = num(0)
    cons = [num(a1v), num(c1v), num(P1v)] + [num(x) for x in o5]
    v2 = ev('V2', js + [zero] * 6 + cons)
    v2j = [v2]
    for k in range(1, 6):
        v2j.append(v2j[-1].derivative())
    args = js + v2j + cons
    v4s = -ev('c0', args) / ev('c1', args)
    R = v4s.derivative() - 3 * js[1] / js[0] * v4s - ev('src', args)
    return R


def matrix(pt, K):
    N = K + 10
    cols = []
    for o5 in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)):
        R = R_series(pt, N, o5)
        assert R.prec >= K + 1, (R.prec, K)
        cols.append([R[k] for k in range(K + 1)])
    base = cols[0]
    M = [[base[k], cols[1][k] - base[k], cols[2][k] - base[k], cols[3][k] - base[k]] for k in range(K + 1)]
    return M


if __name__ == '__main__':
    import random
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    # self-test against the symbolic R (ord5.pkl) at z = 0
    d = pickle.load(open('ord5.pkl', 'rb'))
    Rn, Rd = load(d['Rn']).xreplace(rat), load(d['Rd']).xreplace(rat)
    pt = [fmpq(random.randint(1, 9), random.randint(1, 9)) for _ in range(7)]
    o5 = [fmpq(random.randint(1, 9), random.randint(1, 9)) for _ in range(3)]
    sub = dict(zip([fsy[0], fsy[1], fsy[2], fsy[3], a1, cc1, sym('P1'), a2, cc2, sym('P2')],
                   [sp.Rational(int(x.p), int(x.q)) for x in pt + o5]))
    Rsym = sp.nsimplify(sp.simplify((Rn / Rd).subs(sub)))
    Rnum = R_series(pt, 12, o5)[0]
    print('self-test R(0): symbolic', Rsym, ' series', Rnum, ' equal:', sp.Rational(int(Rnum.p), int(Rnum.q)) == Rsym)
    # rank test at random rational points
    for trial in range(3):
        pt = [fmpq(random.randint(1, 9), random.randint(1, 9)) * random.choice([1, -1]) for _ in range(7)]
        pt[0] = abs(pt[0])
        K = 7
        M = matrix(pt, K)
        r4 = fmpq_mat(M).rank()
        r3 = fmpq_mat([row[1:] for row in M]).rank()
        print('point', [str(x) for x in pt], f'rank of [R0|Ra2|Rc2|RP2] (rows k=0..{K}):', r4, ' rank of [Ra2|Rc2|RP2]:', r3,
              '=> order 5', 'solvable' if r4 == r3 else 'NOT solvable', 'at this point')
