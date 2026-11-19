"""M52: second-engine checks at points (K40, K57): M35's pcross via qslib.engines.axis (independent exporter and
elimination) against this lane's core (M31's qexp + core.py), at points (h0, g0) mod p.

Last updated 2026-11-19 10:24 by M52 (Claude Opus 5.5)
usage: swarm/sw run M52 swarm/M52/engine.py --pts "3,5;1234,40000" [--p 65521]
Per point:
  stage 9 : the minimal polynomial of w = 3 a2 + 5 a3 + 7 nr2 + 11 nr3 on the stage-9 variety with nr2 h0 g0 (8h0 + g0)
            inverted, from both engines (msolve RUR with w the last variable, -P 1); equal polynomials = the same
            fibre (with multiplicities) in the common coordinates a2, a3, nr2, nr3.  The fibre degree (338) is printed.
  stage 10: the independent engine's nr2 target (Rabinowitsch) is [1]?  (This lane's charts at the same point:
            ptest.py.)
Evidence: mod p at points (CLAIM).
"""
import argparse, os, re, subprocess, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from flint import nmod_mpoly_ctx, Ordering
from qslib import msolve
from qslib.engines import axis

ap = argparse.ArgumentParser()
ap.add_argument('--pts', required=True)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--skip10', type=int, default=0)
ap.add_argument('--s1coef', type=int, default=0)   # add s1coef * s1 to the linear form (pcross: s1 = num/pivot, eliminated)
A = ap.parse_args()
p = A.p
WORK = os.path.join(ROOT, 'swarm', 'M52', 'work')
core = json.load(open(os.path.join(WORK, 'core_iia_L10_nr2_top_allow.json')))
cnames = core['names']
W = {'a2': 3, 'a3': 5, 'nr2': 7, 'nr3': 11}


def minpoly(polys, names, ctx, wmap, tag):
    """polys over ctx (names), plus w - sum c*x; RUR with w last; returns the coefficient list of the eliminant."""
    names2 = list(names) + ['w']
    ctx2 = nmod_mpoly_ctx.get(names2, p, Ordering.degrevlex)
    g2 = ctx2.gens()
    emb = lambda f: ctx2.from_dict({tuple(m) + (0,): int(c) for m, c in f.to_dict().items()})
    lin = g2[-1]
    for v, c in wmap.items():
        lin = lin - c * g2[names2.index(v)]
    F = [emb(f) for f in polys] + [lin]
    used = [n for i, n in enumerate(names2) if any(f.degrees()[i] for f in F)]
    used = [n for n in used if n != 'w'] + ['w']
    path = os.path.join(WORK, 'eng_%s_%d.ms' % (tag, os.getpid()))
    msolve.write_input(path, F, p, used)
    r = subprocess.run(['msolve', '-f', path, '-o', path + '.out', '-P', '1', '-t', '2'], capture_output=True,
                       text=True, timeout=900, env=dict(os.environ, OMP_NUM_THREADS='2'))
    txt = open(path + '.out').read() if os.path.exists(path + '.out') else ''
    for x in (path, path + '.out'):
        if os.path.exists(x):
            os.remove(x)
    m = re.search(r'\[1,\s*\[\[(\d+),\s*\[([^\]]*)\]', txt)
    lf = re.search(r"\],\s*\n?\[([-\d,\s]+)\],\s*\n?\[1,", txt)
    if not m:
        return None, txt[:300]
    coeffs = [int(x) for x in m.group(2).split(',')]
    return coeffs, (lf.group(1).replace('\n', '').replace(' ', '') if lf else '?')


for pt in A.pts.split(';'):
    h, g = (int(x) % p for x in pt.split(','))
    out = {'pt': [h, g]}
    # this lane: core stage-9 polys at the point, inverse zt * nr2 * h0 g0 (8h0+g0)
    ctx = nmod_mpoly_ctx.get(cnames + ['zt'], p, Ordering.degrevlex)
    gens = ctx.gens()
    ih, ig = cnames.index('h0'), cnames.index('g0')

    def conv(terms):
        dd = {}
        for mm, c in terms:
            num, _, den = c.partition('/')
            mm = list(mm) + [0]
            dd[tuple(mm)] = int(num) * pow(int(den) if den else 1, -1, p) % p
        return ctx.from_dict(dd)
    F = [conv(t).subs({ih: h, ig: g}) for t in core['stage9']['polys']]
    guard = (h * g * (8 * h + g)) % p
    F.append(gens[-1] * gens[cnames.index('nr2')] * guard - 1)
    ren = {'a2': 'a2v', 'a3': 'a3v', 'nr2': 'nr2', 'nr3': 'nr3'}
    wc = {ren[k]: v for k, v in W.items()}
    if A.s1coef:
        wc['s1v'] = A.s1coef
    c1, info1 = minpoly([f for f in F if not f.is_zero()], cnames + ['zt'], ctx, wc, 'core')
    # independent engine, stage 9
    S9 = axis.axis_system(L=9, par=dict(h0=h, g0=g), p=p, vac=True, mode='iia')
    n9 = list(S9.names) + ['zt']
    ctx9 = nmod_mpoly_ctx.get(n9, p, Ordering.degrevlex)
    emb9 = lambda f: ctx9.from_dict({tuple(m) + (0,): int(c) for m, c in f.to_dict().items()})
    G = [emb9(f) for f in S9.polys] + [ctx9.gens()[-1] * ctx9.gens()[n9.index('nr2')] * guard - 1]
    if A.s1coef:
        rec = [e for e in S9.eliminated if e[0] == 's1']
        assert rec, 's1 not eliminated by pcross'
        _, num, piv = rec[0]
        pv = int(piv.leading_coefficient()) if hasattr(piv, 'leading_coefficient') else int(piv)
        assert piv.is_constant() if hasattr(piv, 'is_constant') else True
        # s1 = num / piv: add s1 as a variable defined by piv*s1 - num = 0 (num over the engine's names)
        n9 = n9 + ['s1x']
        ctx9b = nmod_mpoly_ctx.get(n9, p, Ordering.degrevlex)
        embb = lambda f: ctx9b.from_dict({tuple(m) + (0,): int(c) for m, c in f.to_dict().items()})
        G = [embb(f) for f in G] + [pv * ctx9b.gens()[-1] - ctx9b.from_dict({tuple(m) + (0, 0): int(c) for m, c in num.to_dict().items()})]
        ctx9 = ctx9b
        W2 = dict(W); W2['s1x'] = A.s1coef
    else:
        W2 = W
    c2, info2 = minpoly(G, n9, ctx9, W2, 'axis')
    out['stage9'] = dict(core_deg=len(c1) - 1 if c1 else None, axis_deg=len(c2) - 1 if c2 else None,
                         equal=(c1 == c2) if (c1 and c2) else None, linform_core=info1, linform_axis=info2)
    if not A.skip10:
        S10 = axis.axis_system(L=10, par=dict(h0=h, g0=g), p=p, vac=True, mode='iia')
        files = axis.write_axis_inputs(S10, WORK, tag='eng10_%d' % os.getpid())
        f10 = files['nr2'].path
        r = msolve.run_msolve(f10, timeout=600, mode='g2', threads=2)
        out['stage10_axis_nr2'] = 'unit' if (r.answer.ok and r.answer.is_unit) else (
            'NON-UNIT' if r.answer.ok else 'no answer: ' + r.answer.reason[:60])
        for w in files.values():
            for x in (w.path, w.path + '.out'):
                if os.path.exists(x):
                    os.remove(x)
    print('ENGINE', json.dumps(out), flush=True)
