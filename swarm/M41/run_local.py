"""M41: run one census in K parallel slabs (separate processes; slab k writes OUT.k-of-K.txt).
usage (repository root): swarm/sw run M41 swarm/M41/run_local.py K OUT <census.py arguments without --slab, --out>"""
import subprocess, sys, os
K, out = int(sys.argv[1]), sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
procs = [subprocess.Popen([sys.executable, os.path.join(here, 'census.py')] + sys.argv[3:] +
                          ['--slab', '%d/%d' % (k, K), '--out', '%s.%d-of-%d.txt' % (out, k, K)]) for k in range(K)]
sys.exit(max(p.wait() for p in procs))
