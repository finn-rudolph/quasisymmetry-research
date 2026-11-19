"""prior M43, test E: round-1 syzygies of the five B-faces of the symbolic stage-9 core over Q(h0,g0,s0) (Singular)
vs at p0 (49 at p0 per M42): does round 1 lift symbolically?"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'm42')); sys.path.insert(0, HERE)
from m42lib import *
from singrun import run_sing
B = (2, 4, 1, 3, 2)
sym = load_sym()
def symstr(q):
    ts = []
    for e, cp in q.items():
        c = '+'.join('(%s)*h0^%d*g0^%d*s0^%d' % (v, a, b, cc) for (a, b, cc), v in cp.items())
        mono = '*'.join('%s^%d' % (n, k) for n, k in zip(X, e) if k)
        ts.append('(' + c + ')' + ('*' + mono if mono else ''))
    return '+'.join(ts)
tops = [face(q, B)[0] for q in sym]
for tag, ring in (('Q(p)', 'ring r = (0,h0,g0,s0), (%s), wp(2,4,1,3,2);' % ','.join(X)),
                  ('p0 mod 32003', None)):
    if ring is None:
        spec = specialise(sym, P0)
        tp = [face(q, B)[0] for q in spec]
        scr = 'ring r = 32003, (%s), wp(2,4,1,3,2);\nideal T = %s;\n' % (','.join(X), ',\n'.join(to_str(t, X, 32003) for t in tp))
    else:
        scr = ring + '\nideal T = %s;\n' % ',\n'.join(symstr(t) for t in tops)
    scr += 'module Z = syz(T); print("syzygies: " + string(size(Z)));\nint j; intvec dg; for (j = 1; j <= size(Z); j++) { dg[j] = deg(Z[j]); } print(dg);\nquit;\n'
    out, why, sec, peak = run_sing(scr, timeout=420, maxmb=1500)
    print('==', tag, 'killed:', why, '%.1fs' % sec, '%d MB' % peak)
    print(out[-3000:], flush=True)
