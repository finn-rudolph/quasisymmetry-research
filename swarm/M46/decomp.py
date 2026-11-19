"""M46: minimal primes of the B-top ideal at rational parameter points (Singular minAssGTZ over Q), for the
interpolation of the boundary components.  rows = 9 (five stage-9 B-tops, default) or all (19).
usage: decomp.py rows h,g,s [h,g,s ...]   -> runs/decomp/<rows>_<h>_<g>_<s>.txt (skips existing files)"""
import sys, os
from fractions import Fraction
from m46lib import load_core, layers, specialise, sing_poly, X, RUNS
from singrun import run_sing

rows = sys.argv[1]
F = load_core()
idx = list(range(19)) if rows == 'all' else list(range(5))
os.makedirs(os.path.join(RUNS, 'decomp'), exist_ok=True)
for arg in sys.argv[2:]:
    fn = os.path.join(RUNS, 'decomp', '%s_%s.txt' % (rows, arg.replace(',', '_').replace('/', 'o').replace('-', 'm')))
    if os.path.exists(fn):
        continue
    p = tuple(Fraction(v) for v in arg.split(','))
    tops = []
    for j in idx:
        d, lay = layers(F[j])
        tops.append(sing_poly(specialise(lay[0], p), X))
    scr = 'LIB "primdec.lib"; option(redSB);\nring r = 0,(s1v,s2v,nr2,nr3,ni2),wp(2,4,1,3,2);\n'
    scr += 'ideal I = %s;\n' % ',\n'.join(tops)
    scr += 'ideal S = std(I); print("dim " + string(dim(S)));\n'
    scr += ('list L = minAssGTZ(I); int k; for (k = 1; k <= size(L); k++) { ideal Q = std(L[k]); '
            'print("component: dim " + string(dim(Q)) + " deg " + string(mult(Q)) + " ngens " + string(size(Q))); '
            'print(Q); print("end"); kill Q; }\nquit;\n')
    out, why, sec, peak = run_sing(scr, timeout=900)
    open(fn, 'w').write('p %s rows %s killed %s %.1fs %dMB\n%s' % (arg, rows, why, sec, peak, out))
    print(arg, why, '%.1fs' % sec, out.count('component:'), 'components', flush=True)
