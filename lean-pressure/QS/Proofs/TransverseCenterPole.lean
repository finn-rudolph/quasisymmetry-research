module

public import QS.Proofs.TransverseCenterJets
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The auxiliary pole term is regular by the corrected pressure
equation. No assumption on its multiplier is required. -/

@[expose] public section

namespace QS.RankTransverse.V.Fast.Angle.Signed

noncomputable section

variable [CharZero LField] {z : Jet LField} (u : Signed z)

def W (z : Jet LField) := z.K*M.pi z*(x z)^3*c z*y z

theorem pi_mem : M.pi z ∈ u.R :=
  sub_mem (mul_mem (mul_mem (ofNat_mem _ _) (u.scalar _)) (u.scalar _))
    (mul_mem (ofNat_mem _ _) (u.scalar _))

theorem dpi (h : Path z) : δ z (M.pi z) = 0 := by
  rw [act h,M.pi,h.der.sub,h.der.mul,h.der.mul,h.der.mul,
    h.der.const,h.der.const,h.der.const,h.der.ofNat,h.der.ofNat]
  ring

theorem two_null :
    u.Null (M.two z (x z) 1 (c z)-36) := by
  let e := algebraMap ℝ LField z.c.e
  have E := u.scalar z.c.e
  have a : 9*e^2-15*e-36*algebraMap ℝ LField (z.c.higher 2 2)+12 ∈ u.R :=
    add_mem (sub_mem (sub_mem (mul_mem (ofNat_mem _ _) (pow_mem E 2))
      (mul_mem (ofNat_mem _ _) E)) (mul_mem (ofNat_mem _ _) (u.scalar _))) (ofNat_mem _ _)
  have b : 18*e-24 ∈ u.R := sub_mem (mul_mem (ofNat_mem _ _) E) (ofNat_mem _ _)
  have d : 72*algebraMap ℝ LField (z.c.higher 4 0) ∈ u.R := mul_mem (ofNat_mem _ _) (u.scalar _)
  have X : u.Null (x z) := ⟨_,rfl,Chart.AxisIdeal.x u.chart⟩
  have C : u.Null (c z) := ⟨u.chart.c,rfl,Chart.AxisIdeal.c u.chart⟩
  have h := (((X.pow (by decide : 0 < 2)).mul a).add (X.mul b)).add
    ((C.pow (by decide : 0 < 2)).mul d)
  convert h using 1
  unfold M.two e; ring

theorem kscale (h : Path z) : z.K*c z^2 = y z*(1-u.t^2) := by
  rw [u.norm h.toCorrect,l,← mul_assoc,← mul_assoc,
    mul_inv_cancel₀ (left_ne_zero_of_mul_eq_one h.unit),one_mul]

theorem two_scaled (h : Path z) :
    u.Null (z.K*c z^4*M.two z z.X z.p 1 - 36*y z*(1-u.t^2)) := by
  have e : c z^2*M.two z z.X z.p 1 = M.two z (x z) 1 (c z) := by
    rw [xc,show c z^2*M.two z z.X z.p 1 = M.two z (c z*z.X) (c z*z.p) (c z) by
      unfold M.two; ring,u.cp]
  rw [show z.K*c z^4*M.two z z.X z.p 1 = z.K*c z^2*(c z^2*M.two z z.X z.p 1) by ring,
    e,u.kscale h]
  have k := u.two_null.mul (show y z*(1-u.t^2) ∈ u.R from (u.chart.y*(1-u.chart.t^2)).2)
  convert k using 1
  ring

theorem remainder (h : Path z) :
    (u.chart.remainder (u.D h)).val =
      c z^4*M.six z + y z*(36*y z*(1-u.t^2)+c z^4*M.four z) := by
  rw [Chart.remainder,Subalgebra.coe_add,Subalgebra.coe_mul,u.six_val h,u.four_val h]; rfl

theorem bands (h : Path z) :
    ∃ r, u.Null r ∧ u.Small (W z+(u.chart.remainder (u.D h)).val+r*y z) := by
  have low := u.lower h (M.lower h.toCorrect)
  have mid := u.two_scaled h
  have small := (M.five_low z).small u h.toCorrect (u.dalpha h)
  rw [pow_zero,mul_one] at small
  have cancel : z.G*z.r*y z = 1 := by
    rw [y,show z.G*z.r*(z.K/z.G) = z.K*z.r*(z.G/z.G) by ring,h.unit,div_self h.spin,one_mul]
  rw [h.M,mul_zero] at low
  refine ⟨_,low.add mid,?_⟩
  obtain ⟨a,b,hsmall⟩ := small
  refine ⟨-a,-b,?_⟩
  rw [W,u.remainder h,xc]
  simp only [Subalgebra.coe_neg]
  linear_combination -(c z^4*(M.six z+M.five z))*cancel - hsmall

theorem pole (h : Path z) : u.Null (W z + (u.chart.remainder (u.D h)).val) := by
  obtain ⟨r,k,e⟩ := u.bands h
  simpa only [add_sub_cancel_right] using
    (Null.small e).sub (k.mul (show y z ∈ u.R from u.chart.y.2))

theorem dW (h : Path z) : δ z (W z) =
    (4-2*a z-4*u.L-x z)*W z +
    x z^2*(3*M.pi z*c z^2*y z*(2*(-u.i*u.t)-l z*c z)) := by
  have hk : δ z z.K = 2*z.K*(1-x z) := by
    rw [act h,h.dK,div_eq_mul_inv,x,div_eq_mul_inv]
    have hn := mul_inv_cancel₀ u.pn
    linear_combination 2*z.K*hn
  have hl : z.K*l z = 1 := mul_inv_cancel₀ (left_ne_zero_of_mul_eq_one h.unit)
  have cube : δ z (x z^3) = 3*x z^2*δ z (x z) := by
    rw [pow_succ,pow_two]
    simp only [(δ z).leibniz,smul_eq_mul]; ring
  rw [W,(δ z).leibniz,(δ z).leibniz,(δ z).leibniz,(δ z).leibniz,
    cube,hk,dpi h,u.dx h,u.dc h,u.dy h]
  simp only [smul_eq_mul]
  linear_combination (3*x z^2*M.pi z*c z^2*y z*(2*(-u.i*u.t)-l z*c z))*hl

theorem third (h : Path z) : u.chart.Third (u.D h) := by
  have r := u.pole h
  have mem : W z ∈ u.R := by
    simpa only [add_sub_cancel_right] using sub_mem r.mem (u.chart.remainder (u.D h)).2
  let v : u.R := ⟨_,mem⟩
  apply (u.rules h).third v (Null.proj r)
  apply Null.proj
  change u.Null (δ z (W z) - (4-2*a z-4*u.L)*W z)
  have m : 3*M.pi z*c z^2*y z*(2*(-u.i*u.t)-l z*c z) ∈ u.R := by
    have hi : u.i ∈ u.R := u.R.algebraMap_mem _
    exact mul_mem (mul_mem (mul_mem (mul_mem (ofNat_mem _ _) u.pi_mem) (pow_mem u.cm 2))
      u.chart.y.2) (sub_mem (mul_mem (ofNat_mem _ _) (mul_mem (neg_mem hi) u.chart.t.2))
      (mul_mem u.lm u.cm))
  have X : u.Null (x z) := ⟨_,rfl,Chart.AxisIdeal.x u.chart⟩
  convert ((X.pow (by decide : 0 < 2)).mul m).sub (X.mul mem) using 1
  rw [u.dW h]; ring

end
end QS.RankTransverse.V.Fast.Angle.Signed
