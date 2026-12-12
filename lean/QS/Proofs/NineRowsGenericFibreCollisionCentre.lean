module

public import QS.Proofs.NineRowsGenericFibreCentres
public import QS.Proofs.NineRowsGenericFibreLocalMoments
public import QS.Lib.NineRowsGenericFibreMixedJets
import Mathlib.Tactic.FinCases

/-! In the a=1 chart the residue point is exactly (1,0,0,0,0). -/

public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.BranchRank TStar
noncomputable section

variable {E : Type} [Field E]

private theorem zero_from_reader {B A : Type} [CommRing B] [Algebra ℚ B] [Field A] [CharZero A]
    (f : B →ₗ[ℚ] A) (b : B) (a : A) (n : ℕ) (h1 : f 1=1) (hf : ∀ v, f (b*v)=a*f v) (hn : b^n=0) : a=0 := by
  have he (j : ℕ) : f (b^j) = a^j := by
    induction j with
    | zero => simpa only [pow_zero] using h1
    | succ j ih => rw [pow_succ',pow_succ',hf,ih]
  exact eq_zero_of_pow_eq_zero ((he n).symm.trans (hn ▸ map_zero f))

private theorem q_pivot_nil (d : Direction) : (closedPoint d .q ℚ 3)^5=0 := by
  let x := jetX ℚ 4
  let M := mixedIdeal ℚ 4
  have hx (j : ℕ) (hj : j<3) : x j ∈ M := by
    have h := mixed_mem (fun _ => (0:ℚ)) 4 j hj
    rwa [mixedPoint,if_pos hj] at h
  let p := closedPivot d .q
  have hcheck : (p.num.all fun t => decide (0<localDegree t.2)) = true := by cases d <;> decide +kernel
  have H : Cert.eval x p.num ∈ M := by
    unfold Cert.eval
    apply M.list_sum_mem
    intro a ha
    obtain ⟨t,ht,rfl⟩ := List.mem_map.mp ha
    apply M.mul_mem_left
    exact Ideal.pow_le_self (Nat.ne_of_gt (of_decide_eq_true (List.all_eq_true.mp hcheck t ht))) (mono_in_idealPower x M hx t.2)
  have he := Ideal.pow_mem_pow (M.mul_mem_left (algebraMap ℚ _ (1/(p.den:ℚ))) H) 5
  rw [show M^5=⊥ from mixedIdeal_power ℚ 4,Ideal.mem_bot] at he
  exact he

theorem collision_residues {k : Constants ℂ} {d : Direction} (m : RadialModel E k d) (ha : m.y 0=1) :
    let ρ := IsLocalRing.residue m.V
    ρ (m.y 1)=0 ∧ ρ (m.y 2)=0 ∧ ρ ((m.y 3)^2)=0 ∧ ρ (m.y 4)=0 := by
  let R := IsLocalRing.ResidueField m.V
  let ρ := IsLocalRing.residue m.V
  letI : CharZero R := charZero_of_injective_ringHom (ρ.comp (m.base.comp MvPowerSeries.C)).injective
  obtain ⟨v,hv,hfull⟩ := m.full_specialization
  have h0 : v (centreOf 2).index=1 := (hv 0).trans (show ρ (m.y 0)=1 by rw [ha,map_one])
  obtain ⟨f,h1,hf⟩ := chart_reader d v hfull 2 h0
  let π := Ideal.Quotient.mk (jetIdeal (fun _ => (0:ℚ)) 4 (closedCertificate d .q).generators)
  have hg (j : Fin 5) (h : (closedPoint d .q ℚ j)^5=0) : v j=0 := by
    apply zero_from_reader (B := ClosedAlgebra d (centreOf 2) ℚ) (A := R) f (closedImage d (centreOf 2) ℚ j) (v j) 5 h1 (hf j)
    change (π (closedPoint d .q ℚ j))^5=0
    exact (map_pow π _ 5).symm.trans ((congrArg π h).trans (map_zero π))
  have hu : v 1=0 := hg 1 (jetX_pow ℚ 4 0 5 (by decide))
  have hw : v 2=0 := hg 2 (jetX_pow ℚ 4 1 5 (by decide))
  have he : v 3=0 := hg 3 (q_pivot_nil d)
  have hh : v 4=0 := hg 4 (jetX_pow ℚ 4 2 5 (by decide))
  exact ⟨(hv 1).symm.trans hu,(hv 2).symm.trans hw,(hv 3).symm.trans he,(hv 4).symm.trans hh⟩

end
end QS.NineRowsGenericFibreProof
