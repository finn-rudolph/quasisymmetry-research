"""X40 prior test 2 (cheaper variant of the closure test): the regular stage-9 set over the a0-line at fixed (h0, g0,
s0), cut by NSL random affine-linear slices in the low coordinates (k3, h2 and others), becomes a curve over the
a0-line; saturate it by the guards a0 (a0^2 + 1) (closure of its regular part) and intersect with a0 = 0. Reports
dim / vdim of the limit and its projection to the crossing coordinates (k1, h1, k2, g1, g2), compared with the
crossing cover. Usage: t2_slice_curve.py asym.ms a0.ms seed [nsl]"""
import sys, os, subprocess, time, random, hashlib
asym, cross, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])
nsl = int(sys.argv[4]) if len(sys.argv) > 4 else 2
rnd = random.Random(seed)
def read(path):
    lines = open(path).read().strip().split('\n')
    return lines[0].split(','), int(lines[1]), [l.rstrip(',') for l in lines[2:] if l.strip()]
vs, p, polys = read(asym)
vs0, p0, polys0 = read(cross)
assert p == p0
polys = [f for f in polys if 'gd' not in f]
vs = [v for v in vs if v != 'gd']
low = [v for v in vs if v != 'a0']
slices = []
for i in range(nsl):
    terms = ['%d*%s' % (rnd.randrange(1, p), v) for v in low]
    slices.append('+'.join(terms) + '+%d' % rnd.randrange(1, p))
print('asym sha', hashlib.sha256(open(asym, 'rb').read()).hexdigest()[:16], 'cross sha', hashlib.sha256(open(cross, 'rb').read()).hexdigest()[:16])
print('vars', vs, 'slices', nsl, 'seed', seed)
scr = os.environ.get('X40_SCR', '/tmp')
sp = os.path.join(scr, 't2_%d.sing' % seed)
with open(sp, 'w') as fh:
    fh.write('LIB "elim.lib";\nring r = %d, (%s), dp;\noption(redSB);\n' % (p, ','.join(vs)))
    fh.write('ideal I = ' + ',\n'.join(polys + slices) + ';\n')
    fh.write('int t0 = timer;\n')
    fh.write('ideal G0 = std(I); print("sliced unsaturated: dim " + string(dim(G0)));\n')
    fh.write('ideal F0 = std(G0 + ideal(a0)); print("sliced, a0 = 0 (raw): dim " + string(dim(F0)) + " vdim " + string(vdim(F0)));\n')
    fh.write('list L = sat(G0, a0*(a0^2+1)); ideal J = std(L[1]); print("sat exponent " + string(L[2]) + "; regular part dim " + string(dim(J)));\n')
    fh.write('ideal K = std(J + ideal(a0)); print("limit at a0 = 0: dim " + string(dim(K)) + " vdim " + string(vdim(K)));\n')
    # project the limit to the crossing coordinates and test membership in the crossing ideal
    keep = [v for v in vs0]
    elimv = '*'.join(v for v in vs if v not in keep)
    fh.write('ideal KP = std(eliminate(K, %s)); print("projection of the limit to (%s): dim " + string(dim(KP)) + " vdim " + string(vdim(KP)));\n' % (elimv, ','.join(keep)))
    fh.write('ideal C = std(ideal(' + ',\n'.join(polys0) + ')); print("crossing cover: dim " + string(dim(C)) + " vdim " + string(vdim(C)));\n')
    fh.write('ideal KC = std(KP + C); print("limit-projection + crossing: dim " + string(dim(KC)) + " vdim " + string(vdim(KC)));\n')
    fh.write('int incl = 1; int i; for (i = 1; i <= ncols(C); i++) { if (reduce(C[i], KP) != 0) { incl = 0; } }\n')
    fh.write('print("crossing ideal contained in the limit-projection ideal (limit points lie on the cover): " + string(incl));\n')
    fh.write('print("seconds " + string(timer - t0));\nquit;\n')
t0 = time.time()
r = subprocess.run(['Singular', '-q', sp], capture_output=True, text=True, timeout=int(os.environ.get('X40_T', '1500')))
print(r.stdout[-4000:]); print(r.stderr[-2000:])
print('exit', r.returncode, '%.1fs' % (time.time() - t0))
