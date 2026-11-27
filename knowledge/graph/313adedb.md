+++
id = "313adedb"
title = "Theorem G for curves of jets (M66 Prop. Z)"
kind = "implication"
group = "Theorem G"
tags = ["general", "vacuum"]
status = "proved"
assumes = ["af717400|(AXG'_L) for curves (M66 Prop. Z)"]
updated = "2026-11-27 15:42 by the referee of X55 (Claude Opus 5.5)"
statement = """
General vacuum: [[af717400|(AXG'_L) for curves (M66 Prop. Z)]] for some L; normalised C^2 witness; closed axis with
W not identically 0 -> S_u = 0 on the axis, the axis is a round circle and Hess_perp psi is indefinite where W != 0;
no closed elliptic axis. (The conclusion of Theorem G from a hypothesis that allows isolated real jets with strain.)"""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Proposition Z: if the real stage-L jets with W0 != 0, S != 0, (P, u11) != 0 contain no real-analytic curve along
which the second jet moves, the conclusion of Theorem G holds. ACCEPTED (proved) (M66 REVIEW, verdict 13)"""
verdict_refs = ["swarm/M66/REVIEW.md#13"]
note = """
Read line by line by M66's referee: the normal-form jets of an axis arc form a real-analytic curve (Frenet frame,
kappa > 0), the second jet moves where S != 0 (v = 0 forces S = 0, M37 H.5), and M32's Corollary 4 handles
P = u11 = 0 on an arc; the rest is Theorem G's proof (Corollary 3). The batch referee of M68, M69, M73 read
the verdict and Prop. Z again against M32 Sec. 3 and M37 T.2: it supports the implication as stated."""
files = ["swarm/M66/result.md (Sec. 6.4)", "swarm/M32/theorem.md (Sec. 1 Cor. 3, 4; Sec. 3)",
         "swarm/M37/theorem.md (Sec. 1 H.5; Sec. 3 T.2)"]
depends_on = ["6493f896|Theorem G"]
+++
A weakening of the hypothesis of [[6493f896|Theorem G]] ([[1da07e86|(AXG'_L)]] implies the curve statement):
M37's T.2 with the symmetric-type exception. Consequence: an isolated real stage-10 jet with strain would be fatal
for the crossing statement (AX)(i) but harmless for arcs (M66 `result.md` Sec. 6.4).
Its input is equivalent to finiteness of the second-jet image of E_L (Nash cells: X55 REVIEW, verdict 2; the
direction "finite suffices": X53 REVIEW, verdict 7). A weaker input suffices as well: for every value c0 of the first
integral c = d^3/W^2 (constant on an axis), only finitely many (x~, y~) on E_L with c = c0 (X55 REVIEW, verdict 3).
Both fail at stage 9 ([[395fa4f1|(AXG'_9) for curves]]). Regularity: as in the note of [[6493f896|Theorem G]].
