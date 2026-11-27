"""M105 cluster request CALM93: the line check (g = 1 against g = 4) on one random generic line of M93's gate units
whose lines exceed the workstation, in the gate's own mode (exact -g 2 -l 2, no pair cap).
Last updated 2026-11-26 21:05 by lane M105 (Claude Opus 5.5)

usage (from the repository root, in the job): python -B swarm/M105/cluster/calm93.py OUTDIR --units s0[,ni3,nr2,g0]
         [--in-dir ../out/M93/gate/in] [--threads 16] [--cap 120] [--timeout 10800] [--seed 104] [--tool auto]
1. The gate's inputs as the gate jobs wrote them (../out/M93/gate/in/, regenerated into OUTDIR/in with M93's own
   unit3.py / unitedge.py --write-only 1 from ../out/M88/T3_65521/core3_65521.pkl if missing), every sha256 checked
   against swarm/M93/prior/runs/cluster_gate_inputs.txt (exit 2 on a mismatch).
2. Per unit the line check on the line of seed 104 (as M105's prior-art check on the g0 edge): python -m
   qslib.calibrate IN --par <its parameters> --mode g2 --linalg 2 --pairs 0, output in OUTDIR/<unit>/.  Without
   qslib/calibrate.py in the checkout (M105's qslib diff not yet committed; --tool auto) the two-parameter units run
   swarm/M104/cal104.py with the same line, weights, mode and slack; a three-parameter unit (ni3, nr2) then needs the
   new tool and is skipped with exit status 2.
Exit status: 0 if every unit has a verdict from a finished variant; 3 if some unit's line finished at no weight; 2 if
an input could not be made, did not match its hash, or needs the new tool.
"""
import argparse, hashlib, os, re, subprocess, sys, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
PKL = '../out/M88/T3_65521/core3_65521.pkl'
UNITS = {   # unit: (file, parameters, generator arguments)
    's0': ('unitedge_s0_k8.ms', 't,u', ['swarm/M93/prior/unitedge.py', PKL, '--edge', 's0', '--k', '8']),
    'g0': ('unitedge_g0_k3.ms', 't,v', ['swarm/M93/prior/unitedge.py', PKL, '--edge', 'g0', '--k', '3']),
    'ni3': ('unit3_w21322_ni3_k8.ms', 't,u,v', ['swarm/M93/prior/unit3.py', PKL, '--w', '2,1,3,2,2', '--chart', '4',
                                               '--k', '8']),
    'nr2': ('unit3_w21322_nr2_k3.ms', 't,u,v', ['swarm/M93/prior/unit3.py', PKL, '--w', '2,1,3,2,2', '--chart', '1',
                                               '--k', '3']),
}


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out'); ap.add_argument('--units', default='s0,ni3')
    ap.add_argument('--in-dir', default='../out/M93/gate/in')
    ap.add_argument('--threads', type=int, default=16); ap.add_argument('--cap', type=float, default=120)
    ap.add_argument('--timeout', type=float, default=10800); ap.add_argument('--seed', type=int, default=104)
    ap.add_argument('--tool', choices=['auto', 'qslib', 'cal104'], default='auto')
    ap.add_argument('--gen-only', action='store_true')
    a = ap.parse_args()
    os.chdir(ROOT)
    want = {}
    for l in open('swarm/M93/prior/runs/cluster_gate_inputs.txt'):
        m = re.match(r'WROTE (\S+) sha256 ([0-9a-f]{64})', l)
        if m:
            want[m.group(1)] = m.group(2)
    units = [u for u in a.units.split(',') if u]
    gen = os.path.abspath(os.path.join(a.out, 'in'))
    files = {}
    for u in units:
        name, _, gargs = UNITS[u]
        f = os.path.join(a.in_dir, name)
        if not os.path.exists(f):
            os.makedirs(gen, exist_ok=True)
            f = os.path.join(gen, name)
            if not os.path.exists(f):
                subprocess.run([sys.executable, '-B'] + gargs + ['--write-only', '1', '--out', gen], check=True)
        h = sha(f)
        ok = h == want[name]
        print('GEN %s sha256 %s %s' % (f, h, 'OK' if ok else 'MISMATCH (want %s)' % want[name]), flush=True)
        if not ok:
            return 2
        files[u] = f
    if a.gen_only:
        return 0
    tool = a.tool if a.tool != 'auto' else ('qslib' if os.path.exists('qslib/calibrate.py') else 'cal104')
    print('TOOL %s' % tool, flush=True)
    rc = 0
    for u in units:
        par = UNITS[u][1]
        o = os.path.join(os.path.abspath(a.out), u)
        os.makedirs(o, exist_ok=True)
        if tool == 'qslib':
            cmd = [sys.executable, '-B', '-m', 'qslib.calibrate', files[u], '--par', par, '--mode', 'g2', '--linalg',
                   '2', '--pairs', '0', '--threads', str(a.threads), '--cap', str(a.cap), '--timeout', str(a.timeout),
                   '--seed', str(a.seed), '--out', o, '--json', os.path.join(o, 'cal.json'), '--tag', u]
        elif par.count(',') == 1:
            cmd = [sys.executable, '-B', 'swarm/M104/cal104.py', files[u], '--par', par, '--guard', 'zg', '--line',
                   'random', '--seed', str(a.seed), '--guards', '1,4', '--no-extend', '--scales', '1', '--mode', 'g2',
                   '--linalg', '2', '--pairs', '0', '--threads', str(a.threads), '--cap', str(a.cap), '--timeout',
                   str(a.timeout), '--slack', '3', '--out', o, '--tag', u]
        else:
            print('== %s: three parameters need qslib.calibrate (M105 qslib diff not in this checkout): skipped' % u,
                  flush=True)
            rc = max(rc, 2)
            continue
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
