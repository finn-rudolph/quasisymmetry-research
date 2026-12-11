"""Check the current local Lake artifact of each of the 250 named X118 proof modules.

From lean/ use lake env python3 ../swarm/X134/cluster/inventory.py <output.tsv>.
A missing or stale artifact is reported separately from any actual kernel failure.
"""
import csv
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[3]
lean = root / "lean"
files = lean / ".lake/build/lib/lean/QS/Proofs"
with (root / "swarm/X118/statement_changes.tsv").open() as source:
    names = [r[0] for r in list(csv.reader(source, delimiter="\t"))[1:]]
assert len(names) == len(set(names)) == 250
with Path(sys.argv[1]).open("w") as output:
    writer = csv.writer(output, delimiter="\t", lineterminator="\n")
    writer.writerow(["QS proposition", "local Lake artifact", "verification"])
    for name in names:
        if (files / (name + ".olean")).is_file():
            mod = "QS.Proofs." + name
            result = subprocess.run(["lake", "build", "--no-build", mod], cwd=lean,
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            status = "current" if result.returncode == 0 else "needs build"
            evidence = f"lake build --no-build {mod} exit {result.returncode}"
        else:
            status, evidence = "missing", "No local proof module"
        writer.writerow([name, status, evidence])
        output.flush()
