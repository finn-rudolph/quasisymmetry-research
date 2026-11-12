# C5: ansatz brute force

## Why this lane

The recent exact non-symmetric equilibria were found by coordinate-map ansätze with finite Fourier content
(`refs/equilibria_arbitrary_field_periods.tex`, families l. 176, derivation l. 914; Landreman's families,
`refs/analytic_3d_equilibrium.tex`, l. 106 and l. 466). None of them had quasisymmetry built in.
`SEARCH_INSTRUCTIONS.md` lists "the same ansatz with the parallel-current condition added" as direction 2.
This lane is the computational lottery: wide ansatz spaces, numerical solves to round-off, exact
reconstruction of whatever survives.

## Formulation

Lagrangian map x(a, b, ζ) with B = ∂x/∂ζ:

- ∇·B = 0 iff the Jacobian det[x_a, x_b, x_ζ] does not depend on ζ;
- force balance iff the acceleration x_ζζ is a gradient, x_ζζ = ∇W with W = p + B²/2 (field lines are
  trajectories of a particle in the potential −W; the energy is −p);
- quasisymmetry: J·B = −C(p) − D(p) B², or the triple-product form, or "W is invariant under J + D B".

Already excluded (see both reports): harmonic potentials of type diag(1,1,4) and their affine images,
spherically symmetric W, affine u, the published families.

## Plan

1. Quick, first: test the families of `refs/equilibria_without_stellarator_symmetry.tex` (l. 108, l. 373) for
   quasisymmetry with `qsdiag` (template `src/test_nfp_families_qs.py`). They are listed as not yet tested.
2. Finite-Fourier maps: x = Σ_k X_k(a, b) e^{ikζ} with few harmonics and X_k polynomial or rational in (a, b),
   several frequency patterns (1:1:2 is the published one; try 1:2:3, 1:1:3, 2:3:4, mixed). Impose the three
   conditions as polynomial identities in the coefficients, solve by Levenberg–Marquardt from many random
   starts in float64, refine survivors with `mpmath`, and recognise exact values. Discard solutions with a
   Killing symmetry (`System.killing_defect` in `src/pjets.py`, or a direct fit of a Killing field) and
   isodynamic ones. Fix gauges that make a symmetric solution impossible, otherwise the solver falls into the
   symmetric families.
3. Other trajectory families: superintegrable and separable potentials beyond the oscillator and Kepler
   (Smorodinsky–Winternitz, anisotropic oscillators with other resonances, Stäckel systems), where closed
   orbits come in families and the maps have finite Fourier or elliptic-function content.
4. Polynomial and rational Cartesian fields: B of degree ≤ 4 with polynomial p. The conditions ∇·B = 0,
   ∇ × (J × B) = 0 and (∇p × ∇B²)·∇(B·∇B²) = 0 are polynomial identities, hence algebraic equations in the
   coefficients. Solve numerically, filter as in step 2, and check for compact nested tori.

## Reporting

For each class post either a candidate or a `DEAD` line of the form "no non-symmetric quasisymmetric member in
class X up to size Y (numerical, n starts)". Keep the scripts reusable (`TOOL` lines): other agents may want
the solver for their own ansatz.
