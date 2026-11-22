"""M70 item 2: E_T on a line (or a plane) mod p, from the exact cores (EC9 and the composed odd core N).

Parameters (h, g, s) = P0 + t d (line) or P0 + t d + u e (plane). Unknowns: the EC9 core (e3_1, e3_2, e3_3, e4_2,
e4_4), the line/plane parameters, the kernel coordinates w of C' (variants below) and a Rabinowitsch variable z for
the guards (h g s on the line/plane, the chart pivot of the variant). Equations: EC9 (5) and E_T in the form of the
variant. v = (v_P, v_u) = (-2 e3_3, 2 e3_3 + g s) (exact in the Q-model). A solution is an E_T jet over the line
(exactly where rank C' = 4; a positive-dimensional answer flags rank C' < 4 or a missing guard).
Variants:
  ker   : N [w0..w3, v_P, v_u]^T = 0 (6 equations, 4 unknowns w);
  chart : row 18 (stage 8, o4_2 entry affine in e3_3) solved for w3 on the chart N[18][o4_2] != 0 (guard), the other
          5 rows times N[18][o4_2]: 5 equations in w0, w1, w2;
  hker  : H instead of E_T: N [w; a; 1] = 0 with a free (then (a, 1) must be parallel to v for E_T; report only).
Output: msolve status, time, memory, F4 log tail, the solutions' t (and u) values: F_p-rational ones and the
characteristic polynomial's factor degrees.
usage: et_line2.py p h0,g0,s0 dh,dg,ds [eh,eg,es] --variant ker|chart|hker [--timeout S] [--threads k] [--weights ...]
"""
import sys, os, time, pickle, json, argparse
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40')); sys.path.insert(0, ROOT)
from flint import nmod_mpoly_ctx, Ordering, fmpz_mod_poly_ctx, fmpz_mod_ctx
import m40_point as mp
from qslib import msolve

TMP = os.environ.get('M70_TMP', '/tmp')
CORE = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']
CORE_ROWS = [12, 16, 18, 21, 22, 27]


def load():
    E = pickle.load(open(os.path.join(TMP, 'evencore_q.pkl'), 'rb'))
    NC = pickle.load(open(os.path.join(TMP, 'Ncore_q.pkl'), 'rb'))
    return E, NC


def specialiser(names, p, ctx, P0, dirs, pvars):
    """returns f(dict poly in names) -> nmod_mpoly in ctx, with (h, g, s) = P0 + sum pvar * dir"""
    pidx = [names.index(n) for n in ('ph', 'pg', 'ps')]
    cidx = [names.index(n) for n in CORE]
    G = dict(zip(ctx.names(), ctx.gens()))
    one = ctx.from_dict({(0,) * len(ctx.names()): 1})
    lin = []
    for k in range(3):
        f = P0[k] % p * one
        for pv, dv in zip(pvars, dirs):
            if dv[k] % p:
                f = f + (dv[k] % p) * G[pv]
        lin.append(f)
    pw = [[one] for _ in range(3)]
    cpos = [list(ctx.names()).index(n) for n in CORE]
    nv = len(ctx.names())

    def power(k, e):
        while len(pw[k]) <= e:
            pw[k].append(pw[k][-1] * lin[k])
        return pw[k][e]

    def spec(d):
        # group by core monomial
        groups = {}
        for m, c in d.items():
            key = tuple(m[i] for i in cidx)
            groups.setdefault(key, []).append((tuple(m[i] for i in pidx), int(c) % p))
        out = ctx.from_dict({})
        for key, lst in groups.items():
            acc = ctx.from_dict({})
            for (a, b, cc), c in lst:
                if c:
                    acc = acc + c * power(0, a) * power(1, b) * power(2, cc)
            if acc.is_zero():
                continue
            ex = [0] * nv
            for pos, e in zip(cpos, key):
                ex[pos] = e
            out = out + acc * ctx.from_dict({tuple(ex): 1})
        return out
    return spec, lin


def solve_logged(polys, vs, p, path, timeout, threads, logpath):
    info = msolve.write_input(path, polys, p, variables=vs)
    run = msolve.run_msolve(info.path, info.path + '.sol', timeout=timeout, mode='solve', threads=threads, verbose=2,
                            log_path=logpath)
    res = dict(ok=run.answer.ok, reason=getattr(run.answer, 'reason', ''), seconds=round(run.seconds, 1), rss_kb=run.max_rss_kb, rc=run.returncode)
    if not run.answer.ok:
        return res, None
    P = mp.parse_param(open(info.path + '.sol').read())
    return res, P


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('p', type=int); ap.add_argument('P0'); ap.add_argument('d'); ap.add_argument('e', nargs='?')
    ap.add_argument('--variant', default='ker'); ap.add_argument('--timeout', type=int, default=600)
    ap.add_argument('--threads', type=int, default=1); ap.add_argument('--nosolve', action='store_true')
    ap.add_argument('--weights', default='', help='Kummer weights, e.g. e3_1=2,e3_3=1,w0=1')
    ap.add_argument('--write', default='', help='write the msolve input to this path and stop (for cluster runs)')
    ap.add_argument('--wsearch', type=int, default=0, help='search jet weights in 1..B (cover rule of M60)')
    a = ap.parse_args()
    p = a.p
    P0 = [int(x) for x in a.P0.split(',')]; d = [int(x) for x in a.d.split(',')]
    dirs = [d] + ([[int(x) for x in a.e.split(',')]] if a.e else [])
    pvars = ['t', 'u'][:len(dirs)]
    t0 = time.time()
    E, NC = load()
    names = E['names']
    W = ['w0', 'w1', 'w2', 'w3'] if a.variant != 'hker' else ['w0', 'w1', 'w2', 'w3', 'a']
    vs = ['z'] + W + ['e4_4', 'e4_2', 'e3_2', 'e3_1', 'e3_3'] + pvars[::-1]
    ctx = nmod_mpoly_ctx.get(tuple(vs), p, Ordering.degrevlex)
    G = dict(zip(vs, ctx.gens()))
    spec, lin = specialiser(names, p, ctx, P0, dirs, pvars)
    ec9 = [spec(f) for f in E['core']]
    N = [[spec(f) for f in r] for r in NC['N']]
    hh, gg, ss = lin
    vP = -2 * G['e3_3']; vu = 2 * G['e3_3'] + gg * ss
    guards = [x for x in (hh, gg, ss) if not x.is_constant()]
    assert all(not x.is_zero() for x in (hh, gg, ss)), 'the line lies in a guard plane h g s = 0'
    eqs = []
    if a.variant == 'ker':
        for r in N:
            eqs.append(r[0] * G['w0'] + r[1] * G['w1'] + r[2] * G['w2'] + r[3] * G['w3'] + vP * r[4] + vu * r[5])
    elif a.variant == 'chart':
        r18 = N[CORE_ROWS.index(18)]
        piv = r18[3]
        rest = r18[0] * G['w0'] + r18[1] * G['w1'] + r18[2] * G['w2'] + vP * r18[4] + vu * r18[5]
        for i, r in enumerate(N):
            if CORE_ROWS[i] == 18:
                continue
            eqs.append(piv * (r[0] * G['w0'] + r[1] * G['w1'] + r[2] * G['w2'] + vP * r[4] + vu * r[5]) - r[3] * rest)
        guards.append(piv)
    elif a.variant == 'hker':
        for r in N:
            eqs.append(r[0] * G['w0'] + r[1] * G['w1'] + r[2] * G['w2'] + r[3] * G['w3'] + G['a'] * r[4] + r[5])
    gprod = ctx.from_dict({(0,) * len(vs): 1})
    for x in guards:
        gprod = gprod * x
    polys = ec9 + eqs + [G['z'] * gprod - 1]
    used = [n for n in vs if any(f.degrees()[vs.index(n)] for f in polys)]
    if a.wsearch:
        import itertools, numpy as np
        jets = ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4']
        ji = [vs.index(n) for n in jets]
        best = []
        Es = [np.array([list(m) for m in f.monoms()], dtype=np.int64) for f in polys]
        wfix = {k: int(v) for k, v in (x.split('=') for x in a.weights.split(','))} if a.weights else {}
        for wt in itertools.product(range(1, a.wsearch + 1), repeat=5):
            W = np.ones(len(vs), dtype=np.int64)
            for n, x in wfix.items():
                W[vs.index(n)] = x
            for i, x in zip(ji, wt):
                W[i] = x
            mx, sm, cov = 0, 0, np.zeros(len(vs), bool)
            for Em in Es:
                wd = Em @ W
                top = wd.max(); mx = max(mx, top); sm += top
                cov |= (Em[wd == top] > 0).any(axis=0)
            ncov = sum(1 for n in used if not cov[vs.index(n)])
            best.append((ncov, mx, sm, wt, [n for n in used if not cov[vs.index(n)]]))
        best.sort(key=lambda x: x[:3])
        print('weight search (jets %s in 1..%d, fixed %s, others 1): %d cover every unknown; best (uncovered, maxdeg, sumdeg, w, uncovered names): %s' % (jets, a.wsearch, wfix, sum(1 for b in best if b[0] == 0), best[:6]))
        return
    if a.weights:
        wmap = {k: int(v) for k, v in (x.split('=') for x in a.weights.split(','))}
        imgs = [G[n] ** wmap.get(n, 1) for n in vs]
        polys = [f.compose(*imgs) for f in polys]
        print('Kummer substitution with weights %s (vdim multiplies by %d)' % (wmap, __import__('math').prod(wmap.values())), flush=True)
    print('%s variant %s, P0 %s, dirs %s: %d equations in %d unknowns %s; terms %s; degrees %s; guards: %d factors (%.1fs)' % (
        'line' if len(dirs) == 1 else 'plane', a.variant, P0, dirs, len(polys), len(used), used,
        [len(f) for f in polys], [int(f.total_degree()) for f in polys], len(guards), time.time() - t0), flush=True)
    if a.write:
        info = msolve.write_input(a.write, polys, p, variables=used)
        print('wrote %s (variables in this order: %s)' % (a.write, used), flush=True)
        return
    if a.nosolve:
        return
    tag = '%s_%s_%s_p%d_%d' % (a.variant, a.P0.replace(',', '_'), a.d.replace(',', '_'), p, os.getpid())
    path = os.path.join(TMP, 'etl_%s.ms' % tag)
    logp = os.path.join(TMP, 'etl_%s.log' % tag)
    res, P = solve_logged(polys, used, p, path, a.timeout, a.threads, logp)
    tail = open(logp, errors='replace').read()[-1500:] if os.path.exists(logp) else ''
    degs = [l for l in tail.splitlines() if 'deg' in l.lower()][-3:]
    print('msolve: %s; log tail F4 lines: %s' % (res, degs), flush=True)
    if P is None:
        print('log tail:', tail[-600:].replace('\n', ' | '))
        return
    if P['dim'] != 0:
        print('answer: %s' % ('empty' if P['dim'] == -1 else 'positive-dimensional'))
        return
    # solutions: orbits and the parameter values
    Rp = fmpz_mod_poly_ctx(fmpz_mod_ctx(p))
    w = Rp(P['w'])
    print('zero-dimensional: %d solutions (degree of the eliminating polynomial %d)' % (P['deg'], w.degree()))
    st, orbits = mp.solve_points(polys, used, p, path + '.again', timeout=a.timeout, threads=a.threads)
    for pv in pvars:
        tot = Rp([1]); rat = []
        for ob in orbits:
            if ob.coords is None:
                continue
            tot = tot * mp.charpoly_of(ob.coords[pv], ob.K, p)
            if ob.deg == 1:
                rat.append(int(str(ob.coords[pv])))
        sq = tot // tot.gcd(tot.derivative())
        print('  %s over the solutions: degree %d, squarefree %d, factor degrees %s; F_p-rational values %s' % (
            pv, tot.degree(), sq.degree(), sorted(f.degree() for f, e in sq.factor()[1]), sorted(set(rat))))
    print('total %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
