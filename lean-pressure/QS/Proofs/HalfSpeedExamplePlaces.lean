module

public import QS.Lib.ParticularPlaceCompact
public import QS.Lib.ParticularPlaceGerm
import QS.Proofs.QuarticRigidityPhases
import QS.Proofs.ParticularAlgState
import QS.Lib.PressureRowModelVars
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! The two residues of Kx at k = 0. For either chosen sign b = ±i n
the line parameter T = Kx + bK takes the value b on the curve.
The rational formula for K in T is regular there. This constructs both
places in the field of the given eight germs without a change of field. -/

public section

namespace QS.HalfSpeedExample

open PressurePlace
open scoped WithZero LaurentSeries

variable {F : IntermediateField ℂ ℂ⸨X⸩} {k y : F} {a b : ℂ}

/-- For either sign of the desired limit, force it at a place over zero. -/
theorem signedZero (h : Curve F k) (ha : a^2 ≠ 1) (hb : b ≠ 0)
    (hy : y^2 = (algebraMap ℂ F b)^2 * (1 - 2*algebraMap ℂ F a*k^2 + (k^2)^2)) :
    ∃ v : Valuation F ℤᵐ⁰, IsPlace v ∧ v k < 1 ∧ HasLimit v y b := by
  let A := algebraMap ℂ F a
  let B := algebraMap ℂ F b
  let T := y + B*k^2
  have he : T^2 - B^2 = (2*B*(T-B*A)) * k^2 := by
    unfold T A B
    linear_combination hy
  have hB : B ≠ 0 := (map_ne_zero _).mpr hb
  have ht : T - B*A ≠ 0 := by
    intro hz
    rw [hz, mul_zero, zero_mul, sub_eq_zero.mp hz, mul_pow, sub_eq_zero] at he
    have e : A^2 = 1 := mul_left_cancel₀ (pow_ne_zero 2 hB) (by rwa [mul_one])
    exact ha ((algebraMap ℂ F).injective (by rw [map_pow, map_one]; exact e))
  have hk : k ≠ 0 := fun e => h.diff_k_ne ((congrArg h.diff e).trans h.diff_zero)
  have hm : h.diff T ≠ 0 := by
    intro hz
    have hh := congrArg h.diff he
    have h2 : h.diff 2 = 0 := by simpa only [map_ofNat] using h.diff_const 2
    have da : h.diff A = 0 := h.diff_const a
    have db : h.diff B = 0 := h.diff_const b
    simp only [h.diff_mul, h.diff_sub, h.diff_sq, h2, da, db, hz, zero_mul, mul_zero,
      zero_add, sub_zero, add_zero] at hh
    exact (mul_ne_zero (mul_ne_zero (mul_ne_zero two_ne_zero hB) ht)
      (mul_ne_zero (mul_ne_zero two_ne_zero hk) h.diff_k_ne)) hh.symm
  obtain ⟨v, hv, hl⟩ := h.takes hm b
  have hab : b - b*a ≠ 0 := by
    exact sub_ne_zero.mpr (by
      intro e
      have ea : a = 1 := mul_left_cancel₀ hb (by rw [mul_one]; exact e.symm)
      simp [ea] at ha)
  have dn : 2*b*(b-b*a) ≠ 0 := mul_ne_zero (mul_ne_zero two_ne_zero hb) hab
  have d : HasLimit v (2*B*(T-B*A)) (2*b*(b-b*a)) := by
    have hl' : HasLimit v 2 2 := by simpa only [map_ofNat] using limit_const v 2
    exact (hl'.mul (limit_const v b) hv).mul
      (hl.sub ((limit_const v b).mul (limit_const v a) hv)) hv
  have hK : HasLimit v (k^2) 0 := by
    have u := ((hl.pow hv 2).sub ((limit_const v b).pow hv 2)).div d hv dn
    rw [he, mul_div_cancel_left₀ _ (mul_ne_zero (mul_ne_zero two_ne_zero hB) ht),
      sub_self, zero_div] at u
    exact u
  refine ⟨v, hv, ?_, ?_⟩
  · have hh := limit_zero.mp hK
    rw [map_pow] at hh
    exact lt_of_not_ge fun e => hh.not_ge (one_le_pow₀ e)
  · have hlim := hl.sub ((limit_const v b).mul hK hv)
    simpa only [T, B, add_sub_cancel_right, mul_zero, sub_zero] using hlim

variable {d : PressureData} {J : Set ℝ} {a' A w l₀ s : ℝ}

open Pressure

private theorem taylorEquation (hr : d.RegularOn J) (hc : d.HasConicOn J a' A w l₀) (hs : s ∈ J) :
    let k := taylorAt d.k s
    let x := taylorAt d.x s
    let C := algebraMap ℂ ℂ⸨X⸩
    (k^2*x)^2 = (C (d.profiles.n : ℂ))^2 * (2*C (A : ℂ)*k^2 - (k^2)^2 - 1) := by
  have he (l) (hl : l ∈ J) :
      (d.k l ^ 2 * d.x l)^2 =
        d.profiles.n^2 * (2*A*d.k l^2 - (d.k l^2)^2 - 1) := by
    have e : d.k l ^ 2 * d.x l = d.profiles.n * Quartic.η d w l := by
      rw [PressureData.x, (hc.2.2.2.2 l hl).2.1, Quartic.η]
      have hk := (hr.positive l hl).ne'
      have hw := hc.2.2.1
      field_simp
    rw [e, mul_pow, (Quartic.orbit hr hc).sq hl]
    rfl
  have hk := hr.curvature.contDiffAt (hr.isOpen.mem_nhds hs)
  have hx := (PressureRowModel.contDiffOn_x hr).contDiffAt (hr.isOpen.mem_nhds hs)
  have ht := taylor_congr (f := fun l => (d.k l ^ 2 * d.x l)^2)
    (g := fun l => d.profiles.n^2 * (2*A*d.k l^2 - (d.k l^2)^2 - 1))
    (Filter.eventually_of_mem (hr.isOpen.mem_nhds hs) he)
  simp (disch := fun_prop) only [taylor_pow, taylor_sub, taylor_mul, taylor_const] at ht
  simpa only [Complex.ofReal_one, Complex.ofReal_ofNat, Complex.ofReal_mul,
    Complex.ofReal_pow, map_one, map_ofNat, map_mul, map_pow] using ht

/-- The conic equation for the marked germs, including at a real turn. -/
theorem germEquation (hr : d.RegularOn J) (hc : d.HasConicOn J a' A w l₀) (hs : s ∈ J) :
    let k := d.coord s 0
    let x := d.germX s
    let C := algebraMap ℂ (d.germField s)
    (k^2*x)^2 = (C (d.profiles.n : ℂ))^2 * (2*C (A : ℂ)*k^2 - (k^2)^2 - 1) := by
  dsimp only
  have hi : Function.Injective (d.germField s).val := (d.germField s).val.injective
  apply hi
  simp only [map_mul, map_pow, map_sub, map_one, map_ofNat, AlgHom.commutes]
  have hk' : (d.germField s).val (d.coord s 0) = Pressure.taylorAt d.k s := taylor_k _ _
  have hx' : (d.germField s).val (d.germX s) = Pressure.taylorAt d.x s := taylor_x _ _
  rw [hk', hx']
  exact taylorEquation hr hc hs

/-- On either conic x is algebraic by the conic equation, pD is a
constant multiple of x, and Yc is rational in k. The differentiation
step of 20 then gives the full lower state, even at a turn. -/
theorem conicAlgebraic (hr : d.RegularOn J) (hc : d.HasConicOn J a' A w l₀) (hs : s ∈ J) :
    d.LowerAlgebraicAt s := by
  let k := taylorAt d.k s
  let L := ParticularAlg.alg k
  have hJ := hr.isOpen.mem_nhds hs
  have hk := hr.curvature.contDiffAt hJ
  have hk0 := (hr.positive s hs).ne'
  have hn := hr.transverse
  have hw := hc.2.2.1
  have hK : k^2 ∈ L := pow_mem (ParticularAlg.self_mem k) 2
  have hcst (c : ℝ) : taylorAt (fun _ => c) s ∈ L := by
    rw [taylor_const]
    exact ParticularAlg.const_mem k _
  have hx : taylorAt d.x s ∈ L := by
    have h : (k^2*taylorAt d.x s)^2 ∈ L := by
      unfold k
      rw [taylorEquation hr hc hs]
      exact mul_mem (pow_mem (ParticularAlg.const_mem k _) 2)
        (sub_mem (sub_mem (mul_mem (mul_mem (ofNat_mem L 2) (ParticularAlg.const_mem k _)) hK)
          (pow_mem hK 2)) (one_mem _))
    have ht := div_mem (ParticularAlg.sq_mem h) hK
    rwa [mul_div_cancel_left₀ _ (pow_ne_zero 2 (ParticularAlg.taylor_ne_zero hk0))] at ht
  have hp : taylorAt d.pD s ∈ L := by
    have he : taylorAt d.pD s = taylorAt (fun l => (1 - w / d.profiles.n) * d.x l) s := by
      apply taylor_congr
      filter_upwards [hJ] with l hl
      rw [PressureData.pD, PressureData.x, (hc.2.2.2.2 l hl).2.1]
      field_simp
      ring
    rw [he, taylor_mul contDiffAt_const ((PressureRowModel.contDiffOn_x hr).contDiffAt hJ)]
    exact mul_mem (hcst _) hx
  have hy : taylorAt d.Yc s ∈ L := by
    have he : taylorAt d.Yc s =
        taylorAt (fun l => (1-a')*A*w + (d.profiles.n-w) / d.k l^2) s := by
      apply taylor_congr
      filter_upwards [hJ] with l hl
      rw [PressureData.Yc, (hc.2.2.2.2 l hl).2.2, PressureData.kSq, sub_div]
      ring
    rw [he, taylor_add (g := fun l => (d.profiles.n-w) / d.k l^2) contDiffAt_const
        (contDiffAt_const.div (hk.pow 2) (pow_ne_zero _ hk0)),
      taylor_div contDiffAt_const (hk.pow 2) (pow_ne_zero _ hk0), taylor_pow hk]
    exact add_mem (hcst _) (div_mem (hcst _) hK)
  refine ParticularAlg.lower_of_three hr hs ?_ hp hx
  rw [ParticularAlg.taylor_Gc hr hs]
  exact add_mem (pow_mem hp 2) (pow_mem hy 2)

/-- All four places of the first witness of 21. The construction works
for any conic whose lower state is algebraic, at either signed speed. -/
theorem fourPlaces (hj : IsPreconnected J) (hr : d.RegularOn J) (hm : d.MovesOn J)
    (ha : d.AnalyticOn J) (hc : d.HasConicOn J a' A w l₀) (hs : s ∈ J)
    (halg : d.LowerAlgebraicAt s) :
    let k := d.coord s 0
    let x := d.germX s
    let n := (d.profiles.n : ℂ)
    ∃ v₁ v₂ v₃ v₄ : Valuation (d.germField s) ℤᵐ⁰,
      IsPlace v₁ ∧ IsPlace v₂ ∧ IsPlace v₃ ∧ IsPlace v₄ ∧
      1 < v₁ k ∧ v₂ k = 1 ∧ v₃ k < 1 ∧ v₄ k < 1 ∧
      HasLimit v₃ (k ^ 2 * x) (Complex.I * n) ∧
      HasLimit v₄ (k ^ 2 * x) (-Complex.I * n) := by
  let c := germ_curve hj hr hm ha hs halg
  obtain ⟨v₁, h₁, hp⟩ := c.pole c.diff_k_ne
  obtain ⟨v₂, h₂, hu⟩ := c.takes c.diff_k_ne 1
  have hA : (A : ℂ)^2 ≠ 1 := by
    exact_mod_cast (show A^2 ≠ 1 by nlinarith [hc.2.1])
  have hn := Complex.ofReal_ne_zero.mpr hr.transverse
  have eq := germEquation hr hc hs
  have both (j : ℂ) (hj : j^2 = -1) (hj' : j ≠ 0) :=
    signedZero (y := d.coord s 0 ^ 2 * d.germX s) c hA (mul_ne_zero hj' hn)
      (by rw [eq, map_mul _ j, mul_pow (algebraMap ℂ (d.germField s) j), ← map_pow _ j, hj, map_neg, map_one]; ring)
  obtain ⟨v₃, h₃, h3, l3⟩ := both Complex.I Complex.I_sq Complex.I_ne_zero
  obtain ⟨v₄, h₄, h4, l4⟩ := both (-Complex.I) (by rw [neg_sq, Complex.I_sq])
    (neg_ne_zero.mpr Complex.I_ne_zero)
  exact ⟨v₁, v₂, v₃, v₄, h₁, h₂, h₃, h₄, hp, hu.unit h₂ one_ne_zero, h3, h4, l3, l4⟩

end QS.HalfSpeedExample
