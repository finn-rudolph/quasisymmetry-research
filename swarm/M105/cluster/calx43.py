"""M105 cluster request CALX43: the line check (qslib.calibrate: g = 1 against g = 4) on one random generic line of
X43's PLANEBOUND units, in their own mode (exact -g 2 -l 2, no pair cap).
Last updated 2026-11-26 20:52 by lane M105 (Claude Opus 5.5)

usage (from the repository root, in the job): python -B swarm/M105/cluster/calx43.py OUTDIR [--units Z2,Z2P,...]
         [--threads 16] [--cap 56] [--timeout 10000] [--seed 104] [--gen-only]
1. The inputs with X43's own code, read-only (as swarm/X43/cluster/job.py does): plane.ms by
   swarm/M72/prior/chart72.py (chart N, stage 10, 65521) unless OUTDIR/in/plane.ms exists, then <u>_cert_g1.ms by
   swarm/X43/work/inputs.py make(); every sha256 checked against swarm/X43/cluster/hashes.txt (exit 2 on a mismatch).
2. Per unit: python -m qslib.calibrate OUTDIR/in/<u>_cert_g1.ms --par h0,g0 --mode g2 --linalg 2 --pairs 0, on the
   line of seed 104 ((h0, g0) = (62912 + 1281 t, 57139 + 12968 t), as M105's prior-art check), output in OUTDIR/<u>/
   (cal.json, logs; the line inputs are removed after each run).  Before M105's qslib diff is committed the checkout
   has no qslib/calibrate.py: then (--tool auto) swarm/M104/cal104.py runs the same check (same line, g = 1 and 4,
   mode, limits, slack 3; results.jsonl and *.f4prof.txt instead of cal.json; its PICK line instead of VERDICT).
Exit status: 0 if every unit has a verdict from a finished variant; 3 if some unit's line finished at no weight
(its verdict is BOTH); 2 if an input could not be made or did not match its hash.
"""
import argparse, hashlib, os, subprocess, sys, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out'); ap.add_argument('--units', default='Z2,Z2P,vtP,nr2wt,nr3wt,a2vwt')
    ap.add_argument('--threads', type=int, default=16); ap.add_argument('--cap', type=float, default=56)
    ap.add_argument('--timeout', type=float, default=10000); ap.add_argument('--seed', type=int, default=104)
    ap.add_argument('--gen-only', action='store_true', help='step 1 only (a local test of the generator path)')
    ap.add_argument('--tool', choices=['auto', 'qslib', 'cal104'], default='auto',
                    help='qslib.calibrate (M105, once committed) or swarm/M104/cal104.py (the same two-weight check, '
                         'as in the prior-art check); auto: qslib if qslib/calibrate.py is in the checkout')
    a = ap.parse_args()
    os.chdir(ROOT)
    units = [u for u in a.units.split(',') if u]
    d = os.path.abspath(os.path.join(a.out, 'in'))
    os.makedirs(d, exist_ok=True)
    lines = open('swarm/X43/cluster/hashes.txt').read().splitlines()
    hashes = dict(l.split() for l in lines[2:] if len(l.split()) == 2)
    src = os.path.join(d, 'plane.ms')
    if not os.path.exists(src):
        subprocess.run([sys.executable, 'swarm/M72/prior/chart72.py', '--spec', 'plane', '--chart', 'N', '--ratio', '1',
                        '--stage', '10', '--p', '65521', '--outdir', d, '--out', 'plane'], check=True)
    if sha(src) != hashes['plane.ms']:
        print('GEN plane.ms sha256 %s != hashes.txt %s' % (sha(src), hashes['plane.ms']), flush=True)
        return 2
    print('GEN plane.ms sha256 %s OK' % sha(src), flush=True)
    sys.path.insert(0, os.path.join(ROOT, 'swarm', 'X43', 'work'))
    from inputs import make
    from pathlib import Path
    make(Path(src), Path(d), units, [1], False)          # Path objects, as swarm/X43/cluster/job.py passes them
    for u in units:
        f = os.path.join(d, '%s_cert_g1.ms' % u)
        h = sha(f)
        ok = h == hashes.get('%s_cert_g1.ms' % u)
        print('GEN %s sha256 %s %s' % (os.path.basename(f), h, 'OK' if ok else 'MISMATCH (hashes.txt %s)'
                                       % hashes.get('%s_cert_g1.ms' % u)), flush=True)
        if not ok:
            return 2
    if a.gen_only:
        return 0
    tool = a.tool if a.tool != 'auto' else ('qslib' if os.path.exists('qslib/calibrate.py') else 'cal104')
    print('TOOL %s' % tool, flush=True)
    rc = 0
    for u in units:
        o = os.path.join(os.path.abspath(a.out), u)
        os.makedirs(o, exist_ok=True)
        f = os.path.join(d, '%s_cert_g1.ms' % u)
        if tool == 'qslib':
            cmd = [sys.executable, '-B', '-m', 'qslib.calibrate', f, '--par', 'h0,g0', '--mode', 'g2', '--linalg', '2',
                   '--pairs', '0', '--threads', str(a.threads), '--cap', str(a.cap), '--timeout', str(a.timeout),
                   '--seed', str(a.seed), '--out', o, '--json', os.path.join(o, 'cal.json'), '--tag', u]
        else:     # M104's tool: the same line (seed), weights, mode, limits and slack; its pick is the verdict's input
            cmd = [sys.executable, '-B', 'swarm/M104/cal104.py', f, '--par', 'h0,g0', '--guard', 'zg', '--line',
                   'random', '--seed', str(a.seed), '--guards', '1,4', '--no-extend', '--scales', '1', '--mode', 'g2',
                   '--linalg', '2', '--pairs', '0', '--threads', str(a.threads), '--cap', str(a.cap), '--timeout',
                   str(a.timeout), '--slack', '3', '--out', o, '--tag', u]
        print('== %s %s: %s' % (u, time.strftime('%m-%d %H:%M:%S'), ' '.join(cmd[1:])), flush=True)
        r = subprocess.run(cmd)
        print('== %s rc=%d %s' % (u, r.returncode, time.strftime('%m-%d %H:%M:%S')), flush=True)
        for f in os.listdir(o):                       # line inputs and answers are regenerable; keep logs + json
            if f.endswith(('.ms', '.answer')):
                os.remove(os.path.join(o, f))
        if r.returncode:
            rc = max(rc, r.returncode)
    return rc


if __name__ == '__main__':
    sys.exit(main())
