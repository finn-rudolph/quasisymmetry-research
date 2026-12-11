module

public import QS.Defs.IsGerm
public import QS.Lib.LaurentSubstitution
import QS.Proofs.GermCellOrbit
import QS.Proofs.GermCellLeading
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Tactic

/-! Leading data at a pole with bounded logarithmic speed. -/

public section
namespace QS.CurveNoPoleIProof
open TStar HahnSeries LaurentSeries LaurentBoundary LaurentSubstitution

abbrev Series := LaurentSeries ℂ

theorem positive_lead {u : Series} (h : 0 < u.orderTop) : RegularLead u 0 := by
  simpa only [coeff_eq_zero_of_lt_orderTop h] using regularLead_of_order u h.le

theorem ratio_lead {x l : Series} {a b : ℂ} (ha : a ≠ 0)
    (hx : 0 ≤ x.orderTop) (h : 0 < (C a * l - C b * x).orderTop) :
    RegularLead l (b / a * x.coeff 0) := by
  have hh := (regularLead_const a⁻¹).mul ((positive_lead h).add ((regularLead_const b).mul
    (regularLead_of_order x hx)))
  rw [sub_add_cancel, map_inv₀, inv_mul_cancel_left₀ ((map_ne_zero _).mpr ha)] at hh
  simpa only [zero_add, div_eq_mul_inv, mul_assoc, mul_left_comm, mul_comm] using hh

/-- The nominal wall order forces the pole of t⁻¹ to have even multiplicity.
The same integer is the exact pole order of c-d. -/
theorem wall_order {w t : Series} (ht : 0 < t.orderTop)
    (he : 2 • w.orderTop + t.orderTop = 0) :
    ∃ n : ℕ, 0 < n ∧ w.orderTop = ((-(n:ℤ) : ℤ) : WithTop ℤ) ∧
      t.orderTop = (((2*n:ℕ) : ℤ) : WithTop ℤ) := by
  cases hw : w.orderTop with
  | top => simp [hw,two_nsmul] at he
  | coe j =>
    cases hto : t.orderTop with
    | top => simp [hto] at he
    | coe m =>
      rw [hw,hto,two_nsmul,← WithTop.coe_add,← WithTop.coe_add, WithTop.coe_eq_zero] at he
      have hm := WithTop.coe_pos.mp (hto ▸ ht)
      refine ⟨(-j).toNat, by omega, ?_, ?_⟩ <;> norm_cast <;> omega

theorem spin_product_pos {w t : Series} (ht : 0 < t.orderTop)
    (hw : 0 ≤ w.orderTop ∨ 2 • w.orderTop + t.orderTop = 0) :
    0 < (t*w).orderTop := by
  rw [orderTop_mul]
  rcases hw with hb | he
  · exact add_pos_of_pos_of_nonneg ht hb
  · obtain ⟨n,hn,hwo,hto⟩ := wall_order ht he
    rw [hwo,hto,← WithTop.coe_add]
    apply WithTop.coe_pos.mpr
    omega

/-- The slope equation alone gives X²=hF when x and ℓ are bounded and
t(c-d) tends to zero. This includes the entire square-root wall. -/
theorem residue_square (k : Constants ℂ) (ψ : ChartRing →ₐ[ℂ] Series) {V : Series}
    (hg : IsGerm k ψ V) (hx : 0 ≤ (ψ (xMean k)).orderTop)
    (hl : 0 ≤ (ψ (ell k)).orderTop)
    (hw : 0 < (ψ (coord .t) * ψ (coord .c - coord .d)).orderTop) :
    (ψ (xMean k)).coeff 0 ^ 2 = k.hF := by
  let := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
  let s := GermCell.ofChart k ψ
  have hs := GermCell.ofChart_solves k ψ hg.2.1 hg.2.2.2
  have ot : s.t.orderTop = (s.t.order : WithTop ℤ) := (order_eq_orderTop_of_ne_zero hs.tn).symm
  have hn : 0 < s.t.order := WithTop.coe_lt_coe.mp (ot ▸ hg.2.2.2)
  obtain ⟨κ,hκ,atT⟩ := GermCell.exists_scale ot hn
  have ax : At κ s.x 0 (s.x.coeff 0) := ⟨hx, by simp⟩
  have th := atT.euler_step hn.ne' hκ ax
  have eth : RegularLead (s.theta s.x) 0 := by
    have eqn := th.coeff
    simp only [Int.cast_zero, mul_zero, zero_div, zpow_zero, one_mul, zero_mul] at eqn
    change RegularLead ((euler s.t) s.x) 0
    rw [← eqn]
    exact regularLead_of_order _ th.bound
  have xl := regularLead_of_order s.x hx
  have ll := regularLead_of_order s.l hl
  have tl := positive_lead hg.2.2.2
  have c0 (j) : RegularLead (s.param j) (GermCell.parameter k j) :=
    regularLead_const _
  have half : RegularLead (1/2 : Series) (1/2 : ℂ) := by
    simpa only [map_div₀,map_one,map_ofNat] using regularLead_const (1/2 : ℂ)
  have ct : RegularLead (2 : Series) (2 : ℂ) := by
    simpa only [map_ofNat] using regularLead_const (2 : ℂ)
  have neghalf : RegularLead (-(1/2) : Series) (-(1/2) : ℂ) := by
    simpa only [map_neg,map_div₀,map_one,map_ofNat] using regularLead_const (-(1/2) : ℂ)
  have tz : RegularLead (s.t*s.z) 0 := by
    rw [map_sub] at hw
    change 0 < (s.t*(s.c-s.d)).orderTop at hw
    change s.Solves at hs
    rw [hs.eq_z]
    convert (ct.mul (positive_lead hw)).add (((c0 0).mul (tl.mul tl)).mul half) using 1 <;> (try dsimp only [s, GermCell.ofChart]) <;> ring
  have lhs : RegularLead (s.δ s.x) 0 := by
    rw [GermCell.State.δ_apply]
    convert (neghalf.mul ll).mul eth using 1 <;> ring
  have rhs := ((c0 1).sub (xl.mul xl)).sub (((c0 0).mul tz).mul half)
  have hd : s.param 1 - s.x*s.x - s.param 0*(s.t*s.z)*(1/2) = s.δ s.x := by
    rw [hs.dx]; ring
  rw [hd] at rhs
  have hcoeff := lhs.coeff_eq.symm.trans rhs.coeff_eq
  change s.x.coeff 0 ^ 2 = k.hF
  change 0 = k.hF - _ - _ at hcoeff
  linear_combination hcoeff

end QS.CurveNoPoleIProof
