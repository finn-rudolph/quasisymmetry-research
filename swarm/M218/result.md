# M218 result · a pole for a transcendental element

**GAP: none.** No mathematical issue found; no frozen statement touched or proposed for change.

## `QS.MomentField.exists_order_pole` (`lean-pressure/QS/Lib/MomentFieldPlace.lean`)

**Proved**, no `sorry`; axioms `propext`, `Classical.choice`, `Quot.sound` (`#print axioms`, and the
check below). Statement, consumers and the `IsOrder` interface are unchanged. In
`MomentFieldPlace.lean` only the proof, its docstring, the module docstring line and one plain
`import QS.Lib.MomentFieldValuationPole` changed. With it, the consumers
`IsComplexConstants.deriv_eq_zero_of_ordGe` (§4, `k = ℝ(i)`, `z = S`) and
`IsMixedArcState.not_algebraicIndependent_mw` (§3, `k = ℝ(w)`, `z = m`) no longer depend on it as an
open lemma; what remains below them is `false_of_place_mw`, `exists_power_rule`,
`exists_puiseux_order` (see the check table).

### Route

1. `exists_isOrder_pole` (any field `k`, any `Algebra k K`, `z` transcendental over `k`): the
   embedding `φ : k(X) → K`, `X ↦ z` (`RatFunc.liftRingHom`, injective since `z` is
   transcendental) and the order at infinity `-intDegree` of `k(X)` (`isOrder_neg_intDegree`),
   extended along `φ` by step 2. Then `ord c = -deg C c = 0` and `ord z = -deg X = -1`.
2. `exists_isOrder_extend_general`: **every `ℚ`-valued order of a field `M` extends along any field
   homomorphism `φ : M →+* K`.** Let `B` be a transcendence basis of `K/M`, `O = {ordM ≥ 0}`
   (`IsOrder.valuationSubring`), `κ` its residue field and `I = ker(O[B] → κ[B])`, prime because
   `κ[B]` is a domain. A polynomial outside `I` has a unit coefficient, so its value at `B` is
   nonzero (algebraic independence); hence `O[B] → K` factors through the local ring `O[B]_I`, and
   Chevalley (`IsLocalRing.exists_factor_valuationRing`) gives a valuation subring `A` of `K`
   dominating it (`exists_valuationSubring_mvPolynomial`). Its valuation `v` is `1` on values of
   polynomials outside `I`; dividing `q ∈ M[B]` by a coefficient `c` of least order gives
   `v(q(B)) = v(φ c)`. This is the Gauss extension, obtained without Gauss's lemma (the domain
   `κ[B]` replaces it). `K` is algebraic over `M(B)`, so two terms of a minimal polynomial tie:
   `v x ^ n = v (φ r)`, `n ≥ 1` (`Valuation.exists_map_pow_eq_map_algebraMap_of_isAlgebraic`).
3. `exists_isOrder_of_valuationSubring` (the core): given such `A` (domination
   `φ a ∈ A ↔ ordM a ≥ 0`, and the power relation), `ord x := ordM r / n` for any
   `v x ^ n = v (φ r)` is well defined, additive on products and reverses the order of `v`, hence an
   order of `K` extending `ordM`. Values lie in `ℚ`, the divisible hull of `ordM(Mˣ)`.

### Departure from the source

The docstring and M212's review proposed: transcendence basis of `K/k(z)`, Gauss extension, then an
algebraic extension with control of the value group. That is what the Lean proof does, but the
Gauss and algebraic steps are one Chevalley step for the local ring `O[B]_I`; no separate Gauss
lemma, no Zorn argument over intermediate fields. A first version (commit `820a1bd`) avoided the
Gauss step altogether: a transcendence basis `t ∋ z` of `K/k`, `F = k(t \ {z})`, the degree order of
`F(z)` (trivial on `F ⊇ k`) and only the algebraic extension `exists_isOrder_extend`. It was
replaced by the shorter proof through step 2; `exists_isOrder_extend` is kept as a lemma.

### Normalization, generality, convention at zero (as the brief asks)

* **Normalization.** `ord z = -1` exactly; on `k(z)` the order is `-deg` with values in `ℤ`
  (`IsOrder.ord_aeval`: *every* order trivial on `k` with `ord z = -1` is `-deg` on `k[z]`, so its
  restriction to `k(z)` is the order at infinity). On `K` the values are rational; on a finite
  extension of `k(z)` they lie in `(1/e)ℤ`.
* **Generality.** `k` need not be an intermediate field over `ℝ`, nor `K` of characteristic zero:
  `exists_isOrder_pole` takes any field `k` with `Algebra k K`. The frozen-interface lemma keeps
  `[CharZero K]`, which it does not use. The extension (step 2) has no hypothesis on `K/M`.
* **Convention at zero.** `IsOrder` never constrains `ord 0`, and nothing here or in the consumers
  uses it: `z ≠ 0` follows from transcendence, `c ≠ 0` is a hypothesis of triviality, and `OrdGe`
  treats `0` separately. (The constructed order happens to have `ord 0 = 0`, not exported.)

## New general lemmas (field library, no physical example)

| File | Lemma | Content |
|---|---|---|
| `QS/Lib/MomentFieldValuationExtend.lean` | `IsOrder.valuationSubring`, `mem_valuationSubring`, `not_isUnit_of_pos` | the valuation subring `{ord ≥ 0}` of an order |
| | `exists_isOrder_of_valuationSubring` | an order from a dominating valuation subring with the power relation |
| | `exists_isOrder_extend` | extension along an algebraic extension (`∀ x, ∃ p ≠ 0, p.eval₂ φ x = 0`) |
| `QS/Lib/MomentFieldValuationGeneral.lean` | `exists_valuationSubring_mvPolynomial` | Chevalley for `O[B]_I`, `I = ker(O[B] → κ[B])` |
| | `exists_isOrder_extend_general` | extension of an order along any field homomorphism |
| `QS/Lib/MomentFieldValuationPole.lean` | `isOrder_neg_intDegree` | `-intDegree` is an order of `RatFunc F` |
| | `exists_isOrder_pole` | pole at infinity, any base field |
| | `exists_isOrder_zero` | zero at a finite point: `ord (z - c) = 1`, `c ∈ k` |
| | `IsOrder.ge_sum`, `IsOrder.ge_aeval`, `IsOrder.ord_aeval` | finite sums; `ord p(z) = -deg p` for any order trivial on `k` with `ord z = -1` |
| `QS/Lib/MomentFieldValuationGeneral.lean` | `exists_isOrder_extend_of_intermediateField` | extension from an intermediate field `F ≤ K` (order given as a function on `K`) |
| `QS/Lib/MomentFieldValuationBridge.lean` | `IsOrder.toValuation`, `toValuation_apply` | an order as a Mathlib `Valuation K (WithZero (Multiplicative ℚ))` |
| | `IsOrder.exists_nsmul_eq_of_isAlgebraic` | tie: `x ≠ 0` algebraic over `k` has `n · ord x = ord c`, `n ≥ 1`, `c ∈ kˣ` |
| | `IsOrder.ord_eq_zero_of_isAlgebraic` (`_of_mem`) | trivial on `k` ⇒ `ord x = 0` for every nonzero `x` algebraic over `k` |
| `QS/Lib/MomentFieldValuationCoords.lean` | `transcendental_adjoin_I` | `s, t, z` independent over `ℝ`, `i² = -1` ⇒ `z` transcendental over `ℝ(i, s, t)` |
| | `exists_order_pole_of_algebraicIndependent` | the first three conclusions of `exists_puiseux_order`, from its own hypotheses |

No new declaration uses `sorry`. `#print axioms` for `exists_order_pole` and every new theorem
listed: `propext`, `Classical.choice`, `Quot.sound` only; the check's audit covers all of them.

### Use for the remaining Puiseux order problem (`exists_puiseux_order`)

* **The order part is done in two ways.** (a) `exists_order_pole_of_algebraicIndependent` takes
  the hypotheses `hI`, `hind` of `exists_puiseux_order` and returns its first three conclusions
  (order trivial on `ℝ(i, s, t)`, `ord z = -1`); `transcendental_adjoin_I` is the transcendence of
  `z` over `ℝ(i, s, t)` that M212's review asked for ("independence persists after adjoining
  `i`"). Its restriction to `F = k(z, h)` is *some* place of `F` over `z = ∞`; the Puiseux bounds
  hold at every such place, so a proof may start from this order and build the expansion at that
  place. (b) If one prefers to construct the Puiseux order on `F` first (rational values),
  `exists_isOrder_extend_of_intermediateField` extends it to `K`: this is exactly the "extended to
  `K` (Gauss extension over a transcendence basis of `K/F`, then an algebraic extension)" step of
  its docstring, now proved.
* `IsOrder.ord_aeval` gives the bounds on `k(z)` itself: coefficient derivations do not lower
  `-deg`, `d/dz` lowers the degree by one. What remains open there is the passage from `k(z)` to the
  algebraic extension `F` (Newton–Puiseux, or completion and continuity of the extended
  derivations); this is not touched here. Also open there: the existence of the coordinate
  derivations `∂_s, ∂_t, ∂_z` of `F` and the chain rule. Mathlib pointers: `MvPolynomial.pderiv`
  (polynomial part; the quotient rule to the fraction field is not in Mathlib),
  `Differential.differentialFiniteDimensional` and `uniqueDifferentialAlgebraFiniteDimensional`
  (`Mathlib/FieldTheory/Differential/Basic.lean`: unique extension of a derivation to a
  finite-dimensional extension in characteristic zero), and for the chain rule the argument of
  `IsComplexConstants.deriv_eq_zero_of_isAlgebraic` (a derivation killing `ℝ(i, s, t, z)` kills
  `h`).
* `IsOrder.ord_eq_zero_of_isAlgebraic_of_mem` is the step "the order is trivial on the algebraic
  extension `ℂ(w)`, hence `m` is transcendental over it" in M212's account of
  `false_of_place_mw`, and the first step of `exists_power_rule` (an order trivial on `ℝ(i)` and
  nontrivial on `L` is nontrivial on `ℂ(z)`, since `L` is algebraic over it). With the degree bound
  `n ≤ deg minpoly` of Mathlib's tie lemma it also gives discreteness on a finite extension of
  `ℂ(z)`; not formalized here.
* `exists_isOrder_zero` gives places at finite points, e.g. at `r = 0` for the one-variable
  residue arguments of M219's coefficient claims (an order trivial on `ℂ` with `ord r = 1`).

## Implementation notes

* Module-system pitfall: `Localization.AtPrime I` for an ideal `I` of `MvPolynomial B ↥O`, with
  `O` a `ValuationSubring`, fails to unify two `CommSemiring` instance paths
  (`AddMonoidAlgebra.mul'` is not exposed), and so does a type ascription on
  `IsLocalization.lift`. Fix: state the localization step for an abstract local ring `O`
  (`exists_valuationSubring_mvPolynomial`) and pass `IsLocalization.lift` without ascription.
* `IsOrder.valuationSubring` is a non-exposed `def`; other files use `mem_valuationSubring`.
* `let _ : I.IsPrime := RingHom.ker_isPrime _` inside one proof: Mathlib does not infer primality
  for the abbreviation `I`. `open Classical in` for the `if x = 0` in `toValuation`.
* In this Mathlib `p.coeff` of an `MvPolynomial` is a structure projection (no constant
  `MvPolynomial.coeff`); `if_pos`/`if_neg` are deprecated in favour of `ite_eq_left`/`ite_eq_right`.

## Check

`SW_TIMEOUT=3600 swarm/sw lean-pressure M218 check.sh` on commit `1f18a66`, clean tree for
`lean-pressure/`: **PASS**, exit 0. Register and hashes: 139 rows, 109 frozen, 432 project files, all
frozen hashes matched. Forbidden constructs: 0 hits. Build: exit 0; 51 declarations use `sorry`, none
in the new files or in `MomentFieldPlace` (the `MomentField` ones: `MomentFieldLocal:54`,
`MomentFieldPuiseux:59`, `MomentFieldDependence:42`). Axioms: 6966 declarations checked, only the
allowed ones. Status of statement 10:
`QS.PeriodicMomentRigidity.proof` needs `exists_power_rule`, `exists_puiseux_order`,
`IsMixedArcState.false_of_place_mw` (before this lane also `exists_order_pole`). The comparator was
not run (10 is not complete).

Commits: `820a1bd` (first proof), `dbba759` (general extension), `3de9d68` (bridge, wrapper),
`1f18a66` (coordinates).

## Rules

Nothing to report. Two sandbox notes: a `Write` to `swarm/M218/` was refused while the shell's
working directory was `lean-pressure/` and worked after returning to the worktree root; one
`bwrap` start failure was transient.
