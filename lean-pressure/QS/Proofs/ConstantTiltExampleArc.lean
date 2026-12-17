module

public import QS.Proofs.ConstantTiltExampleJets
public import QS.Defs.PressureGerms
import Mathlib.Analysis.SpecialFunctions.Trigonometric.ArctanDeriv
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-! The local tangent solution of X151 B, centered at p = 0. No inverse
of p or of the curvature derivative occurs at this turning point. -/

@[expose] public section

namespace QS.ConstantTiltExample

open Filter Topology PressureRowModel
open scoped ContDiff

noncomputable section

variable {n t k p : ℝ} {r : PressureProfiles} {f : ℝ → ℝ} {J : Set ℝ}

/-- Select an open interval around zero on which the tangent has no pole. -/
private theorem tangent (n t : ℝ) :
    ∃ (J : Set ℝ) (f : ℝ → ℝ), 0 ∈ J ∧ IsOpen J ∧ IsPreconnected J ∧ f 0 = 0 ∧
      (∀ l ∈ J, ContDiffAt ℝ ω f l) ∧ ∀ l ∈ J, HasDerivAt f (speed n t (f l)) l := by
  let a := Real.sqrt (3*t^2/4 + n^2)
  have ha : a^2 = 3*t^2/4 + n^2 := Real.sq_sqrt (by positivity)
  have hc : ContinuousAt (fun l : ℝ => Real.cos (a/2 * l)) 0 := by fun_prop
  have he : {l : ℝ | Real.cos (a/2 * l) ≠ 0} ∈ 𝓝 0 := hc.eventually_ne (by simp)
  obtain ⟨b, c, h0, hj⟩ := mem_nhds_iff_exists_Ioo_subset.mp he
  refine ⟨Set.Ioo b c, fun l => a * Real.tan (a/2 * l), h0, isOpen_Ioo, isPreconnected_Ioo,
    by simp, ?_, ?_⟩
  · intro l hl
    have hu : ContDiffAt ℝ ω (fun x => a/2 * x) l := by fun_prop
    exact contDiffAt_const.mul ((Real.contDiffAt_tan.mpr (hj hl)).comp l hu)
  · intro l hl
    have hu : HasDerivAt (fun x => a/2 * x) (a/2) l := by
      simpa using (hasDerivAt_id' l).const_mul (a/2)
    have hcos : Real.cos (a/2 * l) ≠ 0 := hj hl
    convert ((Real.hasDerivAt_tan hcos).comp l hu).const_mul a using 1 <;> try rfl
    rw [← Real.inv_one_add_tan_sq hcos, div_inv_eq_mul, speed]
    linear_combination -ha/2

def radius (n t p : ℝ) := (p^2 + t^2) / g n t

def curvature (n t : ℝ) (f : ℝ → ℝ) (l : ℝ) := Real.sqrt (radius n t (f l))

def data (r : PressureProfiles) (t : ℝ) (f : ℝ → ℝ) : PressureData where
  profiles := r
  modes := nonePresent
  k := curvature r.n t f
  τ l := t + r.I₂ - r.n / (curvature r.n t f l)^2
  σ l := -(slope r.n t (curvature r.n t f l) (f l)) / r.n

private theorem radius_pos (ht : t ≠ 0) (hg : 0 < g n t) (p : ℝ) : 0 < radius n t p :=
  div_pos (add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_ne_zero ht)) hg

private theorem cone_eq (ht : t ≠ 0) (hg : 0 < g r.n t) (f : ℝ → ℝ) (l : ℝ) :
    (f l)^2 = g r.n t * (data r t f).k l ^ 2 - t^2 := by
  change _ = g r.n t * (Real.sqrt (radius r.n t (f l)))^2 - t^2
  rw [Real.sq_sqrt (radius_pos ht hg _).le, radius, mul_div_cancel₀ _ hg.ne']
  ring

private theorem regular (hn : r.n ≠ 0) (ht : t ≠ 0) (hg : 0 < g r.n t) (ho : IsOpen J)
    (hf : ∀ l ∈ J, ContDiffAt ℝ ω f l) :
    (data r t f).RegularOn J ∧ (data r t f).AnalyticOn J := by
  have pos (l : ℝ) : 0 < curvature r.n t f l := Real.sqrt_pos.mpr (radius_pos ht hg _)
  have hk (l) (hl : l ∈ J) : ContDiffAt ℝ ω (curvature r.n t f) l :=
    (((hf l hl).pow 2 |>.add contDiffAt_const).div_const _).sqrt (radius_pos ht hg _).ne'
  have hu (l) (hl : l ∈ J) : ContDiffAt ℝ ω (data r t f).τ l :=
    contDiffAt_const.sub (contDiffAt_const.div ((hk l hl).pow 2) (pow_ne_zero _ (pos l).ne'))
  have hx (l) (hl : l ∈ J) : ContDiffAt ℝ ω (data r t f).σ l := by
    have hi := (hk l hl).inv (pos l).ne'
    exact ((contDiffAt_const.add (contDiffAt_const.mul (hi.pow 2))).mul
      (hf l hl)).neg.div_const _
  have smooth {u : ℝ → ℝ} (h : ∀ l ∈ J, ContDiffAt ℝ ω u l) : ContDiffOn ℝ ∞ u J :=
    fun l hl => ((h l hl).of_le (by simp)).contDiffWithinAt
  refine ⟨⟨ho, hn, fun l _ => pos l, smooth hk, smooth hu, smooth hx, ?_⟩,
    fun l hl => (hk l hl).analyticAt, fun l hl => (hu l hl).analyticAt,
    fun l hl => (hx l hl).analyticAt⟩
  intro j m _ _
  refine ⟨contDiffOn_const, contDiffOn_const, ?_⟩
  intro l _
  simp [data, nonePresent]

/-- On the cone the speed factors as (1/2 - c)(p² + t²), where
c = n / (t k²) is the correction to the half-slope. -/
private theorem factor (hn : n ≠ 0) (ht : t ≠ 0) (hk : k ≠ 0)
    (hp : p^2 = g n t * k^2 - t^2) :
    speed n t p = (1/2 - n*t⁻¹*(k⁻¹)^2) * (p^2 + t^2) := by
  rw [speed, hp, g]
  field_simp
  ring

private theorem curvature_rate (hn : r.n ≠ 0) (ht : t ≠ 0) (hg : 0 < g r.n t)
    (hr : (data r t f).RegularOn J) {l : ℝ} (hl : l ∈ J)
    (hf : HasDerivAt f (speed r.n t (f l)) l) :
    let k := (data r t f).k
    deriv k l = k l * ((1/2 - r.n*t⁻¹*((k l)⁻¹)^2) * f l) := by
  let k := (data r t f).k
  have he : (fun y => (f y)^2) = fun y => g r.n t * (k y)^2 - t^2 :=
    funext (cone_eq ht hg f)
  have hd := ((differentiableAt_k hr hl).hasDerivAt.pow 2).const_mul (g r.n t)
  have h := (hf.pow 2).unique (show HasDerivAt (fun y => (f y)^2) _ l from
    he.symm ▸ (hd.sub_const (t^2) : HasDerivAt (fun y => g r.n t * (k y)^2 - t^2) _ l))
  have hk : k l ≠ 0 := k_ne hr hl
  rw [factor hn ht hk (cone_eq ht hg f l), cone_eq ht hg f l] at h
  norm_num only [Nat.cast_ofNat, Nat.reduceSub, pow_one] at h
  apply mul_left_cancel₀ (show 2*g r.n t*k l ≠ 0 by positivity)
  dsimp only [k] at *
  linear_combination -h

/-- With x = (1/2+c)p, Dx - x² simplifies to
-2c p² + (1/4 - c²)t². -/
private theorem tilt_rate (hn : r.n ≠ 0) (ht : t ≠ 0) (hg : 0 < g r.n t)
    (hr : (data r t f).RegularOn J) {l : ℝ} (hl : l ∈ J)
    (hf : HasDerivAt f (speed r.n t (f l)) l) :
    let k := (data r t f).k
    let x := fun y => slope r.n t (k y) (f y)
    HasDerivAt x (x l ^ 2 + r.n^2 * (1 - 1 / (k l)^4) + 2*r.n*t / (k l)^2) l := by
  let k := (data r t f).k
  let c := r.n*t⁻¹*((k l)⁻¹)^2
  have hk : k l ≠ 0 := k_ne hr hl
  have hd : HasDerivAt k (k l * ((1/2-c)*f l)) l := by
    rw [← show deriv k l = k l * ((1/2-c)*f l) from curvature_rate hn ht hg hr hl hf]
    exact (differentiableAt_k hr hl).hasDerivAt
  have hc : HasDerivAt (fun y => r.n*t⁻¹*((k y)⁻¹)^2) (-2*c*(1/2-c)*f l) l := by
    convert ((hd.inv hk).pow 2).const_mul (r.n*t⁻¹) using 1
    simp only [Pi.inv_apply, Nat.cast_ofNat, Nat.reduceSub, pow_one]
    dsimp only [c]
    field_simp
  have hp := cone_eq ht hg f l
  have hs : speed r.n t (f l) = (1/2-c) * ((f l)^2 + t^2) := factor hn ht hk hp
  have he : (-2*c*(1/2-c)*f l) * f l + (1/2+c) * speed r.n t (f l) -
      ((1/2+c) * f l)^2 = r.n^2 * (1 - 1 / (k l)^4) + 2*r.n*t / (k l)^2 := by
    calc
      _ = -2*c*(f l)^2 + (1/4-c^2)*t^2 := by rw [hs]; ring
      _ = _ := by
        change (f l)^2 = g r.n t * (k l)^2 - t^2 at hp
        rw [hp, g]
        dsimp only [c]
        field_simp
        ring
  convert (hc.const_add (1/2)).mul hf using 1 <;> try rfl
  change ((1/2+c)*f l)^2 + r.n^2 * (1 - 1 / (k l)^4) + 2*r.n*t / (k l)^2 = _
  linear_combination -he

private theorem riccati (hn : r.n ≠ 0) (ht : t ≠ 0) (hg : 0 < g r.n t)
    (hr : (data r t f).RegularOn J) (hf : ∀ l ∈ J, HasDerivAt f (speed r.n t (f l)) l) :
    (data r t f).RiccatiOn J := by
  intro l hl
  let k := (data r t f).k l
  let x := slope r.n t k (f l)
  have hk : k ≠ 0 := k_ne hr hl
  have hs : deriv (data r t f).σ l =
      -(x^2 + r.n^2 * (1 - 1 / k^4) + 2*r.n*t / k^2) / r.n :=
    ((tilt_rate hn ht hg hr hl (hf l hl)).neg.div_const r.n).deriv
  rw [hs]
  change 2 * (t + r.I₂ - r.n / k^2) + k^2 * _ + r.n * ((k^2)⁻¹ +
    k^2 * (1 + (-x/r.n)^2)) = 2 * r.I₂
  field_simp
  ring

private theorem p_eq (hn : r.n ≠ 0) (ht : t ≠ 0) (hg : 0 < g r.n t)
    (hr : (data r t f).RegularOn J) (hf : ∀ l ∈ J, HasDerivAt f (speed r.n t (f l)) l) :
    ∀ l ∈ J, (data r t f).pD l = f l := by
  intro l hl
  have hk := k_ne hr hl
  rw [PressureData.pD, curvature_rate hn ht hg hr hl (hf l hl), mul_div_cancel_left₀ _ hk]
  change _ + -r.n * (-slope r.n t ((data r t f).k l) (f l) / r.n) = _
  rw [neg_mul, mul_div_cancel₀ _ hn, neg_neg, slope]
  ring

private theorem moving (ht : t ≠ 0) (hg : 0 < g r.n t)
    (h0 : 0 ∈ J) (ho : IsOpen J) (hz : f 0 = 0)
    (hf : HasDerivAt f (speed r.n t (f 0)) 0) : (data r t f).MovesOn J := by
  by_contra hm
  have he : f =ᶠ[𝓝 0] fun _ => 0 := by
    apply eventuallyEq_of_mem (ho.mem_nhds h0)
    intro l hl
    have hk : (data r t f).k l = (data r t f).k 0 :=
      by_contra fun h => hm ⟨l, hl, 0, h0, h⟩
    have ep := cone_eq ht hg f l
    rw [hk, ← cone_eq ht hg f 0, hz] at ep
    exact sq_eq_zero_iff.mp (by simpa using ep)
  have h := hf.deriv.symm.trans (he.deriv_eq.trans (deriv_const _ _))
  have hs : 0 < speed r.n t (f 0) := by unfold speed; positivity
  exact hs.ne' h

/-- A moving analytic P₄ arc, keeping the three identities needed for
the place calculation in the lower germ field. -/
theorem arc (hc : checked) :
    ∃ (d : PressureData) (J : Set ℝ) (t : ℝ), 0 ∈ J ∧ IsPreconnected J ∧
      d.RegularOn J ∧ d.AnalyticOn J ∧ d.MovesOn J ∧ d.ParticularThrough J 3 ∧
      Pressure.P4 d J ∧ t ≠ 0 ∧ (∀ l ∈ J, d.Yc l = t) ∧ d.pD 0 = 0 ∧
      0 < g d.profiles.n t ∧
      (∀ l ∈ J, d.pD l ^ 2 = g d.profiles.n t * d.k l ^ 2 - t^2) ∧
      (∀ l ∈ J, d.x l = slope d.profiles.n t (d.k l) (d.pD l)) := by
  obtain ⟨r, t, hn, ht, hg, h4⟩ := profiles_exist hc
  obtain ⟨J, f, h0, ho, hj, hz, ha, hf⟩ := tangent r.n t
  let d := data r t f
  obtain ⟨hr, han⟩ := regular hn ht hg ho ha
  have hp := p_eq hn ht hg hr hf
  have hY (l : ℝ) (_ : l ∈ J) : d.Yc l = t := by
    change t + r.I₂ - r.n / (d.k l)^2 - r.I₂ + r.n / (d.k l)^2 = t
    ring
  have hq (l : ℝ) (hl : l ∈ J) : d.pD l ^ 2 = g r.n t * d.k l ^ 2 - t^2 := by
    rw [hp l hl]; exact cone_eq ht hg f l
  have hx (l : ℝ) (hl : l ∈ J) : d.x l = slope r.n t (d.k l) (d.pD l) := by
    rw [hp l hl]
    change -r.n * (-slope r.n t (d.k l) (f l) / r.n) = _
    rw [neg_mul, mul_div_cancel₀ _ hn, neg_neg]
  refine ⟨d, J, t, h0, hj, hr, han, moving ht hg h0 ho hz (hf 0 h0),
    fun _ _ _ _ _ _ => ⟨rfl, rfl⟩, ?_, ht, hY, (hp 0 h0).trans hz, hg, hq, hx⟩
  apply h4 d J rfl rfl hr (riccati hn ht hg hr hf) hY _ hq hx
  intro l hl
  rw [hp l hl]
  exact (hf l hl).congr_of_eventuallyEq (eventuallyEq_of_mem (ho.mem_nhds hl) hp)

end
end QS.ConstantTiltExample
