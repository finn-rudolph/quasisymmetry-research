module

public import QS.Proofs.AlgFastBranchFall
import Mathlib.Tactic.Ring

/-! The finite positive quotients detect homogeneous elements in
weights below the order of the jet. Distinct weights separate. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Fixed

noncomputable section

variable {A : Type} [CommRing A] [Algebra ℂ A] (p : Fixed A)

def Pure (i : ℕ) (x : p.Ring) : Prop :=
  ∀ n, Weight (p.jet n) i (p.ev n x)

theorem pure_piece (i : ℕ) (x : A) : p.Pure i (p.piece i x) := fun n => p.ev_weight n i x

variable {p} {x y : p.Ring} {i j : ℕ}

theorem Pure.mul (a : p.Pure i x) (b : p.Pure j y) : p.Pure (i+j) (x*y) := by
  intro n
  rw [Nat.cast_add,map_mul]
  exact (a n).mul (b n)

theorem Pure.pow (a : p.Pure i x) (k : ℕ) : p.Pure (k*i) (x^k) := by
  intro n
  rw [Nat.cast_mul,map_pow]
  exact (a n).pow k

theorem Pure.smul (a : p.Pure i x) (c : ℂ) : p.Pure i (c • x) := by
  intro n
  rw [map_smul]
  exact (a n).smul _

theorem Pure.sum {ι : Type} (s : Finset ι) {f : ι → p.Ring}
    (hf : ∀ j, p.Pure i (f j)) : p.Pure i (∑ j ∈ s, f j) := by
  intro n
  rw [map_sum]
  exact Weight.sum _ fun j => hf j n

theorem Pure.step {n : ℕ} (a : p.Pure i x) (hn : 1 ≤ n) :
    Weight (p.drift n) i (p.step hn x) :=
  (a n).map (p.factor hn).toLinearMap (p.factor_diff hn)

theorem Pure.down (a : p.Pure i x) : p.Pure i (lower p.Δ i x) := by
  intro n
  rw [lower_apply,map_sub,map_smul,ev_delta]
  exact (a n).down

theorem lift_low {n k : ℕ} (hk : k ≤ n) (hn : 1 ≤ n)
    {x : A} (hx : x ∈ p.low k) : ∃ y ∈ p.low n, p.q k x = p.q k y := by
  unfold low at hx
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨hm,a,ha,hw⟩ := hx
    obtain ⟨y,hy⟩ := p.onto n (p.part n a (p.q n x))
    let _ := p.finite k
    refine ⟨y,p.project_nonpos hm ha hn hy,?_⟩
    rw [← p.cut_q hk y,hy,← p.part_cut,p.cut_q]
    exact hw.proj_same.symm
  | zero => exact ⟨0,zero_mem _,rfl⟩
  | add _ _ _ _ ih jh =>
    obtain ⟨a,ha,he⟩ := ih
    obtain ⟨b,hb,hf⟩ := jh
    exact ⟨a+b,add_mem ha hb,by rw [map_add,he,hf,map_add]⟩
  | smul c _ _ ih =>
    obtain ⟨a,ha,he⟩ := ih
    exact ⟨c*a,Ideal.mul_mem_left _ _ ha,by rw [smul_eq_mul,map_mul,he,map_mul]⟩

variable (h : p.IntegralRates)
include h

theorem IntegralRates.read {k : ℕ} (hi : i < k)
    (hx : p.Pure i x) (he : p.step (by omega : 1 ≤ k) x = 0) : x ∈ p.closed := by
  have hk : 1 ≤ k := by omega
  rw [p.closed_mem]
  intro n hn
  obtain ⟨z,hz⟩ := p.onto k (p.ev k x)
  have hz' : z ∈ p.low k := by
    apply p.red_zero.mp
    change p.factor hk (p.q k z) = 0
    rw [hz]
    exact he
  rcases le_or_gt n k with hnk|hnk
  · change p.factor hn (p.ev n x) = 0
    rw [← p.ev_cut hnk,← hz,p.cut_q]
    exact p.red_zero.mpr (p.low_anti hnk hz')
  obtain ⟨a,ha⟩ := p.onto n (p.ev n x)
  obtain ⟨b,hb,he⟩ := lift_low hnk.le hn hz'
  have hm : a-b ∈ p.m^k := p.vanish.mp (by
    rw [map_sub,← he,hz,← p.cut_q hnk.le a,ha,p.ev_cut,sub_self])
  have hh := h.high n (by omega) k hk hm
  rw [map_sub,p.red_zero.mpr hb,sub_zero] at hh
  change Above (p.drift n) k (p.factor hn (p.q n a)) at hh
  rw [ha] at hh
  let _ := p.red_finite hn
  by_contra hne
  obtain ⟨j,hj,hji⟩ := hh.detect hne (hx.step hn)
  exact (not_le.mpr hi) ((Nat.cast_injective hji : j = i) ▸ hj)

theorem IntegralRates.separate {m n : ℕ} {w : Fin m → ℕ} (hi : Function.Injective w)
    (hn : 1 ≤ n) (hw : ∀ i, w i < n)
    (f : Fin m → p.Ring) (hf : ∀ i, p.Pure (w i) (f i))
    (hs : ∑ i, p.step hn (f i) = 0) (i : Fin m) : f i ∈ p.closed := by
  let _ := p.red_finite hn
  apply h.read (hw i) (hf i)
  have he := congrArg (proj (p.drift n) (w i)) hs
  rw [map_zero,map_sum,Finset.sum_eq_single i] at he
  · exact ((hf i).step hn).proj_same.symm.trans he
  · intro j _ hji
    exact ((hf j).step hn).proj_ne (Nat.cast_injective.ne (hi.ne hji))
  · simp

end

end QS.ParticularAlg.Fast.Branch.Fixed
