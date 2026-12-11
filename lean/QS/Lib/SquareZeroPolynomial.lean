module

public import QS.Lib.PolynomialChartExpressions
public import QS.Lib.CertBranchSubstitution
public import QS.Lib.ChartExpressions
import Mathlib.Tactic.Ring

/-! Polynomial identities modulo products of two specified coordinates. The sparse
compiler checks every base-256 multiplication for carry before discarding a
monomial. Discarding a term requires two actual coordinate factors. -/
@[expose] public noncomputable section
namespace QS.SquareZeroPolynomial
open Cert IntegerPolynomialIdentity

def vanishes (ns : List ℕ) (m : ℕ) : Bool :=
  ns.any fun i => digit m i != 0 && ns.any fun j => digit (m-256^i) j != 0

def prune (ns : List ℕ) (p : CPoly) : CPoly := p.filter fun t => !(vanishes ns t.2)

variable {R : Type*} [CommRing R] (x : ℕ → R) (ns : List ℕ)
    (hz : ∀ i ∈ ns, ∀ j ∈ ns, x i * x j = 0)

include hz in
private theorem mono_vanish {m : ℕ} (h : vanishes ns m = true) : mono x m = 0 := by
  obtain ⟨i,hi,hs⟩ := List.any_eq_true.mp h
  rw [Bool.and_eq_true] at hs
  obtain ⟨hm,hs⟩ := hs
  obtain ⟨j,hj,hm'⟩ := List.any_eq_true.mp hs
  have h1 : digit m i ≠ 0 := by simpa using hm
  have h2 : digit (m-256^i) j ≠ 0 := by simpa using hm'
  rw [mono_sub_unit x h1,mono_sub_unit x h2,mul_assoc,hz j hj i hi,mul_zero]

include hz in
theorem eval_prune (p : CPoly) : eval x (prune ns p) = eval x p := by
  induction p with
  | nil => rfl
  | cons t ts ih =>
    cases ht : vanishes ns t.2
    · simp [prune,ht,eval_cons,← ih]
    · simp [prune,ht,eval_cons,← ih,mono_vanish x ns hz ht]

def compile {n : ℕ} (ns : List ℕ) : Expr n → Option CPoly
  | .lit c => some (if c == 0 then [] else [(c,0)])
  | .var i => some [(1,256^i.val)]
  | .add a b => do return addP (← compile ns a) (← compile ns b)
  | .mul a b => do
      let p ← compile ns a
      let q ← compile ns b
      if noCarry (orAll p) (orAll q) then some (prune ns (mulP p q)) else none

include hz in
theorem compile_spec {n : ℕ} (e : Expr n) {p : CPoly} (he : compile ns e = some p) :
    eval x p = e.eval (fun i => x i.val) := by
  induction e generalizing p with
  | lit c =>
    by_cases hc : c = 0 <;> simp [compile,hc] at he <;> subst p <;> simp [Expr.eval,hc,mono_zero]
  | var i =>
    cases Option.some.inj he
    simp [Expr.eval,mono_unit]
  | add a b ha hb =>
    obtain ⟨p,hp,q,hq,e⟩ := (by simpa only [compile,Option.bind_eq_bind,Option.bind_eq_some_iff,
      Option.pure_def,Option.some.injEq] using he : ∃ p, compile ns a = some p ∧
        ∃ q, compile ns b = some q ∧ addP p q = _)
    subst_vars; rw [eval_addP,ha hp,hb hq]; rfl
  | mul a b ha hb =>
    simp only [compile,Option.bind_eq_bind,Option.bind_eq_some_iff] at he
    obtain ⟨p,hp,q,hq,h⟩ := he
    split at h
    · rename_i hh
      cases h
      rw [eval_prune x ns hz,eval_mulP _ _ _ hh,ha hp,hb hq]; rfl
    · contradiction

def check {n : ℕ} (ns : List ℕ) (e : Expr n) : Bool :=
  match compile ns e with | some [] => true | _ => false

include hz in
theorem eq_of_check {n : ℕ} (a b : Expr n) (h : check ns (a.sub b) = true) :
    a.eval (fun i => x i.val) = b.eval (fun i => x i.val) := by
  have he : compile ns (a.sub b) = some [] := by
    unfold check at h; split at h <;> simp_all
  exact sub_eq_zero.mp ((Expr.eval_sub _ a b).symm.trans (compile_spec x ns hz _ he).symm)

def mon {n : ℕ} (v : ℕ → Expr n) : ℕ → ℕ → Expr n
  | 0, _ => .lit 1
  | d+1, m =>
    if m = 0 then .lit 1 else
      let t := mon (fun j => v (j+1)) d (m/256)
      if m%256 = 0 then t else .mul ((v 0).pow (m%256)) t

theorem mon_spec {n : ℕ} (v : ℕ → Expr n) (a : Fin n → R) (d m : ℕ) (h : m < 256^d) :
    (mon v d m).eval a = mono (fun j => (v j).eval a) m := by
  induction d generalizing v m with
  | zero =>
    have : m = 0 := by simpa using h
    simp [this,mon,Expr.eval,mono_zero]
  | succ d ih =>
    by_cases hm : m=0
    · simp [hm,mon,Expr.eval,mono_zero]
    have hd : m/256 < 256^d := (Nat.div_lt_iff_lt_mul (by decide)).mpr (by simpa [pow_succ] using h)
    rw [ChartCalc.Expr.mono_uncons]
    by_cases he : m%256=0 <;> simp [mon,hm,he,Expr.eval,Expr.eval_pow,ih _ _ hd]

def raw {n : ℕ} (v : ℕ → Expr n) (d : ℕ) : CPoly → Expr n
  | [] => .lit 0
  | (k,m)::t => .add (.mul (.lit k) (mon v d m)) (raw v d t)

theorem raw_spec {n : ℕ} (v : ℕ → Expr n) (a : Fin n → R) (d : ℕ) (p : CPoly)
    (hp : ∀ t ∈ p, t.2 < 256^d) :
    (raw v d p).eval a = eval (fun j => (v j).eval a) p := by
  induction p with
  | nil => simp [raw,Expr.eval]
  | cons t ts ih =>
    simp [raw,Expr.eval,mon_spec _ _ _ _ (hp t List.mem_cons_self),
      ih (fun u hu => hp u (.tail _ hu)),eval_cons]

/-- The chain rule with a different target alphabet, for adjoining the highest jets. -/
def tangent {n m : ℕ} (v w : Fin n → Expr m) : Expr n → Expr m
  | .lit _ => .lit 0
  | .var i => w i
  | .add a b => .add (tangent v w a) (tangent v w b)
  | .mul a b => .add (.mul (a.subst v) (tangent v w b)) (.mul (b.subst v) (tangent v w a))

theorem tangent_spec {n m : ℕ} (v w : Fin n → Expr m) (D : Derivation ℤ R R)
    (a : Fin m → R) (hw : ∀ i, D ((v i).eval a) = (w i).eval a) (f : Expr n) :
    (tangent v w f).eval a = D (f.eval (fun i => (v i).eval a)) := by
  induction f <;> simp_all [tangent,Expr.eval,D.leibniz,smul_eq_mul,Expr.eval_subst]

end QS.SquareZeroPolynomial
