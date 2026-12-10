"""M177 probe (not a certificate): the cost of form 8a's head check and packing on N = 0 C3's order-560 minor,
direction (1,3,5) (M173's export scratch/M173/minors/minor560_135.json, sha256 983cb55988c1..., copied from the main
checkout's scratch). Writes four temporary modules lean/QS/Data/TmpM177Pack{0..3}.lean (one def per row; never
commit them, delete them after the run) and lean/scratch/M177_pack560.lean (not in git).
Run: swarm/sw run M177 swarm/M177/probe/pack560_probe.py;
swarm/sw lean M177 lake build QS.Data.TmpM177Pack0 QS.Data.TmpM177Pack1 QS.Data.TmpM177Pack2 QS.Data.TmpM177Pack3;
swarm/sw lean M177 lake env /usr/bin/time -v lean scratch/M177_pack560.lean; rm lean/QS/Data/TmpM177Pack*.lean
"""
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("ced", ROOT / "lean/gen/cert_elim_det.py")
ced = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ced)
src = ROOT / "scratch/M173/minors/minor560_135.json"
assert hashlib.sha256(src.read_bytes()).hexdigest().startswith("983cb55988c1"), "not M173's minor560_135.json"
d = json.loads(src.read_text())
A, N = d["matrix"], d["order"]
rows = [[(j, int(x)) for j, x in enumerate(r) if x] for r in A]
c = dict(p=65521, ncols=N, rows=rows, rowSel=list(range(N)), omitCols=[], cps=[])
assert ced.minor_head(c) and len(ced.pack_minor(c)) == N
parts = [rows[i:i + 140] for i in range(0, N, 140)]
names = []
for k, part in enumerate(parts):
    name = f"TmpM177Pack{k}"
    names.append(name)
    defs = [f"def r{k}_{i} : List (ℕ × ℤ) :=\n  [" + ", ".join(f"(nat_lit {j}, {ced.zlit(v)})" for j, v in r) + "]\n"
            for i, r in enumerate(part)]
    body = ("module\n\npublic import QS.Defs.CertMinor\n\n@[expose] public section\n\nnamespace QS.TmpM177\n\n"
            "noncomputable section\n\n" + "\n".join(defs) + f"\ndef part{k} : List (List (ℕ × ℤ)) := ["
            + ", ".join(f"r{k}_{i}" for i in range(len(part))) + "]\n\nend\n\nend QS.TmpM177\n")
    (ROOT / f"lean/QS/Data/{name}.lean").write_text(body)
L = ["module", "", *[f"import QS.Data.{n}" for n in names], "", "open QS.Cert QS.TmpM177", "",
     "set_option profiler true", "set_option profiler.threshold 100", "", "noncomputable section", "",
     f"def m560 : MinorCert where\n  p := 65521\n  ncols := {N}\n  rows := part0 ++ part1 ++ part2 ++ part3\n"
     f"  rowSel := List.range {N}\n  omitCols := []\n  cps := []\n", "end", "",
     "theorem head560 : minorHead m560 = true := by decide +kernel",
     "theorem pack560 : (Option.rec (motive := fun _ => Bool) false (fun l => Nat.beq (ModArith.lenL l) 560) "
     "(packMinor m560)) = true := by decide +kernel"]
(ROOT / "lean/scratch/M177_pack560.lean").write_text("\n".join(L) + "\n")
print("nonzeros", sum(len(r) for r in rows), names)
