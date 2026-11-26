"""M102 prior-art test (I86), small-prime form: do the denominators of X38-type fixed-support stage-11 line
certificates vanish at the parameter points where the stage-9 cover meets the pitchfork surface H (M96's rational
H points)?

X38's own sections cannot be evaluated at M96's H points: those exist only at p = 11, 13 (and the E_T points mod 43,
53), and core60.py's greedy elimination gives a different core at these primes (51-54 polynomials instead of 52, other
row order; `core11_p*.txt`), so X38's labels do not apply. Instead the X38 pipeline is rerun at the prime, as M69's
'fresh' mode did at P1 and P2: on a line through the H point, (h, g, s) + T (dh, dg, ds), with M60's stage-11 core at P
(core60.py from X38's raw11.json), learn the support (Singular lift, wp(2,1,3,2,5,1), as X38), choose the square
section with each order (degasc, degasc_r7, degasc_rev; M53's cert_line.struct), and evaluate at every T in F_P:
  - rank and consistency of the full support (a certificate of this support exists at T iff consistent);
  - rank of each order's 1000 x 1000 (or n x n) square section: D(T) = 0 iff it is singular.
The H point is T = 0. If D contained the norm of det S (the equation of pi(H)), D(0) = 0 for every order at every H
point; otherwise D(0) = 0 only by accident, at the rate of D's F_P-roots among the other T (the control).

usage: python swarm/M102/prior/h_fresh_lines.py P CORE.pkl SEED WORKDIR h,g,s[,dh,dg,ds] ...
Last updated 2026-11-26 13:03 by the M102 prior-art check (Claude Opus 5.5)
"""
import os, sys, json, random, time, io, contextlib
from argparse import Namespace as NS
sys.path.insert(0, 'swarm/X38')
import probe
cl = probe.cl
from flint import nmod_mat

P, core, seed, work = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4]
specs = [tuple(int(x) for x in a.split(',')) for a in sys.argv[5:]]
os.makedirs(work, exist_ok=True)
cl.PRIMES = [P]
ORDERS = ('degasc', 'degasc_r7', 'degasc_rev')
print('M102 h_fresh_lines P %d core %s sha256 %s %s' % (P, core, cl.sha256_file(core)[:16],
                                                      time.strftime('%Y-%m-%d %H:%M')), flush=True)
rnd = random.Random(seed)
t0 = time.time()
tot = {o: dict(Hzero=0, H=0, ctlzero=0, ctl=0) for o in ORDERS}
tot_incons = dict(H=0, ctl=0)
for k, sp in enumerate(specs):
    h, g, s = sp[:3]
    if len(sp) == 6:
        dh, dg, ds = sp[3:]
    else:
        dh, dg, ds = rnd.randrange(1, P), rnd.randrange(1, P), rnd.randrange(1, P)
    tag = 'L%d_%d_%d_%d' % (P, h, g, s)
    sysf = os.path.join(work, tag + '.json')
    suppf = os.path.join(work, tag + '.supp')
    with contextlib.redirect_stdout(io.StringIO()):
        probe.convert(NS(core=core, output=sysf, h='%d,%d' % (h, dh), g='%d,%d' % (g, dg), s='%d,%d' % (s, ds)))
    def good(T):  # off the guard planes and not the H point itself
        return T % P != 0 and (h + T * dh) * (g + T * dg) * (s + T * ds) % P != 0
    sseed = next(q for q in range(1, 1000) if good(random.Random(q).randrange(1, P)))
    tseed = next(q for q in range(1, 1000) if good(random.Random(1000 + q).randrange(1, P)))
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            probe.support(NS(system=sysf, support=suppf, prime=P, weights='2,1,3,2,5,1', weighted=True,
                             polyorder='nat', seed=sseed, seconds=600))
    except AssertionError as e:
        print('%s: support FAILED (%s)' % (tag, str(e)[:200]), flush=True)
        continue
    S, polys = cl.load_system(sysf)
    supp = json.load(open(suppf))['support']
    secs = {}
    for o in ORDERS:
        stf = os.path.join(work, '%s_%s.st' % (tag, o))
        try:
            with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                cl.struct(sysf, suppf, stf, o, tseed)
            secs[o] = json.load(open(stf))
        except AssertionError as e:
            print('%s: struct %s FAILED (%s)' % (tag, o, str(e)[:120]), flush=True)
    Ls = {o: cl.Linear(polys, supp, o) for o in secs}
    Lnat = cl.Linear(polys, supp, 'nat')
    print('%s: line (%d,%d,%d) + T (%d,%d,%d) mod %d; support at T = %d: %d columns, %d rows; sections %s'
          % (tag, h, g, s, dh, dg, ds, P, random.Random(sseed).randrange(1, P), len(Lnat.cols), len(Lnat.rows),
             ', '.join('%s n=%d (t* %d)' % (o, len(st['pivots']), st['tstar']) for o, st in secs.items())), flush=True)
    zeros = {o: [] for o in secs}
    incons = []
    for T in range(P):
        hh, gg, ss = (h + T * dh) % P, (g + T * dg) % P, (s + T * ds) % P
        if hh * gg * ss % P == 0:
            continue
        A = Lnat.dense_modp(T, P)
        nc = len(Lnat.cols)
        rk = nmod_mat(A, P).rank()
        rka = nmod_mat([row + [int(i == Lnat.one)] for i, row in enumerate(A)], P).rank()
        if rka != rk:
            incons.append(T)
        for o, st in secs.items():
            B = Ls[o].dense_modp(T, P)
            Q = [[B[r][c] for c in st['pivots']] for r in st['pivot_rows']]
            if nmod_mat(Q, P).rank() < len(st['pivots']):
                zeros[o].append(T)
        kind = 'H' if T == 0 else 'ctl'
        tot_incons[kind] += (T in incons)
        for o in secs:
            tot[o][kind] += 1
            tot[o][kind + ('zero' if kind == 'ctl' else 'zero')] += (T in zeros[o])
    print('   T with D(T) = 0: %s; T where the full support is inconsistent: %s; H point T = 0: %s  (%.0fs)'
          % ('; '.join('%s %s' % (o, z) for o, z in zeros.items()), incons,
             ', '.join('%s %s' % (o, 'D=0' if 0 in z else 'D!=0') for o, z in zeros.items()), time.time() - t0),
          flush=True)
    for f in [sysf, suppf] + [os.path.join(work, '%s_%s.st' % (tag, o)) for o in ORDERS]:
        for g_ in (f, f + '.sing', f + '.txt'):
            if os.path.exists(g_):
                os.remove(g_)
print('SUMMARY P %d: H points (T = 0): %s; inconsistent %d' % (
    P, ', '.join('%s D=0 at %d of %d' % (o, v['Hzero'], v['H']) for o, v in tot.items()), tot_incons['H']), flush=True)
print('SUMMARY P %d: controls (other T): %s; inconsistent %d' % (
    P, ', '.join('%s D=0 at %d of %d' % (o, v['ctlzero'], v['ctl']) for o, v in tot.items()), tot_incons['ctl']),
    flush=True)
print('[%.0fs] END' % (time.time() - t0))
