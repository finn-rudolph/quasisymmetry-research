module

public import QS.Lib.BigradedProgramSemantics
public import QS.Lib.ThreefoldFibreAxisTruncation
import Mathlib.Tactic.Ring

/-! Prune a term before expanding its field substitution whenever its
radial and nonpolar factors already force it past the requested jet. -/

@[expose] public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Cert RowProgram
noncomputable section

def axisWordOrder (s : Bool) (i : Fin 24) : ℕ :=
  if i=3 ∨ i=(if s then 5 else 4) then 1 else 0

def retainedTable (s : Bool) (m n : ℕ) (V : ℤ) (T : TermTable) : TermTable :=
  {T with chunks := T.chunks.map (fun chunk => chunk.filter (fun t =>
    let w := factors t.2
    m*(V-(w.map (rowLetterWeight 0)).sum).toNat+(w.map (axisWordOrder s)).sum < n))}

private theorem word_dvd {A : Type*} [CommRing A] (ε : A) (v : Fin 24 → A) (s : Bool)
    (hv : ∀ i, ε^(axisWordOrder s i) ∣ v i) (w : List (Fin 24)) :
    ε^(w.map (axisWordOrder s)).sum ∣ (w.map v).prod := by
  induction w with
  | nil => simp
  | cons j w ih =>
    simp only [List.map_cons,List.sum_cons,List.prod_cons,pow_add]
    exact mul_dvd_mul (hv j) ih

theorem retained_value {A : Type*} [CommRing A] [Algebra ℚ A] (ε h : A) (v : Fin 24 → A)
    (s : Bool) (m n : ℕ) (V S : ℤ) (T : TermTable) (hz : ε^n = 0) (hh : ε^m ∣ h)
    (hv : ∀ i, ε^(axisWordOrder s i) ∣ v i) :
    ringTable v 1 h V S (retainedTable s m n V T) = ringTable v 1 h V S T := by
  have H (t : ℤ × ℕ) (hn : n ≤ m*(V-(((factors t.2).map (rowLetterWeight 0)).sum)).toNat+
      ((factors t.2).map (axisWordOrder s)).sum) : termValue v 1 h V S t = 0 := by
    let w := factors t.2
    let d := (V-(w.map (rowLetterWeight 0)).sum).toNat
    obtain ⟨b,hb⟩ := hh
    obtain ⟨c,hc⟩ := word_dvd ε v s hv w
    change h^d*(1^_*((t.1:A)*(w.map v).prod))=0
    rw [hb,hc,mul_pow,one_pow,one_mul,← pow_mul]
    have H' := pow_eq_zero_of_le hn hz
    change ε^(m*d+(w.map (axisWordOrder s)).sum)=0 at H'
    rw [pow_add] at H'
    linear_combination b^d*(t.1:A)*c*H'
  have chunk (l : List (ℤ × ℕ)) :
      ((l.filter (fun t => decide (m*(V-(((factors t.2).map (rowLetterWeight 0)).sum)).toNat+
      ((factors t.2).map (axisWordOrder s)).sum < n))).map (termValue v 1 h V S)).sum =
        (l.map (termValue v 1 h V S)).sum := by
    induction l with
    | nil => rfl
    | cons t l ih =>
      rw [List.filter_cons]
      split
      next e => simp only [List.map_cons,List.sum_cons,ih]
      next e =>
        simp only [decide_eq_true_eq] at e
        rw [List.map_cons,List.sum_cons,H t (Nat.le_of_not_gt e),zero_add,ih]
  unfold ringTable retainedTable
  simp only [List.map_flatten,List.sum_flatten,List.map_map,Function.comp_def]
  congr 2
  exact List.map_congr_left fun l _ => chunk l

end
end QS.ThreefoldFibreProof
