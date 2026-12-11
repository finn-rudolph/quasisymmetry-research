module

public import QS.Lib.NineRowsGenericFibreRank
public import QS.Data.NZeroC3Full135
public import QS.Data.NZeroC3Full123
public import QS.Data.NZeroC3Hyper135
public import QS.Data.NZeroC3Hyper123
import QS.Proofs.NZeroC3D135N560Accept
import QS.Proofs.NZeroC3D123N560Accept
import QS.Proofs.NZeroC3D135N161Accept
import QS.Proofs.NZeroC3D123N161Accept
import QS.Proofs.NZeroC3D135N203Accept
import QS.Proofs.NZeroC3D123N203Accept

/-! M165 C3. The six certified ranks bound the closed-fibre monomial
spaces at both directions, in every characteristic-zero quotient algebra. -/

public section
namespace QS.NineRowsGenericFibreProof
open Cert Data.C3

inductive Direction
  | d135
  | d123
  deriving DecidableEq

@[expose] noncomputable def Direction.full : Direction → List (ℕ × CPoly)
  | .d135 => full135
  | .d123 => full123

@[expose] noncomputable def Direction.hyper : Direction → List (ℕ × CPoly)
  | .d135 => hyper135
  | .d123 => hyper123

private theorem full_pos : ∀ w ∈ ([1,1,1,2,1] : List ℕ), 0 < w := by simp
private theorem hyper_pos : ∀ w ∈ ([1,1,2,1] : List ℕ), 0 < w := by simp

theorem c3_degree_ten {A : Type*} [CommRing A] [Algebra ℚ A] (d : Direction) (x : ℕ → A)
    (hz : ∀ dp ∈ d.full, eval x dp.2 = 0) :
    Module.finrank ℚ (columnSpan x [1,1,1,2,1] 10) ≤ 21 := by
  cases d with
  | d135 =>
    obtain ⟨ht, hh, _, hc, hk, hhead, hseg⟩ := NZeroC3D135N560Accept.proof
    have h := macaulay_bound_of_minor x _ 10 full135 certD135N560 full_pos (by decide)
      ht hh rfl hhead hseg hz
    rw [hc, hk] at h
    omega
  | d123 =>
    obtain ⟨ht, hh, _, hc, hk, hhead, hseg⟩ := NZeroC3D123N560Accept.proof
    have h := macaulay_bound_of_minor x _ 10 full123 certD123N560 full_pos (by decide)
      ht hh rfl hhead hseg hz
    rw [hc, hk] at h
    omega

/-- Every hyperplane monomial in either full-column-rank degree vanishes
in the algebra if the stored hyperplane generators vanish there. -/
theorem c3_hyper_vanish {A : Type*} [CommRing A] [Algebra ℚ A] (d : Direction) (x : ℕ → A)
    (hz : ∀ dp ∈ d.hyper, eval x dp.2 = 0) (n : ℕ) (hn : n = 10 ∨ n = 11)
    {m : ℕ} (hm : m ∈ Macaulay.columns [1,1,2,1] n) : mono x m = 0 := by
  apply columns_vanish_of_bound_zero x _ _ _ hm
  cases d <;> rcases hn with rfl | rfl
  · obtain ⟨ht, hh, _, hc, hk, he, hs⟩ := NZeroC3D135N161Accept.proof
    have h := macaulay_bound_of_minor x _ 10 hyper135 certD135N161 hyper_pos (by decide) ht hh rfl he hs hz
    rw [hc, hk] at h
    omega
  · obtain ⟨ht, hh, _, hc, hk, he, hs⟩ := NZeroC3D135N203Accept.proof
    have h := macaulay_bound_of_minor x _ 11 hyper135 certD135N203 hyper_pos (by decide) ht hh rfl he hs hz
    rw [hc, hk] at h
    omega
  · obtain ⟨ht, hh, _, hc, hk, he, hs⟩ := NZeroC3D123N161Accept.proof
    have h := macaulay_bound_of_minor x _ 10 hyper123 certD123N161 hyper_pos (by decide) ht hh rfl he hs hz
    rw [hc, hk] at h
    omega
  · obtain ⟨ht, hh, _, hc, hk, he, hs⟩ := NZeroC3D123N203Accept.proof
    have h := macaulay_bound_of_minor x _ 11 hyper123 certD123N203 hyper_pos (by decide) ht hh rfl he hs hz
    rw [hc, hk] at h
    omega

end QS.NineRowsGenericFibreProof
