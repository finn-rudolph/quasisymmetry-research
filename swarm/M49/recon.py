"""M49: rational reconstruction in the line parameter t of the entries of the RREF kernel basis sampled by sample.py.
usage: recon.py name[,name2,..] [order=Ds] [nfit=all but 20] [--json out.json] [--cols j1,j2,..] [--quiet]
For every entry C[m, s](t) (m pivot monomial, s free monomial): Cauchy interpolation on the first nfit points
(extended Euclid on (prod (t - t_i), interpolant) modulo P, stopped at the first remainder with
deg r + deg u < nfit - 1 - MARGIN), then checked at the remaining points.  Reports numerator / denominator degrees.
An entry whose reconstruction fails has deg num + deg den >= nfit - 1 - MARGIN (more points needed)."""
import sys, os, json, time
import numpy as np
from flint import nmod_poly, nmod_mat
import m49lib
from m49lib import P

MARGIN = 6


def load(names):
    ds = [np.load(os.path.join(m49lib.RUNS, n + '.npz.out')) for n in names]
    return ds


def interp_matrix(ts):
    """coefficients of the interpolating polynomials: returns function Y (N x k int array) -> list of k coefficient lists"""
    N = len(ts)
    V = nmod_mat([[pow(int(t), j, P) for j in range(N)] for t in ts], P)
    return V.inv()


def ratrec(f, M, N, margin=MARGIN):
    """f, M nmod_poly; -> (num, den) with den monic, gcd 1, f = num/den mod M, deg num + deg den < N - 1 - margin; or None"""
    bound = N - 1 - margin
    zero = nmod_poly([0], P); one = nmod_poly([1], P)
    if f.is_zero():
        return zero, one
    r0, r1, u0, u1 = M, f, zero, one
    while True:
        if r1.is_zero():
            return None
        if r1.degree() + u1.degree() < bound:
            break
        q, r2 = divmod(r0, r1)
        r0, r1, u0, u1 = r1, r2, u1, u0 - q * u1
    g = r1.gcd(u1)
    if g.degree() > 0:
        r1, u1 = r1 // g, u1 // g
    lc = u1.leading_coefficient()
    ilc = pow(int(lc), -1, P)
    return r1 * ilc, u1 * ilc


def main():
    argv = sys.argv[1:]
    opts = {}
    for key in ('--json', '--cols'):
        if key in argv:
            i = argv.index(key)
            opts[key] = argv[i + 1]
            del argv[i:i + 2]
    args = [a for a in argv if not a.startswith('--')]
    names = args[0].split(',')
    order = args[1] if len(args) > 1 else 'Ds'
    ds = load(names)
    tden = int(ds[0]['tden'])
    ts = np.concatenate([d['t'] for d in ds]).astype(np.int64)
    C = np.concatenate([d['C_' + order] for d in ds]).astype(np.int64)
    piv = np.concatenate([d['piv_' + order] for d in ds]); free = np.concatenate([d['free_' + order] for d in ds])
    assert (piv == piv[0]).all() and (free == free[0]).all(), 'pivot pattern not constant'
    piv, free = piv[0], free[0]
    assert len(set(ts.tolist())) == len(ts)
    tres = np.array([(int(t) % P) * pow(tden, -1, P) % P for t in ts], dtype=np.int64)
    Ntot = len(ts)
    nfit = int(args[2]) if len(args) > 2 else Ntot - 20
    colsel = [int(x) for x in opts['--cols'].split(',')] if '--cols' in opts else None
    t0 = time.time()
    E3 = m49lib.monos(3, m49lib.T)
    deg = [sum(m) for m in E3]
    nr, nc = C.shape[1], C.shape[2]
    cols = list(range(nc)) if colsel is None else colsel
    Vinv = interp_matrix(tres[:nfit])
    Mt = nmod_poly([1], P)
    for t in tres[:nfit]:
        Mt = Mt * nmod_poly([(-int(t)) % P, 1], P)
    Y = C[:nfit][:, :, cols].reshape(nfit, nr * len(cols))
    nzcol = np.nonzero(Y.any(axis=0))[0]
    Co = (Vinv * nmod_mat(Y[:, nzcol].tolist(), P)).table()
    Co = np.array([[int(x) for x in row] for row in Co], dtype=np.int64)       # nfit x (number of non-zero entries)
    print('%s order %s: %d points (fit %d, check %d), %d x %d entries, %d not identically zero on the sample, interpolation %.1fs'
          % (names, order, Ntot, nfit, Ntot - nfit, nr, len(cols), len(nzcol), time.time() - t0), flush=True)
    tchk = [int(t) for t in tres[nfit:]]
    res = {}
    fails = 0
    lcm_all = nmod_poly([1], P)
    lcm_col = {}
    for k, idx in enumerate(nzcol):
        i, jj = divmod(int(idx), len(cols))
        j = cols[jj]
        f = nmod_poly(Co[:, k].tolist(), P)
        rr = ratrec(f, Mt, nfit)
        ok = rr is not None
        if ok:
            num, den = rr
            for t, y in zip(tchk, C[nfit:, i, j]):
                if (int(num(t)) - int(y) * int(den(t))) % P:
                    ok = False
                    break
        if not ok:
            fails += 1
            res[(i, j)] = None
            continue
        res[(i, j)] = (num.degree(), den.degree())
        lcm_all = lcm_all * (den // lcm_all.gcd(den))
        lc = lcm_col.get(j, nmod_poly([1], P))
        lcm_col[j] = lc * (den // lc.gcd(den))
    print('reconstruction: %d entries, %d failed (deg num + deg den >= %d), %.1fs' % (len(nzcol), fails, nfit - 1 - MARGIN, time.time() - t0))
    done = [v for v in res.values() if v is not None]
    if done:
        print('max deg num %d, max deg den %d, max (num + den) %d; common denominator of all reconstructed entries: degree %d'
              % (max(a for a, b in done), max(b for a, b in done), max(a + b for a, b in done), lcm_all.degree()))
    # per kernel vector (column s): degrees
    print('per kernel vector lam_s (s = free monomial, exponents of sig,y2,y4): deg s | entries (non-zero) | failed | max deg num | max deg den | deg lcm den | D_s = degree of the cleared vector')
    table = []
    for j in cols:
        ent = [(i, res[(i, j)]) for i in range(nr) if (i, j) in res]
        nf = sum(1 for _, v in ent if v is None)
        good = [v for _, v in ent if v is not None]
        lc = lcm_col.get(j)
        dl = lc.degree() if lc is not None else 0
        Ds_ = max([dl] + [a + dl - b for a, b in good]) if good else 0
        row = {'s': ''.join(map(str, E3[free[j]])), 'deg_s': deg[free[j]], 'entries': len(ent), 'failed': nf,
               'max_num': max([a for a, b in good], default=0), 'max_den': max([b for a, b in good], default=0),
               'deg_lcm_den': dl, 'D_s': Ds_ if nf == 0 else None}
        table.append(row)
        if '--quiet' not in sys.argv:
            print('  %s | %d | %3d | %3d | %4d | %4d | %4d | %s' % (row['s'], row['deg_s'], row['entries'], nf, row['max_num'], row['max_den'], dl, row['D_s']))
    # by degree of s
    print('by degree e of s: e | vectors | entries | failed | max num | max den | max D_s')
    summ = []
    for e in range(8):
        rows = [r for r in table if r['deg_s'] == e]
        if not rows:
            continue
        mD = None if any(r['D_s'] is None for r in rows) else max(r['D_s'] for r in rows)
        s = {'e': e, 'vectors': len(rows), 'entries': sum(r['entries'] for r in rows), 'failed': sum(r['failed'] for r in rows),
             'max_num': max(r['max_num'] for r in rows), 'max_den': max(r['max_den'] for r in rows), 'max_D_s': mD}
        summ.append(s)
        print('  %d | %2d | %4d | %4d | %4d | %4d | %s' % (e, s['vectors'], s['entries'], s['failed'], s['max_num'], s['max_den'], mD))
    # factorisation of the common denominator
    fac = lcm_all.factor()[1] if lcm_all.degree() > 0 else []
    fl = sorted([(f.degree(), int(m), [int(c) for c in f.coeffs()] if f.degree() <= 2 else None) for f, m in fac], key=lambda x: (x[0], str(x[2])))
    print('common denominator over F_P: factors (degree, multiplicity, coefficients if degree <= 2):')
    roots = []
    for dgr, m, cf in fl:
        if dgr == 1:
            r = (-cf[0]) * pow(cf[1], -1, P) % P
            # rational reconstruction of the root (small height), in units of t (t = root)
            rat = None
            for den in range(1, 2000):
                nu = r * den % P
                if nu > P // 2:
                    nu -= P
                if abs(nu) < 20000:
                    rat = '%d/%d' % (nu, den)
                    break
            roots.append((rat, m))
            print('   linear, mult %d, root t = %s' % (m, rat if rat else r))
        else:
            print('   degree %d, mult %d' % (dgr, m))
    out = {'names': names, 'order': order, 'points': Ntot, 'nfit': nfit, 'margin': MARGIN, 'P': P,
           'pivots': [''.join(map(str, E3[i])) for i in piv] if nr == 82 else 'all 792 monomials of (sig,y1,y2,y3,y4), order m49lib.monos(5,7)', 'free': [''.join(map(str, E3[i])) for i in free],
           'entries_nonzero': len(nzcol), 'failed': fails,
           'deg_common_den': lcm_all.degree(), 'den_factors': [(d_, m_) for d_, m_, _ in fl], 'den_linear_roots': roots,
           'per_vector': table, 'by_degree': summ,
           'entry_degrees': {'%d,%d' % k: v for k, v in res.items()}}
    if '--json' in opts:
        json.dump(out, open(os.path.join(m49lib.RUNS, opts['--json']), 'w'))
    print('done %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
