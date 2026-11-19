"""M44 corner: second, independent check of a minors certificate (cert_minors.py) with Singular over Q.

Singular reads the extremum polynomials from runs/split_<mode>_<case>_K<K>_c0.sing (written by sing_split.py),
builds the n x 4 coefficient matrix by subst / diff, computes the 4x4 determinants of the row sets named in the
certificate with its own det, homogenises them, multiplies by the stored cofactors and subtracts h^D.
Expected output: 0.     usage: check_cert_sing.py <certificate.pkl> [timeout]"""
import sys, pickle, re, subprocess, os, time
sys.set_int_max_str_digits(0)
path = sys.argv[1]
timeout = int(sys.argv[2]) if len(sys.argv) > 2 else 600
c = pickle.load(open(path, 'rb'))
mode, case, K, D = c['mode'], c['case'], c['K'], c['D']
base = f'swarm/M44/corner/runs/split_{mode}_{case}_K{K}_c0.sing'
if not os.path.exists(base):
    subprocess.run([sys.executable, 'swarm/M44/corner/sing_split.py', '0', mode, case, str(K), '1'], capture_output=True)
s = open(base).read()
m = re.match(r'ring r = (\d+),\(([^)]*)\),dp;\n(ideal I =.*?;\n)', s, re.S)
vars_, ideal = m.group(2), m.group(3)
hv = c['variables']                                   # ['h'] + pv
lines = [f'ring r = 0,(h,{vars_}),dp;', ideal, 'int n = ncols(I); matrix M[n][4]; int j;',
         'for (j = 1; j <= n; j++) { M[j,1] = subst(subst(subst(I[j], a2, 0), c2, 0), P2, 0); M[j,2] = diff(I[j], a2); '
         'M[j,3] = diff(I[j], c2); M[j,4] = diff(I[j], P2); }',
         'poly tot = 0; poly Dm; matrix S[4][4]; int a; int b;']
used = 0
for rs, cof in zip(c['minors'], c['cofactors']):
    if not cof:
        continue
    used += 1
    rows = ','.join(str(i + 1) for i in rs)
    terms = []
    for ex, val in cof.items():
        num, den = val.split('/')
        mon = '*'.join(f'{v}^{e}' for v, e in zip(hv, ex) if e)
        terms.append(f'number({num})/number({den})' + ('*' + mon if mon else ''))   # int/int would be integer division
    lines.append(f'intvec rr = {rows}; for (a = 1; a <= 4; a++) {{ for (b = 1; b <= 4; b++) {{ S[a,b] = M[rr[a],b]; }} }}')
    lines.append('Dm = homog(det(S), h);')
    lines.append('poly cf = ' + '+'.join(terms) + ';')
    lines.append('tot = tot + cf * Dm; kill rr; kill cf;')
lines.append(f'print("certificate identity, sum c_S D_S^h - h^{D} ="); tot - h^{D};')
lines.append('quit;')
script = path.replace('.pkl', '_check.sing')
open(script, 'w').write('\n'.join(lines) + '\n')
t0 = time.time()
r = subprocess.run(['Singular', '-q', script], capture_output=True, text=True, timeout=timeout)
out = [l.strip() for l in r.stdout.strip().split('\n') if l.strip()]
print(f'{os.path.basename(path)}: {used} minors, Singular {time.time() - t0:.1f}s rc={r.returncode}: ' + ' '.join(out[-2:])[:200])
if r.stderr.strip():
    print('  stderr:', r.stderr.strip()[-300:])
os.remove(script)
