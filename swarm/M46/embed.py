"""M46: the embedded module at a boundary point over a rational p (Singular, local ordering ds).
I = (Phi_j(p; sigma, z + y)); c = I : m^infinity (the ideal of the 1-dimensional part: the reduced boundary curve
germ where I is generically reduced); L = length(c / I).  Lemma E needs L(p) >= L(p0) for generic p.
Prints L, the Hilbert-Samuel multiplicities of I and c, whether sigma is in c, and (optionally) a basis of c/I.
usage: embed.py chart z [p=1,-2,3/2] [rows=all|9] [char=32003] [timeout=900]"""
import sys
from fractions import Fraction
from m46lib import load_core, chart_nr2, chart_ni2, chart_s2, sing_poly
from locmult import shifted
from singrun import run_sing

chart = sys.argv[1]
z = [Fraction(v) for v in sys.argv[2].split(',')]
p = tuple(Fraction(v) for v in (sys.argv[3] if len(sys.argv) > 3 else '1,-2,3/2').split(','))
rows = sys.argv[4] if len(sys.argv) > 4 else 'all'
char = int(sys.argv[5]) if len(sys.argv) > 5 else 32003
tmo = int(sys.argv[6]) if len(sys.argv) > 6 else 900
F = load_core()
idx = list(range(19)) if rows == 'all' else list(range(5)) if rows == '9' else [int(v) for v in rows.split(',')]
cf = {'nr2': chart_nr2, 'ni2': chart_ni2, 's2': chart_s2}[chart]
names = ['sig', 'y1', 'y2', 'y3', 'y4']
polys = [sing_poly(shifted(cf(F[j], p), z), names) for j in idx]
scr = 'LIB "elim.lib";\nring r = %d,(sig,y1,y2,y3,y4),ds;\noption(redSB);\n' % char
scr += 'ideal I = %s;\n' % ',\n'.join(polys)
scr += 'system("--ticks-per-sec", 100); int t0 = timer;\n'
scr += 'ideal SI = std(I); print("I: dim " + string(dim(SI)) + " mult " + string(mult(SI)) + " size " + string(size(SI)) + " t " + string(timer - t0));\n'
scr += 'list sl = sat(SI, maxideal(1)); ideal C = std(sl[1]); print("c = I:m^inf: dim " + string(dim(C)) + " mult " + string(mult(C)) + " sat index " + string(sl[2]) + " t " + string(timer - t0));\n'
scr += 'print("sigma in c: " + string(reduce(sig, C) == 0));\n'
scr += 'module Mq = modulo(C, SI); module SM = std(Mq); print("L = length(c/I) = " + string(vdim(SM)) + " t " + string(timer - t0));\n'
scr += 'print("generators of c:"); print(C);\n'
scr += 'int N; for (N = 1; N <= 12; N++) { if (reduce(sig^N, SI) == 0) { print("sat exponent: sigma^" + string(N) + " in I"); break; } }\n'
scr += 'ideal Q = std(quotient(SI, sig)); print("I : sigma: dim " + string(dim(Q)) + " vdim " + string(vdim(Q)));\n'
scr += 'quit;\n'
out, why, sec, peak = run_sing(scr, timeout=tmo)
print('chart', chart, 'z', [str(v) for v in z], 'p', [str(v) for v in p], 'rows', rows, 'char', char, 'killed', why,
      '%.1fs %dMB' % (sec, peak))
print(out[-3000:])
