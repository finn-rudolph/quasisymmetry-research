+++
id = "6bac4c5a"
title = "One meridional Codazzi equation and area preservation force K Killing on an analytic filled tube (X77)"
kind = "side result"
group = "Q4"
tags = ["pressure", "sym", "N"]
status = "proved"
updated = "2026-12-05 21:25 by the graph merge of round 16 (Claude Opus 5.5)"
statement = """
Let a real-analytic full-profile bundle as in [[bfb4fc4c|Bundle form: a full-profile equilibrium is planar data plus a
fibre-periodic metric (X76 Section 4)]] over a disk carry a free analytic circle action through a nondegenerate elliptic
core, with F != 0 on the core and the core not a geodesic (automatic for an embedded closed Euclidean curve). If K
preserves the area of every regular torus and the meridional component Ric(nu, U) = 0 on the regular tori (nu the unit
normal, U the unit meridian perpendicular to K), then K is Killing. Consequently an analytic non-Killing Euclidean
full-profile equilibrium with F != 0 on the core has area excess A(I) = area_<g>(T_I)/area_g(T_I) - 1 > 0 on all small
tori T_I (<g> the fibre-averaged metric)."""

[[evidence]]
level = "proved"
grade = "accepted in outline"
verdict = """
One meridional equation on an analytic filled tube ... Conclusion: K Killing. Accepted in outline. ... Missing for
ACCEPTED: that bookkeeping written out (X77 REVIEW, verdict 5); Area excess on small tori ... ACCEPTED when |B| is
nonconstant on a dense set of tori (A = 0 near the axis then gives Killing by verdict 2); otherwise it rests on verdict
5 (verdict 6)"""
verdict_refs = ["swarm/X77/REVIEW.md#5-6"]
note = """
The 1/r phase at a curved core: the meridional equation forces an angular phase speed ~ 1/r for any nonzero mode, which
analytic functions cannot sustain. Checked: formula (2), the limit (3), dl(0) != 0 iff the core has nonzero curvature,
the factor-out argument; the one sketched point (r q(W, U) analytic on the polar cylinder) holds. A(I) >= 0 with
equality iff |K| is constant on every K-orbit of T_I (Jensen)."""
files = ["swarm/X77/one_component.md", "swarm/X77/pressure_core.md", "swarm/X77/smooth_core.md",
         "swarm/X77/review/ref_ricci3d.txt"]
depends_on = [
  "bfb4fc4c|Bundle form: a full-profile equilibrium is planar data plus a fibre-periodic metric (X76 Section 4)",
  "6628b8e7|Torus-area criterion for the symmetry of a full-profile equilibrium (X77)",
]
+++
- Sharp in both directions: the circle component Ric(nu, K) alone admits an analytic stellarator-symmetric
  area-preserving non-Killing pressure tube (P'(0) = 5/2, F(0) = 1) matched to a Euclidean unit circle on the core
  (accepted in outline, X77 REVIEW verdict 7); smoothness is not enough: a smooth matched pressure tube with Ric(nu, U)
  = 0 and strain flat to all orders on the axis, nonzero on every regular torus (ACCEPTED, verdict 8).
- Open (X77 REVIEW, open question 3): does area preservation to all orders with the formal meridional equation force the
  formal strain to vanish? Then the area condition would be a jet statement at the axis, testable on (AX_p)'s stage-L
  solutions.
- Its conclusion for flat metrics (area preservation forces K Killing on an analytic filled tube with F != 0 on a
  non-geodesic core) also follows from X82's propagation (ACCEPTED): [[256043c4|Killing from the axis with pressure: the
  area condition is two axis functions (X82)]]. X82 uses full flatness, X77 one Ricci component, so the general
  statement stays in outline (X82 REVIEW, Relation to the graph). For X77's open question 3 above: in flat metrics the
  area condition is a jet statement at the axis, at quadratic order (X80 in vacuum, X82 with pressure).
