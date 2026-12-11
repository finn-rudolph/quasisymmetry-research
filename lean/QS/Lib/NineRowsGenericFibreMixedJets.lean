module

public import QS.Lib.NineRowsGenericFibreFilteredProduct
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.FinCases

/-! Read a parameter-polynomial jet in a single packed alphabet, with
the three local variables in its low bytes and the parameters above them. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading Cert Cert.Place Cert.BranchRank MvPolynomial
noncomputable section

def mixedPoint {K : Type} [Field K] (p : ℕ → K) (n : ℕ) (j : ℕ) : JetRing K n :=
  if j<3 then jetX K n j else algebraMap K _ (p (j-3))

def mixedIdeal (K : Type) [Field K] (n : ℕ) : Ideal (JetRing K n) :=
  (idealOfVars (Fin 3) K).map (Ideal.Quotient.mk (jetModulus K n))

theorem mixedIdeal_power (K : Type) [Field K] (n : ℕ) : (mixedIdeal K n)^(n+1) = ⊥ := by
  rw [mixedIdeal,← Ideal.map_pow,Ideal.map_quotient_self]

theorem mixed_mem {K : Type} [Field K] (p : ℕ → K) (n : ℕ) (j : ℕ) (hj : j<3) :
    mixedPoint p n j ∈ mixedIdeal K n := by
  rw [mixedPoint,if_pos hj]
  apply Ideal.mem_map_of_mem
  change localVar K j ∈ idealOfVars (Fin 3) K
  rw [localVar,dif_pos hj,idealOfVars]
  exact Ideal.subset_span ⟨_,rfl⟩

def mixed_rep {K : Type} [Field K] [CharZero K] (p : ℕ → K) (n : ℕ) :
    (filteredOps localDegree n).Represents (JetRing K n) :=
  filteredRep (mixedPoint p n) localDegree n (local_cut _ (mixedIdeal K n) n (mixed_mem p n) (mixedIdeal_power K n))

def mixedTerms (f : Jet) : CPoly := f.terms.flatMap fun t => t.2.map fun v => (v.1,t.1+256^3*v.2)

def mixedJet (f : Jet) : Place.Poly := ⟨(sortedPoly (mixedTerms f)).num,f.den⟩

theorem mixed_local {K : Type} [Field K] (p : ℕ → K) (n : ℕ) {m : ℕ} (hm : m < 256^3) :
    mono (mixedPoint p n) m = Ideal.Quotient.mk _ (mono (localVar K) m) := by
  let π := Ideal.Quotient.mk (jetModulus K n)
  have he (k : ℕ) : π (mono (localVar K) k) = mono (jetX K n) k := by simp [π,mono,jetX]
  rw [he,mono_fin _ hm,mono_fin _ hm]
  exact Finset.prod_congr rfl (fun j _ => by rw [mixedPoint,if_pos j.isLt])

theorem mixed_term {K : Type} [Field K] (p : ℕ → K) (n : ℕ) (m k : ℕ) (hm : m < 256^3) :
    mono (mixedPoint p n) (m+256^3*k) = Ideal.Quotient.mk _ (mono (localVar K) m) * algebraMap K _ (mono p k) := by
  rw [mono_append_code _ _ _ _ hm,mixed_local _ _ hm]
  have he : (fun j => mixedPoint p n (j+3)) = algebraMap K (JetRing K n) ∘ p := by
    funext j; simp [mixedPoint,show ¬ j+3<3 by omega]
  rw [he]; simp [mono,Function.comp_def]

theorem mixedJet_value {K : Type} [Field K] [CharZero K] (p : ℕ → K) (n : ℕ) (f : Jet)
    (hf : ∀ t ∈ f.terms, t.1 < 256^3) : (mixedJet f).qeval (mixedPoint p n) = jetElement p n f := by
  let x := mixedPoint p n
  let π := Ideal.Quotient.mk (jetModulus K n)
  let σ := algebraMap K (JetRing K n)
  have hσ (r : K) : π (C r) = σ r := rfl
  have hq (v : ℚ) : algebraMap ℚ (JetRing K n) v = σ (algebraMap ℚ K v) :=
    DFunLike.congr_fun (Subsingleton.elim (algebraMap ℚ (JetRing K n)) (σ.comp (algebraMap ℚ K))) v
  have hsort (q : CPoly) : Cert.eval x (sortedPoly q).num = Cert.eval x q := by
    simpa only [Poly.qeval,show (sortedPoly q).den=1 from rfl,Nat.cast_one,div_one,map_one,one_mul] using sortedPoly_value x q
  have hnum : Cert.eval x (mixedTerms f) = π (numerator p f.terms) := by
    have hflat {ι γ : Type} (l : List ι) (g : ι → List γ) (v : γ → JetRing K n) :
        ((l.flatMap g).map v).sum = (l.map (fun t => ((g t).map v).sum)).sum := by
      induction l with
      | nil => rfl
      | cons t l ih => simp [List.flatMap_cons,List.sum_append,ih]
    unfold mixedTerms Cert.eval numerator
    rw [hflat,map_list_sum]
    simp only [List.map_map,Function.comp_def]
    congr 1
    apply List.map_congr_left
    intro t ht
    rw [map_mul,hσ,Cert.eval,map_list_sum,← List.sum_map_mul_right]
    simp only [List.map_map,Function.comp_def]
    congr 1
    apply List.map_congr_left
    intro v _
    rw [mixed_term _ _ _ _ (hf _ ht),map_mul,map_intCast]
    ring
  change algebraMap ℚ (JetRing K n) (1/(f.den : ℚ))*Cert.eval x (sortedPoly (mixedTerms f)).num = π (C _*_)
  rw [hsort,hnum,map_mul,hσ,hq]
  congr 1
  rw [map_div₀,map_one,map_natCast,one_div]

theorem mixedJet_in_ideal {K : Type} [Field K] [CharZero K] (p : ℕ → K) (n : ℕ) (f : Jet)
    (hc : ∀ t ∈ f.terms, t.1 < 256^3 ∧ 0 < localDegree t.1) : jetElement p n f ∈ mixedIdeal K n := by
  let π := Ideal.Quotient.mk (jetModulus K n)
  change π (C _*_) ∈ _
  rw [map_mul]
  apply Ideal.mul_mem_left
  simp only [numerator,map_list_sum,List.map_map,Function.comp_def]
  apply (mixedIdeal K n).list_sum_mem
  intro a ha
  obtain ⟨t,ht,rfl⟩ := List.mem_map.mp ha
  rw [map_mul,← mixed_local p n (hc t ht).1]
  apply Ideal.mul_mem_left
  have H := mono_in_idealPower _ _ (mixed_mem p n) t.1
  exact Ideal.pow_le_self (Nat.ne_of_gt (hc t ht).2) H

end
end QS.NineRowsGenericFibreProof
