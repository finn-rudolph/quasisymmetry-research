"""X40 prior test 6: the leading-order degeneration of the regular stage-9 conditions at a0 = 0, and the exchange of
coordinates, at several (h0, g0, s0). For each point: run t1_export (a0 symbolic and a0 = 0, stage L), then factor the
a0^0-coefficient of every regular condition and compare with the crossing relation that determines h2 (printed by
the crossing engine). Usage: t6_degeneration.py L p h,g,s [h,g,s ...]   (exports go to $X40_OUT)"""
import sys, os, subprocess, time
L, p = int(sys.argv[1]), int(sys.argv[2])
here = os.path.dirname(os.path.abspath(__file__))
out = os.environ.get('X40_OUT', '/tmp')
for spec in sys.argv[3:]:
    h, g, s = spec.split(',')
    t0 = time.time()
    r = subprocess.run([sys.executable, os.path.join(here, 't1_export.py'), str(L), h, g, s, str(p)], capture_output=True, text=True)
    log = r.stdout
    print('=== (h0, g0, s0) = (%s, %s, %s), L = %d, p = %d: export %.0fs' % (h, g, s, L, p, time.time() - t0))
    for line in log.split('\n'):
        if 'after stage %d' % L in line or 'guards' in line or line.startswith('     zz') or 'conditions' in line and 'terms' in line:
            print('  ', line[:220])
    tag = 'L%d_%s_%s_%s_p%d' % (L, h, g, s, p)
    asym = os.path.join(out, 't1_asym_%s.ms' % tag); cross = os.path.join(out, 't1_a0_%s.ms' % tag)
    lines = open(asym).read().strip().split('\n')
    vs = [v for v in lines[0].split(',') if v != 'gd']
    polys = [l.rstrip(',') for l in lines[2:] if l.strip() and 'gd' not in l]
    cl = open(cross).read().strip().split('\n')
    cvs = cl[0].split(','); cpolys = [l.rstrip(',') for l in cl[2:] if l.strip()]
    sp = os.path.join(out, 't6_%s.sing' % tag)
    with open(sp, 'w') as fh:
        fh.write('ring R = %d, (%s), dp;\nideal I = %s;\n' % (p, ','.join(vs), ',\n'.join(polys)))
        fh.write('matrix C; int i; int j; ideal LT; list ords;\n')
        fh.write('for (i=1;i<=ncols(I);i++){ C = coeffs(I[i], a0); for (j=1;j<=nrows(C);j++){ if (C[j,1]!=0){ ords = ords + list(j-1); LT[i] = C[j,1]; break; } } }\n')
        fh.write('string so = ""; for (i=1;i<=size(ords);i++){ so = so + string(ords[i]) + " "; } print("lowest a0-orders: " + so);\n')
        fh.write('ideal LTn = simplify(LT, 1+2+8); print("distinct leading forms up to scalars: " + string(ncols(simplify(LTn, 4+8))));\n')
        fh.write('ideal Lt = std(LT); print("rank of leading forms: dim of their zero set " + string(dim(Lt)) + " of " + string(nvars(R)-1) + " low coordinates (+ a0)");\n')
        fh.write('list F = factorize(LT[1]); print("factors of the first leading form (degree, terms, variables):"); for (i=1;i<=ncols(F[1]);i++){ if (deg(F[1][i])>0){ print("   deg " + string(deg(F[1][i])) + ", terms " + string(size(F[1][i])) + ", h2-degree " + string(deg(F[1][i], intvec(0,0,0,0,1,0,0,0))) + ", mult " + string(F[2][i])); } }\n')
        fh.write('quit;\n')
    r2 = subprocess.run(['Singular', '-q', sp], capture_output=True, text=True, timeout=600)
    print('  ', r2.stdout.strip().replace('\n', '\n   '))
    # crossing: is the leading form the crossing h2-relation?  evaluate with the crossing engine values
    r3 = subprocess.run([sys.executable, os.path.join(here, 't5_crossing_vals.py'), str(L), h, g, s, str(p)], capture_output=True, text=True)
    for line in r3.stdout.split('\n'):
        if line.startswith('stage %d' % L) or line.startswith('stage 7') or line.startswith('h2 =') or line.startswith('k3 ='):
            print('   crossing:', line[:160])
    sp2 = os.path.join(out, 't6b_%s.sing' % tag)
    h2line = [l for l in r3.stdout.split('\n') if l.startswith('h2 =')]
    if h2line:
        expr = h2line[0].split('|', 1)[1].strip()
        with open(sp2, 'w') as fh:
            fh.write('ring R = %d, (%s), dp;\nideal I = %s;\nmatrix C = coeffs(I[1], a0); poly lt = C[1,1];\n' % (p, ','.join(vs), ',\n'.join(polys)))
            fh.write('poly rel = h2 - (%s);\n' % expr)
            fh.write('print("leading form / crossing h2-relation is a constant: " + string(deg(reduce(lt, std(rel))) < 0) + "; lt - c*rel: " + string(size(reduce(lt, std(rel)))) + " terms");\nquit;\n')
        r4 = subprocess.run(['Singular', '-q', sp2], capture_output=True, text=True, timeout=300)
        print('  ', r4.stdout.strip())
    print(flush=True)
