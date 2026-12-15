module

public import QS.Proofs.QuarticRigidityTests
public import QS.Lib.QuarticRigidityTables
public import QS.Lib.QuarticRigidityCheck
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! Coefficient tables for X151. In the raw conic rows slot 5 is K = k²
and slot 6 is η = -k Dk / ω. Multiply by K¹⁰ and one positive integer
denominator. Each term has η-degree at most one. -/

@[expose] public section

namespace QS.Quartic

open QS.Cert

/-- Particular P5 input on either conic, without any condition on the shear. -/
structure ConicInput (d : PressureData) (J : Set ℝ) (a A ω l₀ : ℝ) : Prop where
  regular : d.RegularOn J
  connected : IsPreconnected J
  moves : d.MovesOn J
  particular : d.ParticularThrough J 4
  p5 : Pressure.P5 d J
  conic : d.HasConicOn J a A ω l₀

namespace Raw

noncomputable section

def base (d : PressureData) (A ω : ℝ) : ℕ → ℝ
  | 0 => A
  | 1 => ω
  | 2 => d.profiles.I₂
  | 3 => A⁻¹
  | 4 => ω⁻¹
  | 5 => 1
  | 6 => 1
  | 7 => d.profiles.I₆
  | 8 => d.profiles.pp4
  | i => Tables.value d.profiles i

def point (d : PressureData) (A ω l : ℝ) (i : ℕ) : ℝ :=
  if i = 5 then d.kSq l else if i = 6 then η d ω l else base d A ω i

def pick (p : CPoly) (e b : ℕ) : CPoly :=
  p.filter (fun t => digit t.2 5 == e && digit t.2 6 == b)

theorem pick_part (p : CPoly) (e b : ℕ) (v : ℕ → ℝ) :
    (Project.part p 5 6 b v).coeff e = eval v (pick p e b) := by
  induction p with
  | nil => simp [Project.part, pick]
  | cons t p ih =>
    unfold Project.part pick at ih ⊢
    simp only [List.map_cons, List.sum_cons, Polynomial.coeff_add, ih, List.filter_cons]
    by_cases hj : digit t.2 6 = b <;> by_cases hi : digit t.2 5 = e <;>
      simp only [hj, ite_true, ite_false, Polynomial.coeff_C_mul_X_pow] <;> simp [hj, hi]
    grind

def linear (p : CPoly) : Bool := p.all fun t => decide (digit t.2 6 ≤ 1)

/-- Literal unforced row identity. -/
def Formula (d : PressureData) (J : Set ℝ) (A ω : ℝ) (D : ℕ) (p : CPoly) (F : ℝ → ℝ) : Prop :=
  ∀ l ∈ J, eval (point d A ω l) p = (D : ℝ) * ((d.kSq l) ^ 10 * F l)

variable {d : PressureData} {J : Set ℝ} {a A ω l₀ : ℝ} {D : ℕ} {p : CPoly} {F : ℝ → ℝ}

def expand (h : Formula d J A ω D p F) (hp : linear p = true) (hn : D ≠ 0) : Expansion d J ω F where
  p := Polynomial.C ((D : ℝ)⁻¹) * Project.part p 5 6 0 (base d A ω)
  q := Polynomial.C ((D : ℝ)⁻¹) * Project.part p 5 6 1 (base d A ω)
  holds := by
    intro l hl
    have he := h l hl
    have hg : ∀ t ∈ p, digit t.2 6 ≤ 1 ∧
        ∀ u, digit t.2 u ≠ 0 → point d A ω l u = base d A ω u *
          (if u = 5 then d.kSq l else 1) * (if u = 6 then η d ω l else 1) := by
      intro t ht
      simp only [linear, List.all_eq_true, decide_eq_true_eq] at hp
      refine ⟨hp t ht, ?_⟩
      intro u _
      by_cases h5 : u = 5
      · subst u; simp [point, base]
      by_cases h6 : u = 6
      · subst u; simp [point, base]
      simp [point, h5, h6]
    rw [Project.project hg] at he
    simp only [Polynomial.eval_mul, Polynomial.eval_C]
    have hd : (D : ℝ) ≠ 0 := by exact_mod_cast hn
    field_simp
    linear_combination -he

theorem p_coeff (h : Formula d J A ω D p F) (hp : linear p = true) (hn : D ≠ 0) (e : ℕ) :
    (expand h hp hn).p.coeff e = (D : ℝ)⁻¹ * eval (base d A ω) (pick p e 0) := by
  rw [expand, Polynomial.coeff_C_mul, pick_part]

theorem q_coeff (h : Formula d J A ω D p F) (hp : linear p = true) (hn : D ≠ 0) (e : ℕ) :
    (expand h hp hn).q.coeff e = (D : ℝ)⁻¹ * eval (base d A ω) (pick p e 1) := by
  rw [expand, Polynomial.coeff_C_mul, pick_part]

theorem coeff_zero (hi : ConicInput d J a A ω l₀) (h : Formula d J A ω D p F)
    (hp : linear p = true) (hz : ∀ l ∈ J, F l = 0) (e b : ℕ) (hb : b ≤ 1) :
    eval (base d A ω) (pick p e b) = 0 := by
  have he : ∀ l ∈ J, (Project.part p 5 6 0 (base d A ω)).eval (d.kSq l) +
      η d ω l * (Project.part p 5 6 1 (base d A ω)).eval (d.kSq l) = 0 := by
    intro l hl
    have hv := h l hl
    rw [hz l hl, mul_zero, mul_zero] at hv
    refine Eq.trans ?_ hv
    symm
    apply Project.project
    intro t ht
    simp only [linear, List.all_eq_true, decide_eq_true_eq] at hp
    refine ⟨hp t ht, ?_⟩
    intro u _
    by_cases h5 : u = 5
    · subst u; simp [point, base]
    by_cases h6 : u = 6
    · subst u; simp [point, base]
    simp [point, h5, h6]
  obtain ⟨h0, h1⟩ := (orbit hi.regular hi.conic).independent
    (infinite_sq hi.regular hi.connected hi.moves) he
  rw [← pick_part]
  rcases (show b = 0 ∨ b = 1 by omega) with rfl | rfl
  · rw [h0, Polynomial.coeff_zero]
  · rw [h1, Polynomial.coeff_zero]

def code (e b : ℕ) := e * 256 ^ 5 + b * 256 ^ 6

/-- Remove the two marked variables after extracting their coefficient. -/
def bare (p : CPoly) (e b : ℕ) : CPoly :=
  (pick p e b).map fun t => (t.1, t.2 - code e b)

def clean (p : CPoly) (e b : ℕ) : Bool :=
  (pick p e b == shiftP 1 (code e b) (bare p e b)) &&
  (bare p e b).all (fun t => noCarry (code e b) t.2) &&
  noCarry (e * 256 ^ 5) (b * 256 ^ 6) && decide (e < 256 ∧ b < 256)

private theorem mono_ones {v : ℕ → ℝ} {i : ℕ} (hv : v i = 1) (j : ℕ) (hj : j < 256) :
    mono v (j * 256 ^ i) = 1 := by
  induction j with
  | zero => simp [mono_zero]
  | succ j ih =>
    have h : digit (j * 256 ^ i) i < 255 := by
      unfold digit
      rw [Nat.mul_div_cancel _ (by positivity), Nat.mod_eq_of_lt (by omega)]
      omega
    rw [Nat.succ_mul, mono_add_unit _ _ _ h, ih (by omega), hv, one_mul]

theorem extract {e b : ℕ} (h : clean p e b = true) :
    eval (base d A ω) (pick p e b) = eval (base d A ω) (bare p e b) := by
  simp only [clean, Bool.and_eq_true, List.all_eq_true, beq_iff_eq, decide_eq_true_eq] at h
  obtain ⟨⟨⟨h1, h2⟩, h3⟩, he, hb⟩ := h
  rw [h1, eval_shiftP _ _ _ _ (fun t ht => noCarry_spec (h2 t ht)), code,
    mono_add _ _ _ (noCarry_spec h3),
    mono_ones (show base d A ω 5 = 1 from rfl) e he,
    mono_ones (show base d A ω 6 = 1 from rfl) b hb]
  simp

def inverseA : CPoly := [(-1, 0), (1, 256 ^ 0 + 256 ^ 3)]
def inverseW : CPoly := [(-1, 0), (1, 256 ^ 1 + 256 ^ 4)]
def unitK : CPoly := [(-1, 0), (1, 256 ^ 5)]
def unitEta : CPoly := [(-1, 0), (1, 256 ^ 6)]

theorem guards (h : ConicInput d J a A ω l₀) :
    eval (base d A ω) inverseA = 0 ∧ eval (base d A ω) inverseW = 0 ∧
    eval (base d A ω) unitK = 0 ∧ eval (base d A ω) unitEta = 0 := by
  have ha : A ≠ 0 := (zero_lt_one.trans h.conic.2.1).ne'
  have hw := h.conic.2.2.1
  simp only [inverseA, inverseW, unitK, unitEta, eval_cons, eval_nil, mono_zero,
    mono_add_unit _ (256 ^ 0) 3 (by decide), mono_add_unit _ (256 ^ 1) 4 (by decide),
    mono_unit, base, mul_inv_cancel₀ ha, mul_inv_cancel₀ hw]
  norm_num

theorem three {v w : ℕ → ℝ} (h0 : v 0 = w 0) (h1 : v 1 = w 1) (h2 : v 2 = w 2)
    (h : p.all (fun t => decide (t.2 < 256 ^ 3)) = true) : eval v p = eval w p := by
  induction p with
  | nil => rfl
  | cons t p ih =>
    simp only [List.all_cons, Bool.and_eq_true, decide_eq_true_eq] at h
    rw [eval_cons, eval_cons, ih h.2]
    have he : mono v t.2 = mono w t.2 := by
      refine Finset.prod_congr rfl fun i _ => ?_
      by_cases hi : 3 ≤ i
      · have hl : t.2 < 256 ^ i := h.1.trans_le (Nat.pow_le_pow_right (by decide) hi)
        rw [digit, Nat.div_eq_of_lt hl, Nat.zero_mod, pow_zero, pow_zero]
      rcases (show i = 0 ∨ i = 1 ∨ i = 2 by omega) with rfl | rfl | rfl <;> simp [h0, h1, h2]
    rw [he]

theorem consequence {v : ℕ → ℝ} {cs : List (CPoly × CPoly)} {c : ℤ}
    (hc : c ≠ 0) (h : checkSum (([(c, 0)], p) :: cs) = true)
    (he : ∀ u ∈ cs, eval v u.2 = 0) : eval v p = 0 := by
  have hs : (cs.map (fun u => eval v u.1 * eval v u.2)).sum = 0 := by
    clear h
    induction cs with
    | nil => rfl
    | cons t cs ih =>
      rw [List.map_cons, List.sum_cons, he t List.mem_cons_self, mul_zero, zero_add]
      exact ih fun u hu => he u (List.mem_cons_of_mem _ hu)
  have ht := checkSum_sound v _ h
  rw [List.map_cons, List.sum_cons, hs, add_zero] at ht
  apply (mul_eq_zero.mp ht).resolve_left
  simp [mono_zero, hc]

end

end Raw

end QS.Quartic
