module

public import QS.Proofs.QuarticRigidityRecode
public import QS.Proofs.QuarticRigidityColumns
public import QS.Proofs.QuarticRigidityFifth
import Mathlib.Tactic.Ring

/-! Conic terminal rows. The prescribed free coefficient has denominator aω.
Iterate the actual pressure recurrence at each degree, then read the terminal
polynomial. The scale L is the same in the jet and basis-change checks. -/

@[expose] public section

namespace QS.Quartic.Ellipse

open QS.Cert PressureInput Tables

noncomputable section

def step (a m : ℕ) (I : Ins) (t : TTab) : TTab :=
  let y := bfO m I m t
  addFree y m (pivot a m (terminalO m I y m))

def two (a : ℕ) := step a 2 (input a 2) (leadingO (input a 2))
def three (a : ℕ) := step a 3 (input a 3) (two a)
def four (a : ℕ) := step a 4 (input a 4) (three a)
def five (a : ℕ) := step a 5 (fifth a) (four a)

variable {d : PressureData} {J : Set ℝ} {a : ℕ} {A w l₀ : ℝ} {m i : ℕ}

theorem step_ok (h : ConicInput d J a A w l₀) {I : Ins} {t : TTab} {X : Pressure.Triple}
    (hi : InsOk (vars d A w) J d m I) (hm : 2 ≤ m) (hn : m+2 ≤ B)
    (ht : RepT (vars d A w) J B X t) :
    RepT (vars d A w) J B (Pressure.advance d m X) (step a m I t) := by
  have hb := rep_bf hi ht le_rfl (by omega) hn
  have hp := rep_terminal hi (hb.mono (by omega)) le_rfl (by omega)
  exact rep_advance hb (rep_pivot h hp (by omega) hm)

theorem two_ok (h : ConicInput d J a A w l₀) :
    RepT (vars d A w) J B (Pressure.shape d 2) (two a) := by
  have hi := input_ok h (n := 2) (by decide) (by decide)
  exact step_ok h hi (by decide) (by decide) (rep_leading hi)

theorem three_ok (h : ConicInput d J a A w l₀) :
    RepT (vars d A w) J B (Pressure.shape d 3) (three a) :=
  step_ok h (input_ok h (n := 3) (by decide) (by decide)) (by decide) (by decide) (two_ok h)

theorem four_ok (h : ConicInput d J a A w l₀) :
    RepT (vars d A w) J B (Pressure.shape d 4) (four a) :=
  step_ok h (input_ok h (n := 4) (by decide) (by decide)) (by decide) (by decide) (three_ok h)

theorem five_ok (h : ConicInput d J a A w l₀) :
    RepT (vars d A w) J B (Pressure.shape d 5) (five a) :=
  step_ok h (fifth_ok h) (by decide) (by decide) (four_ok h)

variable {p q j : CPoly} {t : OTab} {L : ℕ}

theorem q_direct (h : ConicInput d J a A w l₀) (hm : 2 ≤ m) (hL : L ≠ 0)
    (ht : Rep (vars d A w) J m (Pressure.terminal d (Pressure.shape d m) m) t)
    (hj : finalCheck 64 64 j (↑(2160*L*a*(m-1) : ℕ)) (256^2) (m-1) 0 t = true)
    (hp : transfer p j q L = true) : Raw.Formula d J A w 2160 p (Pressure.Q d m) := by
  apply transfer_sound h hp hL
  intro l hl
  have hg := (env h).guards l hl
  have hv := finalCheck_sound ht hj (by omega) hl hg.1 hg.2
  rw [mono_unit] at hv
  change _ = _ * w * Pressure.C d m 0 l at hv
  rw [hv, Pressure.Q, h.conic.2.2.2.1]
  push_cast [Nat.cast_sub (show 1 ≤ m by omega)]
  ring

theorem c_direct (h : ConicInput d J a A w l₀) (hi : i < m) (hL : L ≠ 0)
    (ht : Rep (vars d A w) J m (Pressure.terminal d (Pressure.shape d m) m) t)
    (hj : finalCheck 64 64 j (↑(2160*L : ℕ)) 0 (m-1-i) i t = true)
    (hp : transfer p j q L = true) : Raw.Formula d J A w 2160 p (Pressure.C d m i) := by
  apply transfer_sound h hp hL
  intro l hl
  have hg := (env h).guards l hl
  have hv := finalCheck_sound ht hj (by omega) hl hg.1 hg.2
  rw [mono_zero] at hv
  change _ = _ * (1 : ℝ) * Pressure.C d m i l at hv
  rw [hv]
  push_cast
  ring

end

end QS.Quartic.Ellipse
