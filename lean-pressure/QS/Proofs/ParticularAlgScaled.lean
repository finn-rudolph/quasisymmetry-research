module

public import QS.Proofs.ParticularAlgFrame
public import QS.Lib.ParticularAlgTangent
import QS.Lib.CertSum
import Mathlib.Tactic.Ring

/-! Tracking first variations of the weighted leading row. The value
of every coefficient below order r must lie in K. The actual order-r
coefficient is specified modulo K. -/

@[expose] public section

namespace QS.ParticularAlg.Fast

open HahnSeries LaurentSeries Cert RowLift Weight TrivSqZeroExt

noncomputable section

variable {F : Type} [Field F] [Algebra ℂ F] {K : IntermediateField ℂ F}
  {d : PressureData} {s : ℝ} {w : Frame d s F} {m n : ℕ} {r : ℤ}
  {f g : Germ} {a b : DualNumber F}

def Scaled (w : Frame d s F) (K : IntermediateField ℂ F) (r : ℤ) (n : ℕ)
    (f : Germ) (a : DualNumber F) :=
  ∃ h : Built d s f, Tangent K r (mon F n * w.φ ⟨f,h⟩) a

namespace Scaled

theorem zero (hr : 0 < r) : Scaled w K r n 0 0 := by
  refine ⟨show (0:Germ) ∈ state d s from zero_mem _, ?_⟩
  change Tangent _ _ (mon F n * w.φ 0) _
  rw [map_zero, mul_zero]
  exact .zero hr

theorem scalar (hr : 0 < r) (c : ℂ) :
    Scaled w K r 0 (algebraMap ℂ Germ c) ⟨algebraMap ℂ F c,0⟩ := by
  refine ⟨.scalar c, ?_⟩
  change Tangent _ _ (mon F 0 * w.φ (algebraMap ℂ (state d s) c)) _
  rw [mon, single_zero_one, one_mul, w.φ.commutes]
  exact .scalar hr _

theorem int (hr : 0 < r) (c : ℤ) : Scaled w K r 0 (c:Germ) (c:DualNumber F) := by
  have h := scalar (K := K) (w := w) hr (c:ℂ)
  rw [map_intCast, map_intCast] at h
  simpa only [show (c : DualNumber F) = ⟨(c:F),0⟩ from
    TrivSqZeroExt.ext (fst_intCast _) (snd_intCast _)] using h

theorem one (hr : 0 < r) : Scaled w K r 0 1 1 := by simpa using int (K := K) (w := w) hr 1

theorem add (h : Scaled w K r n f a) (k : Scaled w K r n g b) :
    Scaled w K r n (f+g) (a+b) := by
  obtain ⟨hf,h⟩ := h
  obtain ⟨hg,k⟩ := k
  have t := h.add k
  rw [← mul_add, ← map_add] at t
  exact ⟨hf.add hg,t⟩

theorem neg (h : Scaled w K r n f a) : Scaled w K r n (-f) (-a) := by
  obtain ⟨hf,h⟩ := h
  have t := h.neg
  rw [← mul_neg, ← map_neg] at t
  exact ⟨neg_mem (show f ∈ state d s from hf),t⟩

theorem sub (h : Scaled w K r n f a) (k : Scaled w K r n g b) :
    Scaled w K r n (f-g) (a-b) := by
  rw [sub_eq_add_neg, sub_eq_add_neg]
  exact h.add k.neg

theorem mul (h : Scaled w K r n f a) (k : Scaled w K r m g b) :
    Scaled w K r (n+m) (f*g) (a*b) := by
  obtain ⟨hf,h⟩ := h
  obtain ⟨hg,k⟩ := k
  have t := h.mul k
  rw [mul_mul_mul_comm, ← map_mul, mon, mon, single_mul_single, one_mul, ← Nat.cast_add] at t
  exact ⟨hf.mul hg,t⟩

theorem pow (h : Scaled w K r n f a) (j : ℕ) :
    Scaled w K r (n*j) (f^j) (a^j) := by
  induction j with
  | zero =>
    rw [pow_zero, pow_zero, Nat.mul_zero]
    exact .one (Exists.choose_spec h).pos
  | succ j ih =>
    rw [pow_succ, pow_succ, Nat.mul_succ]
    exact ih.mul h

theorem raise (h : Scaled w K r n f a) (hm : n < m) : Scaled w K r m f 0 := by
  obtain ⟨hf,h⟩ := h
  have t := h.raise (j := (m:ℤ)-n) (by omega)
  rw [mon, ← mul_assoc, single_mul_single, one_mul, sub_add_cancel] at t
  exact ⟨hf,t⟩

theorem vanishes (h : Scaled w K r n f a) (he : f = 0) : a.snd ∈ K := by
  subst f
  obtain ⟨hf,h⟩ := h
  apply h.vanishes
  change mon F n * w.φ 0 = 0
  rw [map_zero, mul_zero]

variable {u : ℕ → ℕ} {y : ℕ → Germ} {z : ℕ → DualNumber F}

private theorem mono_scaled {j : ℕ} (hr : 0 < r) (hj : j < 256^39)
    (hs : ∀ i, Scaled w K r (u i) (y i) (z i)) :
    Scaled w K r (total u j 39) (mono y j) (mono z j) := by
  rw [mono_eq_prod_lt _ hj, mono_eq_prod_lt _ hj]
  suffices ∀ k, Scaled w K r (total u j k) (∏ i ∈ Finset.range k, y i ^ digit j i)
      (∏ i ∈ Finset.range k, z i ^ digit j i) from this 39
  intro k
  induction k with
  | zero =>
    simp only [Finset.range_zero, Finset.prod_empty]
    exact .one hr
  | succ k ih =>
    rw [Finset.prod_range_succ, Finset.prod_range_succ]
    exact ih.mul ((hs k).pow _)

theorem row {p : CPoly} (hr : 0 < r) (hp : fits u n p = true)
    (hs : ∀ i, Scaled w K r (u i) (y i) (z i)) :
    Scaled w K r n (Cert.eval y p) (Cert.eval z (top u n p)) := by
  induction p with
  | nil => simp only [show top u n [] = [] from rfl, eval_nil]; exact .zero hr
  | cons t p ih =>
    change (Nat.blt t.2 (Nat.pow 256 39) && Nat.ble (total u t.2 39) n && fits u n p) = true at hp
    simp only [Bool.and_eq_true, Nat.blt_eq, Nat.ble_eq] at hp
    have h₁ := mono_scaled hr hp.1.1 hs
    have h₂ := ih hp.2
    have h₃ := (int (w := w) (K := K) hr t.1).mul h₁
    rw [Nat.zero_add] at h₃
    rw [eval_cons, show top u n (t :: p) =
      (bif Nat.beq (total u t.2 39) n then t :: top u n p else top u n p) from rfl]
    rcases hp.1.2.lt_or_eq with h | h
    · have h0 : Nat.beq (total u t.2 39) n = false := by
        apply Bool.eq_false_iff.mpr
        exact fun hh => h.ne (Nat.eq_of_beq_eq_true hh)
      rw [h0, Bool.cond_false]
      simpa only [zero_add] using (h₃.raise h).add h₂
    · rw [h] at h₃ ⊢
      simp only [Nat.beq_refl, Bool.cond_true, eval_cons]
      exact h₃.add h₂

end Scaled

end

end QS.ParticularAlg.Fast
