"""Sample only our run's descendants. Called by measure.sh through swarm/sw run."""
import csv
import os
import sys
import time
from pathlib import Path


def process_dir(pid):
    return Path('/proc') / str(pid)


def data(path):
    fields = (line.split() for line in path.read_text().splitlines())
    return {p[0].rstrip(':'): int(p[1]) for p in fields if len(p) >= 2 and p[1].isdecimal()}


def stat(path):
    return (path / 'stat').read_text().rsplit(')', 1)[1].split()


def visit(root):
    todo = [root]
    seen = set()
    while todo:
        path = todo.pop()
        if path in seen:
            continue
        seen.add(path)
        try:
            for f in path.glob("task/*/children"):
                todo.extend(map(process_dir, f.read_text().split()))
            cmd = (path / 'cmdline').read_bytes().replace(b'\0', b' ').decode()
            name = (path / 'comm').read_text().strip()
            if name == 'lean':
                if 'Axioms.lean' in cmd or 'scratch/X230/' in cmd:
                    yield 'audit', path
            elif name == 'lake':
                if '--no-build' in cmd:
                    yield 'mathlib', path
                elif 'build' in cmd:
                    yield 'build', path
                elif 'env' in cmd:
                    yield 'env', path
            elif name.startswith('python') and 'check.py' in cmd:
                yield 'check', path
            elif name == 'flock':
                yield 'lock', path
            elif name == 'timeout':
                yield 'timeout', path
        except (FileNotFoundError, ProcessLookupError):
            continue


def sample(kind, path):
    f = stat(path)
    ticks = os.sysconf("SC_CLK_TCK")
    status = data(path / 'status')
    io = data(path / 'io')
    now = time.clock_gettime(time.CLOCK_BOOTTIME)
    row = dict(sec=f"{now:.3f}", mono=f"{time.monotonic():.3f}", kind=kind, pid=path.name,
               start=f"{int(f[19])/ticks:.3f}", cpu=f"{(int(f[11])+int(f[12]))/ticks:.2f}",
               minflt=f[7], majflt=f[9], read=io['read_bytes'],
               **{key: status.get(key, 0) for key in ['VmSize','VmHWM','VmRSS','RssAnon','RssFile']})
    if kind == 'audit':
        cg = Path('/sys/fs/cgroup' + (path / 'cgroup').read_text().strip().split('::')[1])
        mem = data(cg / 'memory.stat')
        row.update(refault=mem['workingset_refault_file'], steal=mem['pgsteal'],
                   cgbytes=int((cg / 'memory.current').read_text()),
                   cgfile=mem['file'], avail=data(Path('/proc/meminfo'))['MemAvailable'])
        for resource in ['io', 'memory', 'cpu']:
            row['cpu_wait' if resource == 'cpu' else resource] = (cg / (resource+'.pressure')).read_text().splitlines()[0].split('total=')[1]
    return row


def main():
    root = process_dir(sys.argv[1])
    try:
        start = stat(root)[19]
    except FileNotFoundError:
        print('process gone at observer startup', file=sys.stderr)
        return 3
    out = csv.DictWriter(sys.stdout, fieldnames=(
        "sec mono kind pid start cpu minflt majflt read VmSize VmHWM VmRSS RssAnon RssFile "
        "refault steal cgbytes cgfile avail io memory cpu_wait").split())
    out.writeheader()
    deadline = time.monotonic() + 3590
    while time.monotonic() < deadline:
        try:
            if stat(root)[19] != start or stat(root)[0] == 'Z':
                return 0
        except (FileNotFoundError, ProcessLookupError):
            return 0
        for kind, path in visit(root):
            try:
                out.writerow(sample(kind, path))
            except (FileNotFoundError, ProcessLookupError):
                pass
        sys.stdout.flush()
        time.sleep(.2)
    print('observer timed out', file=sys.stderr)
    return 3


if __name__ == '__main__':
    sys.exit(main())
