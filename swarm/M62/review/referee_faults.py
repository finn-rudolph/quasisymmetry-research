"""Referee of M62: own fault injection for chk_flint.py and chk_sing.py (M62 REVIEW, verdict 3).
usage: referee_faults.py <workdir with harm_sym.sing> <out dir> <coresym_L10.json.gz>
R1 syntax error in one row; R2 a change inside the ideal (row += h0 * D[0,0,1]); R3 row * (2h0 - g0); R4 row * s0
(control: a unit, must PASS); R5 D[0,0,1] appended as a stage-10 row (control: a true duplicate, must PASS);
R6 one CORE10 stage-10 coefficient doubled; R7 constant 1 added to CORE10 poly 14 (C_14 = (2h0 - g0) C_2 must fail)."""
import sys, re, json, gzip, hashlib
from flint import fmpq_mpoly_ctx, Ordering
W = sys.argv[1]; OUT = sys.argv[2]; C10 = sys.argv[3]
txt = open(W + '/harm_sym.sing').read()
m = re.search(r'(.*ideal RAW =\n)(.*)(;\nintvec ST = ([0-9,]+);\n?)$', txt, re.S)
head, body, tail = m.group(1), m.group(2), m.group(3)
st = [int(x) for x in m.group(4).split(',')]
rows = body.split(',\n')
names = sorted(set(re.findall(r'[A-Za-z_][A-Za-z_0-9]*', body)))
ctx = fmpq_mpoly_ctx.get(names, Ordering.degrevlex)
G = dict(zip(names, ctx.gens()))
def P(s):
    return eval(s.replace('^', '**'), {}, G)
def S(f):
    return str(f).replace(' ', '')
def wr(name, rr, what):
    p = OUT + '/' + name
    open(p, 'w').write(head + ',\n'.join(rr) + tail)
    print('%-14s %s sha256 %s' % (name, what, hashlib.sha256(open(p, 'rb').read()).hexdigest()))
k = [i for i, s in enumerate(st) if s == 7][3]
# R1: syntax error inside one row (a stray ')')
r = list(rows); r[30] = r[30].replace('*', ')*', 1); wr('r1_syntax.sing', r, 'row %d: stray ")"' % 30)
# R2: a change INSIDE the ideal: row k (stage 7) + h0 * row 0 (stage 5)
r = list(rows); r[k] = S(P(rows[k]) + G['h0'] * P(rows[0])); wr('r2_inideal.sing', r, 'row %d (stage 7) += h0*row 0' % k)
# R3: non-unit multiple: (2h0 - g0) * row k
r = list(rows); r[k] = S((2 * G['h0'] - G['g0']) * P(rows[k])); wr('r3_nonunit.sing', r, 'row %d *= (2h0-g0)' % k)
# R4: unit multiple: s0 * row k (must PASS: units of Q[h0,g0,s0][1/(h0 g0 s0)] are allowed)
r = list(rows); r[k] = S(G['s0'] * P(rows[k])); wr('r4_unit.sing', r, 'row %d *= s0 (control: allowed)' % k)
# R5: one row duplicated at the end (stage 10) -> must PASS as a duplicate? no: a stage-5 row repeated as stage 10
r = list(rows); r.append(rows[0]); p = OUT + '/r5_dup.sing'
open(p, 'w').write(head + ',\n'.join(r) + ';\nintvec ST = %s;\n' % ','.join(map(str, st + [10])))
print('r5_dup.sing    row 0 appended with stage 10 (a true duplicate: allowed)')
# R6: CORE10 side: one coefficient of stage10 poly 16 changed in a copy of the cluster file
D = json.load(gzip.open(C10, 'rt'))
mon, c = D['stage10']['polys'][16][5]
from fractions import Fraction
D['stage10']['polys'][16][5] = [mon, str(Fraction(c) * 2)]
with gzip.open(OUT + '/r6_core10.json.gz', 'wt') as fo:
    json.dump(D, fo)
print('r6_core10.json.gz stage10 poly 16, term 5: %s -> %s' % (c, D['stage10']['polys'][16][5][1]))
# R7: CORE10 side: C_14 replaced by (2h0 - g0) C_2 + (a monomial outside) -> f14 must fail
D = json.load(gzip.open(C10, 'rt'))
D['stage10']['polys'][14] = D['stage10']['polys'][14] + [[[0] * len(D['names']), '1']] if all(any(x) for x, _ in D['stage10']['polys'][14]) else None
with gzip.open(OUT + '/r7_core10.json.gz', 'wt') as fo:
    json.dump(D, fo)
print('r7_core10.json.gz stage10 poly 14: constant term +1 added')
