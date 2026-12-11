module

public import QS.Defs.TStarTerms
public import Mathlib.RingTheory.Derivation.Basic
public import Mathlib.Basic.Complex.Basic
public import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Tactic

/-! Homogenization of sparse chart equations. The first weight clears the scale of the
positions, the second clears the inverse of a position ratio. The homogenized equation
can be evaluated even where the first scale vanishes. -/

@[expose] public section
namespace QS.TStar.ChartWords

abbrev Word := List (Fin 24)
abbrev Row := List (ℚ × Word)

def words (T : TermTable) : Row :=
  T.chunks.flatMap fun L => L.map fun (a,m) => (T.scale * a, factors m)

def val {A : Type*} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (p : Row) : A :=
  (p.map fun (a,l) => algebraMap ℚ A a * (l.map x).prod).sum

theorem val_words {A : Type*} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (T : TermTable) :
    val x (words T) = T.eval x := by
  simp only [val, words, TermTable.eval, TermTable.numerator, List.map_flatMap, List.map_map,
    Function.comp_def, map_mul, map_intCast, mul_assoc]
  generalize T.chunks = chunks
  induction chunks with
  | nil => simp
  | cons l ls ih => simp [ih, List.sum_map_mul_left, mul_add]

def times (a : ℚ) (l : Word) (p : Row) : Row := p.map fun (b,k) => (a*b, l++k)

theorem val_times {A : Type*} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A)
    (a : ℚ) (l : Word) (p : Row) : val x (times a l p) = algebraMap ℚ A a * (l.map x).prod * val x p := by
  simp only [val, times, List.map_map, ← List.sum_map_mul_left]
  apply congrArg List.sum
  apply List.map_congr_left
  rintro ⟨b,k⟩ _
  simp
  ring

@[simp] theorem val_append {A : Type*} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (p q : Row) :
    val x (p++q) = val x p + val x q := by simp [val]

def dWord (ds : Fin 24 → Row) : Word → Row
  | [] => []
  | i::l => times 1 l (ds i) ++ times 1 [i] (dWord ds l)

def diff (ds : Fin 24 → Row) (p : Row) : Row :=
  p.flatMap fun (a,l) => times a [] (dWord ds l)

theorem val_diff {F : Type*} [Field F] [Algebra ℂ F] [CharZero F]
    (δ : Derivation ℂ F F) (x : Fin 24 → F) (ds : Fin 24 → Row)
    (h : ∀ i, val x (ds i) = δ (x i)) (p : Row) : val x (diff ds p) = δ (val x p) := by
  have hw (l : Word) : val x (dWord ds l) = δ (l.map x).prod := by
    induction l with
    | nil => simp [dWord, val]
    | cons i l ih => simp [dWord, val_times, ih, h, Derivation.leibniz, smul_eq_mul, add_comm]
  induction p with
  | nil => simp [val, diff]
  | cons hd p ih =>
    rcases hd with ⟨a,l⟩
    simp only [diff, List.flatMap_cons, val_append, val_times, List.map_nil, List.prod_nil, mul_one] at *
    rw [hw, ih]
    change _ = δ (algebraMap ℚ F a * (l.map x).prod + val x p)
    rw [map_add, Derivation.leibniz, smul_eq_mul, smul_eq_mul,
      IsScalarTower.algebraMap_apply ℚ ℂ F, Derivation.map_algebraMap, mul_zero, add_zero]

def weight (w : Fin 24 → ℤ) (l : Word) : ℤ := (l.map w).sum

def bounded (p : Row) (w : Fin 24 → ℤ) (h : ℤ) : Bool :=
  p.all fun t => decide (weight w t.2 ≤ h)

def scaled {A : Type*} [CommRing A] [Algebra ℚ A] (p : Row)
    (w v : Fin 24 → ℤ) (h j : ℤ) (s r : A) (x : Fin 24 → A) : A :=
  (p.map fun (a,l) => algebraMap ℚ A a * s ^ (h-weight w l).toNat *
    r ^ (j-weight v l).toNat * (l.map x).prod).sum

theorem map_scaled {A B : Type*} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (p : Row) (w v : Fin 24 → ℤ) (h j : ℤ) (s r : A) (x : Fin 24 → A) :
    f (scaled p w v h j s r x) = scaled p w v h j (f s) (f r) (f ∘ x) := by
  simp [scaled, map_list_sum, map_list_prod, List.map_map, Function.comp_def, RingHom.map_rat_algebraMap]

theorem scaled_eq {F : Type*} [Field F] [Algebra ℚ F] (p : Row)
    (w v : Fin 24 → ℤ) (h j : ℤ) (s r : F) (hs : s ≠ 0) (hr : r ≠ 0) (x : Fin 24 → F)
    (hw : bounded p w h) (hv : bounded p v j) :
    scaled p w v h j s r (fun i => s^w i * r^v i * x i) =
      s^h * r^j * val x p := by
  have hp (l : Word) : (l.map (fun i => s^w i * r^v i * x i)).prod =
      s^(weight w l) * r^(weight v l) * (l.map x).prod := by
    induction l with
    | nil => simp [weight]
    | cons i l ih =>
      simp only [List.map_cons, List.prod_cons, ih, weight, List.sum_cons, zpow_add₀ hs, zpow_add₀ hr]
      ring
  unfold scaled val
  rw [← List.sum_map_mul_left]
  apply congrArg List.sum
  apply List.map_congr_left
  rintro ⟨a,l⟩ hl
  have H := of_decide_eq_true (List.all_eq_true.mp hw _ hl)
  have J := of_decide_eq_true (List.all_eq_true.mp hv _ hl)
  change weight w l ≤ h at H
  change weight v l ≤ j at J
  dsimp only
  rw [hp, ← zpow_natCast, ← zpow_natCast, Int.toNat_of_nonneg (sub_nonneg.mpr H),
    Int.toNat_of_nonneg (sub_nonneg.mpr J)]
  calc
    _ = algebraMap ℚ F a * (s^(h-weight w l) * s^(weight w l)) *
        (r^(j-weight v l) * r^(weight v l)) * (l.map x).prod := by ring
    _ = _ := by rw [← zpow_add₀ hs, ← zpow_add₀ hr, sub_add_cancel, sub_add_cancel]; ring

def face (p : Row) (w : Fin 24 → ℤ) (h : ℤ) : Row :=
  p.filter fun t => weight w t.2 = h

theorem scaled_zero_one {A : Type*} [CommRing A] [Algebra ℚ A] (p : Row) (w v : Fin 24 → ℤ)
    (h j : ℤ) (x : Fin 24 → A) (hw : bounded p w h) :
    scaled p w v h j 0 1 x = val x (face p w h) := by
  induction p with
  | nil => simp [scaled, val, face]
  | cons hd p ih =>
    rcases hd with ⟨a,l⟩
    simp only [bounded, List.all_cons, Bool.and_eq_true, decide_eq_true_eq] at hw
    have hp := ih hw.2
    by_cases he : weight w l = h
    · simpa [scaled, face, val, he] using congrArg (algebraMap ℚ A a * (l.map x).prod + ·) hp
    · have hn : (h - weight w l).toNat ≠ 0 := by omega
      simpa [scaled, face, val, he, zero_pow hn] using hp

def degBound (p : Row) (d : Fin 24 → ℕ) (n : ℕ) : Bool :=
  p.all fun t => decide ((t.2.map d).sum ≤ n)

theorem scaled_natDegree {A : Type*} [CommRing A] [Algebra ℚ A] (p : Row)
    (w v : Fin 24 → ℤ) (h j : ℤ) (s r : A) (x : Fin 24 → Polynomial A) (d : Fin 24 → ℕ)
    (dx : ∀ i, (x i).natDegree ≤ d i) (n : ℕ) (hd : degBound p d n) :
    (scaled p w v h j (Polynomial.C s) (Polynomial.C r) x).natDegree ≤ n := by
  have prod (l : Word) : (l.map x).prod.natDegree ≤ (l.map d).sum := by
    induction l with
    | nil => simp
    | cons i l ih => simpa using Polynomial.natDegree_mul_le_of_le (dx i) ih
  induction p with
  | nil => change (0 : Polynomial A).natDegree ≤ n; rw [Polynomial.natDegree_zero]; exact Nat.zero_le n
  | cons t p ih =>
    rcases t with ⟨a,l⟩
    simp only [degBound,List.all_cons,Bool.and_eq_true,decide_eq_true_eq] at hd
    apply Polynomial.natDegree_add_le_of_degree_le _ (ih hd.2)
    change (algebraMap ℚ (Polynomial A) a * Polynomial.C s ^ _ * Polynomial.C r ^ _ *
      (l.map x).prod).natDegree ≤ n
    rw [← RingHom.map_rat_algebraMap (Polynomial.C : A →+* Polynomial A), ← map_pow, ← map_pow,
      ← map_mul, ← map_mul]
    exact (Polynomial.natDegree_C_mul_le _ _).trans ((prod l).trans hd.1)

end QS.TStar.ChartWords
