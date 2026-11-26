+++
id = "e6dbe69f"
title = "Bounded stage-9 continuation at smooth crossing fibres (X40)"
kind = "side result"
group = "Q2 invariant jets"
tags = ["AX", "vacuum"]
status = "proved"
updated = "2026-11-26 09:06 by the referee of M95's prior-art check (Claude Opus 5.5)"
statement = """
At an axis-type point of the symmetry line (vacuum, stellarator-symmetric; k0 = 1, (h0, g0, s0) fixed, g0 != 0) the
ideal of the invariant stage-9 conditions of M25's line system, in its 43 jet coordinates and a0 (a1 by (E0)), is
generated near a0 = 0 by the 28 T rows and the 9 D rows free of the B0-direction (T-D syzygy). Hence where the a0 = 0
fibre is smooth of dimension 6, the family is smooth over the a0-line: such a stage-9 jet has formal (over R or C
analytic) continuations in a0 with every coordinate bounded and six free parameters, and is a limit of stage-9 jets
with a0 != 0."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Bounded full-jet closure at smooth crossing fibres: ACCEPTED (proved; relative to M25's line system and M64's syzygy)
(X40 REVIEW, verdict 1)"""
verdict_refs = ["swarm/X40/REVIEW.md#1", "rounds/R10/container_theorem.md#SR3"]
stage = "9"
note = """
Footing (container theorem SR3, 24 Nov): v1's proof uses from M25 Lemma 1 (E <=> T = D = 0 on W != 0, the stage-9
conditions as raw Taylor coefficients of T, D), Sec. 2.1-2.2 (the 43 coordinates) and (E0) for a1, all in
[[0daabb1d|M25's line system: the part Theorem 1 uses (M71)]], and M64's syzygy (d3987f71), both ACCEPTED. M25 Prop. 2
(i) is "not even needed for the count" (v1; the lane's Sec. 2 uses it, ACCEPTED for all n by M71 v9); Prop. 2 (ii),
the Count, Props. 4-5 and linesys.py, in outline in [[e3024e53|M25's line system: the rest]], are not used: the one D
row per level comes from the syzygy. So the footing is ACCEPTED; e3024e53 (M25's engine: the 43 coordinates, rank 37
of the 56 raw rows at the rational sheet) is a cross-check."""
files = ["swarm/X40/closure_audit.md (Sec. 2-3)", "swarm/X40/closure_review.md", "swarm/X40/full_jet_arc.py"]
depends_on = ["d3987f71|T and D as residuals of the slaved field u = N/W, and their syzygy (M64)",
              "0daabb1d|M25's line system: the part Theorem 1 uses (M71)"]
checked_by = ["e3024e53|M25's line system: the rest"]
+++
- The hypothesis holds at every sheet and top value of the fibres (3,5,7), (3,5,3), (4,3,-5), (3,-16,7), (3,5,-6)
  mod 65521 (536, 535, 536, 536, 534 reduced sheets; Singular and msolve; CLAIM, X40 REVIEW verdict 2). At s0 = 0,
  h0 = 0 and nonreduced fibres, and with the parameters moving: [[36dd3176|Stage-9 closure is automatic where the
  crossing locus has its expected dimension (M95 Lemma K)]].
- The closure is that of pointwise jets with (h, g, s) frozen, not of re-centred solutions (which move h, g, s and obey
  the contact identities): it excludes no sheet, and stage 10 is again the five functions of
  [[f306189d|Stage-10 obstruction at invariant crossing jets: five functionals (M63)]] (K71, K72).
