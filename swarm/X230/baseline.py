"""Read baseline stage boundaries from fresh check.sh output and cgroup samples."""
import csv
import datetime as dt
import subprocess

from generate import scratch, work
from verify import require


def born(path):
    stamp = subprocess.check_output(["stat", "-c", "%w", path], text=True).strip()
    return dt.datetime.fromisoformat(stamp).timestamp()


def show():
    timing = scratch / 'stock.time'
    require('exit=0' in timing.read_text(), "need successful ordinary check")
    log = (scratch / 'stock.log').read_text()
    require(log.strip().endswith("PASS"), "missing PASS")
    print(timing.read_text().strip())
    for l in log.splitlines():
        if any(k in l for k in ("[sw]", "project files", "declarations checked",
                                 "  exit ", "  PASS", " 0 hits")):
            print(l)
    print((work / 'build.log').read_text().splitlines()[-1])
    print("Fresh-file boundaries, seconds (birth times, then mtime for output and end)")
    stages = [
        ("launcher", born(timing)), ("check directory", born(work)),
        ("mathlib.log", born(work / 'mathlib.log')),
        ("build.log", born(work / 'build.log')),
        ("Axioms.lean ready", (work / 'Axioms.lean').stat().st_mtime),
        ("axioms.out written", (work / 'axioms.out').stat().st_mtime),
        ("exit", timing.stat().st_mtime)]
    prev = stages[0][1]
    for label, t in stages:
        require(t >= prev, "requires fresh check directory and new stock.time")
        print(f"{label:20s} {t:.3f} {t-prev:9.3f}")
        prev = t
    watch = scratch / 'scope.csv'
    if not watch.exists() or not watch.stat().st_size:
        print("No fallback lane scope samples")
        return
    with watch.open() as f:
        rows = [{k: float(x) for k, x in r.items()} for r in csv.DictReader(f)]
    print("Cgroup samples, whole lane including observer. Deltas between nearest timestamps.")
    print("stage,delta_s,cpu_s,io_some_s,mem_some_s,cpu_some_s,major,refault_pages,steal_pages,"
          "max_current_MiB,max_anon_MiB,max_file_MiB,max_file_mapped_MiB,min_available_MiB")
    start = min(rows, key=lambda s: abs(s["epoch"] - stages[1][1]))
    for label, t in stages[2:]:
        end = min(rows, key=lambda s: abs(s["epoch"] - t))
        interval = [r for r in rows if start["epoch"] <= r["epoch"] <= end["epoch"]]
        print(label, "%.3f" % (end["epoch"]-start["epoch"]),
              *("%.3f" % ((end[k]-start[k])/1e6) for k in ["cpu_usec","io","memory","cpu_wait"]),
              *(int(end[k]-start[k]) for k in ["pgmajfault","refault","steal"]),
              *("%.1f" % (max(r[k] for r in interval)/2**20)
                for k in ["current","anon","file","file_mapped"]),
              "%.1f" % (min(r["avail"] for r in interval)/1024), sep=",")
        start = end
    print("max gap (s)", "%.3f" % max(y["epoch"]-x["epoch"] for x,y in zip(rows, rows[1:])))
    print("final sample precedes exit by %.3f s" % (timing.stat().st_mtime - rows[-1]["epoch"]))


if __name__ == "__main__":
    show()
