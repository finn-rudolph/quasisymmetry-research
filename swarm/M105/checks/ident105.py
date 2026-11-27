"""M105: the new qslib code against the tools it replaces, on real inputs (exact identities; reads only, writes into
swarm/M105/scratch/ident/).
Last updated 2026-11-26 21:00 by lane M105 (Claude Opus 5.5)

usage: swarm/sw run M105 swarm/M105/checks/ident105.py [x43] [m93] [prof]
  x43   X43's PLANEBOUND inputs at g = 1 (copies in swarm/M105/scratch/x43/, sha256 as swarm/X43/cluster/hashes.txt):
        qslib.weights.reweight(--guards 4) against X43's own g = 4 files (hashes.txt, written by X43's code), and
        restrict_to_line on random_lines(2, p, 104) against the line files cal104.py wrote in the prior-art check
        (swarm/M105/scratch/cal/<u>/<u>_L0_k1_g1.ms: its restrict + kummer at k = g = 1).
  m93   M93's gate units (swarm/M105/scratch/m93/, hashes as swarm/M93/prior/runs/cluster_gate_inputs.txt):
        reweight(--w zg=4) against the orchestrator's zg4 twins (prof104.py --rekummer on the cluster; hashes in
        rounds/R11/JOBS.md 11-26 18:47 and 19:31), and the g0 edge's line against cal104's.
  prof  qslib.msolve.f4_profile against swarm/M88/cluster/f4prof.py on every log under swarm/M105/scratch/cal/.
Prints one line per check, 'OK' or 'DIFF'; exit 1 on any DIFF.
"""
import hashlib, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
from qslib import msolve, weights as W

SCR = os.path.join(ROOT, 'swarm', 'M105', 'scratch')
OUT = os.path.join(SCR, 'ident')
os.makedirs(OUT, exist_ok=True)
bad = []


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def check(what, got, want):
    ok = got == want
    print('%-4s %s: %s%s' % ('OK' if ok else 'DIFF', what, got[:16] if isinstance(got, str) else got,
                             '' if ok else ' (want %s)' % (want[:16] if isinstance(want, str) else want)), flush=True)
    if not ok:
        bad.append(what)


def x43():
    hashes = dict(l.split() for l in open(os.path.join(ROOT, 'swarm', 'X43', 'cluster', 'hashes.txt'))
                  if l.strip().endswith(tuple('0123456789abcdef')) and len(l.split()) == 2)
    for u in ('Bs', 'utT', 'vtT', 'Z2', 'Z2P', 'a2vwt', 'nr3wt'):
        src = os.path.join(SCR, 'x43', '%s_cert_g1.ms' % u)
        check('%s source = hashes.txt' % u, sha(src), hashes['%s_cert_g1.ms' % u])
        info = W.reweight(src, os.path.join(OUT, '%s_g4.ms' % u), guard_weight=4)
        check('%s reweight(guard_weight=4) = X43 %s_cert_g4.ms' % (u, u), info.sha256, hashes['%s_cert_g4.ms' % u])
        ref = os.path.join(SCR, 'cal', u, '%s_L0_k1_g1.ms' % u)
        if os.path.exists(ref):
            P, _ = W.read_input(src)
            (a, b), = W.random_lines(2, P.char, 104)
            L = W.restrict_to_line(P, ['h0', 'g0'], a, b)
            li = msolve.write_input(os.path.join(OUT, '%s_L0.ms' % u), L.polys, L.char, L.variables, keep_unused=True)
            check('%s restrict_to_line(seed 104) = cal104 line %s' % (u, (a, b)), li.sha256, sha(ref))


def m93():
    gate = {}
    for l in open(os.path.join(ROOT, 'swarm', 'M93', 'prior', 'runs', 'cluster_gate_inputs.txt')):
        m = re.match(r'WROTE (\S+) sha256 ([0-9a-f]{64})', l)
        if m:
            gate[m.group(1)] = m.group(2)
    twins = {'unitedge_g0_k3.ms': 'd455f3f3abb2a7bebdac62218f31c3f362663c52aa8bafd38700dddee1ff7239',
             'unitedge_s0_k8.ms': '29c59d9d25b1274ec19c77a7f79ac213296a7b160d81a74c1c339b9d749e3f28',
             'unit3_w21322_ni3_k8.ms': '47df6b3c'}            # JOBS 11-26 19:31 gives only the prefix
    for f, want in twins.items():
        src = os.path.join(SCR, 'm93', f)
        check('%s source = cluster_gate_inputs.txt' % f, sha(src), gate[f])
        info = W.reweight(src, os.path.join(OUT, f.replace('.ms', '_zg4.ms')), {'zg': 4})
        check('%s reweight(zg=4) = the cluster twin' % f, info.sha256[:len(want)], want)
    ref = os.path.join(SCR, 'cal', 'g0e', 'g0e_L0_k1_g1.ms')
    P, _ = W.read_input(os.path.join(SCR, 'm93', 'unitedge_g0_k3.ms'))
    (a, b), = W.random_lines(2, P.char, 104)
    L = W.restrict_to_line(P, ['t', 'v'], a, b)
    li = msolve.write_input(os.path.join(OUT, 'g0e_L0.ms'), L.polys, L.char, L.variables, keep_unused=True)
    check('g0e restrict_to_line(seed 104) = cal104 line', li.sha256, sha(ref))


TOT = re.compile(r'totals: (\d+) rounds, (\d+) pairs selected, (\d+) new, (\d+) zero reductions, F4 real (\S+) s, '
                 r'cpu (\S+) s, max degree (\d+)')
BIG = re.compile(r'largest matrix: (\d+) x (\d+) at degree (\d+)')


def prof():
    logs = sorted(os.path.join(dp, f) for dp, _, fs in os.walk(os.path.join(SCR, 'cal')) for f in fs
                  if f.endswith('.log'))
    for log in logs:
        txt = subprocess.run([sys.executable, os.path.join(ROOT, 'swarm', 'M88', 'cluster', 'f4prof.py'), log, '--bin',
                              '60'], capture_output=True, text=True).stdout
        m, mb = TOT.search(txt), BIG.search(txt)
        ref = (int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(7)),
               tuple(int(x) for x in mb.groups()) if mb else None, round(float(m.group(6))))
        t = msolve.f4_profile(log, 60).totals()
        got = (t.rounds, t.pairs_selected, t.new, t.zero, t.max_degree, t.largest[:3] if t.largest else None,
               round(t.f4_cpu))
        check('f4_profile = f4prof.py on %s (rounds, sel, new, zero, deg, largest, cpu)' % os.path.relpath(log, SCR),
              got, ref)


if __name__ == '__main__':
    what = sys.argv[1:] or ['x43', 'm93', 'prof']
    for w in what:
        {'x43': x43, 'm93': m93, 'prof': prof}[w]()
    print('%d DIFF' % len(bad))
    sys.exit(1 if bad else 0)
