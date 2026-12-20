# M312 · result: `QS.CauchyKovalevskaya`

The Lean revision is `549a080` on branch M312, merged with origin/swarm at `742def1` (which includes M315's
`normalCoordinates` proof) in the commit that adds this line. The Lean files did not change in that merge, and
the checks below were re-run after it. The task
is the 13:58 scope change: prove `QS.CauchyKovalevskaya` from `lean-pressure/QS/Lib/CauchyKovalevskaya.lean`,
with its statement unchanged. The proofs are in [proof.md](proof.md).

## Status

**No GAP.** The statement is true as stated, and its hypotheses are what the proof uses (see "Noticed").

| Statement | Status |
|---|---|
| `QS.CauchyKovalevskaya` (X320) | **proved except for one named `sorry` lemma**, `QS.CK.quasilinearLocal` |
| `QS.CK.periodicCauchyKovalevskaya` (new, Glue) | proved from the two below |
| `QS.CK.germUniqueness` (new, Unique) | **proved**, axioms `propext`, `Classical.choice`, `Quot.sound` only |
| `QS.CK.localExistence` (new, Local) | proved from `quasilinearLocal` |
| `QS.CK.quasilinearLocal` (new, Local) | **open**, named `sorry` |

**Why `quasilinearLocal` is open.** It is the classical quasilinear first-order Cauchy–Kovalevskaya
theorem, local about one point, with values in a finite-dimensional space E. Sources:
- Evans, *PDE*, §4.6.3, Theorem 2;
- Folland, *Introduction to PDE*, Theorem 1.25;
- Dubrovin–Bertola, *Istituzioni di Fisica Matematica*, Modulo A (2019), §7, Theorem 7.3.

The pinned Mathlib has no CK theorem and no construction of multivariable power series. Proving it
means building that construction: the formal solution, the majorant comparison, and analyticity of
summable double power series; or an abstract Nirenberg–Nishida CK in a scale of Banach spaces. That
is a lane of several days, not a 30-minute step. [proof.md](proof.md) §4 gives the majorant proof and
a formalization plan.

**This is the only open obligation of the theorem, and it is new.** Neither `QS.CauchyKovalevskaya`
nor its new lemmas inherit any other obligation. `QS.CK.normalCoordinates`
(`CauchyKovalevskayaCurve.lean`, proved by M315) is separate. In the merged tree its axioms are
`[propext, Classical.choice, Quot.sound]`. I did not touch it.

## What was done

- **Gluing, periodicity and strip uniqueness** (proof.md §2) are proved.
  - Local solutions of one size come from compactness of [0,L] and translation by integer periods.
  - They are glued pointwise, u(t,s) = V_s(t,s), with germ uniqueness and the identity theorem on the
    convex box overlaps.
  - Periodicity is uniqueness for the translate by one period.
- **Germ uniqueness** (proof.md §1) is proved in full.
  - Induction on the order m of the time derivatives on the initial segment.
  - Along each vertical line, the two jets differ by O(tᵐ). F is C¹, hence Lipschitz, there. So
    uₜₜ − vₜₜ is O(tᵐ) and its Taylor coefficients below m vanish.
  - The step between "coefficients" and "O(tᵐ)" uses Mathlib's `analyticOrderAt` in both directions,
    with `natCast_le_analyticOrderAt_iff_iteratedDeriv_eq_zero` and `isTheta_pow_sub`.
- **Second order to quasilinear first order** (proof.md §3) is proved.
  - The six unknowns are (u, uₛ, uₜ, uₛₛ, uₜₛ, uₜₜ).
  - The four defects p − uₛ, a − pₛ, b − qₛ and c − F(Ψ) all have zero time derivative and vanish at
    t = 0. So no ODE or uniqueness theorem is needed.
  - The box is first shrunk so that F is analytic along the solution's jets. Without that, `fderiv F`
    takes its junk value 0 there.

## Departures from the source (X320's docstring)

- **Gluing.** The docstring uses "finitely many rectangles and all their period translates". I glue
  pointwise from uniform-size local solutions about every point. The mathematical content (germ
  uniqueness plus identity theorem on connected overlaps that meet t = 0) is the same.
- **Kernel form.** The docstring applies a first-order theorem to (u, uₛ, uₜ). That system is fully
  nonlinear in (uₜₛ, uₛₛ) when F is. I reduce instead to the quasilinear system in six unknowns. The
  open kernel is therefore the quasilinear theorem, which is strictly weaker and is what the majorant
  proof treats directly.
  - An intermediate commit, `0d965f8`, has a proved reduction to the fully nonlinear (u, uₛ, uₜ) form
    (`CK.firstOrderLocal`). It was superseded and removed.
- **File layout.** The `CK` definitions moved verbatim from `CauchyKovalevskaya.lean` into the new
  `QS/Lib/CauchyKovalevskayaDefs.lean`, which `CauchyKovalevskaya.lean` imports publicly.
  - This was needed because the proof modules need the definitions, and `CauchyKovalevskaya.lean`
    must import the proof. Leaving the definitions there would make the import circular.
  - The theorem statement, its docstring and every definition are unchanged, as are the fully
    qualified names. The downstream files `CauchyKovalevskayaCurve`, `CauchyKovalevskayaWitness` and
    `swarm/X320/fit.lean` build unchanged.
  - **Merging:** a branch that edits the definitions inside `CauchyKovalevskaya.lean` will conflict.
    Those edits belong in `CauchyKovalevskayaDefs.lean` now.

## Proposed changes to frozen statements

None. `QS.CauchyKovalevskaya` is not in the register (it is in `QS/Lib`), and I kept it verbatim.

## Noticed

- **Uniqueness needs less than analyticity of F.** Germ uniqueness uses F only through C¹ on a
  neighbourhood of the initial jets: `comp_isBigO` needs `ContDiffAt ℝ 1`. So analytic solution germs
  are unique even for F that is merely C¹ there. The frozen statement assumes analytic F, which is
  fine.
- **Every hypothesis of `CK.Data` is used.** `period_pos` is used for the compact period, and
  `g_periodic`, `h_periodic` and `F_periodic` for the translates. `g_analytic`, `h_analytic` and
  `F_analytic` (at the initial jets only) are used for local existence.
- **Reusable lemmas** (public, `QS/Lib/CauchyKovalevskayaUnique.lean`):
  - `CK.analyticAt_d₁` and `CK.analyticAt_d₂`;
  - `CK.d₁_eventuallyEq` and `CK.d₂_eventuallyEq`;
  - `CK.hasDerivAt_row` and `CK.hasDerivAt_col` (partials as derivatives of line restrictions);
  - `CK.analyticAt_row`;
  - `CK.d₂_d₁` (mixed partials commute for analytic functions);
  - `CK.germUniqueness` itself.

  The private one-variable lemmas `isBigO_pow_of_iteratedDeriv`, `iteratedDeriv_of_isBigO_pow` and
  `comp_isBigO` are general. They could move to a generic `QS/Lib` file if another lane needs them.
- **The applications.** Both uses in X320's `fit.lean` are semilinear: the circular vacuum,
  Δψ = ψ_ρ/ρ, is linear, and the unit-strength shell, Δ*ψ = −ρ²P(ψ) − a′(ψ)/2, is semilinear. The
  general kernel is still needed, because the statement allows any analytic F.

## Checks

These are targeted cached builds under `swarm/sw lean-pressure M312`, within the 4 GB cap
(`lean-pressure/README.md`, Proof checks).

- `lake build QS.Lib.CauchyKovalevskaya QS.Lib.CauchyKovalevskayaCurve QS.Lib.CauchyKovalevskayaWitness`,
  after merging origin/swarm `742def1`: **Build completed successfully (4617 jobs).** The only warning
  is `declaration uses 'sorry'` at `CK.quasilinearLocal`. M315's curve and tube files build unchanged
  on top of the moved definitions, because `QS.Lib.CauchyKovalevskaya` re-exports `…Defs`.
- `lake lean scratch/M312-fit.lean`, a copy of `swarm/X320/fit.lean`: no errors.
- `lake lean scratch/M312-axioms.lean`, a copy of [axioms.lean](axioms.lean):
  - `QS.CauchyKovalevskaya`, `CK.periodicCauchyKovalevskaya`, `CK.localExistence` and
    `CK.quasilinearLocal`: `[propext, sorryAx, Classical.choice, Quot.sound]`;
  - `CK.germUniqueness`, `CK.wave_witness` and `CK.normalCoordinates`:
    `[propext, Classical.choice, Quot.sound]`.
- Forbidden-construct scan (`lean-pressure/check.py`, `forbidden`) on the five CK files
  (`CauchyKovalevskaya`, `…Defs`, `…Local`, `…Unique`, `…Glue`): no hits. The only `sorry` is the whole
  proof of the named lemma `CK.quasilinearLocal`.
- **Not run:** the package-wide `check.sh`. It belongs to the orchestrator's combined check, and the
  brief forbids a local clean build. No file in `QS/Defs`, `QS/Statements` or `QS/Data` changed, so the
  register needs no new rows.

**For review.** The new open lemma `CK.quasilinearLocal` needs a fresh reviewer to confirm that its
statement is the classical theorem and is true as stated. Points to check:
- the finite-dimensional E;
- analyticity of G at the single initial point;
- the global algebraic affinity hypothesis;
- the conclusion on a box.

proof.md §4 argues that it is.
