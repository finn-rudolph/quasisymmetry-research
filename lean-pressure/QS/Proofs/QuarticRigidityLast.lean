module

public import QS.Proofs.QuarticRigidityDisplacement
import Mathlib.Tactic.Ring

/-! Recover the half-speed C₅₂ formula from its two endpoint checks. -/

@[expose] public section

namespace QS.Quartic.Ellipse

open QS.Cert Tables PressureInput

noncomputable section

variable {d : PressureData} {J : Set ℝ} {a i j : ℕ} {A w l₀ : ℝ}
  {x : ℕ → ℝ → ℝ} {u v : OTab}

theorem rep_row5 {X : Pressure.Triple} (he : i + j + 1 = 5)
    (hu : Rep x J B (Pressure.axial (Pressure.coeff (Pressure.Pu d X) i (j+1))) u)
    (hv : Rep x J B (Pressure.axial (Pressure.coeff (Pressure.Pv d X) (i+1) j)) v) :
    Rep x J B (Pressure.axial fun l => ((5 : ℕ) + (1 : ℝ)) *
      Pressure.coeff (Pressure.terminal d X 5) i j l) (curl i j u v) := by
  have e : (fun l => ((5 : ℕ) + (1 : ℝ)) * Pressure.coeff (Pressure.terminal d X 5) i j l) =
      (fun _ => ((i+1 : ℕ) : ℝ)) * Pressure.coeff (Pressure.Pv d X) (i+1) j -
      (fun _ => ((j+1 : ℕ) : ℝ)) * Pressure.coeff (Pressure.Pu d X) i (j+1) := by
    funext l
    simp only [Pi.sub_apply, Pi.mul_apply, Nat.cast_add, Nat.cast_one]
    exact curl_eq _ _ (by omega) l
  rw [e, Pressure.axial, map_sub, map_mul, map_mul]
  exact rep_sub (rep_mul (rep_num _) hv) (rep_mul (rep_num _) hu)

theorem c5 (h : ConicInput d J a A w l₀) {p r q : CPoly} {L : ℕ} (hL : L ≠ 0)
    (he : i+j+1 = 5) (hj : 2 ≤ j)
    (hu : Rep (vars d A w) J B (Pressure.axial (Pressure.coeff (Pressure.Pu d (before5 d)) i (j+1))) u)
    (hv : Rep (vars d A w) J B (Pressure.axial (Pressure.coeff (Pressure.Pv d (before5 d)) (i+1) j)) v)
    (hr : finalCheck 64 64 r (↑(2160*L : ℕ)) 0 0 0 (curl i j u v) = true)
    (hp : transfer p r q (6*L) = true) : Raw.Formula d J A w 2160 p (Pressure.C d 5 j) := by
  apply transfer_sound h hp (by omega)
  intro l hl
  have ht := rep_row5 he hu hv
  rw [← before5_eq d he hj] at ht
  have ha := axial_val ht hr hl (env h).guards
  rw [mono_zero] at ha
  have hi : i = 5-1-j := by omega
  subst i
  change _ = _ * (1 : ℝ) * (((5 : ℕ) + (1 : ℝ)) * Pressure.C d 5 j l) at ha
  rw [ha]
  push_cast
  ring

end

end QS.Quartic.Ellipse
