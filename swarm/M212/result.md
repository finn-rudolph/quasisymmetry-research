# M212 result · formal mixed arcs and the periodic scalar moment (statement 10)

**GAP: none found in X156.** Every step of X156 §2 and §4 that I formalized went through as
written. One of my own open lemmas, `exists_power_rule`, was false as I first stated it; it is
fixed (see below).

## Statement 10 (`lean-pressure/statements/PeriodicMomentRigidity.md`)

**Proved except for named `sorry` lemmas.** `QS.PeriodicMomentRigidity.proof` →
`no_mixed_arc` → `mixed_arc_S_const` (exact type kept, M207's proposal applied) →
`mixed_arc_S_const_of_formal` → `QS.PeriodicMoment.formal_mixed_arc_S_const` (ℝ⟦X⟧, arbitrary
formal data) → [`realToLaurent` into ℂ⸨X⸩, `laurent_isComplexConstants`] →
`field_mixed_arc_S_const` (any field `K ⊇ ℝ` with a derivation whose constants are `ℝ(i)`) →
X156 §2–§4. The proof is complete apart from the four open lemmas below. `check.sh`: see the
last section.

### Open lemmas (4)

General field theory (`QS.MomentField`; no physical example):

1. `exists_puiseux_order` (`QS/Lib/MomentFieldPuiseux.lean`). This is Newton–Puiseux at `z = ∞`
   with derivations. Take `s, t, z` algebraically independent and `h` algebraic over `ℝ(i, s, t, z)`.
   Then there is an order `ord : K → ℚ`, trivial on `ℝ(i, s, t)` with `ord z = -1`, and there are
   coordinate derivations `∂_s, ∂_t, ∂_z` of `F = ℝ(i, s, t, z, h)`. Together they satisfy the chain
   rule for any `D`, `∂_s` and `∂_t` do not lower orders, and `∂_z` raises them by at least 1.
   *Needs:* the Puiseux embedding `F ⊆ k̄((z^{-1/e}))` with `k = ℂ(s, t)`, uniqueness of
   derivation extensions along `F/k(z)`, and extension of the order to `K` with values in ℚ
   (Gauss extension, then an algebraic extension).
   *Used by:* §2, `not_algebraicIndependent_wpm`, applied with `(s, t, z) = (w, p, m)`, `p = x + iy`.
2. `exists_order_pole` (`QS/Lib/MomentFieldPlace.lean`). If `z` is transcendental over an
   intermediate field `k`, some order `ord : K → ℚ` is trivial on `k` and has `ord z = -1`.
   *Needs:* extension of valuations with control of the value group. Mathlib has no such
   theorem.
   *Used by:* §3 (`not_algebraicIndependent_mw`, with `k = ℝ(w)`, `z = m`) and §4
   (`IsComplexConstants.deriv_eq_zero_of_ordGe`: if `S` had no pole at any place trivial on
   `ℝ(i)`, it would be constant).
3. `exists_power_rule` (`QS/Lib/MomentFieldLocal.lean`). Let `L ∋ i` be finitely generated,
   closed under `D`, and algebraic over `ℝ(i, z)` with `D z ≠ 0`. For every order trivial on
   `ℝ(i)` and nontrivial on `L` there are `u, θ, σ > 0` with
   `D f - (ord f) u f = O(ord f - θ + σ)` on `L`.
   *Needs:* places of function fields of one variable over ℂ (residue field ℂ, discreteness),
   the completion ℂ((τ)), and `D = Dτ · d/dτ`.
   *Used by:* §4, `ordGe_S_of_dependent`, with `L = ℝ(i, w, m, x, y, h)` and `z = w`.

Specific to the mixed arc:

4. `IsMixedArcState.false_of_place_mw` (`QS/Proofs/MomentFieldDependence.lean`). This is X156 §3:
   there is no order with `ord m = -1` that is trivial on `ℝ(w)`.
   *Why open:* it needs Puiseux expansions in `ζ = m - i/w` with coefficients in the algebraic
   closure of ℂ(r), on which d/dr acts by `∂_r + e∂_ζ`. It also needs three facts about
   algebraic functions of `r`: (i) `D D_rr = c/r` has no algebraic solution except `√r`;
   (ii) no algebraic `f` has `f_r = c/r`; (iii) `𝓛 B = (rB + r²B_r)_r - B/2` has no algebraic
   kernel. With these, the case analysis (7)–(15) follows.
   *Used by:* `not_algebraicIndependent_mw`, together with `exists_order_pole`.

### Proved this run (since the last summary)

- X156 §2 in full, from `exists_puiseux_order` (`MomentFieldValuation`, `MomentFieldDegree`).
- §3 reduced to the place statement `false_of_place_mw` (`MomentFieldDependence`).
- §4 in full, from `exists_order_pole` and `exists_power_rule`:
  - every case at a place: `MomentFieldPoleCases` handles `w` large, small, direct and
    `w → 0` (the third bullet of X156 §4);
  - `MomentFieldHigherPole` handles a higher pole of ω, X156 (16)–(17): `Ξ/w = -(3a/8)u + o(u)`,
    `m` is bounded by the nonconstant cubic, `a < 2θ`, and `(3/32)a(10θ - 9a)u² = o(u²)`, which
    is X156's `j = 10/9`;
  - the state field is closed under `D` and algebraic over `ℝ(i, w)`
    (`isAlgebraic_stateField`: implicit differentiation of the minimal polynomial gives
    `y = μx`, then `x²(1 + μ²) = r`, and `h` follows from the equations for `y'` and `x'`);
  - "no poles ⇒ constant", via `exists_order_pole`.

## Where the route departs from X156

- **Formal data instead of a real-analytic arc.** The statement is proved for arbitrary formal
  data in ℝ⟦X⟧, embedded in ℂ⸨X⸩. The algebra runs in an abstract differential field `K` whose
  constants are `ℝ(i)`.
- **§2 uses (★) instead of (5).** I use `r²h'² + r²yh³ = Ψ`, the derivative of (4) cleared with
  the first row (generated and checked by `swarm/M212/gen/state_lean.py`). The tie `5β = 2n` is
  excluded by `∂_t N = r²h⁴(∂_t y·h + 5y∂_t h)` with `N = y r² h⁵ + R²`, rather than through (5).
- **§3/§4 use ℚ-valued orders and the power rule** in place of a compact Riemann surface with
  the meromorphic differential ω. A place is an order `ord : K → ℚ`. The sign of
  `θ = -ord u` (with `D f ≈ (ord f) u f`) separates the cases: θ > 0 means ω is regular, θ = 0 a
  simple pole, θ < 0 a higher pole. "Compactness" becomes: an element with no pole at any place
  trivial on ℂ is constant. Within a case the leading-term comparisons are X156's.
- In the higher-pole case X156's `j > 4` coincides with `pole_large`, which is shared with the
  regular and simple-pole cases. Argument (16)–(17) works for every `j > 0`.
- M207's system was moved unchanged to `MomentFieldSystem`. M204's `mixed_arc_dependent` and
  `mixed_arc_S_const_of_dependent` were retired; they had no other uses.

## Proposed changes to frozen statements

None.

## What I noticed

- `exists_power_rule` without finite generation is **false**. On the Puiseux field `⋃ₙ ℂ(z^{1/n})`
  with `D = d/dz`, at `z = 0`, take `f = z^a + z^{a+1/n}`. Then `D f - a f/z` has order
  `ord f - 1 + 1/n`, so no uniform `σ` exists. The hypothesis `hfg` is now part of the statement,
  and the use supplies `{i, w, m, x, y, h}`.
- Hypotheses that are not needed:
  - `x ≠ 0` in `isAlgebraic_h`;
  - `E > 0` in the §2 theorem `not_algebraicIndependent_wpm`;
  - `y ≠ 0` in `isAlgebraic_stateField`;
  - `y ≠ 0` and the nonconstant `P` in the `w → 0` case (`pole_zero_w`);
  - `4θ ≤ a` in the higher-pole case. `false_of_higher` excludes every pole of `w` at a higher
    pole of ω.
- Reusable field lemmas:
  - `MomentFieldOrder`: the `OrdGe` calculus and `add_exact`;
  - `IsRealDeriv.aeval_eq`: the derivative of `p(z)` when the coefficients lie in a
    subfield;
  - `isAlgebraic_of_not_algebraicIndependent`;
  - `mem_algebraicClosure_of_sq`;
  - `IsRealDeriv.deriv_mem_of_adjoin_le`;
  - `IsComplexConstants.deriv_eq_zero_of_isAlgebraic`;
  - `ordGe_m_of_cubic`: a cubic plus `ν`-corrections dominates when `m` has a pole.

## Files (lean-pressure)

- `QS/Lib`: `MomentFieldDeriv`, `MomentFieldOrder`, `MomentFieldPuiseux` (open 1),
  `MomentFieldPlace` (open 2), `MomentFieldLocal` (open 3), `MomentFieldAlgebraic`.
- `QS/Proofs`:
  - `MomentFieldSystem`, `MomentFieldState` (generated), `MomentFieldDimension`;
  - `MomentFieldValuation`, `MomentFieldDegree`;
  - `MomentFieldDependence` (open 4);
  - `MomentFieldPoleCases`, `MomentFieldHigherPole`, `MomentFieldPoles`;
  - `MomentFieldChain`;
  - edited: `TaylorFieldMixedArc`, `PeriodicMomentMixedArc`.
- `swarm/M212/gen`: the sympy generator and template for `MomentFieldState`.

## check.sh

`SW_CORES=4-7 swarm/sw lean-pressure M212 check.sh`: **PASS** (exit 0, 4454 declarations) on
`6ca5af5` and again on `65c5011` (the last Lean commit; only lines over 100 characters were
re-wrapped). Status line:

```
QS.PeriodicMomentRigidity.proof          frozen   sorry: QS.MomentField.exists_order_pole,
  QS.MomentField.exists_power_rule, QS.MomentField.exists_puiseux_order,
  QS.PeriodicMoment.IsMixedArcState.false_of_place_mw
QS.PeriodicMomentRigidity_witness.proof  frozen   proved
```

So statement 10 depends on exactly the four open lemmas above.
