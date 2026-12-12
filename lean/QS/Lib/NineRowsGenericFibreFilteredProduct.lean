module

public import QS.Lib.NineRowsGenericFibreJetMeaning
public import QS.Lib.ChartExpressions
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.Ring

/-! Truncated multiplication before expansion. The input coefficient
polynomials may have many parameter terms in their last local layer.
Only products that survive the local cutoff are shifted and collected. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading Cert Cert.Place Cert.BranchRank
noncomputable section

def cutPairs (deg : ℕ → ℕ) (n : ℕ) (p q : CPoly) : CPoly :=
  sumAll (p.map fun t => shiftP t.1 t.2 (q.filter fun s => decide (deg t.2+deg s.2 ≤ n)))

private theorem cutPairs_value {A : Type} [CommRing A] (x : ℕ → A) (deg : ℕ → ℕ) (n : ℕ)
    (hz : ∀ a b, n < deg a+deg b → mono x a*mono x b = 0) (p q : CPoly)
    (hc : noCarry (orAll p) (orAll q) = true) : Cert.eval x (cutPairs deg n p q) = Cert.eval x p * Cert.eval x q := by
  have tail (t : ℤ × ℕ) (l : CPoly) : (t.1 : A)*mono x t.2*Cert.eval x (l.filter fun s => decide (deg t.2+deg s.2 ≤ n)) =
      (t.1 : A)*mono x t.2*Cert.eval x l := by
    induction l with
    | nil => rfl
    | cons s l ih =>
      rw [List.filter_cons]; split
      · rw [eval_cons,eval_cons,mul_add,mul_add,ih]
      next h =>
        rw [eval_cons,mul_add,ih]
        have he := hz t.2 s.2 (by simp only [decide_eq_true_eq] at h; omega)
        rw [mul_mul_mul_comm,he,mul_zero,zero_add]
  rw [cutPairs,eval_sumAll]
  have H (l : CPoly) (hl : ∀ t ∈ l, t ∈ p) :
      sumEval x (l.map fun t => shiftP t.1 t.2 (q.filter fun s => decide (deg t.2+deg s.2 ≤ n))) =
        Cert.eval x l*Cert.eval x q := by
    induction l with
    | nil => simp
    | cons t l ih =>
      rw [List.map_cons,sumEval_cons,eval_cons,add_mul,ih (fun s hs => hl s (.tail _ hs)),
        eval_shiftP x _ _ _ (fun s hs => noCarry_terms hc (hl _ List.mem_cons_self) (List.mem_filter.mp hs).1),tail]
  exact H p (fun _ hh => hh)

def filteredOps (deg : ℕ → ℕ) (n : ℕ) : TableOps (Option Place.Poly) where
  rat := ordinaryOps.rat
  add := ordinaryOps.add
  mul p q := do
    let a ← p
    let b ← q
    if noCarry (orAll a.num) (orAll b.num) then some ⟨cutPairs deg n a.num b.num,a.den*b.den⟩ else none

def filteredRep {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (deg : ℕ → ℕ) (n : ℕ)
    (hz : ∀ a b, n < deg a+deg b → mono x a*mono x b = 0) : (filteredOps deg n).Represents A where
  rel := polyRep x
  rat := (ordinaryRep x).rat
  add := (ordinaryRep x).add
  mul {p q v w} hp hq := by
    intro r hr
    cases p with
    | none => contradiction
    | some p =>
      cases q with
      | none => contradiction
      | some q =>
        change (if noCarry (orAll p.num) (orAll q.num) then some _ else none) = some r at hr
        split at hr
        next hc =>
          cases Option.some.inj hr
          obtain ⟨hd,rfl⟩ := hp _ rfl
          obtain ⟨he,rfl⟩ := hq _ rfl
          refine ⟨Nat.mul_pos hd he,?_⟩
          simp [Poly.qeval,cutPairs_value x deg n hz _ _ hc,mul_comm,mul_left_comm,mul_assoc]
        next => contradiction

theorem mono_in_idealPower {A : Type} [CommRing A] (x : ℕ → A) (M : Ideal A) (hx : ∀ j < 3, x j ∈ M) (m : ℕ) :
    mono x m ∈ M^localDegree m := by
  have H : x 0 ^ digit m 0 * x 1 ^ digit m 1 * x 2 ^ digit m 2 ∈ M ^ localDegree m := by
    rw [localDegree,pow_add,pow_add]
    exact Ideal.mul_mem_mul (Ideal.mul_mem_mul (Ideal.pow_mem_pow (hx 0 (by decide)) _) (Ideal.pow_mem_pow (hx 1 (by decide)) _))
      (Ideal.pow_mem_pow (hx 2 (by decide)) _)
  rw [mono_eq_prod x (Nat.le_add_left m 3),Finset.prod_range_add]
  apply Ideal.mul_mem_right
  simpa only [Finset.prod_range_succ,Finset.prod_range_zero,one_mul] using H

theorem local_cut {A : Type} [CommRing A] (x : ℕ → A) (M : Ideal A) (n : ℕ)
    (hx : ∀ j < 3, x j ∈ M) (hM : M^(n+1)=⊥) (a b : ℕ) (h : n < localDegree a+localDegree b) :
    mono x a*mono x b = 0 := by
  have H := Ideal.mul_mem_mul (mono_in_idealPower x M hx a) (mono_in_idealPower x M hx b)
  rw [← pow_add] at H
  have he := Ideal.pow_le_pow_right h H
  rwa [hM,Ideal.mem_bot] at he

theorem mono_append_code {A : Type} [CommMonoid A] (x : ℕ → A) (n m k : ℕ) (hm : m < 256^n) :
    mono x (m+256^n*k) = mono x m * mono (fun j => x (j+n)) k := by
  induction n generalizing x m with
  | zero => simp only [pow_zero] at hm; simp [show m=0 by omega,mono_zero]
  | succ n ih =>
    let L := 256^n*k
    have he : m+256^(n+1)*k = m+256*L := by dsimp [L]; rw [pow_succ]; ring
    rw [he,ChartCalc.Expr.mono_uncons x (m+256*L),ChartCalc.Expr.mono_uncons x m,
      Nat.add_mul_mod_self_left,Nat.add_mul_div_left _ _ (by decide : 0<256)]
    rw [ih (fun j => x (j+1)) (m/256) (by rw [Nat.div_lt_iff_lt_mul (by decide)]; simpa [pow_succ] using hm)]
    simp only [Nat.add_assoc,Nat.succ_eq_add_one,mul_assoc]

end
end QS.NineRowsGenericFibreProof
