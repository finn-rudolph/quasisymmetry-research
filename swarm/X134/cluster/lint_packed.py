"""Emit a native probe for the salted block payloads of selected compiled witness modules.

Run from the checkout root with swarm/sw run X134. Then run the generated file
with swarm/sw lean X134 lake env lean scratch/X134/LintPacked.lean and run
swarm/M173/review/lint64.py over lean/scratch/X134/packed.json.
"""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[3]
data = root / "lean/QS/Data"
scratch = root / "lean/scratch/X134"
scratch.mkdir(exist_ok=True, parents=True)
modules = sys.argv[1:]
if not modules:
    modules = [f"M152CurveIiAlt2SeriesR0XiReplay{i}" for i in range(4)]
    modules += [f"M155Alt1R2SqrtFiniteW0p1SeriesW11Replay{i}" for i in range(2)]
imports = []
tables = []
for mod in modules:
    src = (data / (mod + ".lean")).read_text()
    imports += [f"import QS.Data.{mod}", f"meta import QS.Data.{mod}"]
    if mod.startswith("NZeroC1Deriv"):
        assert "def value : CPoly" in src, mod
        tables.append(f"(QS.Cert.DerivReplay.pack QS.Cert.Data.{mod}.value).map (·.2.2.2)")
        continue
    names = re.findall(r"^def (\w+) : Window := (Series(?:Wide)?Witness)\.unpack", src, re.M)
    assert names, mod
    tables += [f"payloads ({codec}.pack QS.Cert.Data.{mod}.{name})" for name, codec in names]
functions = """open QS.Cert.Place
def payloads (w : SeriesWitness.Packed) : List Nat :=
  w.2.flatMap fun t => t.2.2.map fun b => b.2.2.2
"""
body = "def allPayloads : List Nat := List.flatten [\n  " + ",\n  ".join(tables) + "]\n"
write = '#eval IO.FS.writeFile "scratch/X134/packed.json" ("[" ++ String.intercalate "," (allPayloads.map toString) ++ "]")\n'
(scratch / "LintPacked.lean").write_text("module\n" + "\n".join(imports) + "\n" + functions + body + write)
print(f"selected {len(tables)} witness tables from {len(modules)} data modules")
