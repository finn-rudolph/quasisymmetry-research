module

public import QS.Proofs.CurveNoPoleIIINormalize
import QS.Proofs.CurvePoleCells
import QS.Lib.LaurentParameter
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Tactic

/-! Read the polar cell classification at the constant coefficients in the
straightened parameter. W is based on c-d, so its residue is half the scaled spin. -/

public section
namespace QS.CurveNoPoleIIIProof
open TStar LaurentSeries HahnSeries
noncomputable section

private theorem zero_constant (s : PowerSeries ℂ) (h : 0 < (ofPowerSeries ℤ ℂ s).orderTop) :
    s.constantCoeff = 0 := by
  exact (PowerSeries.coeff_zero_eq_constantCoeff_apply s).symm.trans ((ofPowerSeries_apply_coeff (Γ := ℤ) s 0).symm.trans (coeff_eq_zero_of_lt_orderTop h))

namespace RamifiedChart
variable {k : Constants ℂ} (g : RamifiedChart k)

theorem residues (hk : k.dl*k.hF ≠ 0) :
    let X := (g.A 0).constantCoeff
    let M := (g.A 1).constantCoeff
    let W := (g.A 2).constantCoeff
    M = -2*X ∧ ((W = 0 ∧ (9*X^2+1=0 ∨ 583*X^2-5=0)) ∨
      (57904*X^2+3711=0 ∧ 57904*W^2+119795=0)) := by
  let : CharZero L := charZero_of_injective_ringHom (C : ℂ →+* L).injective
  let P := p^g.n
  let Q : PowerSeries ℂ := PowerSeries.X^g.n
  let S (z : PowerSeries ℂ) := ofPowerSeries ℤ ℂ z
  have Qc : Q.constantCoeff = 0 := by simp [Q,g.hn.ne']
  have Qe : S Q = P := by simp [S,Q,P,p]
  have Po : P.orderTop = ((g.n : ℤ) : WithTop ℤ) := by
    change (single (1 : ℤ) (1 : ℂ)^g.n).orderTop = _
    rw [← ofPowerSeries_X,← map_pow, ofPowerSeries_X_pow,orderTop_single one_ne_zero]
  have Ppos : 0 < P.orderTop := Po ▸ WithTop.coe_pos.mpr (by exact_mod_cast g.hn)
  have tpos := g.germ.2.2.2
  let x := g.φ (xMean k)
  let l := g.φ (ell k)
  let z := g.φ (spin k)
  let w := g.φ (coord .c - coord .d)
  let X := g.A 0
  let M := g.A 1
  let W := g.A 2
  have Xe : S X = P*x := g.scaled 0
  have Me : S M = P*l := g.scaled 1
  have We : S W = P*w := g.scaled 2
  dsimp only [S] at Xe Me We Qe
  have xunit : (S X).orderTop = 0 := orderTop_ofPowerSeries_of_unit _ (by
    rw [PowerSeries.coeff_zero_eq_constantCoeff_apply]; exact g.unitX)
  have xn : x ≠ 0 := by intro h; change (ofPowerSeries ℤ ℂ X).orderTop = 0 at xunit; rw [Xe,h,mul_zero,orderTop_zero] at xunit; contradiction
  have xo := (order_eq_orderTop_of_ne_zero xn).symm
  change (ofPowerSeries ℤ ℂ X).orderTop = 0 at xunit
  have xi : (g.n : ℤ)+x.order = 0 := by
    rw [Xe,orderTop_mul,Po,xo,← WithTop.coe_add] at xunit
    exact WithTop.coe_injective xunit
  have xneg : x.orderTop < 0 := xo ▸ WithTop.coe_lt_zero.mpr (by have := g.hn; omega)
  have noH : ¬ 0 < (g.φ (xMean k^2-algebraMap ℂ ChartRing k.hF)).orderTop := by
    intro h
    rw [map_sub,map_pow,g.φ.commutes,constValue] at h
    have he : S (X^2 - PowerSeries.C k.hF*Q^2) = P^2*(x^2-C k.hF) := by
      change ofPowerSeries ℤ ℂ _ = _
      rw [map_sub,map_pow,map_mul,map_pow,ofPowerSeries_C,Xe,Qe]; ring
    have h0 := zero_constant _ (he ▸ (show 0 < (P^2*(x^2-C k.hF)).orderTop by
      rw [orderTop_mul,pow_two,orderTop_mul]; exact lt_of_lt_of_le Ppos (calc
        P.orderTop ≤ P.orderTop + P.orderTop := by simpa using add_le_add_left Ppos.le P.orderTop
        _ ≤ _ := by simpa [add_comm,x] using add_le_add_left h.le (P.orderTop + P.orderTop))))
    simp only [map_sub,map_mul,map_pow,PowerSeries.constantCoeff_C,Qc,zero_pow (by decide : 2≠0),
      mul_zero,sub_zero,pow_eq_zero_iff (by decide : 2≠0)] at h0
    exact g.unitX h0
  have H := GermPoleCells.proof k hk ℂ g.φ g.V g.germ
  rcases H with H|H|H|H
  · exact False.elim (noH H.1)
  · exact False.elim (xneg.ne H.1)
  · rcases H.2.2.2 with he|⟨he,-⟩
    · exact False.elim (xneg.ne he)
    · have hl : 2 • x.orderTop < 0 := by rw [two_nsmul,xo,← WithTop.coe_add]; exact WithTop.coe_lt_zero.mpr (by have := g.hn; omega)
      exact False.elim ((he ▸ hl).not_ge tpos.le)
  · obtain ⟨-,hL,hs⟩ := H
    change x.orderTop < (g.φ (ell k+2*xMean k)).orderTop at hL
    rw [map_add,map_mul,map_ofNat] at hL
    change x.orderTop < (l+2*x).orderTop at hL
    have Mres : (M+2*X).constantCoeff = 0 := by
      apply zero_constant
      rw [map_add,map_mul,map_ofNat,Me,Xe,show P*l+2*(P*x) = P*(l+2*x) by ring,orderTop_mul]
      rw [← show P.orderTop + x.orderTop = 0 by rw [Po,xo,← WithTop.coe_add,xi,WithTop.coe_zero]]
      rw [Po]; exact WithTop.add_lt_add_left (by simp) hL
    have posX (a b : ℂ) (h : 0 < ((C a : L)*(P^2*x^2)+C b).orderTop) :
        a*X.constantCoeff^2+b = 0 := by
      have he : S (PowerSeries.C a*X^2+PowerSeries.C b) = C a*(P^2*x^2)+C b := by
        change ofPowerSeries ℤ ℂ _ = _
        rw [map_add,map_mul,map_pow,ofPowerSeries_C,ofPowerSeries_C,Xe]; ring
      have hc := zero_constant (PowerSeries.C a*X^2+PowerSeries.C b) (by change 0 < (S _).orderTop; rw [he]; exact h)
      rw [map_add,map_mul,map_pow,PowerSeries.constantCoeff_C,PowerSeries.constantCoeff_C] at hc
      exact hc
    let Z := 2*W+PowerSeries.C (k.dl/2)*Q^3
    have Ze : S Z = P*z := by
      change ofPowerSeries ℤ ℂ (2*W+PowerSeries.C _*Q^3) = P*g.φ (spin k)
      rw [map_add,map_mul,map_ofNat,map_mul,map_pow,ofPowerSeries_C,We,Qe,spin,map_add,map_mul,
        map_mul,map_ofNat,g.φ.commutes,constValue,g.t_eq]
      dsimp only [w,P]; ring
    dsimp only [S] at Ze
    have Zc : Z.constantCoeff = 2*W.constantCoeff := by simp only [Z,map_add,map_mul,map_pow,map_ofNat,Qc,zero_pow (by decide : 3≠0),mul_zero,add_zero]
    simp only [map_add,map_mul,map_ofNat] at Mres
    refine ⟨by linear_combination Mres,?_⟩
    rcases hs with ⟨hz,hr⟩|⟨-,hr,hz⟩
    · left
      have hZ := zero_constant Z (Ze ▸ (show 0 < (P*z).orderTop by rw [orderTop_mul]; exact lt_of_lt_of_le Ppos (by simpa [add_comm,z] using add_le_add_left hz P.orderTop)))
      rw [Zc] at hZ
      refine ⟨by linear_combination hZ/2,?_⟩
      rcases hr with he|he
      · left; apply posX 9 1; simpa only [map_add,map_sub,map_mul,map_pow,map_one,map_ofNat,map_neg,g.t_eq,P,x,mul_assoc] using he
      · right; apply posX 583 (-5); simpa only [map_add,map_sub,map_mul,map_pow,map_one,map_ofNat,map_neg,g.t_eq,P,x,mul_assoc,sub_eq_add_neg] using he
    · right
      constructor
      · apply posX 57904 3711; simpa only [map_add,map_sub,map_mul,map_pow,map_one,map_ofNat,map_neg,g.t_eq,P,x,mul_assoc] using hr
      · have he : S (14476*Z^2+119795) = 14476*(g.φ (coord .t)*z^2)+119795 := by
          change ofPowerSeries ℤ ℂ _ = _
          rw [map_add,map_mul,map_pow,map_ofNat,map_ofNat,Ze,g.t_eq]
          dsimp only [P]; ring
        have hh := zero_constant (14476*Z^2+119795) (by
          change 0 < (S _).orderTop
          rw [he]
          simpa only [map_add,map_mul,map_pow,map_ofNat,z,mul_assoc] using hz)
        simp only [map_add,map_mul,map_pow,map_ofNat,Zc] at hh
        linear_combination hh

end RamifiedChart
end
end QS.CurveNoPoleIIIProof
