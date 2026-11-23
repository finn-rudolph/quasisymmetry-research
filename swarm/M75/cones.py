# Last updated 2026-11-23 02:15 by M75 (Claude Fable 5.2)
"""M75 route 2: scan of weight vectors w in {0..K}^5 minus 0 (primitive) on (S, R2, R3, A, B) for the normalized
resonance rows of stage L (X41's scaled affine model). Weight vectors with the same initial forms on every row are one
class; for each class the leading system (initial forms = 0, positive-weight coordinates in the torus, weight-0
coordinates free, chart guard, r and z unknown) is given to msolve mod p; a class that is not [1] is reported with its
elimination ideal in (z, r). CLAIM level (one prime per run; a grid of rays, not a proof that every cone is seen).
usage: cones.py L p K [per-class timeout]"""
import sys, os, time, itertools, math
from fractions import Fraction
import numpy as np
sys.path.insert(0, 'swarm/M75'); sys.path.insert(0, '.')
import r2lib
from qslib import msolve
L, p, K = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
tmo = float(sys.argv[4]) if len(sys.argv) > 4 else 60
SCR = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad'
rows = r2lib.load(L)
N = r2lib.NAMES
# per row: distinct x-monomials and the terms belonging to each
R = []
for lab, f in rows:
    xm = sorted(set(m[:5] for m in f))
    R.append((np.array(xm, dtype=np.int64), xm, f))
import sympy as sp
r_, z_ = sp.symbols('r z')
GD = sp.Poly(sp.expand(z_ * r_ * (r_ + 8) * (r_ + 16) * (r_ - 2) * (r_ - 8)), r_, z_)
def system(w, sig):
    inis = []
    for (E, xm, f), keep in zip(R, sig):
        ks = set(xm[i] for i in keep)
        g = {m: c for m, c in f.items() if m[:5] in ks}
        for j in range(5):
            if w[j] > 0:
                m0 = min(m[j] for m in g)
                if m0: g = {m[:j] + (m[j] - m0,) + m[j + 1:]: c for m, c in g.items()}
        inis.append(g)
    used = set()
    for g in inis:
        for m in g: used |= {N[i] for i, k in enumerate(m) if k}
    xs = [n for n in N[:5] if n in used]
    names = xs + ['t', 'w', 'z', 'r']
    P = []; seen = set()
    for g in inis:
        q = {}
        for mon, co in g.items():
            ex = [0] * len(names)
            for i, k in enumerate(mon):
                if k: ex[names.index(N[i])] += k
            q[tuple(ex)] = q.get(tuple(ex), 0) + co
        q = {k: v for k, v in q.items() if v != 0}
        key = str(sorted(q.items()))
        if q and key not in seen: seen.add(key); P.append(q)
    ex = [0] * len(names)
    for j in range(5):
        if w[j] > 0 and N[j] in xs: ex[names.index(N[j])] = 1
    ex[names.index('t')] = 1
    P.append({tuple(ex): Fraction(1), tuple([0] * len(names)): Fraction(-1)})
    guard = {tuple([0] * len(names)): Fraction(-1)}
    for (er, ez), co in GD.terms():
        ex = [0] * len(names); ex[names.index('r')] = er; ex[names.index('z')] = ez; ex[names.index('w')] = 1
        guard[tuple(ex)] = Fraction(int(co))
    P.append(guard)
    return names, P, len(xs) + 2
t0 = time.time()
classes = {}
for w in itertools.product(range(K + 1), repeat=5):
    if not any(w) or math.gcd(*w) != 1: continue
    wv = np.array(w, dtype=np.int64)
    sig = []
    for E, xm, f in R:
        v = E @ wv
        sig.append(tuple(np.nonzero(v == v.max())[0].tolist()))
    sig = tuple(sig)
    classes.setdefault(sig, []).append(w)
print('L=%d K=%d: %d primitive weight vectors, %d classes (%.1fs)' % (L, K, sum(len(v) for v in classes.values()), len(classes), time.time() - t0), flush=True)
nunit = 0; hits = []; noans = []
for n, (sig, ws) in enumerate(sorted(classes.items(), key=lambda kv: kv[1][0])):
    w = ws[0]
    nmono = sum(1 for s in sig if len(s) == 1)
    names, P, nel = system(w, sig)
    path = '%s/cones_L%d_p%d_K%d.ms' % (SCR, L, p, K)
    msolve.write_input(path, P, p, names, keep_unused=True)
    run = msolve.run_msolve(path, timeout=tmo, mode='g2', threads=2, elim=nel)
    a = run.answer
    if not a.ok: noans.append((w, len(ws), str(a.reason)[:60])); continue
    if a.is_unit: nunit += 1; continue
    el = a.elimination_ideal()
    hits.append((w, len(ws), nmono, [str(b)[:300] for b in el[:4]], [str(b)[:200] for b in a.basis[:3]] if not el else []))
    print('HIT w=%s (%d vectors in class; %d monomial rows): elimination ideal in (z, r): %s %s' % hits[-1], flush=True)
print('summary L=%d p=%d K=%d: %d classes, %d [1], %d with solutions, %d no answer; %.0fs' % (L, p, K, len(classes), nunit, len(hits), len(noans), time.time() - t0))
for x in noans: print('NO ANSWER', x)
