# Last updated 2026-11-19 11:05 by M55 (Claude Opus 5.5)
"""Array task of the cluster request L1CERT (swarm/M55/cluster/README.md): for each prime index i in [i0, i1)
(cert_line.PRIMES, 31-bit primes), the power series of the canonical solution of the line system's fixed square
system (cert_line.series, N terms), then the per-prime reconstruction (cert_line.per_prime: Pade of a random
projection, numerators); writes OUTDIR/pp_<P>.npz (P, D mod P, numerator coefficients mod P, degrees) and deletes the
series file.  Restart-safe: a prime whose pp file exists is skipped (preemption).  An uncertain reconstruction (N too
small) is an error (exit 3).
usage: pp_task.py SYS STRUCT OUTDIR --primes i0:i1 --N N [--seed 1]"""
import sys, os, time, resource
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import cert_line as cl

argv = sys.argv[1:]
N = cl.opt(argv, '--N', 2200, int)
pr = cl.opt(argv, '--primes', '0:1')
seed = cl.opt(argv, '--seed', 1, int)
sysf, structf, outdir = argv[:3]
os.makedirs(outdir, exist_ok=True)
i0, i1 = (int(x) for x in pr.split(':'))
for i in range(i0, i1):
    P = cl.PRIMES[i]
    out = os.path.join(outdir, 'pp_%d.npz' % P)
    if os.path.exists(out):
        print('exists: %s' % out, flush=True)
        continue
    t = time.time()
    pre = os.path.join(outdir, 'ser_%d' % i)
    fn = '%s_%d.npz' % (pre, P)
    if os.path.exists(fn):
        os.remove(fn)
    cl.series(sysf, structf, pre, i, i + 1, N, seed)
    ts = time.time() - t
    try:
        P2, Dc, Cm, degs = cl.per_prime(fn, 12)
    except AssertionError as e:
        print('ERROR: reconstruction not certain at prime %d (N = %d too small?): %s' % (P, N, e), flush=True)
        sys.exit(3)
    assert P2 == P
    nz = np.nonzero(Cm.any(axis=0))[0]
    tmp = out + '.tmp.npz'
    np.savez_compressed(tmp, P=P, D=np.array(Dc, dtype=np.int64), cols=nz.astype(np.int64), C=Cm[:, nz],
                        degs=np.array(degs, dtype=np.int64), N=N, seed=seed)
    os.replace(tmp, out)
    os.remove(fn)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1048576.0
    print('prime %d (%d): deg D %d, numerator degree <= %d, non-zero unknowns %d, series %.0f s, total %.0f s, '
          'peak RSS %.2f GB' % (i, P, len(Dc) - 1, Cm.shape[0] - 1, len(nz), ts, time.time() - t, rss), flush=True)
