"""X40 prior test 4: flat limit at a0 = 0 of the regular stage-9 set (fixed h0, g0, s0; a0 symbolic) by a standard basis
in the mixed ordering (ds(1), dp(7)) (local in a0, global in the low coordinates). For a standard basis S of I in this
ordering the lowest a0-forms of the elements of S generate the flat-limit ideal J (the ideal of the closure of the part
of V(I) off a0 = 0, intersected with a0 = 0, near a0 = 0). Reports dim J, its projection to the crossing coordinates,
and the comparison with the crossing cover. Usage: t4_local.py asym.ms a0.ms"""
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
print('asym sha', hashlib.sha256(open(asym, 'rb').read()).hexdigest()[:16], 'cross sha', hashlib.sha256(open(cross, 'rb').read()).hexdigest()[:16], flush=True)
scr = os.environ.get('X40_SCR', '/tmp')
sp = os.path.join(scr, 't4.sing')
elimv = '*'.join(v for v in low if v not in vs0)
with open(sp, 'w') as fh:
    fh.write('LIB "elim.lib";\nring R = %d, (a0,%s), (ds(1),dp(%d));\n' % (p, ','.join(low), len(low)))
    fh.write('ideal I = ' + ',\n'.join(polys) + ';\n')
    fh.write('int t0 = timer; ideal S = std(I); print("local standard basis: " + string(ncols(S)) + " elements, " + string(timer - t0) + " s");\n')
    fh.write('list LL; matrix C; int i; int j;\n')
    fh.write('for (i = 1; i <= ncols(S); i++) { C = coeffs(S[i], a0); for (j = 1; j <= nrows(C); j++) { if (C[j,1] != 0) { LL = LL + list(list(j - 1, C[j,1])); break; } } }\n')
    fh.write('string ords = ""; for (i = 1; i <= size(LL); i++) { ords = ords + string(LL[i][1]) + " "; } print("a0-orders of the basis elements: " + ords);\n')
    fh.write('ring r = %d, (%s), dp;\noption(redSB);\nlist LLr = imap(R, LL); ideal J; int i;\n' % (p, ','.join(low)))
    fh.write('for (i = 1; i <= size(LLr); i++) { J[i] = LLr[i][2]; }\n')
    fh.write('ideal G = std(J); print("flat limit in (%s): dim " + string(dim(G)));\n' % ','.join(low))
    fh.write('ideal P = std(eliminate(G, %s)); print("its projection to the crossing coordinates (k3, h2 free in this ring): dim " + string(dim(P)));\n' % elimv)
    fh.write('ideal Cr = std(ideal(' + ',\n'.join(polys0) + ')); print("crossing cover in this ring: dim " + string(dim(Cr)));\n')
    fh.write('int incl = 1; for (i = 1; i <= ncols(P); i++) { if (reduce(P[i], Cr) != 0) { incl = 0; } }\n')
    fh.write('print("projection ideal in crossing ideal (whole cover lies under the limit): " + string(incl));\n')
    fh.write('int incl2 = 1; for (i = 1; i <= ncols(Cr); i++) { if (reduce(Cr[i], P) != 0) { incl2 = 0; } }\n')
    fh.write('print("crossing ideal in projection ideal (limit lies over the cover): " + string(incl2));\n')
    fh.write('ring r5 = %d, (%s), dp; ideal P5 = imap(r, P); ideal C5 = imap(r, Cr); P5 = std(P5); C5 = std(C5);\n' % (p, ','.join(vs0)))
    fh.write('print("projection in the 5 crossing coordinates: dim " + string(dim(P5)) + " vdim " + string(vdim(P5)) + "; cover vdim " + string(vdim(C5)) + "; intersection vdim " + string(vdim(std(P5 + C5))));\n')
    fh.write('quit;\n')
t0 = time.time()
r = subprocess.run(['Singular', '-q', sp], capture_output=True, text=True, timeout=int(os.environ.get('X40_T', '1500')))
print(r.stdout[-4000:]); print(r.stderr[-2000:])
print('exit', r.returncode, '%.1fs' % (time.time() - t0))
