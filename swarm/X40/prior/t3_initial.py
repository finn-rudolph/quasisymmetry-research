"""X40 prior test 3 (cheap bound for the a0 -> 0 limit): for each regular stage-9 condition f(a0, y) of the a0-symbolic
export (gd dropped) take its lowest-order coefficient in a0. The flat limit at a0 = 0 of the regular stage-9 set lies
in the zero set of these leading forms. Reports the dimension of that zero set in the 7 low coordinates, its
projection to the crossing coordinates (k1, h1, k2, g1, g2) and the comparison with the crossing cover (a0 = 0 export).
Usage: t3_initial.py asym.ms a0.ms"""
import sys, os, subprocess, time, hashlib
asym, cross = sys.argv[1], sys.argv[2]
def read(path):
    lines = open(path).read().strip().split('\n')
    return lines[0].split(','), int(lines[1]), [l.rstrip(',') for l in lines[2:] if l.strip()]
vs, p, polys = read(asym)
vs0, p0, polys0 = read(cross)
polys = [f for f in polys if 'gd' not in f]
vs = [v for v in vs if v != 'gd']
low = [v for v in vs if v != 'a0']
print('asym sha', hashlib.sha256(open(asym, 'rb').read()).hexdigest()[:16], 'cross sha', hashlib.sha256(open(cross, 'rb').read()).hexdigest()[:16])
scr = os.environ.get('X40_SCR', '/tmp')
sp = os.path.join(scr, 't3.sing')
elimv = '*'.join(v for v in low if v not in vs0)
with open(sp, 'w') as fh:
    fh.write('LIB "elim.lib";\nring R = %d, (%s), dp;\n' % (p, ','.join(vs)))
    fh.write('ideal I = ' + ',\n'.join(polys) + ';\n')
    fh.write('ring r = %d, (%s), dp;\noption(redSB);\nideal LT; int i; int j; poly c; int v;\n' % (p, ','.join(low)))
    fh.write('setring R;\nlist LL; matrix C;\n')
    fh.write('for (i = 1; i <= ncols(I); i++) { C = coeffs(I[i], a0); for (j = 1; j <= nrows(C); j++) { if (C[j,1] != 0) { LL = LL + list(list(j - 1, C[j,1])); break; } } }\n')
    fh.write('for (i = 1; i <= size(LL); i++) { print("condition " + string(i) + ": lowest a0-order " + string(LL[i][1]) + ", terms of leading form " + string(size(LL[i][2]))); }\n')
    fh.write('setring r; list LLr = imap(R, LL);\n')
    fh.write('for (i = 1; i <= size(LLr); i++) { LT[i] = LLr[i][2]; }\n')
    fh.write('ideal G = std(LT); print("zero set of the leading forms in (%s): dim " + string(dim(G)));\n' % ','.join(low))
    fh.write('ideal P = std(eliminate(G, %s)); print("its projection to (%s): dim " + string(dim(P)) + " vdim " + string(vdim(P)));\n' % (elimv, ','.join(vs0)))
    fh.write('ideal Cr = std(ideal(' + ',\n'.join(polys0) + ')); print("crossing cover: dim " + string(dim(Cr)) + " vdim " + string(vdim(Cr)));\n')
    fh.write('ideal PC = std(P + Cr); print("projection + crossing ideal: dim " + string(dim(PC)) + " vdim " + string(vdim(PC)));\n')
    fh.write('int incl = 1; for (i = 1; i <= ncols(P); i++) { if (reduce(P[i], Cr) != 0) { incl = 0; } }\n')
    fh.write('print("projection ideal contained in crossing ideal (cover inside the leading-form set): " + string(incl));\n')
    fh.write('int incl2 = 1; for (i = 1; i <= ncols(Cr); i++) { if (reduce(Cr[i], P) != 0) { incl2 = 0; } }\n')
    fh.write('print("crossing ideal contained in projection ideal (leading-form set lies over the cover): " + string(incl2));\nquit;\n')
t0 = time.time()
r = subprocess.run(['Singular', '-q', sp], capture_output=True, text=True, timeout=int(os.environ.get('X40_T', '1500')))
print(r.stdout[-4000:]); print(r.stderr[-2000:])
print('exit', r.returncode, '%.1fs' % (time.time() - t0))
