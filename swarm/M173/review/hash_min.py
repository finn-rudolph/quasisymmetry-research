"""M173 referee: a minimal, independent test of the kernel hash pitfall (core Lean only, no lane code).

The same kernel computation, sum_i x_i * y over N literals x_i of about 128 bits, for four families of x_i that
differ only in their low 64 bits (the high 64 bits are the same random numbers in every family):
  S    low 64 bits random                       (control)
  Z32  low 32 bits zero, bits 32-63 random       (does the hash see all 64 bits?)
  Z    low 64 bits zero                          (2-adic content >= 64)
  C    low 64 bits one fixed odd constant         (equal low 64 bits without any 2-adic content)
If the slowdown comes from hashing a Nat literal by its low 64 bits, Z and C are slow (quadratic in N) and S, Z32 are
fast; if it came from trailing zeros (GMP), Z and Z32 would be slow and C fast.
Writes scratch/M173R/hmin_<family>.lean with one theorem per N.
usage: swarm/sw run M173 swarm/M173/review/hash_min.py
"""
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "scratch/M173R"
OUT.mkdir(parents=True, exist_ok=True)
NS = [2000, 4000, 8000, 16000]
CH = 250

random.seed(173)
NMAX = max(NS)
HIGH = [random.getrandbits(64) | (1 << 63) for _ in range(NMAX)]
LOWS = {
    "S": [random.getrandbits(64) for _ in range(NMAX)],
    "Z32": [random.getrandbits(32) << 32 for _ in range(NMAX)],
    "Z": [0] * NMAX,
    "C": [0x9E3779B97F4A7C15] * NMAX,
}
Y = random.getrandbits(100) | 1

HEAD = """set_option autoImplicit false
set_option profiler true
set_option profiler.threshold 1
set_option Elab.async false
namespace R173

/-- sum over the chunks of x * y (lazy, as the kernel evaluates it). -/
noncomputable def sumP (y : Nat) (xs : List (List Nat)) : Nat :=
  List.rec (motive := fun _ => Nat) 0
    (fun ch _ r => List.rec (motive := fun _ => Nat) r (fun x _ r' => Nat.add (Nat.mul x y) r') ch) xs
"""

for fam, lows in LOWS.items():
    out = [HEAD]
    for n in NS:
        xs = [(HIGH[i] << 64) | lows[i] for i in range(n)]
        assert len(set(xs)) == n
        names = []
        for c in range(0, n, CH):
            nm = f"x{n}_{c // CH}"
            out.append(f"noncomputable def {nm} : List Nat := [{', '.join(f'nat_lit {x}' for x in xs[c:c + CH])}]")
            names.append(nm)
        out.append(f"noncomputable def xs{n} : List (List Nat) := [{', '.join(names)}]")
        tot = sum(x * Y for x in xs)
        out.append(f"theorem t{n} : Nat.beq (sumP (nat_lit {Y}) xs{n}) (nat_lit {tot}) = true := by decide +kernel")
    out.append("end R173\n")
    f = OUT / f"hmin_{fam}.lean"
    f.write_text("\n\n".join(out))
    classes = len({x % 2 ** 64 for x in [(HIGH[i] << 64) | lows[i] for i in range(NMAX)]})
    print(f, f.stat().st_size, f"low-64 classes among the {NMAX} literals: {classes}")
