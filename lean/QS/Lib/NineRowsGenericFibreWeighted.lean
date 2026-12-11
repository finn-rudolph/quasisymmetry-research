module

public import QS.Lib.NineRowsGenericFibreFilteredProduct
import QS.Lib.CertSum
import Mathlib.Tactic.Ring

/-! Weighted order and passage to the residue field of a finite initial
form. Coefficients can depend on any number of weight-zero parameters. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar.Grading
noncomputable section

def faceWeight (w v m : ℕ) := w*digit m 0+v*digit m 1

def weightedInput {A : Type} [CommMonoid A] (w v : ℕ) (r : A) (x : ℕ → A) : ℕ → A
  | 0 => r^w*x 0
  | 1 => r^v*x 1
  | n+2 => x (n+2)

theorem weighted_mono {A : Type} [CommMonoid A] (w v : ℕ) (r : A) (x : ℕ → A) (m : ℕ) :
    mono (weightedInput w v r x) m = r^faceWeight w v m * mono x m := by
  rw [ChartCalc.Expr.mono_uncons _ m,ChartCalc.Expr.mono_uncons x m]
  rw [ChartCalc.Expr.mono_uncons _ (m/256),ChartCalc.Expr.mono_uncons (fun j => x (j+1)) (m/256)]
  have h1 : digit m 1 = (m/256)%256 := by rw [show 1=0+1 by decide,digit_succ,digit_zero]
  simp only [weightedInput,faceWeight,h1,digit_zero,pow_add,pow_mul,mul_pow]
  ac_rfl

theorem weighted_cut {A : Type} [CommRing A] (w v n : ℕ) (r : A) (x : ℕ → A) (hr : r^(n+1)=0)
    (a b : ℕ) (hab : n < faceWeight w v a + faceWeight w v b) :
    mono (weightedInput w v r x) a * mono (weightedInput w v r x) b = 0 := by
  have H : r^(faceWeight w v a+faceWeight w v b)=0 := by
    obtain ⟨s,hs⟩ := Nat.exists_eq_add_of_le hab
    rw [hs,pow_add,hr,zero_mul]
  rw [weighted_mono,weighted_mono,mul_mul_mul_comm,← pow_add,H,zero_mul]

def initialTerms (w v n : ℕ) (p : CPoly) : CPoly := p.filter fun t => faceWeight w v t.2 == n

theorem initial_of_remainder {A B : Type} [CommRing A] [IsDomain A] [CommRing B] (ρ : A →+* B)
    (w v n : ℕ) (r : A) (x : ℕ → A) (hr : r≠0) (hρ : ρ r=0) (p : CPoly)
    (hp : ∀ t ∈ p, n ≤ faceWeight w v t.2) (a : A)
    (he : Cert.eval (weightedInput w v r x) p = r^(n+1)*a) :
    Cert.eval (ρ ∘ x) (initialTerms w v n p) = 0 := by
  let f (t : ℤ × ℕ) : A := r^(faceWeight w v t.2-n)*((t.1:A)*mono x t.2)
  have hfac : Cert.eval (weightedInput w v r x) p = r^n*(p.map f).sum := by
    unfold Cert.eval
    rw [← List.sum_map_mul_left]
    congr 1
    apply List.map_congr_left
    intro t ht
    have hq := Nat.add_sub_of_le (hp t ht)
    rw [weighted_mono,show faceWeight w v t.2=n+(faceWeight w v t.2-n) from hq.symm,pow_add]
    unfold f
    ring
  have hs : (p.map f).sum = r*a := by
    apply mul_left_cancel₀ (pow_ne_zero n hr)
    rw [← hfac,he,pow_succ,mul_assoc]
  have hm (m : ℕ) : ρ (mono x m)=mono (ρ ∘ x) m := by simp [mono,Function.comp_def]
  have H (l : CPoly) : ρ (l.map f).sum = Cert.eval (ρ ∘ x) (initialTerms w v n l) ∨
      ∃ t ∈ l, faceWeight w v t.2<n := by
    by_cases h : ∀ t ∈ l, n ≤ faceWeight w v t.2
    · left
      induction l with
      | nil => simp [initialTerms,eval_nil]
      | cons t l ih =>
        have hle := h _ List.mem_cons_self
        have hh := ih fun u hu => h _ (.tail t hu)
        rw [List.map_cons,List.sum_cons,map_add,hh]
        by_cases hv : faceWeight w v t.2=n
        · simp [initialTerms,hv,f,map_mul,hm,eval_cons]
        · have hd : faceWeight w v t.2-n≠0 := by omega
          simp [initialTerms,hv,f,map_mul,map_pow,hρ,zero_pow hd]
    · right; simpa using h
  have hh := (H p).resolve_right (by rintro ⟨t,ht,hlt⟩; exact (hp _ ht).not_gt hlt)
  rw [← hh,hs,map_mul,hρ,zero_mul]

end
end QS.NineRowsGenericFibreProof
