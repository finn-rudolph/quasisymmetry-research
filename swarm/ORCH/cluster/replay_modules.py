"""The scheduler of replay_modules.sh: python3 replay_modules.py <QS source directory> <modules.tsv> <peaks.tsv>...

Runs `leanchecker <module>` for every source file, the largest first, within REPLAY_GB (default: the job's memory less
40 GB for the copies and the page cache) and REPLAY_JOBS processes. leanchecker also takes the modules below a name
(QS.A includes QS.A.B), which the estimate adds up.
"""
import os
import subprocess
import sys
import tempfile
import time
from collections import defaultdict
from pathlib import Path

root, results, samples = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
modules = {".".join(p.relative_to(root.parent).with_suffix("").parts) for p in root.rglob("*.lean")}
peak = defaultdict(float)  # GiB
for name in samples:
    for line in open(name):
        fields = line.rstrip("\n").split("\t")
        if len(fields) == 6 and fields[5].isdigit():
            module = fields[1].removesuffix(".lean").replace("/", ".")
            peak[module] = max(peak[module], int(fields[5]) / 2**20)
budget = float(os.environ.get("REPLAY_GB") or int(os.environ["SLURM_MEM_PER_NODE"]) / 1024 - 40)
workers = int(os.environ.get("REPLAY_JOBS") or os.environ.get("SLURM_CPUS_PER_TASK", 1))
# a module the 20 s samples never saw was built in less than that
need = {m: min(budget, sum(max(4.0, 1.1 * peak[n]) for n in modules if n == m or n.startswith(m + ".")))
        for m in modules}
passed = set()
if results.exists():
    passed = {f[0] for f in (line.split("\t") for line in open(results)) if len(f) == 4 and f[1] == "0"}
queue = sorted(modules - passed, key=lambda m: (-need[m], m))
print(f"{len(modules)} modules, {len(modules & passed)} passed before, {budget:.0f} GiB, {workers} at a time", flush=True)

running, failed, start, told = {}, [], time.time(), time.time()
while queue or running:
    free = budget - sum(need[m] for m, *_ in running.values())
    while len(running) < workers and (fit := next((m for m in queue if need[m] <= free), None)):
        queue.remove(fit)
        free -= need[fit]
        log = tempfile.TemporaryFile()
        process = subprocess.Popen(["leanchecker", fit], stdout=log, stderr=subprocess.STDOUT,
                                   env={**os.environ, "LEAN_NUM_THREADS": "2"})
        running[process.pid] = (fit, time.time(), log, process)
    pid, status, usage = os.wait4(-1, 0)
    module, begun, log, process = running.pop(pid)
    code = process.returncode = os.waitstatus_to_exitcode(status)
    with open(results, "a") as f:
        f.write(f"{module}\t{code}\t{time.time() - begun:.0f}\t{usage.ru_maxrss / 2**20:.1f}\n")
    if code:
        failed.append(module)
        log.seek(0)
        print(f"NOT PASSED {module}, exit {code}: {log.read()[-1500:].decode(errors='replace')}", flush=True)
    log.close()
    if time.time() - told > 600:
        told = time.time()
        print(f"{(told - start) / 60:.0f} min: {len(queue)} waiting, {len(failed)} not passed, running: "
              + ", ".join(m for m, *_ in running.values()), flush=True)
print(f"REPLAY: {len(modules) - len(failed)} of {len(modules)} modules passed, {(time.time() - start) / 60:.0f} min")
sys.exit(bool(failed))
