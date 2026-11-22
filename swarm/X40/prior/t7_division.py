"""X40 prior test 7: Fuchsian division of the regular stage-9 conditions at a0 = 0 (one or two rounds). The a0^0 parts of
the regular conditions f_i are c_i * Lam (Lam = the crossing's h2-relation, test 6). Round 1: f_i' = (c_1 f_i - c_i f_1)/a0
(exact division), and the a0^0 parts d_i of f_i', reduced modulo Lam (h2 eliminated). Prints how many independent new
leading forms appear, whether they are scalar multiples of one polynomial, and whether they lie in the ideal of the
crossing's relations for h2, k3 (and in the crossing ideal itself). Usage: t7_division.py asym.ms L h0 g0 s0 p
(the crossing relations are recomputed with t5_crossing_vals.py)."""
import sys, os, subprocess
asym = sys.argv[1]; L, h, g, s, p = sys.argv[2:7]
here = os.path.dirname(os.path.abspath(__file__))
lines = open(asym).read().strip().split('\n')
vs = [v for v in lines[0].split(',') if v != 'gd']
polys = [l.rstrip(',') for l in lines[2:] if l.strip() and 'gd' not in l]
r3 = subprocess.run([sys.executable, os.path.join(here, 't5_crossing_vals.py'), L, h, g, s, p], capture_output=True, text=True)
rel = {}
for line in r3.stdout.split('\n'):
    for n in ('h2', 'k3'):
        if line.startswith(n + ' ='):
            rel[n] = line.split('|', 1)[1].strip()
cross = os.path.join(os.environ.get('X40_OUT', here), 't1_a0_L%s_%s_%s_%s_p%s.ms' % (L, h, g, s, p))
cl = open(cross).read().strip().split('\n'); cpolys = [l.rstrip(',') for l in cl[2:] if l.strip()]
sp = os.path.join(os.environ.get('X40_OUT', '/tmp'), 't7_%s_%s_%s.sing' % (h, g, s))
with open(sp, 'w') as fh:
    fh.write('ring R = %s, (%s), dp;\noption(redSB);\nideal I = %s;\n' % (p, ','.join(vs), ',\n'.join(polys)))
    fh.write('poly relh2 = h2 - (%s);\npoly relk3 = k3 - (%s);\n' % (rel['h2'], rel['k3']))
    fh.write('ideal Cr = %s;\n' % ',\n'.join(cpolys))
    fh.write('ideal CrAll = std(Cr + ideal(relh2, relk3));\n')
    fh.write('int n = ncols(I); int i; matrix C; list c;\n')
    # c_i: ratio of the a0^0 part to relh2 (both have the h2 term; relh2 has h2-coefficient 1)
    fh.write('list cc; poly q; for (i=1;i<=n;i++){ C = coeffs(I[i], a0); q = C[1,1]; cc = cc + list(q / relh2); if (q - (q/relh2)*relh2 != 0) { print("WARNING: a0^0 part of condition " + string(i) + " is not a multiple of the h2-relation"); } }\n')
    fh.write('ideal F1; poly t; for (i=2;i<=n;i++){ t = cc[1]*I[i] - cc[i]*I[1]; if (subst(t, a0, 0) != 0) { print("WARNING: not divisible by a0"); } F1[i-1] = t / a0; }\n')
    fh.write('ideal D; for (i=1;i<=ncols(F1);i++){ C = coeffs(F1[i], a0); D[i] = reduce(C[1,1], std(relh2)); }\n')
    fh.write('ideal Dn = simplify(D, 2); print("round 1: " + string(ncols(Dn)) + " nonzero new leading forms (mod the h2-relation)");\n')
    fh.write('matrix M = coeffs(Dn, h2); print("terms of the new leading forms: "); for (i=1;i<=ncols(Dn);i++){ print("   " + string(size(Dn[i])) + " terms, degree " + string(deg(Dn[i]))); }\n')
    fh.write('ideal Ds = std(Dn); print("rank: the new leading forms have " + string(ncols(Ds)) + " standard-basis elements; dim of V(Lam, new) = " + string(dim(std(Dn + ideal(relh2)))) + " in (a0 and) 7 low coordinates");\n')
    fh.write('int inK = 1; for (i=1;i<=ncols(Dn);i++){ if (reduce(Dn[i], std(ideal(relh2, relk3))) != 0) { inK = 0; } } print("new leading forms in (h2-rel, k3-rel): " + string(inK));\n')
    fh.write('int inC = 1; for (i=1;i<=ncols(Dn);i++){ if (reduce(Dn[i], CrAll) != 0) { inC = 0; } } print("new leading forms in the crossing ideal (stage-9 conditions + h2, k3 relations): " + string(inC));\n')
    fh.write('list fk = factorize(Dn[1]); print("factors of the first new leading form:"); for (i=1;i<=ncols(fk[1]);i++){ if (deg(fk[1][i])>0) { print("   deg " + string(deg(fk[1][i])) + ", terms " + string(size(fk[1][i])) + ", k3-degree " + string(deg(fk[1][i], intvec(0,0,0,0,0,1,0,0))) + ", mult " + string(fk[2][i])); } }\n')
    fh.write('quit;\n')
r = subprocess.run(['Singular', '-q', sp], capture_output=True, text=True, timeout=1200)
print(r.stdout[-4000:]); print(r.stderr[-1500:])
