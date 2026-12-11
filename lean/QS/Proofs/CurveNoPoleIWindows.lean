module

public import QS.Proofs.CurveNoPoleICharts
public import QS.Proofs.GermCellOrbit
import QS.Lib.CertBranchEval
import Mathlib.Tactic

/-! Reading the M155 coefficient alphabets from three actual power series.
For the two fifth-root charts the four missing indices are the gaps of ⟨3,5⟩. -/

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert Cert.Place TStar
noncomputable section

namespace FiniteChart

def depth : FiniteChart → ℕ
  | .boundedOne | .boundedTwo => 3
  | .wallFourThirds | .wallTwo => 8
  | .wallPlus | .wallMinus => 24

def exceptional : FiniteChart → Bool
  | .wallPlus | .wallMinus => true
  | _ => false

def degree : FiniteChart → ℕ
  | .boundedOne | .boundedTwo => 1
  | .wallPlus | .wallMinus => 10
  | _ => 2

def spinPower : FiniteChart → ℕ
  | .boundedOne | .boundedTwo => 0
  | .wallPlus | .wallMinus => 5
  | _ => 1

def ratio : FiniteChart → ℚ
  | .boundedOne => 1
  | .wallFourThirds => 4/3
  | _ => 2

def gap (ch : FiniteChart) (i : ℕ) : Bool :=
  ch.exceptional && (i == 1 || i == 2 || i == 4 || i == 7)

def slot (ch : FiniteChart) (j : Fin 3) (i : ℕ) : ℕ :=
  if j = 0 then i-1 else if j = 1 then ch.depth+i-1
  else 2*ch.depth+i-(if ch.exceptional then 1 else 0)

def letters (ch : FiniteChart) (k : Constants ℂ) (f : Fin 3 → LaurentSeries ℂ) (i : ℕ) : ℂ :=
  if i < ch.depth then (f 0).coeff ((i+1 : ℕ) : ℤ)
  else if i < 2*ch.depth then (f 1).coeff ((i-ch.depth+1 : ℕ) : ℤ)
  else if i < ch.deltaSlot then
    (f 2).coeff ((i-2*ch.depth+(if ch.exceptional then 1 else 0) : ℕ) : ℤ)
  else GermCell.parameter k (i-ch.deltaSlot)

def rational (q : ℚ) : Place.Poly := ⟨[(q.num,0)],q.den⟩

def entry (ch : FiniteChart) (j : Fin 3) (i : ℕ) : Option Place.Poly :=
  if ch.gap i then none
  else if i = 0 ∧ j = 0 then some (rational 1)
  else if i = 0 ∧ j = 1 then some (match ch with
    | .wallFourThirds => ⟨[(4,0)],3⟩ | .boundedOne => rational 1 | _ => rational 2)
  else if i = 0 ∧ ch.exceptional then some (rational (if ch = .wallPlus then 1 else -1))
  else some ⟨Branch.coord (ch.slot j i),1⟩

def window (ch : FiniteChart) (j : Fin 3) : Window :=
  ⟨(List.range (ch.depth+1)).filterMap (fun i => (ch.entry j i).map (fun q => ((i:ℤ),q))),
    some ((ch.depth+1 : ℕ) : ℤ)⟩

theorem window_eq (ch : FiniteChart) :
    ch.windows = [ch.window 0, ch.window 1, ch.window 2] := by cases ch <;> rfl

structure Initial (ch : FiniteChart) (f : Fin 3 → LaurentSeries ℂ) : Prop where
  bounded : ∀ j, 0 ≤ (f j).orderTop
  x : (f 0).coeff 0 = 1
  l : (f 1).coeff 0 = (ch.ratio : ℂ)
  signed : ch.exceptional → (f 2).coeff 0 = if ch = .wallPlus then 1 else -1
  gaps : ∀ j i, ch.gap i → (f j).coeff (i : ℤ) = 0

private theorem rational_value (x : ℕ → ℂ) (q : ℚ) : (rational q).value x = q := by
  rw [rational, Place.Poly.value, Branch.eval_intTerm]
  exact Rat.cast_def q |>.symm

private theorem letter_slot (ch : FiniteChart) (k : Constants ℂ) (f : Fin 3 → LaurentSeries ℂ)
    (j : Fin 3) (i : ℕ) (hi : i ≤ ch.depth) (hn : i = 0 → j = 2 ∧ ch.exceptional = false) :
    ch.letters k f (ch.slot j i) = (f j).coeff (i : ℤ) := by
  cases ch <;> fin_cases j <;>
    simp [letters, slot, depth, deltaSlot, exceptional] at * <;>
    split_ifs <;> first | omega | (congr 2 <;> omega)

theorem letters_param (ch : FiniteChart) (k : Constants ℂ) (f : Fin 3 → LaurentSeries ℂ)
    (i : ℕ) : ch.letters k f (ch.deltaSlot+i) = GermCell.parameter k i := by
  cases ch <;> simp [letters, deltaSlot, depth] <;> split_ifs <;> first | rfl | omega

private theorem entry_value (ch : FiniteChart) (k : Constants ℂ) (f : Fin 3 → LaurentSeries ℂ)
    (hf : ch.Initial f) (j : Fin 3) (i : ℕ) (hi : i ≤ ch.depth) :
    ((ch.entry j i).map (fun p => p.value (ch.letters k f))).getD 0 = (f j).coeff (i : ℤ) := by
  unfold entry
  split
  next hg => exact (hf.gaps j i hg).symm
  split
  next h => obtain ⟨rfl,rfl⟩ := h; simp [rational_value,hf.x]
  split
  next h => obtain ⟨rfl,rfl⟩ := h; simp only [Nat.cast_zero, hf.l]; cases ch <;> simp [ratio,rational_value,Place.Poly.value,Branch.eval_intTerm,rational,Cert.mono_zero] <;> norm_num
  split
  next h =>
    obtain ⟨rfl,he⟩ := h
    have hj : j = 2 := by fin_cases j <;> simp_all
    subst j
    simp only [Option.map_some,Option.getD_some,rational_value,Nat.cast_zero,hf.signed he]
    split <;> norm_num
  next h =>
    simp only [Option.map_some, Option.getD_some, Place.Poly.value, Branch.eval_coord, Nat.cast_one, div_one]
    apply letter_slot _ _ _ _ _ hi
    intro h0
    subst i
    constructor
    · fin_cases j <;> simp_all
    · simp_all

private theorem window_coefficient (ch : FiniteChart) (j : Fin 3) (x : ℕ → ℂ) (i : ℤ) :
    (ch.window j).coefficient x i =
    ((List.range (ch.depth+1)).map fun (m : ℕ) =>
      if i = (m:ℤ) then ((ch.entry j m).map (fun p => p.value x)).getD 0 else 0).sum := by
  unfold window Window.coefficient
  generalize List.range (ch.depth+1) = ms
  induction ms with
  | nil => rfl
  | cons m ms ih =>
    cases he : ch.entry j m <;> simp [List.filterMap_cons,he,ih]

theorem window_hasCoefficients (ch : FiniteChart) (k : Constants ℂ) (f : Fin 3 → LaurentSeries ℂ)
    (hf : ch.Initial f) (j : Fin 3) : HasCoefficients (ch.letters k f) (ch.window j) (f j) := by
  intro i hi
  rw [window_coefficient]
  have hi' : i < ((ch.depth+1 : ℕ) : ℤ) := hi _ rfl
  by_cases h0 : 0 ≤ i
  · lift i to ℕ using h0
    have hmem : i ∈ List.range (ch.depth+1) := by simp; omega
    rw [← List.sum_toFinset _ List.nodup_range]
    simp only [Int.natCast_inj, Finset.sum_ite_eq, List.mem_toFinset, hmem, if_true]
    exact (entry_value ch k f hf j i (by omega)).symm
  · rw [HahnSeries.coeff_eq_zero_of_lt_orderTop
        ((WithTop.coe_lt_zero.mpr (lt_of_not_ge h0)).trans_le (hf.bounded j))]
    simp [show ∀ m : ℕ, i ≠ (m:ℤ) from fun m => by omega]

end FiniteChart
end
end QS.CurveNoPoleIProof
