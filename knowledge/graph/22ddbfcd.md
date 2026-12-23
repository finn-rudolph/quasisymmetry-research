+++
id = "22ddbfcd"
title = "Propagation of a fixed rotation across an angular interval"
kind = "lemma"
group = "Angular fillings"
tags = ["MHS", "QS", "pressure"]
status = "proved"
updated = "2026-12-23 09:15 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
On the regular angular interval of [[5a3f3149|Angular action, axial regularity and phase periods]], if K agrees with
one rotation on any open shell then K equals that rotation throughout the connected interval. B and each given leaf
are preserved. This includes arbitrary zeros of A and of the phase speed. A resonant open band itself supplies a
shell."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
The same rotation extends throughout the connected angular interval from any open shell of equality. Both the field
and the given tori are preserved. (X155 REVIEW, item 5, ACCEPTED, check §6)"""
verdict_refs = ["swarm/X155/REVIEW.md#Verdicts", "rounds/R22/strategy/REVIEW.md#5c", "swarm/X164/REVIEW.md#Verdicts"]
note = """
For the nonzero-pairing component use Q5 §§3b,5c–d, S6 lines 553–730. At A = 0 use flat agreement from the known
side."""
files = ["swarm/X155/continuation.md", "rounds/R22/strategy/strategy.tex", "swarm/X164/audit.md"]
depends_on = [
  "5a3f3149|Angular action, axial regularity and phase periods",
  "776ed0e6|Continuation through a regular zero of the pairing",
  "b018fce0|A whole resonant angular interval is azimuthal",
  "6102a54e|Magnetic-time analyticity in the interior",
]
+++
This stops at the end of the angular hypotheses. See [[3899a3d5|Angular QS throughout an interior shell of a filled
equilibrium]] for the separate interior-shell question.
Round 23: across an isolated isodynamic torus see [[f78b2eda|A fixed rotation continues across an isolated isodynamic
torus]]; across a regular torus without QS on the far side see [[ff24018c|Continuation of a Killing field across one
regular torus without QS on the far side]]; finite differentiability: [[bdd533f4|Finite-order propagation of a fixed
rotation]]. Beyond the interval, rotation can be lost: [[5a842a33|A smooth filling with a sheared QA interval that
loses rotation outward]].
Round 24 Lean steps. For the normalized system and transverse orbit in the nonzero case see swarm/M249/REVIEW.md
at 3ca7df54. These steps assume the indicated inputs.

Lean, round 25: `QS.NonzeroPairingJoin`, `QS.PropagateRotation` have this fact as source and are proved in the audited
tree of `QS.Rigidity` ([[fc0f10e6|Rotation of the smooth filling with arbitrary isodynamic tori]]).
