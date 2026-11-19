# Last updated 2026-11-19 11:28 by M55 (Claude Opus 5.5)
"""M55 cluster driver for the request L1CERT (swarm/M55/cluster/README.md): the first link of the chain for (AX0)(ii)
at stage 10 (coordinate k3v3, line system swarm/M55/runs/L1_k3v3.json, membership form D(h) k3v3 = sum C_i F_i).
From the repository root, project Python (python-flint 0.9, numpy, scipy); Singular on PATH for verify2 only.
  python swarm/M55/cluster/l1cert.py pp <order> <task>    array task: primes [12 task, 12 task + 12) of cert_line.PRIMES
                                                         (series N = L1CERT_N, default 2400, + per-prime
                                                         reconstruction); restart-safe; 1 core, 3 GB, about 1 h
  python swarm/M55/cluster/l1cert.py recon <order>        CRT + rational reconstruction + check prime; 1 core, 32 GB
  python swarm/M55/cluster/l1cert.py verify <order>       flint identity check + negative control; 1 core, 64 GB
  python swarm/M55/cluster/l1cert.py verify2 <order>      Singular identity check (characteristic 0, own parser)
  python swarm/M55/cluster/l1cert.py gcd <order1> <order2> gcd of the two denominators, guard h
Files: $L1CERT_OUT (default swarm/M55/work/l1cert)/<order>/pp_<P>.npz, .../L1.<order>.cert.json."""
import os, sys, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
LANE = os.path.dirname(HERE)
RUNS = os.path.join(LANE, 'runs')
OUT = os.environ.get('L1CERT_OUT', os.path.join(LANE, 'work', 'l1cert'))
N = int(os.environ.get('L1CERT_N', '2400'))
PER_TASK = int(os.environ.get('L1CERT_PER_TASK', '12'))
SYS = os.path.join(RUNS, 'L1_k3v3.json')


def struct(o):
    return os.path.join(RUNS, 'L1_k3v3.%s.struct.json' % o)


def cert(o):
    return os.path.join(OUT, 'L1.%s.cert.json' % o)


def run(script, *args):
    r = subprocess.run([sys.executable, os.path.join(LANE, script)] + [str(a) for a in args])
    if r.returncode:
        sys.exit(r.returncode)


step = sys.argv[1] if len(sys.argv) > 1 else ''
if step == 'pp':
    o, task = sys.argv[2], int(sys.argv[3])
    run('pp_task.py', SYS, struct(o), os.path.join(OUT, o), '--primes', '%d:%d' % (PER_TASK * task, PER_TASK * (task + 1)),
        '--N', N)
elif step == 'recon':
    o = sys.argv[2]
    run('recon_fast.py', SYS, struct(o), os.path.join(OUT, o), cert(o))
elif step == 'verify':
    run('cert_line.py', 'verify', SYS, cert(sys.argv[2]), '--control')
elif step == 'verify2':
    run('verify2_sing.py', cert(sys.argv[2]), '--sys', SYS, '--seconds', '86000', '--rss', '120')
elif step == 'gcd':
    run('cert_line.py', 'gcd', cert(sys.argv[2]), cert(sys.argv[3]), '--guards', '0,1')
else:
    print(__doc__)
