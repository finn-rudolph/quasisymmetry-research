module

public import QS.Proofs.AlgFastBranchModel
public import QS.Proofs.AlgFastBranchGeneric
import Mathlib.Tactic.Ring

/-! Passage from an angular component of the ℓ chart to the fast
chart. The extra generators are bounded at its generic point. Take
a prime there, then a minimal prime of the extended ideal below it
to preserve the derivation. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed

noncomputable section

variable {w : Polar} (u : Signed w)

structure Landing (δ : Derivation ℂ u.horizon u.horizon) (P : Ideal u.horizon) : Prop where
  prime : P.IsPrime
  stable : ∀ a ∈ P, δ a ∈ P
  x : u.x₀ ∈ P
  c : u.c₀ ∈ P
  moves : ∀ z : ℂ, u.t₀-algebraMap ℂ u.horizon z ∉ P
  unit : u.y₀*(1-u.t₀^2) ∉ P
  a : 4*u.a₀+u.y₀ ∈ P
  s : 16*u.s₀-((4*u.y₀-32)*u.b₀-u.t₀*(u.y₀^2+16*u.y₀)) ∈ P
  conic : 16*(u.b₀-2*u.t₀)^2 -
    ((3*u.y₀^2+16*u.y₀+32)*u.t₀^2-2*(u.y₀+4)^2) ∈ P

variable {u} {P : Ideal u.horizon} {δ : Derivation ℂ u.horizon u.horizon}

namespace Landing

variable (g : u.Landing δ P)
include g

theorem over : ∃ Q : Ideal u.ring, Q.IsPrime ∧ ∀ a, u.inc a ∈ Q ↔ a ∈ P := by
  let _ := g.prime
  obtain ⟨V,hV,hp⟩ := centered u.horizon.toSubring (show Ideal u.horizon.toSubring from P)
  have hv (z : u.horizon) : V.valuation z.val < 1 ↔ z ∈ P := hp z
  have hb (z : u.horizon) : V.valuation z.val ≤ 1 :=
    (V.valuation_le_one_iff _).mpr (hV z.property)
  have hu (z : u.horizon) (hz : z ∉ P) : V.valuation z.val = 1 :=
    (hb z).eq_or_lt.resolve_right (mt (hv z).mp hz)
  have hr : V.valuation w.r ≤ 1 := by
    have hh := congrArg V.valuation u.norm
    rw [map_mul,map_pow,map_one,show V.valuation (w.Y*(1-u.t^2)) = 1 from hu _ g.unit,
      mul_one] at hh
    by_contra! h
    exact (one_lt_pow₀ h (by decide : (2:ℕ) ≠ 0)).ne hh.symm
  have hi : V.valuation w.i ≤ 1 := by
    have hx : 1-u.x₀ ∉ P := by
      intro h
      exact g.prime.one_notMem (by
        have he := add_mem h g.x
        rw [show 1-u.x₀+u.x₀ = 1 by ring] at he
        exact he)
    rw [Polar.i,map_inv₀,show V.valuation (1-w.x) = 1 from hu _ hx,inv_one]
  have hle : u.ring.toSubring ≤ V.toSubring := by
    intro a ha
    apply (V.valuation_le_one_iff _).mp
    refine u.induct (fun x => V.valuation x ≤ 1) ?_ ?_ ?_
      (hb u.x₀) (hb u.t₀) (hb u.a₀) (hb u.b₀) (hb u.s₀) (hb u.y₀) (hb u.c₀) hr hi a ha
    · intro x y hx hy; exact V.valuation.map_add_le hx hy
    · intro x y hx hy; rw [map_mul]; exact (mul_le_of_le_one_left zero_le hx).trans hy
    · intro c; exact hb (algebraMap ℂ u.horizon c)
  let f := Subring.inclusion hle
  let Q : Ideal u.ring := (IsLocalRing.maximalIdeal V).comap f
  refine ⟨Q,Ideal.comap_isPrime _ _,fun a => ?_⟩
  change f (u.inc a) ∈ IsLocalRing.maximalIdeal V ↔ _
  rw [← V.coe_mem_nonunits_iff,V.mem_nonunits_iff]
  exact hv a

theorem extend (D : Derivation ℂ u.ring u.ring)
    (hd : ∀ a, D (u.inc a) = u.inc (δ a)) :
    ∃ (K : Type) (_ : Field K) (_ : Algebra ℂ K) (v : Generic D K),
      ∀ a, v.σ (u.inc a) = 0 ↔ a ∈ P := by
  let I := P.map u.inc
  obtain ⟨Q,hQ,hq⟩ := g.over
  have hle : I ≤ Q := Ideal.map_le_iff_le_comap.mpr (fun a ha => (hq a).mpr ha)
  have hs (a : u.ring) (ha : a ∈ I) : D a ∈ I := by
    suffices a ∈ I ∧ D a ∈ I from this.2
    change a ∈ Ideal.span (u.inc '' (P : Set u.horizon)) at ha
    induction ha using Submodule.span_induction with
    | mem a ha =>
      obtain ⟨b,hb,rfl⟩ := ha
      rw [hd]
      exact ⟨Ideal.mem_map_of_mem _ hb,Ideal.mem_map_of_mem _ (g.stable _ hb)⟩
    | zero => simp
    | add _ _ _ _ ih jh =>
      rw [map_add]; exact ⟨add_mem ih.1 jh.1,add_mem ih.2 jh.2⟩
    | smul c a _ ih =>
      rw [smul_eq_mul,D.leibniz,smul_eq_mul,smul_eq_mul]
      exact ⟨I.mul_mem_left _ ih.1,add_mem (I.mul_mem_left _ ih.2) (I.mul_mem_right _ ih.1)⟩
  obtain ⟨T,ht,hit,htq,hst⟩ := subprime (A := u.ring) D (I := I) (Q := Q) hs hQ hle
  obtain ⟨K,hK,hA,v,hv⟩ := Generic.exists_of_prime (A := u.ring) (D := D) (P := T) ht hst
  refine ⟨K,hK,hA,v,fun a => ?_⟩
  rw [hv]
  exact ⟨fun h => (hq a).mp (htq h),fun h => hit (Ideal.mem_map_of_mem _ h)⟩

end Landing

end

end QS.ParticularAlg.Fast.Branch.Signed
