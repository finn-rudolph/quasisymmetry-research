+++
id = "eaaacfba"
title = "Fibre image at invariant crossing jets, every stage L >= 9 (X39)"
kind = "lemma"
group = "Q2 invariant jets"
tags = ["AX"]
status = "proved"
updated = "2026-11-22 09:16 by the graph cleanup agent of round 9's close (Claude Opus 5.5)"
statement = """
For every L >= 9, with m = L - 7 and n = L - 2, at every invariant stage-(L-1) jet y at the crossing over (h, g, s)
with h g != 0: the invariant stage-(L-1) jets with the same levels <= L-4 as y form an affine space whose directions,
modulo the level-(L-1) symbol kernel, are spanned by the level-n directions G, SH, SB, K and the level-(n-1)
direction X0 of [[584ee5f0|Fibre directions are triangular in the z-exponent, stages 9-11 (M63)]] (with this n), each
completed (dimension 5). If s != 0, their columns on the invariant rows of Phi_(L-4) with z span the space spanned by
A_m = z R_(m+2), B_m = z x^(m+2), C_m = -2H z r R_m + z^2 S_(m+1) and
D_m = z (36 h (2h+s) y^2 R_m + c_m r R_m) - 6H z^2 y R_m + z^3 R_m, where R_j + i S_j = (x + iy)^j, r = x^2 + y^2,
H = h + 2s, c_m = (4 alpha + 30 (s-h)(5h+4s) + 3 (m-3)(5h+4s)(g-4h+4s)) / (m+1) and
alpha = -Omega / (17920 h s) - 3 H^2 / 2 (Omega: [[f306189d|Stage-10 obstruction at invariant crossing jets: five
functionals (M63)]]). If s = 0 and Omega != 0, they span the space spanned by z R_(m+2), z x^(m+2), z r R_m and
z^2 S_(m+1)."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
Canonical image at every stage and sliding-fibre exhaustion: ACCEPTED (exact, computer-assisted; the exhaustion by
hand) (X39 REVIEW, verdict 2)"""
verdict_refs = ["swarm/X39/REVIEW.md#2"]
stage = "every L >= 9"
engines = "X39's symbolic-degree engine (N indeterminate); checked by the referee's pooled-kernel engine"
note = """
allstage_symbolic.py: identities over Q(i)(N)[h, g, s, 3-jet, 4-jet] with the stage degree N = L - 3 indeterminate
(no interpolation; poles only at N = -1, 0, 1, 2; 9 s), on the M63 referee's invariant 4-jet; the exhaustion is a hand
proof (allstage_work.md). Second engine (K57): the referee's ref_pooled.py (no shared code; whole linear block, no named
directions) exact over Q at 90 (L, point) pairs, L = 9-31, incl. 5h+4s = 0, g-4h+4s = 0, h = s, 2h+s = 0, s = 0;
also canonical.py (M63 referee's engine, L = 9-19, symbolic) and independent_admissible.py (L = 9-17, points)."""
files = ["swarm/X39/allstage_symbolic.py", "swarm/X39/runs/allstage_symbolic.txt",
         "swarm/X39/allstage_work.md (all-stage CF, sliding-fibre exhaustion)", "swarm/X39/structure.md (Sec. 2, 4b)",
         "swarm/X39/canonical.py", "swarm/X39/runs/canonical_corrected.txt", "swarm/X39/review/ref_pooled.py",
         "swarm/X39/review/ref_pooled.txt"]
depends_on = ["d23b8cb5|Invariant stage 10 is the re-centring condition (M63)", "e6534b44|python-flint",
              "da8923c5|sympy"]
+++
- Generalises [[584ee5f0|Fibre directions are triangular in the z-exponent, stages 9-11 (M63)]] to every stage: G, SH
  -> 8 s (N+1)N(N-1) A_m, 8 (2h+s)(N+1)N(N-1) A_m; SB -> -g (N+1)N(N-1) B_m; K -> 8 h N(N-1)(N-2) C_m + (A_m);
  X0 -> (8/3) h s N(N-1)(N-2)(N-3) D_m + (C_m, A_m), N = L - 3. The low jet enters only through alpha.
- The left kernel of this image is the stage-L obstruction space at every invariant stage-(L-1) jet with h g s != 0
  (the rows without z are met by the top level, M63 verdict 1): [[7ba570a5|Line and axis lifts of the frozen
  obstruction tower (X39)]], [[97381efd|Finite generation of the frozen obstruction tower, and its failure on h = s
  (X39)]]. Not covered: h = 0.
