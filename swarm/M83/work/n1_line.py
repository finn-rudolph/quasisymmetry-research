# Last updated 2026-11-23 19:25 by M83 (Claude Fable 5.2)
"""M83 check (n1) on a line: the rows of a chart-N line system restricted to nr2 = 0 (ratio coordinates), with t as
an unknown and the guard polynomial inverted (taken from the inverse row): is the ideal the unit ideal?
msolve -g 2 through qslib.msolve; a second run with Singular std.  Also at single values of t.
usage: n1_line.py SYS.json P SCRATCH [t0 ...]"""
import sys, json, os
sys.path.insert(0, 'swarm/M83/work')
from chartlib import singular
from qslib import msolve
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); scr = sys.argv[3]
names = S['vars']; i2 = names.index('nr2')
keep = ['a2v', 'a3v', 's1v', 'nr3']
rows = []
for p_ in S['polys']:
    if p_['label'] == 'inv':
        G = {}
        for kk, e, c in p_['terms']:
            if e[5] == 1: G[int(kk)] = (G.get(int(kk), 0) + int(c)) % P
        continue
    d = {}
    for kk, e, c in p_['terms']:
        if e[i2] > 0: continue
        key = (int(kk),) + tuple(e[names.index(n)] for n in keep)
        d[key] = (d.get(key, 0) + int(c)) % P
    d = {k: v for k, v in d.items() if v}
    rows.append(d)
print('rows on nr2 = 0: %d of %d nonzero; terms %s' % (sum(1 for d in rows if d), len(rows), [len(d) for d in rows]))
def pstr(d, t0=None):
    if t0 is None:
        return '+'.join('%d%s%s' % (v, '*t^%d' % k[0] if k[0] else '', ''.join('*%s^%d' % (n, a) for n, a in zip(keep, k[1:]) if a)) for k, v in d.items())
    dd = {}
    for k, v in d.items():
        dd[k[1:]] = (dd.get(k[1:], 0) + v * pow(t0, k[0], P)) % P
    return '+'.join('%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(keep, k) if a)) for k, v in dd.items() if v) or '0'
guard = '+'.join('%d*zg%s' % (c, '*t^%d' % k if k else '') for k, c in G.items() if c) + '+%d' % (P - 1)
polys = [pstr(d) for d in rows if d] + [guard]
path = os.path.join(scr, 'n1_line_%d.ms' % P)
msolve.write_input(path, polys, P, ['zg'] + keep + ['t'])
run = msolve.run_msolve(path, timeout=1500, mode='g2', threads=4)
a = run.answer
print('line, t symbolic, guards inverted: msolve', a.status, ('(%s)' % a.reason) if not a.ok else '', '; basis size', len(a.basis) if a.ok else '-', '; %.1f s' % run.seconds)
if a.ok and not a.is_unit:
    print('   leading monomials:', list(a.leading_monomials())[:12])
out = singular('ring r = %d, (zg,%s,t), dp;\nideal I = %s;\nideal Is = std(I);\nprint("Singular: dim " + string(dim(Is)) + ", size " + string(size(Is)) + ", unit " + string(reduce(1, Is) == 0));\nquit;\n' % (P, ','.join(keep), ',\n'.join(polys)), timeout=1500)
print(out.strip()[-300:])
for t0 in sys.argv[4:]:
    t0 = int(t0) % P
    pl = [pstr(d, t0) for d in rows if d]
    out = singular('ring r = %d, (%s), dp;\nideal I = %s;\nideal Is = std(I);\nprint("t = %d: dim " + string(dim(Is)) + " vdim " + string(vdim(Is)));\nquit;\n' % (P, ','.join(keep), ',\n'.join(pl), t0))
    print(out.strip()[-200:])
