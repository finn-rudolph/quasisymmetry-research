module

public import QS.Proofs.NineRowsGenericFibreC5Minor
public import QS.Lib.NineRowsGenericFibreJetMeaning
import QS.Lib.CertTable

/-! The C5 four-jet with its h-annihilator removed. Its dimension is
at least seven at every characteristic-zero specialization on tcd ≠ 0. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.BranchRank MvPolynomial
noncomputable section

def killBy {A : Type} [CommRing A] (h : A) : Ideal A where
  carrier := {a | h*a=0}
  add_mem' := by intro a b ha hb; change h*a=0 at ha; change h*b=0 at hb; change h*(a+b)=0; rw [mul_add,ha,hb,add_zero]
  zero_mem' := mul_zero _
  smul_mem' := by intro c a ha; change h*a=0 at ha; change h*(c*a)=0; rw [mul_left_comm,ha,mul_zero]

theorem residual_length {K A : Type} [Field K] [CommRing A] [Algebra K A] [Module.Finite K A] (h : A) :
    Module.finrank K (A ⧸ killBy h) = Module.finrank K (Ideal.span {h} : Ideal A) := by
  let f := LinearMap.mulLeft K h
  have hk : (killBy h).restrictScalars K = LinearMap.ker f := by ext; rfl
  have hr : LinearMap.range f = (Ideal.span {h}).restrictScalars K := by
    ext a
    rw [Submodule.restrictScalars_mem,Ideal.mem_span_singleton]
    exact ⟨fun ⟨b,hb⟩ => ⟨b,hb.symm⟩,fun ⟨b,hb⟩ => ⟨b,hb.symm⟩⟩
  have H := f.quotKerEquivRange.finrank_eq
  rw [← hk,hr] at H
  exact H

abbrev BranchT {K : Type} [Field K] (b : SlopeCentre) (x : ℕ → K) := JetRing K 4 ⧸ jetIdeal x 4 (branchJets b)

def branchH {K : Type} [Field K] (b : SlopeCentre) (x : ℕ → K) : BranchT b x :=
  Ideal.Quotient.mk _ (jetX K 4 2)

abbrev BranchResidual {K : Type} [Field K] (b : SlopeCentre) (x : ℕ → K) := (BranchT b x) ⧸ killBy (branchH b x)

theorem finiteBranchT {K : Type} [Field K] (b : SlopeCentre) (x : ℕ → K) : Module.Finite K (BranchT b x) := by
  letI := Module.Finite.of_basis (jetBasis K (by decide : 4<256))
  exact Module.Finite.of_surjective (Ideal.Quotient.mkₐ K _).toLinearMap Ideal.Quotient.mk_surjective

theorem finiteBranchResidual {K : Type} [Field K] (b : SlopeCentre) (x : ℕ → K) : Module.Finite K (BranchResidual b x) := by
  letI := finiteBranchT b x
  exact Module.Finite.of_surjective (Ideal.Quotient.mkₐ K _).toLinearMap Ideal.Quotient.mk_surjective

theorem jetIdeal_append {K : Type} [Field K] (x : ℕ → K) (n : ℕ) (fs : List Jet) (f : Jet) :
    jetIdeal x n (fs ++ [f]) = jetIdeal x n fs ⊔ Ideal.span {jetElement x n f} := by
  let g := jetElement x n
  change Ideal.span (g '' {j | j ∈ fs ++ [f]}) = Ideal.span (g '' {j | j ∈ fs}) ⊔ Ideal.span {g f}
  have he : {j | j ∈ fs ++ [f]} = {j | j ∈ fs} ∪ {f} := by ext; simp [or_comm]
  rw [he,Set.image_union,Set.image_singleton,Ideal.span_union]

theorem hJet_value {K : Type} [Field K] (x : ℕ → K) : jetElement x 4 hJet = jetX K 4 2 := by
  have hm : mono (localVar K) 65536 = localVar K 2 := mono_unit _ 2
  simp [jetElement,hJet,numerator,hm,eval_cons,eval_nil,mono_zero,jetX]

private theorem double_quot_dimension {K A : Type} [Field K] [CommRing A] [Algebra K A] (I J : Ideal A) :
    Module.finrank K ((A ⧸ I) ⧸ J.map (Ideal.Quotient.mkₐ K I)) = Module.finrank K (A ⧸ (I ⊔ J)) :=
  (DoubleQuot.quotQuotEquivQuotSupₐ K I J).toLinearEquiv.finrank_eq

theorem branch_residual_lower {K : Type} [Field K] [CharZero K] (b : SlopeCentre) (x : ℕ → K)
    (ht : x 0 ≠ 0) (hc : x 1 ≠ 0) (hd : x 2 ≠ 0) : 7 ≤ Module.finrank K (BranchResidual b x) := by
  letI := finiteBranchT b x
  rw [residual_length]
  apply branch_h_length
  · have he : (branchCert b 0).generators = branchJets b := by cases b <;> rfl
    have H := branch_jet_lower b 0 K x
    rw [he] at H
    exact H
  · let I := jetIdeal x 4 (branchJets b)
    let J : Ideal (JetRing K 4) := Ideal.span {jetX K 4 2}
    have hm : J.map (Ideal.Quotient.mkₐ K I) = Ideal.span {branchH b x} := by
      rw [show J = Ideal.span {jetX K 4 2} from rfl,Ideal.map_span,Set.image_singleton]
      rfl
    have H := double_quot_dimension (K := K) I J
    rw [hm] at H
    rw [H]
    have hJ : jetIdeal x 4 (modHCert b).generators = I ⊔ J := by
      rw [show (modHCert b).generators = branchJets b ++ [hJet] from rfl,jetIdeal_append,hJet_value]
    rw [← hJ]
    exact branch_mod_h_upper b x ht hc hd

end
end QS.NineRowsGenericFibreProof
