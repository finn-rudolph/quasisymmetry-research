"""M40: the reduced statement (R) on a slice (h, g, s), exact mod p, pointwise at every invariant stage-9 jet.

slice_test(M, h, g, s) -> record (dict).  For s != 0 (part (i)): the invariant stage-9 jets over (h, g, s) form a
finite set; for s = 0 (part (ii-a)) the non-symmetric ones are taken on two charts: A (q != 0) and B (q = 0,
u_y'' != 0); what is left has q = u_y'' = 0, i.e. u_0''(0) = 0 (the conclusion of (ii-a)).
At each Galois orbit (generic point in K = F_p[theta]/phi):
    rC   = rank of the columns of the odd kernel directions (C),      rM = rank of M = [C | c_P | c_u],
    dpi  = 2 - (rM - rC) = dim of pi(ker M), the projection of the odd tangent space to (dP, du11),
    v    = (q + 4hs, -q + (g - 4h)s), the prescribed velocity (theorem.md, Lemma 1),
    vin  = whether v lies in pi(ker M)      (necessary for an extension to stage 10: theorem.md, Theorem 2).
The slice PASSES (R) if vin is False at every orbit of the charts with v != 0 and chart B is empty (s = 0).

usage: m40_slice.py p h g s [h g s ...]      (rationals a/b allowed)
"""
import sys, os, time, json
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_engine import Model, modp
import m40_red, m40_point as mp

RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')


def orbit_record(M, B, Rd, ob, h, g, s, want_kernel=False):
    p = M.p
    K = ob.K
    vals = mp.full_point(B, Rd, ob.coords, K)
    names = B['names']
    labels, cols, mat = mp.odd_matrix_at(B, M, vals, K)
    iP, iu = cols.index('Pp'), cols.index('q11')
    Cmat = [[x for j, x in enumerate(r) if j not in (iP, iu)] for r in mat]
    rC = mp.rank_K(Cmat, K)
    rM = mp.rank_K(mat, K)
    q = K(2) * mp.eval_poly(B['extras']['u2_200'], names, vals, K)
    uy = K(2) * mp.eval_poly(B['extras']['u1_200'], names, vals, K)
    hh, gg, ss = K(modp(h, p)), K(modp(g, p)), K(modp(s, p))
    vP = q + K(4) * hh * ss
    vu = -q + (gg - K(4) * hh) * ss
    dpi = 2 - (rM - rC)
    rec = dict(deg=ob.deg, mult=ob.mult, rC=rC, rM=rM, dpi=dpi, q0=bool(q.is_zero()), uy0=bool(uy.is_zero()),
               v0=bool(vP.is_zero() and vu.is_zero()))
    if dpi == 0:
        rec['vin'] = rec['v0']
    else:
        ker, _ = mp.kernel_K(mat, K)
        proj = [[v[iP], v[iu]] for v in ker]
        rec['vin'] = bool(mp.in_span(proj, [vP, vu], K))
        # the direction(s) of pi(ker M): reduced basis
        Rr, piv = mp.rref_K(proj, K)
        rec['pi_piv'] = piv
        if want_kernel:
            rec['_ker'] = ker; rec['_cols'] = cols; rec['_v'] = (vP, vu); rec['_vals'] = vals
    return rec


def slice_test(M, h, g, s, tag=None, timeout=600, threads=4, verbose=False):
    p = M.p
    h, g, s = Fraction(h), Fraction(g), Fraction(s)
    t0 = time.time()
    B = M.build(h, g, s, verbose=False, extra_vars=['zz'])
    Rd = m40_red.reduce_even(B, verbose=verbose)
    gens = B['gens']
    inv = list(Rd['inv'])
    q = 2 * m40_red.compose(B['extras']['u2_200'], Rd['esub'])
    uy = 2 * m40_red.compose(B['extras']['u1_200'], Rd['esub'])
    tag = tag or ('sl_%s_%s_%s_p%d_%d' % (h, g, s, p, os.getpid())).replace('/', 'o').replace('-', 'm')
    path = os.path.join(RUNS, tag + '.ms')
    rec = dict(h=str(h), g=str(g), s=str(s), p=p, nev=len(Rd['ev']), ev=Rd['ev'], charts={})
    if modp(s, p) != 0:
        charts = [('i', inv, Rd['ev'])]
    else:
        charts = [('A', inv + [gens['zz'] * q - 1], Rd['ev'] + ['zz']),
                  ('B', inv + [q, gens['zz'] * uy - 1], Rd['ev'] + ['zz'])]
    ok = True
    for name, polys, vs in charts:
        st, orbits = mp.solve_points(polys, vs, p, path, timeout=timeout, threads=threads)
        ch = dict(status=st, npts=sum(o.deg * o.mult for o in orbits), orbits=[])
        for ob in orbits:
            if ob.coords is None:
                ch['orbits'].append(dict(deg=ob.deg, mult=ob.mult, note='multiple root of the eliminating polynomial: not evaluated'))
                ok = False
                continue
            r = orbit_record(M, B, Rd, ob, h, g, s)
            ch['orbits'].append(r)
            if r['vin'] and not (name == 'B'):
                ok = False
        if st not in ('ok', 'empty'):
            ok = False
        if name == 'B' and st != 'empty':
            ok = False
        rec['charts'][name] = ch
    rec['pass'] = ok
    rec['seconds'] = round(time.time() - t0, 1)
    return rec


def brief(rec):
    out = '(%s,%s,%s) p=%d: ' % (rec['h'], rec['g'], rec['s'], rec['p'])
    for name, ch in rec['charts'].items():
        orbs = ch['orbits']
        drops = [(o['deg'], o.get('rC'), o.get('rM'), o.get('dpi'), o.get('vin')) for o in orbs if o.get('dpi', 0) != 0 or 'note' in o]
        out += '%s: %s, %d pts in %d orbits%s; ' % (name, ch['status'], ch['npts'], len(orbs), (', NOT TRANSVERSALLY RIGID (deg, rC, rM, dpi, vin): %s' % drops) if drops else '')
    out += 'PASS' if rec['pass'] else 'FAIL'
    return out + ' (%.1fs)' % rec['seconds']


if __name__ == '__main__':
    p = int(sys.argv[1])
    M = Model(p, 9)
    args = sys.argv[2:]
    for k in range(0, len(args), 3):
        rec = slice_test(M, *args[k:k + 3])
        print(brief(rec), flush=True)
        with open(os.path.join(RUNS, 'slices.jsonl'), 'a') as fh:
            fh.write(json.dumps(rec) + '\n')
