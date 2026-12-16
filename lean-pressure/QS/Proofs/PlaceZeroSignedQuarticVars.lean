module

public import QS.Lib.PressureQuarticPilot
public import QS.Lib.ParticularPlaceInputs
import QS.Lib.CertSum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring

/-! Degree four with unrestricted b₀₃, j₂, j₄. Use the auxiliary profiles
for indices 31 through 34 as in Rows.fullP. Store all five fourth-degree
strengths after the 44 variables of PressureQuartic.vars4. Index 39 is
unused, since the auxiliary profile replaces that strength as well. -/

@[expose] public section

namespace QS.PressurePlace.SignedZero.Quartic

open scoped ContDiff
open Cert Rows PressureInput PressureRowModel PressureQuartic

noncomputable section

def varsE (d : PressureData) : ℕ → ℝ → ℝ
  | 44 => fun _ => d.profiles.b 4 0
  | 45 => fun _ => d.profiles.b 3 1
  | 46 => fun _ => d.profiles.b 2 2
  | 47 => fun _ => d.profiles.b 1 3
  | 48 => fun _ => d.profiles.b 0 4
  | i => vars4 (auxData d) i

def constantsE := consts4 ++ [44,45,46,47,48]

variable {d : PressureData} {J : Set ℝ}

theorem varsE_lt {i : ℕ} (hi : i < 44) : varsE d i = vars4 (auxData d) i := by
  unfold varsE
  split <;> first | omega | rfl

def short (P : CPoly) (n : ℕ) := P.all fun t => Nat.blt t.2 (256 ^ n)

theorem val_short {P : CPoly} {n : ℕ} {x y : ℕ → ℝ → ℝ} (l : ℝ)
    (h : short P n = true) (he : ∀ i < n, x i = y i) : val x l P = val y l P := by
  simp only [val, eval]
  congr 1
  refine List.map_congr_left fun t ht => ?_
  have hm := Nat.blt_eq.mp (List.all_eq_true.mp h t ht)
  congr 1
  unfold mono
  refine Finset.prod_congr rfl fun i _ => ?_
  by_cases hi : i < n
  · dsimp only; rw [he i hi]
  · have hh := lt_of_lt_of_le hm (Nat.pow_le_pow_right (by norm_num) (le_of_not_gt hi))
    simp [digit, Nat.div_eq_of_lt hh]

theorem bounded :
    (rates4.all (fun c => Nat.blt c.1 44 && short c.2 44) &&
      consts4.all (fun j => Nat.blt j 44)) = true := by decide +kernel

theorem envE (h : d.RegularOn J) (hR : d.RatesOn J) :
    Env (varsE d) J rates4 constantsE := by
  have H := env4 (auxRegular h) (auxRates hR)
  have hb := bounded
  simp only [Bool.and_eq_true, List.all_eq_true] at hb
  refine ⟨H.isOpen, ?_, ?_, ?_, H.guards⟩
  · intro i
    unfold varsE
    split <;> first | exact contDiffOn_const | exact H.smooth _
  · intro c hc l hl
    obtain ⟨ha,hb'⟩ := hb.1 c hc
    rw [val_short l hb' (fun _ hi => varsE_lt hi), varsE_lt (Nat.blt_eq.mp ha)]
    exact H.rates c hc l hl
  · intro j hj l hl
    rcases List.mem_append.mp hj with hj | hj
    · rw [varsE_lt (Nat.blt_eq.mp (hb.2 j hj))]
      exact H.consts j hj l hl
    · simp only [List.mem_cons, List.not_mem_nil, or_false] at hj
      rcases hj with rfl | rfl | rfl | rfl | rfl <;> exact deriv_const l _

end

end QS.PressurePlace.SignedZero.Quartic
