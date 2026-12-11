module

public import QS.Proofs.GermPoleBounds
import QS.Proofs.GermPoleCoverPolar
import QS.Proofs.GermPoleCoverFast
import QS.Proofs.GermPoleCoverC
import QS.Proofs.GermPoleCoverD
import Mathlib.Tactic.LinearCombination

namespace QS.GermPole.Frame
open HahnSeries LaurentBoundary
open GermCell (State Chart scaled exponent)
variable {K : Type*} [Field K] [CharZero K] [CharZero (LaurentSeries K)] (g : Frame K)

private theorem transfer {a : ℤ} (ha : a < 0)
    {X L P : K} (ax : At g.κ g.s.x a X) (al : At g.κ g.s.l a L)
    (az : At g.κ g.s.z a P) (he : P^2-(2*X-L)^2 = 0) :
    (a : WithTop ℤ) < g.s.c.orderTop ∨ (a : WithTop ℤ) < g.s.d.orderTop := by
  have adl := ((At.constant g.κ (g.param 0)).mul g.atT g.hκ).lower (show a < 0+g.n by have := g.hn; omega)
  rw [← g.hparam] at adl
  have base := (at_scale g.hκ ax (1/2)).add (at_scale g.hκ al (-1/4))
  have prod : (2*X-L+P)*(2*X-L-P)=0 := by linear_combination -he
  rcases mul_eq_zero.mp prod with h | h
  · left
    have hh := (base.add (at_scale g.hκ az (1/4))).add (at_scale g.hκ adl (-1/8))
    apply At.strict (κ := g.κ)
    convert hh using 1
    · push_cast
      linear_combination (1/2)*g.hs.sum_cd - (1/4)*g.hs.eq_z
    · push_cast
      linear_combination -h/4
  · right
    have hh := (base.add (at_scale g.hκ az (-1/4))).add (at_scale g.hκ adl (1/8))
    apply At.strict (κ := g.κ)
    convert hh using 1
    · push_cast
      linear_combination (1/2)*g.hs.sum_cd + (1/4)*g.hs.eq_z
    · push_cast
      linear_combination -h/4

private theorem smaller_excluded {a : ℤ} (hx : g.s.x.orderTop = a) (hl : (a : WithTop ℤ) ≤ g.s.l.orderTop)
    (hm : 1 < exponent g.n a)
    (hcross : (exponent g.n a : K) * scaled g.κ g.s.l a + 2*scaled g.κ g.s.x a = 0)
    (ch : Chart) (hc : ch = .C ∨ ch = .D) (hsmall : (a : WithTop ℤ) < (g.s.primary ch).orderTop) : False := by
  have hn : g.s.primary ch ≠ 0 := hc.elim (fun h => h ▸ g.hs.cn) (fun h => h ▸ g.hs.dn)
  let j := (g.s.primary ch).order
  have hp : (g.s.primary ch).orderTop = j := (order_eq_orderTop_of_ne_zero hn).symm
  let p := g.point ch a a j
  have hf : FaceSystem ch p := g.faces ch hx.ge hl hp.ge
  have hX : p.X ≠ 0 := GermCell.scaled_ne g.hκ hx
  have hP : p.P ≠ 0 := GermCell.scaled_ne g.hκ hp
  have hs : (p.m : K)*p.L+2*p.X=0 := hcross
  have hL : p.L ≠ 0 := by intro he; rw [he,mul_zero,zero_add] at hs; exact hX (by simpa using hs)
  have hq : p.q < p.m := (GermCell.exponent_lt g.hn).mpr (WithTop.coe_lt_coe.mp (hp ▸ hsmall))
  have h₁ : 1 < p.m := hm
  have h₂ : p.b = p.m := rfl
  rcases hc with rfl | rfl
  · apply CoverC.classify p hf g.dl g.hf hL hX hP hs <;> linarith
  · apply CoverD.classify p hf g.dl g.hf hL hX hP hs <;> linarith

private theorem polar_at {a j : ℤ} (ho : g.s.x.orderTop = a) (ha : a < 0)
    (hl : (a : WithTop ℤ) ≤ g.s.l.orderTop) (hj : j ≤ 0) (hz : (j : WithTop ℤ) ≤ g.s.z.orderTop)
    (hj' : j < 0 → g.s.z.orderTop = j) : g.PolarCell := by
  let p := g.point .Z a a j
  have sys : FaceSystem .Z p := g.faces .Z ho.ge hl hz
  have hX : p.X ≠ 0 := GermCell.scaled_ne g.hκ ho
  have hm : 0 < p.m := g.exp_pos.mpr ha
  have hb : p.b = p.m := rfl
  have hq : 0 ≤ p.q := g.exp_nonneg.mpr hj
  have H := CoverPolar.classify p sys g.dl g.hf hX (g.polarSpin hj') hm (by linarith) hq
  have ax : At g.κ g.s.x a p.X := At.of_bound g.hκ ho.ge
  have al : At g.κ g.s.l a p.L := At.of_bound g.hκ hl
  have az : At g.κ g.s.z j p.P := At.of_bound g.hκ hz
  have hrel (h : p.L+2*p.X=0) : g.s.x.orderTop < (g.s.l+2*g.s.x).orderTop := by
    have hh := al.add (at_scale g.hκ ax 2)
    norm_num at hh
    rw [h] at hh
    rw [ho]; exact hh.strict
  rcases H with ⟨hm1,hq0,hL,hroots⟩ | ⟨hm1,hq1,hL,hrootsX,hrootsP⟩ | ⟨hm1,hqm,hcross,hcancel⟩
  · have hsum := g.exp_eq_one.mp hm1
    have atx := at_tsquare g.hκ g.atT ax hsum
    have hj0 : j = 0 := GermCell.exponent_injective g.hn (hq0.trans g.exp_zero.symm)
    refine ⟨g.order_sum ho hsum,hrel hL,Or.inl ⟨by simpa [hj0] using hz, ?_⟩⟩
    rcases mul_eq_zero.mp hroots with h | h
    · left
      simpa [mul_assoc] using at_affine_pos g.hκ atx 9 1 (by simpa using h)
    · right
      simpa [mul_assoc,sub_eq_add_neg] using at_affine_pos g.hκ atx 583 (-5) (by simpa [sub_eq_add_neg] using h)
  · have hsum := g.exp_eq_one.mp hm1
    have hsum' := g.exp_eq_one.mp hq1
    have atx := at_tsquare g.hκ g.atT ax hsum
    have atz := at_tsquare g.hκ g.atT az hsum'
    have hjo := hj' (g.exp_pos.mp (show 0<p.q by linarith))
    refine ⟨g.order_sum ho hsum,hrel hL,Or.inr ⟨g.order_sum hjo hsum', ?_, ?_⟩⟩
    · simpa [mul_assoc] using at_affine_pos g.hκ atx 57904 3711 (by simpa using hrootsX)
    · simpa [mul_assoc] using at_affine_pos g.hκ atz 14476 119795 (by simpa using hrootsP)
  · have hji : j = a := GermCell.exponent_injective g.hn hqm
    subst j
    rcases transfer g ha ax al az hcancel with hc | hd
    · exact (smaller_excluded g ho hl hm1 hcross .C (Or.inl rfl) hc).elim
    · exact (smaller_excluded g ho hl hm1 hcross .D (Or.inr rfl) hd).elim

public theorem polar (hx : g.s.x.orderTop < 0) : g.PolarCell := by
  let a := g.s.x.order
  have ho : g.s.x.orderTop = a := (order_eq_orderTop_of_ne_zero
    (show g.s.x ≠ 0 by intro hz; simp [hz] at hx)).symm
  have ha : a < 0 := WithTop.coe_lt_coe.mp (ho ▸ hx)
  obtain ⟨j,hj,hz,hj'⟩ := GermCell.bounded_primary_index g.s.z
  by_cases hl : (a : WithTop ℤ) ≤ g.s.l.orderTop
  · exact polar_at g ho ha hl hj hz hj'
  have hlt := lt_of_not_ge hl
  let e := g.s.l.order
  have he : g.s.l.orderTop = e := (order_eq_orderTop_of_ne_zero
    (show g.s.l ≠ 0 by intro h; simp [h] at hl)).symm
  let p := g.point .Z a e j
  have hs : FaceSystem .Z p := g.faces .Z ho.ge he.ge hz
  have hL : p.L ≠ 0 := GermCell.scaled_ne g.hκ he
  have hX : p.X ≠ 0 := GermCell.scaled_ne g.hκ ho
  have hb : p.m < p.b := (GermCell.exponent_lt g.hn).mpr (WithTop.coe_lt_coe.mp (he ▸ hlt))
  have hm : 0 < p.m := g.exp_pos.mpr ha
  have hq : 0 ≤ p.q := g.exp_nonneg.mpr hj
  exact (CoverFast.classify p hs g.dl g.hf hL hX (g.polarSpin hj') hm (by linarith) hq).elim

end QS.GermPole.Frame
