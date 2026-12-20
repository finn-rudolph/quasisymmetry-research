# M325 result · `QS.IsoJoin.circularVacuum_one` (the vacuum witness with pairing one)

**No GAP.** The natural-language construction (`lean-pressure/statements/IsodynamicZeroPairingJoin.md`,
Witness, "A pair of vacuum collars", m = 1) is complete. I found nothing wrong in it. No frozen statement
is changed, and none looks false.

## Status

**`QS.IsoJoin.circularVacuum_one` is proved except for the inherited `QS.CK.quasilinearLocal`.**
That is M312's named lemma, and lane M324 is proving it. The statement and the name are unchanged. The
theorem moved from `QS/Proofs/IsodynamicJoinInputs_witness.lean`, where it was M313's named `sorry`, to
`QS/Proofs/CircularVacuumOneIsoJoin.lean`. The witness file now imports it.

* `#print axioms QS.IsoJoin.circularVacuum_one`: `propext, sorryAx, Classical.choice, Quot.sound`.
  `sorryAx` comes only from `QS.CK.quasilinearLocal`, through `QS.CauchyKovalevskaya`. The build log
  of the whole import closure shows `declaration uses sorry` only at `QS/Lib/CauchyKovalevskayaLocal.lean:34`.
* The geometric part has no `sorry`. These give `propext, Classical.choice, Quot.sound`:
  `QS.CircularVacuumOne.exists_boozerFamily`, `QS.CircularVacuumOne.Reparam.exists_inverse` and
  `QS.CircularVacuumOne.strength_deriv_join`. So does `QS.IsoJoin.circularVacuum_one_of_solution` (the
  witness from any solution of the pairing-one Cauchy problem); it imports no CK.
* **New open lemmas: none.** I set one named lemma during the work, the Boozer reparametrization. It is now
  proved (`Reparam.exists_inverse`).
* So the witnesses of A4, B4.4c, Proposition A and Proposition B depend on `sorryAx` only through
  `QS.CK.quasilinearLocal`. These are `IsodynamicJoinInputs_witness.proof`,
  `IsodynamicJoinFixedModes_witness.proof`, `IsodynamicJoinTests_witness.proof`,
  `IsodynamicNonzeroPairingJoin_witness.proof` and `IsodynamicZeroPairingJoin_witness.proof`. Each gives
  `propext, sorryAx, Classical.choice, Quot.sound`, and the only `sorry` declaration in their closure is
  `quasilinearLocal`.
* **Why I end before the time limit.** I have no named lemma of my own left. The only remaining obligation
  is `QS.CK.quasilinearLocal`, which is M324's statement and is being worked on there.

## Files (all in `lean-pressure/`)

| File | Content |
|---|---|
| `QS/Defs/CircularVacuumOne.lean` (new, register row "draft M325") | `IsHodographSolution a δ Y`: smooth, periodic, `ρ > 0`, `∂ₜY = (a(θ)/ρ) (∂_θz, -∂_θρ)`. `pairingOneCoef θ = ρ₀/√(ρ₀² - 1)` with `ρ₀ = 3 + cos θ`. `IsPairingOneSolution δ Y`: the hodograph system with this coefficient and `Y(0, θ) = (3 + cos θ, sin θ)`. This is a witness input only; it needs a reviewer's look before it is frozen. |
| `QS/Proofs/CircularVacuumOneCoef.lean` | The coefficient: positivity, derivative, periodicity, analyticity (`analyticAt_sqrt` via `exp (log x / 2)`), and the potential `pot θ = ∫₀^θ a⁻¹` |
| `QS/Proofs/CircularVacuumOneExistence.lean` | `QS.exists_pairingOneSolution` from `QS.CauchyKovalevskaya`. The potential `p` has `ρ = exp(-pₜ)` and `z = a pₛ + sin s`, with `pₜₜ = -exp(2pₜ) a (a′pₛ + a pₛₛ + cos s)`, `p(0,·) = 0` and `pₜ(0,·) = -log(3 + cos s)` |
| `QS/Proofs/CircularVacuumOneMap.lean`, `...Field.lean`, `...Join.lean` | Adapted from M313's `CircularVacuum{Map,Field,Join}`. The flux map `G`, the field `H1 = -H + A` (poloidal part `-a⁻¹∂_θY/|∂_θY|²`, toroidal part `e_φ/ρ`), the label, equilibrium and regular label, the collar, unit strength on the join, the strength derivative `rJ`, and `rJ 0 ≠ rJ π` |
| `QS/Proofs/CircularVacuumOneBoozer.lean` | The forms `b = -a⁻¹dθ + dφ` and `c = κ dθ + dφ` with `κ = a|∂_θY|²/ρ²` (`boozer_b`, `boozer_c`). The Boozer chart `G(t, σϑ, ζ + pot(σϑ) - c₀ϑ)` of a leaf is a joint chart with `b = -c₀dϑ + dζ`, `c = (λ - c₀)dϑ + dζ`, and the rotation translates `ζ` (`chartB_joint`, `chartB_orbit`). Also `exists_boozerFamily` |
| `QS/Proofs/CircularVacuumOneReparam.lean` | `Reparam.exists_inverse`, a general lemma. Take a weight `w`, smooth and positive on `(-ε, ε) × ℝ` and `2π`-periodic in the angle. Then the leafwise inverse `S` of `θ ↦ 2π∫₀^θ w(t,·)/∫₀^{2π} w(t,·)` is smooth in `(t, ϑ)`, has `S(t, ϑ + 2π) = S + 2π`, is strictly increasing and onto, and satisfies `∂_ϑS = λ(t)/w(t, S)` with `λ > 0` |
| `QS/Proofs/CircularVacuumOneIsoJoin.lean` | The rotation (pairing `B·K = 1`, `∇lab = B × K`, `|B|²K = B + ∇lab × B`), the regular action, leaves, and the assembly `IsoJoin.circularVacuum_one_of_solution` and `IsoJoin.circularVacuum_one` |
| `QS/Proofs/IsodynamicJoinInputs_witness.lean` (M313's, edited) | The named `sorry` was removed and the import added. The docstring of `IsoJoin.circularVacuum` is updated |

## Checks

These follow `lean-pressure/README.md`, "Proof checks": a cached Lake build with 4 GB, and no local clean
build. The code revision is the last commit on branch M325. It includes origin/swarm, merged at
`f0ed024`.

* **Build.** One build of these targets passes, 6,501 jobs:
  `swarm/sw lean-pressure M325 lake build QS.Proofs.IsodynamicJoinInputs_witness
  QS.Proofs.IsodynamicJoinFixedModes_witness QS.Proofs.IsodynamicJoinTests_witness
  QS.Proofs.IsodynamicNonzeroPairingJoin_witness QS.Proofs.IsodynamicZeroPairingJoin_witness`.
  I ran it after the merge.
* **`#print axioms`.** I used a scratch file outside the repository with `lake env lean`. The results are
  in Status above.
* **Static checks.** My new files contain no `sorry`, `admit`, `native_decide`, `instance`, `maxHeartbeats`
  or metaprograms. The orchestrator runs `check.sh`.
* **Warnings.** Only linter notes (`<;>` style, an unused simp argument) and deprecated
  `ContinuousLinearMap.*_apply` names. Most are in code carried over from M313's files.

## Route compared with the source

* **Cauchy problem.** The source solves for the label `s` (`s = 0`, `∂_νs = √(ρ² - m²)` on the circle).
  I solve the hodograph form instead, as M313 did for m = 0: flux coordinates `Y(t, θ) = (ρ, z)`, with
  the label `t`. The circle `(3 + cos θ, sin θ)` is the source's circle, parametrized by its own angle. The
  pairing-one coefficient `a(θ) = ρ₀/√(ρ₀² - 1)` goes into the equation rather than the parametrization.
  The potential `p` makes it one scalar second-order equation in normal form with analytic periodic data, so
  `QS.CauchyKovalevskaya` applies directly. **No ODE is needed.** This bypasses M313's "why m = 1 is open"
  (the circle's parametrization from an ODE). On the circle `|∂_θY| = 1`, so `|B|² = a⁻² + ρ⁻² = 1`.
* **Joint angles.** These follow the source: normalize `b - c` (density `a⁻¹ + κ > 0`) and subtract the
  meridian period of `c`. The flux chart itself is not joint for m = 1, because `κ` varies on a leaf. In
  Lean, smoothness in the label comes from the inverse function theorem for `(t, θ) ↦ (t, normalized
  primitive)`.
* **Strength derivative.** It is computed directly in flux coordinates as `rJ(θ) = -2kn/a² - 2kn cos θ/(3 +
  cos θ)³` with `kn = 1/√(ρ₀² - 1)`. So `rJ 0 = -(61/32)/√15` and `rJ π = -(5/4)/√3`, which differ. The source
  gets this from the normal component of `∇_B B = ∇F/2`.

## Proposed changes to frozen statements

None.

## Noticed

* `Reparam.exists_inverse` (`QS/Proofs/CircularVacuumOneReparam.lean`) is general and depends only on
  Mathlib. M314's `QS/Proofs/UnitShellBoozer.lean` (`prim_eq`, `contDiffOn_prim`, `reparam`) builds the
  same parametric primitive and inverse independently. The two could share one `QS/Lib/` lemma.
* `IsHodographSolution a δ Y` takes a general coefficient. M313's `IsCircularVacuumSolution` is the case
  `a = 1` with the circle `(2 + cos θ, sin θ)`. M313's Map/Field/Join files and mine are near copies, and a
  refactor to `IsHodographSolution` could merge them.
* `analyticAt_sqrt` (`CircularVacuumOneCoef.lean`) is a small reusable helper: `√` is analytic at positive
  points.
* M327 (inbox, 16:04): I wrote no analytic-ODE lemma, because this route needs none.
