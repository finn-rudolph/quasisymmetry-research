module

public import QS.Lib.CurveNoPoleIIAlgebra
public import QS.Proofs.CurveNoPoleIICoeff
public import QS.Data.M152CurveIiAlt2SeriesDa
public import QS.Data.M152CurveIiAlt2SeriesDv
public import QS.Data.M152CurveIiAlt2SeriesDe
public import QS.Data.M152CurveIiAlt2SeriesR0Xi
public import QS.Data.M152CurveIiAlt2SeriesR1W12
public import QS.Data.M152CurveIiAlt2SeriesR2W21
public import QS.Data.M152CurveIiAlt2SeriesR5H22
public import QS.Data.M152CurveIiAlt2SeriesR7H40
import Mathlib.Tactic

@[expose] public section
namespace QS.CurveNoPoleIIProof
open Cert Cert.Data
noncomputable section

structure Initial (x : ℕ → ℂ) : Prop where
  dl : x 23 ≠ 0
  centre : x 15 ≠ 0
  speed : x 0 = 0
  hf : x 24 = 2 * (x 15)^2
  da : WindowZeros x M152CurveIiAlt2SeriesDa.cert
  dv : WindowZeros x M152CurveIiAlt2SeriesDv.cert
  de : WindowZeros x M152CurveIiAlt2SeriesDe.cert
  r0 : WindowZeros x M152CurveIiAlt2SeriesR0Xi.cert
  r1 : WindowZeros x M152CurveIiAlt2SeriesR1W12.cert
  r2 : WindowZeros x M152CurveIiAlt2SeriesR2W21.cert
  r5 : WindowZeros x M152CurveIiAlt2SeriesR5H22.cert
  r7 : WindowZeros x M152CurveIiAlt2SeriesR7H40.cert

/-- Extend the normalized 37 source coordinates by the six auxiliary variables in the
elimination. The division in the W coordinates uses the frozen nonzero dl. -/
def extendPoint (a : ℕ → ℂ) (i : ℕ) : ℂ :=
  if i < 37 then a i else
  match i with
  | 42 => a 30 + 2*a 31 + a 32
  | 43 => -22*a 30 - 42*a 31 - 20*a 32
  | 45 => a 28 + a 29 + 2*(a 7 / a 23)
  | 46 => a 29 - 2*(a 7 / a 23)
  | 48 => a 7 / a 23
  | 50 => a 9 / a 23
  | 51 => a 10 / a 23
  | _ => 0

def normalized (ws : List ℤ) (x : ℕ → ℂ) := extendPoint (scaledPoint ws (x 15)⁻¹ x)

theorem normalized_first {x : ℕ → ℂ} (h : Initial x) {ws : List ℤ}
    (wc : ws[15]?.getD 0 = 1) (wh : ws[24]?.getD 0 = 2) :
    let y := normalized ws x
    y 0 = 0 ∧ y 15 = 1 ∧ y 24 = 2 ∧ y 23 ≠ 0 := by
  change (x 15)⁻¹ ^ _ * x 0 = 0 ∧ (x 15)⁻¹ ^ _ * x 15 = 1 ∧
    (x 15)⁻¹ ^ _ * x 24 = 2 ∧ (x 15)⁻¹ ^ _ * x 23 ≠ 0
  simp only [h.speed,mul_zero,wc,zpow_one,inv_mul_cancel₀ h.centre,wh,h.hf,true_and]
  constructor
  · rw [show ((x 15)⁻¹ ^ (2 : ℤ)) = ((x 15)⁻¹)^2 from rfl]
    field_simp [h.centre]
  · exact mul_ne_zero (zpow_ne_zero _ (inv_ne_zero h.centre)) h.dl

theorem normalized_root {x : ℕ → ℂ} (h : Initial x) {ws : List ℤ} {d : ℤ}
    (p : Place.Poly) (hz : p.value x = 0) (hd : 0 < p.den)
    (hs : Branch.inScope 37 p.num = true) (hw : Branch.hasWeight ws d p.num = true)
    (hc : normalized ws x 15 = 1) (g : CPoly) (a : ℤ) (ha : a ≠ 0)
    (ht : isNil (addP (Branch.atOne 15 p.num) (negP (shiftP a 0 g))) = true) :
    eval (normalized ws x) g = 0 := by
  let y := normalized ws x
  have hp : eval x p.num = 0 := (div_eq_zero_iff.mp hz).resolve_right
    (Nat.cast_ne_zero.mpr hd.ne')
  have he := eval_scaled hw _ (inv_ne_zero h.centre) x
  rw [hp,mul_zero] at he
  have hy : eval y p.num = 0 := (Branch.inScope_value hs _ y (fun _ hi => if_pos hi)).trans he
  have eqn := congrArg (eval y) (isNil_eq_true ht)
  rw [eval_addP,eval_negP,eval_nil,add_neg_eq_zero,Branch.atOne_eval _ hc,hy,
    eval_shiftP y a 0 g (fun t _ i => by simpa [digit] using digit_lt t.2 i),
    mono_zero,mul_one] at eqn
  exact (mul_eq_zero.mp eqn.symm).resolve_left (Int.cast_ne_zero.mpr ha)

end
end QS.CurveNoPoleIIProof
