module

public import QS.Proofs.AlgSignedLimitResidue
public import QS.Proofs.AlgSignedLimitClock

/-! Transporting the algebraicity statement of the first quotient to
the copy of ℂ(K) in that quotient. -/

@[expose] public section

namespace QS.ParticularAlg.ConicEnd

open EndPoint

noncomputable section

open LaurentSeries Polynomial

variable {V : ValuationSubring Germ} {k n p T U r z : Germ}
  {R : Type} [Field R] [Algebra ℂ R]
  {q : Collapse (localA k n p T U z) V (relative r) R} {K : R}

theorem embed_at (q : Collapse (localA k n p T U z) V (relative r) R) {y : Germ} (m : y ∈ alg k) :
    Image q y (embed q ⟨y,m⟩) := ⟨Local.baseIn m,rfl⟩

theorem embed_curve (ho : Over q) (hk : Image q k K) (ht : Transcendental ℂ k) : Curve K := by
  let b := (embed q).comp (algebraMap (base k) (alg k))
  have hb (y : Germ) (hy : y ∈ base k) : Image q y (b ⟨y,hy⟩) :=
    embed_at q (algebraMap (base k) (alg k) ⟨y,hy⟩).property
  have he : Transcendental ℂ K := by
    intro ha
    obtain ⟨c,hc⟩ := Fast.complex_of_algebraic ha
    have hm := (embed_at q (self_mem k)).unique hk
    have h₁ := (embed_at q (const_mem k c)).unique (Image.scalar q c)
    rw [hc] at h₁
    have hh : k = algebraMap ℂ Germ c :=
      congrArg Subtype.val ((embed q).injective (hm.trans h₁.symm))
    exact ht (hh.symm ▸ isAlgebraic_algebraMap c)
  refine ⟨he,?_⟩
  let L := IntermediateField.adjoin ℂ {K}
  have hl (y : Germ) (hy : y ∈ base k) : b ⟨y,hy⟩ ∈ L := by
    induction hy using IntermediateField.adjoin_induction with
    | mem y hy =>
      obtain rfl : y = k := hy
      rw [(hb _ _).unique hk]
      exact IntermediateField.subset_adjoin _ _ (Set.mem_singleton _)
    | algebraMap c =>
      erw [(hb _ ((base k).algebraMap_mem c)).unique (Image.scalar q c)]
      exact L.algebraMap_mem _
    | add x y hx hy h₁ h₂ =>
      change b (⟨x,hx⟩ + ⟨y,hy⟩) ∈ L
      rw [map_add]
      exact add_mem h₁ h₂
    | mul x y hx hy h₁ h₂ =>
      change b (⟨x,hx⟩ * ⟨y,hy⟩) ∈ L
      rw [map_mul]
      exact mul_mem h₁ h₂
    | inv x hx h₁ =>
      change b (⟨x,hx⟩ : base k)⁻¹ ∈ L
      rw [map_inv₀]
      exact inv_mem h₁
  let f : base k →+* L := b.codRestrict L (fun y => hl y y.property)
  intro y
  have hy : ∃ P : (base k)[X], P ≠ 0 ∧ eval₂ b y P = 0 := by
    let _ := (embed q).toAlgebra
    let _ := b.toAlgebra
    let _ : IsScalarTower (base k) (alg k) R := IsScalarTower.of_algebraMap_eq (fun _ => rfl)
    have hy : IsAlgebraic (alg k) y := by
      obtain ⟨P,hP,h₁⟩ := ho y
      refine ⟨P,hP,?_⟩
      rw [aeval_def]
      exact h₁
    obtain ⟨P,hP,h₁⟩ := hy.restrictScalars (base k)
    rw [aeval_def] at h₁
    exact ⟨P,hP,h₁⟩
  obtain ⟨P,hP,h₁⟩ := hy
  refine ⟨P.map f,(Polynomial.map_ne_zero_iff f.injective).mpr hP,?_⟩
  rw [aeval_def,eval₂_map]
  exact h₁


end

end QS.ParticularAlg.ConicEnd
