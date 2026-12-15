module

public import QS.Proofs.QuarticRigidityJets
public import QS.Lib.PressureInputEqv
import QS.Lib.CertUnit
import QS.Lib.PressureRowModelVars
import Mathlib.Tactic.Ring

/-! Tables for X85 on the line T = Yc = 0. Retain x and all profiles.
The only nonconstant coordinate is x at slot 6. -/

@[expose] public section

namespace QS.Quartic.Tables

open QS.Cert PressureInput PressureRowModel

noncomputable section

def zeroTau : CPoly := [(-1, 256 ^ 1 + 256 ^ 1 + 256 ^ 2), (1, 256 ^ 12)]

def zeroRate : CPoly :=
  [(1, 256 ^ 2 + 256 ^ 2),
   (-1, 256 ^ 1 + 256 ^ 1 + 256 ^ 1 + 256 ^ 1 + 256 ^ 2 + 256 ^ 2),
   (1, 256 ^ 6 + 256 ^ 6)]

def zeroIns (n : ℕ) := ins n zeroTau fixedSigma [(6, zeroRate)] fixedConstants

variable {d : PressureData} {J : Set ℝ} {k : ℝ}

theorem zero_ins_ok (h : FixedK d J k) (ht : ∀ l ∈ J, d.Yc l = 0)
    {n : ℕ} (h1 : 1 ≤ n) (hn : n ≤ 4) :
    InsOk (coords d (jets d)) J d n (zeroIns n) := by
  have he := jet_env h
  have hy (l : ℝ) (hl : l ∈ J) : coords d (jets d) 4 l = 0 := ht l hl
  have hr : Env (coords d (jets d)) J [(6, zeroRate)] fixedConstants := by
    refine ⟨he.isOpen, he.smooth, ?_, he.consts, he.guards⟩
    intro c hc l hl
    rw [List.mem_singleton] at hc
    subst c
    change deriv d.x l = val (coords d (jets d)) l zeroRate
    rw [fixed_rate_val h l hl]
    simp only [val, fixedRate, zeroRate, eval_cons,
      mono_add_unit _ (256 ^ 1 + 256 ^ 1 + 256 ^ 2) 4 (by decide), hy l hl, mul_zero, zero_add]
  apply ins_ok (fun j m hj => h.particular j m (by omega)) hr _
    (fun l _ => fixed_sigma_val h.regular rfl l) h1 hn
  intro l hl
  rw [fixed_tau_val]
  simp only [fixedTau, zeroTau, val, eval_cons, mono_unit, hy l hl, mul_zero, zero_add]

end

end QS.Quartic.Tables
