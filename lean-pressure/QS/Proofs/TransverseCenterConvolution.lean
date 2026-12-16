module

public import QS.Proofs.TransverseCenterCubic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Regular resonances on the section through the star.
Here slot n means coefficient 2n. Multiplying two functions vanishing
at the centre involves only strictly earlier slots. -/

@[expose] public section

namespace QS.RankTransverse.V.Fast.Angle.Chart.Trace

noncomputable section

variable {A : Type} [CommRing A] [Algebra ℂ A]
  {w : Chart A} {D : Derivation ℂ A A} {χ : A →ₐ[ℂ] ℂ}
  {K : Type} [Field K] [Algebra ℂ K] (p : Trace w D χ K)

theorem star_odd (g : w.Star χ) (f : w.Rules D) (hx : p.φ w.x = 0)
    (n : ℕ) (hn : Odd n) : ∀ z, p.coeff n z = 0 := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ (PowerSeries K)).injective
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    have prod := p.odd_product hn ih
    have ne (m : ℕ) (e : Even m) : (n:K)-m ≠ 0 := by
      apply sub_ne_zero.mpr
      intro h
      rw [Nat.cast_injective h] at hn
      exact (Nat.not_even_iff_odd.mpr hn) e
    have n₂ : (n:K)-2 ≠ 0 := by simpa using ne 2 (by decide)
    have n₄ : (n:K)-4 ≠ 0 := by simpa using ne 4 (by decide)
    have num (k : ℕ) [k.AtLeastTwo] : p.coeff n (OfNat.ofNat k) = 0 := p.num k _ hn.pos
    have scalar (k : ℂ) : p.coeff n (algebraMap ℂ A k) = 0 := by
      rw [coeff,p.φ.commutes,PowerSeries.algebraMap_apply,PowerSeries.coeff_C,ite_eq_right hn.pos.ne']
    have one : p.coeff n 1 = 0 := by simpa using scalar 1
    have x : p.coeff n w.x = 0 := by rw [coeff,hx,map_zero]
    have c : p.coeff n w.c = 0 := by rw [coeff,p.c,map_zero]
    have l : p.coeff n w.l = 0 := by rw [coeff,p.l,map_zero]
    have d (v : A) : (n:K)*p.coeff n v = p.coeff n (D v) := (p.deriv _ _).symm
    have ht := d w.t
    have hy := d w.y
    have hb := d w.b
    rw [f.dt] at ht
    rw [f.dy] at hy
    rw [f.db] at hb
    have ha := p.axis hx f.core.1
    have hs := p.axis hx f.core.2
    rw [map_mul,map_ofNat,map_sub] at ha hs
    have a := congrArg (PowerSeries.coeff n)
      (sub_eq_zero.mp ((mul_eq_zero.mp ha).resolve_left (by norm_num)))
    have s := congrArg (PowerSeries.coeff n)
      (sub_eq_zero.mp ((mul_eq_zero.mp hs).resolve_left (by norm_num)))
    change p.coeff n (D w.errA) = p.coeff n (w.speedA*w.errA) at a
    change p.coeff n (D w.errS) = p.coeff n (w.speedS*w.errS+w.link*w.errA) at s
    have A₀ : χ w.errA = 0 := by norm_num [errA,map_ofNat,g.a,g.y]
    have S₀ : χ w.errS = 0 := by norm_num [errS,map_ofNat,g.s,g.b,g.t,g.y]
    have L₀ : χ w.link = 0 := by norm_num [link,map_ofNat,g.a,g.s,g.b,g.t,g.y]
    rw [← d,prod,A₀,map_zero,zero_mul,add_zero] at a
    rw [← d,p.add,prod,prod,A₀,S₀,L₀,map_zero,zero_mul,zero_mul,zero_mul,add_zero,add_zero,add_zero] at s
    simp only [speedA,speedS,errA,errS,pow_two,p.add,p.sub,prod,num,one,map_mul,map_add,map_neg,
      map_sub,map_one,map_ofNat,map_zero,g.x,g.t,g.b,g.a,g.y,g.s,x] at a s ht hy hb
    have T : p.coeff n w.t = 0 := (mul_eq_zero.mp (show ((n:K)-4)*p.coeff n w.t = 0 by
      linear_combination ht)).resolve_left n₄
    have Y : p.coeff n w.y = 0 := (mul_eq_zero.mp (show ((n:K)-2)*p.coeff n w.y = 0 by
      linear_combination hy)).resolve_left n₂
    rw [Y] at a s
    have U : p.coeff n w.a = 0 := (mul_eq_zero.mp
      (show ((n:K)-4)*p.coeff n w.a = 0 by linear_combination a/4)).resolve_left n₄
    rw [T,U] at hb
    have M : p.coeff n w.s+2*p.coeff n w.b = 0 :=
      (mul_eq_zero.mp (show ((n:K)-4)*(p.coeff n w.s+2*p.coeff n w.b) = 0 by
        linear_combination s/16)).resolve_left n₄
    have B : p.coeff n w.b = 0 := (mul_eq_zero.mp
      (show ((n:K)-2)*p.coeff n w.b = 0 by linear_combination hb+M)).resolve_left n₂
    have S : p.coeff n w.s = 0 := by linear_combination M-2*B
    refine w.induction (fun z => p.coeff n z = 0) ?_ ?_ scalar x T U B S Y c l
    · intro i j m r; rw [p.add,m,r,add_zero]
    intro i j m r; rw [prod,m,r,mul_zero,mul_zero,add_zero]

def series (z : A) (n : ℕ) := p.coeff (2*n) z

def cross (x y : ℕ → K) (n : ℕ) :=
  ∑ i ∈ Finset.range (n-1), x (i+1)*y (n-1-i)

theorem convolution (odd : ∀ n : ℕ, Odd n → ∀ v, p.coeff n v = 0)
    (v z : A) (hv : χ v = 0) (hz : χ z = 0) :
    p.series (v*z) = cross (p.series v) (p.series z) := by
  funext n
  have e : p.series (v*z) n =
      ∑ i ∈ Finset.range (2*n+1), p.coeff i v*p.coeff (2*n-i) z := by
    simp only [series,coeff,map_mul,PowerSeries.coeff_mul,
      Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  have f (m : ℕ) :
      ∑ i ∈ Finset.range (2*m), p.coeff i v*p.coeff (2*n-i) z =
      ∑ i ∈ Finset.range m, p.series v i*p.series z (n-i) := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [Nat.mul_succ,Finset.sum_range_succ,Finset.sum_range_succ,ih,
        odd (2*m+1) ⟨m,rfl⟩,zero_mul,add_zero,Finset.sum_range_succ]
      simp only [series,Nat.mul_sub]
  rw [e,Finset.sum_range_succ,f,tsub_self,p.base,hz,map_zero,mul_zero,add_zero]
  cases n with
  | zero => simp [cross]
  | succ k =>
    rw [Finset.sum_range_succ']
    simp only [cross,series,mul_zero,p.base,hv,map_zero,zero_mul,add_zero,
      Nat.succ_sub_succ_eq_sub,Nat.sub_zero]

theorem series_add (x y : A) :
    p.series (x+y) = fun i => p.series x i+p.series y i := by
  funext i; exact p.add _ _ _

theorem series_sub (x y : A) :
    p.series (x-y) = fun i => p.series x i-p.series y i := by
  funext i; exact p.sub _ _ _

theorem series_scale (k : ℕ) [k.AtLeastTwo] (x : A) :
    p.series (OfNat.ofNat k*x) = fun i => OfNat.ofNat k*p.series x i := by
  funext i; exact p.scale k _ _

theorem series_deriv (v z : A) (e : p.φ (D v) = p.φ z) (n : ℕ) :
    2*(n:K)*p.series v n = p.series z n := by
  simp only [series,coeff,← e,p.deriv,Nat.cast_mul,Nat.cast_ofNat]

end
end QS.RankTransverse.V.Fast.Angle.Chart.Trace
