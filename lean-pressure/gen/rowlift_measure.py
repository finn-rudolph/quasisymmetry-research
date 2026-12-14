"""M200. Run one command and report wall time, CPU time, peak resident memory and peak virtual address space.

    rowlift_measure.py [--cwd DIR] [--label LABEL] [--log FILE] -- COMMAND [ARGS ...]

- wall: elapsed time; CPU: user + system time of the command and its waited-for descendants (`wait4`);
- peak RSS: `ru_maxrss` of `wait4` (the largest resident set of the command or a descendant);
- peak VM: the largest `VmPeak` (peak virtual address space) of the command's process tree, read from
  `/proc/<pid>/status` every 20 ms while it runs (a sample: a peak reached between two samples or in the last
  20 ms can be missed, so it is a lower bound), with the largest sampled `VmHWM` (peak RSS) next to it.
- context: major page faults (`ru_majflt`), and at the start the memory pressure of the machine
  (`/proc/pressure/memory`, `some avg10`) and the use of `swarm.slice` (all agents' runs) against its cap, since a
  slice at its cap reclaims page cache (the mapped `.olean` files) and inflates system time and wall time.
Under an address-space cap (`ulimit -v`, as in `swarm/sw run` without a systemd scope) the cap applies to VM,
not to RSS: a process can fail with a small RSS when its reservations reach the cap.

`rowlift_measure.py --summary LOG` groups the lines of a log by label (without a trailing `round N`/`run N`) and
prints the median and the range of wall, CPU, peak RSS and peak VM per group.

Lean runs through `swarm/sw lean-pressure <ID> lake env python3 gen/rowlift_measure.py -- lean ...`; Python and the
kernels through `swarm/sw run <ID> lean-pressure/gen/rowlift_measure.py -- ...`. Exit status: the command's.
"""
import os
import subprocess
import sys
import time


def tree(pid):
    out, todo = [], [pid]
    while todo:
        p = todo.pop()
        out.append(p)
        try:
            for t in os.listdir(f"/proc/{p}/task"):
                with open(f"/proc/{p}/task/{t}/children") as f:
                    todo += [int(c) for c in f.read().split()]
        except OSError:
            pass
    return out


def status(pid):
    vals = {}
    try:
        with open(f"/proc/{pid}/status") as f:
            for line in f:
                if line.startswith(("VmPeak:", "VmHWM:")):
                    k, v = line.split(":")
                    vals[k] = int(v.split()[0])
    except OSError:
        pass
    return vals


def context():
    out = []
    try:
        with open("/proc/pressure/memory") as f:
            out.append("mem pressure some avg10 " + f.readline().split()[1].split("=")[1] + "%")
    except OSError:
        pass
    try:
        with open("/proc/self/cgroup") as f:
            cg = f.read().split("::", 1)[1].strip()
        if "/swarm.slice/" in cg:
            sl = "/sys/fs/cgroup" + cg.split("/swarm.slice/")[0] + "/swarm.slice"
            cur = int(open(sl + "/memory.current").read())
            mx = open(sl + "/memory.max").read().strip()
            out.append(f"swarm.slice {cur / 1e9:.2f} GB of " + (f"{int(mx) / 1e9:.2f} GB" if mx.isdigit() else mx))
    except (OSError, IndexError, ValueError):
        pass
    return ", ".join(out)


def summary(log):
    import re
    import statistics
    pat = re.compile(r"MEASURE (.*?)(?: (?:round|run) \d+)?: exit (-?\d+), wall ([\d.]+) s, cpu ([\d.]+) s .*?"
                     r"peak RSS ([\d.]+) GB, peak VM ([\d.]+) GB")
    groups = {}
    for line in open(log):
        m = pat.match(line)
        if m:
            groups.setdefault(m[1], []).append((int(m[2]), *map(float, m.group(3, 4, 5, 6))))
    print(f"{'label':58s} n  {'wall s (median, range)':24s} {'cpu s':24s} {'peak RSS GB':20s} peak VM GB")
    for k, v in groups.items():
        cols = []
        for i in (1, 2, 3, 4):
            xs = [r[i] for r in v]
            fmt = "{:.2f}" if i < 3 else "{:.2f}"
            cols.append(f"{fmt.format(statistics.median(xs))} ({fmt.format(min(xs))}-{fmt.format(max(xs))})")
        bad = sum(1 for r in v if r[0] != 0)
        print(f"{k:58s} {len(v)}  {cols[0]:24s} {cols[1]:24s} {cols[2]:20s} {cols[3]}" + (f"  {bad} FAILED" if bad else ""))


def main():
    argv = sys.argv[1:]
    if argv and argv[0] == "--summary":
        summary(argv[1])
        return
    cwd, label, log = None, "", None
    while argv and argv[0] != "--":
        k = argv.pop(0)
        if k == "--cwd":
            cwd = argv.pop(0)
        elif k == "--label":
            label = argv.pop(0)
        elif k == "--log":
            log = argv.pop(0)
        else:
            sys.exit(f"unknown option {k}")
    cmd = argv[1:]
    if cmd and cmd[0] == "python3":
        cmd[0] = sys.executable
    ctx = context()
    t0 = time.time()
    p = subprocess.Popen(cmd, cwd=cwd)
    vm = hwm = 0
    while True:
        r = os.wait4(p.pid, os.WNOHANG)
        if r[0] == p.pid:
            _, st, ru = r
            break
        for q in tree(p.pid):
            s = status(q)
            vm = max(vm, s.get("VmPeak", 0))
            hwm = max(hwm, s.get("VmHWM", 0))
        time.sleep(0.02)
    wall = time.time() - t0
    rc = os.waitstatus_to_exitcode(st)
    line = (f"MEASURE {label or os.path.basename(cmd[0])}: exit {rc}, wall {wall:.2f} s, cpu {ru.ru_utime + ru.ru_stime:.2f} s "
            f"(user {ru.ru_utime:.2f}, sys {ru.ru_stime:.2f}), peak RSS {ru.ru_maxrss / 1e6:.3f} GB, "
            f"peak VM {vm / 1e6:.3f} GB (sampled; sampled peak RSS {hwm / 1e6:.3f} GB), major faults {ru.ru_majflt}; "
            f"at start: {ctx}")
    print(line, file=sys.stderr, flush=True)
    if log:
        with open(log, "a") as f:
            f.write(line + "\n")
    sys.exit(rc)


if __name__ == "__main__":
    main()
