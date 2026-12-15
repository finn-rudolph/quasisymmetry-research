module

public import QS.Proofs.AlgFastBranchLow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Maximal weights survive the nonpositive quotient. Induct on
powers of the maximal ideal, so Jordan blocks cause no difficulty. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Fixed

open Module

noncomputable section

variable {A : Type} [CommRing A] [Algebra ℂ A] (p : Fixed A)

def band (n k : ℕ) := (p.m^k).map (p.q n)

theorem in_band (n k : ℕ) {x : A} (hx : x ∈ p.m^k) :
    p.q n x ∈ p.band n k := Ideal.mem_map_of_mem _ hx

theorem mul_band {n k : ℕ} {x : A} (hx : x ∈ p.m)
    {y : A ⧸ p.m^n} (hy : y ∈ p.band n k) : p.q n x * y ∈ p.band n (k+1) := by
  rw [band,pow_succ',Ideal.map_mul]
  exact Ideal.mul_mem_mul (Ideal.mem_map_of_mem _ hx) hy

theorem high_step (n k : ℕ) (r : ℝ)
    (ih : ∀ a : ℂ, r ≤ a.re → ∀ y, Weight (p.jet n) a y → y ∈ p.band n k)
    {x : A} (hx : x ∈ p.low n) (a : ℂ) (ha : r ≤ a.re) (c : A) :
    p.part n a (p.q n (x*c)) ∈ p.band n (k+1) := by
  let _ := p.finite n
  unfold low at hx
  induction hx using Submodule.span_induction generalizing c with
  | mem x hx =>
    obtain ⟨hx,b,hb,hw⟩ := hx
    rw [map_mul]
    change proj (p.jet n) a (p.q n x * p.q n c) ∈ _
    generalize p.q n c = y
    induction y using weight_induction (p.jet n) with
    | add x y ih jh => rw [mul_add,map_add]; exact add_mem ih jh
    | pure d y hy =>
      by_cases e : b+d = a
      · subst a
        rw [(hw.mul hy).proj_same]
        rw [Complex.add_re] at ha
        exact p.mul_band hx (ih d (by linarith) y hy)
      rw [(hw.mul hy).proj_ne e]
      exact zero_mem _
  | zero => rw [zero_mul,map_zero,map_zero]; exact zero_mem _
  | add x y _ _ h h' => rw [add_mul,map_add,map_add]; exact add_mem (h c) (h' c)
  | smul d x _ h => rw [smul_eq_mul,mul_comm d,mul_assoc]; exact h _

theorem bounded_by_jet {k n : ℕ} (hn : 1 ≤ n) (h : p.m^k ≤ p.low n)
    (r : ℝ) (hr : ∀ a : ℂ, r ≤ a.re → ∀ x, Weight (p.jet k) a x → x = 0)
    (a : ℂ) (ha : r ≤ a.re) (y : A ⧸ p.m^n) (hy : Weight (p.jet n) a y) : y = 0 := by
  let _ := p.finite n
  have rise : ∀ t : ℕ, ∀ a : ℂ, r ≤ a.re → ∀ y, Weight (p.jet n) a y → y ∈ p.band n t := by
    intro t
    induction t with
    | zero =>
      intro b hb x hx
      obtain ⟨x,rfl⟩ := p.onto n x
      exact p.in_band _ _ (by simp)
    | succ t ih =>
      intro b hb x hx
      obtain ⟨x,rfl⟩ := p.onto n x
      have hm : x ∈ p.low n := by
        by_cases hk : k ≤ n
        · apply h
          apply p.vanish.mp
          exact hr b hb _ (hx.map (p.cut hk).toLinearMap (p.cut_jet hk))
        let _ := p.finite k
        have hk' : n ≤ k := by omega
        have he : p.part k b (p.q k x) = 0 := hr b hb _ (proj_weight _ _ _)
        have hz : p.q n x = 0 := by
          rw [← hx.proj_same]
          change p.part n b (p.cut hk' (p.q k x)) = 0
          rw [p.part_cut,he,map_zero]
        exact p.low_pow _ hn (p.vanish.mp hz)
      have hh := p.high_step n t r ih hm b hb 1
      rw [mul_one] at hh
      exact hx.proj_same ▸ hh
  have hh := rise n a ha y hy
  obtain ⟨x,hx,he⟩ := (Ideal.mem_map_iff_of_surjective _ (p.onto n)).mp hh
  exact he.symm.trans (p.vanish.mpr hx)

/-- A nonzero function vanishing at the centre with positive
logarithmic derivative. -/
structure Rising where
  proper : p.m ≠ ⊤
  f : A
  nonzero : f ≠ 0
  g : A
  a : ℂ
  pos : 0 < a.re
  diff : p.D f = g*f
  value : g-algebraMap ℂ A a ∈ p.m

variable {p}

theorem Rising.unbounded [IsDomain A] [IsNoetherianRing A] (h : p.Rising) (k : ℕ) :
    ∃ n : ℕ, k ≤ n ∧ 2 ≤ n ∧ ¬ p.m^k ≤ p.low n := by
  let _ := p.finite k
  obtain ⟨r,hr⟩ := spectrum_bound (p.jet k)
  obtain ⟨i,hi⟩ := exists_nat_gt (r/h.a.re)
  have hai : r ≤ ((i:ℂ)*h.a).re := by
    simp only [Complex.mul_re,Complex.natCast_re,Complex.natCast_im,zero_mul,sub_zero]
    exact ((div_lt_iff₀ h.pos).mp hi).le
  have hn : ∃ n : ℕ, h.f^i ∉ p.m^n := by
    by_contra! hh
    have h₀ : h.f^i ∈ ⨅ n : ℕ, p.m^n := Ideal.mem_iInf.mpr hh
    rw [Ideal.iInf_pow_eq_bot_of_isDomain _ h.proper] at h₀
    exact pow_ne_zero i h.nonzero h₀
  classical
  obtain ⟨j,hj,hm⟩ : ∃ j : ℕ, h.f^i ∉ p.m^(j+1) ∧ h.f^i ∈ p.m^j := by
    have hn' := Nat.find_spec hn
    cases h₀ : Nat.find hn with
    | zero => rw [h₀] at hn'; simp at hn'
    | succ j => exact ⟨j,h₀ ▸ hn',not_not.mp (Nat.find_min hn (show j < Nat.find hn by omega))⟩
  have hw : Weight (p.jet (j+1)) ((i:ℂ)*h.a) (p.q (j+1) (h.f^i)) := by
    apply Weight.eigen
    have he := p.vanish.mpr (show (h.g-algebraMap ℂ A h.a)*h.f^i ∈ p.m^(j+1) by
      rw [pow_succ' p.m]; exact Ideal.mul_mem_mul h.value hm)
    rw [map_mul,map_sub,AlgHom.commutes,sub_mul,sub_eq_zero] at he
    have hp (n : ℕ) : p.D (h.f^n) = (n:A)*(h.g*h.f^n) := by
      induction n with
      | zero => simp
      | succ n ih =>
        rw [pow_succ,p.D.leibniz,h.diff,ih,smul_eq_mul,smul_eq_mul,Nat.cast_succ]
        ring
    rw [p.jet_q,hp,map_mul,map_mul,map_natCast,he,Algebra.smul_def,map_mul,map_natCast,
      mul_assoc]
  refine ⟨max (max k 2) (j+1),by omega,by omega,fun he => ?_⟩
  exact hj (p.vanish.mp (p.bounded_by_jet (by omega : 1 ≤ j+1) (he.trans (p.low_anti (le_max_right _ _)))
    r hr _ hai _ hw))

end

end QS.ParticularAlg.Fast.Branch.Fixed
