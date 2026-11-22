"""M70: transversal rigidity on the guard plane h = 0, as F4 systems mod p, from the exact h = 0 chart (h0_chart.py).

At h = 0 (g, s symbolic, g s != 0): the even core (11 equations in 10 unknowns) and the odd core N0 (12 x 11:
9 C' columns + Pp, q11) composed with the h = 0 even substitution (rows scaled by monomials). dim Pi = 2 - (rank N0 -
rank C0'), so Pi(y) != 0 iff N0 [w; a; b] = 0 has a solution with (a, b) != 0: chart A (a = 1, b free) and chart B
(a = 0, b = 1). If both systems are inconsistent (with g s z = 1), every invariant stage-9 jet over (0, g, s) with
g s != 0 is transversally rigid, and by M40 Theorem 2 with Corollary 2.1 (a) no invariant stage-10 jet exists there:
(AX)(i) on h0 = 0. Control (K64 type): the even core alone must be consistent (a curve C0 of (g, s) with jets).
System ET0: the even core and N0 [w; v] = 0 (E_T at h = 0; v = (-2 e3_3, 2 e3_3 + g s)): 24 equations in 23
unknowns (the free coordinate e7_5 enters N0 at h = 0); inconsistent means no invariant stage-9 jet over h = 0 with
g s != 0 has v in Pi, hence (Theorem 2) (AX)(i) on h0 = 0 at stage 10.
usage: h0_rigid.py p [--write DIR] [--solve chartA|chartB|control|ET0] [--timeout S] [--threads k]
"""
import sys, os, time, pickle, argparse
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M70')); sys.path.insert(0, ROOT)
from flint import fmpz_mpoly_ctx, nmod_mpoly_ctx, Ordering
from qslib import msolve
import evencore_q as EC

TMP = os.environ.get('M70_TMP', '/tmp')


def composed_N0():
    H = pickle.load(open(os.path.join(TMP, 'h0_chart.pkl'), 'rb'))
    names = H['names']
    ctx = fmpz_mpoly_ctx.get(tuple(names), Ordering.degrevlex)
    pidx = [names.index(n) for n in ('ph', 'pg', 'ps')]
    elim = [(v, ctx.from_dict(num), ctx.from_dict(cf)) for (v, num, cf) in H['elim']]
    N = [[ctx.from_dict(d) for d in r] for r in H['N']]
    Nc, dens = EC.compose_N(N, elim, ctx, pidx, verbose=False)
    allv = sorted(set(names[i] for r in Nc for f in r if not f.is_zero() for i, d in enumerate(f.degrees()) if d and i not in pidx))
    return H, names, ctx, Nc, allv


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('p', type=int); ap.add_argument('--write', default='')
    ap.add_argument('--solve', default=''); ap.add_argument('--timeout', type=int, default=600)
    ap.add_argument('--threads', type=int, default=1)
    a = ap.parse_args()
    p = a.p
    t0 = time.time()
    H, names, ctx, Nc, allv = composed_N0()
    print('N0 composed with the h = 0 substitution: variables %s; free coordinates in it: %s; entry terms %s (%.1fs)' % (
        allv, sorted(set(allv) & set(H['free'])) or 'none', [[len(f) for f in r] for r in Nc], time.time() - t0), flush=True)
    J = sorted(set(H['core_vars']) | (set(allv) - {'ph', 'pg', 'ps'}))
    nc = len(Nc[0]) - 2
    W = ['w%d' % i for i in range(nc)]
    vs = ['z'] + W + ['b'] + J + ['s', 'g']
    R = nmod_mpoly_ctx.get(tuple(vs), p, Ordering.degrevlex)
    G = dict(zip(vs, R.gens()))
    pos = {n: vs.index(n) for n in vs}
    nm = {'pg': 'g', 'ps': 's'}

    def red(f):
        d = {}
        for m, c in f.to_dict().items():
            if m[names.index('ph')]:
                continue
            key = [0] * len(vs)
            for i, e in enumerate(m):
                if e:
                    key[pos[nm.get(names[i], names[i])]] = e
            key = tuple(key)
            d[key] = (d.get(key, 0) + int(c)) % p
        return R.from_dict({k: v for k, v in d.items() if v})
    core = [red(ctx.from_dict(dd)) for dd in H['core']]
    N = [[red(f) for f in r] for r in Nc]
    guard = G['z'] * G['g'] * G['s'] - 1
    chartA = [sum((r[j] * G[W[j]] for j in range(nc)), R.from_dict({})) + r[nc] + G['b'] * r[nc + 1] for r in N]
    chartB = [sum((r[j] * G[W[j]] for j in range(nc)), R.from_dict({})) + r[nc + 1] for r in N]
    # E_T at h = 0: N0 [w; v] = 0, v = (-2 e3_3, 2 e3_3 + g s) (q = -2 e3_3 - 4hs at h = 0)
    vP = -2 * G['e3_3']; vu = 2 * G['e3_3'] + G['g'] * G['s']
    et0 = [sum((r[j] * G[W[j]] for j in range(nc)), R.from_dict({})) + vP * r[nc] + vu * r[nc + 1] for r in N]
    systems = {'control': core + [guard], 'chartA': core + chartA + [guard], 'chartB': core + chartB + [guard],
               'ET0': core + et0 + [guard]}
    for k, polys in systems.items():
        used = [n for n in vs if any(f.degrees()[pos[n]] for f in polys)]
        print('%s: %d equations in %d unknowns; terms %s; degrees %s' % (k, len(polys), len(used), [len(f) for f in polys],
              [int(f.total_degree()) for f in polys]), flush=True)
        if a.write:
            msolve.write_input(os.path.join(a.write, 'h0_%s_p%d.ms' % (k, p)), polys, p, variables=used)
        if a.solve == k:
            path = os.path.join(TMP, 'h0r_%s_%d.ms' % (k, os.getpid()))
            info = msolve.write_input(path, polys, p, variables=used)
            run = msolve.run_msolve(info.path, timeout=a.timeout, mode='g1', threads=a.threads, verbose=2,
                                    log_path=path + '.log')
            print('   msolve -g 1: ok %s, unit %s, %.1fs, %s kB, rc %s; answer head: %s' % (
                run.answer.ok, run.answer.is_unit() if run.answer.ok else None, run.seconds, run.max_rss_kb, run.returncode,
                (str(run.answer.leading_monomials()[:3]) if run.answer.ok else getattr(run.answer, 'reason', ''))), flush=True)


if __name__ == '__main__':
    main()
