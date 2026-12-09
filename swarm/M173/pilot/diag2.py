"""M173 diagnostic: Bareiss in the kernel on the literal Sylvester matrix at w (from Python), at leading orders k."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen import header, lit_int, bareiss_py, sylv_py, OUT, ROOT

d = json.loads((ROOT / "scratch/M173/sylv/inputs.json").read_text())
fd = list(reversed(d["B"]["3P"])); gd = list(reversed(d["B"]["34"]))
w = int(sys.argv[1]); ks = [int(x) for x in sys.argv[2].split(",")]
mode = sys.argv[3] if len(sys.argv) > 3 else "full"
A = sylv_py(fd, gd, w)
out = [header(False)]
for k in ks:
    # a k x k matrix: the Sylvester matrix with rows/cols permuted? use the trailing-free random mix: rows i*47//k
    B = [r[:k] for r in A[:k]] if mode == "lead" else (A if mode == "full" else None)
    if mode == "scaled":
        import random
        random.seed(k)
        sh = int(sys.argv[5]) if len(sys.argv) > 5 else 0
        B = [[random.randint(-2**int(sys.argv[4]), 2**int(sys.argv[4])) << sh for _ in range(k)] for _ in range(k)]
    dd = bareiss_py(B)
    if dd is None:
        print("zero pivot at", k); continue
    rows = "[" + ", ".join("[" + ", ".join(lit_int(x) for x in r) + "]" for r in B) + "]"
    out.append(f"theorem b{k} : (Option.rec (motive := fun _ => Bool) false (fun v => intBeq v ({lit_int(dd)})) "
               f"(bareiss {k} (Int.ofNat 1) {rows})) = true := by decide +kernel")
out.append("end M173\n")
f = OUT / f"diag2_{mode}{'_'.join(sys.argv[4:])}.lean"
f.write_text("\n\n".join(out))
print(f)
