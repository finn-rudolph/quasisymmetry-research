"""Write and run a Singular script on an msolve-format input (char p): dimension and vdim of the ideal; for the a0-
symbolic system also the saturation by the guards a0 (a0^2 + 1) (closure of the regular part, gd dropped) and its
intersection with a0 = 0 (the limit at the crossing). Usage: t1_sing.py file.ms [sat]"""
import sys, os, subprocess, time, hashlib
path = sys.argv[1]
mode = sys.argv[2] if len(sys.argv) > 2 else 'plain'
lines = open(path).read().strip().split('\n')
vs = lines[0].split(',')
p = int(lines[1])
polys = [l.rstrip(',') for l in lines[2:] if l.strip()]
print('input', path, 'sha256', hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16], 'vars', vs, 'polys', len(polys))
if mode == 'sat':
    polys = [f for f in polys if 'gd' not in f]
    vs = [v for v in vs if v != 'gd']
scr = os.environ.get('X40_SCR', '/tmp')
sp = os.path.join(scr, os.path.basename(path) + '.%s.sing' % mode)
with open(sp, 'w') as fh:
    fh.write('ring r = %d, (%s), dp;\noption(redSB);\n' % (p, ','.join(vs)))
    fh.write('ideal I = ' + ',\n'.join(polys) + ';\n')
    if mode == 'plain':
        fh.write('ideal G = std(I); print("dim " + string(dim(G))); print("vdim " + string(vdim(G)));\n')
    else:
        fh.write('LIB "elim.lib";\n')
        fh.write('int t0 = timer;\n')
        fh.write('ideal G0 = std(I); print("unsaturated dim " + string(dim(G0)));\n')
        fh.write('list L = sat(I, a0*(a0^2+1)); ideal J = L[1]; print("sat exponent " + string(L[2]));\n')
        fh.write('ideal GJ = std(J); print("regular closure dim " + string(dim(GJ)));\n')
        fh.write('ideal K = std(J + ideal(a0)); print("limit at a0=0: dim " + string(dim(K)) + " vdim " + string(vdim(K)));\n')
        fh.write('ideal K1 = std(G0 + ideal(a0)); print("full system at a0=0: dim " + string(dim(K1)) + " vdim " + string(vdim(K1)));\n')
        fh.write('print("seconds " + string(timer - t0));\n')
    fh.write('quit;\n')
t0 = time.time()
r = subprocess.run(['Singular', '-q', sp], capture_output=True, text=True, timeout=int(os.environ.get('X40_T', '1200')))
print(r.stdout[-3000:]); print(r.stderr[-2000:])
print('exit', r.returncode, '%.1fs' % (time.time() - t0))
