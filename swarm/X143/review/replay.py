"""Run via swarm/sw run X143 swarm/X143/review/replay.py."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import subprocess
import sys
import time

def main():
    here = Path(__file__).resolve().parent
    with TemporaryDirectory(dir=here) as tmp:
        for name in ("ninth", "corner", "laurent", "trace"):
            shutil.copyfile(here.parent / (name+".py"), Path(tmp) / (name+".py"))
        for key in ("ninth","corner","linear","control","mixed","ellipse"):
            cmd = [key+".py"] if key in ("ninth","corner") else ["trace.py",key,"10"]
            start = time.monotonic()
            out = subprocess.check_output([sys.executable,"-B",*cmd],cwd=tmp)
            elapsed = time.monotonic()-start
            if out != (here.parent / (key+".txt")).read_bytes():
                raise ValueError(f"{key}: saved output differs")
            print(*cmd, "matched", key+".txt", "%.2f s" % elapsed,flush=True)
if __name__ == "__main__":
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
