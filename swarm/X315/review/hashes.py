"""Referee: every measured source hash in the stripped Slurm logs equals the committed file at the claimed revision."""
import hashlib, re, subprocess, sys
from pathlib import Path

def sha(rev, path):
    r = subprocess.run(["git", "show", f"{rev}:lean-pressure/{path}"], capture_output=True, check=True)
    return hashlib.sha256(r.stdout).hexdigest()

out = Path(sys.argv[1])
jobs = {  # log, orig rev, typed rev
    "bench_33812014.txt": ("9efd254", "2df7ddd"),
    "families_33815018.txt": ("9efd254", "2df7ddd"),
    "weights_33835183.txt": ("2df7ddd", "8ba1846"),
}
name_path = {"whole": "QS/Data/TransverseInvRawTangent.lean", "mid": "QS/Data/TransverseInvMid.lean"}
for log, (ro, rt) in jobs.items():
    print("==", log)
    for name, var, digest, rest in re.findall(r"^(\S+?)-(orig|typed|exp) ([0-9a-f]{64}) rc (\d+) .*$", (out / log).read_text(), re.M):
        if name in ("vW40", "defs"):
            print(f"  {name}-{var}: excerpt of RawTangent (not a committed file) {digest[:12]}")
            continue
        path = name_path.get(name, f"QS/Data/Transverse{name}.lean")
        rev = ro if var == "orig" else rt
        h = sha(rev, path)
        print(f"  {name}-{var} rc={rest} {path} @{rev}: {'MATCH' if h == digest else 'DIFFERENT ' + h[:12]}")
