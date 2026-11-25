"""M88: weight search for weighted F4 (K70) on ET0 or the control, plane or line: integer weights on the unknowns
(the parameters g, s or t weight 1), such that every unknown occurs in some weighted top form (M60's criterion),
with a small maximal weighted degree (then a small sum of the top degrees).
Last updated 2026-11-25 09:20 by M88 (Claude Opus 5.5)

usage: wsearch88.py p {ET0|control} [--line g0,s0,dg,ds] [--chart main|e24|e32] [--wscale 1] [--B 8] [--iters 20000] [--seed 1] [--eval v=w,...]
  --eval: only evaluate the given vector (others weight 1)
Search: hill climbing from the all-ones vector and from random starts, one coordinate +-1 per step, objective
(number of uncovered unknowns, max weighted degree, sum of top degrees), lexicographic. Heuristic only: the runs
decide (K70: measure x1 against x2).
"""
import sys, os, argparse, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import et0


def load(p, system, line, chart='', wscale=False):
    R, vs, polys, used = et0.build(p, system, line, False, wscale, chart)
    ix = [vs.index(n) for n in used]
    E = [np.array([[m[i] for i in ix] for m in f.monoms()], dtype=np.int64) for f in polys]
    return used, E


def evaluate(w, E, unk):
    maxd, sumd = 0, 0
    cover = np.zeros(len(w), bool)
    for A in E:
        d = A @ w
        top = d.max()
        maxd = max(maxd, int(top)); sumd += int(top)
        cover |= (A[d == top] > 0).any(axis=0)
    unc = int((~cover[unk]).sum())
    return (unc, maxd, sumd), cover


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('p', type=int); ap.add_argument('system'); ap.add_argument('--line', default='')
    ap.add_argument('--B', type=int, default=8); ap.add_argument('--iters', type=int, default=20000)
    ap.add_argument('--seed', type=int, default=1); ap.add_argument('--eval', default='')
    ap.add_argument('--restarts', type=int, default=8); ap.add_argument('--chart', default='')
    ap.add_argument('--wscale', type=int, default=0)
    a = ap.parse_args()
    line = tuple(int(x) for x in a.line.split(',')) if a.line else None
    names, E = load(a.p, a.system, line, a.chart, bool(a.wscale))
    par = [i for i, n in enumerate(names) if n in ('g', 's', 't')]
    unk = [i for i, n in enumerate(names) if i not in par]
    w1 = np.ones(len(names), dtype=np.int64)
    obj1, cov1 = evaluate(w1, E, unk)
    print('variables %s' % names)
    print('standard: %s uncovered %s' % (obj1, [names[i] for i in unk if not cov1[i]]))
    if a.eval:
        w = w1.copy()
        for item in a.eval.split(','):
            v, x = item.split('='); w[names.index(v)] = int(x)
        o, c = evaluate(w, E, unk)
        print('eval %s: %s uncovered %s' % (a.eval, o, [names[i] for i in unk if not c[i]]))
        return
    rnd = random.Random(a.seed)
    best_all = []
    for r in range(a.restarts):
        w = w1.copy() if r == 0 else np.array([1 if i in par else rnd.randint(1, a.B) for i in range(len(names))])
        o, _ = evaluate(w, E, unk)
        for it in range(a.iters // a.restarts):
            i = rnd.choice(unk)
            w2 = w.copy(); w2[i] = min(a.B, max(1, w2[i] + rnd.choice((-1, 1))))
            o2, _ = evaluate(w2, E, unk)
            if o2 <= o:
                w, o = w2, o2
        best_all.append((o, tuple(int(x) for x in w)))
        print('restart %d: %s %s' % (r, o, ','.join('%s=%d' % (names[i], w[i]) for i in unk if w[i] != 1) or 'all ones'),
              flush=True)
    best_all.sort()
    o, w = best_all[0]
    print('BEST %s wsub %s' % (o, ','.join('%s=%d' % (names[i], w[i]) for i in unk if w[i] != 1)))


if __name__ == '__main__':
    main()
