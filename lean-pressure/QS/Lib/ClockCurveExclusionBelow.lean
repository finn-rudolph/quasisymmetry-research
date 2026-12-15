module

public import QS.Lib.ClockCurveExclusionFractionEnd
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Remove the extra speed hypothesis from the integer lift.
With Y−tk bounded the first variation of Y/k below order one
vanishes. The two remaining Q,C equations are incompatible. -/

public section

namespace QS.ClockCurve.Curve

open ActiveClock TaylorField LaurentSeries IntermediateField

variable {u : Curve} {w : EndPlace u} {t : ℂ}

theorem Fraction.early (f : Fraction w) (ho : w.o f.e < -w.o u.k)
    {x : Ser} {a : ℂ} (h : (x-c a)*u.k ∈ w.reg) : f.Has x a 0 := by
  refine ⟨0,?_⟩
  have hh : w.small (u.k⁻¹/f.e) := by
    right
    rw [w.law.div (inv_ne_zero u.nk) f.nz,w.law.inv u.nk]
    exact sub_pos.mpr ho
  simp only [map_zero,zero_div,sub_zero]
  convert hh.mul h using 1
  have hn := u.nk
  field_simp

theorem Fraction.phase (f : Fraction w) (hk : w.o u.k = w.o u.z)
    (he : f.e = u.P-c (Complex.I*u.n)) (ht : t ≠ 0) :
    ∃ r d : ℂ, f.Has (u.z/u.k) (-u.n/(t*r)) d := by
  have ho : w.o (u.z/u.k) = 0 := by rw [w.law.div u.nz u.nk,hk,sub_self]
  have hn := div_ne_zero u.nz u.nk
  have hm := div_mem u.E_z u.state.1
  obtain ⟨a,ha⟩ := w.residue (u.mem_E.mp hm) (Or.inr ho.ge) u.nz w.pole.ne
  have ha' : a ≠ 0 := by
    intro hz
    rw [hz,map_zero,sub_zero] at ha
    exact (ha.resolve_left hn).ne ho.symm
  let x := u.z/u.k-c a
  have hx : x ∈ u.E := sub_mem hm (C_mem _ _)
  have hd : derivative ℂ x = -(u.z/u.k)*f.e := by
    rw [he]
    unfold x
    rw [map_sub,derivative_C,div_eq_mul_inv,derivative_mul,derivative_inv u.nk,u.Dz,P]
    have hk' := u.nk
    field_simp
    ring
  have hl : x/f.e ∈ w.reg := by
    by_cases hz : x = 0
    · rw [hz,zero_div]; exact w.reg.zero_mem
    have hh := (w.derivative_exact hx hz (ha.resolve_left hz).ne').2
    rw [hd,w.law.mul _ _ (neg_ne_zero.mpr hn) f.nz,w.law.neg hn,ho,zero_add] at hh
    right
    rw [w.law.div hz f.nz,hh,sub_self]
  obtain ⟨d,h⟩ := w.residue (u.mem_E.mp (div_mem hx f.alg)) hl u.nz w.pole.ne
  refine ⟨-u.n/(t*a),d,0,?_⟩
  have hc : -u.n/(t*(-u.n/(t*a))) = a := by
    have h₀ := u.nn
    field_simp
  rw [hc,map_zero,zero_div,sub_zero]
  exact h

theorem EndPlace.speed_regular (w : EndPlace u) (hk : w.o u.k = w.o u.z)
    (ht : t^2 = u.g) (hg : u.g ≠ 0) (hx : w.small (u.x-c (-Complex.I*u.n)))
    (hy : u.Y-c t*u.k ∈ w.reg) : u.firstSpeed ∈ w.reg := by
  have hl := hk.trans_lt w.pole
  let e := u.P-c (Complex.I*u.n)
  by_contra hn
  have he : e ≠ 0 := by
    intro hz
    apply hn
    change u.k*e ∈ w.reg
    rw [hz,mul_zero]
    exact w.reg.zero_mem
  have hp : 0 < w.o e := (w.speed_one hk).resolve_left he
  have ho : w.o e < -w.o u.k := by
    have hb : w.o (u.k*e) < 0 := lt_of_not_ge fun h => hn (Or.inr h)
    rw [w.law.mul _ _ u.nk he] at hb
    linarith
  let f : Fraction w := ⟨hl,e,sub_mem (div_mem (u.E_closed _ u.state.1) u.state.1)
    (C_mem _ _),he,hp,ho.ne,by linarith⟩
  have hi : f.order < 1 := by
    rw [Fraction.order,EndPlace.index,← hk,← neg_div,div_lt_iff_of_neg hl]
    change 1*w.o u.k < -w.o e
    linarith
  have ht' : t ≠ 0 := fun hh => hg (by rw [← ht,hh]; ring)
  obtain ⟨r,d,hz⟩ := f.phase hk rfl ht'
  have h₁ : f.Has u.x (-Complex.I*u.n) 0 := by
    apply f.early ho
    convert w.reg_tilt hk hx hy using 1
    rw [tilt,map_mul,map_neg]
    ring
  have h₂ : f.Has (u.Y/u.k) t 0 := by
    apply f.early ho
    rw [sub_mul,div_mul_cancel₀ _ u.nk]
    exact hy
  have h₃ : f.Has u.P (Complex.I*u.n) 1 := by
    refine ⟨0,Or.inl ?_⟩
    rw [map_zero,zero_div,sub_zero,map_one]
    exact sub_eq_zero.mpr (div_self he)
  exact (f.system ht hk h₁ h₃ h₂ hz).1.below ht' hi

end QS.ClockCurve.Curve
