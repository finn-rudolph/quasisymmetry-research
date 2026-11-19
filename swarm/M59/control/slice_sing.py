# Last updated 2026-11-19 18:15 by M59
"""slice_sing.py (K57 second engine): Singular std of an msolve-format system (written by M34's ax0_adapted.py =
M35's adapted-variable engine at a point (h0, s0), or by the M34/X29 exporter) in characteristic p; reports whether
the ideal is the unit ideal.  Own converter (no qslib): the msolve text is a comma-separated list of sums of
products 'c*v^e*...'; it is passed to Singular unchanged apart from the ring line (Singular reads that syntax).
usage: slice_sing.py FILE.ms [--seconds 1200]"""
import sys, os, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__))
fn = sys.argv[1]
secs = float(sys.argv[sys.argv.index('--seconds') + 1]) if '--seconds' in sys.argv else 1200
L = open(fn).read().split('\n')
vs = L[0].strip()
p = int(L[1])
body = '\n'.join(L[2:]).strip().rstrip(',')
assert all(ch not in body for ch in '()/-'), 'unexpected syntax'
sing = fn + '.slice.sing'
open(sing, 'w').write('ring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\nint t0 = timer;\nideal G = std(I);\n'
                      'print("SIZE " + string(size(G)));\nprint("UNIT " + string((size(G) == 1) && (G[1] == 1)));\n'
                      'print("DIM " + string(dim(G)));\nquit;\n' % (p, vs, body))
t0 = time.time()
r = subprocess.run(['Singular', '-q', '--no-warn', sing], capture_output=True, text=True, timeout=secs,
                   stdin=subprocess.DEVNULL)
out = r.stdout
errs = [l for l in out.split('\n') if l.lstrip().startswith('?')]
unit = 'UNIT 1' in out
print('%s: %d variables, p = %d; Singular %.1f s; %s; %s' % (os.path.basename(fn), len(vs.split(',')), p,
                                                           time.time() - t0, 'errors: %s' % errs[:2] if errs else 'no errors',
                                                           [l for l in out.split('\n') if l.startswith(('SIZE', 'DIM'))]))
print('RESULT (slice, Singular): %s' % ('UNIT IDEAL' if unit and not errs else 'NOT UNIT / ERROR'))
os.remove(sing)
