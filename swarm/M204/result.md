# M204 result · periodic moment rigidity (companion 10)

**No GAP found in the source.** The witness is proved. The theorem is proved except for the
differential-algebraic core of X156/rigidity §§2–4: with a nonconstant forcing polynomial, `S`
is constant on an arc with `xy ≠ 0` (`QS.PeriodicMoment.mixed_arc_S_const`). That lemma is
proved from two named open lemmas, which follow the source's two toolsets:
`mixed_arc_dependent` (§§2–3) and `mixed_arc_S_const_of_dependent` (§4). All other steps are
proved in Lean, including the whole constant-polynomial case and X156 §5 ("A mixed arc",
"Other directions", period closure). `lean-pressure/check.sh`
passes on the last commit. The status table reads
`QS.PeriodicMomentRigidity.proof  sorry: QS.PeriodicMoment.mixed_arc_S_const_of_dependent,
QS.PeriodicMoment.mixed_arc_dependent` and
`QS.PeriodicMomentRigidity_witness.proof  proved`. The forbidden-construct search has 0 hits.
No frozen file and no other lane's work was edited.

## Per statement

| Statement | Status |
|---|---|
| `QS.PeriodicMomentRigidity_witness` | **proved**, axioms `propext, Classical.choice, Quot.sound` |
| `QS.PeriodicMomentRigidity`, `p₁ = p₂ = p₃ = 0` | **proved** (`IsPeriodicMomentSolution.rigid_of_const`), standard axioms |
| `QS.PeriodicMomentRigidity`, `(p₁,p₂,p₃) ≠ 0` | proved except for `PeriodicMoment.mixed_arc_dependent` and `PeriodicMoment.mixed_arc_S_const_of_dependent` |

### The open lemmas

Both are in `lean-pressure/QS/Proofs/PeriodicMomentMixedArc.lean`. They share one set of
hypotheses. The functions `w, x, y, m : ℝ → ℝ` are smooth and `E > 0`. On `Set.Ioo a b` with
`a < b` they satisfy `w > 0`, `w' = 2wx`, `m' = 2y/w`, `r = E - w/4`, both rows of the system,
`x ≠ 0` and `y ≠ 0`. Finally `¬(p₁ = 0 ∧ p₂ = 0 ∧ p₃ = 0)`.

1. **`mixed_arc_dependent`** (X156 §§2–3) concludes that there is a nonzero
   `q : MvPolynomial (Fin 2) ℝ` with `q(m s, w s) = 0` on the arc. §2 shows the state has
   transcendence degree at most 2, using the top-weight part of the cleared equation (5) and a
   Puiseux expansion at `m = ∞`. §3 excludes independent `m, w`: there are three possible
   leading terms of `Y = 2wy`, and each is excluded at `r = ∞` by (10), (12) or (15). A complex
   relation gives a real one by taking real or imaginary parts of its coefficients.
   Analyticity on the arc, which comes from the analytic ODE, spreads a germ relation over the
   whole arc.
2. **`mixed_arc_S_const_of_dependent`** (X156 §4) adds that hypothesis and concludes
   `deriv S = 0` on the arc. Since `x ≠ 0`, the function `w` is not constant, so `q` makes `m`
   algebraic over `ℂ(w)`. All state variables are then meromorphic on the compact model of
   `ℂ(ν, m, ν')`. The pole analysis uses both rows and the nonconstant P. `S` is holomorphic,
   hence constant.

* **Source and grade:** graph 68049543, ACCEPTED (X156 REVIEW verdict 5, checks §§3–5).
* **Why they are open:** they need a library that Mathlib and this project do not have. That
  library would cover differential fields of germs and their transcendence degree,
  Newton–Puiseux expansions over the algebraic closure of a function field together with
  derivations, and the compact smooth model of a one-variable function field with meromorphic
  differentials. `lean/QS/Lib` in the vacuum project has partial tools (`AdjoinTrdeg`,
  `LaurentDerivative`, `PowerSeriesRamification`, …; see the implementation plan) that I did not
  port.
* **How they are used:** `mixed_arc_S_const` composes the two. Its only consumer is
  `IsPeriodicMomentSolution.no_mixed_arc`. Restricting the global data gives exactly the
  hypotheses on any interval where `xy ≠ 0`.
* **Truth:** the full graph result says that no mixed arc exists, so both lemmas are implied by
  ACCEPTED results. Using global smooth functions with the equations imposed only on the arc
  loses nothing: restriction and a cutoff convert it to the arc statement.

## Route and departures from the source

Files are in `lean-pressure/QS/Proofs/` and every helper has the prefix `PeriodicMoment`.

1. **Global identities without division by `r`** (`PeriodicMomentIdentities`). Write `u = x' + w/4`,
   `v = y'` and `Q = 2Ey - S`. Then `xu + yv = 0` and `xv - yu = -Q`, hence `r u = yQ` and
   `r v = -xQ`. With `F = wQ` one gets `rF' - r'F = -w r S'`. These replace X156's `h`, which is
   defined only where `r > 0`. On `r > 0` one has `F/r = w(2y - h)`.
2. **Constant P** (`PeriodicMomentConstant`). `S'' = -α` with `S` and `S'` periodic gives `S' ≡ 0`.
   Then `rigid_of_stationary_S`, valid for **every** P, gives `x = y = 0`. Fix `s₁` with `r > 0`
   and `c = F/r (s₁)`, and put `ψ = F - cr`, `φ = x' + w/4 - cy/w` and `χ = y' + cx/w`. Then
   `rψ' = r'ψ`, `rφw = yψ` and `rχw = -xψ`. The generic `clopen_glue` makes the set where `φ` and
   `χ` vanish near a point clopen. At a stop, `x' = -w/4 ≠ 0` and `r'' = w²/8 ≠ 0`. Continuity of
   `ψ''` then makes the constants `ψ/r` on the two sides agree. This replaces X156's "`y''` fixes
   the next `c`" and "endpoints cannot accumulate". The closing step needs no integral:
   `(x - cm/2)' = -w/4 < 0` cannot hold for a periodic function.
3. **Mixed arc, X156 §5** (`no_mixed_arc`). On the arc `S' = 0` gives `F = cr`, so `2y - c/w = k` is
   constant, `m' = ν(k + cν)` and `m'² + ν'² = 4Eν² - ν`. Put `Π = p₁ + 2p₂m + p₃(m² + ν²) - αν`;
   the first row gives `Π = 0`. One identity replaces the source's three cases (circle, line,
   constant): `Π_m² + Π_ν² = 4p₃Π + K` with `K = 4p₂² - 4p₁p₃ + α²`. Together with
   `Π_m m' + Π_ν ν' = 0` it gives `Kν²(k + cν)² = (2p₃ν - α)²(4Eν² - ν)` along the arc. `1/w` is
   injective there by Rolle. The coefficients then give `α = p₃ = 0`, and then either `p₂ = 0`
   (so `p₁ = 0`) or `k = c = 0` (so `y = 0`). **Only the first row is used.**
4. **Other directions** (`const_of_x_arc`, `rigid_of_nonconst`). These follow X156. On an interval
   with `x ≠ 0` we have `y = 0`, the first row is a quadratic in `ν` and the squared second row is
   a quartic in `ν` (`quartic_coeffs_zero`). For `x ≡ 0` I use periodicity of `m` (a constant
   `m' = 2y/w` must vanish) instead of X156's coefficient comparison in `m`.

## Proposed changes to frozen statements

None. The statement is faithful, and the witness confirms that both mean subtractions and every
forcing polynomial, including the constant one, are admissible.

## What I noticed

* **Redundant hypotheses in `IsPeriodicMomentSolution`.** `w_periodic` is never used; it follows
  from `x`, `y` periodic and the energy relation. `energy_pos` follows from `r ≥ 0` and `w > 0`.
  My proofs use it only by passing it to the open lemma.
* **The second row is not needed when P is constant**, and it is not needed in the mixed-arc
  exclusion. It enters only through the "other directions" step and through §§2–4.
* **A stronger reusable statement:** `IsPeriodicMomentSolution.rigid_of_stationary_S`. For every
  forcing polynomial, periodic data with `S' ≡ 0` have `x = y = 0`. Neither row is used. The
  theorem is therefore equivalent to "periodic ⇒ `S' ≡ 0`".
* **Downstream, rank zero (11).** 11 consumes 10 only through the frozen statement, specialized
  exactly as in `QS/Tests/ZeroHessianInterfaces.lean`. Nothing else is needed from this lane.
* **Downstream, binormal slice (15).** X157/constant (4) repeats the stop gluing with drift
  `m' = 1 + 2y/w`. `PeriodicMoment.stationary_S_moving` is `m`-free and gives exactly (4) on the
  whole line from `S' ≡ 0` and one point with `r ≠ 0`: `x' = -w/4 + cy/w`, `y' = -cx/w`,
  `2y = v + c/w`. The identities `*_of` and `clopen_glue` are also `m`-free. 15 cannot use
  `mixed_arc_S_const` as stated, because its drift and its `T'` row differ (X157/constant (3)).
  It needs its own variant of §§2–4. The mixed-arc exclusion of step 3 does carry over, and it
  becomes simpler. The identity `K m'² = Π_ν²(m'² + ν'²)` holds for any drift when `Π = 0` and
  `Π_m m' + Π_ν ν' = 0`. With `m' = 1 + ν(k + cν)` and `α = 0` one has
  `m'² + ν'² = 2m' - 1 + 4Eν² - ν`. The constant coefficient gives `K = 0`, and then
  `p₃ = p₂ = p₁ = 0`.
* **Reusable general lemmas:** `periodic_deriv`, `periodic_const_deriv_eq_zero`,
  `div_const_of_wronskian`, `deriv2_eq_of_eqOn`, `clopen_glue`, `quartic_coeffs_zero` and
  `injOn_of_deriv_ne`.

## Reproduce

```sh
swarm/sw lean-pressure M204 check.sh    # exit 0, PASS
```
