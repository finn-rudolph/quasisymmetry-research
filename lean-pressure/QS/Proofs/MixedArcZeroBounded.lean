module

public import QS.Proofs.MixedArcFree
public import QS.Proofs.MixedArcZeroPlace
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! At w zero and G a unit, x and wm cannot both be bounded. -/

@[expose] public section

namespace QS.RankMixed.MixedArc

open QS.RankOne QS.MomentField QS.MixedArc

noncomputable section

variable {K : Type*} [Field K] [CharZero K] [Algebra ℝ K]

variable {v : Place K} {I w iw m f x y : K} {D : K → K} {c : Profile}
variable {F : IntermediateField ℝ K} {d : ℚ}

namespace ZeroPlace

variable (s : ZeroPlace v I c w iw m f x y F)

include s

def bounded (s : ZeroPlace v I c w iw m f x y F) (hx : v.Bound x 0)
    (hp : v.Bound (w*m) 0) : Germ K where
  v := v
  F := F
  D := v.D
  hd := v.hd
  closed := s.field.deriv
  preserve := fun ma ha => (s.shift hx hp ma ha).mono (by linarith)

theorem by0 (hx : v.Bound x 0) : v.Bound y 0 := by
  apply bound_sq
  have hh := s.hg.bound.sub ((hx.pow 2).mono (by norm_num))
  rw [add_sub_cancel_left] at hh
  exact hh.mono (by norm_num)

theorem bounded_false (hx : v.Bound x 0) (hp : v.Bound (w*m) 0) : False := by
  let p := s.bounded hx hp
  have rw0 : p.Van w := ⟨s.field.mw,s.hw.bound.small (by norm_num)⟩
  have rx : p.Reg x := ⟨s.field.mx,hx⟩
  have ry : p.Reg y := ⟨s.field.my,s.by0 hx⟩
  have rp : p.Reg (w*m) := ⟨mul_mem s.field.mw s.field.mm,hp⟩
  have rg : p.Reg (fG x y) := ⟨s.mg,s.hg.bound⟩
  have re : p.Reg (fE w x y) := rg.add (rw0.term.prod (p.real _))
  have rs : p.Reg (fS v.D w x y) :=
    ((rx.prod ry.deriv).sub (ry.prod rx.deriv)).add ((re.add rg).prod ry)
  have ra : p.Reg (fa v.D c w m x y) :=
    rs.deriv.add ((p.real _).prod ((rp.prod ry).sub rx))
  have hφ : p.Reg (fφ c w iw m x y) := by rw [← s.sys.arc.da]; exact ra.deriv
  have h1 := (rw0.term.prod (p.real (c.higher 2 2/2))).add
    (((p.real (3*c.higher 1 3)).prod rp).prod (p.real (2:ℝ)⁻¹))
  have h2 := (p.real c.e).prod ((((((p.num 2).prod rw0.term).prod ry).add
    (rw0.term.prod (p.real (2*c.I+c.P/2-1/2)))).sub (p.real (c.I^2))).add rg)
  have h3 := rw0.prod (h1.add (h2.prod (p.real (4:ℝ)⁻¹)))
  have h4 : p.Van (algebraMap ℝ K (3*c.higher 0 4)*((w*m)^2+1)) := by
    convert (rw0.prod hφ).sub h3 using 1
    unfold fφ
    linear_combination -(algebraMap ℝ K (3*c.higher 0 4))*s.sys.arc.inv
  have vv : (3:ℝ)*c.higher 0 4 ≠ 0 := mul_ne_zero (by norm_num) s.sys.hv.ne'
  have hs := Germ.prod_eq h4 (p.v.real_ne vv) (add_mem (pow_mem rp.mem 2) (one_mem _))
  have h5 := hs.deriv
  change p.Van (v.D _) at h5
  rw [v.hd.add,v.hd.sq,v.hd.one,add_zero,s.dp] at h5
  have he : p.v.Exact ((w*m)^2) 0 := by
    apply p.v.one.neg.of_diff
    rw [sub_neg_eq_add]
    exact hs.sm
  have ht : p.v.Exact (w*m) 0 := by
    rcases rp.cases with hv|hh
    · rw [sq] at he
      exact (he.absurd (hv.prod rp).sm).elim
    · exact hh
  have ht2 : p.v.Exact (2*(w*m)) 0 := by simpa only [zero_add] using (p.v.num 2).mul ht
  have hh := Germ.prod_eq h5 ht2 (add_mem (add_mem
    (mul_mem (mul_mem (ofNat_mem _ 2) rx.mem) rp.mem) rw0.mem) (mul_mem (ofNat_mem _ 2) ry.mem))
  have hz := ((hh.sub rw0).prod (ry.sub (rx.prod rp))).prod (regular_frac p 2)
  apply s.hg.absurd
  have hf : p.Van (x^2+y^2) := by
    convert hz.add (hs.prod (rx.power 2)) using 1; ring
  exact hf.sm

end ZeroPlace

end
end QS.RankMixed.MixedArc
