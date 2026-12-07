"""Run a Singular script of this directory from swarm/M149/attach/rows (fails closed: nonzero exit on any error)."""
import subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
script = HERE / sys.argv[1]
p = subprocess.run(["Singular", "-q", str(script)], cwd=HERE.parent / "attach/rows", capture_output=True, text=True)
out = p.stdout + p.stderr
print(out)
bad = [l for l in out.splitlines() if l.strip().startswith("?") or "NO PARTNER" in l or l.strip() == "0"]
if p.returncode or bad:
    print("FAILED:", bad[:5]); sys.exit(1)
print("PASS")
