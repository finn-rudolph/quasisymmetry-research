# Last updated 2026-11-18 22:43 by X37
"""Run one matched F4 probe and preserve its answer, memory and verbose trace."""
import argparse
import json
import threading
import time
from pathlib import Path
import os

from qslib.msolve import run_msolve
from trajectory import kernels, last_degree, steps

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("input", type=Path)
parser.add_argument("--sat", action="store_true")
parser.add_argument("--seconds", type=int, default=180)
parser.add_argument("--tag")
args = parser.parse_args()
tag = args.input.parent / (args.tag or args.input.stem)
log = tag.with_suffix(".log")
stop = threading.Event()
samples = []
main = threading.get_native_id()


def sample():
    children = Path(f"/proc/self/task/{main}/children")
    start = None
    while not stop.wait(0.5):
        for pid in children.read_text().split():
            try:
                if Path(f"/proc/{pid}/comm").read_text().strip() != "msolve":
                    continue
                if start is None:
                    start = time.monotonic()
                rss = int(Path(f"/proc/{pid}/statm").read_text().split()[1]) * os.sysconf("SC_PAGE_SIZE") // 1024
                samples.append([round(time.monotonic() - start, 2), rss])
            except (FileNotFoundError, ProcessLookupError):
                pass


worker = threading.Thread(target=sample, daemon=True)
worker.start()
try:
    result = run_msolve(args.input, str(tag) + ".out", timeout=args.seconds, mode="g2", threads=4,
                        verbose=2, linalg=2, max_pairs=2000, log_path=log,
                        extra_args=["-S"] if args.sat else [])
finally:
    stop.set()
    worker.join()
raw = log.read_text(errors="replace") if log.exists() else ""
data = dict(input=args.input.name, timeout=args.seconds, seconds=round(result.seconds, 3),
            peak_kib=result.max_rss_kb, returncode=result.returncode, status=result.answer.status,
            reason=result.answer.reason, variables=result.answer.variables, command=result.command,
            address_space_bytes=result.rlimit_as, samples=samples, steps=steps(raw),
            last_degree=last_degree(raw), kernels=kernels(raw))
Path(str(tag) + ".probe.json").write_text(json.dumps(data, indent=1) + "\n")
summary = {k:v for k,v in data.items() if k not in ("samples","command","steps","kernels")}
print(json.dumps(summary), flush=True)
print("Last solver lines:", "\n".join(raw.splitlines()[-8:])[:2000], flush=True)
