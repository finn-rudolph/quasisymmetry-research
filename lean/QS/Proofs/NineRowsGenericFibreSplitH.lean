module

public import QS.Proofs.NineRowsGenericFibreCoefficientInput
public import QS.Proofs.NineRowsGenericFibreBranchExpansion
public import QS.Lib.CollisionSymbolicRepresentation
import Mathlib.Tactic.Ring

/-! Evaluation with one factor of h retained. The algebra on H has
H²=hH. Its H coefficient is the divided difference between the
specializations H=h and H=0, including when h is a zero divisor. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

def withoutH (p : Poly) : Poly := ⟨p.num.filter (fun t => digit t.2 1 == 0),p.den⟩
def afterH (p : Poly) : Poly := ⟨(p.num.filter (fun t => 0<digit t.2 1)).map (fun t => (t.1,t.2-256)),p.den⟩

abbrev HSplit (A : Type) [CommRing A] (h : A) := QuadraticAlgebra A 0 h

def splitInput {A : Type} [CommRing A] (x : ℕ → A) (j : ℕ) : HSplit A (x 1) :=
  if j=1 then ⟨0,1⟩ else algebraMap A _ (x j)

def splitEnd {A : Type} [CommRing A] (h : A) : HSplit A h →ₐ[A] A :=
  QuadraticAlgebra.lift ⟨h,by simp [Algebra.smul_def]⟩

def splitBase {A : Type} [CommRing A] (h : A) : HSplit A h →ₐ[A] A :=
  QuadraticAlgebra.lift ⟨0,by simp⟩

theorem splitEnd_apply {A : Type} [CommRing A] (h : A) (a : HSplit A h) :
    splitEnd h a=a.re+a.im*h := by simp [splitEnd,QuadraticAlgebra.lift,Algebra.smul_def]

theorem splitBase_apply {A : Type} [CommRing A] (h : A) (a : HSplit A h) : splitBase h a=a.re := by
  simp [splitBase,QuadraticAlgebra.lift]

theorem splitMono_H {A : Type} [CommRing A] (x : ℕ → A) (m : ℕ) :
    mono (splitInput x) m =
      if digit m 1 = 0 then algebraMap A _ (mono x m) else ⟨0,mono x (m-256)⟩ := by
  let C := algebraMap A (HSplit A (x 1))
  let H : HSplit A (x 1) := ⟨0,1⟩
  have hpow (n : ℕ) : H^(n+1)=⟨0,x 1^n⟩ := by
    induction n with
    | zero => simp [H]
    | succ n ih =>
      rw [pow_succ,ih]
      apply QuadraticAlgebra.ext <;> simp [H,QuadraticAlgebra.re_mul,QuadraticAlgebra.im_mul,pow_succ,mul_comm]
  have mulH (a b : A) : C a*(⟨0,b⟩ : HSplit A (x 1))=⟨0,a*b⟩ := by
    apply QuadraticAlgebra.ext <;> simp [C,QuadraticAlgebra.re_mul,QuadraticAlgebra.im_mul]
  have hx (n : ℕ) : splitInput x (n+2)=C (x (n+2)) := by simp [splitInput,C]
  have hm (l : ℕ) : mono (fun j => splitInput x (j+2)) l=C (mono (fun j => x (j+2)) l) := by
    simp [mono,hx,map_prod]
  rw [mono_split_prefix _ 2,Fin.prod_univ_two,hm]
  by_cases he : digit m 1=0
  · rw [if_pos he,mono_split_prefix x 2,Fin.prod_univ_two]
    simp only [Fin.val_zero,Fin.val_one,he,pow_zero,mul_one]
    change C (x 0)^_ * C _ = C (_*_)
    rw [map_mul,map_pow]
  · obtain ⟨n,hn⟩ := Nat.exists_eq_succ_of_ne_zero he
    rw [if_neg he]
    change C (x 0)^digit m 0 * H^digit m 1 * C _=_
    rw [mul_right_comm,← map_pow,← map_mul,hn,hpow,mulH]
    apply congrArg (fun z : A => (⟨0,z⟩ : HSplit A (x 1)))
    rw [mono_split_prefix x 2 (m-256),Fin.prod_univ_two]
    simp only [Fin.val_zero,Fin.val_one]
    have hlow : digit (m-256) 0=digit m 0 ∧ digit (m-256) 1=n ∧ (m-256)/256^2=m/256^2 := by
      simp only [digit,Nat.pow_zero,Nat.pow_one,Nat.div_one] at hn ⊢
      omega
    rw [hlow.1,hlow.2.1,hlow.2.2]
    ac_rfl

theorem splitPoly_read {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (p : Poly) :
    p.qeval (splitInput x) = (⟨(withoutH p).qeval x,(afterH p).qeval x⟩ : HSplit A (x 1)) := by
  let C := algebraMap A (HSplit A (x 1))
  have hq : algebraMap ℚ (HSplit A (x 1))=C.comp (algebraMap ℚ A) := Subsingleton.elim _ _
  have he (l : CPoly) : eval (splitInput x) l =
      (⟨eval x (l.filter (fun t => digit t.2 1 == 0)),
        eval x ((l.filter (fun t => 0<digit t.2 1)).map (fun t => (t.1,t.2-256)))⟩ : HSplit A (x 1)) := by
    induction l with
    | nil => simp [eval_nil]
    | cons t l ih =>
      rw [eval_cons,ih,splitMono_H]
      have hi : (t.1 : HSplit A (x 1))=C (t.1:A) := (map_intCast C t.1).symm
      rw [hi]
      by_cases ht : digit t.2 1=0
      · apply QuadraticAlgebra.ext <;> simp [ht,eval_cons,C,QuadraticAlgebra.re_mul,QuadraticAlgebra.im_mul]
      · have hpos : 0<digit t.2 1 := Nat.pos_of_ne_zero ht
        apply QuadraticAlgebra.ext <;> simp [ht,hpos,eval_cons,C,QuadraticAlgebra.re_mul,QuadraticAlgebra.im_mul]
  unfold Poly.qeval
  rw [hq,RingHom.comp_apply,he]
  change (⟨algebraMap ℚ A (1/(p.den:ℚ)),0⟩ : HSplit A (x 1)) * _ = _
  apply QuadraticAlgebra.ext <;> simp only [QuadraticAlgebra.re_mul,QuadraticAlgebra.im_mul,zero_mul,mul_zero,add_zero,zero_add,withoutH,afterH]

end
end QS.NineRowsGenericFibreProof
