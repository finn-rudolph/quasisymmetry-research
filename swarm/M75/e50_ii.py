# Last updated 2026-11-23 03:30 by M75 (Claude Fable 5.2)
# M75: second engine for the v_s0 = 0 half at a point (h0, g0) mod p. Adapted from the referee's
# swarm/X41/review/e50_fibre.py (e50 = swarm/M50/e50.py, M50's exporter, independent of qexp and of X41's reduction):
# the linear part along L of e50's stage-L conditions, the column t = s0 DROPPED (v_s0 = 0), a random normalisation of
# the remaining normals, a2..a(L-4) unknown, a(L-3) fixed. msolve mod p: [1] = no kernel vector with v_s0 = 0 at any
# background over (h0, g0) (mod p). On h0 = 0 the tail is a kernel (positive control).
# usage: e50_ii.py L p h0 g0 [a_top] [seed]
import sys, os, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M50'))
from e50 import Exporter, eliminate_cjets
from qslib import msolve
from fractions import Fraction
L, p, h, g = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
scratch = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad'
atop = int(sys.argv[5]) if len(sys.argv) > 5 else 0
seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1
fix = {}
t0 = time.time()
E = Exporter(L, line=((h, g, 0), (0, 0, 1)), p=p, verbose=False)
raw = E.raw()
conds, log = eliminate_cjets(E, raw, verbose=False)
print('e50 built and c-jets eliminated: %.1fs, %d conditions' % (time.time() - t0, sum(len(v) for v in conds.values())), flush=True)
normal = [n for n in E.names if n == 't' or (n[0] == 's' and n.endswith('v')) or n.startswith('nr') or n.startswith('ni')]
nidx = {E.ix[n] for n in normal}
avars = [n for n in E.names if n.startswith('a') and n.endswith('v')]
top = 'a%dv' % (L - 3)
unk_a = [a for a in avars if a != top and a[1:-1].isdigit() and 2 <= int(a[1:-1]) <= L - 4 and a not in fix]
rows, used_cols = [], set()
for w in sorted(conds):
    for lab, f in conds[w]:
        lin = {}
        for mon, co in f.to_dict().items():
            nd = sum(mon[i] for i in nidx)
            if nd == 0:
                raise SystemExit('condition %s does not vanish on the symmetric family' % lab)
            if nd != 1: continue
            j = next(i for i in nidx if mon[i])
            lin.setdefault(E.names[j], {})
            amon = tuple(mon[E.ix[a]] for a in avars)
            for a, k in zip(avars, amon):
                if k and a not in unk_a and a != top and a not in fix: raise SystemExit('unexpected background ' + a)
            lin[E.names[j]][amon] = (lin[E.names[j]].get(amon, 0) + int(co)) % p
        rows.append(lin); used_cols |= set(lin)
cols = [n for n in normal if n in used_cols]
names = unk_a + ['v_' + c for c in cols if c != 't']
polys = []
for lin in rows:
    d = {}
    for c, terms in lin.items():
        for amon, co in terms.items():
            ex = [0] * len(names); coef = co
            for a, k in zip(avars, amon):
                if not k: continue
                if a == top: coef = coef * pow(atop, k, p) % p
                elif a in fix: coef = coef * pow(int(fix[a]), k, p) % p
                else: ex[names.index(a)] = k
            if c == 't':      # v_t = 0: the s0 column is dropped
                continue
            ex[names.index('v_' + c)] += 1
            ex = tuple(ex); d[ex] = (d.get(ex, 0) + coef) % p
    d = {k: Fraction(int(v)) for k, v in d.items() if int(v)}
    if d: polys.append(d)
import random
rnd = random.Random(seed)
norm = {tuple([0] * len(names)): Fraction(-1)}
for c in cols:
    if c == 't': continue
    ex = [0] * len(names); ex[names.index('v_' + c)] = 1; norm[tuple(ex)] = Fraction(rnd.randint(1, p - 1))
polys.append(norm)
names_noT = names[:]
if 'v_t' in names_noT: raise SystemExit('internal')
path = os.path.join(scratch, 'e50ii_L%d_p%d_%d_%d.ms' % (L, p, h % p, g % p))
info = msolve.write_input(path, polys, p, names_noT)
run = msolve.run_msolve(path, timeout=600, mode='g2', threads=1)
ans = run.answer
print('L=%d p=%d (h0,g0)=(%d,%d) a_top=%d fixed=%s unknowns %s + %d normals; %d equations; %.1fs' % (
    L, p, h, g, atop, fix, unk_a, len(cols) - 1, len(polys), run.seconds), flush=True)
if not ans.ok: print('NO ANSWER', ans.reason)
elif ans.is_unit: print('ANSWER [1]: no kernel vector with v_s0 = 0 at any background (mod p)')
else:
    print('NOT UNIT: %d basis elements, vdim %s' % (len(ans.basis), ans.vdim()))
    for b in ans.basis:
        if 'a' in str(b) or len(str(b)) > 40: print('   ', str(b)[:300])
print('total %.1fs' % (time.time() - t0))
