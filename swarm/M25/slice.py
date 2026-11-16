"""Generic-branch slice of the line system: (k0 = 1, h0, a0, g0, s0) numeric, core (k1,k2,k3,h1,h2,h3,g1,g2).
Runs the pointwise engine to nominal stage L, eliminates core/pending variables that occur linearly with constant
pivot, writes the conditions as an msolve input and (optionally) runs msolve."""
import sys, time, random, subprocess, os, argparse
from pjet import *


def setup(p, L, h0, a0, g0, s0, extra_num=None, verbose=True):
    num = {'k0': 1, 'h0': h0 % p, 'a0': a0 % p, 'g0': g0 % p}
    core = ['k1', 'k2', 'k3', 'h1', 'h2', 'h3', 'g1', 'g2']
    if extra_num:
        for n, v in extra_num.items():
            num[n] = v % p
            core.remove(n)
    E = Eng(p, L, num, core, verbose=verbose)
    k1 = E.val['k1']
    E.val['a1'] = (E.c(4 * s0 - 4 * h0 + 4 * (1 + h0 * h0) * a0 + (1 + a0 * a0) * g0) - k1 * (2 * a0)) * pow(2, -1, p)
    return E


def dedupe(conds, p):
    seen = {}
    out = []
    for st, f in conds:
        if f.is_zero():
            continue
        lc = int(f.leading_coefficient())
        fn = f * pow(lc, -1, p)
        key = str(fn)
        if key not in seen:
            seen[key] = 1
            out.append((st, fn))
    return out


def write_msolve(path, E, conds, p):
    used = set()
    for st, f in conds:
        for i, d in enumerate(f.degrees()):
            if d:
                used.add(E.names[i])
    vs = [n for n in E.names if n in used]
    with open(path, 'w') as fh:
        fh.write(','.join(vs) + '\n' + str(p) + '\n')
        fh.write(',\n'.join(str(f).replace(' ', '') for st, f in conds) + '\n')
    return vs


def run_msolve(path, threads=None, timeout=600, g=2):
    out = path + '.out'
    cores = os.environ.get('M25_CORES', '16-19')
    if threads is None:
        threads = int(os.environ.get('M25_THREADS', '4'))
    if os.path.exists(out):
        os.remove(out)
    cmd = ['taskset', '-c', cores, 'timeout', str(timeout), 'msolve', '-g', str(g), '-t', str(threads), '-f', path, '-o', out]
    t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True)
    dt = time.time() - t0
    txt = open(out).read() if os.path.exists(out) else ''
    return r.returncode, dt, txt


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--L', type=int, default=9)
    ap.add_argument('--p', type=int, default=65521)
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--pars', default='')       # h0,a0,g0,s0 (integers); random if empty
    ap.add_argument('--fix', default='')        # e.g. k1=3,h1=5
    ap.add_argument('--msolve', type=int, default=1)
    ap.add_argument('--msfrom', type=int, default=0)     # run msolve only from this nominal stage on
    ap.add_argument('--timeout', type=int, default=600)
    ap.add_argument('--tag', default='slice')
    ap.add_argument('--export', type=int, default=0)
    A = ap.parse_args()
    random.seed(A.seed)
    p = A.p
    if A.pars:
        h0, a0, g0, s0 = [int(x) for x in A.pars.split(',')]
    else:
        h0, a0, g0, s0 = [random.randrange(2, 30) for _ in range(4)]
    fix = {}
    if A.fix:
        for it in A.fix.split(','):
            n, v = it.split('='); fix[n] = int(v)
    print('slice: p=%d  k0=1 h0=%d a0=%d g0=%d s0=%d  fixed %s' % (p, h0, a0, g0, s0, fix), flush=True)
    E = setup(p, A.L, h0, a0, g0, s0, fix)
    t0 = time.time()
    for w in range(5, A.L + 1):
        E.solve_stage(w)
        el = E.solve_core_linear()
        conds = dedupe(E.conditions, p)
        E.conditions = conds
        print('   after stage %d: eliminated %s; core %s; pending %s; %d conditions, terms %s, degrees %s (%.1fs)'
              % (w, el, E.core, E.pending, len(conds), [len(f) for st, f in conds][:12], [f.total_degree() for st, f in conds][:12], time.time() - t0), flush=True)
        if conds and A.export and w == A.L:
            path = 'swarm/M25/runs/%s_L%d.ms' % (A.tag, w)
            vs = write_msolve(path, E, conds, p)
            print('   EXPORTED', path, 'vars', vs, flush=True)
        if conds and A.msolve and w >= A.msfrom:
            path = 'swarm/M25/runs/%s_L%d.ms' % (A.tag, w)
            vs = write_msolve(path, E, conds, p)
            rc, dt, txt = run_msolve(path, timeout=A.timeout)
            head = txt.strip().replace('\n', ' ')[:200]
            print('   msolve stage %d: vars %s rc %d %.1fs -> %s' % (w, vs, rc, dt, head), flush=True)
