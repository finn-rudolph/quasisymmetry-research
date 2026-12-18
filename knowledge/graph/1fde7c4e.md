+++
id = "1fde7c4e"
title = "Return and strength in a regular many-period vacuum expansion"
kind = "side result"
group = "Vacuum continuation"
tags = ["vacuum", "QS"]
status = "proved"
updated = "2026-12-18 by the graph merge of round 24 (Codex)"
statement = """
Use cells of fixed length L with z = R_0 phi, a = (x,y), x = R - R_0 and 1/R_0 = eta^2 kappa. For a uniform
regular harmonic potential z + eta U + eta^2 V + O(eta^3) with periodic corrections and zero first mean, one-cell
return has the flat second-order drift, including grad mean(V). The second coefficient of squared strength
averaged in potential time is 3 mean(U_z^2) - mean(|grad_a U|^2) - 2 kappa x."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
The order-two cell drift and potential-time mean formula are ACCEPTED for a uniform regular cell expansion with
fixed length (M188 REVIEW, 10, reduced equations)"""
verdict_refs = [
  "swarm/M188/REVIEW.md#Flat model and many periods",
]
note = """
The four necessary equations in proof §9 are accepted in outline only in a nondegenerate regular single-harmonic
limit. Passing to the limiting section and phase needs hypotheses. Spatial analyticity alone is insufficient."""
files = [
  "swarm/M188/proof.md",
  "swarm/M188/review/checks.md",
  "swarm/M188/result.md",
]
+++
