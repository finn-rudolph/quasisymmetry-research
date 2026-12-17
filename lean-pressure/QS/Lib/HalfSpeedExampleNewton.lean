module

public import QS.Lib.HalfSpeedExampleContraction
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

/-! Given three integer polynomials on the unit cube, compute one Newton
map with the Jacobian frozen at the center. Cramer's rule lets us keep
all arithmetic integral up to the application of the contraction lemma. -/

@[expose] public section

namespace QS.HalfSpeedExample.Newton

open Cert Metric

noncomputable section

/-- Linear coefficient at the origin. -/
def entry (p : CPoly) (i : ℕ) :=
  ((p.find? (fun t => t.2 == 256 ^ i)).getD (0,0)).1

def minor (p q : CPoly) (j k : ℕ) := entry p j * entry q k - entry p k * entry q j

def det (p q r : CPoly) :=
  entry p 0 * minor q r 1 2 + entry q 0 * minor r p 1 2 + entry r 0 * minor p q 1 2

/-- Cyclically permute (i,j,k) to form each component of det(M) X - adj(M) P. -/
def step (p q r : CPoly) (i j k : ℕ) :=
  addP [(det p q r, 256 ^ i)] <| negP <|
    addP (shiftP (minor q r j k) 0 p) <|
      addP (shiftP (minor r p j k) 0 q) (shiftP (minor p q j k) 0 r)

def check (p q r : CPoly) : Bool :=
  let d := det p q r
  decide (0 < d) && small d (step p q r 0 1 2) &&
    small d (step p q r 1 2 0) && small d (step p q r 2 0 1)

variable {p q r : CPoly}

private theorem correct {x : Vec} {i j k : ℕ}
    (h : eval (point x) (step p q r i j k) = det p q r * point x i) :
    (minor q r j k : ℝ) * eval (point x) p +
    (minor r p j k : ℝ) * eval (point x) q +
    (minor p q j k : ℝ) * eval (point x) r = 0 := by
  have shift (c : ℤ) (t : CPoly) : eval (point x) (shiftP c 0 t) = c * eval (point x) t := by
    rw [eval_shiftP _ _ _ _ (fun t _ i => by simpa [digit_zero_left] using digit_lt t.2 i),
      mono_zero, mul_one]
  simp only [step, eval_addP, eval_negP, eval_cons, mono_unit, eval_nil, add_zero, shift] at h
  linear_combination -h

/-- Recover the residual of one equation from all three cofactors. -/
private theorem recover {u v w : ℝ} (hd : 0 < det p q r)
    (hu : (minor q r 1 2 : ℝ) * u + (minor r p 1 2 : ℝ) * v + (minor p q 1 2 : ℝ) * w = 0)
    (hv : (minor q r 2 0 : ℝ) * u + (minor r p 2 0 : ℝ) * v + (minor p q 2 0 : ℝ) * w = 0)
    (hw : (minor q r 0 1 : ℝ) * u + (minor r p 0 1 : ℝ) * v + (minor p q 0 1 : ℝ) * w = 0) :
    u = 0 ∧ v = 0 ∧ w = 0 := by
  have he : (det p q r : ℝ) ≠ 0 := by exact_mod_cast hd.ne'
  refine ⟨mul_left_cancel₀ he ?_, mul_left_cancel₀ he ?_, mul_left_cancel₀ he ?_⟩
  all_goals
    simp only [det, minor, Int.cast_add, Int.cast_sub, Int.cast_mul] at hu hv hw ⊢
  · linear_combination (entry p 0 : ℝ) * hu + (entry p 1 : ℝ) * hv + (entry p 2 : ℝ) * hw
  · linear_combination (entry q 0 : ℝ) * hu + (entry q 1 : ℝ) * hv + (entry q 2 : ℝ) * hw
  · linear_combination (entry r 0 : ℝ) * hu + (entry r 1 : ℝ) * hv + (entry r 2 : ℝ) * hw

theorem root (h : check p q r = true) :
    ∃ x ∈ closedBall (0 : Vec) 1, eval (point x) p = 0 ∧
      eval (point x) q = 0 ∧ eval (point x) r = 0 := by
  simp only [check, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨⟨hd, h0⟩, h1⟩, h2⟩ := h
  let f (i : Fin 3) := if i = 0 then step p q r 0 1 2
    else if i = 1 then step p q r 1 2 0 else step p q r 2 0 1
  have hs : ∀ i, small (det p q r) (f i) = true := by
    intro i
    fin_cases i
    · exact h0
    · exact h1
    · exact h2
  obtain ⟨x, hx, ex⟩ := fixed hd hs
  exact ⟨x, hx, recover hd (correct (i := 0) (ex 0)) (correct (i := 1) (ex 1))
    (correct (i := 2) (ex 2))⟩

end
end QS.HalfSpeedExample.Newton
