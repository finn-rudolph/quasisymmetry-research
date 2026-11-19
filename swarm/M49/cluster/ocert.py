"""M49 cluster driver for the request OCERT (swarm/M49/cluster/README.md): an exact certificate for condition (O).
usage (from the repository root, project Python with python-flint and numpy):
  python swarm/M49/cluster/ocert.py prep          build the cache of the symbolic core once (1 min; before the array)
  python swarm/M49/cluster/ocert.py points <i>    i = 0..23: K5 at OCERT_NPTS (default 1700) random points mod PRIMES[i]
                                                  (skipped if the file exists; OCERT_NPROC worker processes, default 1)
  python swarm/M49/cluster/ocert.py cert <K>      interpolation mod the first K primes, CRT on K-1, check on the K-th
  python swarm/M49/cluster/ocert.py verify        exact check of the certificate over Q + negative control
Files: swarm/M49/runs/<TAG>_<P>.npz.out, swarm/M49/runs/cert_<TAG>.json.out (TAG = OCERT_TAG, default 'full')."""
import os, sys, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
LANE = os.path.dirname(HERE)
RUNS = os.path.join(LANE, 'runs')
PRIMES = [2147483647, 2147483629, 2147483587, 2147483579, 2147483563, 2147483549, 2147483543, 2147483497, 2147483489, 2147483477, 2147483423, 2147483399, 2147483353, 2147483323, 2147483269, 2147483249, 2147483237, 2147483179, 2147483171, 2147483137, 2147483123, 2147483077, 2147483069, 2147483059]
NPTS = int(os.environ.get('OCERT_NPTS', '1700'))
NPROC = os.environ.get('OCERT_NPROC', '1')
TAG = os.environ.get('OCERT_TAG', 'full')


def run(script, *args):
    r = subprocess.run([sys.executable, os.path.join(LANE, script)] + [str(a) for a in args])
    if r.returncode:
        sys.exit(r.returncode)


step = sys.argv[1] if len(sys.argv) > 1 else ''
if step == 'prep':
    sys.path.insert(0, LANE)
    import m46lib
    print('core polynomials:', len(m46lib.load_core('stage10')), 'cache', m46lib.CACHE)
elif step == 'points':
    i = int(sys.argv[2])
    name = '%s_%d' % (TAG, PRIMES[i])
    if os.path.exists(os.path.join(RUNS, name + '.npz.out')):
        print('exists:', name)
    else:
        run('gen_points.py', PRIMES[i], 1000 + i, NPTS, name, NPROC)
elif step == 'cert':
    K = int(sys.argv[2])
    run('interp_crt.py', ','.join('%s_%d' % (TAG, P) for P in PRIMES[:K]), 'cert_%s.json.out' % TAG, *sys.argv[3:])
elif step == 'verify':
    run('verify_exact.py', 'cert_%s.json.out' % TAG, '--control')
else:
    print(__doc__)
