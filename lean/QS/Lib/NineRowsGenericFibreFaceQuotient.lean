module

public import QS.Lib.NineRowsGenericFibreWeighted
public import Mathlib.RingTheory.Ideal.Quotient.Operations
import Mathlib.Tactic.Ring

/-! Read a homogeneous face from its value in the quotient by the next
power of the uniformizing element. No discreteness assumption is needed. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

abbrev faceIdeal {A : Type} [CommRing A] (r : A) (n : ℕ) := Ideal.span ({r^(n+1)} : Set A)

def faceQuot {A : Type} [CommRing A] (r : A) (n : ℕ) := Ideal.Quotient.mk (faceIdeal r n)

theorem faceQuot_nil {A : Type} [CommRing A] (r : A) (n : ℕ) : (faceQuot r n r)^(n+1)=0 :=
  (map_pow (faceQuot r n) r (n+1)).symm.trans (Ideal.Quotient.eq_zero_iff_mem.mpr (Ideal.mem_span_singleton_self _))

theorem faceQuot_cut {A : Type} [CommRing A] (r : A) (w v n : ℕ) (x : ℕ → A) (a b : ℕ)
    (hab : n<faceWeight w v a+faceWeight w v b) :
    mono (faceQuot r n ∘ weightedInput w v r x) a * mono (faceQuot r n ∘ weightedInput w v r x) b=0 := by
  have he : faceQuot r n ∘ weightedInput w v r x = weightedInput w v (faceQuot r n r) (faceQuot r n ∘ x) := by
    funext j
    cases j with
    | zero => exact (map_mul _ _ _).trans (congrArg (·*_) (map_pow _ _ _))
    | succ j => cases j with
      | zero => exact (map_mul _ _ _).trans (congrArg (·*_) (map_pow _ _ _))
      | succ j => rfl
  rw [he]
  exact weighted_cut w v n _ _ (faceQuot_nil r n) a b hab

theorem face_qeval_map {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (x : ℕ → A) (p : Poly) : f (p.qeval x)=p.qeval (f ∘ x) := by
  have hh : f.comp (algebraMap ℚ A) = algebraMap ℚ B := Subsingleton.elim _ _
  simp only [Poly.qeval,map_mul,← RingHom.comp_apply,hh]
  unfold Cert.eval
  simp [map_list_sum,Function.comp_def,List.map_map,mono,map_prod]

theorem homogeneous_face_zero {A B : Type} [CommRing A] [IsDomain A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (ρ : A →+* B) (r : A) (hr : r≠0) (hρ : ρ r=0) (w v n : ℕ) (x : ℕ → A) (p : Poly)
    (hp : ∀ t ∈ p.num, faceWeight w v t.2=n) (he : p.qeval (faceQuot r n ∘ weightedInput w v r x)=0) :
    p.qeval (ρ ∘ x)=0 := by
  have hc (l : CPoly) (hl : ∀ t ∈ l, faceWeight w v t.2=n) :
      eval (weightedInput w v r x) l=r^n*eval x l := by
    induction l with
    | nil => simp
    | cons t l ih =>
      rw [eval_cons,eval_cons,weighted_mono,hl _ List.mem_cons_self,ih (fun u hu => hl _ (.tail _ hu))]
      ring
  have hF : p.qeval (weightedInput w v r x) = r^n*p.qeval x := by unfold Poly.qeval; rw [hc _ hp]; ring
  rw [← face_qeval_map,hF] at he
  obtain ⟨s,hs⟩ := Ideal.mem_span_singleton.mp (Ideal.Quotient.eq_zero_iff_mem.mp he)
  have hh : p.qeval x=r*s := by
    apply mul_left_cancel₀ (pow_ne_zero n hr)
    simpa only [pow_succ,mul_assoc] using hs
  rw [← face_qeval_map,hh,map_mul,hρ,zero_mul]

end
end QS.NineRowsGenericFibreProof
