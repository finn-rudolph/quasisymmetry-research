module

public import QS.Proofs.ChartNormalizedJets
public import QS.Data.ChartRowRelations
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Coordinates for the substitution certificate. The packed chart variables occupy slots
0 through 20. The next two slots are the frame scale and the imaginary unit. The remaining
slots stand for the old Bishop jet alphabet whose rows are being transported. -/

@[expose] public section

namespace QS.Cert.ChartRowCert

open ChartRows TStar

noncomputable section

def rawAt {F : Type} [Field F] (v : ℕ → F) (K I : F) (J : Bool → ℕ → F) : ℕ → F
  | 0 => I
  | 1 => K
  | 2 => (v 0 * K)⁻¹
  | 3 => K⁻¹
  | 4 => v 0 * K
  | 5 => v 3 * K
  | 6 => (v 3 / v 0 + v 7) / K
  | i+7 =>
    if i < 13 then v (i+8) else
      let l := i-13
      if l % 2 = 0 then (v 0 * v 1 * K^2) * J false (l/2)
      else (v 2 / (v 0 * K^2)) * J true (l/2)

def ambient {F : Type} [Field F] (v : ℕ → F) (K I : F) (J : Bool → ℕ → F) (j : ℕ) : F :=
  if j < 21 then v j else if j = 21 then K else if j = 22 then I else rawAt v K I J (j-23)

theorem raw_ambient {F : Type} [Field F] (v : ℕ → F) (K I : F) (J : Bool → ℕ → F) (i : ℕ) :
    ambient v K I J (23+i) = rawAt v K I J i := by
  simp [ambient, show ¬23+i < 21 by omega, show 23+i ≠ 21 by omega, show 23+i ≠ 22 by omega]

theorem eval_eq_of_bound {A : Type} [CommRing A] (x y : ℕ → A) (n : ℕ) (p : CPoly)
    (hx : ∀ i < n, x i = y i) (hp : p.all (fun t => t.2 < 256 ^ n) = true) : eval x p = eval y p := by
  apply congrArg List.sum
  apply List.map_congr_left
  intro t ht
  have h := of_decide_eq_true (List.all_eq_true.mp hp _ ht)
  rw [mono_eq_prod_of_lt x h,mono_eq_prod_of_lt y h]
  congr 1
  exact Finset.prod_congr rfl (fun i hi => by rw [hx i (Finset.mem_range.mp hi)])

theorem eval_ambient {F : Type} [Field F] (v : ℕ → F) (K I : F) (J : Bool → ℕ → F) (p : CPoly)
    (hp : p.all (fun t => t.2 < 256^21) = true) :
    eval (ambient v K I J) p = eval v p :=
  eval_eq_of_bound _ _ _ _ (fun i h => if_pos h) hp

theorem map_eval {A : Type} [CommRing A] {B : Type} [CommRing B] (φ : A →+* B) (v : ℕ → A) (p : CPoly) :
    φ (eval v p) = eval (fun j => φ (v j)) p := by
  have hm (m : ℕ) : φ (mono v m) = mono (fun j => φ (v j)) m := by simp [mono]
  simp [eval,map_list_sum,List.map_map,Function.comp_def,hm]

theorem map_mono {A : Type} [CommRing A] {B : Type} [CommRing B] (φ : A →+* B) (v : ℕ → A) (m : ℕ) :
    φ (mono v m) = mono (fun j => φ (v j)) m := by simp [mono]

/-- The kernel-checked jet numerator evaluated at an arbitrary complex point of the chart. -/
theorem packed_point (k : Constants ℂ) {F : Type} [Field F] [Algebra ℂ F] (φ : ChartRing →ₐ[ℂ] F)
    {p : CPoly} {d n : ℕ} {z : ChartRing} (hp : ChartJet.Packed k p d n z) :
    eval (fun j => φ (chartVal k j)) p =
      (d:F) * (mono (fun j => φ (chartVal k j)) ChartJet.B)^n * φ z := by
  have h := congrArg φ.toRingHom hp
  simpa only [map_eval, map_mul, map_natCast, map_pow, map_mono, AlgHom.toRingHom_eq_coe,
    RingHom.coe_coe] using h

theorem eval_shift_checked {A : Type} [CommRing A] (x : ℕ → A) (s : ℕ) (p : CPoly)
    (h : noCarry (orAll ([(1,s)] : CPoly)) (orAll p) = true) :
    eval x (shiftP 1 s p) = mono x s * eval x p := by
  rw [eval_shiftP x 1 s p (fun _ ht => noCarry_terms h (s := (1,s)) List.mem_cons_self ht)]
  simp

theorem eval_rel {A : Type} [CommRing A] (x : ℕ → A) (j a d : ℕ) (p : CPoly) (hb : digit a (23+j) < 255) :
    eval x (addP [(d, a+256^(23+j))] (negP p)) =
      d * mono x a * x (23+j) - eval x p := by
  rw [eval_addP,eval_negP,eval_cons,eval_nil,mono_add_unit x a (23+j) hb]
  push_cast
  ring

end
end QS.Cert.ChartRowCert
