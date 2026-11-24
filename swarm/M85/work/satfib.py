# Last updated 2026-11-24 13:51 by M85 (Claude Fable 5.2)
"""M85: check (c) of work/etale_ms.py alone, for a unit with finitely many boundary points, modulo q, at given t0:
length of the fibre of J_1 (rows restricted to the boundary) / number of its points / length of the fibre at t0 of
the saturation (J_1 mod q : (t - t0)^infinity) (msolve -e 1 on J_1 + (z (t - t0) - 1); lengths in Singular).
With an extra equation H = 0 (e.g. mp): the same numbers for the points with H = 0 only are printed as well.
usage: satfib.py SYS.json Q SPEC SCRATCH H|- t0 [t0 ...]"""
import sys, json, os
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform, singular
from qslib import msolve
S = json.load(open(sys.argv[1])); q = int(sys.argv[2]); spec = sys.argv[3]; scr = sys.argv[4]; H = sys.argv[5]; t0s = sys.argv[6:]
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
res = []; path = os.path.join(scr, 'satfib_%d_%d.ms' % (q, os.getpid()))
for a_ in t0s:
    num, _, den = a_.partition('/'); t0 = int(num) * pow(int(den) if den else 1, -1, q) % q
    order2 = ['z'] + aff + ['t']; n2 = len(order2)
    polys = [{(0,) + e: c for e, c in d.items()} for d in gens]
    polys.append({tuple([1] + [0] * (n2 - 2) + [1]): 1, tuple([1] + [0] * (n2 - 1)): (-t0) % q, (0,) * n2: q - 1})
    msolve.write_input(path, polys, q, order2)
    run = msolve.run_msolve(path, timeout=900, mode='g2', threads=3, elim=1)
    if not run.answer.ok: res.append('%s: msolve NO ANSWER' % a_); continue
    sat = [g.replace(' ', '') for g in run.answer.basis if 'z' not in g]
    def fib(d):
        o = {}
        for e, c in d.items(): o[e[:-1]] = (o.get(e[:-1], 0) + c * pow(t0, e[-1], q)) % q
        return '+'.join('%d%s' % (c, ''.join('*%s^%d' % (n, x) for n, x in zip(aff, e) if x)) for e, c in o.items() if c) or '0'
    hh = ('ideal F0h = std(F0 + ideal(%s)); ideal Fh = std(F + ideal(%s)); print("H " + string(vdim(F0h)) + " " + string(vdim(Fh)));\n' % (H, H)) if H != '-' else ''
    code = ('LIB "primdec.lib";\nring r = %d, (%s), dp;\nideal F0 = %s;\nF0 = std(F0);\nideal R0 = std(radical(F0));\nring r2 = %d, (%s,t), dp;\nideal Sa = %s;\nSa = subst(Sa, t, %d);\nideal F = std(Sa);\nsetring r;\n'
            'ideal F = imap(r2, F);\nF = std(F);\nprint("C " + string(vdim(F0)) + " " + string(vdim(R0)) + " " + string(vdim(F)));\n%squit;\n'
            % (q, ','.join(aff), ',\n'.join(fib(d) for d in gens), q, ','.join(aff), ',\n'.join(sat), t0, hh))
    o = singular(code, timeout=600); l = [x for x in o.split('\n') if x.startswith('C ')]; h = [x for x in o.split('\n') if x.startswith('H ')]
    res.append('%s: %s%s' % (a_, '/'.join(l[0].split()[1:]) if l else 'no answer', (' (with %s = 0: %s)' % (H, '/'.join(h[0].split()[1:]))) if h else ''))
print('q = %d, chart %s, boundary %s = 0, per t0: length of the fibre / number of points / length of the fibre of the saturation at t0%s:\n   %s' %
      (q, spec.split(';')[0], bd[0], ' (with the extra equation: length of the fibre / of the saturation)' if H != '-' else '', ';  '.join(res)))
for f_ in (path, path + '.out'):
    try: os.remove(f_)
    except OSError: pass
