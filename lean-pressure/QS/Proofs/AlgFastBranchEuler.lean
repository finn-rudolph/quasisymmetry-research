module

public import QS.Proofs.AlgFastBranchRatio
public import Mathlib.RingTheory.PowerSeries.Basic
import Mathlib.RingTheory.Localization.FractionRing

/-! Euler parametrization by positive spectral pieces. The scalar
ratio lemma kills the logarithmic part on the reduced component. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Fixed

noncomputable section

variable {A K : Type} [CommRing A] [Algebra ℂ A] [Field K] [Algebra ℂ K] {p : Fixed A}

structure Arc (p : Fixed A) (K : Type) [Field K] [Algebra ℂ K] where
  φ : A →ₐ[ℂ] PowerSeries K
  deriv : ∀ x n, PowerSeries.coeff n (φ (p.D x)) = (n:K) * PowerSeries.coeff n (φ x)
  center : ∀ x ∈ p.m, PowerSeries.coeff 0 (φ x) = 0
  moves : ∃ x n, 0 < n ∧ PowerSeries.coeff n (φ x) ≠ 0

namespace Image

variable (g : Image p K) (h : p.IntegralRates)

def coeff (x : A) (i : ℕ) := g.σ (p.piece i x)

theorem scalar (c : ℂ) (i : ℕ) :
    g.coeff (algebraMap ℂ A c) i = if i = 0 then algebraMap ℂ K c else 0 := by
  have hw : Weight p.D ((0:ℕ) : ℂ) (algebraMap ℂ A c) := by
    rw [Nat.cast_zero]
    exact .scalar _ _
  unfold coeff
  split
  · next e => rw [e,p.piece_same 0 hw,p.embed.commutes,g.σ.commutes]
  · next e => rw [p.piece_ne (Ne.symm e) hw,map_zero]

include h in
theorem constant {x : A} (hx : x ∈ p.m) : g.coeff x 0 = 0 := by
  apply g.zero
  apply h.detect (by decide : 0 < 1) (fun n => p.ev_weight n 0 x)
  rw [ev_piece,p.vanish.mpr (by rwa [pow_one]),map_zero]

def ps (h : p.IntegralRates) : A →ₐ[ℂ] PowerSeries K where
  toFun x := PowerSeries.mk (g.coeff x)
  map_zero' := by
    apply PowerSeries.ext
    intro n
    rw [PowerSeries.coeff_mk,map_zero]
    simp [coeff]
  map_one' := by
    apply PowerSeries.ext
    intro n
    rw [PowerSeries.coeff_mk, PowerSeries.coeff_one]
    simpa using g.scalar 1 n
  map_add' := by
    intro x y
    apply PowerSeries.ext
    intro n
    simp only [map_add,PowerSeries.coeff_mk,coeff]
  map_mul' := by
    intro x y
    apply PowerSeries.ext
    intro n
    have he : g.σ (p.piece n (x*y) - ∑ q ∈ Finset.HasAntidiagonal.antidiagonal n,
        p.piece q.1 x * p.piece q.2 y) = 0 := g.zero (h.product x y n)
    rw [map_sub,sub_eq_zero] at he
    simp only [PowerSeries.coeff_mul, PowerSeries.coeff_mk, coeff,he,map_mul,map_sum]
  commutes' := by
    intro c
    apply PowerSeries.ext
    intro n
    rw [PowerSeries.coeff_mk, PowerSeries.algebraMap_apply, PowerSeries.coeff_C, scalar]

theorem slot (x : A) (i : ℕ) : PowerSeries.coeff i (g.ps h x) = g.coeff x i :=
  PowerSeries.coeff_mk i (g.coeff x)

theorem stable_lower (i : ℕ) {a : p.Ring} (ha : g.σ a = 0) :
    g.σ (lower p.Δ i a) = 0 := by
  rw [lower_apply,map_sub,g.stable _ ha,map_smul,ha,smul_zero,sub_zero]

variable [IsDomain A] [IsNoetherianRing A] (hs : p.Surface) {x : A} (f : p.Falling x)

include h hs f in
theorem simple (i : ℕ) (hi : 0 < i) (a : p.Ring) (ha : p.Pure i a) :
    g.σ (lower p.Δ i a) = 0 := by
  let L := lower p.Δ i
  obtain ⟨m,hm⟩ := weight_iff.mp (ha (i+1))
  have hp (j : ℕ) : p.Pure i (L^[j] a) := by
    induction j with
    | zero => exact ha
    | succ j ih => rw [Function.iterate_succ_apply']; exact ih.down
  have he : g.σ (L^[m] a) = 0 := by
    apply g.zero
    apply h.detect (Nat.lt_succ_self i) (hp m)
    have aux (n j : ℕ) :
        p.ev n (L^[j] a) = (lower (p.jet n) i)^[j] (p.ev n a) := by
      induction j with
      | zero => rfl
      | succ j ih =>
        rw [Function.iterate_succ_apply',Function.iterate_succ_apply']
        change p.ev n (lower p.Δ i _) = _
        rw [lower_apply,lower_apply,map_sub,map_smul,ev_delta,ih]
    rw [aux,hm]
  clear hm hp
  induction m generalizing a with
  | zero => exact g.stable_lower i he
  | succ m ih =>
    rw [Function.iterate_succ_apply] at he
    have h₂ := ih (L a) ha.down he
    by_contra hn
    obtain ⟨c,hc⟩ := g.ratio h hs f hi ha ha.down hn
    have hz := g.stable_lower i (a := a-c • L a) (by rw [map_sub,map_smul,hc,sub_self])
    rw [map_sub,map_smul,map_sub,map_smul,h₂,smul_zero,sub_zero] at hz
    exact hn hz

include hs f in
theorem parametrize (hmove : ∃ i : ℕ, 0 < i ∧ ∃ y, g.coeff y i ≠ 0)
    (h : p.IntegralRates) : Nonempty (Arc p K) := by
  refine ⟨⟨g.ps h,?_,?_,?_⟩⟩
  · intro y n
    rw [g.slot,g.slot]
    cases n with
    | zero =>
      have hm : p.D y ∈ p.m := by
        obtain ⟨c,hc⟩ := p.residue y
        have hd := p.stable _ hc
        rwa [map_sub,p.D.map_algebraMap,sub_zero] at hd
      rw [g.constant h hm,Nat.cast_zero,zero_mul]
    | succ i =>
      have he := g.simple h hs f (i+1) (Nat.succ_pos _) _ (p.pure_piece _ y)
      rw [lower_apply,map_sub,sub_eq_zero,map_smul,Algebra.smul_def,map_natCast] at he
      unfold coeff
      rw [piece_diff]
      exact he
  · intro y hy
    rw [g.slot,g.constant h hy]
  obtain ⟨i,hi,y,hy⟩ := hmove
  exact ⟨y,i,hi,by rw [g.slot]; exact hy⟩

end Image

end

end QS.ParticularAlg.Fast.Branch.Fixed
