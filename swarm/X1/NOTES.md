# X1 notes

Status (2026-11-14 23:22 UTC): implementing an exact finite-field port of M7's local tower. No new mathematical conclusion yet.

## Scope and reading
Read the protocol, SEARCH_INSTRUCTIONS, X1 mission, L2 closed_line_near_axis.md, M7 result/NOTES and the four local scripts, and referee sections L2/M7. Work concerns weak QS (W), closed toroidal lines around a regular axis with varying B0; no Boozer-form conclusion.

## Reasoning and next round
- Reproduce the generic-point and inflection-point eliminated tower using exact trigonometric Fourier algebra and modular Taylor coefficients, with exact Jacobians. First reproduce the K=14,18,22 counts and independently check geometry.
- Use two primes and random points to extend linear counts to K=75. Preserve zero-column counts: total nullity cannot literally go to zero while unused top coefficients remain.
- A full-rank Jacobian at arbitrary data is only an off-solution rank statement, not nonlinear inconsistency. Inspect degree-wise affine extension and solution-locus ranks before claiming any obstruction.
- Planar through Phi_5 is a count-zero control, not yet a proved solvable family. A real control requires actual exact jets or a written existence argument.

All writes remain in swarm/X1; run scripts only via swarm/sw run X1. No jobs currently running.
