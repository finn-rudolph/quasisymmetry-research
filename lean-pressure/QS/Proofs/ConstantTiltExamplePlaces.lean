module

public import QS.Proofs.ConstantTiltExampleArc
public import QS.Statements.ParticularPlaces_witness
import QS.Lib.ParticularPlaceCompact
import QS.Lib.ParticularPlaceGerm
import QS.Lib.ParticularPlaceLimits
import QS.Proofs.ParticularAlgState
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Tactic.Ring

/-! Algebraicity and pole behavior in the specified field of the eight
lower germs. The argument works at every center, including the turn.
It gives both poles at every place over infinity. -/

public section

namespace QS.ConstantTiltExample

open PressurePlace Pressure PressureRowModel Filter Topology
open scoped WithZero LaurentSeries ContDiff

variable {F : IntermediateField ℂ ℂ⸨X⸩} {v : Valuation F ℤᵐ⁰}
  {k p x : F} {a b c : ℂ}

/-- The two factors multiplying p in x and p - x are units at infinity,
both with residue 1/2. -/
private theorem at_pole (hv : IsPlace v) (hk : 1 < v k) (hc : c ≠ 0)
    (hp : p^2 = algebraMap ℂ F c * k^2 - algebraMap ℂ F a)
    (hx : x = (algebraMap ℂ F (1/2) + algebraMap ℂ F b / k^2) * p) :
    1 < v x ∧ 1 < v (p - x) := by
  let R := algebraMap ℂ F
  have hK := sq_pole hk
  have hP : 1 < v p := by
    by_contra! h
    have hh := v.map_add_le (reg_pow h 2) (hv.const_le a)
    rw [hp, sub_add_cancel, map_mul, hv.const_eq hc, one_mul] at hh
    exact hK.not_ge hh
  have hq : HasLimit v (R b / k^2) 0 :=
    limit_zero.mpr (small_of_reg_div_pole (hv.const_le b) hK)
  have hu : v (R (1/2) + R b / k^2) = 1 :=
    ((limit_const v (1/2)).add hq).unit hv (by norm_num)
  have hw : v (R (1/2) - R b / k^2) = 1 :=
    ((limit_const v (1/2)).sub hq).unit hv (by norm_num)
  have he : p - x = (R (1/2) - R b / k^2) * p := by
    have hh : R (1/2) + R (1/2) = 1 := by rw [← map_add]; norm_num
    rw [hx]
    change p - (R (1/2) + R b / k^2) * p = _
    linear_combination -p * hh
  rw [he, hx, map_mul, map_mul, hu, hw, one_mul]
  exact ⟨hP, hP⟩

variable {d : PressureData} {J : Set ℝ} {s t : ℝ}

/-- The quadratic relation makes p algebraic over ℂ(k), and x is then
rational in k and p. Use the same Taylor identities for all three
valuation tests, in the field at this very center. -/
private theorem germs (hr : d.RegularOn J) (hs : s ∈ J)
    (hy : ∀ l ∈ J, d.Yc l = t)
    (hp : ∀ l ∈ J, d.pD l ^ 2 = g d.profiles.n t * d.k l ^ 2 - t^2)
    (hx : ∀ l ∈ J, d.x l = slope d.profiles.n t (d.k l) (d.pD l)) :
    let k := d.coord s 0
    let p := d.coord s 2
    let R := algebraMap ℂ (d.germField s)
    d.LowerAlgebraicAt s ∧ d.coord s 3 = R (t : ℂ) ∧
      p^2 = R (g d.profiles.n t : ℂ) * k^2 - R ((t^2 : ℝ) : ℂ) ∧
      d.germX s = (R (1/2) + R ((d.profiles.n * t⁻¹ : ℝ) : ℂ) / k^2) * p := by
  have hJ := hr.isOpen.mem_nhds hs
  have hk := hr.curvature.contDiffAt hJ
  have hd := (contDiffOn_pD hr).contDiffAt hJ
  have hK := pow_ne_zero 2 (k_ne hr hs)
  let A := algebraMap ℂ ℂ⸨X⸩
  let u := taylorAt d.k s
  have eY : taylorAt d.Yc s = A (t : ℂ) := by
    rw [taylor_congr (g := fun _ => t) (eventually_of_mem hJ hy), taylor_const]
  have ep : taylorAt d.pD s ^ 2 = A (g d.profiles.n t : ℂ) * u^2 - A ((t^2 : ℝ) : ℂ) := by
    have he := taylor_congr (f := fun l => d.pD l ^ 2)
      (g := fun l => g d.profiles.n t * d.k l ^ 2 - t^2) (eventually_of_mem hJ hp)
    rw [taylor_pow hd, taylor_sub (contDiffAt_const.mul (hk.pow 2)) contDiffAt_const,
      taylor_mul contDiffAt_const (hk.pow 2), taylor_pow hk, taylor_const, taylor_const] at he
    exact he
  have ex : taylorAt d.x s =
      (A (1/2) + A ((d.profiles.n * t⁻¹ : ℝ) : ℂ) / u^2) * taylorAt d.pD s := by
    have he : d.x =ᶠ[𝓝 s] fun l => (1/2 + d.profiles.n * t⁻¹ / d.k l ^ 2) * d.pD l := by
      filter_upwards [hJ] with l hl
      rw [hx l hl, slope, div_eq_mul_inv (d.profiles.n * t⁻¹), inv_pow]
    have hq : ContDiffAt ℝ ∞ (fun l => d.profiles.n * t⁻¹ / d.k l ^ 2) s :=
      contDiffAt_const.div (hk.pow 2) hK
    rw [taylor_congr he, taylor_mul (contDiffAt_const.add hq) hd, taylor_add contDiffAt_const hq,
      taylor_div contDiffAt_const (hk.pow 2) hK, taylor_pow hk, taylor_const, taylor_const,
      Complex.ofReal_div, Complex.ofReal_one, Complex.ofReal_ofNat]
  have hi : Function.Injective (d.germField s).val := (d.germField s).val.injective
  refine ⟨?_, ?_, ?_, ?_⟩
  · have h2 : u ^ 2 ∈ ParticularAlg.alg u := pow_mem (ParticularAlg.self_mem u) 2
    have hp' : taylorAt d.pD s ∈ ParticularAlg.alg u := by
      apply ParticularAlg.sq_mem
      rw [ep]
      exact sub_mem (mul_mem (ParticularAlg.const_mem u _) h2) (ParticularAlg.const_mem u _)
    refine ParticularAlg.lower_of_three hr hs ?_ hp' ?_
    · rw [ParticularAlg.taylor_Gc hr hs, eY]
      exact add_mem (pow_mem hp' 2) (pow_mem (ParticularAlg.const_mem u _) 2)
    · rw [ex]
      exact mul_mem (add_mem (ParticularAlg.const_mem u _)
        (div_mem (ParticularAlg.const_mem u _) h2)) hp'
  · apply hi
    rw [AlgHom.commutes]
    exact eY
  · apply hi
    simp only [map_sub, map_pow, map_mul, AlgHom.commutes]
    exact ep
  · apply hi
    simp only [map_mul, map_add, map_pow, map_div₀, AlgHom.commutes]
    rw [show (d.germField s).val (d.germX s) = taylorAt d.x s from taylor_x _ _]
    simpa only [A, map_div₀] using! ex

/-- Second conjunct of 21's witness, subject only to the closed integer
calculation on the three pressure rows. -/
theorem places (hc : checked) :
    ∃ (d : PressureData) (J : Set ℝ) (t : ℝ), 0 ∈ J ∧ IsPreconnected J ∧
      d.RegularOn J ∧ d.AnalyticOn J ∧ d.MovesOn J ∧ d.ParticularThrough J 3 ∧
      Pressure.P4 d J ∧ d.LowerAlgebraicAt 0 ∧ t ≠ 0 ∧ (∀ l ∈ J, d.Yc l = t) ∧ d.pD 0 = 0 ∧
      ∃ v : Valuation (d.germField 0) ℤᵐ⁰, IsPlace v ∧ 1 < v (d.coord 0 0) ∧
        1 < v (d.germX 0) ∧ 1 < v (d.coord 0 2 - d.germX 0) ∧ v (d.coord 0 3) ≤ 1 := by
  obtain ⟨d,J,t,h0,hj,hr,ha,hm,hpt,h4,ht,hy,hz,hg,hp,hx⟩ := arc hc
  obtain ⟨halg,eY,ep,ex⟩ := germs hr h0 hy hp hx
  have h := germ_curve hj hr hm ha h0 halg
  obtain ⟨v,hv,hk⟩ := h.pole h.diff_k_ne
  obtain ⟨hX,hL⟩ := at_pole hv hk (Complex.ofReal_ne_zero.mpr hg.ne') ep ex
  exact ⟨d,J,t,h0,hj,hr,ha,hm,hpt,h4,halg,ht,hy,hz,v,hv,hk,hX,hL,
    by rw [eY]; exact hv.const_le _⟩

end QS.ConstantTiltExample
