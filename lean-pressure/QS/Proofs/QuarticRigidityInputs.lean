module

public import QS.Proofs.QuarticRigidityChart
public import QS.Lib.QuarticRigidityTerminal
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Particular sources on the conics. The two denominators in the
radial prefactor and the one in the terminal pivot account for n = aω.
The pair of reciprocal slots in the kernel's guard is ω, ω⁻¹. -/

@[expose] public section

namespace QS.Quartic.Ellipse

open QS.Cert Tables PressureInput PressureQuartic

noncomputable section

def data (a : ℕ) : QIns :=
  { profiles with
    P := { profiles.P with n := [(a, 256 ^ 2)], ni := atom 4 }
    c4 := [(2, 256 ^ 12 + 256 ^ 14), (-1, 256 ^ 17)] }

def prefactor (m a : ℕ) : OTab :=
  subO (cstO a (atom 3)) (mulO m (cstO (a ^ 2) [(1, 256 ^ 3 + 256 ^ 3 + 256 ^ 14)]) qO)

def radial (a : ℕ) : OTab :=
  addO (mulO 3 (prefactor 3 a) (angInv3O (f3O (data a).P)))
    (sumO (fun i => trans4O (data a) (1 + i)) 4)

def input (a n : ℕ) : Ins where
  rs := rates
  cs := consts
  k := cO (atom 0)
  ki := cO (atom 1)
  k2i := cstO 2 (atom 1)
  nk := [(1, 256 ^ 1 + 256 ^ 4)]
  τ := tau a
  σ := cO sig
  density := density4O n (data a)
  longitudinal := longitudinal4O n (data a)
  radial := radial a
  angular := angularO (n - 1) (data a).P
  speed := speedO n (data a).P

variable {d : PressureData} {J : Set ℝ} {A w l₀ : ℝ} {a n : ℕ}

theorem b_value (d : PressureData) (A w : ℝ) (i j : ℕ) (hj : j ≤ 5) (l : ℝ) :
    d.profiles.b i j = val (vars d A w) l ((data a).P.b i j) := by
  rw [data, profiles, val_atom]
  simp only [vars, value, ite_eq_right (show 20 + 6 * i + j ≠ 0 by omega),
    ite_eq_right (show 20 + 6 * i + j ≠ 1 by omega),
    ite_eq_right (show 20 + 6 * i + j ≠ 6 by omega),
    ite_eq_right (show ¬20 + 6 * i + j < 12 by omega),
    ite_eq_right (show ¬20 + 6 * i + j < 20 by omega)]
  rw [show (20 + 6 * i + j - 20) / 6 = i by omega,
    show (20 + 6 * i + j - 20) % 6 = j by omega]

theorem data_ok (h : ConicInput d J a A w l₀) : QInsOk (vars d A w) J d (data a) := by
  have h0 (j m : ℕ) (hj : j ≤ 3) (hs : TransportPairs.slot j m) (l : ℝ) (hl : l ∈ J) :
      d.modes.a j m l = val (vars d A w) l [] ∧ d.modes.b j m l = val (vars d A w) l [] := by
    simpa only [val, eval_nil] using h.particular j m (by omega) hs l hl
  refine ⟨⟨fun i j _ hi l _ => b_value d A w i j (by omega) l, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_,
    fun j h1 h2 l hl => (h0 j j (by omega) ⟨h1, le_rfl, rfl⟩ l hl).1,
    fun j h1 h2 l hl => (h0 j j (by omega) ⟨h1, le_rfl, rfl⟩ l hl).2⟩,
    fun i j he l _ => b_value d A w i j (by omega) l, ?_,
    fun l hl => (h0 3 1 le_rfl (by unfold TransportPairs.slot; decide) l hl).1,
    fun l hl => (h0 3 1 le_rfl (by unfold TransportPairs.slot; decide) l hl).2,
    fun l hl => (h0 3 3 le_rfl (by unfold TransportPairs.slot; decide) l hl).1,
    fun l hl => (h0 3 3 le_rfl (by unfold TransportPairs.slot; decide) l hl).2⟩
  all_goals intro l _
  · simp only [data, val, eval_cons, eval_nil, mono_unit, Int.cast_natCast, add_zero]
    exact h.conic.2.2.2.1
  all_goals try (simp only [data, profiles, val_atom]; rfl)
  simp only [data, val, eval_cons, eval_nil, mono_add_unit _ (256 ^ 12) 14 (by decide), mono_unit]
  change _ = ((↑(2 : ℤ)) * (d.profiles.I₂ * d.profiles.j₂) + (↑(-1 : ℤ) * d.profiles.pp2 + 0))
  push_cast
  ring

theorem rep_prefactor (h : ConicInput d J a A w l₀) (hm : n ≤ B) :
    Rep (vars d A w) J n
      (Pressure.scalar (d.profiles.n⁻¹) - Pressure.scalar (d.profiles.j₂ / d.profiles.n ^ 2) * Pressure.q)
      (prefactor n a) := by
  have hn := h.conic.2.2.2.1
  have hw := h.conic.2.2.1
  have ha : (a : ℝ) ≠ 0 := left_ne_zero_of_mul (hn ▸ h.regular.transverse)
  refine rep_sub (rep_axial fun l _ => ?_) (rep_mul (rep_axial fun l _ => ?_) (rep_q hm))
  · rw [val_atom, hn]
    change _ = w⁻¹
    field_simp
  · simp only [val, eval_cons, eval_nil, mono_add_unit _ (256 ^ 3 + 256 ^ 3) 14 (by decide),
      mono_add_unit _ (256 ^ 3) 3 (by decide), mono_unit, Int.cast_one, one_mul, add_zero]
    change _ = w⁻¹ * w⁻¹ * d.profiles.j₂
    rw [hn]
    push_cast
    field_simp

theorem rep_radial (h : ConicInput d J a A w l₀) :
    Rep (vars d A w) J 3 (Pressure.radial d) (radial a) := by
  have q := data_ok h
  exact rep_add (rep_through_low (rep_mul (rep_prefactor h (by decide)) (rep_angInv3 (rep_f3 q)))
    (by decide)) (rep_sum_Icc _ (trans4O (data a)) 1 3 fun _ _ => rep_trans4 q _ (by omega))

theorem input_ok (h : ConicInput d J a A w l₀) (h1 : 1 ≤ n) (hn : n ≤ 4) :
    InsOk (vars d A w) J d n (input a n) := by
  have hq := data_ok h
  refine ⟨h1, env h, ?_, rep_tau h, rep_sig h, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro m
    exact rep_axial fun l hl => by rw [val_atom, Nat.cast_one, one_mul]; rfl
  · intro m
    exact rep_axial fun l hl => by rw [val_atom, Nat.cast_one, one_mul]; rfl
  · intro m
    apply rep_axial
    intro l _
    rw [val_atom]
    change (↑(2 : ℕ) : ℝ) * (1 / (2 * d.k l)) = (d.k l)⁻¹
    push_cast
    rw [one_div, mul_inv]
    ring
  · intro l _
    simp only [input, val, eval_cons, eval_nil, add_zero, Int.cast_one, one_mul]
    rw [mono_add_unit _ _ 4 (by decide), mono_unit, mul_comm]
    rfl
  all_goals dsimp only [input]
  · exact rep_density4 hq hn
  · exact rep_longitudinal4 hq hn
  · exact (rep_radial h).mono (by omega)
  · exact rep_angular hq.P (by omega)
  · exact rep_speed hq.P (by unfold B; omega)

def pivot (a m : ℕ) (t : OTab) : OTab :=
  mulR B (cstO (a * m * (m - 1)) [(↑(m + 1 : ℕ), 256 ^ 1 + 256 ^ 3)]) (coeffO (m - 1 - 1) 1 t)

theorem rep_pivot (h : ConicInput d J a A w l₀) {m : ℕ} {Y : Pressure.Triple} {tt : OTab}
    (ht : Rep (vars d A w) J n (Pressure.terminal d Y m) tt)
    (hk : m - 1 - 1 + 1 ≤ n) (hm : 2 ≤ m) :
    Rep (vars d A w) J B (Pressure.axial (Pressure.free d m Y)) (pivot a m tt) := by
  rw [free_eq, Pressure.axial, map_mul]
  refine rep_mulR (env h).guards (rep_axial fun l hl => ?_) (rep_coeff ht hk)
  simp only [val, eval_cons, eval_nil, add_zero,
    mono_add_unit _ (256 ^ 1) 3 (by decide), mono_unit, Int.cast_natCast]
  have hn := h.conic.2.2.2.1
  have hw := h.conic.2.2.1
  have ha : (a : ℝ) ≠ 0 := left_ne_zero_of_mul (hn ▸ h.regular.transverse)
  have hl' : (d.k l) ≠ 0 := (h.regular.positive l hl).ne'
  have h1 : ((m - 1 : ℕ) : ℝ) ≠ 0 := by exact_mod_cast (show m - 1 ≠ 0 by omega)
  have h2 : (m : ℝ) ≠ 0 := by exact_mod_cast (show m ≠ 0 by omega)
  change _ = (↑(m + 1 : ℕ) : ℝ) * ((d.k l)⁻¹ * w⁻¹)
  rw [hn, Nat.cast_mul, Nat.cast_mul, Nat.cast_mul]
  field_simp

theorem rep_advance {m : ℕ} {X : Pressure.Triple} {t : TTab} {f : OTab}
    (hx : RepT (vars d A w) J B (Pressure.beforeFree d m X) t)
    (hf : Rep (vars d A w) J B (Pressure.axial (Pressure.free d m (Pressure.beforeFree d m X))) f) :
    RepT (vars d A w) J B (Pressure.advance d m X) (addFree t m f) :=
  ⟨hx.1, rep_add hx.2.1 (rep_mul hf (rep_pow rep_u m)), hx.2.2⟩

end

end QS.Quartic.Ellipse
