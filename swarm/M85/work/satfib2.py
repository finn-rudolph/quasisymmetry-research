# Last updated 2026-11-24 14:03 by M85 (Claude Fable 5.2)
"""M85: check (c) of work/etale_ms.py at CLOSED POINTS of the t-line of residue degree d > 1: an irreducible f(t)
modulo q, given by its coefficients (constant term first). Everything over F_q with t a variable:
   length of J_1 + (f) / length of its radical / length of (J_1 : f^infinity) + (f)
(msolve -e 1 on J_1 + (z f(t) - 1) for the saturation; lengths in Singular). All three equal (= d times the number
of boundary points over one root): every boundary point over every root of f is simple and lies on a sheet.
usage: satfib2.py SYS.json Q SPEC SCRATCH c0,c1,...,1 [c0,c1,...,1 ...]"""
import sys, json, os
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform, singular
from qslib import msolve
S = json.load(open(sys.argv[1])); q = int(sys.argv[2]); spec = sys.argv[3]; scr = sys.argv[4]; fs = sys.argv[5:]
V, bd, A = toric_setup(spec); aff = [v for v in V if v not in bd]
rows = []
for p_ in S['polys']:
    if p_['label'] == 'inv': continue
    d = {}
    for kk, e, c in p_['terms']:
        key = (int(kk), tuple(e[:5])); d[key] = (d.get(key, 0) + int(c)) % q
    rows.append({a: v for a, v in d.items() if v})
T = toric_transform(rows, V, bd, A, 1, bd); bi = V.index(bd[0])
gens = []
for r in T:
    d = {}
    for key, c in r.items():
        if key[1 + bi]: continue
        e = tuple(key[1 + V.index(v)] for v in aff) + (key[0],)
        d[e] = (d.get(e, 0) + c) % q
    d = {a: v for a, v in d.items() if v}
    if d: gens.append(d)
def pstr(d, names):
    return '+'.join('%d%s' % (c, ''.join('*%s^%d' % (n, x) for n, x in zip(names, e) if x)) for e, c in d.items() if c) or '0'
res = []; path = os.path.join(scr, 'satfib2_%d_%d.ms' % (q, os.getpid())); names = aff + ['t']
for a_ in fs:
    co = [int(x) % q for x in a_.split(',')]; dg = len(co) - 1
    order2 = ['z'] + aff + ['t']; n2 = len(order2)
    polys = [{(0,) + e: c for e, c in d.items()} for d in gens]
    zf = {tuple([1] + [0] * (n2 - 2) + [i]): c for i, c in enumerate(co) if c}; zf[(0,) * n2] = q - 1
    polys.append(zf)
    msolve.write_input(path, polys, q, order2)
    run = msolve.run_msolve(path, timeout=1200, mode='g2', threads=3, elim=1)
    if not run.answer.ok: res.append('degree %d: msolve NO ANSWER (%s)' % (dg, run.answer.reason)); continue
    sat = [g.replace(' ', '') for g in run.answer.basis if 'z' not in g]
    fstr = '+'.join('%d*t^%d' % (c, i) for i, c in enumerate(co) if c)
    code = ('LIB "primdec.lib";\nring r = %d, (%s), dp;\nideal F0 = %s;\nF0 = std(F0 + ideal(%s));\nideal R0 = std(radical(F0));\nideal Sa = %s;\nideal F = std(Sa + ideal(%s));\n'
            'print("C " + string(vdim(F0)) + " " + string(vdim(R0)) + " " + string(vdim(F)));\nquit;\n' % (q, ','.join(names), ',\n'.join(pstr(d, names) for d in gens), fstr, ',\n'.join(sat), fstr))
    try:
        o = singular(code, timeout=1200)
    except Exception as ex:
        o = ''
    l = [x for x in o.split('\n') if x.startswith('C ')]
    if not l: res.append('degree %d: Singular gave no answer' % dg); continue
    f_ = l[0].split(); good = f_[1] == f_[2] == f_[3] and int(f_[1]) % dg == 0
    res.append('degree %d [%d,...]: %s/%s/%s = %d x %s%s' % (dg, co[0], f_[1], f_[2], f_[3], dg, int(f_[1]) // dg if int(f_[1]) % dg == 0 else '?', '' if good else ' **'))
print('q = %d, chart %s, boundary %s = 0, closed points f(t) = 0: length of J_1 + (f) / of its radical / of (J_1 : f^infinity) + (f):\n   %s' % (q, spec.split(';')[0], bd[0], ';  '.join(res)))
for f_ in (path, path + '.out'):
    try: os.remove(f_)
    except OSError: pass
