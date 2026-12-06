+++
id = "f1cc4d3d"
title = "A constant strain angle forces L_u g = 0 on the axis, any metric (M139 Proposition 7)"
kind = "side result"
group = "Area condition"
tags = ["N", "vacuum", "sym"]
status = "proved"
updated = "2026-12-05 21:20 by the graph merge of round 16 (Claude Opus 5.5)"
statement = """
Let B be a vacuum field (dB^flat = 0, div B = 0) near a closed curve Gamma in a Riemannian 3-manifold (any metric, no
flatness), u a normalised witness (div u = 0, [u, B] = 0, g(u, B) = 1) tangent to Gamma, B != 0 on Gamma, and d psi =
mu(B, u, .) with definite normal Hessian on Gamma. Let alpha, beta' be the two components of L_u g in the frame (B/|B|,
e_2, grad psi/|grad psi|) (beta' = 0: (L_u g)(u, grad psi) = 0; alpha = 0: the area condition u(|u|^2) = 0). If
cos(2 theta_0) beta' = sin(2 theta_0) alpha on a punctured neighbourhood of Gamma for a constant theta_0, then L_u g =
0 at every point of Gamma; hence |grad F|^2, g(grad F, grad G), |grad G|^2 and the curvature kappa = |grad F|/(2F) of
Gamma are constant on Gamma."""

[[evidence]]
level = "proved"
grade = "ACCEPTED"
verdict = """
Proposition 7 (a constant strain angle forces L_u g = 0 on Gamma; no flatness). ACCEPTED (by hand). ... It uses only
div u = 0, S(B,.)=0 and the definite Hessian of psi. Scope: any metric, any constant theta_0, hypothesis on a punctured
neighbourhood of Gamma (M139 REVIEW, verdict 6)"""
verdict_refs = ["swarm/M139/REVIEW.md#6"]
note = """
Ingredients: continuity of S = L_u g at Gamma, e_3 -> H xi/|H xi| onto the unit circle of the normal plane, the linear
system for the two angular coefficients with determinant 1, and u(g(grad phi_1, grad phi_2)) = -S(grad phi_1, grad
phi_2) for u-invariant phi_i; with G = 0 on Gamma, kappa = |grad F|/(2F)."""
files = ["swarm/M139/lane/result.md (Section 3.3)"]
+++
- Corollary with [[9a2c8571|(N) for axes of constant curvature on an arc (X73 referee)]]: in R^3 no pair as in (N) with
  W != 0 on Gamma has a constant strain angle near Gamma, in particular neither beta' = 0 nor alpha = 0 identically (the
  latter known from X65) (M139 REVIEW, Relation to the graph).
- With pressure, on analytic flat full-profile filled tubes with a curved core, a constant strain angle forces K Killing
  (X82 REVIEW verdict 5, ACCEPTED): in [[256043c4|Killing from the axis with pressure: the area condition is two axis
  functions (X82)]].
