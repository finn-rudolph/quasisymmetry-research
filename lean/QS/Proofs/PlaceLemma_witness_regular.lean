module

public import QS.Statements.PlaceLemma_witness_regular
import QS.Lib.ChartDivisorDerivation
import QS.Lib.RamifiedDerivation
import QS.Proofs.PlaceInduced
import QS.Proofs.PlaceShift
import Mathlib.Tactic.NormNum

namespace QS
open TStar

public theorem PlaceLemma_witness_regular.proof : PlaceLemma_witness_regular := by
  let k : Constants ℂ := ⟨0,0,0,0,0,0,0,0,0,0,0,0,0,0⟩
  let : (⊥ : Ideal ChartRing).IsPrime := by
    let : IsDomain ChartRing := isDomain_chartRing
    infer_instance
  obtain ⟨D,hD,_⟩ := PlaceInduced.proof k ⊥ inferInstance (isDStable_bot k) ChartField
  obtain ⟨ν,hp,ha,hK,hneg⟩ := exists_a_divisor k hD
  have ht : ν (fieldCoord .t) = 0 :=
    hK _ (otherCoordinate_mem (by decide)) (fieldCoord_independent.ne_zero _)
  have hcd : fieldCoord .c + fieldCoord .d ≠ 0 := by
    intro he
    apply fieldCoord_aeval_ne_zero (MvPolynomial.X .c + MvPolynomial.X .d) (by norm_num)
    rw [map_add,MvPolynomial.aeval_X,MvPolynomial.aeval_X,he]
  have hvcd : ν (fieldCoord .c + fieldCoord .d) = 0 :=
    hK _ (add_mem (otherCoordinate_mem (by decide)) (otherCoordinate_mem (by decide))) hcd
  have h2 := hp.trivial_on_const 2 (by norm_num)
  rw [map_ofNat] at h2
  have hdt : ν (D (fieldCoord .t)) = 0 := by
    rw [fieldCoord_t_derivative k hD]
    simp only [k, map_zero, zero_mul, sub_zero, ν.map_mul, ht, h2, zero_add]
    exact (ν.map_sub_eq_of_lt_left (by rw [hvcd,ha]; decide)).trans hvcd
  have hne : ∃ f, D f ≠ 0 := ⟨fieldCoord .t,ν.ne_top_iff.mp (by simp [hdt])⟩
  obtain ⟨s,hs,_⟩ := (PlaceShift.proof k ⊥ inferInstance (isDStable_bot k) ChartField D hD ν hp).2.1 hne
  have hda : ν (D (fieldCoord .a)) = 2 := by
    rw [fieldCoord_a_derivative k hD]
    simp [k,ν.map_neg,ν.map_pow,ha]
  have hnonneg : 0 ≤ s := by
    by_contra! hn
    have H := (hneg s hs hn).1 (fieldCoord .a) (by simp [ha]) (by simp [ha])
    rw [hda,ha] at H
    change ((2 : ℤ) : WithTop ℤ) = ((1+s : ℤ) : WithTop ℤ) at H
    have := WithTop.coe_inj.mp H
    omega
  exact ⟨k,inferInstance,isDStable_bot k,D,hD,hne,ν,hp,
    (isDRegular_iff_hasShift_zero ha D).mpr (hs.1.of_le hnonneg),
    ⟨fieldCoord .a,by simp [ha],by simp [ha]⟩, fieldCoord .t,ht.ge,hdt⟩

end QS
