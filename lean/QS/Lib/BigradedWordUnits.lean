module

public import QS.Lib.BigradedRowProgram
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

public section
namespace QS.TStar.Grading.RowProgram
open MvPolynomial

/-- Factors of each original frozen word stay within both nominal degrees. -/
@[expose] def chunkFits (V S : ℤ) (l : List (ℤ × ℕ)) : Bool :=
  l.all fun t => ((factors t.2).map (rowLetterWeight 0)).sum ≤ V &&
    ((factors t.2).map (rowLetterWeight 1)).sum ≤ S
@[expose] def fits (T : TermTable) (V S : ℤ) : Bool :=
  T.chunks.all (chunkFits V S)

theorem fits_field (j : Fin 7) : fits (fieldTable (fieldCoord j))
    (rowLetterWeight 0 (j.castLE (by decide))+1) (rowLetterWeight 1 (j.castLE (by decide))+1) := by
  revert j; decide +kernel

-- Split the four frozen seed word bounds by source chunks.
set_option maxHeartbeats 2400000 in
theorem fits_lower (j : Fin 4) : fits (rowTable j) (seedBound 0 (j.castLE (by decide))) (seedBound 1 (j.castLE (by decide))) := by
  fin_cases j
  · change fits Data.R0_Xi 4 8 = true
    simp only [fits,Data.R0_Xi,List.all_cons,List.all_nil,Bool.and_eq_true,and_true]
    repeat' apply And.intro
    all_goals as_aux_lemma => decide +kernel
  · change fits Data.R1_W12 5 8 = true
    simp only [fits,Data.R1_W12,List.all_cons,List.all_nil,Bool.and_eq_true,and_true]
    repeat' apply And.intro
    all_goals as_aux_lemma => decide +kernel
  · change fits Data.R2_W21 5 7 = true
    simp only [fits,Data.R2_W21,List.all_cons,List.all_nil,Bool.and_eq_true,and_true]
    repeat' apply And.intro
    all_goals as_aux_lemma => decide +kernel
  · change fits Data.R3_H04 6 11 = true
    simp only [fits,Data.R3_H04,List.all_cons,List.all_nil,Bool.and_eq_true,and_true]
    repeat' apply And.intro
    all_goals as_aux_lemma => decide +kernel

theorem fits_upper (b : Fin 4) (j : Fin 6) : fits (UpperSeed.coefficients b j)
    (seedBound 0 (Fin.natAdd 4 b)-basisBound 0 j) (seedBound 1 (Fin.natAdd 4 b)-basisBound 1 j) := by
  revert b j; decide +kernel

@[expose] def scaleFactor {A : Type*} [CommRing A] (z h : Aˣ) (V S : ℤ) : A := ↑(h^V*z^S)

theorem factor_add {A : Type*} [CommRing A] (z h : Aˣ) (a b c d : ℤ) :
    scaleFactor z h (a+c) (b+d) = scaleFactor z h a b * scaleFactor z h c d := by
  unfold scaleFactor
  simp only [zpow_add,Units.val_mul]; ring

@[expose] def unscale {A : Type*} [CommRing A] (z h : Aˣ) (x : Fin 24 → A) (i : Fin 24) : A :=
  scaleFactor z h (-(rowLetterWeight 0 i)) (-(rowLetterWeight 1 i)) * x i

private theorem unscale_product {A : Type*} [CommRing A] (z h : Aˣ) (x : Fin 24 → A) (l : List (Fin 24)) :
    (l.map (unscale z h x)).prod =
      scaleFactor z h (-(l.map (rowLetterWeight 0)).sum) (-(l.map (rowLetterWeight 1)).sum) * (l.map x).prod := by
  induction l with
  | nil => simp [scaleFactor]
  | cons i l ih =>
    simp only [List.map_cons,List.prod_cons,List.sum_cons,ih,neg_add_rev,factor_add,unscale]
    ring

private theorem rep_power {A E : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    {b : E} {a : A} (hr : r.rel b a) (n : ℕ) : r.rel (o.product (List.replicate n b)) (a^n) := by
  induction n with
  | zero => simpa only [List.replicate_zero,TableOps.product,List.foldr_nil,pow_zero,map_one] using r.rat 1
  | succ n ih =>
    rw [List.replicate_succ,pow_succ']
    exact r.mul hr ih

theorem tableValue_units {A E : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    {x : Fin 24 → A} {v : Fin 24 → E} (hx : ∀ i, r.rel (v i) (x i))
    (z h : Aˣ) {Z H : E} (hz : r.rel Z ↑z) (hh : r.rel H ↑h)
    (T : TermTable) (V S : ℤ) (hf : fits T V S) :
    r.rel (tableValue o v Z H V S T) (scaleFactor z h V S * T.eval (unscale z h x)) := by
  let a (t : ℤ × ℕ) := ((t.1 : A) * ((factors t.2).map (unscale z h x)).prod)
  have hs : scaleFactor z h V S * T.eval (unscale z h x) =
      (algebraMap ℚ A T.scale) * (T.chunks.flatten.map (fun t => scaleFactor z h V S * a t)).sum := by
    rw [List.sum_map_mul_left]
    simp [a,TermTable.eval,TermTable.numerator,List.map_flatten,List.sum_flatten,Function.comp_def]
    ring
  rw [hs]
  apply r.mul (r.rat _)
  apply r.sum
  intro t ht
  obtain ⟨l,hl,ht⟩ := List.mem_flatten.mp ht
  have Ht := List.all_eq_true.mp (List.all_eq_true.mp hf l hl) t ht
  simp only [Bool.and_eq_true,decide_eq_true_eq] at Ht
  let w := factors t.2
  let vs := (w.map (rowLetterWeight 0)).sum
  let ss := (w.map (rowLetterWeight 1)).sum
  have hu : (h:A)^(V-vs).toNat * (z:A)^(S-ss).toNat = scaleFactor z h (V-vs) (S-ss) := by
    have hv' : ((V-vs).toNat : ℤ) = V-vs := Int.toNat_of_nonneg (sub_nonneg.mpr Ht.1)
    have hs' : ((S-ss).toNat : ℤ) = S-ss := Int.toNat_of_nonneg (sub_nonneg.mpr Ht.2)
    simp only [scaleFactor,Units.val_mul,← Units.val_pow_eq_pow_val,← zpow_natCast,hv',hs']
  have ha : scaleFactor z h V S * a t =
      (h:A)^(V-vs).toNat * ((z:A)^(S-ss).toNat * (algebraMap ℚ A t.1 * (w.map x).prod)) := by
    dsimp only [a]
    rw [unscale_product]
    change _ * (_ * (scaleFactor z h (-vs) (-ss) * _)) = _
    rw [← mul_assoc ((h:A)^_) ((z:A)^_) _,hu,sub_eq_add_neg,sub_eq_add_neg,factor_add]
    simp only [map_intCast]
    ring
  rw [ha]
  exact r.mul (rep_power r hh _) (r.mul (rep_power r hz _) (r.mul (r.rat _) (r.product _ _ _ (fun j _ => hx j))))

end QS.TStar.Grading.RowProgram
