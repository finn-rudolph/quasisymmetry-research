# Last updated 2026-11-19 10:22 by M54
"""Reduction certificate for M31's line system LD ((AX)(ii-b) on 16 h0 + g0 = 0, nominal stage 10, target s1).

1. Rebuilds the raw stage-10 conditions on the line g0 = -16 h0 (s0 = 0, n2 = 0) with M31's exporter (qexp.QEng(10,
   'sym', '*-16', '0', n2zero=True), exactly as swarm/M31/cluster/lineD_gen.py) into swarm/M54/runs/iib_A_L10.json and
   compares it with M31's dump swarm/M31/runs/iib_A_L10.json (bytes and polynomials).
2. Checks that the stage <= 9 conditions of this dump are exactly the conditions of the stage-9 line dump
   swarm/M31/cert/iib_A_L9.json certified in M31 Theorem 1' (chart D2), as polynomials.
3. Repeats lineD_gen.py's eliminations inside M31's straight-line-program class (swarm/M31/slp.py; guards h0, s1v):
   s_j, n_j with pivots in Q[h0], then a3..a6 with pivots in Q[h0, s1v]; picks the same five elements and CLAIMs that they
   equal the five polynomial strings of swarm/M31/cluster/lineD_system.json (parsed by slp.parse_poly).
   Output: swarm/M54/runs/red_LD.slp, to be checked by swarm/M31/slp_verify.py and swarm/M31/slp2singular.py.
Meaning of a verified SLP: at every common zero of the raw stage-10 line conditions with h0 * s1 != 0, the five
polynomials E1, E2, F3, F4, F5 of lineD_system.json vanish.
usage (repository root): swarm/sw run M54 swarm/M54/reduce_ld.py"""
import sys, os, json, hashlib, time
sys.set_int_max_str_digits(0)
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
os.chdir(ROOT)
import qexp
from iib_cert import SLP, linear_elim

t0 = time.time()
RUNS = os.path.join(ROOT, 'swarm', 'M54', 'runs')
raw = os.path.join(RUNS, 'iib_A_L10.json')
E = qexp.QEng(10, 'sym', '*-16', '0', n2zero=True, verbose=False)
for w in range(5, 11):
    E.solve_stage(w)
assert not E.pending, 'unsolved c-jets: %s' % E.pending
E.dump(raw, extra=dict(h0='sym', g0='*-16', s0='0', n2zero=1))
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
m31raw = os.path.join(ROOT, 'swarm', 'M31', 'runs', 'iib_A_L10.json')
print('raw dump: %d conditions, sha256 %s; M31 dump sha256 %s; byte-identical: %s' % (
    len(E.conditions), sha(raw), sha(m31raw), open(raw, 'rb').read() == open(m31raw, 'rb').read()))


def canon(path):
    d = json.load(open(path))
    out = []
    for st, lab, dd in d['conds']:
        poly = {}
        for key, v in dd.items():
            mon = tuple(sorted((n, int(e)) for n, e in zip(d['names'], key.split(',')) if int(e)))
            poly[mon] = v
        out.append((st, tuple(sorted(poly.items()))))
    return out


c10, c9 = canon(raw), canon(os.path.join(ROOT, 'swarm', 'M31', 'cert', 'iib_A_L9.json'))
low = sorted(p for st, p in c10 if st <= 9)
print('stage <= 9 conditions of the L = 10 dump: %d; conditions of M31 cert/iib_A_L9.json: %d; identical as polynomial lists: %s'
      % (len(low), len(c9), low == sorted(p for st, p in c9)))
print('stages of the L = 10 dump:', {s: sum(1 for st, p in c10 if st == s) for s in range(5, 11)})

S = SLP(raw, ['h0', 's1v'], extra_names=['tt'])
S.note('M54: reduction of the raw stage-10 conditions on the line g0 = -16 h0 (s0 = 0, n2 = 0) to M31\'s five LD '
       'polynomials (swarm/M31/cluster/lineD_system.json); guards h0, s1v (target s1 != 0)')
order = ['s2v', 'ni3', 's3v', 'ni4', 'nr4', 's4v', 'ni5', 'nr5', 's5v', 'ni6', 'nr6', 's6v', 'ni7', 'nr7']
active, pivots = linear_elim(S, list(range(S.nraw)), order, verbose=False)
act2, piv2 = linear_elim(S, active, ['a3v', 'a4v', 'a5v', 'a6v'], pars=('h0', 's1v'), verbose=False)
for v, k in pivots + piv2:
    c, fac = S.coef(S.el[k], v, 1).factor()
    print('   pivot %-4s element %3d coefficient %s * %s' % (v, k, c, ' * '.join('(%s)^%d' % (q, e) for q, e in fac) or '1'))
info = sorted((S.stage[k], len(S.el[k]), S.deg(S.el[k], 'a2v'), k) for k in act2)
print('%d elements left (stage, terms, a2-degree): %s' % (len(act2), [t[:3] for t in info]))
want = [(9, 18, 2), (9, 37, 2), (9, 57, 3), (10, 59, 3), (10, 98, 3)]
ks = []
for w in want:
    for t in info:
        if t[:3] == w and t[3] not in ks:
            ks.append(t[3]); break
assert len(ks) == 5, (ks, info)
M = json.load(open(os.path.join(ROOT, 'swarm', 'M31', 'cluster', 'lineD_system.json')))
assert M['vars'] == ['a2v', 'nr3', 's1v', 'h0'] and len(M['polys']) == 5
labels = ['E1', 'E2', 'F3', 'F4', 'F5']
for lab, k, s in zip(labels, ks, M['polys']):
    S.note('claim: element %d = %s of swarm/M31/cluster/lineD_system.json' % (k, lab))
    S.claim(k, S.P(s))
    print('   CLAIM element %d = %s (%d terms, stage %d)' % (k, lab, len(S.el[k]), S.stage[k]))
out = os.path.join(RUNS, 'red_LD.slp')
size = S.write(out)
print('written %s: %d elements, %d bytes, sha256 %s (%.1fs)' % (os.path.relpath(out, ROOT), len(S.el), size, sha(out),
                                                               time.time() - t0))
