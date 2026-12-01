Last updated 2026-12-01 by the brief writer of X60 (Claude Opus 5.5)

# Dictionary for `N_closed_axis.md`

**Graph fact.** (N_h) is "no closed elliptic axis" for exactly quasisymmetric vacuum fields: the closed-axis
conclusion of Theorem G [6493f896] / G* [d9e8e3c6] without (AXG'_L) / (A*_L), and, with stellarator symmetry, the
conclusion of Theorem 1 [c288533e] without (AX). It is (N) of `swarm/M126/BRIEF.md` written as h_F >= 0. M126's
referee checked (N) <=> (N_h) (`swarm/M126/REVIEW.md`, "The loop identity", (1), last two items). It is not a node of
its own; the related near-axis node is Q8 [4b1dee36].

**Form chosen.** The pair (B, u) of M126's brief is replaced by B alone: given items 1-3 of the statement, u :=
(grad F x grad G)/W satisfies div u = 0, [u, B] = 0, u.B = 1 and u || B on Gamma (`swarm/M126/notes/torsion-obstruction.tex`,
last section: item 2 of the brief <=> u(W) = 0 and u(H) = 0); conversely M126's items 1-3 with W != 0 on Gamma give
items 1-3 here (|B| is constant on Gamma there; the normalisation |B| = 1 is M126's b = 1, by B -> B/b).
"Elliptic" is M126's item 4. h_F < 0 <=> elliptic is M126 (S3), and it is in the brief as a known result, not in the
statement.

**Conventions, mapped to M126 (`swarm/M126/lane/result.md` Sections 1, 4, 5).**
- Bishop frame (T, e1, e2), zeta = y1 + i y2; a normal vector v1 e1 + v2 e2 is the complex number v1 + i v2.
- k <-> K = kappa_1 + i kappa_2; Dk <-> g = K' + 2 conj(K) Q; M v <-> 2 Q conj(v), where chi_2 = (Q conj(zeta)^2 +
  conj(Q) zeta^2)/2; omega(a, b) = det(a, b, T) <-> Im(conj(a) b); W|_Gamma = w0 = 4 Im(conj(K) g) = 4 omega(k, Dk).
- Levels: M126 Section 4.1, "The hierarchy" (H - h vanishes to order n-1, W - w to order n-2), with the fibrewise
  Taylor parts f_n in place of the homogeneous parts in (zeta, conj(zeta)). Constants: M126 Section 5
  (omega_F = d_F log w, ..., l_FF = d_F^2 log w, ...).
- tau = omega(k, nabla k)/|k|^2 is the Frenet torsion (k = kappa n, nabla k = kappa' n + kappa tau m, det(n, m, T) = 1).
- M is trace-free on Gamma: Hess chi(T, T) = d/ds (T.T) - T.k = 0 and Delta chi = 0.

**Checks (all exact; scripts in `swarm/X60/brief/`, run through `swarm/sw run X60`).**
- `t1_level2_operator.py`: M v <-> 2 Q conj(v); D preserves omega; Dk <-> g, D^2 k <-> g' + 2 Q conj(g), so (L2) <=>
  D^2 k = h_F k; W|_Gamma = 4 omega(k, Dk); the energy identity behind (S4.1); the pointwise identity behind (LM);
  omega(k, Dk) constant; Killing germs h_F = 4|Q|^2 - tau^2. PASS.
- `t2_level3_hyperbolic.py`: the level-3 polynomial C3 (`swarm/M126/review/lanepolys/C3.txt`, confirmed term by term by
  the referee's independent derivation) equals A0 - |K|^4 [h_FF - omega_F P1(z) - omega_G P2(z) + (..)'] exactly
  (M126 S3, checked there only numerically). PASS.
- Known solutions: the referee's exact test on helically symmetric fields (`swarm/M126/review/A_hierarchy/helical.py`,
  rerun on a scratch copy, 6 s): (L2), (D), c, C3, O, w11, e03, e12 all hold identically. The polynomials handed to the
  lane (`swarm/X60/attach/polys/`) are byte copies of `swarm/M126/review/lanepolys/` (sha256 in X60's BRIEF_NOTES).
- The project's engine `qslib` works with crossing jets for (AX), not with the near-axis hierarchy; the comparison
  engine here is M126's, which its referee re-derived independently (REVIEW.md verdict 4).
