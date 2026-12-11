module

public import QS.Proofs.GermPoleBounds
import QS.Proofs.GermPoleCoverIiX
import QS.Proofs.GermPoleCoverIiSpin
import QS.Proofs.GermCellTransfer
import Mathlib.Tactic.LinearCombination

namespace QS.GermPole.Frame
open HahnSeries LaurentBoundary
open GermCell (State Chart exponent scaled)
variable {K : Type*} [Field K] [CharZero K] [CharZero (LaurentSeries K)] (g : Frame K)

private theorem capped_index (f : LaurentSeries K) (v : ℤ) :
    ∃ a : ℤ, a ≤ v ∧ (a : WithTop ℤ) ≤ f.orderTop ∧ (a < v → f.orderTop = a) := by
  by_cases h : (v : WithTop ℤ) ≤ f.orderTop
  · exact ⟨v, le_rfl, h, fun hl => (hl.false).elim⟩
  have hn : f ≠ 0 := by intro he; simp [he] at h
  have he := order_eq_orderTop_of_ne_zero hn
  exact ⟨f.order, (WithTop.coe_lt_coe.mp (he.trans_lt (lt_of_not_ge h))).le,
    he.le, fun _ => he.symm⟩

private theorem exponent_le {i j : ℤ} :
    exponent g.n i ≤ exponent g.n j ↔ j ≤ i := by
  rw [← not_lt, GermCell.exponent_lt g.hn, not_lt]

private theorem spin_ii {e : ℤ} (hol : g.s.l.orderTop = e) (hx : 0 ≤ g.s.x.orderTop)
    (hz : 0 ≤ g.s.z.orderTop) (hl : e < 0) (hb : exponent g.n e = 1)
    (he' : exponent g.n (-e) = -1) (hsum : e+e+g.n=0)
    (hL : scaled g.κ g.s.l e ^ 2 + 1 = 0) :
    g.s.z.orderTop = 0 ∨ g.s.t.orderTop < 2 • g.s.z.orderTop := by
  by_cases hzero : g.s.z = 0
  · right; simp [hzero, g.ot, two_nsmul]
  let j := g.s.z.order
  have ho : g.s.z.orderTop = j := (order_eq_orderTop_of_ne_zero hzero).symm
  have hj : 0 ≤ j := WithTop.coe_le_coe.mp (ho ▸ hz)
  rcases hj.eq_or_lt with hj0 | hjpos
  · left; simpa [← hj0] using ho
  by_cases hdeep : -e < j
  · right
    rw [g.ot,ho,two_nsmul,← WithTop.coe_add]
    exact_mod_cast (show g.n < j+j by omega)
  let p := g.point .Z 0 e j
  have sys : FaceSystem .Z p := g.faces .Z hx hol.ge ho.ge
  have hq : -1 ≤ p.q := he' ▸ (exponent_le g).mpr (le_of_not_gt hdeep)
  have hq' : p.q < 0 := by
    rw [← g.exp_zero]; exact (GermCell.exponent_lt g.hn).mpr hjpos
  have hm : p.m = 0 := g.exp_zero
  have hb' : p.b = 1 := hb
  exact (CoverIiSpin.classify p sys g.dl g.hf (GermCell.scaled_ne g.hκ hol)
    (GermCell.scaled_ne g.hκ ho) hL hm (by linarith) (by linarith) (by linarith)).elim

private theorem mean_ii {e : ℤ} (hol : g.s.l.orderTop = e) (hx : 0 ≤ g.s.x.orderTop)
    (hz : 0 ≤ g.s.z.orderTop) (hl : e < 0) (hb : exponent g.n e = 1)
    (he' : exponent g.n (-e) = -1) (hsum : e+e+g.n=0)
    (hL : scaled g.κ g.s.l e ^ 2 + 1 = 0) :
    g.s.x.orderTop = 0 ∨ (2 • g.s.x.orderTop = g.s.t.orderTop ∧
      g.s.t.orderTop < 2 • (g.s.x-2*g.s.param 1*g.s.t*g.s.l).orderTop) := by
  rcases hx.eq_or_lt with hunit | hxpos
  · exact Or.inl hunit.symm
  right
  obtain ⟨a,ha,hax,ha'⟩ := capped_index g.s.x (-e)
  let p := g.point .Z a e 0
  have sys : FaceSystem .Z p := g.faces .Z hax hol.ge hz
  have ha0 : 0 < a := by
    rcases ha.eq_or_lt with h | h
    · omega
    · exact WithTop.coe_lt_coe.mp (ha' h ▸ hxpos)
  have hm : -1 ≤ p.m := he' ▸ (exponent_le g).mpr ha
  have hm' : p.m < 0 := by rw [← g.exp_zero]; exact (GermCell.exponent_lt g.hn).mpr ha0
  have hX (h : -1 < p.m) : p.X ≠ 0 :=
    GermCell.scaled_ne g.hκ (ha' ((GermCell.exponent_lt g.hn).mp (he'.symm ▸ h)))
  have hb' : p.b = 1 := hb
  obtain ⟨hm1,root⟩ := CoverIiX.classify p sys g.dl g.hf (GermCell.scaled_ne g.hκ hol)
    hX hL g.exp_zero (by linarith) (by linarith) (by linarith)
  have haeq : a = -e := GermCell.exponent_injective g.hn (hm1.trans he'.symm)
  have hLL : p.L ≠ 0 := GermCell.scaled_ne g.hκ hol
  have hXX : p.X ≠ 0 := by
    rw [sub_eq_zero.mp root]
    exact mul_ne_zero (mul_ne_zero (by norm_num) g.hf) hLL
  have ax : At g.κ g.s.x a p.X := At.of_bound g.hκ hax
  have al : At g.κ g.s.l e p.L := At.of_bound g.hκ hol.ge
  have aconst := at_scale g.hκ (At.constant g.κ (g.param 1)) 2
  have atprod := ((aconst.mul g.atT g.hκ).mul al g.hκ)
  have hidx : 0+g.n+e = a := by omega
  rw [hidx, ← g.hparam] at atprod
  norm_num at atprod
  have ad := at_sub ax atprod
  change p.X-2*g.param 1*p.L = 0 at root
  rw [root] at ad
  have hs := ad.strict
  constructor
  · rw [ax.eq_order g.hκ hXX,g.ot,two_nsmul,← WithTop.coe_add]
    exact_mod_cast (show a+a=g.n by omega)
  · rw [g.ot,two_nsmul,← show a+a=g.n by omega,WithTop.coe_add]
    exact (WithTop.add_lt_add_left (by simp) hs).trans_le (add_le_add hs.le le_rfl)

public theorem typeII [IsAlgClosed K] (hx : 0 ≤ g.s.x.orderTop) (hlneg : g.s.l.orderTop < 0) :
    g.IICell := by
  obtain ⟨hlbal,htl,hz⟩ := GermCell.classify_state g.s g.hs g.param g.hparam g.dl
    g.theta (g.ot ▸ (WithTop.coe_lt_coe.mpr g.hn)) hx hlneg
  let e := g.s.l.order
  have he : g.s.l.orderTop = e := (order_eq_orderTop_of_ne_zero
    (show g.s.l ≠ 0 by intro h; simp [h] at hlneg)).symm
  have hen : e < 0 := WithTop.coe_lt_coe.mp (he ▸ hlneg)
  have hsum : e+e+g.n=0 := by
    rw [he,g.ot,two_nsmul,← WithTop.coe_add,← WithTop.coe_add] at hlbal
    exact WithTop.coe_eq_zero.mp hlbal
  have al := At.of_bound g.hκ he.ge
  have atl := at_tsquare g.hκ g.atT al hsum
  have hpoly := atl.add (at_rat g.κ 1)
  norm_num at hpoly
  have hroot : scaled g.κ g.s.l e ^ 2 + 1 = 0 := by
    by_contra h
    exact htl.ne' (hpoly.eq_order g.hκ h)
  have hb := g.exp_eq_one.mpr hsum
  have he' : exponent g.n (-e) = -1 := by
    calc exponent g.n (-e) = -exponent g.n e := by unfold exponent; push_cast; ring
         _ = -1 := by rw [hb]
  exact ⟨hlbal, htl, spin_ii g he hx hz hen hb he' hsum hroot,
    mean_ii g he hx hz hen hb he' hsum hroot⟩

end QS.GermPole.Frame
