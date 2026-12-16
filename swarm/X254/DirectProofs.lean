module

import Mathlib.Tactic.Ring
import QS.Proofs.QuarticRigidityQuintic
import QS.Proofs.QuarticRigidityDeepInput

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

theorem c_before (h : ConicInput d J a A w l₀) (hi : i < 5) (h₂ : 2 ≤ i) (hL : L ≠ 0)
    (ht : Rep (vars d A w) J 5 (Pressure.terminal d (before5 d) 5) t)
    (hj : finalCheck 64 64 j (↑(2160*L : ℕ)) 0 (4-i) i t = true)
    (hp : transfer p j q L = true) : Raw.Formula d J A w 2160 p (Pressure.C d 5 i) := by
  apply transfer_sound h hp hL
  intro l hl
  have hg := (env h).guards l hl
  have hv := finalCheck_sound ht hj (by omega) hl hg.1 hg.2
  rw [mono_zero] at hv
  have he := congrFun (before5_eq d (i := 4-i) (j := i) (by omega) h₂) l
  have hx : Pressure.C d 5 i l =
      Pressure.coeff (Pressure.terminal d (before5 d) 5) (4-i) i l :=
    mul_left_cancel₀ (by norm_num : ((5 : ℕ) + (1 : ℝ)) ≠ 0) he
  rw [hv, hx]
  unfold Pressure.coeff key
  push_cast
  ring
end
end QS.Quartic.Ellipse

namespace QS.Quartic.Tables

open QS.Cert PressureInput

noncomputable section

def clipped4 (I : Ins) (x : TTab) : TTab :=
  let t := mulO B (cstO 4 [(1,0)]) (hcO 4 (eulerO 4 I x))
  let y : TTab := ⟨x.N, x.L, subO x.T t⟩
  let a := mulR B I.k2i (hcO 4 (longO 4 I y))
  let z : TTab := ⟨addO x.N a, x.L, y.T⟩
  let det := jacOf 3 I z (xlP 3 I (clip 3 z))
  let b := mulR B I.k (intVO (Nat.factorial 4) (hcO 3 det))
  ⟨z.N, subO z.L b, z.T⟩

theorem clipped4_ok {d : PressureData} {J : Set ℝ} {x : ℕ → ℝ → ℝ} {I : Ins} {t : TTab}
    (hi : InsOk x J d 4 I) (hx : RepT x J B (Pressure.shape d 3) t) :
    RepT x J B (Pressure.beforeFree d 4 (Pressure.shape d 3)) (clipped4 I t) := by
  have he := rep_euler hi (hx.mono (by decide))
  unfold clipped4
  refine rep_beforeAB (n := 4) hx (rep_mul (rep_scalar_inv (by decide)) (rep_hc he le_rfl)) ?_ ?_
  · intro X hX
    exact rep_mulR hi.env.guards (hi.k2i B) (rep_hc (rep_long hi (hX.mono (by decide))) le_rfl)
  · intro X hX
    have hk := hi.mono (k := 3) (by decide) (by decide)
    have hd := rep_xlP hk (rep_clip (hX.mono (by decide)))
    have hy := hX.mono (m := 3+1) (by decide)
    exact rep_mulR hi.env.guards (hi.k B) (rep_intV (n := 63)
      (rep_hc (rep_sub (rep_detP (rep_Xu hy) (rep_Xv hy) hd) hk.density) le_rfl))

def bounded := clipped4 deepIns (shapeO 4 deepIns 3)

theorem bounded_row {d : PressureData} {J : Set ℝ} {k : ℝ} (h : FixedK d J k) :
    Rep (deep d) J 4 (Pressure.terminal d (Pressure.shape d 4) 4)
      (terminalO 4 deepIns (advT 4 deepIns 4 bounded) 4) := by
  have hi := deep_ok h
  have hx := rep_advT hi (clipped4_ok hi (rep_shape hi (by decide) 3 (by decide))) le_rfl (by decide) (by decide)
  exact rep_terminal hi (hx.mono (by decide)) le_rfl (by decide)

end

end QS.Quartic.Tables

#print axioms QS.Quartic.Tables.bounded_row
#print axioms QS.Quartic.Ellipse.five_ok
#print axioms QS.Quartic.Ellipse.q_direct
#print axioms QS.Quartic.Ellipse.c_direct
#print axioms QS.Quartic.Ellipse.c_before
