module

public import QS.Lib.NineRowsGenericFibreJetOps
import Mathlib.Tactic.Ring

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place Cert.BranchRank MvPolynomial
noncomputable section

def jetElement {K : Type} [Field K] (x : ℕ → K) (n : ℕ) (f : Jet) : JetRing K n :=
  Ideal.Quotient.mk _ (C (f.den : K)⁻¹ * numerator x f.terms)

/-- A numerical jet can be read directly as a denominator and a single
integer coefficient for each local monomial. -/
def constantJet (f : Jet) : Bool :=
  f.terms.all fun t => t.2 == [((t.2.headD (0,0)).1,0)]

def jetAsPoly (f : Jet) : Place.Poly :=
  ⟨f.terms.map fun t => ((t.2.headD (0,0)).1,t.1),f.den⟩

theorem jetAsPoly_value (K : Type) [Field K] [CharZero K] (x : ℕ → K) (n : ℕ)
    (f : Jet) (hk : constantJet f = true) :
    (jetAsPoly f).qeval (jetX K n) = jetElement x n f := by
  let π := Ideal.Quotient.mk (jetModulus K n)
  let σ := π.comp C
  have hs (z : ℚ) : algebraMap ℚ (JetRing K n) z = σ (z : K) :=
    DFunLike.congr_fun (show algebraMap ℚ (JetRing K n) = σ.comp (algebraMap ℚ K) from Subsingleton.elim _ _) z
  have hmono (m : ℕ) : π (mono (localVar K) m) = mono (jetX K n) m := by simp [mono,jetX,π]
  have hval (t : ℕ × CPoly) (ht : t ∈ f.terms) :
      Cert.eval x t.2 = ((t.2.headD (0,0)).1 : K) := by
    have h := beq_iff_eq.mp (List.all_eq_true.mp hk t ht)
    conv_lhs => rw [h]
    simp only [eval_cons,eval_nil,mono_zero,mul_one,add_zero]
  have hnum : π (numerator x f.terms) = Cert.eval (jetX K n) (jetAsPoly f).num := by
    conv_rhs => unfold jetAsPoly Cert.eval
    simp only [numerator,map_list_sum,List.map_map,Function.comp_def]
    congr 1
    exact List.map_congr_left fun t ht => by rw [map_mul,hval t ht,map_intCast,hmono,map_intCast]
  change _ = π (_ * numerator x f.terms)
  rw [Place.Poly.qeval,map_mul,hnum,hs]
  congr 1
  simp [σ,jetAsPoly,one_div]

end
end QS.NineRowsGenericFibreProof
