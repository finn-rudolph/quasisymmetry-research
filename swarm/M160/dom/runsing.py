"""Run a Singular script fail-closed (qslib.singular.run) and print its output. Usage: runsing.py FILE [timeout]."""
import sys
from pathlib import Path
from qslib import singular
src = Path(sys.argv[1]).read_text()
res = singular.run(src, timeout=int(sys.argv[2]) if len(sys.argv) > 2 else 600, max_rss_gb=1.5, cores="8-11")
print(res.summary())
print(res.output)
if not res.ok:
    print("FAILED", res.reason, res.error_lines[:5])
    raise SystemExit(3)
