module

public import QS.Proofs.NineRowsGenericFibreLocalMoments
public import Mathlib.RingTheory.Adjoin.Basic
import Mathlib.LinearAlgebra.Dimension.Free

/-! M165 C3–C4. After any scalar extension, the dehomogenized chart
algebra of the fourteen forms has dimension at most seven. -/

public section
namespace QS.NineRowsGenericFibreProof
open Cert
noncomputable section

theorem dimension_of_reader {K B A : Type} [Field K] [Algebra ℚ K] [CommRing B] [Algebra ℚ B]
    [Module.Finite ℚ B] [CommRing A] [Algebra K A] [Algebra ℚ A] [IsScalarTower ℚ K A]
    (f : B →ₗ[ℚ] A) (h1 : f 1 = 1) (x : Fin 5 → A) (c : Fin 5 → B)
    (hc : ∀ j t, f (c j*t) = x j*f t) (hx : Algebra.adjoin K (Set.range x) = ⊤) :
    Module.finrank K A ≤ Module.finrank ℚ B := by
  classical
  let b := Module.finBasis ℚ B
  let S := Submodule.span K (Set.range fun j => f (b j))
  have hsub : (⊤ : Submodule ℚ B) ≤ (S.restrictScalars ℚ).comap f := by
    rw [← b.span_eq]
    exact Submodule.span_le.mpr (fun _ ⟨j,e⟩ => e ▸ Submodule.subset_span ⟨j,rfl⟩)
  have hmem (t : B) : f t ∈ S := hsub (Submodule.mem_top (x := t))
  have hgen (j : Fin 5) (t : A) (ht : t ∈ S) : x j*t ∈ S := by
    induction ht using Submodule.span_induction with
    | mem a ha => obtain ⟨i,rfl⟩ := ha; rw [← hc]; exact hmem _
    | zero => rw [mul_zero]; exact S.zero_mem
    | add a b _ _ ha hb => rw [mul_add]; exact S.add_mem ha hb
    | smul r a _ ha => rw [mul_smul_comm]; exact S.smul_mem r ha
  have all (a : A) (ha : a ∈ Algebra.adjoin K (Set.range x)) : ∀ t ∈ S, a*t ∈ S := by
    induction ha using Algebra.adjoin_induction with
    | mem a ha => obtain ⟨j,rfl⟩ := ha; exact hgen j
    | algebraMap r => intro t ht; rw [← Algebra.smul_def]; exact S.smul_mem r ht
    | add a b _ _ ha hb => intro t ht; rw [add_mul]; exact S.add_mem (ha t ht) (hb t ht)
    | mul a b _ _ ha hb => intro t ht; rw [mul_assoc]; exact ha _ (hb t ht)
  have hS : S = ⊤ := by
    apply top_unique
    intro a _
    have ha : a ∈ Algebra.adjoin K (Set.range x) := by rw [hx]; exact Algebra.mem_top
    simpa only [h1,mul_one] using all a ha _ (hmem 1)
  simpa only [Fintype.card_fin] using finrank_le_of_span_eq_top (v := fun j => f (b j)) hS

theorem chart_length_upper {K A : Type} [Field K] [Algebra ℚ K] [CommRing A] [Algebra K A]
    [Algebra ℚ A] [IsScalarTower ℚ K A] (d : Direction) (x : ℕ → A)
    (hz : ∀ p ∈ d.full, Cert.eval x p.2 = 0) (i : Fin 3) (hi : x (centreOf i).index = 1)
    (hx : Algebra.adjoin K (Set.range (fun j : Fin 5 => x j)) = ⊤) : Module.finrank K A ≤ 7 := by
  obtain ⟨f,h1,hc⟩ := chart_reader d x hz i hi
  letI := finiteClosed d (centreOf i)
  have h := dimension_of_reader (K := K) (B := ClosedAlgebra d (centreOf i) ℚ) (A := A) f h1 (fun j => x j) (fun j => closedImage d (centreOf i) ℚ j) hc hx
  rwa [closed_dim d i] at h

end
end QS.NineRowsGenericFibreProof
