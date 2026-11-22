"""M70: census of the guard plane h = 0 mod p with the exact h = 0 chart (h0_chart.py, h0_rigid.py).

At every (g, s) in F_p^2 with g s != 0 (or a share of them: i0, i1): the h = 0 even core at the point (11 equations
in 10 unknowns; solutions only over the curve C0); at every Galois orbit of solutions: rank C0', rank N0 (N0 depends on
the free coordinate e7_5: three random values) and "v in Pi"; and, at F_p-rational jets, M40's full 28 x 32 matrix at
the jet built by the h = 0 substitution (the 28 even conditions of M40's engine checked at it) as a second evaluation.
usage: h0_census.py p OUT.jsonl [i0 i1]
"""
import sys, os, json, time, random
from fractions import Fraction
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40')); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M70')); sys.path.insert(0, ROOT)
from flint import nmod_mpoly_ctx, Ordering
from m40_engine import Model
import m40_point as mp
import h0_rigid as HR

TMP = os.environ.get('M70_TMP', '/tmp')


def main():
    p = int(sys.argv[1]); out = sys.argv[2]
    pts = [(g, s) for g in range(1, p) for s in range(1, p)]
    i0, i1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, len(pts))
    H, names, ctx, Nc, allv = HR.composed_N0()
    J = H['core_vars']
    vsN = J + ['e7_5']
    ig, is_ = names.index('pg'), names.index('ps')
    M9 = Model(p, 9, verbose=False)
    rng = random.Random(3)
    done = set()
    if os.path.exists(out):
        for l in open(out):
            r = json.loads(l); done.add((r['g'], r['s']))
    fo = open(out, 'a')
    for (g, s) in pts[i0:i1]:
        if (g, s) in done:
            continue
        t0 = time.time()
        R = nmod_mpoly_ctx.get(tuple(J), p, Ordering.degrevlex)
        RN = nmod_mpoly_ctx.get(tuple(vsN), p, Ordering.degrevlex)

        def spec(d, RR, vs):
            dd = {}
            for m, c in d.items():
                if m[names.index('ph')]:
                    continue
                v = int(c) * pow(g, m[ig], p) * pow(s, m[is_], p) % p
                if v:
                    key = tuple(m[names.index(n)] for n in vs)
                    dd[key] = (dd.get(key, 0) + v) % p
            return RR.from_dict({k: v for k, v in dd.items() if v})
        core = [spec(d, R, J) for d in H['core']]
        st, orbits = mp.solve_points(core, J, p, os.path.join(TMP, 'h0c_%d.ms' % os.getpid()), timeout=120, threads=1)
        rec = dict(p=p, g=g, s=s, status=st, npts=sum(o.deg * o.mult for o in orbits), orbits=[])
        if orbits:
            N0 = [[spec(f.to_dict(), RN, vsN) for f in r] for r in Nc]
            nc = len(N0[0]) - 2
            for ob in orbits:
                K = ob.K
                o = dict(deg=ob.deg)
                if ob.coords is None:
                    o['note'] = 'multiple root'; rec['orbits'].append(o); continue
                res = []
                for trial in range(3):
                    c = dict(ob.coords); c['e7_5'] = K(rng.randrange(p))
                    Nv = [[mp.eval_poly(f, vsN, c, K) for f in r] for r in N0]
                    rC = mp.rank_K([r[:nc] for r in Nv], K); rN = mp.rank_K(Nv, K)
                    vP = K(-2) * c['e3_3']; vu = K(2) * c['e3_3'] + K(g * s % p)
                    vin = mp.rank_K([r[:nc] + [vP * r[nc] + vu * r[nc + 1]] for r in Nv], K) == rC
                    res.append((rC, rN, 2 - (rN - rC), vin))
                o['trials'] = res
                if ob.deg == 1:
                    B = M9.build(Fraction(0), Fraction(g), Fraction(s), verbose=False)
                    vals = {n: ob.coords[n] for n in J}
                    for n in H['free']:
                        vals[n] = K(rng.randrange(p))
                    for (v, num, cf) in reversed(H['elim']):
                        tot = K(0)
                        for m, cc in num.items():
                            tt = K(int(cc) % p)
                            for i, e in enumerate(m):
                                if e:
                                    if i == ig:
                                        tt = tt * K(pow(g, e, p))
                                    elif i == is_:
                                        tt = tt * K(pow(s, e, p))
                                    elif names[i] == 'ph':
                                        tt = K(0)
                                    else:
                                        tt = tt * vals[names[i]] ** e
                            tot = tot + tt
                        (m0, c0), = cf.items()
                        vals[v] = tot * (K(int(c0) % p) * K(pow(g, m0[ig], p)) * K(pow(s, m0[is_], p))).inverse()
                    o['engine_even_ok'] = all(mp.eval_poly(f, B['names'], vals, K).is_zero() for st_, mon_, f in B['inv'])
                    _, _, mat = mp.odd_matrix_at(B, M9, vals, K)
                    cols = M9.onames_all; iP, iu = cols.index('Pp'), cols.index('q11')
                    Cm = [[x for j, x in enumerate(r) if j not in (iP, iu)] for r in mat]
                    rCf, rMf = mp.rank_K(Cm, K), mp.rank_K(mat, K)
                    vP = K(-2) * vals['e3_3']; vu = K(2) * vals['e3_3'] + K(g * s % p)
                    vinM = mp.rank_K([[x for j, x in enumerate(r) if j not in (iP, iu)] + [vP * r[iP] + vu * r[iu]] for r in mat], K) == rCf
                    # the same e7_5 value in N0 for the comparison
                    c = dict(ob.coords); c['e7_5'] = vals['e7_5']
                    Nv = [[mp.eval_poly(f, vsN, c, K) for f in r] for r in N0]
                    rC = mp.rank_K([r[:nc] for r in Nv], K); rN = mp.rank_K(Nv, K)
                    o['full'] = dict(rankC=rCf, rankM=rMf, dimPi=2 - (rMf - rCf), v_in_Pi=vinM,
                                     agrees_with_N0=(rCf == 16 + rC and rMf - rCf == rN - rC))
                rec['orbits'].append(o)
        rec['sec'] = round(time.time() - t0, 2)
        fo.write(json.dumps(rec) + '\n'); fo.flush()
        if orbits:
            print(json.dumps(rec), flush=True)


if __name__ == '__main__':
    main()
