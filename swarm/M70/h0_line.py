"""M70: the guard plane h = 0 on lines of the (g, s)-plane, mod p, from the exact h = 0 chart (h0_chart.py).

On the line (g, s) = (g0, s0) + t (dg, ds) at h = 0: the h = 0 even core (11 equations in 10 unknowns, exact) plus the
line is a square system in (jets, t) (guard g s via z); its solutions are the invariant stage-9 jets over the points of
the line where they exist (the curve C0 of the (g, s)-plane meets the line there). At every solution (Galois orbit):
rank C0' (12 x 9), rank N0 (12 x 11), dim Pi = 2 - (rank N0 - rank C0'), and "v in Pi" with v = (-2 e3_3, 2 e3_3 + g s).
Cross-check at every orbit: M40's full 28 x 32 odd matrix at the full jet (built by the h = 0 substitution; the 28
even conditions of M40's engine checked at it; free coordinates random): rank C, rank M, v in Pi.
usage: h0_line.py p g0,s0 dg,ds [timeout]
"""
import sys, os, time, pickle, random
from fractions import Fraction
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40')); sys.path.insert(0, ROOT)
from flint import nmod_mpoly_ctx, Ordering, fmpz_mod_poly_ctx, fmpz_mod_ctx
from m40_engine import Model
import m40_point as mp

TMP = os.environ.get('M70_TMP', '/tmp')


def main():
    p = int(sys.argv[1]); g0, s0 = [int(x) for x in sys.argv[2].split(',')]; dg, ds = [int(x) for x in sys.argv[3].split(',')]
    tmo = int(sys.argv[4]) if len(sys.argv) > 4 else 600
    t0 = time.time()
    H = pickle.load(open(os.path.join(TMP, 'h0_chart.pkl'), 'rb'))
    names = H['names']
    J = H['core_vars']
    ig, is_ = names.index('pg'), names.index('ps')
    vs = ['z'] + J + ['t']
    ctx = nmod_mpoly_ctx.get(tuple(vs), p, Ordering.degrevlex)
    G = dict(zip(vs, ctx.gens()))
    one = ctx.from_dict({(0,) * len(vs): 1})
    gl = g0 % p * one + (dg % p) * G['t']; sl = s0 % p * one + (ds % p) * G['t']
    pw = {}

    def pwr(k, e):
        if (k, e) not in pw:
            pw[(k, e)] = (gl if k == 'g' else sl) ** e
        return pw[(k, e)]

    def spec(d):
        out = ctx.from_dict({})
        groups = {}
        for m, c in d.items():
            key = tuple(m[names.index(n)] for n in J)
            groups.setdefault(key, []).append((m[ig], m[is_], int(c) % p))
        for key, lst in groups.items():
            acc = ctx.from_dict({})
            for a, b, c in lst:
                if c:
                    acc = acc + c * pwr('g', a) * pwr('s', b)
            mon = one
            for n, e in zip(J, key):
                if e:
                    mon = mon * G[n] ** e
            out = out + acc * mon
        return out
    core = [spec(d) for d in H['core']]
    N0 = [[spec(d) for d in r] for r in H['N']]
    gprod = gl * sl
    polys = core + [G['z'] * gprod - 1]
    used = [n for n in vs if any(f.degrees()[vs.index(n)] for f in polys)]
    print('h = 0, line (g, s) = (%d, %d) + t (%d, %d) mod %d: %d equations in %d unknowns; terms %s' % (
        g0, s0, dg, ds, p, len(polys), len(used), [len(f) for f in polys]), flush=True)
    st, orbits = mp.solve_points(polys, used, p, os.path.join(TMP, 'h0l_%d.ms' % os.getpid()), timeout=tmo, threads=1)
    npts = sum(o.deg * o.mult for o in orbits)
    print('   solve: %s; %d jets in %d orbits (degrees %s) (%.1fs)' % (st, npts, len(orbits), sorted(o.deg for o in orbits), time.time() - t0), flush=True)
    if st != 'ok':
        return
    # cross-check engine
    M9 = Model(p, 9, verbose=False)
    rng = random.Random(5)
    res = []
    nmN = list(ctx.names())
    for ob in orbits:
        K = ob.K
        if ob.coords is None:
            res.append((ob.deg, 'multiple root')); continue
        Nv = [[mp.eval_poly(f, nmN, ob.coords, K) for f in r] for r in N0]
        nc = len(Nv[0]) - 2
        rC = mp.rank_K([r[:nc] for r in Nv], K); rN = mp.rank_K(Nv, K)
        tv = ob.coords['t']
        gv = K(g0 % p) + K(dg % p) * tv; sv = K(s0 % p) + K(ds % p) * tv
        vP = K(-2) * ob.coords['e3_3']; vu = K(2) * ob.coords['e3_3'] + gv * sv
        vin = mp.rank_K([r[:nc] + [vP * r[nc] + vu * r[nc + 1]] for r in Nv], K) == rC
        rec = dict(deg=ob.deg, rankC0=rC, rankN0=rN, dimPi=2 - (rN - rC), v_in_Pi=vin)
        if ob.deg == 1:
            # full jet by the h = 0 substitution, M40's engine at the slice (0, g, s)
            gi, si = int(str(gv)), int(str(sv))
            B = M9.build(Fraction(0), Fraction(gi), Fraction(si), verbose=False)
            vals = {n: ob.coords[n] for n in J}
            for n in H['free']:
                vals[n] = K(rng.randrange(p))
            for (v, num, cf) in reversed(H['elim']):
                tot = K(0)
                for m, c in num.items():
                    tt = K(int(c) % p)
                    for i, e in enumerate(m):
                        if e:
                            if i == ig:
                                tt = tt * K(pow(gi, e, p))
                            elif i == is_:
                                tt = tt * K(pow(si, e, p))
                            elif names[i] == 'ph':
                                tt = K(0)
                            else:
                                tt = tt * vals[names[i]] ** e
                    tot = tot + tt
                (m0, c0), = cf.items()
                den = K(int(c0) % p) * K(pow(gi, m0[ig], p)) * K(pow(si, m0[is_], p))
                vals[v] = tot * den.inverse()
            ok_even = all(mp.eval_poly(f, B['names'], vals, K).is_zero() for st_, mon_, f in B['inv'])
            _, _, mat = mp.odd_matrix_at(B, M9, vals, K)
            cols = M9.onames_all; iP, iu = cols.index('Pp'), cols.index('q11')
            Cm = [[x for j, x in enumerate(r) if j not in (iP, iu)] for r in mat]
            rCf, rMf = mp.rank_K(Cm, K), mp.rank_K(mat, K)
            qM = K(2) * mp.eval_poly(B['extras']['u2_200'], B['names'], vals, K)
            vinM = mp.rank_K([[x for j, x in enumerate(r) if j not in (iP, iu)] + [vP * r[iP] + vu * r[iu]] for r in mat], K) == rCf
            rec.update(engine_even_ok=ok_even, rankC_full=rCf, rankM_full=rMf, dimPi_full=2 - (rMf - rCf),
                       v_in_Pi_full=vinM, q_ok=(qM == -vP), g=gi, s=si)
        res.append(rec)
    for r in res:
        print('   ', r)
    print('   rigid at every orbit (dim Pi = 0): %s (%.1fs)' % (all(isinstance(r, dict) and r['dimPi'] == 0 for r in res), time.time() - t0))


if __name__ == '__main__':
    main()
