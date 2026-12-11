module

public import QS.Defs.TStarSystem
import Mathlib.Algebra.BigOperators.Ring.List
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Homogenization at a pole of the mean. Horizontal weights scale the positions and
the slope together. The second grading compactifies the free velocity. -/

@[expose] public section
namespace QS.TStar.FixedCurvature

def horizontal (i : Fin 24) : ℤ :=
  if i = 6 then 2 else if 1 ≤ i ∧ i ≤ 5 then 1 else if i = 8 ∨ i = 9 then -1 else 0

def velocity (i : Fin 24) : ℤ :=
  if i = 6 then 2 else if i = 4 ∨ i = 5 then 1 else 0

def wt (w : Fin 24 → ℤ) (m : ℕ) : ℤ := ((factors m).map w).sum

def bounded (T : TermTable) (n m : ℤ) : Bool :=
  T.chunks.flatten.all fun t => wt horizontal t.2 ≤ n && wt velocity t.2 ≤ m

def scaled {R : Type*} [CommRing R] (C : ℚ →+* R) (T : TermTable) (n m : ℤ)
    (h g : R) (y : Fin 24 → R) : R :=
  C T.scale * (T.chunks.flatten.map fun t => (t.1 : R) * ((factors t.2).map y).prod *
    h ^ (n - wt horizontal t.2).toNat * g ^ (m - wt velocity t.2).toNat).sum

theorem map_scaled {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S)
    (C : ℚ →+* R) (T : TermTable) (n m : ℤ) (h g : R) (y : Fin 24 → R) :
    f (scaled C T n m h g y) = scaled (f.comp C) T n m (f h) (f g) (f ∘ y) := by
  simp [scaled, map_list_sum, map_list_prod, List.map_map, Function.comp_def]

private theorem prod_scaled {F : Type*} [Field F] {h g : F} (hh : h ≠ 0) (hg : g ≠ 0)
    (v : Fin 24 → F) (l : List (Fin 24)) :
    (l.map (fun i => v i * h ^ horizontal i * g ^ velocity i)).prod =
      (l.map v).prod * h ^ (l.map horizontal).sum * g ^ (l.map velocity).sum := by
  induction l with
  | nil => simp
  | cons i l ih =>
    simp only [List.map_cons, List.prod_cons, List.sum_cons, ih, zpow_add₀ hh, zpow_add₀ hg]
    ring

theorem scaled_eq {F : Type*} [Field F] [Algebra ℚ F] {T : TermTable} {n m : ℤ}
    (hb : bounded T n m = true) {h g : F} (hh : h ≠ 0) (hg : g ≠ 0) {y v : Fin 24 → F}
    (hy : ∀ i, y i = v i * h ^ horizontal i * g ^ velocity i) :
    scaled (algebraMap ℚ F) T n m h g y = T.eval v * h ^ n * g ^ m := by
  have term (t : ℤ × ℕ) (ht : t ∈ T.chunks.flatten) :
      (t.1 : F) * ((factors t.2).map y).prod * h^(n-wt horizontal t.2).toNat *
        g^(m-wt velocity t.2).toNat =
      (t.1 * ((factors t.2).map v).prod * h^n * g^m : F) := by
    obtain ⟨h₁,h₂⟩ := Bool.and_eq_true_iff.mp (List.all_eq_true.mp hb t ht)
    rw [funext hy, prod_scaled hh hg, ← zpow_natCast, ← zpow_natCast,
      Int.toNat_of_nonneg (sub_nonneg.mpr (of_decide_eq_true h₁)),
      Int.toNat_of_nonneg (sub_nonneg.mpr (of_decide_eq_true h₂)), zpow_sub₀ hh, zpow_sub₀ hg]
    unfold wt
    field_simp
  rw [scaled, List.map_congr_left term, List.sum_map_mul_right, List.sum_map_mul_right]
  simp [TermTable.eval, TermTable.numerator, List.map_flatten, List.sum_flatten,
    List.map_map, Function.comp_def, mul_assoc]

theorem bounded_du : bounded Data.D_u 2 2 = true := by decide +kernel
theorem bounded_dv : bounded Data.D_v 2 2 = true := by decide +kernel
theorem bounded_xi : bounded Data.R0_Xi 6 4 = true := by decide +kernel
theorem bounded_w21 : bounded Data.R2_W21 7 5 = true := by decide +kernel

end QS.TStar.FixedCurvature
