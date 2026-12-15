module

public import QS.Proofs.QuarticRigidityRecode
public import QS.Proofs.QuarticRigidityColumns
import Mathlib.Tactic.Ring

/-! General soundness of the conic degree-two through degree-four
checkpoints. The last step returns the shape and W as well as all
three terminal rows, so that these tables can be used at degree five. -/

@[expose] public section

namespace QS.Quartic.Ellipse

open QS.Cert PressureInput Tables

noncomputable section

variable {d : PressureData} {J : Set ℝ} {a : ℕ} {A w l₀ : ℝ}

theorem second (h : ConicInput d J a A w l₀) {x : TTab}
    (hx : let I := input a 2
          let b := bfO 2 I 2 (leadingO I)
          eqvT (addFree b 2 (pivot a 2 (terminalO 2 I b 2))) x = true) :
    RepT (vars d A w) J B (Pressure.shape d 2) x := by
  have hi := input_ok h (n := 2) (by decide) (by decide)
  have hb := rep_bf hi (rep_leading hi) le_rfl (by decide) (by decide)
  have hf := rep_pivot h (rep_terminal hi (hb.mono (by decide)) le_rfl (by decide)) (by decide) (by decide)
  exact repT_eqv hi.env.guards (rep_advance hb hf) hx

structure Three (d : PressureData) (J : Set ℝ) (A w : ℝ) (x : TTab) (u v : OTab) : Prop where
  shape : RepT (vars d A w) J B (Pressure.shape d 3) x
  pu : Rep (vars d A w) J 3 (Pressure.Pu d (Pressure.shape d 3)) u
  pv : Rep (vars d A w) J 3 (Pressure.Pv d (Pressure.shape d 3)) v

theorem third (h : ConicInput d J a A w l₀) {t x : TTab} {u v tt ca cb : OTab}
    (ht : RepT (vars d A w) J B (Pressure.shape d 2) t)
    (he : eqvO (mulO B (cstO 3 [(1,0)]) (hcO 3 (eulerO 3 (input a 3) t))) tt = true)
    (ha : eqvO (mulR B (input a 3).k2i (hcO 3 (longO 3 (input a 3) ⟨t.N,t.L,subO t.T tt⟩))) ca = true)
    (hb : eqvO (mulR B (input a 3).k (intVO (Nat.factorial 3)
      (hcO 2 (jacO 2 (input a 3) ⟨addO t.N ca,t.L,subO t.T tt⟩)))) cb = true)
    (hx : let b : TTab := ⟨addO t.N ca,subO t.L cb,subO t.T tt⟩
          eqvT (addFree b 3 (pivot a 3 (terminalO 3 (input a 3) b 3))) x = true)
    (hu : eqvO (PuO 3 (input a 3) x) u = true)
    (hv : eqvO (PvO 3 (input a 3) x) v = true) :
    Three d J A w x u v := by
  have hi := input_ok h (n := 3) (by decide) (by decide)
  have hg := hi.env.guards
  have hf := rep_bf_split hi ht le_rfl (by decide) (by decide) he ha hb
  have hp := rep_pivot h (rep_terminal hi (hf.mono (by decide)) le_rfl (by decide)) (by decide) (by decide)
  have h3 : RepT (vars d A w) J B (Pressure.shape d 3) x :=
    repT_eqv hg (rep_advance hf hp) hx
  exact ⟨h3, rep_eqv hg (rep_Pu hi (h3.mono (by decide))) hu,
    rep_eqv hg (rep_Pv hi (h3.mono (by decide))) hv⟩

def tFour (u v : OTab) := mulO B (cstO 4 [(1,0)]) (hcO 4 (addO (shiftUO u) (shiftVO v)))

theorem fourth (h : ConicInput d J a A w l₀) {t : TTab} {u v ca cb : OTab}
    (ht : Three d J A w t u v)
    (ha : eqvO (mulO B (input a 4).k2i
      (hcO 4 (lonP 4 (input a 4) ⟨t.N,t.L,subO t.T (tFour u v)⟩))) ca = true)
    (hb : eqvO (mulO B (input a 4).k (intVO (Nat.factorial 4)
      (hcO 3 (jacP 3 (input a 4) ⟨addO t.N ca,t.L,subO t.T (tFour u v)⟩)))) cb = true) :
    RepT (vars d A w) J B (Pressure.beforeFree d 4 (Pressure.shape d 3))
      ⟨addO t.N ca, subO t.L cb, subO t.T (tFour u v)⟩ := by
  have hi := input_ok h (n := 4) (by decide) (by decide)
  have he : Rep (vars d A w) J (3+1) (Pressure.euler d (Pressure.shape d 3))
      (addO (shiftUO u) (shiftVO v)) := rep_add (rep_shiftU ht.pu) (rep_shiftV ht.pv)
  exact rep_beforeP hi ht.shape (by decide) (by decide)
    (rep_mul (rep_scalar_inv (by decide)) (rep_hc (n' := B) he le_rfl)) ha hb

structure Ready (d : PressureData) (J : Set ℝ) (A w : ℝ) (m : ℕ) (x y : TTab) : Prop where
  shape : RepT (vars d A w) J B (Pressure.shape d m) x
  W : RepT (vars d A w) J m (Pressure.W d (Pressure.shape d m)) y

theorem ready (h : ConicInput d J a A w l₀) {m : ℕ} {I : Ins} {X : Pressure.Triple}
    {t y : TTab} {u v f n b : OTab}
    (hi : InsOk (vars d A w) J d m I) (hm : 2 ≤ m) (hl : m+1 ≤ B)
    (hx : RepT (vars d A w) J B (Pressure.beforeFree d m X) t)
    (hN : eqvO (wP m I t).N y.N = true) (hL : eqvO (wP m I t).L y.L = true)
    (hT : eqvO (wP m I t).T y.T = true)
    (hu : eqvO (coeffO (m-1-1) 2 (puP m I y t)) u = true)
    (hv : eqvO (coeffO (m-1-1+1) 1 (pvP m I y t)) v = true)
    (hf : eqvO (mulO B (cstO (a*m*(m-1)) [(1,256^1+256^3)]) (curl (m-1-1) 1 u v)) f = true)
    (hn : eqvO (wP m I (addFree t m f)).N n = true)
    (hb : eqvO (wP m I (addFree t m f)).L b = true)
    (he : Pressure.advance d m X = Pressure.shape d m) :
    Ready d J A w m (addFree t m f) ⟨n,b,y.T⟩ := by
  have hg := hi.env.guards
  have hw := rep_wP hi (hx.mono (by omega))
  have hw' : RepT (vars d A w) J m (Pressure.W d (Pressure.beforeFree d m X)) y :=
    ⟨rep_eqv hg hw.1 hN, rep_eqv hg hw.2.1 hL, rep_eqv hg hw.2.2 hT⟩
  have hrow := rep_curl (i := m-1-1) (j := 1) hi (hx.mono hl) hw' (by omega) hu hv
  have hr := rep_advance hx (rep_free_column h hrow hf hm)
  rw [he] at hr
  have hy := rep_wP hi (hr.mono (by omega))
  exact ⟨hr, rep_eqv hg hy.1 hn, rep_eqv hg hy.2.1 hb,
    rep_eqv hg hy.2.2 (by rw [wt_eq]; exact hT)⟩

variable {p q j : CPoly} {m i : ℕ} {t : OTab}

theorem qsmall (h : ConicInput d J a A w l₀) (hm : 2 ≤ m)
    (ht : Rep (vars d A w) J m (Pressure.terminal d (Pressure.shape d m) m) t)
    (hj : finalCheck 64 64 j (↑(2160*a*(m-1) : ℕ)) (256^2) (m-1) 0 t = true)
    (hp : transfer p j q 1 = true) : Raw.Formula d J A w 2160 p (Pressure.Q d m) := by
  apply transfer_sound h hp (by decide)
  intro l hl
  have hg := (env h).guards l hl
  have hv := finalCheck_sound ht hj (by omega) hl hg.1 hg.2
  rw [mono_unit] at hv
  change _ = _ * w * Pressure.C d m 0 l at hv
  rw [hv, Pressure.Q, h.conic.2.2.2.1]
  push_cast [Nat.cast_sub (show 1 ≤ m by omega)]
  ring

theorem csmall (h : ConicInput d J a A w l₀) (hi : i < m)
    (ht : Rep (vars d A w) J m (Pressure.terminal d (Pressure.shape d m) m) t)
    (hj : finalCheck 64 64 j 2160 0 (m-1-i) i t = true)
    (hp : transfer p j q 1 = true) : Raw.Formula d J A w 2160 p (Pressure.C d m i) := by
  apply transfer_sound h hp (by decide)
  intro l hl
  have hg := (env h).guards l hl
  have hv := finalCheck_sound ht hj (by omega) hl hg.1 hg.2
  rw [mono_zero] at hv
  change _ = _ * (1 : ℝ) * Pressure.C d m i l at hv
  rw [hv]
  push_cast
  ring
theorem qlarge (h : ConicInput d J a A w l₀) (hm : 2 ≤ m)
    (ht : Rep (vars d A w) J B (Pressure.axial fun l => ((m : ℝ)+1) *
      Pressure.coeff (Pressure.terminal d (Pressure.shape d m) m) (m-1) 0 l) t)
    (hj : finalCheck 64 64 j (↑(2160*a*(m-1) : ℕ)) (256^2) 0 0 t = true)
    (hp : transfer p j q (m+1) = true) : Raw.Formula d J A w 2160 p (Pressure.Q d m) := by
  apply transfer_sound h hp (by omega)
  intro l hl
  have hv := axial_val ht hj hl (env h).guards
  rw [mono_unit] at hv
  change _ = _ * w * (((m : ℝ)+1) * Pressure.C d m 0 l) at hv
  rw [hv, Pressure.Q, h.conic.2.2.2.1]
  push_cast [Nat.cast_sub (show 1 ≤ m by omega)]
  ring

theorem clarge (h : ConicInput d J a A w l₀)
    (ht : Rep (vars d A w) J B (Pressure.axial fun l => ((m : ℝ)+1) *
      Pressure.coeff (Pressure.terminal d (Pressure.shape d m) m) (m-1-i) i l) t)
    (hj : finalCheck 64 64 j 2160 0 0 0 t = true)
    (hp : transfer p j q (m+1) = true) : Raw.Formula d J A w 2160 p (Pressure.C d m i) := by
  apply transfer_sound h hp (by omega)
  intro l hl
  have hv := axial_val ht hj hl (env h).guards
  rw [mono_zero] at hv
  change _ = _ * (1 : ℝ) * (((m : ℝ)+1) * Pressure.C d m i l) at hv
  rw [hv]
  push_cast
  ring

end

end QS.Quartic.Ellipse
