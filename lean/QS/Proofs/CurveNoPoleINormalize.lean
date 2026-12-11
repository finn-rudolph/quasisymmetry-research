module

public import QS.Proofs.CurveNoPoleIParameter
public import QS.Proofs.CurveNoPoleIDilation
import QS.Lib.LaurentPrimitive
import QS.Lib.CertChart
import Mathlib.Tactic

/-! Reduction to a normalized germ with an arbitrary positive ramification
index. No integrality of the expansions is assumed. -/

@[expose] public section
namespace QS.CurveNoPoleIProof
open TStar HahnSeries LaurentSeries LaurentSubstitution
noncomputable section

inductive PoleShape | boundedOne | boundedTwo | wallTwo | wallFourThirds
  deriving DecidableEq

namespace PoleShape
def wall : PoleShape → Bool
  | .boundedOne | .boundedTwo => false
  | _ => true

def ratio : PoleShape → ℂ
  | .boundedOne => 1
  | .wallFourThirds => 4/3
  | _ => 2

def tOrder (s : PoleShape) (n : ℕ) := if s.wall then 2*n else n
def wOrder (s : PoleShape) (n : ℕ) := if s.wall then n else 0
end PoleShape

def spinSeries (s : PoleShape) (n : ℕ) (φ : ChartRing →ₐ[ℂ] Series) :=
  parameter^(s.wOrder n) * φ (coord .c - coord .d)

structure Ramified (s : PoleShape) (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] Series)
    (B : Series) (n : ℕ) : Prop where
  germ : IsGerm k φ B
  positive : 0 < n
  delta : k.dl ≠ 0
  t_eq : φ (coord .t) = parameter^(s.tOrder n)
  x : RegularLead (φ (xMean k)) 1
  l : RegularLead (φ (ell k)) s.ratio
  w : 0 ≤ (spinSeries s n φ).orderTop
  w_unit : s.wall → (spinSeries s n φ).coeff 0 ≠ 0

theorem parameter_power_order (n : ℕ) :
    (parameter^n).orderTop = ((n : ℤ) : WithTop ℤ) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,orderTop_mul,ih,show parameter.orderTop = ((1:ℤ):WithTop ℤ) from
      orderTop_single (by simp),← WithTop.coe_add,Nat.cast_succ]

theorem scaled_order {b : ℂ} (hb : b ≠ 0) (f : Series) : (C b * f).orderTop = f.orderTop := by
  rw [orderTop_mul,C_apply,orderTop_single hb,WithTop.coe_zero,zero_add]

/-- Normalize the nonzero leading x by dilation and straighten t. The square-root
spin term has a nonzero residue because its original pole order is exact. -/
theorem normalize (s : PoleShape) (k : Constants ℂ) (ψ : ChartRing →ₐ[ℂ] Series)
    (V : Series) (hg : IsGerm k ψ V) (hk : k.dl*k.hF ≠ 0)
    (hx : 0 ≤ (ψ (xMean k)).orderTop) (hl : RegularLead (ψ (ell k)) (s.ratio*(ψ (xMean k)).coeff 0))
    (hw : if s.wall then 2 • (ψ (coord .c - coord .d)).orderTop + (ψ (coord .t)).orderTop = 0
          else 0 ≤ (ψ (coord .c - coord .d)).orderTop) :
    ∃ k' φ B n, Ramified s k' φ B n := by
  let X := (ψ (xMean k)).coeff 0
  have hwl : 0 ≤ (ψ (coord .c - coord .d)).orderTop ∨
      2 • (ψ (coord .c - coord .d)).orderTop + (ψ (coord .t)).orderTop = 0 := by
    split at hw <;> tauto
  have hs := residue_square k ψ hg hx (RegularLead_nonneg hl) (spin_product_pos hg.2.2.2 hwl)
  have hX : X ≠ 0 := fun h => (right_ne_zero_of_mul hk) (by simpa [X,show (ψ (xMean k)).coeff 0 = 0 from h] using hs.symm)
  let a := X⁻¹
  have ha : a ≠ 0 := inv_ne_zero hX
  let φ := dilate ψ a ha
  let k' := rescale a k
  have hg' := dilate_germ ψ ha hg
  have hx' : RegularLead (φ (xMean k')) 1 := by
    rw [show φ (xMean k') = _ from dilate_x ψ ha k,← inv_mul_cancel₀ hX]
    exact (regularLead_const a).mul (regularLead_of_order _ hx)
  have hl' : RegularLead (φ (ell k')) s.ratio := by
    rw [show φ (ell k') = _ from dilate_ell ψ ha k]
    convert (regularLead_const a).mul hl using 1
    change _ = X⁻¹*(s.ratio*X)
    field_simp
  have htval : (φ (coord .t)).orderTop = (ψ (coord .t)).orderTop := by
    rw [show φ (coord .t) = _ from dilate_coord ψ ha .t,← map_zpow₀,scaled_order (zpow_ne_zero _ ha)]
  have hwval : (φ (coord .c - coord .d)).orderTop = (ψ (coord .c - coord .d)).orderTop := by
    rw [show φ (coord .c - coord .d) = _ from dilate_spin ψ ha,scaled_order ha]
  have hδ : k'.dl ≠ 0 := mul_ne_zero (zpow_ne_zero _ ha) (left_ne_zero_of_mul hk)
  have ht := hg.2.2.2
  by_cases wall : s.wall = true
  · rw [if_pos wall] at hw
    obtain ⟨n,hn,hwn,htn⟩ := wall_order ht hw
    obtain ⟨φ',B,g,he,ho,hreg⟩ := straighten hg' (2*n) (by omega) (htval.trans htn)
    have hunit : (spinSeries s n φ').orderTop = 0 := by
      rw [spinSeries,PoleShape.wOrder,if_pos wall,orderTop_mul,parameter_power_order,ho,hwval,hwn,
        ← WithTop.coe_add,add_neg_cancel,WithTop.coe_zero]
    refine ⟨k',φ',B,n,⟨g,hn,hδ,by simpa only [PoleShape.tOrder,wall,ite_true] using he,
      hreg _ _ hx',hreg _ _ hl',hunit.ge,fun _ => ?_⟩⟩
    rw [← leadingCoeff_at_order _ (e := 0) hunit]
    exact leadingCoeff_ne_zero.mpr (orderTop_ne_top.mp (hunit ▸ WithTop.coe_ne_top))
  · rw [if_neg wall] at hw
    have tn : ψ (coord .t) ≠ 0 := (Cert.isUnit_coord_t.map ψ).ne_zero
    let j := (ψ (coord .t)).order
    have hj : ((j : ℤ) : WithTop ℤ) = (ψ (coord .t)).orderTop := order_eq_orderTop_of_ne_zero tn
    have hj' : 0 < j := WithTop.coe_pos.mp (hj ▸ ht)
    let n := j.toNat
    have hn : 0 < n := by omega
    have H : (φ (coord .t)).orderTop = ((n : ℤ) : WithTop ℤ) := by
      rw [htval,← hj,show (n : ℤ) = j by omega]
    obtain ⟨φ',B,g,he,ho,hreg⟩ := straighten hg' n hn H
    refine ⟨k',φ',B,n,⟨g,hn,hδ,by simpa only [PoleShape.tOrder,ite_eq_right wall] using he,
      hreg _ _ hx',hreg _ _ hl',?_,fun h => False.elim (wall h)⟩⟩
    rw [spinSeries,PoleShape.wOrder,if_neg wall,pow_zero,one_mul,ho,hwval]
    exact hw

end
end QS.CurveNoPoleIProof
