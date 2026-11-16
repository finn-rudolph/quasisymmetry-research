"""M26 audit: numeric slices of X29's pointwise umbilic second jet (a,h,k,r,t) = (1,0,1,1,1) at given residues g0 = W/2
(mod p), nominal stage L (default 10), with M25's numeric engine (read-only import of swarm/M25/pjet.py, slice.py).
Used to check the GUARD values of M25's parametric job UP (see up_guards.py).  Writes only into the given directory.

Usage: swarm/sw run M26 swarm/M26/audit/umbpt_slice.py --p 65521 --g0 <residue> --out <dir>
then run msolve on the printed file from the shell (not under ulimit -v):
    taskset -c 0-3 timeout 900 msolve -g 2 -t 4 -f <file> -o <file>.out
"""
import sys, os, time, argparse
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'M25'))
from slice import setup, dedupe, write_msolve          # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--L', type=int, default=10)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--g0', type=int, required=True)
ap.add_argument('--out', required=True)
A = ap.parse_args()
p = A.p
g0 = A.g0 % p
# second jet (1,0,1,1,1): h0 = 0, a0 = 1, s0 = 1, k1 = 2 + g0 (from r = 1; M25 par_umbpt.py)
E = setup(p, A.L, 0, 1, g0, 1, {'k1': (2 + g0) % p}, verbose=False)
t0 = time.time()
for w in range(5, A.L + 1):
    E.solve_stage(w)
    el = E.solve_core_linear()
    E.conditions = dedupe(E.conditions, p)
    print('after stage %d: eliminated %s; core %s; %d conditions (%.1fs)' % (w, el, E.core, len(E.conditions), time.time() - t0), flush=True)
path = os.path.join(A.out, 'umbpt_p%d_g%d_L%d.ms' % (p, g0, A.L))
vs = write_msolve(path, E, E.conditions, p)
print('EXPORTED', path, 'vars', vs, 'equations', len(E.conditions))
