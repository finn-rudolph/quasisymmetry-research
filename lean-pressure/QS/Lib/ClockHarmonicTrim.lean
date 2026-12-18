module

public import QS.Lib.ClockHarmonicFifth
import QS.Lib.ParticularPlaceEval
import QS.Lib.CertDeriv

/-! Specializing a table to zero Taylor series. At the matched speed the
p and Y jets, several phase pairs and four profile slots vanish at the
level of entire Taylor series. Dropping their multiples changes the
smooth representative. We preserve the series at the center and prove
the new table represents the new polynomial on the whole interval. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Harmonic.Fifth

open PressureInput Cert ActiveClock Pressure
open scoped ContDiff

noncomputable section

def slots : List ℕ :=
  [5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,23,24,31,32,33,34,
   40,41,42,43,48,49,50,51,52,53,63,64]

def trimP (p : CPoly) : CPoly :=
  p.filter fun a => slots.all fun i => Nat.beq (digit a.2 i) 0

def trimTable (T : Table) : Table := T.map fun e => (e.1, trimP e.2)

def trim : OTab → OTab
  | none => none
  | some (N,T) => if N = 0 then none else some (N, trimTable T)

def trimT (t : TTab) : TTab := ⟨trim t.N, trim t.L, trim t.T⟩

theorem trimP_eval {A : Type*} [CommRing A] (z : ℕ → A)
    (hz : ∀ i ∈ slots, z i = 0) (p : CPoly) : eval z (trimP p) = eval z p := by
  induction p with
  | nil => rfl
  | cons a p ih =>
    unfold trimP at *
    rw [List.filter_cons,eval_cons]
    split
    · rw [eval_cons,ih]
    · rename_i h
      have hex : ∃ i ∈ slots, digit a.2 i ≠ 0 := by
        by_contra! h'
        exact h (List.all_eq_true.mpr fun i hi => Nat.beq_eq.mpr (h' i hi))
      obtain ⟨i,hi,hn⟩ := hex
      rw [mono_sub_unit z hn,hz i hi,mul_zero,mul_zero,zero_add,ih]

variable {x : ℕ → ℝ → ℝ} {s : ℝ} {J : Set ℝ} {n : ℕ}

def realize (x : ℕ → ℝ → ℝ) (T : Table) : Poly :=
  (T.map fun e => MvPolynomial.monomial (key e.1.1 e.1.2) (fun l => val x l e.2)).sum

theorem evl_realize (l : ℝ) (T : Table) : evl l (realize x T) = tpoly x l T := by
  simp [realize,tpoly,evl,map_list_sum,Function.comp_def]

variable (hx : ∀ i, ContDiffAt ℝ ∞ (x i) s)
    (hz : ∀ i ∈ slots, taylorAt (x i) s = 0)
include hx hz

theorem trim_same (T : Table) : SamePoly s (realize x T) (realize x (trimTable T)) := by
  induction T with
  | nil => exact SamePoly.zero
  | cons a T ih =>
    simp only [realize,trimTable,List.map_cons,List.sum_cons]
    refine SamePoly.add ?_ ih
    intro e
    rw [MvPolynomial.coeff_monomial,MvPolynomial.coeff_monomial]
    split
    · have hp := PressurePlace.Rows.transfer_eval hx a.2
      have hq := PressurePlace.Rows.transfer_eval hx (trimP a.2)
      exact ⟨hp.1, hq.1, hp.2.trans ((trimP_eval _ hz _).symm.trans hq.2.symm)⟩
    · exact SameJet.zero

/-- Add the difference of the two tables divided by their common scale.
This also preserves any terms of the old representative beyond degree n. -/
theorem trim_rep {p q : Poly} {t : OTab} (h : SamePoly s p q) (hr : Rep x J n q t) :
    ∃ q', SamePoly s p q' ∧ Rep x J n q' (trim t) := by
  rcases t with _|⟨N,T⟩
  · exact ⟨q,h,hr⟩
  by_cases hn : N = 0
  · exact ⟨q,h,by simp [trim,hn,Rep]⟩
  let δ := realize x (trimTable T) - realize x T
  refine ⟨q + scalar (N : ℝ)⁻¹ * δ, ?_, ?_⟩
  · have ht := trim_same hx hz T
    have hrfl : SamePoly s (realize x T) (realize x T) :=
      fun e => SameJet.of_smooth (ht e).left
    have hδ : SamePoly s 0 δ := by simpa only [sub_self] using ht.sub hrfl
    simpa only [scalar,mul_zero,add_zero] using
      h.add ((SamePoly.axial_eq (SameJet.const (N : ℝ)⁻¹)).mul hδ)
  rw [trim,ite_eq_right hn,Rep]
  rw [Rep] at hr
  intro l hl i j hij
  have he := hr l hl i j hij
  rw [MvPolynomial.coeff_C_mul] at he
  unfold δ
  rw [map_add,map_mul,scalar,axial,evl_C,map_sub,
    evl_realize,evl_realize,MvPolynomial.coeff_C_mul,coeff_add',
    MvPolynomial.coeff_C_mul,MvPolynomial.coeff_sub,mul_add,he,← mul_assoc,
    mul_inv_cancel₀ (by exact_mod_cast hn),one_mul,add_sub_cancel]

theorem trim_triple {X Y : Triple} {t : TTab} (h : SameTriple s X Y)
    (hr : RepT x J n Y t) : ∃ Y', SameTriple s X Y' ∧ RepT x J n Y' (trimT t) := by
  obtain ⟨a,ha,ra⟩ := trim_rep hx hz h.N hr.1
  obtain ⟨b,hb,rb⟩ := trim_rep hx hz h.L hr.2.1
  obtain ⟨c,hc,rc⟩ := trim_rep hx hz h.T hr.2.2
  exact ⟨⟨a,b,c⟩,⟨ha,hb,hc⟩,ra,rb,rc⟩

end
end QS.ClockCurve.Curve.Harmonic.Fifth
