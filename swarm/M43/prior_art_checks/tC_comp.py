"""prior M43, test C: components of V(in_B F) at p0 (mod p) through O*; same for the 18 stage-10 polys."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'm42')); sys.path.insert(0, HERE)
from m42lib import *
from singrun import run_sing
B = (2, 4, 1, 3, 2); p = 32003
spec = specialise(load_sym(), P0)
st10 = load_slice(os.path.join(RUNS, 'core_1_m2_3o2_L10.json'), stage=10)
for tag, polys in (('stage9', spec), ('stage10', st10)):
    tops = [face(q, B)[0] for q in polys]
    scr = 'LIB "primdec.lib";\nring r = %d, (%s), wp(2,4,1,3,2);\n' % (p, ','.join(X))
    scr += 'ideal I = %s;\n' % ',\n'.join(to_str(t, X, p) for t in tops)
    # O* at p0: s1 = 16, s2 = 0, nr2 = 1, nr3 = 0, ni2 = -16
    scr += 'map O = r, 16, 0, 1, 0, -16;\n'
    scr += 'print("I at O*: " + string(O(I)));\n'
    scr += 'matrix Jm = jacob(I); print("rank J(O*) = " + string(rank(O(Jm))));\n'
    scr += 'list L = minAssGTZ(I); int k; for (k = 1; k <= size(L); k++) { ideal Q = std(L[k]); ideal QO = O(Q); int cont = (size(QO) == 0); print("component " + string(k) + ": dim " + string(dim(Q)) + " deg " + string(mult(Q)) + " contains O*: " + string(cont)); if (cont) { print(Q); } kill cont; kill QO; kill Q; }\n'
    scr += 'quit;\n'
    out, why, sec, peak = run_sing(scr, timeout=400, maxmb=1500)
    print('==', tag, 'killed:', why, '%.1fs' % sec, '%d MB' % peak)
    print(out[-5000:], flush=True)
