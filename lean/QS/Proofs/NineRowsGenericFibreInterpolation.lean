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

@[expose] def centreOf : Fin 3 → Centre := ![.u,.v,.q]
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

theorem finiteClosed (d : Direction) (b : Centre) : Module.Finite ℚ (ClosedAlgebra d b ℚ) := by
  letI : Module.Finite ℚ (JetRing ℚ b.order) := Module.Finite.of_basis (jetBasis ℚ (lt_of_le_of_lt (centre_order b) (by decide)))
  exact Module.Finite.of_surjective (Ideal.Quotient.mkₐ ℚ _).toLinearMap (Ideal.Quotient.mk_surjective)

theorem allJets_lower (d : Direction) : 21 ≤ Module.finrank ℚ (AllJets d) := by
  letI (j : Fin 3) : Module.Finite ℚ (ClosedAlgebra d (centreOf j) ℚ) := finiteClosed d (centreOf j)
  letI (j : Fin 3) : Module.Free ℚ (ClosedAlgebra d (centreOf j) ℚ) := Module.Free.of_divisionRing ℚ _
  rw [Module.finrank_pi_fintype,Fin.sum_univ_three]
  have hu := closed_jet_lower d (centreOf 0) ℚ
  have hv := closed_jet_lower d (centreOf 1) ℚ
  have hq := closed_jet_lower d (centreOf 2) ℚ
  exact Nat.add_le_add (Nat.add_le_add hu hv) hq

@[expose] def allJetPoint (d : Direction) (n : ℕ) : AllJets d := fun j => closedImage d (centreOf j) ℚ n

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

@[expose] def closedWeights : List ℕ := [1,1,1,2,1]
abbrev moments {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) := columnSpan x closedWeights 10

theorem mem_moments {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) {m : ℕ}
    (hm : m ∈ Macaulay.columns closedWeights 10) : mono x m ∈ moments x := by
  let k : Fin (Macaulay.columns closedWeights 10).length := ⟨_,List.idxOf_lt_length_of_mem hm⟩
  exact Submodule.subset_span ⟨k,congrArg (mono x) (List.getElem_idxOf k.isLt)⟩

theorem spans_all_jets (d : Direction) : moments (allJetPoint d) = ⊤ := by
  classical
  let S := moments (allJetPoint d)
  have incl (j : Fin 3) (a : ClosedAlgebra d (centreOf j) ℚ) : Pi.single j a ∈ S := by
    let b := centreOf j
    let J := jetIdeal (fun _ => (0:ℚ)) b.order (closedCertificate d b).generators
    let f := (LinearMap.single ℚ (fun j => ClosedAlgebra d (centreOf j) ℚ) j).comp (Ideal.Quotient.mkₐ ℚ J).toLinearMap
    have hle : Submodule.span ℚ (Set.range (jetMono ℚ (e := b.order))) ≤ S.comap f := by
      apply Submodule.span_le.mpr
      rintro _ ⟨k,rfl⟩
      change Pi.single j (Ideal.Quotient.mk J (jetMono ℚ k)) ∈ S
      rw [← moment_pad d j k]
      exact mem_moments _ (pad_mem (List.mem_toFinset.mp k.property))
    rw [span_jetMonos ℚ (lt_of_le_of_lt (centre_order b) (by decide))] at hle
    obtain ⟨v,rfl⟩ := Ideal.Quotient.mk_surjective a
    exact hle (Submodule.mem_top (x := v))
  apply top_unique
  intro x _
  rw [← Finset.univ_sum_single x]
  exact S.sum_mem (fun j _ => incl j (x j))

private theorem map_certificate {A B : Type*} [CommRing A] [CommRing B] (f : A →+* B)
    (x : ℕ → A) (p : CPoly) : f (Cert.eval x p) = Cert.eval (f ∘ x) p := by
  simp [Cert.eval,mono,map_list_sum,List.map_map,Function.comp_def]

private theorem pair_value {A B : Type*} [CommRing A] [CommRing B] (x : ℕ → A) (y : ℕ → B) (p : CPoly) :
    Cert.eval (fun n => (x n,y n)) p = (Cert.eval x p,Cert.eval y p) := by
  apply Prod.ext
  · exact map_certificate (RingHom.fst A B) (fun n => (x n,y n)) p
  · exact map_certificate (RingHom.snd A B) (fun n => (x n,y n)) p

theorem pair_monomial {A B : Type*} [CommMonoid A] [CommMonoid B] (x : ℕ → A) (y : ℕ → B) (m : ℕ) :
    mono (fun n => (x n,y n)) m = (mono x m,mono y m) := by
  apply Prod.ext
  · exact map_mono' (MonoidHom.fst A B) (fun n => (x n,y n)) m
  · exact map_mono' (MonoidHom.snd A B) (fun n => (x n,y n)) m

private theorem pi_value {ι : Type} {A : ι → Type} [∀ i, CommRing (A i)] (x : (i : ι) → ℕ → A i)
    (p : CPoly) (j : ι) : Cert.eval (fun n i => x i n) p j = Cert.eval (x j) p :=
  map_certificate (A := (i : ι) → A i) (B := A j) (Pi.evalRingHom A j) (fun n i => x i n) p

private theorem range_fst {A B I : Type*} [CommRing A] [CommRing B] [Algebra ℚ A] [Algebra ℚ B]
    (v : I → A × B) (w : I → A) (hv : ∀ j, (v j).1 = w j)
    (hw : Submodule.span ℚ (Set.range w) = ⊤) :
    LinearMap.range ((LinearMap.fst ℚ A B).comp (Submodule.span ℚ (Set.range v)).subtype) = ⊤ := by
  apply top_unique
  rw [← hw]
  apply Submodule.span_le.mpr
  rintro _ ⟨j,rfl⟩
  exact ⟨⟨v j,Submodule.subset_span ⟨j,rfl⟩⟩,hv j⟩

theorem jets_are_zeros (d : Direction) (p : ℕ × CPoly) (hp : p ∈ d.full) : Cert.eval (allJetPoint d) p.2 = 0 := by
  obtain ⟨k,hk,rfl⟩ := List.getElem_of_mem hp
  let i : Fin 14 := ⟨k,by rw [← d.full_length]; exact hk⟩
  funext j
  refine (pi_value (fun j => closedImage d (centreOf j) ℚ) d.full[k].2 j).trans ?_
  change Cert.eval (closedImage d (centreOf j) ℚ) _ = 0
  have h := closed_full_vanish d (centreOf j) ℚ i
  simpa only [Direction.fullAt,List.getD,i,List.getElem?_eq_getElem hk,Option.getD_some] using h

theorem projected_moments_surjective {B A : Type} [CommRing B] [CommRing A] [Algebra ℚ B] [Algebra ℚ A]
    (b : ℕ → B) (x : ℕ → A) (ws : List ℕ) (n : ℕ) (hb : columnSpan b ws n = ⊤) :
    LinearMap.range ((LinearMap.fst ℚ B A).comp (columnSpan (fun j => (b j,x j)) ws n).subtype) = ⊤ := by
  let c (j : Fin (Macaulay.columns ws n).length) := (Macaulay.columns ws n)[j]
  exact range_fst (fun j => mono (fun k => (b k,x k)) (c j)) (fun j => mono b (c j))
    (fun j => congrArg Prod.fst (pair_monomial b x (c j))) hb

theorem finite_columns {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (ws : List ℕ) (n : ℕ) :
    Module.Finite ℚ (columnSpan x ws n) :=
  Module.Finite.span_of_finite ℚ (Set.finite_range (fun j : Fin (Macaulay.columns ws n).length =>
    mono x ((Macaulay.columns ws n)[j])))

private theorem injective_projection {B A : Type} [CommRing B] [CommRing A] [Algebra ℚ B] [Algebra ℚ A]
    (b : ℕ → B) (x : ℕ → A) (ws : List ℕ) (n : ℕ)
    (hB : columnSpan b ws n = ⊤) (hQ : 21 ≤ Module.finrank ℚ B)
    (hT : Module.finrank ℚ (columnSpan (fun i => (b i,x i)) ws n) ≤ 21) :
    let T := columnSpan (fun i => (b i,x i)) ws n
    Function.Injective ((LinearMap.fst ℚ B A).comp T.subtype) := by
  let y (i : ℕ) := (b i,x i)
  let T := columnSpan y ws n
  let f := (LinearMap.fst ℚ B A).comp T.subtype
  letI := finite_columns y ws n
  have hr := projected_moments_surjective b x ws n hB
  have he := LinearMap.finrank_range_add_finrank_ker (K := ℚ) (V := T) (V₂ := B) f
  change LinearMap.range f = ⊤ at hr
  rw [hr,finrank_top] at he
  change Module.finrank ℚ T ≤ 21 at hT
  have hk : Module.finrank ℚ (LinearMap.ker f) = 0 := by omega
  exact LinearMap.ker_eq_bot.mp (Submodule.finrank_eq_zero.mp hk)

/-- Restricting a degree-ten moment of a second zero algebra to the
three closed jets detects equality. The second factor may be nonreduced. -/
theorem moments_injective {A : Type} [CommRing A] [Algebra ℚ A] (d : Direction) (x : ℕ → A)
    (hx : ∀ p ∈ d.full, Cert.eval x p.2 = 0) :
    let T := moments (fun n => (allJetPoint d n,x n))
    Function.Injective ((LinearMap.fst ℚ (AllJets d) A).comp T.subtype) := by
  apply injective_projection (allJetPoint d) x closedWeights 10 (spans_all_jets d) (allJets_lower d)
  apply c3_degree_ten d
  intro p hp
  rw [pair_value,jets_are_zeros d p hp,hx p hp]
  rfl

theorem transfer_monomial {A : Type} [CommRing A] [Algebra ℚ A] (d : Direction) (x : ℕ → A)
    (hx : ∀ p ∈ d.full, Cert.eval x p.2 = 0) {m : ℕ} (hm : m ∈ Macaulay.columns closedWeights 10)
    (hz : mono (allJetPoint d) m = 0) : mono x m = 0 := by
  let y (n : ℕ) := (allJetPoint d n,x n)
  let v : moments y := ⟨mono y m,mem_moments y hm⟩
  let f := (LinearMap.fst ℚ (AllJets d) A).comp (moments y).subtype
  have hv : f v = 0 := (congrArg Prod.fst (pair_monomial (allJetPoint d) x m)).trans hz
  have h := (moments_injective d x hx) (hv.trans (map_zero f).symm)
  exact (congrArg Prod.snd (pair_monomial (allJetPoint d) x m)).symm.trans (congrArg (fun a : moments y => a.val.2) h)

end
end QS.NineRowsGenericFibreProof
