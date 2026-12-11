module

public import QS.Lib.ThreefoldFibreTiltedTangent
public import QS.Lib.ThreefoldFibreAntidiagonal
import QS.Proofs.PlaceInduced
import Mathlib.Tactic.Ring

/-! Exclusion of the antidiagonal. Normalize by a at a new valuation
over the positions. The residue of h²(u−v) is its nonzero quadratic
coefficient. Row zero and its derivative then contradict tangency. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

theorem antidiagonal_pole_excluded (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (hs : IsDStable k I) (hr : row k 0 ∈ I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (P : InfinityPlace I) (H : ConicCentre P 1 (-1)) : False := by
  let B := positionField I
  let E := FunctionField I
  obtain ⟨ha,s₁,s₀,m₂,m₁,m₀,hn,hS,hM⟩ := antidiagonal_normal_form k hk hs ht hb P H
  obtain ⟨W,hB,hN⟩ := exists_pole (incl I) _ ha
  let Q : InfinityPlace I := ⟨W,hB,0,hN⟩
  have hin := W.inv_mem_nonunits_iff.mpr (Or.inr hN)
  let h : Q.ring := ⟨_,W.nonunits_subset hin⟩
  have hh : Q.residue h = 0 := (IsLocalRing.residue_eq_zero_iff _).mpr (W.coe_mem_nonunits_iff.mp hin)
  have h1 : (h:Closure I)*velocity I 0 = 1 := inv_mul_cancel₀ (fun e => hN (e ▸ W.zero_mem))
  let f := Q.baseMap
  let S := f s₁+h*f s₀
  let M := f m₂+h*f m₁+h^2*f m₀
  have vS : (S : Closure I) = (h:Closure I)*(velocity I 1+velocity I 2) := by
    have H' := congrArg (incl I) hS
    simp only [map_add,map_mul] at H'
    change incl I (s₁:E)+(h:Closure I)*incl I (s₀:E) = _*(incl I _+incl I _)
    rw [H']
    calc
      _ = incl I (s₁:E)*((h:Closure I)*velocity I 0)+(h:Closure I)*incl I (s₀:E) := by rw [h1,mul_one]
      _ = _ := by unfold velocity; ring
  have vM : (M : Closure I) = (h:Closure I)^2*(velocity I 1-velocity I 2) := by
    have H' := congrArg (incl I) hM
    simp only [map_sub,map_add,map_mul,map_pow] at H'
    change incl I (m₂:E)+(h:Closure I)*incl I (m₁:E)+(h:Closure I)^2*incl I (m₀:E) = _*(incl I _-incl I _)
    rw [H']
    calc
      _ = incl I (m₂:E)*((h:Closure I)*velocity I 0)^2+(h:Closure I)*incl I (m₁:E)*((h:Closure I)*velocity I 0)+(h:Closure I)^2*incl I (m₀:E) := by rw [h1]; ring
      _ = _ := by unfold velocity; ring
  have hres : Q.residue M ≠ 0 := by
    have H' : Q.residue M = Q.residueBase m₂ := by
      simp only [M,map_add,map_mul,map_pow,hh,zero_mul,zero_pow (by decide : 2 ≠ 0),add_zero]
      rfl
    exact H' ▸ (map_ne_zero Q.residueBase).mpr hn
  obtain ⟨δ,hδ0,_⟩ := QS.PlaceInduced.proof k I inferInstance hs E
  have hδ (g : ChartRing) : δ (toFF I g) = toFF I (D k g) := by simpa [E,toExt] using hδ0 g
  have hrow := (toFF_eq_zero_iff_mem I _).mpr hr
  obtain ⟨e,he⟩ := Q.cubic_eta k hrow (raw_value k δ hδ .zeroRow) h hh 1 S M h1.symm vS vM
  let z : Q.TiltCoordinates := ⟨h,hh,1,S,M,e,h1.symm,vS,vM,he⟩
  exact antidiagonal_sum_ne_zero P H (z.sums_zero k δ hδ hrow hres)

end
end QS.ThreefoldFibreProof
