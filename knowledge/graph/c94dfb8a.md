+++
id = "c94dfb8a"
title = "(R6_p): with pressure, is every germ of levels <= 6 Killing? (X85)"
kind = "open question"
group = "Near-axis pressure"
tags = ["near-axis", "pressure", "MHS"]
status = "partial"
updated = "2026-12-13 08:57 by the graph merge of round 22 (Codex)"
statement = """
(R6_p) (X85 REVIEW, open question 1): in X28's near-axis hierarchy with pressure and current ([[5b666e97|Near-axis
hierarchy about closed axes; vacuum third order a 7-number flow (X28, M23)]]; Theorem B, the phi-independent
particular beta branch, I0 = 0), with eta nu != 0 (normalised B0 = eta = 1) and arclength s, is every germ of levels
<= 6 Killing (kappa, tau, sigma constant)? Level 5 is not enough: [[1c5c866f|Both explicit families of third-order
closed axes with pressure fail at fifth order (M23, X31)]] contains a real non-Killing germ of levels <= 5 with
varying curvature and an algebraic orbit (X31's physical point; also M23 Theorem 7's curves F4 = D4 = 0), so the
pressure analogues of (R5) and of (R5) for algebraic orbits fail at level 5."""
missing = """
The real question is settled. Arbitrary complex profiles remain outside the real proof. See [[e8042d77|(R6_p) for
algebraic orbits: with pressure, are germs of levels <= 6 on algebraic lower orbits Killing? (X87)]] and
[[0b7ac780|(T_p): with pressure, is there a germ of levels <= 6 on a transcendental lower orbit? (X87)]]."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = "On a connected smooth interval P6 forces $k,\\tau,\\sigma$ constant. (X151 REVIEW, 1, ACCEPTED)"
verdict_refs = ["swarm/X151/REVIEW.md#Verdicts"]
covers = "All real smooth solutions with common real constants, any pressure derivative including zero."
note = """
The statement here restricts to the particular branch. For the transported extension see [[b2332274|Real smooth P6
rigidity even with quartic transport]]."""
files = ["swarm/X151/closed.md", "swarm/X153/theorem.md"]
depends_on = ["b2332274|Real smooth P6 rigidity even with quartic transport"]
+++
- The fourth-order moving data are classified in [[3a5e47e5|Complete moving real P5 classification on the particular
  branch]]. The complex stationary-slope class is treated in [[ebb25eb6|Stationary complex slope with pressure:
  varying curvature with -sigma +- i/kappa^2 constant? (X85, X87)]].
- The level-six rows are [[384b89d8|Level 6 with pressure: new-constant matrix, orbit ranks, level 6 as constancy of
  rational functions (X87)]] and [[a6ca8763|Level-6 near-axis rows with pressure: X87's direct exporter, agreeing
  with M23's engine lineage (X87)]]. Resonant homogeneous additions are a separate question, with layout and
  conventions in [[b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows]].
