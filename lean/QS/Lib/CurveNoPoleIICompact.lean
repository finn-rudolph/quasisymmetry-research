module

public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Defs.CertElim
import QS.Lib.CertChart
import Mathlib.Tactic

@[expose] public section
namespace QS.CurveNoPoleIIProof
open Cert
noncomputable section

def positionAt (slots : List ℕ) (i : ℕ) := slots[i]?.getD 0

def projectPoint (y : ℕ → ℂ) (slots : List ℕ) (i : ℕ) := y (positionAt slots i)

def monomialAt : List (ℕ × ℕ) → CPoly → Option CPoly
  | [], a => some a
  | (j,e)::ts, a => do monomialAt ts (← Branch.timesPower (Branch.coord j) e a)

theorem monomialAt_eval (x : ℕ → ℂ) {ts : List (ℕ × ℕ)} {a p : CPoly}
    (h : monomialAt ts a = some p) :
    eval x p = eval x a * (ts.map fun t => x t.1 ^ t.2).prod := by
  induction ts generalizing a with
  | nil => cases h; simp
  | cons t ts ih =>
    obtain ⟨b,hb,hp⟩ := Option.bind_eq_some_iff.mp h
    rw [ih hp,Branch.timesPower_eval hb,Branch.eval_coord,List.map_cons,List.prod_cons,mul_assoc]

def collectTerms {α : Type} (f : α → Option CPoly) (ts : List α) : Option CPoly := do
  return sumAll (← Branch.collect f ts)

theorem collectTerms_eval {α : Type} (x : ℕ → ℂ) (g : α → ℂ) {f : α → Option CPoly}
    (hf : ∀ a p, f a = some p → eval x p = g a) (ts : List α) {p : CPoly}
    (h : collectTerms f ts = some p) : eval x p = (ts.map g).sum := by
  obtain ⟨ps,hs,he⟩ := Option.bind_eq_some_iff.mp h
  cases Option.some.inj he
  clear h he
  rw [eval_sumAll]
  induction ts generalizing ps with
  | nil => cases hs; simp
  | cons a ts ih =>
    simp only [Branch.collect,Option.bind_eq_bind,Option.bind_eq_some_iff,Option.pure_def,
      Option.some.injEq] at hs
    obtain ⟨v,hv,vs,hvs,rfl⟩ := hs
    rw [sumEval_cons,hf a v hv,ih vs hvs,List.map_cons,List.sum_cons]

def convertTerm (slots : List ℕ) (t : ℤ × ℕ) : Option CPoly :=
  if t.2 < 256^slots.length then
    monomialAt (List.ofFn fun i : Fin slots.length => (positionAt slots i, digit t.2 i))
      [(t.1,0)]
  else none

def convertCoefficient (slots : List ℕ) := collectTerms (convertTerm slots)

theorem convertCoefficient_eval (x : ℕ → ℂ) (slots : List ℕ) {q p : CPoly}
    (hc : convertCoefficient slots q = some p) :
    eval x p = eval (projectPoint x slots) q := by
  apply collectTerms_eval x (fun t => (t.1 : ℂ) * mono (projectPoint x slots) t.2) _ _ hc
  intro t r hr
  unfold convertTerm at hr
  split at hr <;> rename_i h
  · rw [monomialAt_eval x hr,Branch.eval_intTerm,← List.ofFn_comp',Fin.prod_ofFn]
    change (t.1 : ℂ) * (∏ i : Fin slots.length, projectPoint x slots i ^ digit t.2 i) = _
    rw [Fin.prod_univ_eq_prod_range (fun i => (projectPoint x slots i)^digit t.2 i) slots.length,
      mono_eq_prod_of_lt _ h]
  · contradiction

def convertInput (slots : List ℕ) (j : ℕ) : List CPoly → Option CPoly
  | [] => some []
  | p::ps => do
    let a ← convertCoefficient slots p
    let b ← convertInput slots j ps
    return addP a (← Branch.checkedMul (Branch.coord j) b)

theorem convertInput_eval (x : ℕ → ℂ) (slots : List ℕ) (j : ℕ) {ps : List CPoly} {p : CPoly}
    (hc : convertInput slots j ps = some p) :
    eval x p = (upolyOver (projectPoint x slots) ps).eval (x j) := by
  induction ps generalizing p with
  | nil => cases hc; simp [upolyOver]
  | cons q ps ih =>
    simp only [convertInput,Option.bind_eq_bind,Option.bind_eq_some_iff,Option.pure_def,
      Option.some.injEq] at hc
    obtain ⟨a,ha,b,hb,c,hc,rfl⟩ := hc
    rw [eval_addP,convertCoefficient_eval _ _ ha,Branch.checkedMul_eval hc,Branch.eval_coord,ih hb]
    simp [upolyOver,Polynomial.eval_add,Polynomial.eval_mul]

def convertElim (slots : List ℕ) : Elim → Option CPoly :=
  collectTerms fun t => monomialAt
    (t.2.zipIdx.map fun z => (positionAt slots z.2, z.1)) [(t.1,0)]

theorem convertElim_eval (x : ℕ → ℂ) (slots : List ℕ) {es : Elim} {p : CPoly}
    (hc : convertElim slots es = some p) : eval x p = elimEval (projectPoint x slots) es := by
  apply collectTerms_eval x (fun t => (t.1 : ℂ) * emono (projectPoint x slots) t.2) _ _ hc
  intro t r hr
  rw [monomialAt_eval x hr,Branch.eval_intTerm]
  simp [emono,projectPoint,List.map_map,Function.comp_def]

end
end QS.CurveNoPoleIIProof
