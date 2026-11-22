"""M70 item 1 (d): the exact cores against M40's full odd matrix, against M16's full Jacobian (second engine) and
against CORE10 (through the dictionary nr2 = q/2 = -e3_3 - 2hs, ni2 = -e3_1), at slices mod p.
(q = 2 u2_200 = -2 e3_3 - 4hs exactly in the Q-model; M40's result.md writes -e3_3 - 2s, its value at h = 1.)

At a slice (h, g, s) mod p (p >= 11, so the cores reduce correctly; runs/cores_summary.txt):
 1. EC9 (evencore_q.py) specialised, solved by msolve with an extra variable t = nr2 + 7 ni2 (nr2 = -e3_3 - 2s,
    ni2 = -e3_1); the characteristic polynomial of t over the solutions (degree = number of jets).
    CORE10's stage-9 core (core[0..4], swarm/M46/m46lib.py, pinned sha256) the same way with t = nr2 + 7 ni2 in its
    variables: equal polynomials identify the jets of the two engines (M63's e5 test, here for EC9).
    (nr2 = -e3_3 - 2hs, ni2 = -e3_1.)
 2. At every Galois orbit of EC9: the composed odd core N (6 x 6, Ncore_q.pkl) gives rank C', rank N and "v in Pi";
    M40's full 28 x 32 matrix M at the same jet (M40's own slice reduction for the eliminated coordinates; the free
    coordinates at two random values) gives rank C, rank M, "v in Pi". Expected: rank C = 22 + rank C',
    rank M - rank C = rank N - rank C', same verdict.
 3. At every F_p-rational orbit: M16's full bilinear Jacobian (swarm/M40/t16_bruteforce.py's method: no kernel
    coordinates, all odd rows and odd unknowns of levels <= 9; level 9 solved affinely) gives dim Pi and "v in Pi".
usage: crosscheck.py p h,g,s [h,g,s ...]     (integers; temporary files in $M70_TMP)
"""
import sys, os, time, pickle, random
from fractions import Fraction
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40')); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M46')); sys.path.insert(0, ROOT)
import numpy as np
from flint import nmod_mpoly_ctx, Ordering, fmpz_mod_poly_ctx, fmpz_mod_ctx
from m40_engine import Model, modp, rref, _g21
import m40_red, m40_point as mp

TMP = os.environ.get('M70_TMP', '/tmp')
CORE = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']
E = pickle.load(open(os.path.join(TMP, 'evencore_q.pkl'), 'rb'))
NC = pickle.load(open(os.path.join(TMP, 'Ncore_q.pkl'), 'rb'))
names = E['names']; pidx = [names.index(n) for n in ('ph', 'pg', 'ps')]
cidx = [names.index(n) for n in CORE]


def spec(d, p, hgs, ctx):
    """a dict polynomial in names, specialised at (h, g, s) mod p, as an nmod_mpoly in ctx (variables CORE (+ t))"""
    out = {}
    nv = len(ctx.names())
    for m, c in d.items():
        v = int(c) % p
        for k, x in zip(pidx, hgs):
            if m[k]:
                v = v * pow(x, m[k], p) % p
        if v:
            key = tuple(m[i] for i in cidx) + (0,) * (nv - len(CORE))
            out[key] = (out.get(key, 0) + v) % p
    return ctx.from_dict({k: v for k, v in out.items() if v})


def charpoly_t(polys, vs, p, tag):
    st, orbits = mp.solve_points(polys, vs, p, os.path.join(TMP, 'cc_%s_%d.ms' % (tag, os.getpid())), threads=1)
    Rp = fmpz_mod_poly_ctx(fmpz_mod_ctx(p))
    tot = Rp([1])
    for ob in orbits:
        assert ob.coords is not None, 'multiple root'
        tot = tot * mp.charpoly_of(ob.coords['t'], ob.K, p)
    return st, orbits, tot


def main():
    p = int(sys.argv[1])
    M9 = Model(p, 9, verbose=False)
    rng = random.Random(11)
    for arg in sys.argv[2:]:
        t0 = time.time()
        h, g, s = [int(x) for x in arg.split(',')]
        hgs = [h % p, g % p, s % p]
        ctx = nmod_mpoly_ctx.get(tuple(CORE + ['t']), p, Ordering.degrevlex)
        G = dict(zip(CORE + ['t'], ctx.gens()))
        ec9 = [spec(f, p, hgs, ctx) for f in E['core']]
        T = (-G['e3_3'] - 2 * h * s) + 7 * (-G['e3_1'])
        st, orbits, cp_e = charpoly_t(ec9 + [G['t'] - T], CORE + ['t'], p, 'ec9')
        npts = sum(o.deg * o.mult for o in orbits)
        # CORE10 side
        import m46lib
        core = m46lib.load_core('stage10')
        X = m46lib.X
        c2 = nmod_mpoly_ctx.get(tuple(X + ['t']), p, Ordering.degrevlex)
        G2 = dict(zip(X + ['t'], c2.gens()))

        def at(f):
            d = {}
            for e, v in f.items():
                c = 0
                for a, cc in v.items():
                    c = (c + cc * pow(hgs[0], a[0], p) * pow(hgs[1], a[1], p) * pow(hgs[2], a[2], p)) % p
                if c:
                    d[tuple(e) + (0,)] = c
            return c2.from_dict(d)
        c10 = [at(f) for f in core[:5]]
        st2, orb2, cp_c = charpoly_t(c10 + [G2['t'] - (G2['nr2'] + 7 * G2['ni2'])], X + ['t'], p, 'c10')
        same = (cp_e == cp_c)
        print('(%d,%d,%d) p=%d: EC9 %s, %d jets in %d orbits; CORE10 stage 9 %s, %d jets; char. polynomial of nr2 + 7 ni2 '
              'equal (dictionary nr2 = -e3_3 - 2hs, ni2 = -e3_1): %s' % (h, g, s, p, st, npts, len(orbits), st2,
              sum(o.deg * o.mult for o in orb2), same), flush=True)
        # odd core N at the orbits, against M40's full M and M16's full Jacobian
        B = M9.build(Fraction(h), Fraction(g), Fraction(s), verbose=False)
        Rd = m40_red.reduce_even(B, verbose=False)
        own = sorted(Rd['ev']) != sorted(CORE)
        if own:
            print('   M40\'s slice reduction has other essential unknowns %s here: the full jet is built with EC9\'s own '
                  'substitution, and all 28 even conditions of the engine are checked at it' % Rd['ev'], flush=True)

        def fullpt(coords, K, fv):
            if not own:
                return mp.full_point(B, Rd, coords, K, free_vals=fv)
            vals = {n: coords[n] for n in CORE}
            for n in E['free']:
                vals[n] = K(fv.get(n, 0))
            for (v, num, cf) in reversed(E['elim']):
                tot = K(0)
                for m, c in num.items():
                    t = K(int(c) % p)
                    for i, e in enumerate(m):
                        if e:
                            t = t * (K(pow(hgs[pidx.index(i)], e, p)) if i in pidx else vals[names[i]] ** e)
                    tot = tot + t
                (m0, c0), = cf.items()
                den = K(int(c0) % p)
                for i, e in enumerate(m0):
                    if e:
                        den = den * K(pow(hgs[pidx.index(i)], e, p))
                vals[v] = tot * den.inverse()
            bad = [f for st_, mon_, f in B['inv'] if not mp.eval_poly(f, B['names'], vals, K).is_zero()]
            assert not bad, 'own substitution does not satisfy the even conditions'
            return vals
        if own:
            Rd = dict(Rd); Rd['free'] = list(E['free'])
        ctxN = nmod_mpoly_ctx.get(tuple(CORE + ['t']), p, Ordering.degrevlex)
        Nsp = [[spec(f, p, hgs, ctxN) for f in r] for r in NC['N']]
        nmN = list(ctxN.names())
        cols = M9.onames_all; iP, iu = cols.index('Pp'), cols.index('q11')
        stats, agree, m16 = [], 0, []
        for ob in orbits:
            K = ob.K
            Nv = [[mp.eval_poly(f, nmN, ob.coords, K) for f in r] for r in Nsp]
            rC6 = mp.rank_K([r[:4] for r in Nv], K); rN = mp.rank_K(Nv, K)
            q = K(-2) * ob.coords['e3_3'] - K(4 * h * s % p)
            vP = q + K(4 * h * s % p); vu = -q + K((g - 4 * h) * s % p)
            vinN = mp.rank_K([r[:4] + [vP * r[4] + vu * r[5]] for r in Nv], K) == rC6
            okM = True
            for trial in range(2):
                fv = {n: rng.randrange(p) for n in Rd['free']}
                vals = fullpt(ob.coords, K, fv)
                qM = K(2) * mp.eval_poly(B['extras']['u2_200'], B['names'], vals, K)
                _, _, mat = mp.odd_matrix_at(B, M9, vals, K)
                Cm = [[x for j, x in enumerate(r) if j not in (iP, iu)] for r in mat]
                rC, rM = mp.rank_K(Cm, K), mp.rank_K(mat, K)
                vinM = mp.rank_K([[x for j, x in enumerate(r) if j not in (iP, iu)] + [vP * r[iP] + vu * r[iu]] for r in mat], K) == rC
                okM &= (qM == q) and (rC == 22 + rC6) and (rM - rC == rN - rC6) and (vinM == vinN)
            agree += okM
            stats.append((ob.deg, rC6, rN, vinN))
            if ob.deg == 1:
                # second engine: M16's full Jacobian (t16_bruteforce's method), free coordinates at random values
                fv = {n: rng.randrange(p) for n in Rd['free']}
                vals = fullpt(ob.coords, K, fv)
                point = {n: int(str(vals[n])) for n in M9.enames}
                Xj = np.zeros(M9.nunk, dtype=np.int64)
                for i in range(M9.nunk):
                    if M9.lev[i] <= 8:
                        v = B['X0'][i].subs(point)
                        Xj[i] = 0 if v.is_zero() else int(v.leading_coefficient())
                S = M9.S
                res = S.residual(Xj) % p
                ok8 = not np.any(res[M9.rlev <= 8])
                J = S.jacobian(Xj)
                c9 = np.nonzero(M9.lev == 9)[0]; r9 = np.nonzero(M9.rlev == 9)[0]
                x9, _ = _g21.solve_affine(J[np.ix_(r9, c9)], (-res[r9]) % p, p)
                assert x9 is not None
                Xj[c9] = x9
                ok9 = not np.any(S.residual(Xj) % p)
                J = S.jacobian(Xj)
                orow = np.nonzero(M9.rowsgn == -1)[0]
                ocol = np.nonzero((M9.sgn == -1) & (M9.lev >= 3))[0]
                Joo = J[np.ix_(orow, ocol)] % p
                cP = (J[orow] @ M9.dP) % p; cu = (J[orow] @ M9.d11) % p
                r0 = len(rref(Joo, p)[1]); r2 = len(rref(np.column_stack([Joo, cP, cu]), p)[1])
                iq = [i for i, c in enumerate(S.cols) if c[0] == 'u' and c[1] == 3 and c[2] == 2 and tuple(M9.R.mons[c[3]]) == (2, 0, 0)][0]
                qv = 2 * int(Xj[iq]) % p
                vP1, vu1 = (qv + 4 * h * s) % p, (-qv + (g - 4 * h) * s) % p
                rv = len(rref(np.column_stack([Joo, (vP1 * cP + vu1 * cu) % p]), p)[1])
                dimPi16 = 2 - (r2 - r0); vin16 = (rv == r0)
                dimPiN = 2 - (rN - rC6)
                m16.append(dict(ok8=ok8, ok9=ok9, q_equal=(qv == int(str(q))), dimPi16=dimPi16, dimPiN=dimPiN,
                                vin16=vin16, vinN=vinN, agree=(ok8 and ok9 and qv == int(str(q)) and dimPi16 == dimPiN and vin16 == vinN)))
        print('   N vs M40 full M at %d of %d orbits (2 random free values each): agree %d; non-generic orbits '
              '(deg, rank C\', rank N, v in Pi): %s' % (len(orbits), len(orbits), agree,
              [x for x in stats if x[1] < 4 or x[2] < 6 or x[3]]), flush=True)
        if m16:
            print('   M16 full Jacobian at the %d F_p-rational jets: all agree with N: %s; details %s' % (
                len(m16), all(r['agree'] for r in m16), [(r['dimPiN'], r['dimPi16'], r['vinN'], r['vin16']) for r in m16]), flush=True)
        else:
            print('   no F_p-rational jet at this slice (M16 check not applicable)')
        print('   (%.1fs)' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
