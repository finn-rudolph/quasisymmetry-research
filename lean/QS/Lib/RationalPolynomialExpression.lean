module

public import QS.Lib.ChartExpressions
public import Mathlib.RingTheory.Localization.FractionRing
import Mathlib.Algebra.MvPolynomial.Eval
import Mathlib.RingTheory.MvPolynomial.Basic
import Mathlib.Algebra.CharP.Algebra

/-! The polynomial fragment of the chart expression checker is sound over
arbitrary rational algebras, including quotients of valuation rings. -/

public section
namespace QS.ChartCalc.Expr
variable {A B : Type*} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]

@[expose] def ratPolynomial : Expr → Bool
  | .var _ | .rat _ => true
  | .invVar _ => false
  | .add a b | .mul a b => a.ratPolynomial && b.ratPolynomial
  | .neg a | .pow a _ => a.ratPolynomial

@[expose] noncomputable def ringValue (x : ℕ → A) : Expr → A
  | .var i => x i
  | .invVar _ => 0
  | .rat c => algebraMap ℚ A c
  | .add a b => ringValue x a + ringValue x b
  | .mul a b => ringValue x a * ringValue x b
  | .neg a => -(ringValue x a)
  | .pow a n => (ringValue x a)^n

theorem map_ringValue (f : A →+* B) (x : ℕ → A) (e : Expr) :
    f (e.ringValue x) = e.ringValue (f ∘ x) := by
  induction e <;> simp_all [ringValue,RingHom.map_rat_algebraMap]

theorem ringValue_field {F : Type*} [Field F] [CharZero F] (x : ℕ → F) (e : Expr) (h : e.ratPolynomial) :
    e.ringValue x = e.value x := by
  induction e <;> simp_all [ratPolynomial,ringValue,value]

theorem ringValue_zero_of_check (x : ℕ → A) (e : Expr) (he : e.ratPolynomial) (hc : e.zeroCheck 0) :
    e.ringValue x = 0 := by
  let P := MvPolynomial ℕ ℚ
  let F := FractionRing P
  let ι := algebraMap P F
  let : CharZero F := charZero_of_injective_ringHom (IsFractionRing.injective P F)
  let X : ℕ → P := MvPolynomial.X
  have h := value_zero_of_check (ι ∘ X) (B := 0) (by simp [Cert.mono_zero]) e hc
  rw [←ringValue_field _ _ he,←map_ringValue] at h
  have hP : e.ringValue X = 0 := IsFractionRing.injective P F (h.trans (map_zero ι).symm)
  let φ := (MvPolynomial.aeval x : P →ₐ[ℚ] A)
  have hh := congrArg φ.toRingHom hP
  simpa only [map_ringValue,show φ.toRingHom ∘ X = x from funext (fun _ => MvPolynomial.aeval_X _ _),
    map_zero] using hh

theorem sum_ringValue (x : ℕ → A) (es : List Expr) :
    (sum es).ringValue x = (es.map (ringValue x)).sum := by
  suffices ∀ n, ∀ l : List Expr, (sumAux n l).ringValue x = (l.map (ringValue x)).sum from this _ _
  have pair (l : List Expr) : ((pairSum l).map (ringValue x)).sum = (l.map (ringValue x)).sum := by
    induction l using pairSum.induct <;> simp_all [pairSum,ringValue,add_assoc]
  intro n
  induction n with
  | zero =>
    intro l
    induction l <;> simp_all [sumAux,ringValue]
  | succ n ih =>
    rintro (_ | ⟨a,_ | ⟨b,l⟩⟩) <;> simp [sumAux,ringValue,ih,pair,add_assoc]

end QS.ChartCalc.Expr
