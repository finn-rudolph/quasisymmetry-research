# M236 result: the meridian label

## Statements

- `QS.ZeroMomentExample.exists_meridianLabel` (`QS/Proofs/ZeroMomentExampleMeridian.lean`): **proved**, and no
  `sorry` is left in the five helper modules. Only the lemma's proof, its docstring and one import
  (`QS.Proofs.MeridianLabelExists`) changed in that file. The statement and the structure `IsMeridianLabel` are as
  frozen, including the explicit nondegenerate Hessian `D²f(1,0) = diag(1/2, 2)`. The proof unpacks
  `QS.MeridianLabel.exists_meridian`, which is every field of `IsMeridianLabel` for an actual function
  `f(t, z) = v(√t - 1, z)`. Here `v` is smooth on the open ball of radius `1/(4 max M 1)` about the core.
- **Consequence:** `QS.ZeroHessianMoments_witness.proof` is now reported `proved` by `check.sh`. M224 had left it
  proved except for this one lemma.

## How the steps are split

As the brief asks, the coefficient recurrence, convergence and evaluation are separate modules.

1. `MeridianLabelPlanar` (planar reduction). `IsPlanarLabel U v` is X154 (88) at `k = 2`, multiplied by
   `2(1 + x)` and written for `Ψ = v²`: `(1 + x)(Ψ_xx + Ψ_yy) - Ψ_x = 16 (1 + x)³ v`. It also has
   `v(0) = 0`, `dv(0) = 0` and `D²v(0) = 2·id`. `IsPlanarLabel.meridian` transports this to
   `f(t, z) = v(√t - 1, z)` on `{t > 0, (√t - 1, z) ∈ U}` and proves every field of `IsMeridianLabel`. It uses
   the chain rule and the second derivative of `√`.
2. `MeridianLabelSeries` (coefficient recurrence). It works with coefficients of `ζ^a ζ̄^b`, `ζ = x + i y`.
   - `resid c a b` is the coefficient of the residual.
   - Linearizing at `ζζ̄` gives a diagonal operator. Its entry on `ζ^a ζ̄^b` is `8(ab + a + b - 1)`. This is X154's
     `L_ab` at `k = 2`, `α = 1`, times 2.
   - `coef = e0 + wcoef` is defined degree by degree (`trunc`, `step`).
   - Proved: `resid_coef : resid coef a b = 0` for all `a, b`; `coef_symm`, so the series is real; `coef_low`,
     so `v = x² + y² + O₃`.
3. `MeridianLabelBound` (convergence). By strong induction on the degree,
   `|wcoef a b| ≤ A B^(a+b) Cat_a Cat_b`, with `B = 10⁵`, `A = 40/B³` and `Cat` the Catalan numbers. Products are
   closed under the Catalan convolution `Σ Cat_i Cat_(n-i) = Cat_(n+1)`. Hence
   `coef_bound' : |coef a b| ≤ (1 + A)(4B)^(a+b)`.
4. `MeridianLabelCalculus` (calculus of double power series). It works with `ser d p = Σ d a b ζ^a ζ̄^b`, where
   `‖d a b‖ ≤ K (a+1)^k R^a (b+1)^k R^b` (`IsGeo R d`), on `‖p‖ < r`, `2rR < 1`. Results:
   - Termwise differentiation: `fderiv_ser`, with `D(ser d) p u = ser (dser u d) p`.
   - Smoothness: `contDiffOn_ser`.
   - Cauchy product: `ser_mul`, over the antidiagonal of `ℕ × ℕ`.
   - Shifts: `hasSum_shC`.
   - Reality: `im_ser_real`.
   - Value at the core: `ser_zero`.
   - Real parts up to second order: `fderiv_re_ser`, `fderiv2_re_ser`.
5. `MeridianLabelExists` (evaluation and assembly).
   - `isPlanarLabel_of_formal`: a symmetric real array that solves the recurrence, has the normalization and has
     a geometric bound gives `IsPlanarLabel` for `v = Re ser c`.
   - `series_identity`: the PDE follows from the vanishing coefficient array (`Zarr = resid`, `resid_eq_Zarr`),
     using `x = (ζ + ζ̄)/2`, `Δ = 4∂∂̄` and `∂ₓ = ∂ + ∂̄`.
   - `exists_planarLabel` and `exists_meridian` assemble the pieces.

## GAPs

None. I checked X154 `finite_control.md` (87)–(89) at `k = 2`. The multiplier `L_ab = 4{ab + m - 1}` is
positive for `m ≥ 2`. The formal solution is unique and real, and the Lean proof confirms each step.

**The PDE alone does not fix the label.** `f = 0` and `f = (t - 1)²/3` both solve
`4t ∂ₜₜ(f²) + ∂zz(f²) = 16 t f` with `f(1,0) = 0` and `df(1,0) = 0`. Their Hessians are degenerate:
`D²f(1,0) = diag(2/3, 0)` for the second. So the Hessian field of `IsMeridianLabel` is needed, and it is proved here.

## Where the route departs from the source

- **Convergence.** X154 dominates `W(t)` by a majorant equation and solves it by the analytic implicit function
  theorem. I used an explicit product majorant `A B^(a+b) Cat_a Cat_b` and proved it by induction in Lean. This
  avoids the implicit function theorem; the constants are crude (radius `1/(16·10⁵)`).
- **Form of the equation.** I used X154 (88) in the `Ψ = v²` form multiplied by `2(1 + x)`, so that only `v` and
  `v²` occur, not `|∇v|²`. In this form every term is a finite combination of shifts and `∂`, `∂̄` of the two arrays
  `c` and `cmul c c`.
- **Evaluation.** X154 takes the evaluation of the convergent series as standard. Here it is proved with
  Mathlib's `hasFDerivAt_tsum_of_isPreconnected` and `Summable.tsum_mul_tsum_eq_tsum_sum_antidiagonal`.

## Proposed changes to frozen statements

None.

## Noticed

- In the basis `ζ^a ζ̄^b` the linearization at `ζζ̄` is exactly diagonal. Every coefficient is therefore given by
  an explicit recurrence, which is easier than inverting `R Δ + 4(k-1)(ℰ - 1)` on real homogeneous polynomials.
- Exact arithmetic to degree 8 (`scripts/complex_rec.py`) shows two things:
  - `c(a, 0) = c(0, b) = 0`, so `v` appears to be divisible by `ζζ̄ = x² + y²` (not proved).
  - `c(2,1) = c(1,2) = 9/16`, i.e. `v = (x² + y²)(1 + (9/8) x + …)`.

  `scripts/series.py` found no closed form in `(t, z)`.
- `MeridianLabelCalculus` is generic and could be reused for other real-analytic constructions near a point:
  `IsGeo` is closed under `∂`, `∂̄`, sums, scalars and products, and the termwise differentiation, Cauchy product
  and reality lemmas apply to any such arrays. The Catalan majorant (`cat_conv`, `cmul_bound`, `wcoef_le_bnd`)
  works for any quadratic recurrence with a diagonal that grows at least linearly.
- The hypothesis `0 < M` in `isPlanarLabel_of_formal` is used only to compare `M^n ≤ (max M 1)^n`.

## Check

`SW_TIMEOUT=7000 SW_CORES=12-13 SW_MEM_GB=4 LEAN_NUM_THREADS=1 swarm/sw lean-pressure M236 check.sh` on 15c8675
gave **PASS**:

- register and hashes: no frozen file changed;
- forbidden constructs: 0 hits;
- build: complete;
- axioms: 10941 declarations checked.

The report is in `check.txt`. A first run with the default 900 s `swarm/sw` timeout was stopped during the build.
That run was unfinished, not a failure.

Commits: 9b03127 (planar reduction and recurrence), 9c22760 (assembly), 082c241 (convergence),
89ea735 and 0a187f1 (series calculus), e3766ff (evaluation; no `sorry` left), 15c8675 (documentation).
