module

public import QS.Proofs.ConstantTiltExampleRoot
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring

/-! Interpretation of the finite check. A single set of profiles works
at every point of the real cone. No choice may depend on k or p. -/

@[expose] public section

namespace QS.ConstantTiltExample

open Cert QuarticExample ParticularAlg.Rows RowLift Scaled

noncomputable section

def g (n t : ℝ) : ℝ := t * (t^2 - 4*n^2) / (8*n)

def args (w : ℕ → ℝ) (k p : ℝ) (i : ℕ) : ℝ :=
  match i with
  | 3 => (w 1)⁻¹
  | 4 => (w 2)⁻¹
  | 5 => k
  | 6 => k⁻¹
  | 7 => p
  | _ => w i

def filled (w : ℕ → ℝ) (i : ℕ) : ℝ :=
  if 8 ≤ i ∧ i < 15 then value (args w 1 0) (chosen.slot i) else w i

variable {w z : ℕ → ℝ} {k p : ℝ}

private theorem units (hn : w 1 ≠ 0) (ht : w 2 ≠ 0) (hk : k ≠ 0) (p : ℝ) :
    Units (args w k p) :=
  ⟨mul_inv_cancel₀ hn, mul_inv_cancel₀ ht, mul_inv_cancel₀ hk⟩

private theorem fixed (w : ℕ → ℝ) (k p : ℝ) : ∀ i < 8,
    args w k p i = args (filled w) k p i := by
  intro i hi
  interval_cases i <;> rfl

private theorem profile_ok (h : profileCheck = true) (w : ℕ → ℝ) (k p : ℝ) (i : ℕ) :
    (chosen.slot i).Represents (args w k p) (args (filled w) k p i) := by
  by_cases hi : 8 ≤ i ∧ i < 15
  · have hh := List.all_eq_true.mp h (i-8) (List.mem_range.mpr (by omega))
    change valid (chosen.slot (8 + (i-8))) = true at hh
    rw [Nat.add_sub_of_le hi.1, valid, Bool.and_eq_true, bne_iff_ne] at hh
    have he : args (filled w) k p i = value (args w 1 0) (chosen.slot i) := by
      unfold args
      split <;> first | omega | exact ite_eq_left hi
    rw [he, Represents, low_eval (x := args w k p) (v := args w 1 0) hh.2
      (by intro j hj; interval_cases j <;> rfl)]
    exact value_ok hh.1
  · have he : args (filled w) k p i = args w k p i := by
      unfold args
      split <;> first | rfl | exact ite_eq_right hi
    rw [he]
    have hs : chosen.slot i = X i := by
      unfold Choice.slot
      split <;> first | omega | rfl
    rw [hs]
    exact X_ok _ _

theorem rat_ok (x : ℕ → ℝ) (a : ℤ) (b : ℕ) (hb : b ≠ 0) :
    (C a b).Represents x ((a : ℝ) / b) := by
  simp only [Represents, C, eval_cons, eval_nil, mono_zero, mul_one, add_zero]
  exact mul_div_cancel₀ _ (by exact_mod_cast hb)

private theorem relation_ok (hp : p^2 = g (w 1) (w 2) * k^2 - (w 2)^2) :
    relation.Represents (args w k p) ((args w k p) 7 ^ 2) := by
  let x := args w k p
  have hg := mul_ok (mul_ok (rat_ok x 1 8 (by decide)) (mul_ok (X_ok x 2) (X_ok x 3)))
    (add_ok (sq_ok (X_ok x 2)) (mul_ok (C_ok x (-4)) (sq_ok (X_ok x 1))))
  have he := add_ok (mul_ok hg (sq_ok (X_ok x 5))) (neg_ok (sq_ok (X_ok x 2)))
  change relation.Represents x (p ^ 2)
  rw [hp]
  convert he using 1 <;> try rfl
  simp [x, args, g, div_eq_mul_inv]
  ring

/-- All the specialized slots used in a row have their claimed values. -/
def Inputs (w : ℕ → ℝ) (k p : ℝ) (z : ℕ → ℝ) : Prop :=
  ∀ i, (jet i).Represents (args w k p) (z i)

private theorem row_ok (hc : profileCheck = true) (hn : w 1 ≠ 0) (ht : w 2 ≠ 0)
    (hk : k ≠ 0) (hp : p^2 = g (w 1) (w 2) * k^2 - (w 2)^2)
    (hi : Inputs (filled w) k p z) (r : CPoly) :
    (specialize chosen (cone r)).Represents (args w k p) (eval z r) := by
  have hu := units (w := filled w) hn ht hk p
  apply normalize_ok (units hn ht hk p)
  apply through_ok _ (subst_ok (fixed w k p) (profile_ok hc w k p) _)
  exact normalize_ok hu (pairs_ok (relation_ok (w := filled w) hp)
    (normalize_ok hu (subst_ok (fun _ hj => by omega) hi r)))

private theorem test_zero {r : Scaled} (hs : small 3 r.num = true) (he : eval w r.num = 0)
    (k p : ℝ) : r.Represents (args w k p) 0 := by
  rw [Represents, mul_zero, low_eval (v := w) hs (by intro i hi; interval_cases i <;> rfl), he]

private theorem column_zero (hu : Units (args w k p)) (hk : k ≠ 0)
    (hr : (specialize chosen column).Represents (args w k p) (eval z fullC))
    (ht : small 3 cTest.num = true) (he : eval w cTest.num = 0)
    (hd : cTest.den ≠ 0) : eval z fullC = 0 := by
  have h : cTest.Represents (args w k p) (eval z fullC * k^2) :=
    normalize_ok hu (mul_ok hr (sq_ok (X_ok _ 5)))
  rw [Represents, low_eval (v := w) ht (by intro i hi; interval_cases i <;> rfl), he] at h
  exact (mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (by exact_mod_cast hd))).resolve_right
    (pow_ne_zero _ hk)

private theorem adjusted_ok {x : ℕ → ℝ} {a : ℝ} (hu : Units x)
    (hc : (specialize chosen column).Represents x 0)
    (hq : (specialize chosen third).Represents x a) :
    adjusted.Represents x (x 1 ^ 3 * x 2 * a) := by
  have hm := value_ok (p := multiplier) (x := x) (by decide +kernel)
  have he := add_ok hq (neg_ok (mul_ok hm hc))
  rw [mul_zero, neg_zero, add_zero] at he
  exact normalize_ok hu (mul_ok (mul_ok (power_ok (X_ok _ 1) 3) (X_ok _ 2)) he)

/-- The three original row numerators vanish on the entire cone for
the same physical constants, including the shear correction. -/
theorem parameters (h : checked) :
    ∃ w : ℕ → ℝ, w 1 ≠ 0 ∧ w 2 ≠ 0 ∧ 0 < g (w 1) (w 2) ∧
      ∀ k p : ℝ, k ≠ 0 → p^2 = g (w 1) (w 2) * k^2 - (w 2)^2 →
      ∀ z, Inputs w k p z → eval z jet_Q2_0 = 0 ∧ eval z fullC = 0 ∧
        eval z (addP jet_Q3_0 qCorr) = 0 := by
  obtain ⟨hc, hb⟩ := h
  obtain ⟨w, hn, ht, htn, ec, eh, el⟩ := root hb
  have hg : 0 < g (w 1) (w 2) := by
    have hl := mul_pos (sub_pos.mpr htn) (show 0 < 2 * w 1 - w 2 by linarith)
    exact div_pos (mul_pos_of_neg_of_neg ht (by linarith)) (by linarith)
  refine ⟨filled w, hn.ne', ht.ne, hg, ?_⟩
  intro k p hk hp z hi
  simp only [complete, Bool.and_eq_true, bne_iff_ne] at hc
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨h2, h3⟩, hd⟩, _⟩, _⟩, sc⟩, sh⟩, sl⟩, hs⟩ := hc
  have hu := units hn.ne' ht.ne hk p
  have hr := row_ok hs hn.ne' ht.ne hk hp hi
  have hC := hr fullC
  have hz := column_zero hu hk hC sc ec hd
  refine ⟨vanish_ok h2 (hr _), hz, ?_⟩
  rw [hz] at hC
  have ha := adjusted_ok hu hC (hr (addP jet_Q3_0 qCorr))
  have he := add_ok (test_zero sl el k p) (mul_ok (test_zero sh eh k p)
    (power_ok (X_ok _ 5) 4))
  rw [zero_mul, add_zero] at he
  have hw := vanish_ok h3 (normalize_ok hu (add_ok ha (neg_ok he)))
  rw [neg_zero, add_zero] at hw
  exact (mul_eq_zero.mp hw).resolve_left (mul_ne_zero (pow_ne_zero _ hn.ne') ht.ne)

end
end QS.ConstantTiltExample
