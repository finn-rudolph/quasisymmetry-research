"""M173: diagnostic ladder for the kernel cores (random small matrices): Bareiss and mod-p elimination at n = 4..k."""
import random
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen import header, lit_int, bareiss_py, OUT

random.seed(1)
sizes = [int(x) for x in sys.argv[2].split(",")]
kind = sys.argv[1]
out = [header(False)]
for n in sizes:
    while True:
        A = [[random.randint(-50, 50) for _ in range(n)] for _ in range(n)]
        d = bareiss_py(A)
        if d:
            break
    rows = "[" + ", ".join("[" + ", ".join(lit_int(x) for x in r) + "]" for r in A) + "]"
    if kind == "bareiss":
        out.append(f"theorem b{n} : (Option.rec (motive := fun _ => Bool) false (fun v => intBeq v ({lit_int(d)})) "
                   f"(bareiss {n} (Int.ofNat 1) {rows})) = true := by decide +kernel")
    else:
        sp = "[" + ", ".join("[" + ", ".join(f"(nat_lit {j}, {lit_int(x)})" for j, x in enumerate(r) if x) + "]" for r in A) + "]"
        out.append(f"theorem m{n} : nonsingModP 65521 {n} {sp} = {'true' if d % 65521 else 'false'} := by decide +kernel")
out.append("end M173\n")
f = OUT / f"diag_{kind}.lean"
f.write_text("\n\n".join(out))
print(f)
