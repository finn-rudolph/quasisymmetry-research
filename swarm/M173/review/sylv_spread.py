"""M173 referee: is the hash pitfall the cause of the unfinished exact Bareiss on M152's Sylvester matrix (order 47,
w = 1)? The same matrix with every nonzero entry e replaced by e + o (o a random odd 64-bit number, same zero pattern):
the same order, entry sizes and zero pattern, but intermediates with spread low 64 bits. Run with the lane's own
`bareiss` (swarm/M173/pilot/core_det.lean, inlined as the lane's generator does). Also prints the fraction of the nonzero
Bareiss intermediates that are 0 mod 2^64 for both matrices (the lane's figure: 98 % for the original).
Writes scratch/M173R/sylv_spread.lean.
usage: swarm/sw run M173 swarm/M173/review/sylv_spread.py
"""
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.set_int_max_str_digits(0)
d = json.loads((ROOT / "scratch/M173/sylv/inputs.json").read_text())
fd = list(reversed(d["B"]["3P"]))
gd = list(reversed(d["B"]["34"]))


def sylv(w):
    fa = [sum(c * w ** e for e, c in enumerate(co)) for co in fd]
    gb = [sum(c * w ** e for e, c in enumerate(co)) for co in gd]
    m, n = len(fd) - 1, len(gd) - 1
    return [[0] * r + fa + [0] * (n - 1 - r) for r in range(n)] + [[0] * r + gb + [0] * (m - 1 - r) for r in range(m)]


def bareiss(A):
    A = [r[:] for r in A]
    n, dd, zero, tot = len(A), 1, 0, 0
    for k in range(n):
        a = A[k][k]
        if a == 0:
            return None, 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (a * A[i][j] - A[i][k] * A[k][j]) // dd
                tot += 1
                tot -= A[i][j] == 0
                zero += A[i][j] != 0 and A[i][j] % 2 ** 64 == 0
        dd = a
    return dd, zero / tot


A = sylv(1)
random.seed(47)
Ap = [[x + (random.getrandbits(64) | 1) if x else 0 for x in r] for r in A]
for name, M in (("original", A), ("spread", Ap)):
    det, frac = bareiss(M)
    print(f"{name}: order {len(M)}, det {'None (zero pivot)' if det is None else f'{abs(det).bit_length()} bits'}, "
          f"nonzero intermediates 0 mod 2^64: {frac:.3f}")
det, _ = bareiss(Ap)
assert det is not None


def lit_int(z):
    return f"Int.ofNat (nat_lit {z})" if z >= 0 else f"Int.negSucc (nat_lit {-z - 1})"


core = (ROOT / "swarm/M173/pilot/core_det.lean").read_text().replace("end M173\n", "")
rows = "[" + ", ".join("[" + ", ".join(lit_int(x) for x in r) + "]" for r in Ap) + "]"
out = [core, "set_option profiler true\nset_option Elab.async false",
       f"theorem spread47 : (Option.rec (motive := fun _ => Bool) false (fun v => intBeq v ({lit_int(det)})) "
       f"(bareiss {len(Ap)} (Int.ofNat 1) {rows})) = true := by decide +kernel", "end M173\n"]
f = ROOT / "scratch/M173R/sylv_spread.lean"
f.write_text("\n\n".join(out))
print(f, f.stat().st_size)
