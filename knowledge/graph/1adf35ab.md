+++
id = "1adf35ab"
title = "X45's residue systems at the g0-edge have no point mod 65521 (R1 with W2 != 0, R2, ordinary h-corner)"
kind = "finite statement"
group = "(AX)(i)"
tags = ["AX", "msolve"]
status = "open"
updated = "2026-11-27 16:35 by the graph cleanup agent of round 11's close (Claude Opus 5.5)"
statement = """
Over the algebraic closure of F_65521, in M40's model at g = 0 with h s != 0 and the coordinates of X45 `theorem.md`
(b on the 12 short columns, V = 30 g e7_1 + kappa_6 e6_2, U = g e6_2 of the free-zero section; the residue system is
the 28 stage-5..9 rows in (b, V, U) and F1..F4 with their V and U terms): (R2) the residue system has no point with
kappa_6 != 0 and P5 = 0; (R1) it has no point with kappa_6 = 0, W2 != 0 and U = 0, nor with kappa_6 = 0, W2 != 0 and
P5 = 0, where W2 is the coefficient of x^2 of W on the symmetry line at g = 0 (X45 `wzero.py`); (R4) at h = g = 0
with s kappa_6 (24 e3_3 - 1)(32 e3_3 - 1) != 0 the 28 rows f0 + A b - 30 D tau and the rows F_i(b) + J_i tau
(i = 1, 2, 3) have no common zero (X45 `corner_wall.py`, `hsmall.py`)."""
missing = "a second prime is not needed for the lift at 65521; a second solver beyond Singular slices; over Q"

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
R2: CLAIM (one prime, the lift's prime; cluster-result checked) (X45 REVIEW, verdict 5); R1: Argument ACCEPTED; the
units are CLAIM (one prime; exact F4 for KP, `-l 44` and `-l 2` for KU) (verdict 6); R4: Argument ACCEPTED; the
unit CLAIM at 65521 (verdict 10); cluster-result check: Grade: CLAIM at 65521 (one prime), checked (Addendum A)"""
verdict_refs = ["swarm/X45/REVIEW.md#5-6", "swarm/X45/REVIEW.md#10", "swarm/X45/REVIEW.md#Addendum A"]
stage = "9 and 10 (functionals), residues at g = 0"
primes = "65521"
engines = """
residue systems from the lane's rational rows (rows_q.py; = M56's Q-model at stages 5-9, = M40's engine at stage 10
mod five primes) by wall.py, double.py, corner_wall.py; constant and h, s monomial pivots only (R4: also 24d - 1,
32d - 1, d, 8d - 1); msolve master"""
note = """
R2: WALLPK, PK2g16 (sha256 9c1d5fda; jets squared, guards h s and kappa_6 at exponent 16), job 30668865, master-spr,
-g 1 -l 44, [1] in 53 s / 4.2 GB; referee rerun [1] (master-ws, 100 s, 3.95 GB). R1, U = 0: KU2ndW2g16 (247de1fd;
guards h s and W2), job 30669864, master-v3, [1] in 4.7 s / 0.27 GB; referee reruns [1] with -l 44 and exact -l 2.
R1, P5 = 0: affine 2x2 minors in e3_1 and resultants in e4_4 project to a finite ideal (156a4944, length 138) on
L4 = 3h^2 + 3hs + 2 e3_3 != 0; its basis with the 11 equations [1] (7b14634c); L4 = 0 [1] (96e70ee8); exact -g 2 -l 2.
R4: hsmall (411c96f0) [1], exact -l 2, 11.5 s / 0.9 GB. Setup jobs 30668798, 30669861 regenerated the cluster inputs
from the generators (hashes as in the lane's lists); the referee regenerated them from the checkout, identical.
Singular slices (3, 7), (11, -5): PK1, KU2ndW1, KP2ndW1 [1]; controls without the kappa_6 or W2 guard
positive-dimensional. Weighted inputs: a [1] is the input's (7ec0b7a5)."""
files = ["swarm/X45/strata.md (R1, R2, R4)", "swarm/X45/cluster/README.md (WALLPK, DOUBLE)",
         "swarm/X45/cluster/r1_hashes.txt", "swarm/X45/cluster/r2_hashes.txt", "swarm/X45/double_small.txt",
         "swarm/X45/hsmall.txt", "rounds/R11/cluster_out/X45_WALLPK/g16_30668865.txt",
         "rounds/R11/cluster_out/X45_DOUBLE/KU2ndW2g16_30669864.txt", "swarm/X45/review/ref_reruns.txt",
         "swarm/X45/review/ref_slice_singular.txt"]
requests = ["X45/WALLPK", "X45/DOUBLE"]
depends_on = ["7ec0b7a5|M60's weighted F4", "cf2727dc|msolve", "e6534b44|python-flint"]
checked_by = ["8940ea6a|Singular", "388e24d8|M40's engine"]
+++
- Used by [[00066630|Valuation lemma at the g0-edge of W11ALL above 65521: bounded low jet (X45)]] (c), (d).
- Not covered (and not closable by a residue unit): kappa_6 = W2 = 0, where both projected systems vanish identically on
  e3_3 = 0, e4_4 = h^3 s (X45 `r1_affine.txt`); R4's exceptional loci; poles of the low jet. X48 closed kappa_6
  = W2 = 0 and the single e5_1 pole at the next order: [[00f9e6e1|The strata I105 and I104 of W11ALL's g0-edge above
  65521 are empty (X48)]] (CLAIM through [[d5eeb896|X48's residue tests at the g0-edge have no point mod 65521 (I105
  strata, I104's Sigma)]]). Its I104 test covers the zero amplitude too, so the single pole does not need R2
  (`swarm/X48/REVIEW.md` Errors 1).
