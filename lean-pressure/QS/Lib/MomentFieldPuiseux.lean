module

public import QS.Lib.MomentFieldOrder
public import QS.Lib.MomentFieldDeriv
public import Mathlib.RingTheory.AlgebraicIndependent.Basic

/-!
# Newton–Puiseux at infinity with derivations (field library, lane M212)

The one piece of field theory that X156 §2 needs beyond Mathlib, stated generally
(`exists_puiseux_order`, open): a place at `z = ∞` of a finite extension of `k(z)`,
`k = ℝ(i, s, t)`, with the coordinate derivations `∂_s, ∂_t, ∂_z` and the chain rule for a
derivation `D` of the ambient field. It is the content of X156/rigidity §2, "We recall the degree
convention…", checked in X156 REVIEW §3 against Kedlaya's introduction. Nothing here depends on a
physical example.
-/

@[expose] public section

namespace QS.MomentField

variable {K : Type*} [Field K] [Algebra ℝ K]

/-- `ds, dt, dz` are the coordinate derivations of `F` for the coordinates `s, t, z` (killing
`ℝ` and `i`). -/
structure IsCoordDerivs (F : IntermediateField ℝ K) (I s t z : K) (ds dt dz : K → K) : Prop where
  derivS : IsDerivOn F ds
  derivT : IsDerivOn F dt
  derivZ : IsDerivOn F dz
  ds_I : ds I = 0
  dt_I : dt I = 0
  dz_I : dz I = 0
  ds_s : ds s = 1
  ds_t : ds t = 0
  ds_z : ds z = 0
  dt_s : dt s = 0
  dt_t : dt t = 1
  dt_z : dt z = 0
  dz_s : dz s = 0
  dz_t : dz t = 0
  dz_z : dz z = 1

/-- **Newton–Puiseux at `z = ∞` with derivations.** Let `s, t, z ∈ K` be algebraically
independent over `ℝ`, `i² = -1`, and `h` algebraic over `ℝ(i, s, t, z)`; put `k = ℝ(i, s, t)` and
`F = k(z, h)`. Then there are

* the order `ord : K → ℚ` of a valuation of `K`, trivial on `k`, with `ord z = -1`: the
  Puiseux order at a place of `F` over `z = ∞` (coefficients in the algebraic closure of `k`,
  value group in `ℚ`), extended to `K` (Gauss extension over a transcendence basis of `K/F`,
  then an algebraic extension; the value group stays in `ℚ`);
* the coordinate derivations `∂_s, ∂_t, ∂_z` of `ℝ(i, s, t, z)`, extended uniquely to `F`;

such that every derivation `D` of `K` killing `ℝ` and `i` satisfies the chain rule on `F`, and
the partials do not lower the order, `∂_z` raising it by at least one (termwise differentiation
of Puiseux series: coefficients for `∂_s, ∂_t`, the exponent for `∂_z`).

Open. Mathlib has no Newton–Puiseux theorem and no extension of valuations with control of the
value group. Source: X156/rigidity §2 "We recall the degree convention", X156 REVIEW §3. -/
theorem exists_puiseux_order [CharZero K] {D : K → K} (hD : IsRealDeriv D) {I s t z h : K}
    (hI : I ^ 2 = -1) (hDI : D I = 0) (hind : AlgebraicIndependent ℝ ![s, t, z])
    (halg : IsAlgebraic (IntermediateField.adjoin ℝ {I, s, t, z}) h) :
    ∃ (ord : K → ℚ) (ds dt dz : K → K), IsOrder ord ∧
      (∀ c ∈ IntermediateField.adjoin ℝ ({I, s, t} : Set K), c ≠ 0 → ord c = 0) ∧
      ord z = -1 ∧
      IsCoordDerivs (IntermediateField.adjoin ℝ {I, s, t, z, h}) I s t z ds dt dz ∧
      (∀ f ∈ IntermediateField.adjoin ℝ ({I, s, t, z, h} : Set K),
        D f = D s * ds f + D t * dt f + D z * dz f) ∧
      (∀ f ∈ IntermediateField.adjoin ℝ ({I, s, t, z, h} : Set K), f ≠ 0 →
        OrdGe ord (ds f) (ord f) ∧ OrdGe ord (dt f) (ord f) ∧ OrdGe ord (dz f) (ord f + 1)) :=
  sorry

end QS.MomentField
