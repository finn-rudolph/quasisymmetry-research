module

public import QS.Proofs.CurveNoPoleIINormalForm
public import QS.Data.M152CurveIiAlt2Series
public import QS.Defs.CertPlaceMeaning
import QS.Lib.CertTable
public import QS.Defs.CertTwisted
import Mathlib.Tactic

@[expose] public section
namespace QS.CurveNoPoleIIProof

open TStar Cert.Place HahnSeries
open Cert.Data.M152CurveIiAlt2Series (inputs speed)

noncomputable section
variable {k : Constants ℂ}

def args (c : Canonical k) : ℕ → LaurentSeries ℂ
  | 0 => c.W
  | 1 => c.φ (xMean k)
  | 2 => c.φ (coord .c - coord .d)
  | _ => 0

/-- M152's alphabet before pivot substitutions. Slots 0–6 are speed coefficients 1–7,
7–14 are the difference, 15–22 the centre, and 23–36 the fourteen constants. -/
def letters (c : Canonical k) (i : ℕ) : ℂ :=
  if i < 7 then c.W.coeff (i+1 : ℕ)
  else if i < 15 then (args c 2).coeff (i-7 : ℕ)
  else if i < 23 then (args c 1).coeff (i-15 : ℕ)
  else [k.dl,k.hF,k.hFF,k.hFFF,k.hFFFF,k.omF,k.omG,k.lFF,k.lFG,k.lGG,
    k.mFFF,k.mFFG,k.mFGG,k.mGGG][i-23]?.getD 0

private def slot (a j : ℕ) : Cert.Place.Poly :=
  match a with
  | 0 => if j = 0 then .one else .variable (j-1)
  | 1 => .variable (15+j)
  | _ => .variable (7+j)

private def window (a : ℕ) : Window :=
  ⟨(List.range 8).map (fun n : ℕ => ((n : ℤ), slot a n)), some 8⟩

private theorem inputs_eq : inputs = [window 0,window 1,window 2] := by rfl

theorem variable_value {F : Type*} [Field F] (x : ℕ → F) (i : ℕ) :
    (Cert.Place.Poly.variable i).value x = x i := by
  simp [Cert.Place.Poly.variable,Cert.Place.Poly.value,Cert.Branch.coord,Cert.eval,Cert.mono_unit]

private theorem slot_value (c : Canonical k) {a j : ℕ} (ha : a < 3) (hj : j < 8) :
    (slot a j).value (letters c) = (args c a).coeff j := by
  interval_cases a
  · by_cases hz : j = 0
    · subst j
      simp [slot, Cert.Place.Poly.one,Cert.Place.Poly.value,Cert.Branch.one,
        Cert.eval,Cert.mono_zero,args,c.speed_zero]
    · simp [slot,hz,variable_value,letters,show j-1<7 by omega,show j-1+1=j by omega,args]
  · simp [slot,variable_value,letters,show ¬15+j<7 by omega,show ¬15+j<15 by omega,
      show 15+j<23 by omega]
  · simp [slot,variable_value,letters,show ¬7+j<7 by omega,show 7+j<15 by omega]

private theorem regular (c : Canonical k) {a : ℕ} (ha : a < 3) :
    0 ≤ (args c a).orderTop := by
  interval_cases a
  · exact c.speed_regular
  · exact c.centre_regular
  · exact c.difference_regular

private theorem realizes (c : Canonical k) {a : ℕ} (ha : a < 3) :
    HasCoefficients (letters c) (window a) (args c a) := by
  intro i hi
  have hi8 : i < 8 := hi 8 rfl
  simp only [Window.coefficient,window,List.map_map,Function.comp_def]
  by_cases hn : i < 0
  · have no (j : ℕ) : i ≠ (j : ℤ) := by omega
    rw [coeff_eq_zero_of_lt_orderTop (lt_of_lt_of_le (WithTop.coe_lt_zero.mpr hn) (regular c ha))]
    simp [no]
  · lift i to ℕ using (by omega) with n
    have hn8 : n < 8 := by omega
    interval_cases n <;>
      norm_num [List.range_succ,List.map_append,slot_value c ha]

/-- All three windows in the frozen series certificate are realized simultaneously. -/
theorem has_inputs (c : Canonical k) : ∀ i w, inputs[i]? = some w →
    HasCoefficients (letters c) w (args c i) := by
  intro i w h
  rw [inputs_eq] at h
  have hi := (List.getElem?_eq_some_iff.mp h).choose
  change i < 3 at hi
  interval_cases i <;> cases h <;> exact realizes c (by decide)

theorem speed_value (c : Canonical k) : curveValue (letters c) (args c) c.W speed = c.W := rfl

end
end QS.CurveNoPoleIIProof
