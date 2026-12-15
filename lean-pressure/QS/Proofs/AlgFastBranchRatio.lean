module

public import QS.Proofs.AlgFastBranchRead
import Mathlib.Tactic.Ring

/-! Homogeneous ratios on the positive quotient are scalars. The
grouping by weight and the growth comparison are independent of any
choice of parameter or of a normalization of the curve. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Fixed

noncomputable section

open Module

variable {A K : Type} [CommRing A] [Algebra ℂ A] [Field K] [Algebra ℂ K]
  {p : Fixed A} {a b : p.Ring} {i : ℕ}

private theorem independent {x y : K} (hy : y ≠ 0) (ht : Transcendental ℂ (x/y)) (n : ℕ) :
    LinearIndependent ℂ (fun j : Fin n => x^j.val*y^(n-j.val)) := by
  rw [Fintype.linearIndependent_iff]
  intro c hc j
  let P := ∑ l : Fin n, Polynomial.monomial l.val (c l)
  have he : P = 0 := by
    apply (transcendental_iff_injective.mp ht)
    rw [map_zero]
    apply mul_right_cancel₀ (pow_ne_zero n hy)
    simp only [P,map_sum,Finset.sum_mul,Polynomial.aeval_monomial,zero_mul]
    refine Eq.trans (Finset.sum_congr rfl ?_) hc
    intro l _
    rw [Algebra.smul_def,mul_assoc,div_pow,div_mul_eq_mul_div,
      show (x^l.val*y^n)/y^l.val = x^l.val*y^(n-l.val) by
        apply (div_eq_iff (pow_ne_zero _ hy)).mpr
        rw [mul_assoc,← pow_add,Nat.sub_add_cancel l.isLt.le]]
  have hc' := congrArg (fun p : Polynomial ℂ => p.coeff j.val) he
  simp only [P,Polynomial.finsetSum_coeff,Polynomial.coeff_zero] at hc'
  rw [Finset.sum_eq_single j] at hc'
  · simpa using hc'
  · intro l _ hlj
    exact Polynomial.coeff_monomial_of_ne _ (fun e => hlj (Fin.ext e.symm))
  · simp

structure Image (p : Fixed A) (K : Type) [Field K] [Algebra ℂ K] where
  σ : p.Ring →ₐ[ℂ] K
  zero : p.closed ≤ RingHom.ker σ
  stable : ∀ x, σ x = 0 → σ (p.Δ x) = 0

variable (g : Image p K)

theorem Image.count (h : p.IntegralRates) (hi : 0 < i) (ha : p.Pure i a) (hb : p.Pure i b)
    (hn : g.σ b ≠ 0) (ht : Transcendental ℂ (g.σ a/g.σ b)) (n : ℕ) :
    n^2 ≤ finrank ℂ (A ⧸ p.low (2*n*i+2)) := by
  let N := 2*n*i+2
  have hN : 1 ≤ N := by unfold N; omega
  let _ := p.red_finite hN
  let f (j : Fin n) := a^j.val*b^(n-j.val)
  let y (jl : Fin n × Fin n) := p.step hN (b^jl.1.val * f jl.2)
  have hw (j : Fin n) : p.Pure (n*i) (f j) := by
    have he : j.val*i+(n-j.val)*i = n*i := by rw [← add_mul,Nat.add_sub_of_le j.isLt.le]
    exact he ▸ (ha.pow j.val).mul (hb.pow (n-j.val))
  have li : LinearIndependent ℂ y := by
    rw [Fintype.linearIndependent_iff]
    intro c hc jl
    let u (j : Fin n) := b^j.val * ∑ l, c (j,l) • f l
    let w (j : Fin n) := j.val*i+n*i
    have hinj : Function.Injective w := by
      intro j l he
      exact Fin.ext (Nat.eq_of_mul_eq_mul_right hi (Nat.add_right_cancel he))
    have hlt (j) : w j < N := by
      unfold w N
      have tj := Nat.mul_lt_mul_of_pos_right j.isLt hi
      rw [two_mul,add_mul]
      omega
    have hu (j : Fin n) : p.Pure (w j) (u j) :=
      (hb.pow j.val).mul (Pure.sum _ fun l => (hw l).smul _)
    have hs : ∑ j, p.step hN (u j) = 0 := by
      rw [Fintype.sum_prod_type] at hc
      simpa only [u,Finset.mul_sum,mul_smul_comm,map_sum,map_smul,y] using hc
    have he : g.σ (u jl.1) = 0 := g.zero (h.separate hinj hN hlt u hu hs jl.1)
    simp only [u,f,map_mul,map_pow,map_sum,map_smul] at he
    exact Fintype.linearIndependent_iff.mp (independent hn ht n) (fun l => c (jl.1,l))
      ((mul_eq_zero.mp he).resolve_left (pow_ne_zero _ hn)) jl.2
  simpa [N,pow_two] using li.fintype_card_le_finrank

theorem Image.ratio [IsNoetherianRing A] [IsDomain A] (h : p.IntegralRates)
    (hs : p.Surface) {x : A} (f : p.Falling x) (hi : 0 < i)
    (ha : p.Pure i a) (hb : p.Pure i b) (hn : g.σ b ≠ 0) :
    ∃ c : ℂ, g.σ a = c • g.σ b := by
  suffices IsAlgebraic ℂ (g.σ a/g.σ b) by
    obtain ⟨c,hc⟩ := complex_of_algebraic this
    exact ⟨c,by rw [Algebra.smul_def,hc,div_mul_cancel₀ _ hn]⟩
  by_contra ht
  obtain ⟨C,hC⟩ := hs
  obtain ⟨k,hk⟩ := f.bound h
  let M := 2*i+2+k
  let n := C*M^2+1
  have hp : 0 < n := Nat.succ_pos _
  have he := g.count h hi ha hb hn ht n
  have hh := (Nat.mul_le_mul_left n he).trans ((hk _ (by omega) n).trans (hC _))
  have hm : 2*n*i+2+n*k ≤ M*n := by
    unfold M
    rw [add_mul (2*i+2) k n,add_mul (2*i) 2 n,mul_comm k n,mul_right_comm 2 i n]
    omega
  apply Nat.not_succ_le_self (C*M^2)
  apply le_of_mul_le_mul_right _ (pow_pos hp 2)
  calc
    n*n^2 ≤ _ := hh
    _ ≤ C*(M*n)^2 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hm _)
    _ = (C*M^2)*n^2 := by ring

end

end QS.ParticularAlg.Fast.Branch.Fixed
