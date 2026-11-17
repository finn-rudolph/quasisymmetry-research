"""M32 helpers (copy of swarm/M27/m27lib.py with this lane's cores and run directory): M25's pointwise engine (imported by path, not copied) with drivers that write to swarm/M27/runs.

Line functions as in swarm/M25/theorem.md Lemma 3: k0 = 1 (dilation), h, a, g (W = 2kg), strain s.
"""
import sys, os, time, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
M25 = os.path.join(os.path.dirname(HERE), 'M25')
if M25 not in sys.path:
    sys.path.insert(1, M25)
from pjet import Eng, sqrtm1          # noqa: E402

RUNS = os.path.join(HERE, 'runs')


def relp(path):
    """Path relative to the repository root: logs must not contain absolute (home) paths."""
    return os.path.relpath(path, os.path.dirname(os.path.dirname(HERE)))
CORES = os.environ.get('M32_CORES', '6-9')
THREADS = int(os.environ.get('M32_THREADS', '4'))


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


def write_msolve(path, names, polys, p):
    used = set()
    for f in polys:
        for i, d in enumerate(f.degrees()):
            if d:
                used.add(names[i])
    vs = [n for n in names if n in used]
    with open(path, 'w') as fh:
        fh.write(','.join(vs) + '\n' + str(p) + '\n')
        fh.write(',\n'.join(str(f).replace(' ', '') for f in polys) + '\n')
    return vs


def run_msolve(path, timeout=600, g=2, threads=None, maxgb=2.0):
    """msolve outside ulimit -v, pinned to the lane's cores, with an RSS watchdog.  Returns (rc, seconds, output text)."""
    out = path + '.out'
    if os.path.exists(out):
        os.remove(out)
    th = THREADS if threads is None else threads
    cmd = ['taskset', '-c', CORES, 'timeout', str(timeout), 'msolve', '-g', str(g), '-t', str(th), '-f', path, '-o', out]
    t0 = time.time()
    pr = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, preexec_fn=_nolimit)
    killed = False
    while pr.poll() is None:
        time.sleep(1.0)
        try:
            kids = subprocess.run(['pgrep', '-P', str(pr.pid)], capture_output=True, text=True).stdout.split()
            rss = 0
            for k in kids + [str(pr.pid)]:
                try:
                    with open('/proc/%s/statm' % k) as fh:
                        rss = max(rss, int(fh.read().split()[1]) * 4096)
                except Exception:
                    pass
            if rss > maxgb * 2**30:
                subprocess.run(['pkill', '-P', str(pr.pid)]); pr.kill(); killed = True
                break
        except Exception:
            pass
    pr.wait()
    dt = time.time() - t0
    txt = open(out).read() if os.path.exists(out) else ''
    rc = -99 if killed else pr.returncode
    return rc, dt, txt


def _nolimit():
    import resource
    try:
        resource.setrlimit(resource.RLIMIT_AS, (resource.RLIM_INFINITY, resource.RLIM_INFINITY))
    except Exception:
        pass


def ms_is_unit(txt):
    t = txt.replace(' ', '').replace('\n', '')
    return t.endswith('[1]:') or '[1]:' in t[-12:] or t.endswith('[1]')


def ms_basis_len(txt):
    body = txt[txt.find('['):] if '[' in txt else ''
    return body.count(',') + 1 if body else 0
