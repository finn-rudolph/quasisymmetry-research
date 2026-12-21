module

public import QS.Lib.ClockBoundedSlots
public import QS.Lib.ClockDivergentRows
import QS.Lib.ClockDivergentGuards
import QS.Proofs.ClockDiskInputCurve
import QS.Proofs.ClockDiskInputQ4
import QS.Lib.ParticularPlaceEval
import Mathlib.Tactic.Ring

/-! Project the six checked disk rows at the original curve. Extract
the common factor before applying the product rule. No term of order
above two in the rescaled row can affect this calculation. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Bounded

open ActiveClock Packed IntegerJet Coeffs PressurePlace.DiskWeight PressurePlace
open Cert RowLift PressureRowModel
open Divergent (gives_sub)

noncomputable section

theorem scale {m : ℕ} {p : CPoly} (hc : DiskWeight.check m p = true)
    {H : Ser} (hn : H ≠ 0) (x : ℕ → Ser) :
    (H^2)^(m-1) * eval x p = series (H^2) (rest m) (scaled waves H x) p := by
  rw [← pow_mul]
  refine row_eq _ _ _ _ _ fun t ht => ?_
  rw [← pow_mul]
  refine term_eq waves hn x _ _ _ ?_
  obtain ⟨hw, hp⟩ := weight hc ht
  unfold total at hw
  simp only [rest, mass, waves]
  omega

variable {u : Curve} {w : EndPlace u} {J : IntegerJet w 2 2} {t : ℂ}

theorem projected {m b j : ℕ} {l : CPoly}
    {X : ℕ → ℂ} {p : ℕ → Coeffs} {x : ℕ → Ser}
    (hs : ∀ i < b, Fits J X (p i) (scaled waves u.k⁻¹ x i))
    (hw : DiskWeight.check m l = true) (hb : within b l = true) (hj : j ≤ 2) :
    Gives X (Coeffs.row p (rest m) b l j) (J.coeff j (J.H^(m-1) * eval x l)) := by
  have hh := (row_fits hs (rest m) hb).get j hj
  rw [IntegerJet.H, ← inv_pow, ← scale hw (inv_ne_zero u.nk)] at hh
  rw [IntegerJet.H, ← inv_pow]
  exact hh

theorem projected_zero {m b j : ℕ} {l : CPoly}
    {X : ℕ → ℂ} {p : ℕ → Coeffs} {x : ℕ → Ser}
    (hs : ∀ i < b, Fits J X (p i) (scaled waves u.k⁻¹ x i))
    (hw : DiskWeight.check m l = true) (hb : within b l = true)
    (hz : eval x l = 0) (hj : j ≤ 2) :
    Gives X (Coeffs.row p (rest m) b l j) 0 := by
  have hh := projected hs hw hb hj
  rw [hz,mul_zero,J.high (Higher.zero _ _)] at hh
  exact hh

theorem c43 (u : Curve) : eval u.diskVars Quartic.row = 0 := by
  have h := corrected_regular u.hr
  have hr := ratesOn_of_riccatiOn h (corrected_riccati u.d u.J)
  exact u.disk_transfer (fun _ hl => Quartic.c43_identity h hr hl)
    ((corrected_same u.hr u.hs u.rows).C_eq 4 3)
    ((u.rows.2 4 (by decide) u.four_le).2 3 (by decide) (by decide))

/-- The two row identities from X257, applied to the data without the
fourth pair, before using any order bounds. -/
def Five (u : Curve) : Prop :=
  u.lvl = 4 ∧
  eval (omit4 u.diskVars10) Quintic.row52 = 4320 * u.baseC 5 2 ∧
  eval (omit4 u.diskVars10) Quintic.row54 = 8640 * u.baseC 5 4

def sine (J : IntegerJet w 2 2) (q j : ℕ) := J.coeff j (J.H^4*u.sinMode 4 q)

structure Rows (J : IntegerJet w 2 2) (t : ℂ) : Prop where
  lower : Gives (env J t) C 0
  q : Gives (env J t) Q 0
  u4 : Gives (env J t) U 0
  v4 : Gives (env J t) V 0
  a : ∀ j ≤ 2, Gives (env J t) (A j) (17280*sine J 4 j)
  sum : Gives (env J t) plusPair (8640*sine J 2 2)
  diff : Gives (env J t) unitPair (8640*(6*sine J 4 2-sine J 2 2))

theorem Frame.rows (h : Frame J t) (hw : Width) (hb : Five u) : Rows J t := by
  obtain ⟨h6, hb⟩ := hb
  have ha := fun j hj => projected h.five_fits check52 hw.2.1 (j := j) hj
  have hz := projected h.five_fits check54 hw.2.2 (j := 2) le_rfl
  have hc := u.base_five_combinations h6 hb
  refine ⟨projected_zero h.pilot_fits Divergent.lower.2.1.1 Divergent.lower.2.1.2
    (Divergent.pilots u).2.1 (by decide : 1 ≤ 2),
    projected_zero h.wide_fits checkQ4 hw.1 u.q4_input le_rfl,
    projected_zero h.four_fits check42 Divergent.upper.1 u.c42_input le_rfl,
    projected_zero h.four_fits check43 Divergent.upper.2 (c43 u) le_rfl,?_,?_,?_⟩
  · intro j hj
    have hu := ha j hj
    have he : J.H^(5-1)*eval (omit4 u.diskVars10) Quintic.row52 =
        c 17280*(J.H^4*u.sinMode 4 4) := by
      rw [hb.1,(u.base_five_columns h6).1,map_ofNat]
      ring
    rw [he,J.mul_c] at hu
    exact hu
  · have hu := (ha 2 le_rfl).add ((num _ 3).mul hz)
    have he : J.H^(5-1)*eval (omit4 u.diskVars10) Quintic.row52 +
        c 3*(J.H^(5-1)*eval (omit4 u.diskVars10) Quintic.row54) =
        c 8640*(J.H^4*u.sinMode 4 2) := by
      rw [map_ofNat,map_ofNat,mul_left_comm (3:Ser),← mul_add,hc.1]
      ring
    rw [Int.cast_ofNat,← J.mul_c,← J.add,he,J.mul_c] at hu
    exact hu
  · have hu := gives_sub ((num _ 2).mul (ha 2 le_rfl)) ((num _ 3).mul hz)
    have he : c 2*(J.H^(5-1)*eval (omit4 u.diskVars10) Quintic.row52) -
        c 3*(J.H^(5-1)*eval (omit4 u.diskVars10) Quintic.row54) =
        c 8640*(c 6*(J.H^4*u.sinMode 4 4)-J.H^4*u.sinMode 4 2) := by
      simp only [map_ofNat]
      rw [mul_left_comm (2:Ser),mul_left_comm (3:Ser),← mul_sub,hc.2]
      ring
    rw [Int.cast_ofNat,Int.cast_ofNat,← J.mul_c,← J.mul_c,← J.sub,he,J.mul_c,J.sub,J.mul_c] at hu
    exact hu

end

end QS.ClockCurve.Curve.Bounded
