"""X41 prior-art test (I3): the degeneracy set Sigma of J (jL.py) over one point (h0, g0), mod p.

Sigma(h0, g0) = {a : J(h0, g0, a) has a non-zero kernel vector}. Unknowns: the a_n that occur in J, and v (one per
column of J). Equations: J(a) v = 0 (one per raw condition) and a normalisation of v:
  mode all : r . v = 1 with random r            (Sigma: any kernel vector)
  mode s0  : v_s0 = 1                           (kernel vectors leaving s0 = 0: the directions that matter for (i))
  mode ii  : column s0 removed, r . v = 1       (the (ii)-part: kernel vectors with s0 = 0)
[1] means: J has full column rank at every a in the algebraic closure (mod p), over this (h0, g0).

usage: [SIG_SUF=_h0_g0] sigma.py L h0 g0 p mode [maxstage]       (h0, g0 rationals; writes prior/runs/sig_*.ms, runs msolve, prints)
"""
import sys, os, random, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)
from qslib import msolve
from jrank import load


def build(L, h0, g0, p, mode, maxstage=99, seed=1, suf=''):
    par, cols, rows = load(L, suf)
    avars = par[2:]
    rows = [r for r in rows if r[0] <= maxstage]
    cols = [c for c in cols if any(c in r for st, lab, r in rows)]
    if mode == 'ii':
        cols = [c for c in cols if c != 's0']
    # which a occur in the selected rows/cols
    used = set()
    for st, lab, r in rows:
        for v in cols:
            if v in r:
                for e, c in r[v]:
                    used |= set(i for i, k in enumerate(e[2:]) if k)
    av = [avars[i] for i in sorted(used)]
    names = av + ['v_' + c for c in cols]
    na = len(av)
    polys = []
    for st, lab, r in rows:
        d = {}
        for j, v in enumerate(cols):
            if v not in r:
                continue
            for e, c in r[v]:
                cc = c * Fraction(h0) ** e[0] * Fraction(g0) ** e[1]
                if cc == 0:
                    continue
                ex = [0] * len(names)
                for i, k in enumerate(e[2:]):
                    if k:
                        ex[av.index(avars[i])] = k
                ex[na + j] = 1
                ex = tuple(ex)
                d[ex] = d.get(ex, 0) + cc
        d = {k: x for k, x in d.items() if x != 0}
        if d:
            polys.append(d)
    rnd = random.Random(seed)
    if mode == 's0':
        ex = [0] * len(names); ex[na + cols.index('s0')] = 1
        polys.append({tuple(ex): Fraction(1), tuple([0] * len(names)): Fraction(-1)})
    else:
        d = {tuple([0] * len(names)): Fraction(-1)}
        for j in range(len(cols)):
            ex = [0] * len(names); ex[na + j] = 1
            d[tuple(ex)] = Fraction(rnd.randint(1, p - 1))
        polys.append(d)
    return names, polys, av, cols


if __name__ == '__main__':
    L, h0, g0, p, mode = int(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
    maxstage = int(sys.argv[6]) if len(sys.argv) > 6 else 99
    suf = os.environ.get('SIG_SUF', '')        # '_h0_g0' to read J_L<L>_h0_g0.json.gz (jL.py L h0 g0)
    names, polys, av, cols = build(L, Fraction(h0), Fraction(g0), p, mode, maxstage, suf=suf)
    tag = 'sig_L%d_st%d_%s_%s_%s_p%d' % (L, min(maxstage, L), mode, h0.replace('/', 'o').replace('-', 'm'),
                                         g0.replace('/', 'o').replace('-', 'm'), p)
    path = os.path.join(HERE, 'runs', tag + '.ms')
    info = msolve.write_input(path, polys, p, names)
    t0 = time.time()
    run = msolve.run_msolve(path, timeout=float(os.environ.get('SIG_TIMEOUT', '900')), mode='g2', threads=4)
    ans = run.answer
    if not ans.ok:
        res = 'NO ANSWER (%s)' % ans.reason
    elif ans.is_unit:
        res = '[1]'
    else:
        lm = ans.leading_monomials()
        res = 'not unit: %d basis elements, vdim %s' % (len(ans.basis), ans.vdim())
    print('%s: a=%s, %d cols, %d eqs; sha256 %s; %.1fs, maxrss %s kB: %s' % (
        tag, av, len(cols), len(polys), info.sha256[:12], run.seconds, run.max_rss_kb, res), flush=True)
    if os.path.exists(path + '.out') and ans.ok and not ans.is_unit:
        print('   basis head:', [str(b)[:200] for b in ans.basis[:6]])
