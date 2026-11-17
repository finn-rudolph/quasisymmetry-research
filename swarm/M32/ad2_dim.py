"""M32 ad2: dimension of the solution set of the (AX) conditions of nominal stage <= L over a fixed axis-type second jet
(h0, g0, s0) (mod p, M25's engine through ad_gen), by Singular (std + dim, + vdim/mult if zero-dimensional).
The top adapted variables that do not occur are dropped (they are free: reported as 'free top').  Optionally fix further
variables (--fix a2v=3,nr2=1) or add the Rabinowitsch guard for a variable (--rab s0)."""
import sys, argparse, time, subprocess, os
from ad_gen import *
ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=9)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--h0', type=int, default=1)
ap.add_argument('--g0', type=int, default=6)
ap.add_argument('--s0', default='1')
ap.add_argument('--maxlevel', type=int, default=10**6)
ap.add_argument('--fix', default='')
ap.add_argument('--zero', default='')
ap.add_argument('--rab', default='')
ap.add_argument('--timeout', type=int, default=600)
ap.add_argument('--tag', default='ad2')
A = ap.parse_args()
t0 = time.time()
E, info = gen(A.L, A.p, A.h0, A.g0, A.s0 if A.s0 == 'sym' else int(A.s0), maxlevel=A.maxlevel, elim=True,
              zero=[z for z in A.zero.split(',') if z])
polys = [f for st, f in E.conditions]
g = E.gen
for item in [x for x in A.fix.split(',') if x]:
    n, v = item.split('=')
    polys.append(g[n] - E.c(int(v)))
if A.rab:
    polys.append(g[A.rab] * g['tt'] - 1)
path = os.path.join(HERE, 'runs', '%s_L%d.sing' % (A.tag, A.L))
cmds = 'option(redSB); ideal J = std(I); print("DIM"); dim(J); print("VDIM"); vdim(J); print("MULT"); mult(J); print("SIZE"); size(J);'
vs = write_singular(path, E, polys, A.p, cmds)
print('generated %d conditions in %d variables %s (%.1fs)' % (len(polys), len(vs), vs, time.time() - t0), flush=True)
t1 = time.time()
try:
    out = subprocess.run(['taskset', '-c', '6-9', 'timeout', str(A.timeout), 'Singular', '-q', path], capture_output=True, text=True).stdout
except Exception as e:
    out = 'ERR %s' % e
print(' '.join(out.split())[:600], '(%.1fs)' % (time.time() - t1))
