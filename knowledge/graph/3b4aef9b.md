+++
id = "3b4aef9b"
title = "Two metric invariants whose constancy ends the disk problems"
kind = "lemma"
group = "Near-axis pressure"
tags = ["near-axis", "pressure", "MHS"]
status = "proved"
updated = "2026-12-23 09:09 by the graph merge of round 25 (Claude Opus 5.5)"
statement = """
In the first-column area frame of swarm/X312/frame.md on a connected real arc let M be the first metric, L = J
diag(h,b), F = tr(diag(b,h)M) and G = -det((DM + L^T M + ML)/2). If F and G are constant, a moving arc has K = A +
sqrt(A^2-1) cos 2 omega(l-l_0) and sigma = (D log k)/omega when (h,b) = (n,n), K X is affine in arclength when (h,b) =
(0,1), and curvature and torsion are constant when (h,b) = (1,0). On the particular branch of [[8760daf8|Places of a
real moving algebraic orbit through P5]] both are regular at every place, hence constant. The metric can also be
determined degree by degree without the displacement, with equivalent rows at every step."""

[[evidence]]
level = "exact"
grade = "ACCEPTED"
verdict = """
New · ACCEPTED, proved · invariant target and short ending for 3a5e47e5 after 8760daf8. ... New · ACCEPTED, proved ·
equivalent necessary-row construction for b29712d1 and f5853066. (X312 REVIEW, The common metric)"""
verdict_refs = ["swarm/X312/REVIEW.md#The common metric"]
note = """
Level exact through the place calculations of [[8760daf8|Places of a real moving algebraic orbit through P5]]. The
three endings are proved."""
files = ["swarm/X312/frame.md", "swarm/X312/metric.md", "swarm/X312/symbol.md", "swarm/X312/frame.txt"]
depends_on = [
  "8760daf8|Places of a real moving algebraic orbit through P5",
  "b29712d1|Real toroidal-flux disk, transport and ten necessary pressure rows",
]
+++
The three cases are the definite disk and the two rank-one kernels of [[f5853066|Rank-one disk, curl rows and analytic
controls]].
