"""M97 prior-art check (the orchestrator's request, 26 Nov): at (AX0) stage-9 jets over given (h, s) mod p, record
q + 4hs and whether (1, -1) lies in Pi(y) = pi(ker M) (M40's linearised odd system, projected to (dP, du11)).
Reason (M96 REVIEW, "For the orchestrator"; fact 6cde18ab): at g = 0, v = (q + 4hs)(1, -1), so if M96's identity
S v = L F extends to g = 0, F1 = .. = F4 = 0 forces q + 4hs = 0 or (1, -1) in Pi(y).
Per point: M40's stage-9 model at (h, 0, s) with numeric parameters, constant-pivot reduction, guard kappa_6 != 0
(and e7_4 = 0 if e7_4 is not eliminated: a point of the fibre, as in M56's model), msolve; at each orbit
m40_slice.orbit_record (rank C, rank M, dim Pi, v in Pi), with free coordinates 0, and once more with the free
coordinates and e7_4 random (does Pi move along the fibre at g = 0?).  Exact mod p; CLAIM.
usage: swarm/sw run M97 swarm/M97/prior/z0_pi.py P h:s,h:s,...
Last updated 2026-11-26 by M97's prior-art check (Claude Opus 5.5)
"""
import sys, os, time, random
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
from m40_engine import Model, modp
import m40_red, m40_point as mp
import m40_slice

p = int(sys.argv[1])
PTS = [tuple(int(x) for x in t.split(':')) for t in sys.argv[2].split(',')]
M = Model(p, 9, verbose=False)
WORK = os.path.join(ROOT, 'swarm', 'M97', 'scratch', 'ms')
os.makedirs(WORK, exist_ok=True)
rnd = random.Random(7)
t0 = time.time()
for h, s in PTS:
    t1 = time.time()
    B = M.build(h, 0, s, verbose=False, extra_vars=['zz'])
    Rd = m40_red.reduce_even(B, verbose=False)
    G = B['gens']
    e3 = {n: m40_red.compose(G[n], Rd['esub']) for n in ('e3_0', 'e3_2', 'e3_3')}
    kap = -120 * (3 * e3['e3_0'] - e3['e3_2'] + 2 * (h - s) * e3['e3_3'] + h * h * (h - s))
    polys = list(Rd['inv']) + [G['zz'] * kap - 1]
    extra = []
    if 'e7_4' in Rd['ev']:
        polys.append(G['e7_4'])
        extra.append('e7_4 = 0')
    st, orbits = mp.solve_points(polys, Rd['ev'] + ['zz'], p, os.path.join(WORK, 'pi_%d.ms' % os.getpid()),
                                 timeout=300, threads=2)
    out = []
    for ob in orbits:
        if ob.coords is None:
            out.append('deg %d: multiple root' % ob.deg)
            continue
        r = m40_slice.orbit_record(M, B, Rd, ob, h, 0, s)
        K = ob.K
        vals = mp.full_point(B, Rd, ob.coords, K)
        q = K(2) * mp.eval_poly(B['extras']['u2_200'], B['names'], vals, K)
        v = q + K(modp(4 * h * s, p))
        # (1, -1) in Pi: v in Pi when q + 4hs != 0; test directly
        labels, cols, mat = mp.odd_matrix_at(B, M, vals, K)
        iP, iu = cols.index('Pp'), cols.index('q11')
        ker, _ = mp.kernel_K(mat, K)
        proj = [[w[iP], w[iu]] for w in ker]
        one = mp.in_span(proj, [K(1), K(-1)], K) if proj else False
        # the same at a random point of the free family (free coordinates random; e7_4 random if it was fixed)
        fv = {n: rnd.randrange(1, p) for n in Rd['free'] if n not in B.get('extra_vars', ())}
        vals2 = mp.full_point(B, Rd, ob.coords, K, free_vals=fv)
        if 'e7_4' in Rd['ev']:
            vals2 = None          # e7_4 is not free in this reduction: skip the second evaluation
        if vals2 is not None:
            _, _, mat2 = mp.odd_matrix_at(B, M, vals2, K)
            ker2, _ = mp.kernel_K(mat2, K)
            proj2 = [[w[iP], w[iu]] for w in ker2]
            one2 = mp.in_span(proj2, [K(1), K(-1)], K) if proj2 else False
            same = 'free family: dim Pi %d, (1,-1) in Pi %s' % (2 - (mp.rank_K(mat2, K) - r['rC']), one2)
        else:
            same = 'free family not varied'
        out.append('deg %d: q+4hs = %s; rank C %d, rank M %d, dim Pi %d, (1,-1) in Pi: %s; %s'
                   % (ob.deg, v if ob.deg == 1 else ('0' if v.is_zero() else '*'), r['rC'], r['rM'], r['dpi'], one,
                      same))
    print('(%d,%d) %s%s: %s (%.1fs)' % (h, s, st, (' [' + ', '.join(extra) + ']') if extra else '', '; '.join(out),
                                        time.time() - t1), flush=True)
print('done (%.1fs)' % (time.time() - t0))
