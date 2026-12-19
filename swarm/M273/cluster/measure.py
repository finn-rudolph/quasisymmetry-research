#!/usr/bin/env python3
"""M273: uniform per-module measurement of the pressure tree from a verified, complete build cache.

Each module is re-elaborated on its own from the cache's oleans (read only), the way Lake's build step runs it
(`lean <src> -o -i -c`, with the lakefile's leanOptions), with outputs in a private work directory. For every
process: elapsed (monotonic clock), user and system CPU and peak RSS (wait4 rusage, the data GNU time reports),
peak anonymous RSS (sampled from /proc, the private memory that elaboration allocates), Lean's cumulative profile
(`--profile`: import, elaboration, type checking = kernel, compilation, tactic execution, ...) and the slowest
declarations. A second, import-only process (the module's header alone) gives the cost of loading the imports.
Standard library only.

Usage, from the repository root, inside a job:
  python3 swarm/M273/cluster/measure.py --cache DIR --tasks FILE --out DIR [--threads C] [--workers W]
      [--timeout S] [--mem-gb G] [--mem-frac F] [--lean BIN] [--work DIR] [--no-header] [--no-profile]
      [--only MOD,...] [--limit N]
  --cache   the lean-pressure directory of the complete build (its .lake/build is read, never written)
  --tasks   lines "<module> <path relative to lean-pressure> <sha256 of the source> <prior seconds>", in run order
  --out     results: OUT/<module>.json, one per module, written atomically; a module is done iff its file exists,
            so a rerun after preemption skips done modules. OUT/run_<job>_<restart>.log; OUT/mem_<job>.tsv.
  --threads LEAN_NUM_THREADS of every process, and the number of CPUs each worker is pinned to (default 4)
  --workers parallel workers (default: allowed CPUs // threads)
  --timeout per process, seconds (a module stopped by it is recorded with status "timeout": a lower bound)
  --mem-gb / --mem-frac: start no new module while the anonymous RSS of the running ones exceeds frac * mem
Exit 0 iff every listed module has a result file (status ok, timeout, error or mismatch); else 3.
"""
import argparse, hashlib, json, os, re, signal, socket, subprocess, sys, time

ap = argparse.ArgumentParser()
ap.add_argument('--cache', required=True)
ap.add_argument('--tasks', required=True)
ap.add_argument('--out', required=True)
ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--workers', type=int, default=0)
ap.add_argument('--timeout', type=float, default=3 * 3600)
ap.add_argument('--mem-gb', type=float, default=0)
ap.add_argument('--mem-frac', type=float, default=0.6)
ap.add_argument('--lean', default='')
ap.add_argument('--work', default=os.environ.get('TMPDIR', '/tmp'))
ap.add_argument('--no-header', action='store_true')
ap.add_argument('--no-profile', action='store_true')
ap.add_argument('--only', default='')
ap.add_argument('--limit', type=int, default=0)
ap.add_argument('--tag', default='')
a = ap.parse_args()

cache = os.path.realpath(a.cache)
out = os.path.realpath(a.out)
os.makedirs(os.path.join(out, '.tmp'), exist_ok=True)
job = os.environ.get('SLURM_JOB_ID', 'local')
restart = os.environ.get('SLURM_RESTART_COUNT', '0')
host = socket.gethostname().split('.')[0]
logf = open(os.path.join(out, 'run_%s_%s%s.log' % (job, restart, a.tag)), 'a', buffering=1)


def log(*x):
    s = time.strftime('%Y-%m-%dT%H:%M:%S ') + ' '.join(str(y) for y in x)
    print(s, file=logf)
    print(s, flush=True)


def cpu_model():
    try:
        for line in open('/proc/cpuinfo'):
            if line.startswith('model name'):
                return line.split(':', 1)[1].strip()
    except OSError:
        pass
    return '?'


# --- toolchain and search path -------------------------------------------------------------------------------
lean = a.lean
if not lean:
    pre = subprocess.run(['lean', '--print-prefix'], cwd=cache, capture_output=True, text=True, check=True)
    lean = os.path.join(pre.stdout.strip(), 'bin', 'lean')
version = subprocess.run([lean, '--version'], cwd=cache, capture_output=True, text=True).stdout.strip()
lp = [os.path.join(cache, '.lake', 'build', 'lib', 'lean')]
pk = os.path.join(cache, '.lake', 'packages')
if os.path.isdir(pk):
    for p in sorted(os.listdir(pk)):
        d = os.path.join(pk, p, '.lake', 'build', 'lib', 'lean')
        if os.path.isdir(d):
            lp.append(d)
LEAN_PATH = os.pathsep.join(lp)
opts = ['-DautoImplicit=false', '-DrelaxedAutoImplicit=false']          # lakefile.toml [leanOptions]
prof = [] if a.no_profile else ['--profile', '-Dprofiler.threshold=2000']  # cumulative profile; decls over 2 s

def physical_cores(allowed):
    """One CPU per physical core in the allocation (the lowest-numbered hyperthread), and the number of
    allowed CPUs that are second threads of an allowed core. Workers are pinned to distinct physical cores only:
    the cluster's allocations can contain both threads of a core (the PIN WARNING of shell_job.sbatch)."""
    seen, firsts = set(), []
    for c in sorted(allowed):
        try:
            base = '/sys/devices/system/cpu/cpu%d/topology/' % c
            key = (open(base + 'physical_package_id').read().strip(), open(base + 'core_id').read().strip())
        except OSError:
            key = ('?', c)
        if key not in seen:
            seen.add(key)
            firsts.append(c)
    return firsts, len(allowed) - len(firsts)


allowed = sorted(os.sched_getaffinity(0))
cpus, siblings = physical_cores(allowed)
W = a.workers or max(1, len(cpus) // a.threads)
if W * a.threads > len(cpus):
    sys.exit('need %d physical cores for %d workers x %d threads, have %d (of %d allowed CPUs)' %
             (W * a.threads, W, a.threads, len(cpus), len(allowed)))
slots = [cpus[i * a.threads:(i + 1) * a.threads] for i in range(W)]
mem_bytes = a.mem_gb * 2 ** 30 if a.mem_gb else float(os.environ.get('SLURM_MEM_PER_NODE', '0')) * 2 ** 20
log('start job', job, 'restart', restart, 'host', host, 'cpu', cpu_model(), 'allowed cpus', len(allowed),
    'physical cores', len(cpus), 'idle second threads', siblings, 'workers', W, 'threads', a.threads, 'mem limit GB', round(mem_bytes / 2 ** 30, 1), 'lean', lean, version)
log('LEAN_PATH', LEAN_PATH)

# --- tasks ---------------------------------------------------------------------------------------------------
tasks = []
for line in open(a.tasks):
    w = line.split()
    if len(w) >= 3 and not line.startswith('#'):
        tasks.append((w[0], w[1], w[2], float(w[3]) if len(w) > 3 else 0.0))
if a.only:
    keep = set(a.only.split(','))
    tasks = [t for t in tasks if t[0] in keep]
if a.limit:
    tasks = tasks[:a.limit]


def done(m):
    return os.path.exists(os.path.join(out, m + '.json'))


todo = [t for t in tasks if not done(t[0])]
log('tasks', len(tasks), 'to do', len(todo))

HDR_RE = re.compile(r'^\s*(module|prelude|(public\s+|meta\s+|private\s+)*import\b)')


def header_text(path):
    """The module's header: leading blank lines, comments, `module`, `prelude` and import lines. Streams the file,
    so the driver stays small (a forked child's peak RSS counts the parent's pages until exec)."""
    outl, in_block = [], 0
    for ln in open(path, encoding='utf-8', errors='replace'):
        ln = ln.rstrip('\n')
        s = ln.strip()
        if in_block:
            outl.append(ln)
            in_block += s.count('/-') - s.count('-/')
            continue
        if s == '' or s.startswith('--') or HDR_RE.match(ln):
            outl.append(ln)
            continue
        if s.startswith('/-'):
            outl.append(ln)
            in_block = s.count('/-') - s.count('-/')
            continue
        break
    return '\n'.join(outl) + '\n'


PROF_RE = re.compile(r'^\t(.+?) ([\d.]+)(m?s)$')
DECL_RE = re.compile(r'^(.+?) took ([\d.]+)(m?s)$')


def parse_profile(text):
    cum, decls, on = {}, [], False
    for ln in text.splitlines():
        if ln.startswith('cumulative profiling times'):
            on = True
            continue
        mm = PROF_RE.match(ln) if on else None
        if mm:
            cum[mm.group(1)] = round(float(mm.group(2)) / (1000 if mm.group(3) == 'ms' else 1), 4)
            continue
        md = DECL_RE.match(ln)
        if md:
            decls.append((round(float(md.group(2)) / (1000 if md.group(3) == 'ms' else 1), 3), md.group(1)[:300]))
    decls.sort(reverse=True)
    return cum, decls[:25]


def anon_kb(pid):
    try:
        with open('/proc/%d/status' % pid) as f:
            for ln in f:
                if ln.startswith('RssAnon:'):
                    return int(ln.split()[1])
    except OSError:
        pass
    return 0


class Run:
    """One lean process, pinned, polled without blocking; rusage from wait4."""

    def __init__(self, argv, cwd, cpuset, logpath):
        self.log = open(logpath, 'wb')
        env = dict(os.environ, LEAN_PATH=LEAN_PATH, LEAN_NUM_THREADS=str(len(cpuset)))
        self.t0 = time.monotonic()
        self.p = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=self.log,
                                  stderr=subprocess.STDOUT, start_new_session=True,
                                  preexec_fn=lambda: os.sched_setaffinity(0, cpuset))
        self.anon = 0
        self.res = None
        self.next_sample = 0.0

    def poll(self, now):
        if self.res is not None:
            return self.res
        pid, status, ru = os.wait4(self.p.pid, os.WNOHANG)
        if pid == 0:
            if now >= self.next_sample:
                self.anon = max(self.anon, anon_kb(self.p.pid))
                el = now - self.t0
                self.next_sample = now + (0.05 if el < 2 else 0.5 if el < 60 else 2.0)
            if now - self.t0 > a.timeout:
                os.killpg(self.p.pid, signal.SIGKILL)
            return None
        self.p.returncode = os.waitstatus_to_exitcode(status)
        self.log.close()
        self.res = dict(rc=self.p.returncode, wall=round(time.monotonic() - self.t0, 3),
                        user=round(ru.ru_utime, 3), sys=round(ru.ru_stime, 3), maxrss_kb=ru.ru_maxrss,
                        anon_peak_kb=self.anon, timed_out=(time.monotonic() - self.t0) > a.timeout)
        return self.res

    def anon_now(self):
        return anon_kb(self.p.pid) if self.res is None else 0


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def finish(rec, path_tmp):
    with open(path_tmp, 'w') as f:
        json.dump(rec, f, indent=0, sort_keys=True)
    os.replace(path_tmp, os.path.join(out, rec['module'] + '.json'))


class Task:
    def __init__(self, t, slot):
        self.m, self.rel, self.sha, self.prior = t
        self.slot = slot
        self.wd = os.path.join(a.work, 'm273_%s_%s_%d' % (job, self.m, os.getpid()))
        subprocess.run(['rm', '-rf', self.wd])
        os.makedirs(self.wd)
        self.rec = dict(module=self.m, path=self.rel, sha256=self.sha, prior_s=self.prior, host=host, job=job,
                        restart=restart, cpus=','.join(map(str, slot)), threads=len(slot), lean=version,
                        cpu_model=cpu_model(), started=time.strftime('%Y-%m-%dT%H:%M:%S'),
                        running_at_start=None, profile_flags=' '.join(prof))
        self.stage = None
        self.run = None
        self.src_path = os.path.join(cache, self.rel)
        try:
            sha = sha_file(self.src_path)
            self.rec['source_bytes'] = os.path.getsize(self.src_path)
        except OSError as e:
            self.fail('missing source: %s' % e)
            return
        if sha != self.sha:
            self.fail('source sha256 %s differs from the task list' % sha, status='mismatch')
            return
        if a.no_header:
            self.start_main()
        else:
            self.start_header()

    def fail(self, why, status='error'):
        self.rec.update(status=status, error=why)
        self.stage = 'done'

    def start_header(self):
        root = os.path.join(self.wd, 'hdr')
        p = os.path.join(root, self.rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w') as f:
            f.write(header_text(self.src_path))
        self.stage = 'header'
        self.run = Run([lean] + prof + opts + [self.rel], root, self.slot, os.path.join(self.wd, 'header.log'))

    def start_main(self):
        o = os.path.join(self.wd, 'o')
        os.makedirs(o, exist_ok=True)
        self.stage = 'main'
        self.run = Run([lean] + prof + opts + [self.rel, '-o', os.path.join(o, 'm.olean'),
                                               '-i', os.path.join(o, 'm.ilean'), '-c', os.path.join(o, 'm.c')],
                       cache, self.slot, os.path.join(self.wd, 'main.log'))

    def text(self, name, keep=12000):
        try:
            t = open(os.path.join(self.wd, name), 'rb').read().decode('utf-8', 'replace')
        except OSError:
            return ''
        return t

    def step(self, now):
        if self.stage == 'done':
            return True
        r = self.run.poll(now)
        if r is None:
            return False
        txt = self.text(self.stage + '.log')
        cum, decls = parse_profile(txt)
        r.update(profile=cum, slow_decls=decls,
                 output_tail=(txt[-4000:] if (r['rc'] != 0 or r['timed_out']) else txt[-600:]))
        self.rec[self.stage] = r
        if self.stage == 'header':
            if r['rc'] != 0:
                self.rec['header_note'] = 'import-only process failed; the main run goes on'
            self.start_main()
            return False
        o = os.path.join(self.wd, 'o')
        sizes = {}
        for dp, _, fs in os.walk(o):
            for f in fs:
                sizes[f] = os.path.getsize(os.path.join(dp, f))
        self.rec['outputs'] = sizes
        self.rec['status'] = 'timeout' if r['timed_out'] else ('ok' if r['rc'] == 0 else 'error')
        if self.rec['status'] == 'ok':
            # Faithfulness of the invocation: is the olean byte-identical to the one Lake wrote into the cache?
            mine = os.path.join(o, 'm.olean')
            theirs = os.path.join(cache, '.lake', 'build', 'lib', 'lean', self.rel[:-5] + '.olean')
            try:
                self.rec['olean_matches_cache'] = sha_file(mine) == sha_file(theirs)
            except OSError as e:
                self.rec['olean_matches_cache'] = 'unknown: %s' % e
        self.stage = 'done'
        return True

    def close(self, running):
        self.rec['finished'] = time.strftime('%Y-%m-%dT%H:%M:%S')
        self.rec['running_at_end'] = running
        finish(self.rec, os.path.join(out, '.tmp', '%s.%s.%d' % (self.m, host, os.getpid())))
        subprocess.run(['rm', '-rf', self.wd])


free = list(range(W))
active = {}
queue = list(todo)
memlog = open(os.path.join(out, 'mem_%s.tsv' % job), 'a', buffering=1)
last_mem = 0.0
held = False
while queue or active:
    now = time.monotonic()
    for k in list(active):
        t = active[k]
        if t.step(now):
            t.close(len(active))
            log('done', t.m, t.rec.get('status'), 'main wall', t.rec.get('main', {}).get('wall'),
                'cpu', round(t.rec.get('main', {}).get('user', 0) + t.rec.get('main', {}).get('sys', 0), 1),
                'maxrss GB', round(t.rec.get('main', {}).get('maxrss_kb', 0) / 2 ** 20, 2))
            del active[k]
            free.append(k)
    anon = sum(t.run.anon_now() for t in active.values() if t.run) * 1024
    if now - last_mem > 10:
        print('%d\t%d\t%.1f' % (time.time(), len(active), anon / 2 ** 30), file=memlog)
        last_mem = now
    while queue and free:
        if mem_bytes and active and anon > a.mem_frac * mem_bytes:
            if not held:
                log('memory guard: %.1f GB anonymous in %d running modules; holding new starts' %
                    (anon / 2 ** 30, len(active)))
                held = True
            break
        held = False
        k = free.pop(0)
        t = Task(queue.pop(0), slots[k])
        t.rec['running_at_start'] = len(active)
        active[k] = t
    time.sleep(0.05 if any(t.run and time.monotonic() - t.run.t0 < 2 for t in active.values()) else 0.3)

missing = [t[0] for t in tasks if not done(t[0])]
log('end; tasks', len(tasks), 'missing', len(missing), ' '.join(missing[:20]))
sys.exit(3 if missing else 0)
