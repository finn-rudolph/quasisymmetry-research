"""M97 prior-art check: Z_0 at the ideal level mod p, (h, s) symbolic.  Z_0 (R11 I82): M63's F1..F4 have no common
zero on (AX0)'s stage-9 jets with s != 0, i.e. on the zeros of M40's stage-9 model at g = 0 (68342c39, 0d44ccda:
M34's (AX0) normal form is M40's at g = 0) with kappa_6 = 30 g'(x0) != 0 (the simple zero).

Core: z0lib.load (6 equations in e3_1, e3_2, e3_3, e4_2, e4_4 and hh, ss; valid on h s kappa_6 != 0).
msolve (-g 1, guards h s and kappa_6) on
  L     core + a random line a hh + b ss = c          control: the (AX0) curve meets a line in finitely many points
  Fi    core + F_i                                    one function on the curve: finitely many points expected
  V     core + e3_3  (q + 4hs = 0, M96's N1)          finitely many points expected
  Z0    core + F1 + F2 + F3 + F4                      Z_0 on h s != 0: [1] expected
  FiFj  core + F_i + F_j                              pairs
  VF    core + e3_3 + F1..F4
  A     core alone                                    positive-dimensional expected (the curve)
A `[1]` is a CLAIM mod p (rules/COMMON.md), off the guard loci h s kappa_6 = 0 only.
usage: swarm/sw run M97 swarm/M97/prior/z0_ideal.py IN.pkl [TESTS] [--timeout S] [--threads T] [--write-only]
Last updated 2026-11-26 by M97's prior-art check (Claude Opus 5.5)
"""
import sys, os, time, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import z0lib
from qslib import msolve

args = sys.argv[1:]
src = args[0]
tests = args[1].split(',') if len(args) > 1 and not args[1].startswith('--') else None
TMO = float(args[args.index('--timeout') + 1]) if '--timeout' in args else 900
THR = int(args[args.index('--threads') + 1]) if '--threads' in args else 2
t0 = time.time()
C = z0lib.load(src)
p, ctx, names, core, FUN = C['p'], C['ctx'], C['names'], C['core'], C['FUN']
G = dict(zip(names, ctx.gens()))
WORK = os.path.join(HERE, '..', 'scratch', 'ms')
os.makedirs(WORK, exist_ok=True)
tag = os.path.basename(src).replace('.pkl', '')


def used(fs):
    u = set()
    for f in fs:
        for i, d in enumerate(f.degrees()):
            if d:
                u.add(names[i])
    return [n for n in names if n in u]


def run(name, polys, guards):
    vs = used(polys + guards)
    path = os.path.join(WORK, '%s_%s.ms' % (tag, name))
    info = msolve.write_input(path, polys, p, variables=vs, guards=guards)
    if '--write-only' in args:
        print('%-6s written: %s, %d equations in %d variables (%d guards), %d bytes, sha256 %s'
              % (name, path, len(polys), len(vs), len(guards), info.nbytes, info.sha256),
              flush=True)
        return 'written'
    t1 = time.time()
    r = msolve.run_msolve(info.path, info.path + '.out', timeout=TMO, mode='g1', threads=THR)
    a = r.answer
    if not a.ok:
        res = 'NO ANSWER (%s)' % a.reason
    elif a.is_unit:
        res = '[1]'
    else:
        vd = a.vdim()
        res = 'not unit; vdim %s' % (vd if vd is not None else 'infinite (positive-dimensional)')
    print('%-6s %d equations in %d variables (%d guards), input sha256 %s: %s (%.1fs)'
          % (name, len(polys), len(vs), len(guards), info.sha256[:12], res, time.time() - t1), flush=True)
    return res


hh, ss = G['hh'], G['ss']
F, kap, e33 = FUN[:4], FUN[4], FUN[5]
rnd = random.Random(97)
a_, b_, c_ = [rnd.randrange(1, p) for _ in range(3)]
GU = [hh * ss, kap]
T = {'L': core + [a_ * hh + b_ * ss - c_], 'V': core + [e33], 'Z0': core + F, 'VF': core + [e33] + F, 'A': core}
for i in range(4):
    T['F%d' % (i + 1)] = core + [F[i]]
    for j in range(i + 1, 4):
        T['F%dF%d' % (i + 1, j + 1)] = core + [F[i], F[j]]
order = ['L', 'F1', 'F2', 'F3', 'F4', 'V', 'Z0', 'F1F2', 'F3F4', 'F1F3', 'F1F4', 'F2F3', 'F2F4', 'VF', 'A']
for name in order:
    if tests and name not in tests:
        continue
    run(name, T[name], GU)
print('done (%.1fs)' % (time.time() - t0), flush=True)
