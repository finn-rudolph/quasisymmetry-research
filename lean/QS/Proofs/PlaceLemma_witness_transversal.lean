module

public import QS.Statements.PlaceLemma_witness_transversal
import QS.Lib.ChartDivisorDerivation
import QS.Lib.RamifiedDerivation
import QS.Proofs.PlaceInduced
import QS.Proofs.PlaceShift
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace QS
open TStar

public theorem PlaceLemma_witness_transversal.proof : PlaceLemma_witness_transversal := by
  let k : Constants ℂ := ⟨1,1,0,0,0,0,0,0,0,0,0,0,0,0⟩
  let : (⊥ : Ideal ChartRing).IsPrime := by
    let : IsDomain ChartRing := isDomain_chartRing
    infer_instance
  obtain ⟨D,hD,_⟩ := PlaceInduced.proof k ⊥ inferInstance (isDStable_bot k) ChartField
  obtain ⟨ν,hp,ha,hK,hneg⟩ := exists_a_divisor k hD
  let B := 1 - 2 * fieldCoord .t * fieldCoord .c
  have hB : B ≠ 0 := by
    intro he
    apply fieldCoord_aeval_ne_zero (1 - 2 * MvPolynomial.X .t * MvPolynomial.X .c) (by norm_num)
    rw [map_sub,map_one,map_mul,map_mul,map_ofNat,MvPolynomial.aeval_X,MvPolynomial.aeval_X]
    exact he
  have hmem : B ∈ otherCoordinateField .a := sub_mem (one_mem _)
    (mul_mem (mul_mem (by exact_mod_cast (otherCoordinateField .a).natCast_mem 2)
      (otherCoordinate_mem (by decide))) (otherCoordinate_mem (by decide)))
  have hv : ν B = 0 := hK B hmem hB
  have hv2 : ν (fieldCoord .a ^ 2) = 2 := by simp [ν.map_pow,ha]
  have hda : ν (D (fieldCoord .a)) = 0 := by
    have he : D (fieldCoord .a) = B - fieldCoord .a ^ 2 := by
      rw [fieldCoord_a_derivative k hD]
      simp only [k,B,map_one,mul_one]
      ring
    rw [he, ν.map_sub_eq_of_lt_left (by rw [hv,hv2]; decide),hv]
  have hne : ∃ f, D f ≠ 0 := ⟨fieldCoord .a,ν.ne_top_iff.mp (by simp [hda])⟩
  obtain ⟨s,hs,_⟩ := (PlaceShift.proof k ⊥ inferInstance (isDStable_bot k) ChartField D hD ν hp).2.1 hne
  have h := hs.1 (fieldCoord .a)
  rw [hda,ha] at h
  change ((1+s : ℤ) : WithTop ℤ) ≤ ((0 : ℤ) : WithTop ℤ) at h
  have hn := WithTop.coe_le_coe.mp h
  exact ⟨k,by norm_num [k],inferInstance,isDStable_bot k,D,hD,ν,hp,s,hneg s hs (by omega)⟩

end QS
