"""M46: second engine for local multiplicities (off Singular): truncated Macaulay dual spaces, linear algebra mod a
prime in python-flint.  For I = (f_i) in Q[[v]] and e >= 0 let D_e = {functionals supported on monomials of degree
<= e that kill I} = left kernel of the Macaulay matrix M_e (rows v^beta f_i truncated at degree e).  Then
dim D_e = N_e - rank_Q(M_e) <= N_e - rank_{F_P}(M_e) =: u_e (rigorous upper bound over Q), D_e is increasing in e,
and D_e = D_{e+1} implies D = D_e.  Hence: if u_e <= m for m + 2 consecutive e, then dim O/I <= m (exact over Q).
Here I = (Phi_j(p; sigma, z + y), j in rows) + (l(y)) [+ (sigma) with --boundary], the slice l eliminated (4 variables).
usage: dualmult.py chart z [p=1,-2,3/2] [rows=all|9|i,j,..] [l=1,2,3,5] [emax=8] [P=2147483647] [--boundary] [--noslice]"""
import sys, time
from fractions import Fraction
from itertools import combinations_with_replacement
from flint import nmod_mat
from m46lib import load_core, chart_nr2, chart_ni2, chart_s2
from locmult import shifted


def monos(n, e):
    """all exponent tuples of n variables with total degree <= e"""
    out = []

    def rec(i, left, cur):
        if i == n:
            out.append(tuple(cur))
            return
        for a in range(left + 1):
            rec(i + 1, left - a, cur + [a])
    rec(0, e, [])
    return out


def mulmod(f, g, e, P):
    h = {}
    for a, c in f.items():
        da = sum(a)
        for b, d in g.items():
            if da + sum(b) > e:
                continue
            k = tuple(x + y for x, y in zip(a, b))
            h[k] = (h.get(k, 0) + c * d) % P
    return {k: v for k, v in h.items() if v}


def powers(g, emax, e, P, n):
    pw = [{(0,) * n: 1}]
    for _ in range(emax):
        pw.append(mulmod(pw[-1], g, e, P))
    return pw


def slice_sub(f, lc, e, P):
    """f: {(k, a1, a2, a3, a4): residue}; substitute y4 = -(l1 y1 + l2 y2 + l3 y3)/l4, truncate at degree e
    -> dict over (sig, y1, y2, y3)"""
    inv = pow(lc[3] % P, -1, P)
    g = {(0, 1, 0, 0): (-lc[0] * inv) % P, (0, 0, 1, 0): (-lc[1] * inv) % P, (0, 0, 0, 1): (-lc[2] * inv) % P}
    g = {k: v for k, v in g.items() if v}
    amax = max(k[4] for k in f)
    pw = powers(g, amax, e, P, 4)
    out = {}
    for (k, a1, a2, a3, a4), c in f.items():
        if k + a1 + a2 + a3 + a4 > e:
            continue
        for m, d in pw[a4].items():
            key = (k + m[0], a1 + m[1], a2 + m[2], a3 + m[3])
            if sum(key) <= e:
                out[key] = (out.get(key, 0) + c * d) % P
    return {k: v for k, v in out.items() if v}


def dual_dims(polys, n, emax, P, verbose=True):
    """polys: dicts {exp n-tuple: residue}; -> list of u_e = N_e - rank_P(M_e), e = 0..emax"""
    res = []
    for e in range(emax + 1):
        cols = monos(n, e)
        cidx = {m: i for i, m in enumerate(cols)}
        rows = []
        for f in polys:
            ft = {k: v for k, v in f.items() if sum(k) <= e}
            if not ft:
                continue
            o = min(sum(k) for k in ft)
            for beta in monos(n, e - o):
                r = {}
                for k, v in ft.items():
                    kk = tuple(x + y for x, y in zip(k, beta))
                    if sum(kk) <= e:
                        r[cidx[kk]] = v
                if r:
                    rows.append(r)
        if not rows:
            res.append(len(cols))
            continue
        M = nmod_mat(len(rows), len(cols), P)
        for i, r in enumerate(rows):
            for j, v in r.items():
                M[i, j] = v
        rk = M.rank()
        res.append(len(cols) - rk)
        if verbose:
            print('  e = %d: N = %d, rows %d, rank %d, u_e = %d' % (e, len(cols), len(rows), rk, len(cols) - rk), flush=True)
    return res


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    flags = [a for a in sys.argv[1:] if a.startswith('--')]
    chart = args[0]
    z = [Fraction(v) for v in args[1].split(',')]
    p = tuple(Fraction(v) for v in (args[2] if len(args) > 2 else '1,-2,3/2').split(','))
    rows = args[3] if len(args) > 3 else 'all'
    lc = [int(v) for v in (args[4] if len(args) > 4 else '1,2,3,5').split(',')]
    emax = int(args[5]) if len(args) > 5 else 8
    P = int(args[6]) if len(args) > 6 else 2147483647
    t0 = time.time()
    F = load_core()
    idx = list(range(19)) if rows == 'all' else list(range(5)) if rows == '9' else [int(v) for v in rows.split(',')]
    cf = {'nr2': chart_nr2, 'ni2': chart_ni2, 's2': chart_s2}[chart]
    polys = []
    for j in idx:
        sh = shifted(cf(F[j], p), z)
        shm = {}
        for k, c in sh.items():
            c = Fraction(c)
            v = (c.numerator % P) * pow(c.denominator % P, -1, P) % P
            if v:
                shm[k] = v
        if '--noslice' in flags:
            polys.append({k: v for k, v in shm.items() if sum(k) <= emax})
        else:
            polys.append(slice_sub(shm, lc, emax, P))
    n = 5 if '--noslice' in flags else 4
    if '--boundary' in flags:
        polys.append({(1,) + (0,) * (n - 1): 1})
    print('chart', chart, 'z', [str(v) for v in z], 'p', [str(v) for v in p], 'rows', rows, 'l', lc, 'P', P, flags)
    u = dual_dims(polys, n, emax, P)
    print('u_e (upper bounds for dim D_e over Q):', u, '%.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
