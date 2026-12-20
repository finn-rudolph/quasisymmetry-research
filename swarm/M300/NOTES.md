STATUS 12:00 | now: engine B (batched shooting with exact derivatives) being validated on the conic; then basin test and scan | since last: engine A (Taylor at Fix) validated on conic and P*; both are isolated in V_sigma (rank 8, mpmath) but extremely soft; float multistart on Taylor conditions has no power (basin of the conic about 1e-3) | next: basin of the conic under shooting, scan, P* orbit, result.md

# M300 notes

Time: start 11:11, limit 15:11. Cores 14-15. No INBOX.md so far.

## Engines (all in `code/`)

- **Engine A, `eng.py`** (validated, `validate.txt`). Taylor series of the flow at a point of Fix in the chart
  tau = i t, where every series is real (the reversor sigma). Output: xi_n, the Taylor coefficients of Xi_4 along the
  orbit; on Fix the odd ones vanish and the orbit has Xi_4 constant iff xi_2m = 0 for all m >= 1
  (xi_2m = (-1)^m N_2m/(2m)!). Back-ends: numpy batches (also complex input, for complex-step derivatives: the chart
  is real-analytic) and mpmath.
  - Against DOP853 on the brief's complex field at a random Fix point: 2e-16 (state), 1e-14 (Xi_4).
  - Conic (kappa max, constants of M277's referee): |xi_2m| <= 4e-17, m <= 12 (40 digits; the input point has 19).
  - P* (M132 exact_point.json, both signs of gam): |xi_2m| <= 2e-36 ... 2e-10 for m = 1..12 at 40 digits. float64
    fails at P* from m = 5 on (errors grow like 200^m): Q has a zero at complex time t = 0.083 i, the series of 1/Q
    has that radius, the solution's own radius is 2.97.
- **Scalings, `weights.py`**: the homogeneity conditions of the field and Xi_4 have a null space of dimension
  exactly 2: the rotation and one scaling (K 1, g 2, Q 1, Q' 2, J 4, hF 2, hFF 2, omF 0, lFF 0, lGG -2, Xi_4 2;
  omG, lFG -1). So the chart k = 1 removes all monomial symmetries. On Fix in that chart one sign remains:
  (gam, bet) -> -(gam, bet).
- **Engine B, `shoot.py`**: shooting in batches, see below.

## Local dimension of the known solutions (CLAIM, numerical, mpmath)

Unknowns in the chart k = 1: w = (gam, bet, rho, hF, hFF, omF, lFF, lGG). Jacobian of (xi_2, ..., xi_2M) in w, rows
scaled to norm 1.
- **Conic** (`family_conic.txt`, 34 digits, M = 11): singular values 3.19, 0.89, 1.4e-2, 5.5e-3, 5.9e-4, 2.5e-4,
  1.15e-7, 2.29e-8. Rank 8: isolated, as M277 says (rigid). Two directions are soft by 1e-7.
  First reading was wrong: float64 with forward differences showed a null direction and the unused equations
  stayed below 1e-7 along it (`conic_family.py`); in mpmath the curve {xi_2 = ... = xi_14 = 0} has
  d_8..d_11 = 2e-11..8e-11 at distance 1e-3 from the conic: nonzero, linear in the distance. No family.
- **P*** (`rank_pstar.txt`, 90 digits, M = 14, relative columns): 3.74, 1.45e-6, 1.3e-9, 1.1e-13, 3.2e-18, 2.9e-21,
  1.3e-26, 2.8e-33; stable under M = 8, 10, 14; the Jacobian is good to about 1e-45. Rank 8: isolated.
- **Why so soft (heuristic).** High Taylor coefficients at one point are governed by the nearest complex
  singularities of the perturbed solution (Darboux). All rows xi_2m are almost the same few linear functionals, and
  each further condition adds information suppressed by a power of (r_1/r_2). At P* the nearest singularity of a
  perturbed orbit is the complex zero of Q at 0.083 i (the field has 1/Q): row norms grow like 300^m.
  So conditions at one point are the wrong formulation for a search; conditions along the real orbit are needed.

## Dead ends

- **Multistart on the Taylor conditions in float64** (`search.py`, `lm.py`). Newton with forward differences fails
  from 1 % perturbations of the conic (40 of 40). Levenberg-Marquardt with complex-step Jacobians (exact): from
  relative perturbations 1e-3, 6 of 12 return to the conic's valley (end points 3e-3..2e-2 away, scaled residual
  1e-11); from 1e-2, 0 of 12; from 1e-1, 0 of 16. The iteration reaches the 2-dimensional set {xi_2 = ... = xi_12 = 0}
  and creeps there. What might still work: the same in extended precision, sheet by sheet (two soft equations on a
  2-dimensional sheet).
- Complex-step derivatives in engine B: invalid, the base state is complex. Replaced by dual numbers.
