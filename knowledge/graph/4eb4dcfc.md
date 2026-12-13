+++
id = "4eb4dcfc"
title = "Finite modulation near a round straight QP cell (X149)"
kind = "side result"
group = "Vacuum phase tests"
tags = ["vacuum", "constr"]
status = "proved"
updated = "2026-12-12 20:23 by the record referee of round 21 (Codex)"
statement = """
Let S bound a compact solid torus Omega with a smooth nonvanishing vacuum field B on the solid and a collar,
tangent to S. Normalize longitude circulation to 2 pi, B^flat = d chi. A filled quasi-poloidal (QP) trace means F
= |B|^2 = f(chi) on S for nonconstant periodic f. Use q = (x,y) = n(R-1,z), t = n phi, h = 1+delta x, delta = 1/n
and n chi = t + a v(q,t) with v of period 2 pi in t. Take a = 1, delta tending to zero from above, fixed
longitudinal cutoff and C^1 section graphs tending to a circle r = r_* > 0. Assume smooth convergence on compact
subsets of a common neighbourhood of the closed disk to V = const + sum_{k=1}^K I_0(kr)(A_k sin kt+B_k cos kt)
with an active frequency. For sine-only data assume 1+V_t(r_*,0) > 0. For arbitrary phases and a possible mean
also require a strict local extremum of the reference line radius at the section and nonzero stream value integral
from 0 to r_* of s(1+V_t(s,0)) ds. Then even a local common waveform in potential time around that crossing is
impossible along the sequence."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
9. Finite modulation near a round straight cell — ACCEPTED (X149 REVIEW, verdict 9)"""
verdict_refs = ["swarm/X149/REVIEW.md#9. Finite", "swarm/X149/REVIEW.md#Errors 1"]
note = """
Both cases require 1+V_t(r_*,0) > 0. The sine-only hypothesis applies throughout the sequence.
There is no differentiable-branch hypothesis. The correction to cyclic.md (5) is in [[434f0df5|Weak cyclic cells
and longitudinal cutoffs for QP (X149)]]."""
files = [
  "swarm/X149/finite.md",
  "swarm/X149/phases.md",
  "swarm/X149/weak.md",
  "swarm/X149/cyclic.md",
  "swarm/X149/review/cells.md",
]
depends_on = ["fbb5508f|Independence of modified Bessel matrices at distinct squared parameters (X149)"]
+++
