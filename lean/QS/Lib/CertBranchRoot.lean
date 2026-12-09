module

public import QS.Lib.CertBranchTree
import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure

/-! Embed the original coordinates into an algebraic closure once, then fill the
initial inverse slots in the order prescribed by the checker. -/

public section

namespace QS.Cert.Branch

private theorem eval_map {K L : Type*} [Field K] [Field L] (φ : K →+* L) (x : ℕ → K) (p : CPoly) :
    eval (φ ∘ x) p = φ (eval x p) := by
  simp [eval, mono, map_list_sum, map_prod, List.map_map, Function.comp_def]

private theorem initial_counter {K : Type*} [Field K] (c : Certificate) (x : ℕ → K)
    (heqs : ∀ p ∈ c.equations, inScope c.arity p = true ∧ eval x p = 0)
    (hhyps : ∀ p ∈ c.nonzero, inScope c.arity p = true ∧ eval x p ≠ 0)
    (htar : ∀ p ∈ c.target, inScope c.arity p = true ∧ eval x p ≠ 0) :
    ∃ y : ℕ → K, Counter ⟨c.arity + c.nonzero.length, c.equations,
      c.nonzero.zipIdx c.arity, c.target⟩ y := by
  let y := fun i => if i < c.arity then x i else (eval x (c.nonzero[i - c.arity]?.getD []))⁻¹
  have hy : Agree c.arity y x := fun i hi => by simp [y, hi]
  have hn := Nat.le_add_right c.arity c.nonzero.length
  refine ⟨y, ?_, ?_, ?_⟩
  · intro f hf
    obtain ⟨hs, hv⟩ := heqs f hf
    exact hv ▸ (inScope_value hs x).extend hn hy
  · rintro ⟨f, i⟩ hf
    obtain ⟨hi, hi', he⟩ := List.mem_zipIdx hf
    have hidx : i - c.arity < c.nonzero.length := by omega
    have hmem : f ∈ c.nonzero := he ▸ List.getElem_mem hidx
    obtain ⟨hs, hv⟩ := hhyps f hmem
    refine ⟨hi', _, (inScope_value hs x).extend hn hy, hv, ?_⟩
    change eval x f * y i = 1
    simp [y, Nat.not_lt.mpr hi, List.getElem?_eq_getElem hidx, ← he, hv]
  · intro p hp
    obtain ⟨hs, hv⟩ := htar p hp
    exact ⟨_, (inScope_value hs x).extend hn hy, hv⟩

theorem check_excludes {K : Type*} [Field K] [CharZero K] (c : Certificate) (hc : check c = true)
    (x : ℕ → K) (heq : ∀ f ∈ c.equations, eval x f = 0)
    (hnz : ∀ h ∈ c.nonzero, eval x h ≠ 0) (ht : ∀ t ∈ c.target, eval x t ≠ 0) : False := by
  simp only [check, Bool.and_eq_true, List.all_eq_true, checkTarget_iff] at hc
  obtain ⟨⟨⟨hs, hh⟩, hts⟩, htree⟩ := hc
  let φ := algebraMap K (AlgebraicClosure K)
  obtain ⟨y, hm⟩ := initial_counter c (φ ∘ x)
    (fun f hf => ⟨hs _ hf, by rw [eval_map, heq _ hf, map_zero]⟩)
    (fun p hp => ⟨(hh _ hp).1, by rw [eval_map]; exact (map_ne_zero φ).mpr (hnz _ hp)⟩)
    (fun p hp => ⟨hts _ hp, by rw [eval_map]; exact (map_ne_zero φ).mpr (ht _ hp)⟩)
  exact checkTree_excludes c.tree _ y htree hm

end QS.Cert.Branch
