# Last updated 2026-11-24 10:17 by M83 (Claude Fable 5.2)
"""M83 (extension): the corner of a toric chart with two (or more) boundary variables: the zero set of the chart
ideal on {all boundary variables = 0}, i.e. the common zeros of the initial forms of the rows for the whole cone.
Empty => no zero of the rows has its valuation vector in the interior of the cone (it would reduce to the corner).
At one parameter value t0 (Singular: dimension, minimal primes), or with t an unknown and the guard inverted
(msolve -g 2: unit ideal over the whole line, or the elimination ideal in t).
M83_CORNER_EXTRA="h1;h2" (line mode): further equations h_i = 0 in the affine chart variables.
usage: corner.py SYS.json P SPEC t0|line SCRATCH"""
import sys, json, os
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform, singular
from qslib import msolve
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); spec = sys.argv[3]; mode = sys.argv[4]; scr = sys.argv[5]
V, bd, A = toric_setup(spec)
rows = []; G = {}
for p_ in S['polys']:
    if p_['label'] == 'inv':
        for kk, e, c in p_['terms']:
            if e[5] == 1: G[int(kk)] = (G.get(int(kk), 0) + int(c)) % P
        continue
    d = {}
    for kk, e, c in p_['terms']:
        if mode == 'line': key = (int(kk), tuple(e[:5])); v = int(c) % P
        else: key = (0, tuple(e[:5])); v = int(c) * pow(int(mode) % P, int(kk), P) % P
        d[key] = (d.get(key, 0) + v) % P
    rows.append({a: v for a, v in d.items() if v})
T = toric_transform(rows, V, bd, A, 1)          # k = 1: keeps the terms with some boundary exponent 0
bi = [V.index(b) for b in bd]; aff = [v for v in V if v not in bd]; ai = [V.index(v) for v in aff]
C = []
for r in T:
    d = {}
    for key, c in r.items():
        if any(key[1 + j] for j in bi): continue          # the corner: all boundary variables 0
        kk = (key[0],) + tuple(key[1 + j] for j in ai)
        d[kk] = (d.get(kk, 0) + c) % P
    d = {a: v for a, v in d.items() if v}
    if d: C.append(d)
print('chart %s: %d of %d rows are non-zero at the corner {%s = 0}; terms %s' % (spec.split(';')[0], len(C), len(T), ' = '.join(bd), [len(d) for d in C]))
if not C:
    print('ALL rows vanish at the corner: the whole corner lies in the zero set'); sys.exit(0)
if mode != 'line':
    ps = lambda d: '+'.join('%d%s' % (c, ''.join('*%s^%d' % (n, a) for n, a in zip(aff, k[1:]) if a)) for k, c in d.items())
    code = ('LIB "primdec.lib";\nring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\nideal Is = std(I);\nprint("corner at t0 = %s: dim " + string(dim(Is)) + " mult " + string(mult(Is)));\n' % (P, ','.join(aff), ',\n'.join(ps(d) for d in C), mode) +
            'if (dim(Is) >= 0) { list L = minAssGTZ(Is); int i; for (i = 1; i <= size(L); i++) { print("   component dim " + string(dim(std(L[i]))) + ": " + string(std(L[i]))); } }\nquit;\n')
    print(singular(code, timeout=600).strip())
else:
    order = aff + ['zg', 't']; nv = len(order)
    polys = [{k[1:] + (0, k[0]): c for k, c in d.items()} for d in C]
    gd = {(0,) * len(aff) + (1, kk): c for kk, c in G.items() if c}; gd[(0,) * nv] = P - 1; polys.append(gd)
    for h in [h for h in os.environ.get('M83_CORNER_EXTRA', '').split(';') if h]:      # further equations on the corner, e.g. W: the corner points with W = 0
        polys.append({e: int(c) % P for e, c in msolve.parse_polynomial(h, order).items()})
        print('   extra equation on the corner: %s = 0' % h)
    path = os.path.join(scr, 'corner_%d.ms' % os.getpid())
    info = msolve.write_input(path, polys, P, order)
    run = msolve.run_msolve(path, timeout=600, mode='g2', threads=2)
    a = run.answer
    if not a.ok: print('line: msolve NO ANSWER (%s): unfinished' % a.reason)
    elif a.is_unit: print('line, t an unknown, guards inverted: UNIT (no zero at the corner over any point of the line); %.1f s' % run.seconds)
    else:
        print('line, t an unknown, guards inverted: not the unit ideal; reduced DRL basis (%d elements, variables %s); %.1f s:' % (len(a.basis), ','.join(a.variables), run.seconds))
        for g in a.basis[:12]: print('    ', g[:160])
    os.remove(path)
