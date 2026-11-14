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

## Round 1: exact port and calibration (23:26 UTC)
- `exact_tower.py`: generic and curvature-zero towers, finite-field Fourier grid, modular Taylor operations, forward AD. BLAS float64 is used solely as an EXACT integer carrier: every dot-product sum is bounded by max(K+1,Nz)*(p-1)^2 < 2^53; modular inverses are integer pow(...,-1,p). Primes 65537 and 786433. All matrices reduced before multiplication. No numerical rank thresholds.
- `test_port.py`, `runs/test_mod.txt`: exact geometric/top-harmonic checks and AD linearity pass in both primes for general N=3,4, planar N=4,5, curvature-zero N=4. This is code validation, not solution existence.
- `runs/test_real.txt`: independent comparison with M7/JAX of residuals, valid map coefficients and directional derivatives: relative differences <=3.3e-13 for residuals, <=9.1e-14 for derivatives; generic/planar/inflection cases.
- `rank_mod.py`, `runs/rank_general_p65537_s1.txt` (running through K=75, SW_TIMEOUT=1800): EXACT ranks reproduce nullities 83,79,75 at K=14,18,22. K=40 gives null 57. There are 37 exactly zero columns (M7's floating count was 34), so effective null is 46,42,38,20. A literal extrapolation reaches zero at K=60, not 63; next high-degree ranks will test it.
- Active run: terminal session 83640; poll the above file and wait for completion before ending. No other runs.
