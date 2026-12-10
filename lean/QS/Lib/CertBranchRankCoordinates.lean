module

public import QS.Lib.CertBranchRankCodes
public import Mathlib.RingTheory.MvPolynomial.Ideal
public import Mathlib.LinearAlgebra.StdBasis
public import Mathlib.LinearAlgebra.Dimension.RankNullity

public section
namespace QS.Cert.BranchRank
open MvPolynomial
noncomputable section

abbrev jetModulus (K : Type) [Field K] (e : ℕ) := idealOfVars (Fin 3) K ^ (e+1)

variable (K : Type) [Field K] {e : ℕ}

private def coeffMap (e : ℕ) : MvPolynomial (Fin 3) K →ₗ[K] (Col e → K) :=
  LinearMap.pi fun j => lcoeff K (colExp j)

private def coords (he : e < 256) : JetRing K e →ₗ[K] (Col e → K) :=
  ((jetModulus K e).restrictScalars K).liftQ (coeffMap K e) (by
    intro p hp
    ext j
    exact (mem_pow_idealOfVars_iff' _ _).mp hp _ (by have := col_degree he j; omega))

private theorem coords_mk (he : e < 256) (p : MvPolynomial (Fin 3) K) (j : Col e) :
    coords K he (Ideal.Quotient.mk _ p) j = p.coeff (colExp j) := rfl

private theorem coords_inj (he : e < 256) : Function.Injective (coords K he) := by
  intro x y h
  obtain ⟨p,rfl⟩ := Ideal.Quotient.mk_surjective x
  obtain ⟨q,rfl⟩ := Ideal.Quotient.mk_surjective y
  apply Ideal.Quotient.eq.mpr
  apply (mem_pow_idealOfVars_iff' _ _).mpr
  intro a ha
  obtain ⟨j,rfl⟩ := colExp_surj he (by omega : a.degree ≤ e)
  exact sub_eq_zero.mpr (congrFun h j)

private theorem coords_surj (he : e < 256) : Function.Surjective (coords K he) := by
  classical
  intro v
  refine ⟨Ideal.Quotient.mk _ (∑ j : Col e, monomial (colExp j) (v j)), ?_⟩
  ext i
  rw [coords_mk, coeff_sum]
  simp [coeff_monomial, (colExp_injective he).eq_iff]

/-- Coordinates in the stored column order, on the actual quotient algebra. -/
def coordEquiv (he : e < 256) : JetRing K e ≃ₗ[K] (Col e → K) :=
  LinearEquiv.ofBijective (coords K he) ⟨coords_inj K he,coords_surj K he⟩

theorem coordEquiv_mk (he : e < 256) (p : MvPolynomial (Fin 3) K) (j : Col e) :
    coordEquiv K he (Ideal.Quotient.mk _ p) j = p.coeff (colExp j) := coords_mk K he p j

@[expose] def jetMono (j : Col e) : JetRing K e :=
  Ideal.Quotient.mk _ (monomial (colExp j) 1)

@[expose] def jetBasis (he : e < 256) : Module.Basis (Col e) K (JetRing K e) :=
  (Pi.basisFun K (Col e)).map (coordEquiv K he).symm

theorem jetBasis_apply (he : e < 256) (j : Col e) : jetBasis K he j = jetMono K j := by
  classical
  apply (coordEquiv K he).injective
  ext i
  simp [jetBasis, jetMono, coordEquiv_mk, Pi.single_apply, coeff_monomial,
    (colExp_injective he).eq_iff, eq_comm]

theorem span_jetMonos (he : e < 256) : Submodule.span K (Set.range (jetMono K (e := e))) = ⊤ := by
  simpa only [show jetMono K (e := e) = ⇑(jetBasis K he) from funext (fun j => (jetBasis_apply K he j).symm)] using
    (jetBasis K he).span_eq

theorem jet_quotient_dimension (he : e < 256) (J : Ideal (JetRing K e)) :
    Module.finrank K (JetRing K e ⧸ J) + Module.finrank K J = (e+3).choose 3 := by
  let _ : Module.Finite K (JetRing K e) := Module.Finite.of_basis (jetBasis K he)
  exact ((J.restrictScalars K).finrank_quotient_add_finrank).trans
    ((Module.finrank_eq_card_basis (jetBasis K he)).trans (card_columns he))

end
end QS.Cert.BranchRank
