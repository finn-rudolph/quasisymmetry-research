"""Referee of M73: F1..F4 at the two E_T jets from CORE10's side. M63's e5_core10_match.py (rerun at the E_T slices,
log ref_e4_e5.txt) writes F_i = c_i . core[5, 6, 8, 9, 17] as functions on all 536 stage-9 points of the slice, the
536 points identified between M40's engine and CORE10 through the minimal polynomial of nr2 + 7 ni2 (identity
verified on every point). Applied to CORE10's row values at the E_T jet (t2_core10.py, log ref_t1_t2.txt) it gives
F1..F4 there from CORE10's rows; compared with M40's values (t1_points.py). F5 has no CORE10 counterpart alone (core[17]
is F5 plus a multiple of Omega F3, M63 Sec. 6).
usage: ref_f_from_core10.py ref_e4_e5.txt ref_t1_t2.txt
Last updated 2026-11-22 16:20 by the referee of M73 (Claude Opus 5.5)"""
import re, sys

e45, t12 = open(sys.argv[1]).read(), open(sys.argv[2]).read()
coef = {}
for blk in re.split(r'== e5_core10_match.py \(p = ', e45)[1:]:
    p = int(blk.split(')')[0])
    coef[p] = {int(i): [int(x) for x in v.split(',')] for i, v in
               re.findall(r'F(\d) = \[([-0-9, ]+)\] \. core\[5, 6, 8, 9, 17\]\s+\(verified True\)', blk)}
m40 = {}
for p, vals in re.findall(r'== t1_points.py (\d+) \S+ \S+ \S+ \S+pkl.*?values: (F1 = .*?);', t12, re.S):
    m40[int(p)] = [int(x) for x in re.findall(r'F\d = (\d+)', vals)]
core = {}
for p, h, g, s, body in re.findall(r'== t2_core10.py (\d+) (\d+) (\d+) (\d+) \d+ \d+\n.*?core\[5..18\] at the point: ([^\n]*)', t12, re.S):
    core.setdefault((int(p), int(h), int(g), int(s)), dict((int(a), int(b)) for a, b in re.findall(r'(\d+): (\d+)', body)))
ET = {43: (43, 23, 26, 11), 53: (53, 1, 3, 39)}
ok = True
for p in (43, 53):
    c = core[ET[p]]
    v = [c[j] for j in (5, 6, 8, 9, 17)]
    F = [sum(a * b for a, b in zip(coef[p][i], v)) % p for i in (1, 2, 3, 4)]
    same = F == m40[p][:4]
    ok &= same and len(coef[p]) == 4
    print('E_T jet %s: CORE10 rows (5, 6, 8, 9, 17) = %s; F1..F4 from CORE10 = %s; M40 engine (t1_points) F1..F5 = %s;'
          ' equal: %s' % (ET[p], v, F, m40[p], same))
print('ALL MATCH' if ok else 'MISMATCH')
