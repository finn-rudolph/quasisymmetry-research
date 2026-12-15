module

public import QS.Proofs.PlaceZeroSignedQuarticInputs
public import QS.Lib.ParticularPlaceQThree
public import QS.Lib.PressureFastKey
public import QS.Lib.PressureQuarticU
import QS.Lib.CertSum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring

/-! A single C₄₂ column, prior to the free degree-four term. Reuse
the cubic shape and omit all other terminal coefficients. -/

@[expose] public section

namespace QS.PressurePlace.SignedZero.Quartic

open scoped ContDiff
open Cert Rows PressureInput PressureRowModel PressureQuartic

noncomputable section

variable {d : PressureData} {J : Set ℝ}

def tableSmall : OTab → Bool
  | none => false
  | some (_, T) => T.all (fun t => short t.2 39)

theorem shapeSmall : (tableSmall fullShape3.N && tableSmall fullShape3.L &&
    tableSmall fullShape3.T) = true := by decide +kernel

theorem liftRep {o : OTab} {f : Pressure.Poly} (hs : tableSmall o = true)
    (hr : Rep (vars (auxData d)) J B f o) : Rep (varsE d) J B f o := by
  rcases o with _ | ⟨N,T⟩
  · trivial
  rw [Rep] at hr ⊢
  rw [tableSmall, List.all_eq_true] at hs
  intro l hl
  have he : tpoly (varsE d) l T = tpoly (vars (auxData d)) l T := by
    unfold tpoly
    congr 1
    refine List.map_congr_left fun t ht => ?_
    rw [val_short l (hs t ht)
      (fun i hi => (varsE_lt (d := d) (i := i) (by omega)).trans (vars4_lt hi))]
  rw [he]
  exact hr l hl

def beforeE := bfO 4 insE 4 fullShape3

def terminalE : OTab :=
  let w := WO 4 insE beforeE
  termAtO 4 1 2 (PuAtOf 1 3 insE w beforeE) (PvAtOf 2 2 insE w beforeE)

theorem terminal_rep (h : d.RegularOn J) (hr : d.RatesOn J) (hp : d.profiles.I₂ = 0) :
    Rep (varsE d) J 0 (Pressure.axial (Pressure.coeff
      (Pressure.terminal d (Pressure.beforeFree d 4 (Pressure.shape d 3)) 4) 1 2)) terminalE := by
  have hI := insE_ok h hr hp
  have hc := shape_three h hr
  have hs := shapeSmall
  simp only [Bool.and_eq_true] at hs
  have h3 : RepT (varsE d) J B (Pressure.shape d 3) fullShape3 :=
    ⟨liftRep hs.1.1 hc.1, liftRep hs.1.2 hc.2.1, liftRep hs.2 hc.2.2⟩
  have ht := rep_bf hI h3 le_rfl (by decide) (by decide)
  have hw := rep_W hI (ht.mono (by decide))
  have hu := rep_PuAtOf hI hw (ht.mono (by decide)) (i := 1) (j := 3) (by decide) 0
  have hv := rep_PvAtOf hI hw (ht.mono (by decide)) (i := 2) (j := 2) (by decide) 0
  exact rep_termAt (i := 1) (j := 2) rfl hu hv 0

theorem column_before (l : ℝ) :
    Pressure.C d 4 2 l =
      Pressure.coeff (Pressure.terminal d (Pressure.beforeFree d 4 (Pressure.shape d 3)) 4) 1 2 l := by
  have hX := ueqT_advance d 4 (Pressure.shape d 3)
  have hu := ueq_Pu (d := d) (k := 3) hX
  have hv := ueq_Pv (d := d) (k := 3) hX
  change Pressure.coeff (Pressure.terminal d (Pressure.advance d 4 (Pressure.shape d 3)) 4) 1 2 l = _
  rw [coeff_terminal _ (by decide), coeff_terminal _ (by decide)]
  simp only [Pressure.coeff]
  rw [hu _ (by simp), hv _ (by simp)]

def column : OTab → CPoly
  | none => []
  | some (_, T) => lookT T 0 0

def denom : OTab → ℕ
  | none => 0
  | some (N, _) => N

theorem column_val {c : ℝ → ℝ} {o : OTab} (hc : Rep (varsE d) J 0 (Pressure.axial c) o)
    {l : ℝ} (hl : l ∈ J) : val (varsE d) l (column o) = (denom o : ℝ) * c l := by
  rcases o with _ | ⟨N,T⟩
  · simp [column, val_nil', denom]
  exact (hc.axial_val l hl).symm

theorem column_zero (h : d.RegularOn J) (hr : d.RatesOn J) (hp : d.profiles.I₂ = 0)
    {l : ℝ} (hl : l ∈ J) (hz : Pressure.C d 4 2 l = 0) :
    val (varsE d) l (column terminalE) = 0 := by
  rw [column_val (terminal_rep h hr hp) hl, ← column_before, hz, mul_zero]

end

end QS.PressurePlace.SignedZero.Quartic
