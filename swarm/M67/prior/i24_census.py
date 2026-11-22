"""M67 prior-art test (R9 IDEAS I24): exhaustive F_p census of the quadruple F1..F4 of (AX)(i) on CORE10's stage-9 cover.

For every parameter point (h0, g0, s0) in F_p^3 with h0 g0 s0 != 0 and h0 in 1..(p-1)/2 (one point of each +- pair;
the sign symmetry K55 is checked exactly on CORE10's supports below, so hits come in +- pairs with equal vdims):
  pair   : msolve -g 1 on core[0..4] + core[5] + core[8]  (F2, F1; a curve over C: about p hits, positive control)
and at pair hits only:
  stage9 : core[0..4]                                     (vdim 536 off the drop planes)
  tripA  : pair + core[6]                                 (M65's certified real triple 8, 6, 5)
  tripB  : pair + core[9]
  quad   : pair + core[6] + core[9]                       (span F1..F4: M63 REVIEW verdict 9, CLAIM)
The quadruple is run at every point where tripA or tripB is not the unit ideal (a quadruple hit lies in both).
Every msolve input is written by qslib.msolve.write_input (linted again by run_msolve) and carries the guard
(h0 g0 s0) * zg0 - 1 (at a point h0 g0 s0 is a non-zero constant: the guard does not change the ideal or its vdim).
A non-unit answer is a "hit": the specialised system has a common zero over the algebraic closure of F_p.

usage: swarm/sw run M67 swarm/M67/prior/i24_census.py p workers WORKDIR [hmin hmax]
Last updated 2026-11-22 by the brief writer of M67 (Claude Opus 5.5)
"""
import os, sys, time, random
import numpy as np
from multiprocessing import Pool
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M46'))
import m46lib
from qslib.msolve import write_input, run_msolve, UNIT

p = int(sys.argv[1])
NW = int(sys.argv[2])
WORK = sys.argv[3]
HMIN = int(sys.argv[4]) if len(sys.argv) > 4 else 1
HMAX = int(sys.argv[5]) if len(sys.argv) > 5 else (p - 1) // 2
os.makedirs(WORK, exist_ok=True)
X = tuple(m46lib.X)                       # s1v, s2v, nr2, nr3, ni2
ROWS = (0, 1, 2, 3, 4, 5, 6, 8, 9)
core = m46lib.load_core('stage10')        # sha256-pinned CORE10 (m46lib)

# exact sign symmetry check (K55) on the rows used: (h,g,s) -> -(h,g,s), s1v, s2v, ni2 -> -, nr2, nr3 fixed
ODD = (1, 1, 0, 0, 1)
for j in ROWS:
    par = {(sum(o * k for o, k in zip(ODD, e)) + sum(a)) % 2 for e, v in core[j].items() for a in v}
    assert len(par) == 1, ('row %d is not sign-homogeneous' % j)

# numpy specialisation tables
TAB = {}
for j in ROWS:
    xm = sorted(core[j])
    xi, A, B, C, K = [], [], [], [], []
    for n, e in enumerate(xm):
        for a, c in core[j][e].items():
            cm = c % p
            if cm:
                xi.append(n); A.append(a[0]); B.append(a[1]); C.append(a[2]); K.append(cm)
    TAB[j] = (xm, np.array(xi), np.array(A), np.array(B), np.array(C), np.array(K, dtype=np.int64))
MAXE = max(int(max(t[2].max(), t[3].max(), t[4].max())) for t in TAB.values()) + 1


def powers(x):
    out = np.ones(MAXE, dtype=np.int64)
    for k in range(1, MAXE):
        out[k] = out[k - 1] * x % p
    return out


def spec(pt):
    H, G, S = powers(pt[0]), powers(pt[1]), powers(pt[2])
    out = {}
    for j, (xm, xi, A, B, C, K) in TAB.items():
        v = K * H[A] % p * G[B] % p * S[C] % p
        tot = np.zeros(len(xm), dtype=np.int64)
        np.add.at(tot, xi, v)
        tot %= p
        out[j] = {xm[n]: int(tot[n]) for n in np.nonzero(tot)[0]}
    return out


def ms(F, rows, pt, tag):
    """msolve -g 1 on the rows (with the guard h0 g0 s0 zg0 - 1) -> (status, vdim) ; status 'unit', 'basis', 'NA'"""
    f = os.path.join(WORK, 'c%d_%d_%d_%d_%s.ms' % (p, pt[0], pt[1], pt[2], tag))
    hgs = pt[0] * pt[1] * pt[2] % p
    for attempt in range(2):
        write_input(f, [F[j] for j in rows], p, X, guards=[{(0,) * 5: hgs}], keep_unused=True)
        r = run_msolve(f, mode='g1', timeout=300, threads=1)
        if r.answer.ok:
            break
    for q in (f, f + '.out'):
        if os.path.exists(q):
            os.remove(q)
    if not r.answer.ok:
        return ('NA:' + r.answer.reason[:60], None)
    if r.answer.status == UNIT:
        return ('unit', 0)
    return ('basis', r.answer.vdim())


def drops(pt):
    h, g, s = pt
    out = []
    if (h - s) % p == 0: out.append('h=s')
    if (4 * h + 5 * g) % p == 0: out.append('4h+5g=0')
    if (g - 2 * h) % p == 0: out.append('g=2h')
    if (2 * h + s) % p == 0: out.append('2h+s=0')
    return out


def work(pt):
    F = spec(pt)
    st, vd = ms(F, (0, 1, 2, 3, 4, 5, 8), pt, 'pair')
    if st == 'unit':
        return (pt, 'unit', None)
    rec = {'pair': (st, vd)}
    if st != 'basis':
        return (pt, 'NA', rec)
    rec['stage9'] = ms(F, (0, 1, 2, 3, 4), pt, 's9')
    rec['tripA'] = ms(F, (0, 1, 2, 3, 4, 5, 8, 6), pt, 'tA')
    rec['tripB'] = ms(F, (0, 1, 2, 3, 4, 5, 8, 9), pt, 'tB')
    if rec['tripA'][0] != 'unit' or rec['tripB'][0] != 'unit':
        rec['quad'] = ms(F, (0, 1, 2, 3, 4, 5, 8, 6, 9), pt, 'q')
    rec['drops'] = drops(pt)
    return (pt, 'hit', rec)


if __name__ == '__main__':
    pts = [(h, g, s) for h in range(HMIN, HMAX + 1) for g in range(1, p) for s in range(1, p)]
    t0 = time.time()
    print('# M67 I24 census, p = %d, h0 in %d..%d, g0, s0 in 1..%d: %d points, %d workers' % (p, HMIN, HMAX, p - 1,
          len(pts), NW), flush=True)
    res = []
    with Pool(NW) as pool:
        for k, r in enumerate(pool.imap(work, pts, chunksize=8)):
            res.append(r)
            if r[1] != 'unit':
                print('HIT' if r[1] == 'hit' else 'FAIL', r[0], r[2], flush=True)
            if (k + 1) % 1000 == 0:
                print('# %d / %d points, %.0f s' % (k + 1, len(pts), time.time() - t0), flush=True)
    hits = [r for r in res if r[1] == 'hit']
    fails = [r for r in res if r[1] == 'NA']
    print('# done: %d points in %.0f s; msolve failures (no answer twice): %d' % (len(res), time.time() - t0, len(fails)))

    def gen(r):
        return r[2]['stage9'][1] == 536 and not r[2]['drops']

    def summary(name, sel):
        g = [r for r in sel if gen(r)]
        d = [r for r in sel if not gen(r)]
        print('SUMMARY %-6s hits: %d (half) = %d (all F_p^3 with hgs != 0); vdim-536 and off the 4 drop planes: %d; '
              'drop planes or vdim != 536: %d' % (name, len(sel), 2 * len(sel), len(g), len(d)))
        return g, d
    summary('pair', hits)
    ta = [r for r in hits if r[2]['tripA'][0] != 'unit']
    tb = [r for r in hits if r[2]['tripB'][0] != 'unit']
    qd = [r for r in hits if r[2].get('quad', ('unit',))[0] != 'unit']
    summary('tripA', ta)
    summary('tripB', tb)
    summary('quad', qd)
    for name, sel in (('tripA', ta), ('tripB', tb), ('quad', qd)):
        for r in sel:
            print('LIST %s %s %s' % (name, r[0], r[2]))
    print('# pair-hit vdims (pair, stage9): %s' % sorted(((r[2]['pair'][1], r[2]['stage9'][1]) for r in hits)))
