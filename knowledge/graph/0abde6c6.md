+++
id = "0abde6c6"
title = "Approximate sheared QH with force flat on the design torus (X144)"
kind = "side result"
group = "Shear and bending"
tags = ["MHS", "constr"]
status = "proved"
updated = "2026-12-12 20:08 by the graph merge of round 21 (Codex)"
statement = """
For fixed m as in [[987793c5|Transverse force-free QH at (4,5m) passing shear compatibility (X144)]] there is an
all-orders formal MHD family in gamma on a common disk and collar. For each sufficiently small negative gamma
there are smooth filled nonvanishing solenoidal fields with no continuous rotational symmetry, smooth flux
pressure and exact nonconstant (4,5m) Boozer trace on an interior leaf with iota = m, p' = gamma, iota' = gamma/C,
C > 0 tending to the compatibility constant. The force residual has zero spatial jet of every order on the leaf
and is O_{j,N}(|gamma|^N) throughout in every fixed C^j for all N."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
ACCEPTED ... This grade is for approximate MHD. (X144 REVIEW, verdicts 8–10)"""
verdict_refs = ["swarm/X144/REVIEW.md#Verdicts"]
note = """
The local surface solve and radial jets give no convergence or exact MHD off the torus."""
files = [
  "swarm/X144/formal-shear.md",
  "swarm/X144/surface-shear.md",
  "swarm/X144/radial-shear.md",
  "swarm/X144/flat.md",
]
depends_on = ["987793c5|Transverse force-free QH at (4,5m) passing shear compatibility (X144)"]
+++
