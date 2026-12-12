module

public import QS.Proofs.NineRowsGenericFibreBranchRadial
import QS.Lib.NineRowsGenericFibreMoments
import Mathlib.Tactic.FinCases
import Mathlib.Algebra.MvPolynomial.Basic

/-! The residual four-jet, its generating tuple, and the five equations
obtained by cancelling the homogenizer before passing to its annihilator quotient. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.BranchRank TStar TStar.Grading
noncomputable section

def slopeResidualMap {K : Type} [Field K] (b : SlopeCentre) (p : ℕ → K) : BranchT b p →ₐ[K] BranchResidual b p :=
  Ideal.Quotient.mkₐ K _

def residualPoint {K : Type} [Field K] (b : SlopeCentre) (p : ℕ → K) (z : K) : Fin 5 → BranchResidual b p :=
  slopeResidualMap b p ∘ slopeJetPoint b p z

def slopeVector {A : Type} [One A] (b : SlopeCentre) (a s e h : A) : Fin 5 → A :=
  match b with | .u => ![a,1,s,e,h] | .v => ![a,s,1,e,h]

def branchScale {K : Type} [Field K] (p : ℕ → K) := (p 0*p 1*p 2)^4

theorem point_coords {K A : Type} [Field K] [CommRing A] [Algebra K A] (b : SlopeCentre) (p : ℕ → K)
    (z : K) (f : JetRing K 4 →ₐ[K] A) :
    let α := algebraMap K A
    let s := branchScale p
    let e := f (jetElement p 4 (branchPivot b))
    slopePoint b (f ∘ mixedPoint p 4) e (α z⁻¹) =
      slopeVector b (α s*f (jetX K 4 0)) (α s*f (jetX K 4 1)) (α s*e) (α (z⁻¹*s*s)* f (jetX K 4 2)) := by
  dsimp only
  have hτ : branchTau (f ∘ mixedPoint p 4)^4 = algebraMap K A (branchScale p) := by
    simp [branchTau,branchScale,mixedPoint,Function.comp_apply]
  funext j
  cases b <;> fin_cases j <;>
    simp [slopePoint,slopeVector,branchLetters,branchHom,hτ,mixedPoint,Matrix.cons_val,Function.comp_apply,map_mul,mul_assoc]

theorem residual_coords {K : Type} [Field K] (b : SlopeCentre) (p : ℕ → K) (z : K) :
    let α := algebraMap K (BranchResidual b p)
    let f := (slopeResidualMap b p).comp (slopeJetMap b p)
    let s := branchScale p
    residualPoint b p z = slopeVector b (α s*f (jetX K 4 0)) (α s*f (jetX K 4 1))
      (α s*f (jetElement p 4 (branchPivot b))) (α (z⁻¹*s*s)*f (jetX K 4 2)) := by
  dsimp only
  unfold residualPoint slopeJetPoint
  simp only []
  rw [point_coords (K := K) (A := BranchT b p) b p z (slopeJetMap b p)]
  funext j
  cases b <;> fin_cases j <;> simp [slopeVector,Matrix.cons_val,Function.comp_apply]

theorem residual_nil {K : Type} [Field K] [CharZero K] (b : SlopeCentre) (p : ℕ → K) (z : K) :
    (residualPoint b p z 4)^5=0 ∧ ∀ j, (residualPoint b p z j)^5=0 ∨ residualPoint b p z j=1 := by
  let f := (slopeResidualMap b p).comp (slopeJetMap b p)
  have hX (j : Fin 3) : f (jetX K 4 j)^5=0 := by rw [← map_pow,jetX_pow K 4 j 5 (by decide),map_zero]
  have h0 : f (jetX K 4 0)^5=0 := hX 0
  have h1 : f (jetX K 4 1)^5=0 := hX 1
  have h2 : f (jetX K 4 2)^5=0 := hX 2
  have he : f (jetElement p 4 (branchPivot b))^5=0 := by
    have H := Ideal.pow_mem_pow (mixedJet_in_ideal p 4 _ (branch_pivot_valid b).2) 5
    rw [mixedIdeal_power K 4,Ideal.mem_bot] at H
    rw [← map_pow,H,map_zero]
  rw [residual_coords]
  simp only [f,AlgHom.comp_apply] at h0 h1 h2 he
  constructor
  · cases b <;> simp [slopeVector,Matrix.cons_val,mul_pow,h2]
  · intro j
    cases b <;> fin_cases j <;> simp_all [slopeVector,Matrix.cons_val,mul_pow]

private theorem unscale_mem {K A : Type} [Field K] [CommRing A] [Algebra K A] (S : Subalgebra K A)
    (c : K) (hc : c≠0) (t : A) (ht : algebraMap K A c*t ∈ S) : t ∈ S := by
  have H := S.mul_mem (S.algebraMap_mem c⁻¹) ht
  rwa [← mul_assoc,← map_mul,inv_mul_cancel₀ hc,map_one,one_mul] at H

theorem residual_generates {K : Type} [Field K] (b : SlopeCentre) (p : ℕ → K) (z : K)
    (h0 : p 0≠0) (h1 : p 1≠0) (h2 : p 2≠0) (hz : z≠0) :
    Algebra.adjoin K (Set.range (residualPoint b p z))=⊤ := by
  let A := BranchResidual b p
  let S := Algebra.adjoin K (Set.range (residualPoint b p z))
  let f := (slopeResidualMap b p).comp (slopeJetMap b p)
  let φ := f.comp (Ideal.Quotient.mkₐ K (jetModulus K 4))
  have hφ : Function.Surjective φ := Ideal.Quotient.mk_surjective.comp
    (Ideal.Quotient.mk_surjective.comp Ideal.Quotient.mk_surjective)
  have he (j : Fin 3) : φ (MvPolynomial.X j) = f (jetX K 4 j) := by
    simp [φ,jetX,localVar,j.isLt]
  have hs : branchScale p≠0 := pow_ne_zero _ (mul_ne_zero (mul_ne_zero h0 h1) h2)
  have hh : z⁻¹*branchScale p*branchScale p ≠ 0 := mul_ne_zero (mul_ne_zero (inv_ne_zero hz) hs) hs
  have hg (j : Fin 5) : residualPoint b p z j ∈ S := Algebra.subset_adjoin ⟨j,rfl⟩
  rw [residual_coords] at hg
  have hvars (j : Fin 3) : φ (MvPolynomial.X j) ∈ S := by
    rw [he]
    fin_cases j
    · apply unscale_mem S _ hs; cases b <;> exact hg 0
    · apply unscale_mem S _ hs; cases b with | u => exact hg 2 | v => exact hg 1
    · apply unscale_mem S _ hh; cases b <;> exact hg 4
  have hle : (⊤ : Subalgebra K (MvPolynomial (Fin 3) K)) ≤ S.comap φ := by
    rw [← MvPolynomial.adjoin_range_X]
    exact Algebra.adjoin_le (fun _ ⟨j,e⟩ => e ▸ hvars j)
  apply top_unique
  intro a _
  obtain ⟨v,rfl⟩ := hφ a
  exact hle (Algebra.mem_top (x := v))

theorem residual_centre {K : Type} [Field K] (b : SlopeCentre) (p : ℕ → K) (z : K) :
    residualPoint b p z (slopeCoordinate b)=1 := by
  change slopeResidualMap b p (slopePoint b _ _ _ (slopeCoordinate b))=1
  rw [slopePoint_at_centre,map_one]

private theorem multiplier_annihilates {A : Type} [CommRing A] [Algebra ℚ A] (σ : ℂ →+* A) (k : Constants ℂ)
    (q : Fin 3 → A) (s z : A) (v : Fin 5 → A) (c h : A) (hc : IsUnit c) (hh : v 4=c*h)
    (h0 : q 0=1) (hinv : s*(q 1*q 2)=1) (hr : ∀ i : Fin 9, equation σ k q s z v (.inl i)=0) (l : Fin 5) :
    h*equation σ k q s z v (.inr l)=0 := by
  have H := h_times_correction σ k q h0 s z hinv v hr l
  rw [hh,mul_assoc] at H
  exact hc.mul_right_eq_zero.mp H

private theorem equations_after_kill {K A C : Type} [Field K] [CommRing A] [Algebra K A] [Algebra ℚ A]
    [CommRing C] [Algebra K C] [Algebra ℚ C] (π : A →ₐ[K] C) (σ : ℂ →+* K) (k : Constants ℂ)
    (q : Fin 3 → K) (s z : K) (v : Fin 5 → A) (h c : A) (hk : IsUnit c) (hh : v 4=c*h)
    (h0 : q 0=1) (hinv : s*(q 1*q 2)=1)
    (hr : ∀ i : Fin 9, equation ((algebraMap K A).comp σ) k (algebraMap K A ∘ q)
      (algebraMap K A s) (algebraMap K A z) v (.inl i)=0)
    (hkill : ∀ a, h*a=0 → π a=0) : ∀ j, equation ((algebraMap K C).comp σ) k (algebraMap K C ∘ q)
      (algebraMap K C s) (algebraMap K C z) (π ∘ v) j=0 := by
  let α := algebraMap K A
  let e (j) := equation (α.comp σ) k (α ∘ q) (α s) (α z) v j
  have hi : α s*((α ∘ q) 1*(α ∘ q) 2)=1 := by
    simpa only [map_mul,map_one,Function.comp_apply] using congrArg α hinv
  intro j
  have H : π (e j)=0 := by
    cases j with
    | inl i => exact (congrArg π (hr i)).trans (map_zero π)
    | inr l => exact hkill _ (multiplier_annihilates _ k _ _ _ _ _ _ hk hh
        ((congrArg α h0).trans (map_one α)) hi hr l)
  have he := (equation_map π.toRingHom (α.comp σ) k (α ∘ q) (α s) (α z) v j).symm.trans H
  have hσ : π.toRingHom.comp (α.comp σ) = (algebraMap K C).comp σ := RingHom.ext (fun r => π.commutes (σ r))
  have hq : π.toRingHom ∘ α ∘ q = algebraMap K C ∘ q := funext (fun i => π.commutes (q i))
  have hs : π.toRingHom (α s) = algebraMap K C s := π.commutes s
  have hz : π.toRingHom (α z) = algebraMap K C z := π.commutes z
  rwa [hσ,hq,hs,hz] at he

-- Two successive quotients carry several definitionally equal scalar actions.
set_option maxHeartbeats 900000 in
theorem residual_equations {K : Type} [Field K] [CharZero K] (σ : ℂ →+* K) (k : Constants ℂ) (hd : k.dl=1)
    (q : Fin 3 → K) (z s : K) (hz : z≠0) (hq : ∀ j, q j≠0) (h0 : q 0=1) (hinv : s*(q 1*q 2)=1)
    (b : SlopeCentre) (hc : ∀ i, branchSourceCheck b i=true) :
    let P := branchParams σ k q z
    let α := algebraMap K (BranchResidual b P)
    ∀ j, equation (α.comp σ) k (α ∘ q) (α s) (α z) (residualPoint b P z) j = 0 := by
  dsimp only
  let P := branchParams σ k q z
  let v := slopeJetPoint b P z
  let T := BranchT b P
  let π := slopeResidualMap b P
  let α : K →+* T := algebraMap K (BranchT (K := K) b P)
  let B := branchScale P
  have hB : B≠0 := pow_ne_zero 4 (mul_ne_zero (mul_ne_zero (div_ne_zero (hq 0) hz) (div_ne_zero (hq 1) hz)) (div_ne_zero (hq 2) hz))
  have hsc : IsUnit (α (z⁻¹*B*B)) := (isUnit_iff_ne_zero.mpr (mul_ne_zero (mul_ne_zero (inv_ne_zero hz) hB) hB)).map α
  have hh : v 4 = α (z⁻¹*B*B)*branchH b P := by
    change slopePoint b _ _ _ 4=_
    rw [point_coords (K := K) (A := BranchT b P) b P z (slopeJetMap b P)]
    cases b <;> rfl
  apply equations_after_kill (A := T) (C := BranchResidual b P) π σ k q s z v (branchH b P) _ hsc hh h0 hinv
  · exact branch_generic_rows σ k hd q z hz b hc
  · intro a h
    exact Ideal.Quotient.eq_zero_iff_mem.mpr h

end
end QS.NineRowsGenericFibreProof
