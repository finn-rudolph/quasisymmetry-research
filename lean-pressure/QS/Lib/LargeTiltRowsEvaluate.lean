module

public import QS.Lib.LargeTiltRowsCheck
import QS.Lib.CertSum
import Mathlib.Tactic.Ring

/-! Interpretation of the finite checks before restricting the
derivation to the chart ring. -/

@[expose] public section

namespace QS.LargeTilt.Rows

open Cert ActiveClock ActiveClock.Packed IndependentClock.Shell

noncomputable section

variable {F : Type} [Field F] {x y : ℕ → F} {n : ℕ} {p q : Packed} {a b : F}

theorem nil : Gives x (raw []) 0 := fun _ => eval_nil _

theorem lit (n : ℤ) : val x (const n) = n := num x n rfl

theorem at_var (i : ℕ) : val x (v i) = x i := var x i rfl

/-- Cancel the unit pairs, as in PressureInputTable.mono_cancelCode,
over the Laurent field. -/
private theorem cancel (y : ℕ → F) {i j : ℕ} (hij : i ≠ j) (hy : y i * y j = 1) (m : ℕ) :
    mono y (PressureInput.cancelCode i j m) = mono y m := by
  open PressureInput in
    have hc : cancelCode i j m = m - minD i j m * 256 ^ j - minD i j m * 256 ^ i := rfl
    rw [hc,minD_eq]
  set e := min (digit m i) (digit m j)
  obtain ⟨h1,h2⟩ := RowLiftAlt.mono_sub_units y (j := j) e m (min_le_right _ _)
  obtain ⟨h3,_⟩ := RowLiftAlt.mono_sub_units y (j := i) e (m-e*256^j)
    (by rw [h2 i hij]; exact min_le_left _ _)
  rw [h1,h3,mul_assoc,← mul_pow,hy,one_pow,mul_one]

private theorem contract_val (hk : y 0 * y 1 = 1) (hn : y 2 * y 3 = 1) (p : Packed) :
    val y (contract p) = val y p := by
  rw [val,contract,eval_sumAll,val]
  generalize p.terms = l
  induction l with
  | nil => simp
  | cons t ts ih =>
    rw [List.map_cons,sumEval_cons,ih]
    simp [PressureInput.redCode,cancel y (by decide) hn,cancel y (by decide) hk]

structure Match (n : ℕ) (x y : ℕ → F) : Prop extends Scale n x y where
  guard : 24*x 43*(x 5^2+x 12^2) = 1
  freq : y 2*y 3 = 1
  modes : ∀ i ∈ [19,20,21,22], y i = 0

namespace Match

variable (h : Match n x y)
include h

theorem ones (i : ℕ) (hi : i = 0 ∨ i = 1 ∨ i = 4 ∨ i = 43) : y i = 1 :=
  (h.id _ (by rcases hi with rfl|rfl|rfl|rfl <;> decide)).trans (if_pos hi)

theorem scaled_val (hp : Gives x p a) (d : ℕ) :
    Gives y (scaled n d p) (24^9*y 7^d*a) := by
  intro ho
  have hc : ∀ t ∈ clearSlots, Gives y t.2 (y t.1) := by
    simp only [clearSlots,List.mem_cons,List.mem_nil_iff,or_false]
    rintro _ (rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl) h₁
    all_goals first
    | exact (num y 1 h₁).trans (Int.cast_one.trans (h.ones _ (by decide)).symm)
    | exact (num y 0 h₁).trans (Int.cast_zero.trans (h.modes _ (by decide)).symm)
  obtain ⟨hr,hl⟩ := Bool.and_eq_true_iff.mp ho
  have hm : ∀ j ≤ 5, (lower p j).ok = true := fun j hj =>
    List.all_eq_true.mp hl j (List.mem_range.mpr (by omega))
  change val y ((rescale n d 4 (lower p 5)).substs clearSlots) = _
  rw [substs_val _ hc hr,h.toScale.rescale_val _ _ _ (substs_ok (cs := clearSlots) hr),
    lower_val h.guard _ 5 hm,hp (hm 0 (by decide))]
  ring

theorem compare_val {m : ℤ} {d : ℕ} (hp : Gives x p a) (hq : Gives y q b) :
    Gives y (Rows.compare n d m p q) (24^9*((m:F)*y 7^d*a+b)) := by
  intro ho
  rw [Rows.compare,contract_val (by rw [h.ones 0 (by decide),h.ones 1 (by decide),one_mul]) h.freq]
  rw [(((num y m).mul (h.scaled_val hp d)).add ((num y (24^9)).mul hq)) ho]
  push_cast
  ring

end Match
