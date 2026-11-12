# C7: vacuum and force-free fields

## Why this lane

Without a pressure gradient the flux function ψ is an extra unknown, the one-system form does not apply, and
with closed field lines ψ is not even unique. Exact non-symmetric vacuum fields with nested tori appeared
only weeks ago (`refs/vacuum_closed_line_field.tex`, l. 137; `refs/vacuum_nested_surfaces.tex`, l. 250) and
have been tested only partially. Vacuum problems are linear in the potential, so complex-analytic and
separation-of-variables tools apply that are useless for the full problem.

Conditions for a vacuum candidate B = ∇χ, Δχ = 0 (χ multivalued), with B·∇ψ = 0: the two-term form
(B × ∇ψ)·∇B = F(ψ) B·∇B, or the triple product (∇ψ × ∇B)·∇(B·∇B) = 0; in the resonant closed-line case
instead B·∇B = 0.

## Plan

1. First, quick: test the fields of `refs/vacuum_nested_surfaces.tex` numerically on off-axis surfaces,
   including deformed profiles and degenerate moduli. The earlier check is an on-axis pole-counting argument
   for the undeformed, non-degenerate families only (`reports/quasisymmetric_search.tex`). Template:
   `src/test_vacuum_closed_line_qs.py`.
2. Generalise the Weierstrass-polynomial construction of `refs/vacuum_closed_line_field.tex` beyond the one
   cubic that was excluded: other polynomials, other choices of surfaces through the closed lines. For
   B = ∇φ with closed lines parametrised by φ, |B| = 1/|X_φ|.
3. Resonant vacuum fields. B·∇B = 0 with B = ∇χ means χ is harmonic and ∞-harmonic (∇χ·∇|∇χ|² = 0). Then
   ∇·(∇χ/|∇χ|) = 0, so the level sets of χ are minimal surfaces and |∇χ| is constant along their orthogonal
   trajectories (orchestrator's remark; verify). Examples: the azimuth (planes) and azimuth + cz (helicoids),
   both symmetric. Find the classification in the literature (functions that are p-harmonic for two values of
   p; harmonic functions with minimal level sets; foliations by minimal surfaces with a Jacobi-field lapse).
   If only planes and helicoids occur, post the `LEMMA` "resonant vacuum quasisymmetry is symmetric"; if not,
   the exceptions are candidates.
4. Non-resonant vacuum: Whittaker's integral representation, R-separable coordinates (ellipsoidal,
   paraboloidal, cyclidic), fields with algebraic potentials; ψ is to be found with the field.
5. Force-free fields ∇ × B = λB. For constant λ the equation is linear, so solutions with different symmetry
   axes can be superposed; test whether any superposition has an exact invariant ψ and quasisymmetry.
6. Weakly non-axisymmetric expansions around the closed-line field B = ∇φ, where ψ is free at zeroth order
   (Plunk and Helander, J. Plasma Phys. 2018, found first-order solutions quasi-axisymmetric on one surface
   only, and no global ones): check their statement and push the count to second order.

## Reporting

A vacuum or force-free field that passes is a `FOUND` with the note "no pressure gradient". A classification
that closes a sub-case is a `LEMMA`; P1 and P2 need to know which vacuum branches are closed.
