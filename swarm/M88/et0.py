"""M88 T2: ET0 (E_T on the guard plane h = 0, M70's exact h = 0 chart) on the plane or on a line of it, mod p,
DRL or weighted (Kummer substitution, K70), as msolve inputs written by qslib.msolve.write_input.
Last updated 2026-11-25 11:05 by M88 (Claude Opus 5.5)

The system is M70's (swarm/M70/h0_rigid.py, function composed_N0 and its 'ET0' / 'control' systems, reused here):
  even core at h = 0 (11 equations in the 10 jets e3_1 .. e6_5, (g, s) symbolic; M70 h0_chart.py, exact over Z),
  N0 [w; v] = 0 with the 12 x 11 odd core N0 composed with the h = 0 substitution (the free coordinate e7_5 enters),
  the 9 kernel coordinates w0..w8 and v = (-2 e3_3, 2 e3_3 + g s),
  guard z g s - 1.
ET0 inconsistent (with g s != 0) => no invariant stage-9 jet over h = 0 has v in Pi => (AX)(i) on h0 = 0 at stage 10
(M40 Theorem 2, dd5bb762; 841e645a). 'control' is the even core alone with the guard (consistent: the curve C0).
On a line (g, s) = (g0 + dg t, s0 + ds t) the parameters are replaced by t (guard z g(t) s(t) - 1).

usage: et0.py p {ET0|control} OUT.ms [--line g0,s0,dg,ds] [--wsub v=w,...] [--strip 0|1] [--wscale 0|1] [--order ORDER]
  --chart main2|main2A|main2B: main with the pivot factors (e3_3 - 1/24), (e3_3 - 1/32) divided out of every row;
              2A / 2B split main2 further on P0 (row 0's w0 coefficient is c s P0, P0 = g s + 4 s^2 + 4 e3_3 up to a
              constant): 2A (P0 != 0) eliminates w0 with row 0, guard times P0; 2B (P0 = 0) substitutes e3_3.
              main = main2A u main2B (as sets of solutions).
  --chart main|e24|e32: ET0 split by (24 e3_3 - 1)(32 e3_3 - 1): 'main' eliminates w3, w5, w6, w7, w8 (pivots
              c g^a s^b (24 e3_3 - 1) or (32 e3_3 - 1)), guard z g s (e3_3 - 1/24)(e3_3 - 1/32) - 1; 'e24', 'e32'
              substitute e3_3 = 1/24, 1/32. ET0 is empty iff all three are.
  --wscale 1  w_j -> w_j / s^a_j, s^a_j the monomial content of N0's column j (a = 1,1,0,2,2,3,3,4,4; s != 0)
  --strip 1   divide each equation by its monomial content in (g, s) (g s != 0), before a line restriction
  --order     comma-separated variable order (default: z, w0..w8, jets, e7_5, then s, g or t)
Needs $M70_TMP/h0_chart.pkl (swarm/M70/qmodel.py 15 4, then swarm/M70/h0_chart.py, with M70_TMP set).
"""
import sys, os, time, argparse
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M70')); sys.path.insert(0, ROOT)
from flint import nmod_mpoly_ctx, Ordering
from qslib import msolve
import h0_rigid


def build(p, system, line=None, strip=False, wscale=False, chart=''):
    """the system on the plane (g, s), optionally each equation divided by its (g, s)-monomial content (g s != 0), then
    restricted to the line (g, s) = (g0 + dg t, s0 + ds t) if one is given; the guard z g s - 1 is appended last"""
    H, names, ctx, Nc, allv = h0_rigid.composed_N0()
    J = sorted(set(H['core_vars']) | (set(allv) - {'ph', 'pg', 'ps'}))
    nc = len(Nc[0]) - 2
    W = ['w%d' % i for i in range(nc)]
    vs = ['z'] + W + J + ['s', 'g']
    R = nmod_mpoly_ctx.get(tuple(vs), p, Ordering.degrevlex)
    G = dict(zip(vs, R.gens()))
    pos = {n: vs.index(n) for n in vs}
    nm = {'pg': 'g', 'ps': 's'}
    qs = [G['e3_3'] - pow(24, -1, p), G['e3_3'] - pow(32, -1, p)]
    ih = names.index('ph')

    def red(f):
        d = {}
        for m, c in f.to_dict().items():
            if m[ih]:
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
    if wscale:
        # w_j = w_j' / s^a_j with s^a_j the monomial content of column j (a power of s; s != 0): divide the column
        for j in range(nc):
            a_j = min(m[pos['s']] for r in N if not r[j].is_zero() for m in r[j].monoms())
            if a_j:
                for r in N:
                    if not r[j].is_zero():
                        q, rem = divmod(r[j], G['s'] ** a_j)
                        assert rem.is_zero()
                        r[j] = q
    vP = -2 * G['e3_3']
    vu = 2 * G['e3_3'] + G['g'] * G['s']
    et0 = [sum((r[j] * G[W[j]] for j in range(nc)), R.from_dict({})) + vP * r[nc] + vu * r[nc + 1] for r in N]
    gfac = G['g'] * G['s']
    if chart in ('main', 'main2', 'main2A', 'main2B'):
        # eliminate w8, w7, w6, w5, w3 with rows 10, 8, 5, 3, 1, whose coefficients are c g^a s^b (24 e3_3 - 1) or
        # c g^a s^b (32 e3_3 - 1) (checked below); valid where g s (24 e3_3 - 1)(32 e3_3 - 1) != 0
        allowed = {str(G['g']), str(G['s']), str(24 * G['e3_3'] - 1), str(G['e3_3'] - pow(24, -1, p)),
                   str(G['e3_3'] - pow(32, -1, p))}
        rows = list(et0)
        live = list(range(len(rows)))
        for r, j in ((10, 8), (8, 7), (5, 6), (3, 5), (1, 3)):
            iw = pos[W[j]]
            c = rows[r].derivative(iw)
            fac = c.factor()[1]
            bad = [str(q) for q, _e in fac if str(q) not in allowed]
            assert not bad, ('pivot', r, W[j], bad)
            for k in live:
                if k == r:
                    continue
                d = rows[k].derivative(iw)
                if not d.is_zero():
                    rows[k] = strip_gs(c * rows[k] - d * rows[r], R, pos)
                    if chart != 'main':     # main2*: also divide out the pivot factors (non-zero in the chart)
                        rows[k] = strip_q(rows[k], qs)
                    assert rows[k].degrees()[iw] == 0
            live.remove(r)
        et0 = [rows[k] for k in live]
        gfac = gfac * qs[0] * qs[1]
        if chart in ('main2A', 'main2B'):
            # row 0 is untouched; its w0 coefficient is c s P0 with P0 = a e3_3 + b(g, s) (a a constant): split on P0
            c0 = rows[0].derivative(pos['w0'])
            P0 = [q for q, _e in c0.factor()[1] if str(q) not in (str(G['g']), str(G['s']))]
            assert len(P0) == 1 and P0[0].degrees()[pos['e3_3']] == 1 and P0[0].total_degree() <= 2, P0
            P0 = P0[0]
            if chart == 'main2A':
                iw = pos['w0']
                live0 = [k for k in live if k != 0]
                for k in live0:
                    d = rows[k].derivative(iw)
                    if not d.is_zero():
                        rows[k] = strip_q(strip_gs(c0 * rows[k] - d * rows[0], R, pos), qs + [P0])
                        assert rows[k].degrees()[iw] == 0
                et0 = [rows[k] for k in live0]
                gfac = gfac * P0
            else:
                a = P0.derivative(pos['e3_3'])
                assert a.total_degree() == 0
                img_b = [G[n] if n != 'e3_3' else R.from_dict({}) for n in vs]
                b = P0.compose(*img_b, ctx=R)
                sub_e33 = -b * pow(int(a.coeffs()[0]), -1, p)    # e3_3 on P0 = 0
                e33_img = sub_e33
    polys = core + (et0 if system == 'ET0' else [])
    if strip:
        polys = [strip_gs(f, R, pos) for f in polys]
    polys = [f for f in polys if not f.is_zero()] + [G['z'] * gfac - 1]
    if chart == 'main2B':
        img = [G[n] if n != 'e3_3' else e33_img for n in vs]
        polys = [f.compose(*img, ctx=R) for f in polys]
        polys = [strip_gs(f, R, pos) for f in polys[:-1] if not f.is_zero()] + [polys[-1]]
    if chart in ('e24', 'e32'):
        # the chart e3_3 = 1/24 or 1/32 (the complement of 'main' in g s != 0)
        c = pow(24 if chart == 'e24' else 32, -1, p)
        img = [G[n] if n != 'e3_3' else c * R.constant(1) for n in vs]
        polys = [f.compose(*img, ctx=R) for f in polys]
        polys = [f for f in polys if not f.is_zero()]
    if line is not None:
        g0, s0, dg, ds = line
        vl = [n for n in vs if n not in ('s', 'g')] + ['t']
        RL = nmod_mpoly_ctx.get(tuple(vl), p, Ordering.degrevlex)
        GL = dict(zip(vl, RL.gens()))
        img = [GL[n] for n in vs if n not in ('s', 'g')] + [(s0 % p) * RL.constant(1) + (ds % p) * GL['t'],
                                                            (g0 % p) * RL.constant(1) + (dg % p) * GL['t']]
        polys = [f.compose(*img, ctx=RL) for f in polys]
        R, vs = RL, vl
        pos = {n: vs.index(n) for n in vs}
    used = [n for n in vs if any(f.degrees()[pos[n]] for f in polys)]
    return R, vs, polys, used


def strip_q(f, qs):
    """divide f by every power of the given polynomials that divides it"""
    for q in qs:
        while not f.is_zero():
            a, b = divmod(f, q)
            if not b.is_zero():
                break
            f = a
    return f


def strip_gs(f, R, pos):
    e = None
    for m in f.monoms():
        mm = (m[pos['g']], m[pos['s']])
        e = mm if e is None else (min(e[0], mm[0]), min(e[1], mm[1]))
    if not e or e == (0, 0):
        return f
    G = dict(zip(R.names(), R.gens()))
    q, r = divmod(f, G['g'] ** e[0] * G['s'] ** e[1])
    assert r.is_zero()
    return q


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('p', type=int); ap.add_argument('system'); ap.add_argument('out')
    ap.add_argument('--line', default=''); ap.add_argument('--wsub', default='')
    ap.add_argument('--strip', type=int, default=0); ap.add_argument('--order', default='')
    ap.add_argument('--wscale', type=int, default=0); ap.add_argument('--chart', default='')
    a = ap.parse_args()
    t0 = time.time()
    line = tuple(int(x) for x in a.line.split(',')) if a.line else None
    R, vs, polys, used = build(a.p, a.system, line, bool(a.strip), bool(a.wscale), a.chart)
    G = dict(zip(vs, R.gens()))
    if a.wsub:
        img = list(R.gens())
        for item in a.wsub.split(','):
            v, w = item.split('=')
            img[vs.index(v)] = G[v] ** int(w)
        polys = [f.compose(*img, ctx=R) for f in polys]
    order = a.order.split(',') if a.order else used
    assert sorted(order) == sorted(used), (order, used)
    info = msolve.write_input(a.out, polys, a.p, variables=order)
    print('%s %s p=%d line=%s wsub=%s: %d equations in %d unknowns %s; degrees %s; terms %d; %.1f MB (%.1fs)' % (
        os.path.basename(a.out), a.system, a.p, a.line or 'plane', a.wsub or '-', len(polys), len(order), order,
        [int(f.total_degree()) for f in polys], sum(len(f) for f in polys), os.path.getsize(a.out) / 1e6,
        time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
