"""Run a Singular file through qslib.singular.run (fail closed); print its output, elapsed time, and ok.

usage: swarm/sw run M119 swarm/M119/review/run_sing.py FILE [timeout_s]   (exit 3 if the run is not ok)
"""
import sys, time
from pathlib import Path
from qslib import singular
path = sys.argv[1]
timeout = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
t = time.time()
r = singular.run(Path(path).read_text(), timeout=timeout)
print(r.output)
if not r.ok: print("[run_sing] reason:", r.reason, r.error_lines, r.fatal_lines)
print(f'[run_sing] {path}: ok={r.ok}, {time.time() - t:.1f} s, peak RSS {r.peak_rss_kb} kB', flush=True)
sys.exit(0 if r.ok else 3)
