module

public import QS.Proofs.AlgFastBranchTransport
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Specialize a curve on the section by extending the valuation
of a rational parameter at zero. Only the eight coordinates need
to be checked for finiteness. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed

noncomputable section

variable {w : Polar} {u : Signed w} {K : Type} [Field K] [Algebra ℂ K]

theorem induct₀ (u : Signed w) (P : u.horizon → Prop)
    (add : ∀ x y, P x → P y → P (x+y)) (mul : ∀ x y, P x → P y → P (x*y))
    (scal : ∀ z, P (algebraMap ℂ u.horizon z))
    (hx : P u.x₀) (ht : P u.t₀) (ha : P u.a₀) (hb : P u.b₀)
    (hs : P u.s₀) (hy : P u.y₀) (hc : P u.c₀) (hl : P u.ℓ) : ∀ x, P x := by
  suffices ∀ (x : Germ) (h : x ∈ u.horizon), P ⟨x,h⟩ from fun x => this x x.property
  intro x h
  induction h using Algebra.adjoin_induction with
  | add x y hx hy ih jh => exact add ⟨x,hx⟩ ⟨y,hy⟩ ih jh
  | mul x y hx hy ih jh => exact mul ⟨x,hx⟩ ⟨y,hy⟩ ih jh
  | algebraMap c => exact scal c
  | mem x hx' =>
    simp only [basic,Set.mem_insert_iff,Set.mem_singleton_iff] at hx'
    rcases hx' with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
    · exact hx
    · exact ht
    · exact ha
    · exact hb
    · exact hs
    · exact hy
    · exact hc
    · exact hl

theorem specializeAt (σ : u.horizon →ₐ[ℂ] K) (z : u.horizon)
    (ht : Transcendental ℂ (σ z))
    (h : ∀ V : ValuationSubring K, (∀ c : ℂ, algebraMap ℂ K c ∈ V) → σ z ∈ V →
      σ u.x₀ ∈ V ∧ σ u.t₀ ∈ V ∧ σ u.a₀ ∈ V ∧ σ u.b₀ ∈ V ∧
      σ u.s₀ ∈ V ∧ σ u.y₀ ∈ V ∧ σ u.c₀ ∈ V ∧ σ u.ℓ ∈ V) :
    ∃ χ : u.horizon →ₐ[ℂ] ℂ, χ z = 0 ∧ ∀ x, σ x = 0 → χ x = 0 := by
  obtain ⟨V,hc,hv⟩ := over_zero ht
  have hc' (c : ℂ) := (V.valuation_le_one_iff _).mp (hc c)
  obtain ⟨hx,htt,ha,hb,hs,hy,hc₀,hl⟩ := h V hc' ((V.valuation_le_one_iff _).mp hv.le)
  have hs' : ∀ x, σ x ∈ V := by
    apply u.induct₀ (fun x => σ x ∈ V) _ _ _ hx htt ha hb hs hy hc₀ hl
    · intro a b ha hb; rw [map_add]; exact add_mem ha hb
    · intro a b ha hb; rw [map_mul]; exact mul_mem ha hb
    · intro c; rw [σ.commutes]; exact hc' c
  let f : u.horizon →+* V := {
    toFun x := ⟨σ x,hs' x⟩
    map_zero' := Subtype.ext (map_zero σ)
    map_one' := Subtype.ext (map_one σ)
    map_add' a b := Subtype.ext (map_add σ a b)
    map_mul' a b := Subtype.ext (map_mul σ a b) }
  let I := (IsLocalRing.maximalIdeal V).comap f
  have hi : ∀ x, x ∈ I ↔ V.valuation (σ x) < 1 := by
    intro x
    change f x ∈ IsLocalRing.maximalIdeal V ↔ _
    rw [← V.coe_mem_nonunits_iff,V.mem_nonunits_iff]
    all_goals rfl
  let _ := u.finite
  obtain ⟨χ,hχ⟩ := point (A := u.horizon) I (Ideal.comap_isPrime f (IsLocalRing.maximalIdeal V)).ne_top
  refine ⟨χ,hχ z ((hi z).mpr hv),fun x hx => hχ x ((hi x).mpr ?_)⟩
  rw [hx,map_zero]; exact zero_lt_one

theorem divideScalar {V : ValuationSubring K} (hc : ∀ c : ℂ, algebraMap ℂ K c ∈ V)
    {x : K} (n : ℕ) (hn : n ≠ 0) (h : (n:K) * x ∈ V) : x ∈ V := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  have hu := hc (n:ℂ)⁻¹
  rw [map_inv₀,map_natCast] at hu
  rw [← inv_mul_cancel_left₀ (Nat.cast_ne_zero.mpr hn : (n:K) ≠ 0) x] <;>
    exact mul_mem hu h

theorem moving {z : u.horizon} {σ : u.horizon →ₐ[ℂ] K}
    (h : ∀ c : ℂ, σ (z-algebraMap ℂ _ c) ≠ 0) : Transcendental ℂ (σ z) := by
  intro ht
  obtain ⟨c,hc⟩ := complex_of_algebraic ht
  exact h c (by rw [sub_image,σ.commutes,hc,sub_self])

end

end QS.ParticularAlg.Fast.Branch.Signed
