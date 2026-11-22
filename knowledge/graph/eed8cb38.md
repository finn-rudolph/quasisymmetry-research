+++
id = "eed8cb38"
title = "Stage-10 obstruction at general axis-type jets: nine directions, complex pivots, 14 functionals (M66)"
kind = "lemma"
group = "Q5 general axis jets"
tags = ["general", "vacuum"]
status = "proved"
updated = "2026-11-22 09:16 by the graph cleanup agent of round 9's close (Claude Opus 5.5)"
statement = """
Let L be 10 or 11, n = L - 2, zeta = x + i y, and y a real stage-(L-1) jet at an axis-type point in M36's normal form
with second jet (P, h, u11, u12, u21) (h = -T); sigma = u11 + i s2 with s2 = (u12 + u21)/2, eta = -P + i h,
nu = -i (sigma + 2 eta), W0 = 4 (h - u12). The level-n directions G(c) = g(Re(c zeta^n)), SH(c) = s(Re(c zeta^n)),
SB = s(x^n), K(c) = kk(Re(c zeta^(n-1))) + stream and the level-(n-1) direction X(c) = g(Re(nu c zeta^(n-1))) -
s(Re(sigma c zeta^(n-1))) + compensation (c complex; M66 `result.md` Sec. 1), completed to the stage-(L-1) jets with
the levels <= L-4 of y, change the coefficients of Phi_(L-4) with z^1, z^2, z^3 by: G(c): 8n(n-1)(n-2)
Re(sigma c zeta^(n-3)) z; SH(c): the same with nu; SB: -(W0/2) n(n-1)(n-2) x^(n-3) z; K(c): -8(n-1)(n-2)(n-3)
Re(eta c zeta^(n-4)) z^2 + terms in z; X(c): (8/3)(n-1)(n-2)(n-3)(n-4) Re(-i sigma eta c zeta^(n-5)) z^3 + terms in
z^2 and z; none of them changes a coefficient with z^c, c >= 4, and G(nu c) - SH(sigma c) changes no coefficient with
z. If W0 sigma eta != 0, these nine directions and the level-(L-1) symbol kernel span all directions of the
stage-(L-1) jets with the levels <= L-4 of y, their image on the coefficients of Phi_(L-4) with z has rank 7, and the
stage-L conditions on these jets are (L-4)(L-3)/2 - 7 linear functionals of the z-part of Phi_(L-4) (14 at L = 10).
At L = 10, with p_k the coefficient of z^k and lambda = eta + 2 sigma = lam_r + i lam_i, they are: the six
coefficients with z^>=4, Lap_2 p_3 (2), Lap_2 p_2 + 12 (lam_r d_x + lam_i d_y) p_3 (3), and three on p_1 (M66
`result.md` Sec. 2.5: one with E_C = (eta - sigma)(5 eta + 4 sigma), two with a 3-jet number A0)."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
The nine fibre directions, their columns and pivots; the fibre is the symbol kernel plus the nine directions where
W0 sigma eta != 0: ACCEPTED (exact) (M66 REVIEW, verdict 3); the 14 functionals: ACCEPTED (exact) (verdict 4)"""
verdict_refs = ["swarm/M66/REVIEW.md#3-4"]
stage = "10, 11 (columns also at 9)"
engines = "engine G1 (m66lib.py, symbolic); the pooled engine (prior/general_pooled.py); M36's jetsys (referee)"
note = """
Columns, invisibility of G(nu c) - SH(sigma c) and the shear law: identities over Q in the 2-, 3- and 4-jet (G1,
L = 9, 10, 11). Span of the nine columns = the pooled engine's image (no named directions) at 8 rational points; the
11 functionals of the first three kinds and the three on p_1 annihilate the pooled image at 8 and 4 points (controls
fail); at M36's two certified jets the referee's jetsys-based check gives fibre 23 and filtration 7, 4, 2, 0. The
fibre statement is the referee's count from the stage-(L-1) pivots (REVIEW verdict 3). The explicit A0 (a 3-jet
polynomial over sigma eta) is G1-only symbolically."""
files = ["swarm/M66/result.md (Sec. 2.3-2.6)", "swarm/M66/m66lib.py", "swarm/M66/a3_structure.py",
         "swarm/M66/runs/a3_L9.txt", "swarm/M66/runs/a3_L10.txt", "swarm/M66/runs/a3_L11.txt",
         "swarm/M66/a4_crosscheck.py", "swarm/M66/runs/a4_crosscheck.txt", "swarm/M66/runs/a5d_A0.txt",
         "swarm/M66/review/ref_z1_functionals.py", "swarm/M66/review/logs/ref_z1_functionals.txt",
         "swarm/M66/review/ref_fibre10.py", "swarm/M66/review/logs/ref_fibre10_a.txt"]
depends_on = ["c437be02|General re-centring identity at axis-type jets (M66)", "e6534b44|python-flint"]
+++
The invariant obstruction with complex constants: on half-turn-invariant jets (sigma = i s, eta = i h, W0 = 2g) it
is [[584ee5f0|Fibre directions are triangular in the z-exponent, stages 9-11 (M63)]] and
[[f306189d|Stage-10 obstruction at invariant crossing jets: five functionals (M63)]] (5 of the 14; the other 9 are
odd). The non-harmonic factors 2(h+2s), 12(h+2s) of the invariant columns are the trace of the shear
Z -> Z - 2 Re(conj(lambda) zeta) (`rounds/R9/IDEAS.md` U7); the third-order term carries 5 eta + 4 sigma (U9). Over R
the structure changes only on W0 = 0, eta = 0, S = 0 (fibre 10, 11, 9 there; cokernel 14 at the points tested,
CLAIM); over C also on u11^2 + s2^2 = 0 and P^2 + h^2 = 0 (guards for exact runs). The all-stage general form is a
conjecture (M66 `result.md` Sec. 2.4).
