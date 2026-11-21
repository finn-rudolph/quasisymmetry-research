"""M64 prior-art check, first test, part 2: the per-stage blocks of M31's raw (AX)(i) export in the line unknowns.

For each stage w = 5..10, the unknowns that first appear at stage w are TOP_w = (a_(w-3), ni_(w-3), nr_(w-3), s_(w-4)),
and CORE10 pivots a_(w-3), ni_(w-3), nr_(w-3) and s_(w-5) there. This prints, for every raw stage-w row, the
coefficient of each of a_(w-3), ni_(w-3), nr_(w-3), s_(w-4), s_(w-5) (factorised when parameter-only, else the jet
unknowns it involves), sorted by the row's middle index j of T[i,j,k] / D[i,j,k]; then the linear relation of the
s_(w-4) column to the a, ni columns (the candidate for M63's invisible direction F8 = (2h+s) G - s SH).
usage (repository root): swarm/sw run M64 swarm/M64/prior/stageblocks.py
Written 2026-11-21 by the brief writer of M64 (Claude Opus 5.5).
"""
import sys, os, time, re
sys.path.insert(0, os.path.join('swarm', 'M31'))
import qexp

t0 = time.time()
E = qexp.QEng(10, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, 11):
    E.solve_stage(w)
names, ix = E.names, E.ix
PARS = ('h0', 'g0', 's0')
print('export built (%.1fs)' % (time.time() - t0), flush=True)


def used(f):
    return {names[i] for i, d in enumerate(f.degrees()) if d}


def fac(c):
    co, fs = c.factor()
    return ' * '.join([str(co)] + ['(%s)^%d' % (str(b), e) if e > 1 else '(%s)' % str(b) for b, e in fs])


def entry(f, v):
    if v not in ix:
        return None
    iv = ix[v]
    d = f.degrees()[iv]
    if d == 0:
        return None
    cf = f.derivative(iv)
    if d == 1 and used(cf) <= set(PARS):
        return ('P', cf)
    return ('J', d, sorted(used(cf) - set(PARS)))


def show(e):
    if e is None:
        return '.'
    if e[0] == 'P':
        return fac(e[1])
    return 'deg %d, jet-dependent %s' % (e[1], e[2])


def jidx(lab):
    m = re.match(r'([TD])\[(\d+),(\d+),(\d+)\]', lab)
    return int(m.group(3)), lab


for w in range(5, 11):
    n = w - 3
    cols = ['a%dv' % n, 'ni%d' % n, 'nr%d' % n, 's%dv' % (w - 4), 's%dv' % (w - 5)]
    rows = sorted([(lab, f) for st, lab, f in E.conditions if st == w], key=lambda r: jidx(r[0]))
    print('\n=== stage %d: columns %s; %d raw rows ===' % (w, cols, len(rows)))
    for lab, f in rows:
        ents = [entry(f, v) for v in cols]
        if all(e is None for e in ents):
            print('   %-9s (none of the columns)  terms %d, unknowns %s' % (lab, len(f), sorted(used(f) - set(PARS))))
            continue
        print('   %-9s' % lab)
        for v, e in zip(cols, ents):
            if e is not None:
                print('        %-5s %s' % (v, show(e)[:150]))
    # relation of the s_(w-4) column to the a, ni columns on the rows where all three are parameter-only
    sv, av, iv_ = 's%dv' % (w - 4), 'a%dv' % n, 'ni%d' % n
    trip = []
    for lab, f in rows:
        es, ea, ei = entry(f, sv), entry(f, av), entry(f, iv_)
        if es is None and ea is None and ei is None:
            continue
        trip.append((lab, es, ea, ei))
    if trip and all(all(e is None or e[0] == 'P' for e in t[1:]) for t in trip):
        # find (alpha, beta) with s = alpha a + beta ni on all rows: solve from two rows, check the rest
        Z = E.zero
        val = lambda e: Z if e is None else e[1]
        sol = None
        for i in range(len(trip)):
            for j in range(i + 1, len(trip)):
                A = [[val(trip[i][2]), val(trip[i][3])], [val(trip[j][2]), val(trip[j][3])]]
                det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
                if det.is_zero():
                    continue
                b = [val(trip[i][1]), val(trip[j][1])]
                an = b[0] * A[1][1] - b[1] * A[0][1]
                bn = A[0][0] * b[1] - A[1][0] * b[0]
                sol = (an, bn, det)
                break
            if sol:
                break
        if sol:
            an, bn, det = sol
            ok = all((val(t[1]) * det - an * val(t[2]) - bn * val(t[3])).is_zero() for t in trip)
            print('   column %s = (alpha %s + beta %s) with alpha = [%s] / [%s], beta = [%s] / [%s]: holds on all %d rows: %s'
                  % (sv, av, iv_, fac(an) if not an.is_zero() else '0', fac(det), fac(bn) if not bn.is_zero() else '0',
                     fac(det), len(trip), ok))
        else:
            print('   no 2x2 non-singular (a, ni) block')
    else:
        print('   s_(w-4) relation: some entries jet-dependent; skipped')
print('\ndone %.1fs' % (time.time() - t0))
