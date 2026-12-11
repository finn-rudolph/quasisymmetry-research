module

public import QS.Lib.ConstantCurvatureGerm
public import QS.Lib.ConstantCurvaturePoleSound
import Mathlib.Analysis.Complex.Polynomial.Basic

/-! Read the leading letter of each test at a pole of x. A zero coefficient on the
small boundary allows the quadrupole to decay faster than x⁻¹. -/

@[expose] public section
namespace QS.TStar.FixedCurvature.Pole
open ChartCalc LaurentBoundary LaurentSeries HahnSeries
noncomputable section


theorem pole_scale (f : Series) {n : ℤ} (hf : f.orderTop = n) (hn : n < 0) :
    ∃ κ : ℂ, κ ≠ 0 ∧ At κ f n 1 := by
  have hp : 0 < (-n).toNat := by omega
  obtain ⟨u,hu⟩ := IsAlgClosed.exists_pow_nat_eq (f.coeff n) hp
  have hun : u ≠ 0 := by
    rintro rfl
    rw [zero_pow hp.ne'] at hu
    exact coeff_orderTop_ne hf hu.symm
  refine ⟨u⁻¹,inv_ne_zero hun,hf.ge,?_⟩
  rw [mul_one,← hu,← zpow_natCast,Int.toNat_of_nonneg (by omega : 0 ≤ -n),zpow_neg,inv_zpow]

structure Boundary (g : Germ) (left : Bool) where
  κ : ℂ
  n : ℤ
  m : ℤ
  A : ℂ
  unit : κ ≠ 0
  neg : n < 0
  mean : At κ g.x n 1
  primary : At κ (g.primary left) m A

namespace Boundary
variable {g : Germ} {left : Bool} (b : Boundary g left)
def p : ℚ := (b.m : ℚ)/b.n
def args (i : ℕ) : ℂ :=
  if i=0 then b.p else if i=1 then g.tau else if i=2 then g.dl else if i=3 then Complex.I
  else if i=17 then b.A else g.profile (i-4)

include b in
theorem x_ne : g.x ≠ 0 := by
  have h := b.mean.eq_order b.unit one_ne_zero
  rintro he
  rw [he,orderTop_zero] at h
  exact WithTop.top_ne_coe h

include b in
theorem deriv_ne : derivative ℂ g.x ≠ 0 := by
  have h := derivative_orderTop_of_ne_zero_exponent _ (b.mean.eq_order b.unit one_ne_zero) b.neg.ne
  rintro he
  rw [he,orderTop_zero] at h
  exact WithTop.top_ne_coe h

theorem theta_at {f : Series} {i : ℤ} {a : ℂ} (h : At b.κ f i a) :
    At b.κ (g.theta f) i ((i : ℂ)/b.n*a) := by
  let : CharZero Series := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
  have hd := b.mean.derivative b.unit
  have hn : (b.n : ℂ) ≠ 0 := by exact_mod_cast b.neg.ne
  have hi := hd.inv b.unit (by simp [b.unit,hn])
  have hp := ((b.mean.mul hi b.unit).mul (h.derivative b.unit) b.unit)
  rw [Germ.theta_apply,div_eq_mul_inv]
  convert hp using 1 <;> first | omega | field_simp [b.unit,hn]

theorem iter_at (j : ℕ) :
    At b.κ (g.theta^[j] (g.primary left)) b.m (b.A*(b.p : ℂ)^j) := by
  induction j with
  | zero => simpa using b.primary
  | succ j ih =>
    rw [Function.iterate_succ_apply',pow_succ]
    convert b.theta_at ih using 1
    push_cast [p]
    ring

theorem at_sub {f h : Series} {i : ℤ} {a c : ℂ}
    (hf : At b.κ f i a) (hh : At b.κ h i c) : At b.κ (f-h) i (a-c) := by
  simpa only [sub_eq_add_neg] using hf.add hh.neg

def smallTop (s : Test) : ℂ := if s.low then 0 else b.A

/-- Both quadrupoles at order n, for the diagonal and small-component tests. -/
theorem positions (h : g.Solves) (s : Test) (hm : b.m = if s.low then -b.n else b.n) :
    At b.κ g.c b.n (if left then b.smallTop s else 1-b.smallTop s) ∧
    At b.κ g.d b.n (if left then 1-b.smallTop s else b.smallTop s) := by
  have hy : At b.κ (g.primary left) b.n (b.smallTop s) := by
    by_cases hl : s.low
    · have ht := b.primary.lower (j := b.n) (by have := b.neg; rw [hm,if_pos hl]; omega)
      simpa [smallTop,hl] using ht
    · simpa [hm,smallTop,hl] using b.primary
  have hz := b.at_sub b.mean hy
  cases left
  · change At b.κ g.c b.n _ ∧ At b.κ g.d b.n _
    exact ⟨by simpa [Germ.primary,← h.sum] using hz,hy⟩
  · change At b.κ g.c b.n _ ∧ At b.κ g.d b.n _
    exact ⟨hy,by simpa [Germ.primary,← h.sum] using hz⟩

theorem dx_at (h : g.Solves) (s : Test) (hm : b.m = if s.low then -b.n else b.n) :
    At b.κ g.dx (b.n+b.n) (-1) := by
  have ht := (At.constant b.κ (g.dl*g.tau/2)).lower b.neg
  have ha := b.at_sub b.mean ht
  have haf : At b.κ g.a b.n 1 := by
    simpa only [Germ.a,map_div₀,map_mul,map_ofNat,sub_zero] using ha
  have hc := (b.positions h s hm).1
  have hc' := (At.constant b.κ (2*g.dl*g.tau)).mul hc b.unit
  rw [zero_add] at hc'
  have hc'' := hc'.lower (j := b.n+b.n) (by have := b.neg; omega)
  have hf := (At.constant b.κ (g.profile 0)).lower (j := b.n+b.n) (by have := b.neg; omega)
  have hz := b.at_sub (b.at_sub hf (haf.mul haf b.unit)) hc''
  simpa only [Germ.dx,pow_two,map_mul,map_ofNat,one_mul,zero_sub,sub_zero] using hz

theorem time_at (h : g.Solves) (s : Test) (hm : b.m = if s.low then -b.n else b.n)
    {f : Series} {i : ℤ} {a : ℂ} (hf : At b.κ f i a) :
    At b.κ (g.time f) (i+b.n) (-(i : ℂ)/b.n*a) := by
  let : CharZero Series := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
  have hp := (((b.dx_at h s hm).mul (b.mean.inv b.unit one_ne_zero) b.unit).mul (b.theta_at hf) b.unit)
  have he : g.time f = (g.dx*g.x⁻¹)*g.theta f := by
    rw [← h.flow,Germ.time_apply,Germ.time_apply,Germ.theta_apply]
    field_simp [b.x_ne,b.deriv_ne]
    exact (mul_div_cancel_right₀ _ b.deriv_ne).symm
  rw [he]
  convert hp using 1 <;> first | omega | simp <;> ring

end Boundary
end
end QS.TStar.FixedCurvature.Pole
