module

public import QS.Proofs.CurveNoPoleISupport
public import QS.Lib.CertBranchEval
public import QS.Lib.PolynomialCutoff
public import QS.Proofs.CertBranchSound
import Mathlib.Tactic

/-! The three amplitudes of a first exponent form a kernel vector of the
indicial matrix. We keep one integer denominator per row of that matrix. -/

@[expose] public section
namespace QS.CurveNoPoleIProof.Indicial
open Cert Cert.Place
noncomputable section

structure Row where
  lead : Place.Poly
  grad : Fin 3 → CPoly
  den : ℕ

abbrev Rows := Fin 12 → Row

/-- Both the residue and the first variation of a row vanish. -/
def Realizes (rows : Rows) (x : ℕ → ℂ) (A : Fin 3 → ℂ) : Prop :=
  ∀ i, eval x (rows i).lead.num = 0 ∧
    eval x ((rows i).grad 0)*A 0 + eval x ((rows i).grad 1)*A 1 + eval x ((rows i).grad 2)*A 2 = 0

def minor (rows : Rows) (i j k : Fin 12) : Option CPoly := do
  let a := (rows i).grad
  let b := (rows j).grad
  let c := (rows k).grad
  let cross (m n : Fin 3) : Option CPoly := do
    let p ← Branch.checkedMul (b m) (c n)
    let q ← Branch.checkedMul (b n) (c m)
    return addP p (negP q)
  let p ← Branch.checkedMul (a 0) (← cross 1 2)
  let q ← Branch.checkedMul (a 1) (← cross 2 0)
  let r ← Branch.checkedMul (a 2) (← cross 0 1)
  return addP (addP p q) r

private theorem det_zero (a b c A : Fin 3 → ℂ) (hA : ∃ i, A i ≠ 0)
    (ha : a 0*A 0+a 1*A 1+a 2*A 2=0) (hb : b 0*A 0+b 1*A 1+b 2*A 2=0)
    (hc : c 0*A 0+c 1*A 1+c 2*A 2=0) :
    a 0*(b 1*c 2-b 2*c 1) + a 1*(b 2*c 0-b 0*c 2) + a 2*(b 0*c 1-b 1*c 0) = 0 := by
  obtain ⟨i,hi⟩ := hA
  apply (mul_eq_zero.mp (show _ * A i = 0 from ?_)).resolve_right hi
  fin_cases i
  · change _ * A 0 = 0
    linear_combination (b 1*c 2-b 2*c 1)*ha + (a 2*c 1-a 1*c 2)*hb + (a 1*b 2-a 2*b 1)*hc
  · change _ * A 1 = 0
    linear_combination (b 2*c 0-b 0*c 2)*ha + (a 0*c 2-a 2*c 0)*hb + (a 2*b 0-a 0*b 2)*hc
  · change _ * A 2 = 0
    linear_combination (b 0*c 1-b 1*c 0)*ha + (a 1*c 0-a 0*c 1)*hb + (a 0*b 1-a 1*b 0)*hc

theorem minor_zero {rows : Rows} {x A} (h : Realizes rows x A) (hA : ∃ i, A i ≠ 0)
    (i j k : Fin 12) : eval x ((minor rows i j k).getD []) = 0 := by
  cases hs : minor rows i j k with
  | none => rfl
  | some f =>
    change eval x f = 0
    simp only [minor,Option.bind_eq_bind,Option.bind_eq_some_iff,Option.pure_def,Option.some.injEq] at hs
    obtain ⟨_,⟨_,hp1,_,hp2,rfl⟩,_,hp,_,⟨_,hq1,_,hq2,rfl⟩,_,hq,_,⟨_,hr1,_,hr2,rfl⟩,_,hr,rfl⟩ := hs
    simp only [eval_addP,Branch.checkedMul_eval hp x,Branch.checkedMul_eval hq x,Branch.checkedMul_eval hr x,
      eval_negP,Branch.checkedMul_eval hp1 x,Branch.checkedMul_eval hp2 x,Branch.checkedMul_eval hq1 x,
      Branch.checkedMul_eval hq2 x,Branch.checkedMul_eval hr1 x,Branch.checkedMul_eval hr2 x,← sub_eq_add_neg]
    exact det_zero (fun t => eval x ((rows i).grad t)) (fun t => eval x ((rows j).grad t)) (fun t => eval x ((rows k).grad t)) A hA (h i).2 (h j).2 (h k).2

inductive Equation
  | lead (r : Fin 12)
  | minor (i j k : Fin 12)
  deriving Inhabited

def Equation.poly (q : Equation) (rows : Rows) : CPoly := match q with
  | .lead i => (rows i).lead.num
  | .minor i j k => (Indicial.minor rows i j k).getD []

theorem Equation.zero {rows x A} (h : Realizes rows x A) (hA : ∃ i, A i ≠ 0) (q : Equation) :
    eval x (q.poly rows) = 0 := by
  cases q with
  | lead i => exact (h i).1
  | minor i j k => exact minor_zero h hA i j k

structure Combination where
  scale : ℕ
  terms : List (Equation × CPoly)

def Combination.check (c : Combination) (rows : Rows) (p : CPoly) : Bool :=
  Branch.checkCombination c.scale p (c.terms.map fun t => (t.2,t.1.poly rows))

theorem Combination.zero {c : Combination} {rows x A p} (h : Realizes rows x A)
    (hA : ∃ i, A i ≠ 0) (hc : c.check rows p = true) : eval x p = 0 := by
  obtain ⟨hs,he⟩ := Branch.combination_eval hc x
  have hz := fun t : Equation × CPoly => Equation.zero h hA t.1
  simp [List.map_map,Function.comp_def,hz] at he
  exact he.resolve_left hs.ne'

end
end QS.CurveNoPoleIProof.Indicial
