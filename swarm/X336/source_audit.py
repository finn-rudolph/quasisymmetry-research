"""Run the two source checks from check.py without starting a full Lake build."""
from pathlib import Path
import sys

project = Path("lean-pressure")
sys.path.insert(0, str(project))
import check

files = check.project_files(project)
rows, problems = check.read_register(project)
frozen = {name: row["sha"] for name, row in rows.items() if row["state"] == "frozen"}
for name, digest in frozen.items():
    if not (project / name).is_file() or check.sha256(project / name) != digest:
        problems.append(f"Frozen file missing or changed: {name}")
for name in files:
    if check.dir_class(name) in check.REGISTERED and name not in rows:
        problems.append(f"Missing register entry: {name}")
print(f"{len(files)} Lean files, {len(rows)} rows, {len(frozen)} frozen, {len(problems)} register/hash problems",
      flush=True)
hits = check.forbidden(project, files)
print(f"{len(hits)} forbidden constructs")
sys.exit(check.report(problems + hits, []))
