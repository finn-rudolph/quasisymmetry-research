module

public import QS.Proofs.AlgFastBranchRise
import Mathlib.Tactic.Ring

/-! Spectral bounds on the finite positive quotients. A weight d is
detected already in jet d+1. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Fixed

noncomputable section

variable {A : Type} [CommRing A] [Algebra ℂ A] {p : Fixed A} {x : A}

theorem Split.lift (h : p.Split x) (n : ℕ) (hn : 2 ≤ n) :
    ∃ y : A, Above (p.drift n) 1 (p.red n y) ∧ p.q 2 y = p.q 2 x := by
  let _ := p.finite 2
  let _ := p.finite n
  have h₁ : 1 ≤ n := by omega
  induction h with
  | @pos x i hi hw =>
    obtain ⟨b,hb⟩ := p.onto n (p.part n i (p.q n x))
    refine ⟨b,.pure hi ?_,?_⟩
    · exact (show Weight (p.jet n) i (p.q n b) by rw [hb]; exact proj_weight _ _ _).map
        (p.factor h₁).toLinearMap (p.factor_diff h₁)
    rw [← p.cut_q hn,hb,← p.part_cut,p.cut_q]
    exact hw.proj_same
  | @nonpos x a hx ha hw =>
    obtain ⟨b,hb⟩ := p.onto n (p.part n a (p.q n x))
    refine ⟨b,?_,?_⟩
    · rw [p.red_zero.mpr (p.project_nonpos hx ha h₁ hb)]
      exact .zero _ _
    rw [← p.cut_q hn,hb,← p.part_cut,p.cut_q]
    exact hw.proj_same
  | add _ _ ih jh =>
    obtain ⟨x,hx,he⟩ := ih
    obtain ⟨y,hy,hf⟩ := jh
    exact ⟨x+y, by rw [map_add]; exact .add hx hy,by rw [map_add,he,hf,map_add]⟩

variable (h : p.IntegralRates)
include h

private theorem approx_red (n : ℕ) (hn : 2 ≤ n) (k : ℕ) (hk : 1 ≤ k) (hx : x ∈ p.m^k) :
    ∃ y : A, Above (p.drift n) k (p.red n y) ∧ x-y ∈ p.m^(k+1) := by
  induction k, hk using Nat.le_induction generalizing x with
  | base =>
    rw [pow_one] at hx
    obtain ⟨y,hy,he⟩ := (h x hx).lift n hn
    exact ⟨y,hy,(p.vanish).mp (by rw [map_sub, he, sub_self])⟩
  | succ k hk ih =>
    rw [pow_succ] at hx
    refine Submodule.mul_induction_on hx ?_ ?_
    · intro a ha b hb
      obtain ⟨y,hy,hay⟩ := ih ha
      obtain ⟨z,hz,he⟩ := (h b hb).lift n hn
      have hbz : b-z ∈ p.m^2 := p.vanish.mp (by rw [map_sub, he, sub_self])
      have hym : y ∈ p.m^k := by
        simpa using sub_mem ha (Ideal.pow_le_pow_right (Nat.le_succ k) hay)
      refine ⟨y*z,by rw [map_mul]; exact hy.mul hz,?_⟩
      rw [show a*b-y*z = (a-y)*b + y*(b-z) by ring]
      have h₁ := Ideal.mul_mem_mul hay hb
      have h₂ := Ideal.mul_mem_mul hym hbz
      rw [← pow_succ] at h₁
      rw [← pow_add] at h₂
      exact add_mem h₁ h₂
    · intro a b ih jh
      obtain ⟨x,hx,ha⟩ := ih
      obtain ⟨y,hy,hb⟩ := jh
      refine ⟨x+y, by rw [map_add]; exact .add hx hy, ?_⟩
      rw [add_sub_add_comm]
      exact add_mem ha hb

theorem IntegralRates.high {x : A} (n : ℕ) (hn : 2 ≤ n) (k : ℕ) (hk : 1 ≤ k) (hx : x ∈ p.m^k) :
    Above (p.drift n) k (p.red n x) := by
  by_cases hk' : n ≤ k
  · rw [p.red_zero.mpr (p.low_pow n (by omega) (Ideal.pow_le_pow_right hk' hx))]
    exact .zero _ _
  obtain ⟨y,hy,he⟩ := approx_red h n hn k hk hx
  have hr := IntegralRates.high n hn (k+1) (by omega) he
  have low {i j : ℕ} (hij : i ≤ j) {x} (hh : Above (p.drift n) j x) : Above (p.drift n) i x := by
    induction hh with
    | pure h₁ h₂ => exact .pure (hij.trans h₁) h₂
    | add _ _ ih jh => exact .add ih jh
  simpa only [map_sub, sub_add_cancel] using (low (Nat.le_succ _) hr).add hy
termination_by n-k
decreasing_by omega

theorem IntegralRates.all (n : ℕ) (hn : 2 ≤ n) (x : A) : Above (p.drift n) 0 (p.red n x) := by
  obtain ⟨c,hc⟩ := p.residue x
  have hh := h.high n hn 1 (by decide) (x := x - algebraMap ℂ A c) (by rwa [pow_one])
  have hy : Above (p.drift n) 0 (p.red n (x - algebraMap ℂ A c)) := by
    suffices hh' : ∀ y, Above (p.drift n) 1 y → Above (p.drift n) 0 y from hh' _ hh
    intro y hy
    induction hy with
    | pure _ hw => exact .pure (Nat.zero_le _) hw
    | add _ _ ih jh => exact .add ih jh
  have hs : Above (p.drift n) 0 (p.red n (algebraMap ℂ A c)) := by
    rw [(p.red n).commutes]
    exact .pure (le_refl 0) (by rw [Nat.cast_zero]; exact .scalar _ _)
  simpa only [map_sub, sub_add_cancel] using hy.add hs



theorem IntegralRates.detect {x : p.Ring} {i k : ℕ} (hi : i < k)
    (hw : ∀ n, Weight (p.jet n) i (p.ev n x)) (he : p.ev k x = 0) :
    x ∈ p.closed := by
  rw [p.closed_mem]
  intro n hn
  change p.factor hn (p.ev n x) = 0
  rcases le_or_gt n k with hnk|hnk
  · rw [← p.ev_cut hnk,he,map_zero,map_zero]
  obtain ⟨a,ha⟩ := p.onto n (p.ev n x)
  have ha' : a ∈ p.m^k := p.vanish.mp (by rw [← p.cut_q hnk.le,ha,p.ev_cut,he])
  have hh := h.high n (by omega) k (by omega) ha'
  change Above (p.drift n) k (p.factor hn (p.q n a)) at hh
  rw [ha] at hh
  let _ := p.red_finite hn
  by_contra hne
  obtain ⟨j,hj,hji⟩ := hh.detect hne ((hw n).map (p.factor hn).toLinearMap (p.factor_diff hn))
  exact (not_le.mpr hi) ((Nat.cast_injective hji : j = i) ▸ hj)

theorem IntegralRates.product (x y : A) (i : ℕ) :
    p.piece i (x*y) - ∑ q ∈ Finset.HasAntidiagonal.antidiagonal i,
      p.piece q.1 x * p.piece q.2 y ∈ p.closed := by
  rw [p.closed_mem]
  intro n hn
  by_cases hn' : 2 ≤ n
  · let _ := p.red_finite hn
    have he (j : ℕ) (u : A) : p.step hn (p.piece j u) = proj (p.drift n) j (p.red n u) :=
      p.step_proj hn _ _
    rw [map_sub,sub_eq_zero]
    simp only [map_sum,map_mul,he]
    exact (h.all n hn' x).convolve (h.all n hn' y) _
  have hn₀ : n = 1 := by omega
  subst n
  have hab (a : A) : Weight (p.jet 1) 0 (p.q 1 a) := by
    obtain ⟨c,hc⟩ := p.residue a
    have e : p.q 1 (a-algebraMap ℂ A c) = 0 := p.vanish.mpr (by rw [pow_one]; exact hc)
    rw [map_sub,sub_eq_zero,(p.q 1).commutes] at e
    rw [e]
    exact .scalar _ _
  have h₀ (a : A) : Above (p.jet 1) 0 (p.q 1 a) :=
    .pure le_rfl (by rw [Nat.cast_zero]; exact hab a)
  change p.factor hn (p.ev 1 _) = 0
  let _ := p.finite 1
  suffices p.ev 1 (p.piece i (x*y) - ∑ q ∈ Finset.HasAntidiagonal.antidiagonal i,
      p.piece q.1 x * p.piece q.2 y) = 0 by rw [this,map_zero]
  simp only [map_sub,ev_piece,map_sum,map_mul]
  have he := (h₀ x).convolve (h₀ y) i
  unfold part
  rw [he,sub_self]

end

end QS.ParticularAlg.Fast.Branch.Fixed
