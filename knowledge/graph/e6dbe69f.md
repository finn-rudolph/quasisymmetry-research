+++
id = "e6dbe69f"
title = "Bounded stage-9 continuation at smooth crossing fibres (X40)"
kind = "side result"
group = "Q2 invariant jets"
tags = ["AX", "vacuum"]
status = "proved"
updated = "2026-11-22 14:44 by the referee of M71 (Claude Opus 5.5)"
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
verdict_refs = ["swarm/X40/REVIEW.md#1"]
stage = "9"
files = ["swarm/X40/closure_audit.md (Sec. 2-3)", "swarm/X40/closure_review.md", "swarm/X40/full_jet_arc.py"]
depends_on = ["d3987f71|T and D as residuals of the slaved field u = N/W, and their syzygy (M64)",
              "0daabb1d|M25's line system: the part Theorem 1 uses (M71)", "e3024e53|M25's line system: the rest"]
+++
- The hypothesis holds at every sheet and top value of the fibres (3,5,7), (3,5,3), (4,3,-5), (3,-16,7), (3,5,-6)
  mod 65521 (536, 535, 536, 536, 534 reduced sheets; Singular and msolve; CLAIM, X40 REVIEW verdict 2); not checked
  at s0 = 0, h0 = 0 or nonreduced fibres.
- The closure is that of pointwise jets with (h, g, s) frozen, not of re-centred solutions (which move h, g, s and obey
  the contact identities): it excludes no sheet, and stage 10 is again the five functions of
  [[f306189d|Stage-10 obstruction at invariant crossing jets: five functionals (M63)]] (K71, K72).
