"""M41: local censuses at several primes in turn, K parallel slabs each (output swarm/M41/runs/<part>/<part>_p<P>_L<L>).
usage (repository root): swarm/sw run M41 swarm/M41/local_seq.py PART K P1 [P2 ...] -- <extra census.py options>"""
import subprocess, sys, os
args = sys.argv[1:]
extra = args[args.index('--') + 1:] if '--' in args else []
args = args[:args.index('--')] if '--' in args else args
part, K, primes = args[0], int(args[1]), [int(x) for x in args[2:]]
here = os.path.dirname(os.path.abspath(__file__))
L = 9 if part == 'iib' else 10
for p in primes:
    out = os.path.join(here, 'runs', part, '%s_p%d_L%d' % (part, p, L))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    procs = [subprocess.Popen([sys.executable, os.path.join(here, 'census.py'), '--part', part, '--p', str(p), '--L', str(L),
                               '--points', 'all', '--sub', 'h0=0', '--deg9', '25', '--slab', '%d/%d' % (k, K),
                               '--out', '%s.%d-of-%d.txt' % (out, k, K)] + extra) for k in range(K)]
    rc = max(q.wait() for q in procs)
    print('prime %d done, rc %d' % (p, rc), flush=True)
