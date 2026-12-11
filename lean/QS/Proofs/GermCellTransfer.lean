module

public import QS.Proofs.GermCellLeading
public import QS.Proofs.GermCellCoverC
public import QS.Proofs.GermCellCoverD
public import QS.Proofs.GermCellCoverZ
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A tie with P = ±L forces one invertible quadrupole strictly above the order
of ℓ. Applying the corresponding smaller-coordinate chart rules out this case. -/

public section
namespace QS.GermCell
open LaurentBoundary HahnSeries
variable {K : Type*} [Field K] [CharZero K] [CharZero (LaurentSeries K)]

private theorem rat_mul_at {κ : K} (hκ : κ ≠ 0) {f : LaurentSeries K} {i : ℤ} {a : K}
    (h : At κ f i a) (r : ℚ) : At κ ((r : LaurentSeries K)*f) i ((r : K)*a) := by
  have hr := (At.constant κ (r : K)).mul h hκ
  simpa only [map_ratCast, zero_add] using hr

private theorem transfer (s : State (LaurentSeries K)) (hs : s.Solves)
    (params : ℕ → K) (hparam : ∀ i, s.param i = C (params i)) {κ : K} (hκ : κ ≠ 0)
    {n e : ℤ} (hn : 0 < n) (he : e < 0) (ht : At κ s.t n 1)
    (hx : 0 ≤ s.x.orderTop) (hl : (e : WithTop ℤ) ≤ s.l.orderTop) (hz : (e : WithTop ℤ) ≤ s.z.orderTop)
    (htie : (scaled κ s.l e - scaled κ s.z e)*(scaled κ s.l e + scaled κ s.z e) = 0) :
    (e : WithTop ℤ) < s.c.orderTop ∨ (e : WithTop ℤ) < s.d.orderTop := by
  have ax := (At.of_bound hκ (i := 0) hx).lower he
  have at0 := ((At.constant κ (params 0)).mul ht hκ).lower (show e < 0+n by omega)
  rw [← hparam] at at0
  have al : At κ s.l e (scaled κ s.l e) := At.of_bound hκ hl
  have az : At κ s.z e (scaled κ s.z e) := At.of_bound hκ hz
  have base := (rat_mul_at hκ ax (1/2)).add (rat_mul_at hκ al (-1/4))
  rcases mul_eq_zero.mp htie with h | h
  · left
    have ac := (base.add (rat_mul_at hκ az (1/4))).add (rat_mul_at hκ at0 (-1/8))
    apply At.strict (κ := κ)
    convert ac using 1
    · push_cast
      linear_combination (1/2)*hs.sum_cd - (1/4)*hs.eq_z
    · push_cast
      linear_combination h/4
  · right
    have ad := (base.add (rat_mul_at hκ az (-1/4))).add (rat_mul_at hκ at0 (1/8))
    apply At.strict (κ := κ)
    convert ad using 1
    · push_cast
      linear_combination (1/2)*hs.sum_cd + (1/4)*hs.eq_z
    · push_cast
      linear_combination h/4

private theorem smaller_impossible (s : State (LaurentSeries K)) (hs : s.Solves)
    (params : ℕ → K) (hparam : ∀ i, s.param i = C (params i)) (hθ : s.theta = euler s.t)
    {κ : K} (hκ : κ ≠ 0) {n e : ℤ} (hn : 0 < n) (he : e < 0) (ht : At κ s.t n 1)
    (hx : 0 ≤ s.x.orderTop) (hl : s.l.orderTop = e) (ch : Chart) (hch : ch = .C ∨ ch = .D)
    (hsmall : (e : WithTop ℤ) < (s.primary ch).orderTop) : False := by
  have hp : s.primary ch ≠ 0 := hch.elim (fun h => h ▸ hs.cn) (fun h => h ▸ hs.dn)
  let j := (s.primary ch).order
  have hj : (s.primary ch).orderTop = j := (order_eq_orderTop_of_ne_zero hp).symm
  let m := boundaryPoint s ch params κ n e j
  have sys : FaceSystem ch m := boundary_faces s hs ch params hparam hθ hκ hn ht hx hl.ge hj.ge
  have hL : m.L ≠ 0 := scaled_ne hκ hl
  have hP : m.P ≠ 0 := scaled_ne hκ hj
  have hb : 0 < m.b := by
    change 0 < exponent n e
    simpa [exponent] using (exponent_lt (e := 0) (j := e) hn).2 he
  have hq : m.q < m.b := (exponent_lt hn).2 (WithTop.coe_lt_coe.mp (hj ▸ hsmall))
  rcases hch with rfl | rfl
  · apply CoverC.classify m sys hL hP hb
    linarith
  · apply CoverD.classify m sys hL hP hb
    linarith

/-- The classification from the field equations alone, at every nonzero δ. -/
theorem classify_state [IsAlgClosed K] (s : State (LaurentSeries K)) (hs : s.Solves)
    (params : ℕ → K) (hparam : ∀ i, s.param i = C (params i)) (hδ : params 0 ≠ 0)
    (hθ : s.theta = euler s.t) (htpos : 0 < s.t.orderTop) (hx : 0 ≤ s.x.orderTop)
    (hlneg : s.l.orderTop < 0) :
    2 • s.l.orderTop + s.t.orderTop = 0 ∧ 0 < (s.t*s.l^2+1).orderTop ∧ 0 ≤ s.z.orderTop := by
  let n := s.t.order
  let e := s.l.order
  have htn : s.t.orderTop = n := (order_eq_orderTop_of_ne_zero hs.tn).symm
  have hn : 0 < n := WithTop.coe_lt_coe.mp (htn ▸ htpos)
  have hln : s.l.orderTop = e := (order_eq_orderTop_of_ne_zero
    (show s.l ≠ 0 by intro he; simp [he] at hlneg)).symm
  have he : e < 0 := WithTop.coe_lt_coe.mp (hln ▸ hlneg)
  obtain ⟨κ,hκ,ht⟩ := exists_scale htn hn
  obtain ⟨j,hj,hz,hz'⟩ := bounded_primary_index s.z
  let m := boundaryPoint s .Z params κ n e j
  have sys : FaceSystem .Z m := boundary_faces s hs .Z params hparam hθ hκ hn ht hx hln.ge hz
  have hL : m.L ≠ 0 := scaled_ne hκ hln
  have hP : 0 < m.q → m.P ≠ 0 := by
    intro hq
    have h : exponent n 0 < exponent n j := by simpa [exponent, m, boundaryPoint] using hq
    exact scaled_ne hκ (hz' ((exponent_lt hn).1 h))
  have hb : 0 < m.b := by
    change 0 < exponent n e
    simpa [exponent] using (exponent_lt (n := n) (e := 0) (j := e) hn).2 he
  have hq : 0 ≤ m.q := by
    change 0 ≤ -2*(j : ℚ)/(n : ℚ)
    apply div_nonneg _ (by exact_mod_cast hn.le)
    have hj' : (j : ℚ) ≤ 0 := by exact_mod_cast hj
    linarith
  rcases CoverZ.classify m sys hL hP hδ hb hq with ⟨hb1,hq0,hroot⟩ | ⟨htie,hroots⟩
  · have hslope : n + e + e = 0 := by
      change -2*(e : ℚ)/(n : ℚ) = 1 at hb1
      have hnq : (n : ℚ) ≠ 0 := by exact_mod_cast hn.ne'
      field_simp [hnq] at hb1
      exact_mod_cast (show (n : ℚ) + (e : ℚ) + (e : ℚ) = 0 by linarith)
    have hj0 : j = 0 := by
      apply exponent_injective hn
      simpa [exponent, m, boundaryPoint] using hq0
    have al : At κ s.l e m.L := At.of_bound hκ hln.ge
    have htl := (ht.mul al hκ).mul al hκ
    rw [hslope] at htl
    have hone : At κ (1 : LaurentSeries K) 0 1 := by
      rw [← map_one (C : K →+* LaurentSeries K)]; exact At.constant κ 1
    have ha := htl.add hone
    have hv : 1*m.L*m.L+1 = 0 := by linear_combination hroot
    rw [hv, mul_assoc, ← sq] at ha
    refine ⟨?_, ha.strict, by simpa [hj0] using hz⟩
    rw [hln, htn, two_nsmul, ← WithTop.coe_add, ← WithTop.coe_add]
    exact_mod_cast (show e+e+n = 0 by omega)
  · have hj' : e = j := exponent_injective hn htie
    subst j
    rcases transfer s hs params hparam hκ hn he ht hx hln.ge hz hroots with hc | hd
    · exact (smaller_impossible s hs params hparam hθ hκ hn he ht hx hln .C (Or.inl rfl) hc).elim
    · exact (smaller_impossible s hs params hparam hθ hκ hn he ht hx hln .D (Or.inr rfl) hd).elim

end QS.GermCell
