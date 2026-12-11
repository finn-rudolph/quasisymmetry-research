module

public import QS.Proofs.NineRowsGenericFibreClosedChecks
public import QS.Lib.NineRowsGenericFibreMoments
public import QS.Proofs.NineRowsGenericFibreC3
import QS.Lib.CertElimUniversal
import Mathlib.LinearAlgebra.Dimension.Free
import Mathlib.Tactic.FinCases

/-! The degree-ten moments map onto the three verified closed jet algebras.
Their dimensions exhaust the Macaulay bound, so any degree-ten equation
holding on those algebras holds at every solution to the corrected forms. -/

public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.BranchRank
noncomputable section

def centreOf : Fin 3 → Centre := ![.u,.v,.q]
abbrev AllJets (d : Direction) := (j : Fin 3) → ClosedAlgebra d (centreOf j) ℚ

theorem centre_order (b : Centre) : b.order ≤ 4 := by cases b <;> decide

private theorem jet_monomial (K : Type) [Field K] (b : Centre) (j : Col b.order) :
    mono (jetX K b.order) j.val = jetMono K j := by
  have h := (col_bounds (lt_of_le_of_lt (centre_order b) (by decide)) (List.mem_toFinset.mp j.property)).1
  let π := Ideal.Quotient.mk (jetModulus K b.order)
  have hm : π (mono (localVar K) j.val) = mono (jetX K b.order) j.val := by simp [π,mono,jetX]
  rw [← hm]
  congr 1
  rw [mono_fin _ h,MvPolynomial.monomial_eq,map_one,one_mul,Finsupp.prod_fintype _ _ (by simp)]
  apply Finset.prod_congr rfl
  intro i _
  simp [localVar,i.isLt,colExp,Place.codeExps]

private theorem read_pad (d : Direction) (b : Centre) (j : Col b.order) :
    mono (closedImage d b ℚ) (pad b j.val) = Ideal.Quotient.mk _ (jetMono ℚ j) := by
  let π := Ideal.Quotient.mk (jetIdeal (fun _ => (0:ℚ)) b.order (closedCertificate d b).generators)
  have hm (m : ℕ) : mono (closedImage d b ℚ) m = π (mono (closedPoint d b ℚ) m) := by simp [π,mono,closedImage]
  have hj := List.mem_toFinset.mp j.property
  have hb := (col_bounds (lt_of_le_of_lt (centre_order b) (by decide)) hj).1
  rw [hm,← jet_monomial ℚ b j]
  congr 1
  rw [mono_pad _ hj,Fin.prod_univ_five,mono_fin _ hb,Fin.prod_univ_three]
  cases b <;> simp [padExp,closedPoint,chartSlots,Centre.lift,Matrix.cons_val]

private theorem read_other_pad (d : Direction) (b b' : Centre) (hbb : b ≠ b') (j : Col b.order) :
    mono (closedImage d b' ℚ) (pad b j.val) = 0 := by
  let π := Ideal.Quotient.mk (jetIdeal (fun _ => (0:ℚ)) b'.order (closedCertificate d b').generators)
  have hm (m : ℕ) : mono (closedImage d b' ℚ) m = π (mono (closedPoint d b' ℚ) m) := by simp [π,mono,closedImage]
  have hj := List.mem_toFinset.mp j.property
  have hd := (col_bounds (lt_of_le_of_lt (centre_order b) (by decide)) hj).2
  have hpow (i : Fin 3) := jetX_pow ℚ b'.order i (10-localDegree j.val)
    (by have := centre_order b; have := centre_order b'; omega)
  rw [hm,← map_zero π,mono_pad _ hj,Fin.prod_univ_five]
  congr 1
  have hu := hpow 0
  have hv := hpow 1
  cases b <;> cases b' <;> first | contradiction | simp [padExp,closedPoint,chartSlots,Centre.lift,Matrix.cons_val] at hu hv ⊢ <;> simp_all

instance finiteClosed (d : Direction) (b : Centre) : Module.Finite ℚ (ClosedAlgebra d b ℚ) := by
  letI : Module.Finite ℚ (JetRing ℚ b.order) := Module.Finite.of_basis (jetBasis ℚ (lt_of_le_of_lt (centre_order b) (by decide)))
  exact Module.Finite.of_surjective (Ideal.Quotient.mkₐ ℚ _).toLinearMap (Ideal.Quotient.mk_surjective)

theorem allJets_lower (d : Direction) : 21 ≤ Module.finrank ℚ (AllJets d) := by
  letI (j : Fin 3) : Module.Free ℚ (ClosedAlgebra d (centreOf j) ℚ) := Module.Free.of_divisionRing ℚ _
  rw [Module.finrank_pi_fintype,Fin.sum_univ_three]
  have hu := closed_jet_lower d (centreOf 0) ℚ
  have hv := closed_jet_lower d (centreOf 1) ℚ
  have hq := closed_jet_lower d (centreOf 2) ℚ
  omega

def allJetPoint (d : Direction) (n : ℕ) : AllJets d := fun j => closedImage d (centreOf j) ℚ n

theorem map_mono' {A B : Type*} [CommMonoid A] [CommMonoid B] (φ : A →* B) (x : ℕ → A) (m : ℕ) :
    φ (mono x m) = mono (φ ∘ x) m := by simp [mono,Function.comp_def]

theorem moment_pad (d : Direction) (k : Fin 3) (m : Col (centreOf k).order) :
    mono (allJetPoint d) (pad (centreOf k) m.val) = Pi.single k (Ideal.Quotient.mk _ (jetMono ℚ m)) := by
  funext j
  change (Pi.evalMonoidHom _ j) (mono (allJetPoint d) _) = _
  rw [map_mono' (Pi.evalMonoidHom _ j) (allJetPoint d)]
  by_cases hj : j = k
  · subst j
    rw [Pi.single_eq_same]
    exact read_pad d (centreOf k) m
  · rw [Pi.single_eq_of_ne hj]
    apply read_other_pad
    intro he
    fin_cases k <;> fin_cases j <;> first | contradiction | cases he

end
end QS.NineRowsGenericFibreProof
