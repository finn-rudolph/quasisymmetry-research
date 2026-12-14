# M221 result · the local power rule for a finite function field

**GAP: none.** I found no mathematical issue. No frozen statement was touched, and I propose no change to one.

## `QS.MomentField.exists_power_rule` (`lean-pressure/QS/Lib/MomentFieldLocal.lean`)

**Proved**, with no `sorry`. Its axioms are `propext`, `Classical.choice` and `Quot.sound` (from `#print axioms`, and
the check's audit). The statement, `IsPowerRule` and the consumers are unchanged. In `MomentFieldLocal.lean` only
these changed: the proof, two docstring status lines, and one plain `import QS.Lib.MomentFieldPowerPlace`. The
proof fills in `exists_power_rule_data` (`MomentFieldPowerPlace`), which has the same hypotheses without `hcl` and
states the conclusion without `IsPowerRule`. The helper cannot import `MomentFieldLocal`, which imports it.

With this, statement 10 (`QS.PeriodicMomentRigidity.proof`) depends only on
`QS.MomentField.exists_puiseux_order` and `QS.PeriodicMoment.IsMixedArcState.false_of_place_mw`. Before, it also
depended on `exists_power_rule`. The application in `MomentFieldPoles` (`ordGe_S_of_dependent`) builds unchanged.

## Route and departure from the source

The docstring and [M212's review](../M212/REVIEW.md#L111) proposed this route: the completion `ℂ((τ))`,
expansion of the elements of `L`, and `D = Dτ · d/dτ` by unique extension of derivations. **The Lean proof uses
no completion and no series.** The key step "`d/dτ` preserves the valuation ring" is replaced by a finite
Newton-type comparison (step 4).

1. **Discreteness** (`exists_uniformizer`).
   - An element `t ∈ L` with `ord t > 0` is transcendental over `ℂ = ℝ(i)`. This uses M218's
     `ord_eq_zero_of_isAlgebraic_of_mem`.
   - `L` is algebraic over `ℝ(i, t)`, by exchange in Mathlib's algebraic matroid (`isAlgebraic_exchange`).
   - By finite generation, `L` lies in the finite extension `ℝ(i, t)(S)`. So minimal polynomials over `ℝ(i, t)`
     have degree `≤ n := [ℝ(i, t)(S) : ℝ(i, t)]` (`exists_minpoly_natDegree_le`).
   - In `Σ cⱼ yʲ = 0`, two nonzero terms have equal order (`IsOrder.exists_tie`). This gives
     `(i - j) ord y ∈ ord(ℝ(i, t)ˣ) = (ord t) ℤ`, with `1 ≤ |i - j| ≤ n`.
   - So `ord(Lˣ) ⊆ (ord t / n!) ℤ`. The least positive order `σ = ord τ` generates `ord(Lˣ)`.
2. **Residue field `ℂ`** (`exists_residue`). Suppose some `g` with `ord g ≥ 0` had `ord(g - c) ≤ 0` for every
   `c ∈ ℂ`.
   - Then `ord q(g) = 0` for every nonzero `q ∈ ℂ[X]`: split `q` over `ℝ(i) ≅ ℂ` (`isAlgClosed_adjoin_I`).
   - So `ord` is trivial on `ℝ(i, g)`.
   - `τ` is algebraic over `ℝ(i, g)` by exchange, so `ord τ = 0`, a contradiction.

   This is the elementary case of Abhyankar's inequality.
3. **The power rule on `ℂ(τ)`** (`exists_zpow_mul_unit`, `powerRule_of_structure`).
   - Every nonzero `a ∈ ℝ(i, τ)` is `τ^m b`, with `b = r₁(τ)/s₁(τ)` and `r₁(0) s₁(0) ≠ 0`.
   - Then `ord b = 0`, and `D b` has order `≥ ord Dτ`.
   - It follows that orders lie in `σℤ`, `ord(Da) ≥ ord a + ord Dτ - σ`, and `ord(Da) ≥ ord Dτ` when `ord a ≥ 0`.
4. **Continuity of `D/Dτ` at the place** (`ordGe_deriv_of_relation`). Take `g ∈ L` with `ord g = 0`.
   - `exists_relation` gives a separable relation `P(g) = 0`, `P'(g) ≠ 0`, over `ℝ(i, τ)`. Its coefficients
     have order `≥ 0`: it is the minimal polynomial divided by a coefficient of least order.
   - `exists_trunc` gives, from step 2, truncations `p ∈ ℂ[τ]` with `ord(g - p) ≥ Nσ`.
   - The identity
     `P'(g)(Dg - Dp) = -D(P(p)) + (P'(p) - P'(g)) Dp - (P^D(g) - P^D(p))`,
     with `P^D` the polynomial with differentiated coefficients, has every term of order `≥ (N - 1)σ + ord Dτ`.
     For `P(p) ∈ ℂ(τ)` this follows from `ord P(p) ≥ Nσ` and step 3. For the other terms it is the Lipschitz bound
     `IsOrder.ge_sum_pow_sub`.
   - `N > ord P'(g)/σ + 1` then gives `ord(D g) ≥ ord Dτ`.
5. **`Dτ ≠ 0`** (`deriv_ne_zero_of_isAlgebraic`). `z` is algebraic over `ℝ(i, τ)`. If `Dτ = 0`, then `D` kills
   `ℝ(i, τ)`, and differentiating the separable minimal polynomial of `z` gives `D z = 0`.
6. **Reduction** (`powerRule_of_uniformizer`). Write `f = τ^k g` with `ord g = 0`. Then
   `D f - (ord f) u f = τ^k D g`, with `u = Dτ/(στ)` and `θ = σ - ord Dτ = -ord u`.

## The assumptions (as the brief asks)

* **Constants.**
  - Triviality of `ord` on `ℝ(i)` (`hk`) is used in four places: residues, `ord ((σ : ℚ) : K) = 0`, the
    coefficients in step 3, and transcendence of elements of nonzero order.
  - `I² = -1` makes `ℝ(i) ≅ ℂ` algebraically closed. This is used only for the residue field (step 2).
  - **`D I = 0` (`hDI`) is redundant.** `IsRealDeriv.deriv_eq_zero_of_sq_eq_neg_one` proves it from `I² = -1`:
    `2I · DI = D(I²) = D(-1) = 0` in characteristic zero. I kept it in the interface.
* **Discreteness.** It is proved, not assumed.
  - Finite generation (`hfg`) enters only through the degree bound in step 1. M212's Puiseux example shows it is
    needed.
  - Algebraicity over `ℝ(i, z)` (transcendence degree one) is also needed. Embed `ℂ(x, y) ⊂ ℂ((t))` by `x = t`,
    `y = eᵗ`, and take `D = ∂/∂y`. Then `f = y - Σ_{j≤N} xʲ/j!` has `ord f = N + 1` but `D f = 1`, so `D` lowers
    orders without bound.
  - The value group of `L` is exactly `σℤ`.
* **Uniform gain.** `σ` is the generator of `ord(Lˣ)`, and the gain cannot exceed it: `f = 1 + τ` has remainder
  `D f = Dτ`, of order exactly `-θ + σ`. `θ` can have any sign or be zero, as M212's review says.
* **Zero remainders** are allowed (`OrdGe`). For example, `f = cτ^k` has remainder `0`, and `D g = 0` is allowed in
  step 4.
* **`D z ≠ 0`** is needed. It gives `Dτ ≠ 0`, hence `u ≠ 0`. If `D z = 0`, then `D` kills `ℝ(i, z)`, and hence
  `L`, which is separable algebraic over it. Then every `u` fails at `f = τ`: the remainder `-(ord f) u f` has order
  `ord f - θ`, below `ord f - θ + σ`.
* **Closure of `L` under `D`** (`hcl`) is not used in the proof. It only fills `IsPowerRule.closed`, which is why
  `exists_power_rule_data` has no closure hypothesis. When `L` is closed, `u = Dτ/(στ) ∈ L`.
* `hnt` (nontrivial on `L`) supplies the uniformizer. The consumer treats the trivial case separately.

## New modules (field library, no physical example)

| File | Lemma | Content |
|---|---|---|
| `MomentFieldPowerCore` | `powerRule_of_uniformizer` | step 6 |
| | `ordGe_deriv_of_relation` | step 4, for any `IsRealDeriv` and any intermediate field `F` with the two bounds |
| | `exists_trunc` | approximations modulo `τᴺ` from residues |
| | `IsOrder.zpow`, `ge_natCast`, `ge_sum_pow_sub`, `ge_sum_pow` | order calculus: integer powers, Lipschitz bound for polynomial expressions |
| | `IsRealDeriv.pow'`, `sum_pow`, `zpow` | `D(xⁱ)`, `D(Σ cᵢ xⁱ)`, `D(τᵏ)` for `k ∈ ℤ` |
| `MomentFieldPowerRational` | `mem_adjoin_pair_iff` | `ℝ(I, τ) = {r(τ)/s(τ)}`, `r, s ∈ ℝ(I)[X]` |
| | `ge_aeval_zero`, `aeval_unit`, `exists_aeval_eq_pow_mul` | polynomials at `τ` of positive order |
| | `exists_zpow_mul_unit`, `powerRule_of_structure` | step 3 |
| `MomentFieldPowerField` | `isAlgebraic_exchange` | exchange over `ℝ(I)`: `t ∉ cl{I}`, `t ∈ cl{I, z}` ⇒ `cl{I, z} ⊆ cl{I, t}` |
| | `isAlgClosed_adjoin_I` | `ℝ(I)` is algebraically closed if `I² = -1` |
| | `IsOrder.exists_tie` | two nonzero terms of a vanishing finite sum have equal order |
| | `not_isAlgebraic_of_ord_ne`, `exists_minpoly_natDegree_le` | transcendence; degree bound for finitely generated `L` |
| `MomentFieldPowerPlace` | `exists_uniformizer`, `exists_residue`, `exists_relation`, `deriv_ne_zero_of_isAlgebraic`, `IsRealDeriv.deriv_eq_zero_of_sq_eq_neg_one`, `exists_power_rule_data` | steps 1, 2, 4 (relation), 5, the redundancy of `hDI`, the assembly |

No new declaration uses `sorry`.

## Possibly useful for M222 (`exists_puiseux_order`)

These general lemmas may help:

* `isAlgebraic_exchange`, `exists_minpoly_natDegree_le`, `IsOrder.exists_tie` (discreteness at a place of a finite
  extension).
* `exists_relation` (a separable relation with coefficients of order `≥ 0`).
* `IsRealDeriv.sum_pow` and `IsOrder.ge_sum_pow_sub`.
* The argument of `ordGe_deriv_of_relation`, which works for any derivation with bounds on a base field.

It needs approximations of `g` by base-field elements to arbitrary order, which requires an unramified place with
trivial residue extension. So it does not cover the ramified places at `z = ∞` of `k(z, h)` directly. I sent no
ORCH request.

## Check

`SW_TIMEOUT=3600 swarm/sw lean-pressure M221 check.sh` on commit `2faa0a0`, with `lean-pressure/` clean: **PASS**,
exit 0.

- **Register and hashes.** 149 rows, 114 frozen, 466 project files. All frozen hashes match.
- **Forbidden constructs.** 0 hits.
- **Build.** Exit 0. 52 declarations use `sorry`. None is in the new files or in `MomentFieldLocal`, whose line 54
  no longer appears. The remaining `MomentField` ones are `MomentFieldPuiseux:59` and `MomentFieldDependence:42`.
- **Axioms.** 7516 declarations checked, only the allowed ones.
- **Statement 10.** `QS.PeriodicMomentRigidity.proof` still needs `exists_puiseux_order` and
  `IsMixedArcState.false_of_place_mw`. The comparator was not run because statement 10 is not complete.

Commits:

- `22c947c`: core and rational field.
- `cf8e28a`: the proof.
- `2faa0a0`: `deriv_eq_zero_of_sq_eq_neg_one`.

## Rules

Nothing to report.
