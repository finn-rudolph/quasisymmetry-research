module

public import QS.Lib.ChartExpressionDerivative
public import QS.Lib.CertPlaceArithmetic
import Mathlib.Tactic

/-! Polynomial arithmetic modulo monomials known to vanish in the target algebra.
The test may discard any such monomials, including inside a product. -/

@[expose] public section
namespace QS.ChartCalc
open Cert Cert.Place

noncomputable section

/-- Ring interpretation of a chart expression. All inverted letters are supplied
separately as ring symbols, so the compiler rejects an explicit inverse. -/
def Expr.inRing {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) : Expr → A
  | .var i => x i
  | .invVar _ => 0
  | .rat r => algebraMap ℚ A r
  | .add a b => a.inRing x + b.inRing x
  | .mul a b => a.inRing x * b.inRing x
  | .neg a => -a.inRing x
  | .pow a n => a.inRing x ^ n

theorem Expr.map_inRing {A B : Type*} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (x : ℕ → A) (e : Expr) :
    f (e.inRing x) = e.inRing (f ∘ x) := by
  induction e <;> simp [inRing, *,RingHom.map_rat_algebraMap,Function.comp_def]

namespace Truncate

def trim (drop : ℕ → Bool) (p : Poly) : Poly :=
  { p with num := p.num.filter fun t => !(drop t.2) }

def times (drop : ℕ → Bool) (p q : Poly) : Option Poly := do
  if p.num.isEmpty || q.num.isEmpty then return Poly.zero
  return trim drop (← p.mul [] q)

def power (drop : ℕ → Bool) (p : Poly) : ℕ → Option Poly
  | 0 => some Poly.one
  | n+1 => do times drop p (← power drop p n)

def compile (drop : ℕ → Bool) : Expr → Option Poly
  | .var i => some (trim drop ⟨Branch.coord i,1⟩)
  | .invVar _ => none
  | .rat r => some ⟨if r.num == 0 then [] else [(r.num,0)],r.den⟩
  | .neg a => do return (← compile drop a).neg
  | .add a b => do return (← compile drop a).add (← compile drop b)
  | .mul a b => do
    let p ← compile drop a
    if p.num.isEmpty then return Poly.zero
    times drop p (← compile drop b)
  | .pow a n => do power drop (← compile drop a) n

def zero (drop : ℕ → Bool) (e : Expr) : Bool :=
  match compile drop e with
  | some p => p.num.isEmpty
  | none => false

variable {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A)
    {drop : ℕ → Bool} (hd : ∀ m, drop m = true → mono x m = 0)

include hd

private theorem trim_eval (p : Poly) : (trim drop p).qeval x = p.qeval x := by
  suffices ∀ l : CPoly, eval x (l.filter fun t => !(drop t.2)) = eval x l by
    simp [trim,Poly.qeval,this]
  intro l
  induction l with
  | nil => rfl
  | cons a l ih =>
    cases h : drop a.2
    · simp [h,ih]
    · simp [h,ih,hd _ h]

private theorem times_spec {p q r : Poly} (hp : 0 < p.den) (hq : 0 < q.den)
    (h : times drop p q = some r) :
    0 < r.den ∧ r.qeval x = p.qeval x * q.qeval x := by
  unfold times at h
  split at h
  · cases Option.some.inj h
    rename_i hz
    rcases Bool.or_eq_true_iff.mp hz with hp | hq <;>
      simp [Poly.zero, qeval_empty x (List.isEmpty_iff.mp (by assumption : _ = true))]
  · obtain ⟨v,hv,he⟩ := Option.bind_eq_some_iff.mp h
    cases Option.some.inj he
    have hr := mul_spec x (ps := []) (by simp) (by simp) hp hq hv
    exact ⟨hr.1,(trim_eval x hd _).trans hr.2⟩

private theorem power_spec {p r : Poly} (hp : 0 < p.den) (n : ℕ)
    (h : power drop p n = some r) : 0 < r.den ∧ r.qeval x = p.qeval x ^ n := by
  induction n generalizing r with
  | zero =>
    cases Option.some.inj h
    simp [Poly.one,Poly.qeval,Branch.one,mono_zero]
  | succ n ih =>
    obtain ⟨q,hq,hr⟩ := Option.bind_eq_some_iff.mp h
    have H := ih hq
    simpa [H.2,pow_succ'] using times_spec x hd hp H.1 hr

theorem compile_spec (e : Expr) {p : Poly} (h : compile drop e = some p) :
    0 < p.den ∧ p.qeval x = e.inRing x := by
  induction e generalizing p with
  | invVar => contradiction
  | var i =>
    cases Option.some.inj h
    rw [trim_eval x hd]
    simp [trim,Poly.qeval,Expr.inRing,Branch.coord,mono_unit]
  | rat r =>
    cases Option.some.inj h
    refine ⟨r.den_pos,?_⟩
    by_cases hr : r.num = 0
    · have : r = 0 := Rat.num_eq_zero.mp hr
      subst r; simp [Poly.qeval,Expr.inRing]
    · simp only [beq_iff_eq,hr,ite_false,Poly.qeval,eval_cons,eval_nil,mono_zero,mul_one,
        add_zero,Expr.inRing]
      rw [← map_intCast (algebraMap ℚ A) r.num, ← map_mul]
      congr 1
      conv_rhs => rw [← Rat.num_div_den r]
      ring
  | neg a ih =>
    obtain ⟨v,hv,hr⟩ := Option.bind_eq_some_iff.mp h
    cases Option.some.inj hr
    exact ⟨(ih hv).1,(qeval_neg x _).trans (congrArg Neg.neg (ih hv).2)⟩
  | add a b ia ib =>
    obtain ⟨v,hv,h⟩ := Option.bind_eq_some_iff.mp h
    obtain ⟨w,hw,hr⟩ := Option.bind_eq_some_iff.mp h
    cases Option.some.inj hr
    exact ⟨add_den (ia hv).1 (ib hw).1,by rw [qeval_add x (ia hv).1 (ib hw).1,(ia hv).2,(ib hw).2]; rfl⟩
  | mul a b ia ib =>
    obtain ⟨v,hv,h⟩ := Option.bind_eq_some_iff.mp h
    change (if v.num.isEmpty then some Poly.zero else _) = some p at h
    split at h
    · cases Option.some.inj h
      have hv' := (qeval_empty x (List.isEmpty_iff.mp (by assumption : v.num.isEmpty = true))).symm.trans (ia hv).2
      simp [Poly.zero,Expr.inRing,← hv']
    · obtain ⟨w,hw,hr⟩ := Option.bind_eq_some_iff.mp h
      simpa [(ia hv).2,(ib hw).2,Expr.inRing] using times_spec x hd (ia hv).1 (ib hw).1 hr
  | pow a n ih =>
    obtain ⟨v,hv,hr⟩ := Option.bind_eq_some_iff.mp h
    simpa [(ih hv).2,Expr.inRing] using power_spec x hd (ih hv).1 n hr

theorem zero_spec (e : Expr) (h : zero drop e) : e.inRing x = 0 := by
  unfold zero at h
  split at h
  · rename_i p hp
    exact (compile_spec x hd e hp).2.symm.trans (qeval_empty x (List.isEmpty_iff.mp h))
  · contradiction

end Truncate
end
end QS.ChartCalc
