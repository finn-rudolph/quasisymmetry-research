"""Referee controls for M167 (written by the referee, not by the lane).

Reads the lane's generated A1L4_kernelrec.lean (core + data + theorems), keeps core and data, and replaces the
theorems by
  ctl_mid   : one coefficient in the middle of R3_H04 (chunk 17, term 100) changed by +1   -> checker false
  ctl_cof   : the exponent of u raised by 1 in the cofactor of R1_W12 (code + 2^32)          -> checker false
  ctl_carry : a FALSE identity t^234 * t^-6 - t^-15 * (t^-13 c) = 0 whose inputs pass `valid` and whose
              cofactor fields are below 256 (the generator's own assertion), but whose code product carries
              from the t field into the c field                                              -> checker TRUE
The first two show that the checker is sensitive away from the lane's control position (the first term of the first
operand). The third shows that `checkLin = true` implies the identity only if the cofactor fields are bounded so
that no product carries (here 250 + 10 = 260 >= 256); the kernel does not check cofactors.

Usage (repository root): python3 swarm/M167/review/controls.py <A1L4_kernelrec.lean> <out.lean>
"""
import re
import sys
from pathlib import Path

src, out = Path(sys.argv[1]), Path(sys.argv[2])
txt = src.read_text()
head, _, _ = txt.partition("def bump")
assert "theorem" not in head
# a modified copy of chunk R3_H04_17
m = re.search(r"noncomputable def R3_H04_17 : Poly :=\n  (\[.*?\])\n", head)
body = m.group(1)
terms = re.findall(r"\((Int\.ofNat|Int\.negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)", body)
k, a, code = terms[100]
c = int(a) if k == "Int.ofNat" else -int(a) - 1
c2 = c + 1
lit = f"Int.ofNat (nat_lit {c2})" if c2 >= 0 else f"Int.negSucc (nat_lit {-c2 - 1})"
old = f"({k} (nat_lit {a}), nat_lit {code})"
assert body.count(old) == 1
bad = body.replace(old, f"({lit}, nat_lit {code})")
nchunks = len(re.findall(r"noncomputable def R3_H04_\d+ : Poly", head))
flat = ", ".join(f"R3_H04_{i}" if i != 17 else "R3_H04_17bad" for i in range(nchunks))
thm = re.search(r"theorem A1L4_kernelrec_pass : checkLin (\d+) \[([^\]]*)\]\n  (.*?) = true := by decide \+kernel",
                txt, re.S)
G, plist, pairs = thm.group(1), thm.group(2), thm.group(3)
mid_pairs = pairs.replace("], R3_H04)", "], R3_H04bad)")
assert mid_pairs != pairs
cof_old = "nat_lit 1052945)], R1_W12)"
assert pairs.count(cof_old) == 1
cof_pairs = pairs.replace(cof_old, f"nat_lit {1052945 + 2 ** 32})], R1_W12)")
# the carry example: fields (t, c, d) at depth 1 hold e + 16
x = 10 + (16 << 8) + (16 << 16)          # X = t^-6
qc = 250 + (16 << 8) + (16 << 16)        # q = t^234 (field 250 < 256: passes gen.py's code() assertion)
y = 3 + (17 << 8) + (16 << 16)           # Y = t^-13 c
rc = 1 + (16 << 8) + (16 << 16)          # r = -t^-15
assert (qc + x) == (rc + y)              # the codes of q X and r Y coincide (carry from field t into field c)
parts = [
    head,
    f"noncomputable def R3_H04_17bad : Poly :=\n  {bad}\n",
    f"noncomputable def R3_H04bad : Poly := List.flatten [{flat}]\n",
    f"-- referee control: coefficient {c} -> {c2} at R3_H04 chunk 17, term 100 (code {code})",
    f"theorem ctl_mid : checkLin {G} [R4_H13, R3_H04bad, R1_W12, R0_Xi]\n  {mid_pairs} = false := by decide +kernel\n",
    "-- referee control: the cofactor of R1_W12 multiplied by u",
    f"theorem ctl_cof : checkLin {G} [{plist}]\n  {cof_pairs} = false := by decide +kernel\n",
    "-- referee: a false identity accepted because the product of codes carries (t^234 * t^-6 vs t^-28 * c)",
    f"theorem ctl_carry : checkLin {G} [[(Int.ofNat (nat_lit 1), nat_lit {x})], [(Int.ofNat (nat_lit 1), nat_lit {y})]]\n"
    f"  [([(Int.ofNat (nat_lit 1), nat_lit {qc})], [(Int.ofNat (nat_lit 1), nat_lit {x})]),\n"
    f"   ([(Int.negSucc (nat_lit 0), nat_lit {rc})], [(Int.ofNat (nat_lit 1), nat_lit {y})])] = true := by decide +kernel\n",
    "#print axioms ctl_mid",
    "#print axioms ctl_carry",
    "\nend M167\n",
]
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("\n".join(parts))
print(f"wrote {out}: chunk 17 term 100 coefficient {c} -> {c2}; {nchunks} chunks of R3_H04")
