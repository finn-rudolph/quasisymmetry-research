# Review lane M189 · A shorter analytic proof of Question 1

This is R24 proposal 5. The Opus first test identified an analytic shortcut
and advised against repeating the full search for a replacement P6 computation.
Review the shortcut independently and develop the shortest correct argument
you can for the analytic case.

**Review first.** Check [the first test and proposed proof](BRIEF_NOTES.md)
including the scope of its P5 calculation and its recommendation. Give the
short referee verdict in `first_test.md`. Distinguish local analytic arcs,
global closure and a claim about all possible methods. Check the logical
dependencies of any uses of X154 and M180, including whether the full
Question 1 result would be invoked circularly.

**Proof.** In the setting of [9bf982ee](../../knowledge/graph/9bf982ee.md)
take the field real analytic through the axis, leaving the filling smooth.
Find a concise proof of rotation of the field **and of each supplied torus**
once circularity is known. Write the proof in full. Give precise dependencies
for each step. Include resonance, all ranks, degenerate labels and constant
pressure. Aim to simplify the remaining argument for circularity too where
analyticity actually helps. Follow any promising independent idea for a more
conceptual proof. There is no requirement to reproduce the large smooth
calculation. Identify the strongest precise result even if part stays open.

Use the references in the notes and the mathematical overview under
`rounds/R24/Q1_proof_overview/`. Read `rules/LANE.md` and `rules/COMMON.md`.
Write your findings, scope and source map in `swarm/M189/result.md`, with
new proofs and checks in your own directory. A fresh Astra referee will
check them. Do not change the graph or overview.

**Setup.** Repository, Fable 5.2 xhigh, cores 8–11, 1 GB locally, cluster
access via ORCH. Four hours from the launch recorded in R24/LANES.md.
