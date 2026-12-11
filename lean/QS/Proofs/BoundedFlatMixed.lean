module

public import QS.Proofs.BoundedFlatRadial
import Mathlib.Tactic.LinearCombination

/-! Once Y belongs to t²O the first radial pivot also puts S in t²O.
In this chart two ordinary derivatives of the trace remove every undetermined
Y-jet from the last mixed coefficient. -/

public section
namespace QS.TStar.Bounded

variable {R : Type} [CommRing R] {k : Constants ℂ}

private theorem last_algebra (a : Jet R)
    (dx : a.D a.x = -a.x^2)
    (hr : Face.lastRadial.value (a.letters k) = 0)
    (hp : Face.lastPivot.value (a.letters k) = 0)
    (ht : Face.lastTrace.value (a.letters k) = 0)
    (hw : Face.lastOdd.value (a.letters k) = 0) : -32*(a.beta k)^3 = 0 := by
  norm_num [Face.value,Data.lastRadialValue,Data.lastPivotValue,Data.lastTraceValue,Data.lastOddValue,
    Jet.letters,Function.iterate_succ_apply'] at hr hp ht hw
  have dy2 : a.D (a.D a.y) = 9*a.x*a.D a.y-24*a.x^2*a.y := by
    apply sub_eq_zero.mp; apply a.cancel 4 (by decide)
    linear_combination -ht
  have dy3 : a.D (a.D (a.D a.y)) = 48*a.x^2*a.D a.y-168*a.x^3*a.y := by
    calc
      _ = a.D (9*a.x*a.D a.y-24*a.x^2*a.y) := congrArg a.D dy2
      _ = _ := by
        simp only [map_sub,a.D.leibniz,a.D.leibniz_pow,State.dnum,dx,dy2,smul_eq_mul,nsmul_eq_mul,
          Nat.cast_ofNat,Nat.reduceSub,pow_one,mul_zero,add_zero]; ring
  have dy4 : a.D (a.D (a.D (a.D a.y))) = 168*a.x^3*a.D a.y-648*a.x^4*a.y := by
    calc
      _ = a.D (48*a.x^2*a.D a.y-168*a.x^3*a.y) := congrArg a.D dy3
      _ = _ := by
        simp only [map_sub,a.D.leibniz,a.D.leibniz_pow,State.dnum,dx,dy2,smul_eq_mul,nsmul_eq_mul,
          Nat.cast_ofNat,Nat.reduceSub,pow_one,mul_zero,add_zero]; ring
  rw [dy4,dy3,dy2] at hw
  apply a.cancel 8 (by decide)
  simp only [State.beta,map_neg]
  linear_combination hw + 16*(-a.const (k.dl/2))*hr + 22*(-a.const (k.dl/2))*hp

variable {F : Type} [Field F] [Algebra ℂ F] {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

theorem flat_mixed (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d)
    (hx : ResidueIndep ν ![p.x]) (hk : Profile k) (hh : k.hF = 0) (hg : k.omG = 0)
    (hs : ν p.t ≤ ν (p.c+p.d)) (hy : 2 • ν p.t ≤ ν (p.c-p.d)) :
    4 • ν p.t ≤ ν (-32*p.beta^3*p.t^3) := by
  let m := initialModel p hc hd .flat rfl rfl hk ⟨fun _ => hh,fun _ => hg⟩ hs
  have hy1 : ν p.t ≤ ν (m.y:F) := (le_trans (show ν p.t ≤ 2 • ν p.t by
    rw [two_nsmul]; exact le_add_of_nonneg_right p.positive.le) hy)
  have hpiv := flat_pivot m hx (ν p.t) p.positive.le le_rfl hy1
  have hs2 : 2 • ν p.t ≤ ν ((sO p hc hd : O p):F) := by
    have he : (sO p hc hd : O p) = T p*m.s := by simpa only [Stage.i,pow_one] using m.sum_eq
    rw [he,two_nsmul]
    change _ ≤ ν (p.t*(m.s:F))
    rw [ν.map_mul]
    exact add_le_add_right hpiv _
  let z : Model p hc hd .last := {
    s := divide p (sO p hc hd) 2 hs2
    y := divide p (yO p hc hd) 2 hy
    sum_eq := mul_divide p _ 2 _
    diff_eq := mul_divide p _ 2 _
    profile := hk
    fits := ⟨fun _ => hh,fun _ => hg⟩ }
  let q := cutMap ν (ν p.t)
  obtain ⟨D,hD⟩ := cut_derivation p.place p.regular (ν p.t)
  let a := z.view q D
  have hz : a.t = 0 := (cut_zero_iff ..).mpr le_rfl
  have dx : a.D a.x = -a.x^2 := by
    have e := z.view_dx q D hD
    change D a.x = a.const k.hF-a.x^2+2*a.beta k*a.t^3*a.y-(a.beta k)^2*a.t^2 at e
    change D a.x = -a.x^2
    simpa only [hh,map_zero,hz,zero_pow (by decide : 3 ≠ 0),zero_pow (by decide : 2 ≠ 0),
      mul_zero,zero_mul,add_zero,sub_zero,zero_sub] using e
  have h := last_algebra a dx
    (Face.project_t .lastRadial (by simp [Face.small]) rfl z D hD)
    (Face.project_t .lastPivot (by simp [Face.small]) rfl z D hD)
    (Face.project_t .lastTrace (by simp [Face.small]) rfl z D hD)
    (Face.project_t .lastOdd (by simp [Face.small]) rfl z D hD)
  have hb : q ((-32:O p)*(C p (-(k.dl/2)))^3) = 0 := by rw [map_mul,map_pow,map_neg,map_ofNat]; exact h
  have hb' : ν p.t ≤ ν (-32*p.beta^3) := (cut_zero_iff ..).mp hb
  rw [ν.map_mul,ν.map_pow,show 4 = 1+3 from rfl,add_nsmul,one_smul]
  exact add_le_add_left hb' _

end QS.TStar.Bounded
