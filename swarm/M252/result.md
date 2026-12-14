# M252 result · `QS.ResonantBand.frenet_moment` (32)

**No GAP.** Every step agrees with S6 690–728 and Q5 §§3a–b. Both remaining open lemmas are pointwise
jet identities, and an exact symbolic reduction (below) confirms both.

## Statement

**`QS.ResonantBand.frenet_moment`** (now in `lean-pressure/QS/Proofs/ResonantBandMoment.lean`, statement
unchanged): **proved except for two named `sorry` lemmas**, `QS.ResonantBand.jet_energy` and
`QS.ResonantBand.jet_moment` (`QS/Proofs/ResonantBandJets.lean`). Status line of `check.sh`:
`QS.ResonantAzimuthal.proof  frozen  sorry: QS.ResonantBand.jet_energy, QS.ResonantBand.jet_moment`.
`QS.ResonantAzimuthal_witness.proof` remains proved. Everything else on the path is axiom-clean.

### The two open lemmas

They are pure local calculus. Each is stated for any `FrenetHyp W T f`: a unit field with `div T = 0`,
`∇_T T = κ = ∇f`, `T ⊥ κ ≠ 0` on an open `W`. Neither involves the action, the band or orbits. Notation:
`V = T × κ = kL`, `x = frenetRate`, `τ = frenetTorsion`, `λ = frenetTwist = curl T · T`,
`y = τ - λ/2 = driftY`, `w = k² = curvSq`, `E = x² + y² + w/4 = energyF`, and
`S = 2(y x' - x y') - (4E - w/2) y = momentF`. Primes are derivatives along `T`.

```lean
theorem jet_energy : ∀ (W : Set E3) (T : E3 → E3) (f : E3 → ℝ), FrenetHyp W T f →
    (∀ z ∈ W, fderiv ℝ (frenetTwist T) z (T z) = 0) →
      ∀ z ∈ W, fderiv ℝ (frenetTwist T) z (cross (T z) (gradient f z)) =
        4 * fderiv ℝ (energyF T f) z (T z) := sorry

theorem jet_moment : ∀ (W : Set E3) (T : E3 → E3) (f : E3 → ℝ), FrenetHyp W T f →
    (∀ z ∈ W, fderiv ℝ (frenetTwist T) z (T z) = 0) →
      (∀ z ∈ W, fderiv ℝ (energyF T f) z (T z) = 0) →
        ∀ z ∈ W, fderiv ℝ (energyF T f) z (cross (T z) (gradient f z)) =
          fderiv ℝ (momentF T f) z (T z) := sorry
```

- **`jet_energy`** is `Vλ = 4E'` (S6 700–702; Q5 “First moment”: `Δ(Tf) = 4E' - Vλ` with `Tf ≡ 0`).
- **`jet_moment`** is `VE = S'` where `E' ≡ 0`. This is S6 702–705, `DE = S'` with `D = V + λT`, and
  `DE = VE` once `E' ≡ 0`.
- **Why open.** Both need second derivatives of `T` and third (`jet_energy`) or fourth (`jet_moment`)
  derivatives of `f`. They also need the constraints `|T|² = 1`, `⟨T,κ⟩ = 0`, `DT(T) = κ` and `div T = 0`
  differentiated twice or three times, and the symmetry of `D²T`, `D³f` and `D⁴f`. None of that higher
  frame calculus is in Lean yet; M240 stopped at first derivatives. I did not attempt it in the remaining
  time.
- **Evidence that they hold as stated (exact, internally checked).** `swarm/M252/review/jetreduce.py`
  normalizes `T(0) = e₀` and `∇f(0) = (0,k,0)`; this costs no generality, by rotation, translation and
  scaling. It treats the jets of `T` and `f` up to order 4 as symbols and solves the differentiated
  constraints order by order for pivot jets. The rows with no pivot give the compatibility polynomials,
  which vanish on the jets of every `FrenetHyp` field.
  - `Tλ` reduces to 0.
  - `Vλ - 4E'` is **exactly one of the order-3 compatibility polynomials**, so `jet_energy` is an
    integrability condition of `FrenetHyp` itself.
  - The numerator of `VE + λE' - S'` has remainder **0** on division by the compatibility polynomials.
    So `jet_moment` holds even without `E' ≡ 0`, in the form `VE + λE' = S'`.
  - The runs at `k = 2` and `k = 3/7` are in `review/jetreduce_k2.txt` and `review/jetreduce_k3_7.txt`
    (sha256 of the script `fc226b7d…77ed7`, command `swarm/sw run M252 swarm/M252/review/jetreduce.py 4 <k>`).
  - Sampling random jets order by order fails: the system has hidden integrability conditions at
    order 3, being overdetermined (two unknown directions, three equations). That is why the check
    works by reduction.
- **How they are used.** `ResonantBandConstants`:
  - `energy_const`: `E' = 0` on the band over `D`. By `along_V_along`, `Vλ` is constant along `T`.
    `jet_energy` makes it `4E'`, and `orbit_eq_zero` on the closed field line forces it to vanish.
  - `moment_const`: `S' = 0`. With `E' ≡ 0`, `VE` is constant along `T`, `jet_moment` makes it `S'`, and
    the same periodicity argument applies.

  Both feed `FrenetHyp.orbit_rigid`. The hypothesis `Tλ ≡ 0` is supplied from `Bλ = 0` (M240's
  `fderiv_twistB_field` and `frenetTwist_eq`, here `fderiv_frenetTwist_along`). It also follows from
  `FrenetHyp` alone, since `div curl T = 0` and `curl T = λT + T × κ`, so it could be dropped.

## What is proved (all axiom-clean: `propext`, `Classical.choice`, `Quot.sound`)

| module (new, `lean-pressure/QS/Proofs/`) | content |
|---|---|
| `ResonantBandEndgame` | `endgame_of_moments`: S6 706–728 on one closed orbit, via `PeriodicMoment.stationary_S_moving` |
| `ResonantBandScalars` | `curvSq`, `driftY`, `energyF`, `momentF`; smoothness on `W`; `FrenetHyp.orbit_rigid` |
| `ResonantBandOrbit` | the closed unit-speed field line `γ(u) = Φ(μu)x₀`, `μ = |B(x₀)|/c`, period `2π/|μ|`; `exists_band_orbit` |
| `ResonantBandRates` | `α' = 0`, `ζ' = (λ - 2τ)α + 2xζ` pointwise (Q5's `a' = -xa`, `d' = (λ-2τ)a + xd`) |
| `ResonantBandReturn` | `zero_integral`: `∫₀^P y/k² = 0` (S6 692–698) |
| `ResonantBandCommute` | `fderiv_T_cross_κ`, `fderiv_V_T` (`[T,V] = 0`), `along_V_along`, `orbit_eq_zero` |
| `ResonantBandConstants` | `fderiv_frenetTwist_along` (`Tλ = 0`), `energy_const`, `moment_const` (from the jet lemmas) |
| `ResonantBandJets` | the two open jet lemmas |
| `ResonantBandMoment` | `frenet_moment`, and `frenet_scalars_eq_zero`, `frameHyp_band` moved here from `ResonantBandClosure` |

`frenet_moment` was moved out of `ResonantBandFrenet` to sit after its prerequisites, as M240's review
suggested (`ResonantBandLocal` now imports `ResonantBandMoment`). The imports stay acyclic. The import
closure of `QS.Proofs.ResonantAzimuthal` (53 modules) contains nothing from 33–35 or 40. The new proof
imports are 03's `AngularDefectFlow`, for the variational equation and `DΦ` of the return, and companion
10's `PeriodicMomentConstant`, `PeriodicMomentIdentities` and `PeriodicMomentCalculus`, for
`stationary_S_moving`. No frozen file or other lane's file was changed.

## Signs, orientation, return

- **Either sign of `c`.** `μ = |B(x₀)|/c` and `P = 2π/|μ|`, so `μP = ±2π`. `sameAngle_period` covers both
  signs, the free action gives `Φ_{μP} = id` on `V`, and `fderiv_eq_self` on the open `V` gives
  `DΦ_{μP}(x₀) = id`.
- **Spatial derivative of the return.** It is used for `Z(P) = Z(0) = κ(x₀)`, where `Z(u) = DΦ_{μu}(x₀)κ(x₀)`.
  The variational equation is `Z' = μ DK(Z)`. On the band `K = c|B|⁻¹T`, so
  `μ DK(Z) = DT(Z) + (…)T`, since `μ c |B(γ)|⁻¹ = 1` with `|B|` constant on orbits. The `T` component
  drops out of both pairings.
- **Orientation.** `L = T × N` and `V = T × κ` are fixed by the definitions of `frenetTorsion`. Reversing
  `T` changes no hypothesis of `FrenetHyp`'s form. The jet check uses an `SO(3)` normalization, so no
  reflection is involved.

## Where the route departs from the source

1. **Zero integral.** I used the unnormalized coordinates `α = ⟨Z, κ⟩` and `ζ = ⟨Z, T × κ⟩`, with
   `Z(0) = κ(x₀)`, instead of Q5's `a, d`. Then `α ≡ k(x₀)² ≠ 0` and `(ζ/k²)' = -2αy/k²`. The pointwise
   identities are proved in the frame, as M240 did for `DT`.
2. **Two constants.**
   - S6 commutes `D = V + λT` with `T`. I use `V` alone: with `E' ≡ 0`, `DE = VE`, and `[T,V] = 0` is
     proved directly (`DV(T) = DT(V) = x(T×κ) - τκ`).
   - `T(Vg) = Dg([T,V])` comes from the symmetric second derivative when `Tg ≡ 0`, without Jacobi.
   - Periodicity is one lemma, `orbit_eq_zero`: a `T`-constant function that is a `T`-derivative vanishes
     on a closed orbit.
3. **Endgame.** I did not redo S6's `H`, `bH` constant and continuation across zeros. I used the
   project's `PeriodicMoment.stationary_S_moving`, which is axiom-clean. Its `Moments.S` is `-S₆/2` and
   `r = E - w/4`. It gives one `c` with `x' = -w/4 + cy/w` everywhere, and integration over a period
   against the zero integral gives `∫w = 0`, a contradiction. This is the review's remark under
   “Existing Lean result for the zero set”.
4. **`Tλ = 0`** comes from M240's `Bλ = 0`, transferred to `λ = curl T · T`. It is not re-derived.

## Proposed changes to frozen statements

None.

## What I noticed

- `jet_energy` is exactly an order-3 integrability condition of the overdetermined system `FrenetHyp`.
  A Lean proof can follow the reduction: one linear combination of the twice-differentiated constraints.
  The reduction's `E`-row gives the coefficients in the normalized frame.
- `jet_moment` holds in the stronger form `VE + λE' = S'`, which is S6's `DE = S'` with no assumption on
  `E'`. This agrees with Q5's residual `4yE' - yVλ` together with `jet_energy`.
- The hypothesis `Tλ ≡ 0` of both jet lemmas is automatic (`R0 = 0` in the reduction, and
  `div curl T = 0`).
- Reusable lemmas:
  - `FrenetHyp.orbit_rigid`: any closed orbit with `E' = S' = 0` and `∮ y/w = 0`;
  - `endgame_of_moments`: pure real analysis;
  - `FrenetHyp.along_V_along` and `orbit_eq_zero`;
  - `FrenetHyp.fderiv_T_cross_κ` (`DT(T×κ) = T × ∇_Tκ`) and `inner_fderiv_T_cross_add`;
  - `exists_band_orbit`.
- Lean notes:
  - After `set N := k⁻¹ • κ`, `rw [map_smul]` unfolds `N` silently. `clear_value` stops it.
  - `HasDerivAt.div` needs `Mathlib.Analysis.Calculus.Deriv.Inv` imported. Without it, `.div` resolves
    to a nonexistent `HasFDerivAtFilter.div`.
  - `HasFDerivAt.smul` produces the Pi form `(fun y => c y) • T`. State the `EventuallyEq` in that form.
  - Integrals in a public statement need a `public import` of `IntervalIntegral.Basic`. Otherwise the
    statement elaborates to `sorry = 0` with only an error later.

## Check

`SW_TIMEOUT=3600 swarm/sw lean-pressure M252 check.sh` → **PASS** (exit 0) on the Lean files of
`3b3731a`. These are unchanged since; later commits touch only `swarm/M252/`. Register and hashes, the
forbidden-construct search and the build passed, with 55 declarations using `sorry` package-wide. The axiom
audit status for 32 is as above. No comparator was run, since 32 is not yet sorry-free.
