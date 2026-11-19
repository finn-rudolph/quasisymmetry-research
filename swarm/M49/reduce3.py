"""M46: reduction of the local equations at a boundary point to the smooth germ cut out by r pivot rows, and Hilbert
functions by truncated dual spaces (mod a prime P; ranks mod P give rigorous upper bounds u_e for dim D_e over Q).
At a point z where the pivot rows have independent differentials in the pivot variables, the pivot variables are
solved as power series in the remaining ones (Newton iteration, truncated at degree T), and substituted into the
other rows: psi_k(v) in n = 5 - r variables, generating I in O_n.  The reduction is exact (the pivot rows are among
the generators), so O_5/I = O_n/(psi_k).
library: reduced(chart, z, p, rows, piv_rows, piv_vars, T, P) -> (psi list, names of free variables)
usage: reduce3.py chart z p rows piv_rows|auto piv_vars|auto T [--boundary] [P]
  piv_vars: indices in (0=sig, 1..4 = y1..y4); e.g. O* in chart nr2: piv_rows 0,2 piv_vars 1,3"""
import sys, time
from fractions import Fraction
from flint import nmod_mat
from m46lib import load_core, chart_nr2, chart_ni2, chart_s2
from locmult import shifted
from dualmult import monos, dual_dims

P_DEF = 2147483647


def tmul(f, g, T, P):
    h = {}
    for a, c in f.items():
        da = sum(a)
        for b, d in g.items():
            if da + sum(b) > T:
                continue
            k = tuple(x + y for x, y in zip(a, b))
            h[k] = (h.get(k, 0) + c * d) % P
    return {k: v for k, v in h.items() if v}


def tadd(f, g, P, s=1):
    h = dict(f)
    for k, v in g.items():
        h[k] = (h.get(k, 0) + s * v) % P
    return {k: v for k, v in h.items() if v}


def compose(f, subs, nfree, T, P):
    """f: dict over 5 exponents (sig, y1..y4); subs: {var index: series dict over nfree exps} for pivot vars,
    free vars map to themselves (order = increasing index of the non-pivot vars) -> series over nfree exps, deg <= T"""
    free = [i for i in range(5) if i not in subs]
    one = {(0,) * nfree: 1}
    # powers cache for the pivot series
    pw = {i: [one] for i in subs}
    out = {}
    for e, c in f.items():
        base = [0] * nfree
        for pos, i in enumerate(free):
            base[pos] = e[i]
        if sum(base) > T:
            continue
        term = {tuple(base): c}
        ok = True
        for i in subs:
            k = e[i]
            if k:
                while len(pw[i]) <= k:
                    pw[i].append(tmul(pw[i][-1], subs[i], T, P))
                term = tmul(term, pw[i][k], T, P)
                if not term:
                    ok = False
                    break
        if ok:
            for k, v in term.items():
                out[k] = (out.get(k, 0) + v) % P
    return {k: v for k, v in out.items() if v}


def reduced(chart, z, p, rows, piv_rows, piv_vars, T, P=P_DEF, verbose=False):
    F = load_core()
    cf = {'nr2': chart_nr2, 'ni2': chart_ni2, 's2': chart_s2}[chart]
    polys = {}
    for j in rows:
        sh = shifted(cf(F[j], p), z)
        d = {}
        for k, c in sh.items():
            c = Fraction(c)
            v = (c.numerator % P) * pow(c.denominator % P, -1, P) % P
            if v:
                d[k] = v
        polys[j] = d
    r = len(piv_rows)
    nfree = 5 - r
    free = [i for i in range(5) if i not in piv_vars]
    # Jacobian of the pivot rows in the pivot variables at 0
    def lin(f, i):
        e = [0] * 5
        e[i] = 1
        return f.get(tuple(e), 0)
    A = nmod_mat(r, r, P)
    for a, j in enumerate(piv_rows):
        for b, i in enumerate(piv_vars):
            A[a, b] = lin(polys[j], i)
    assert A.rank() == r, 'pivot minor is singular mod P'
    Ainv = A.inv()
    # Newton (simplified, fixed inverse): Y <- Y - Ainv * G(Y), order gains 1 per step
    subs = {i: {} for i in piv_vars}
    for it in range(T + 1):
        G = [compose(polys[j], subs, nfree, T, P) for j in piv_rows]
        if all(not g for g in G):
            break
        for b, i in enumerate(piv_vars):
            corr = {}
            for a in range(r):
                c = int(Ainv[b, a])
                if c:
                    corr = tadd(corr, {k: v * c % P for k, v in G[a].items()}, P)
            subs[i] = tadd(subs[i], corr, P, s=-1)
    G = [compose(polys[j], subs, nfree, T, P) for j in piv_rows]
    assert all(not g for g in G), 'Newton did not converge'
    psi = [compose(polys[j], subs, nfree, T, P) for j in rows if j not in piv_rows]
    names = [['sig', 'y1', 'y2', 'y3', 'y4'][i] for i in free]
    return psi, names, subs


def auto_pivots(chart, z, p, rows, P=P_DEF):
    """greedy choice of pivot rows / variables: a maximal non-singular minor of the linear parts at the point"""
    F = load_core()
    cf = {'nr2': chart_nr2, 'ni2': chart_ni2, 's2': chart_s2}[chart]
    lin = []
    for j in rows:
        sh = shifted(cf(F[j], p), z)
        r = []
        for i in range(5):
            e = [0] * 5
            e[i] = 1
            c = Fraction(sh.get(tuple(e), 0))
            r.append((c.numerator % P) * pow(c.denominator % P, -1, P) % P)
        lin.append(r)
    piv_rows, piv_vars = [], []
    M = [list(r) for r in lin]
    used = set()
    for col in (1, 2, 3, 4, 0):          # prefer the S-variables as pivots, sigma last
        for a, r in enumerate(M):
            if a in used or r[col] == 0:
                continue
            inv = pow(r[col], -1, P)
            for b, r2 in enumerate(M):
                if b != a and r2[col]:
                    f = r2[col] * inv % P
                    M[b] = [(x - f * y) % P for x, y in zip(r2, r)]
            used.add(a)
            piv_rows.append(rows[a])
            piv_vars.append(col)
            break
    return piv_rows, piv_vars


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    flags = [a for a in sys.argv[1:] if a.startswith('--')]
    chart = args[0]
    z = [Fraction(v) for v in args[1].split(',')]
    p = tuple(Fraction(v) for v in args[2].split(','))
    rows = list(range(19)) if args[3] == 'all' else list(range(5)) if args[3] == '9' else [int(v) for v in args[3].split(',')]
    if args[4] == 'auto':
        piv_rows, piv_vars = auto_pivots(chart, z, p, rows)
        print('auto pivots: rows', piv_rows, 'vars', piv_vars)
    else:
        piv_rows = [int(v) for v in args[4].split(',')]
        piv_vars = [int(v) for v in args[5].split(',')]
    T = int(args[6])
    P = int(args[7]) if len(args) > 7 else P_DEF
    t0 = time.time()
    psi, names, subs = reduced(chart, z, p, rows, piv_rows, piv_vars, T, P)
    n = len(names)
    if '--boundary' in flags:
        psi = psi + [{(1,) + (0,) * (n - 1): 1}]
    print('chart', chart, 'z', [str(v) for v in z], 'p', [str(v) for v in p], 'free vars', names, 'T', T, flags,
          'orders of psi:', sorted(min(sum(k) for k in f) if f else -1 for f in psi), '%.1fs' % (time.time() - t0))
    u = dual_dims(psi, n, T, P, verbose=False)
    h = [u[0]] + [u[i] - u[i - 1] for i in range(1, len(u))]
    print('u_e:', u)
    print('h(d):', h, '%.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
