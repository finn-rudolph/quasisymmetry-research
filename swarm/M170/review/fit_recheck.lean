module

import QS.Statements.TStar4OfParts
import QS.Proofs.TStarPrimes
import QS.Proofs.TParts_witness_stationary
import QS.Proofs.TParts_witness_moving
import Mathlib.RingTheory.Ideal.MinimalPrime.Localization
import Mathlib.RingTheory.Derivation.Basic
import Mathlib.SetTheory.Cardinal.Basic
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.LinearCombination

/-! Lane M170, a fit test (not part of `QS/`): the three parts, as stated, give the frozen
`QS.TStar4`. Run: `swarm/sw lean M170 lake lean ../swarm/M170/fit/TStar4OfParts.lean`.
The proof: `√J` is the intersection of the minimal primes of `J`; a minimal prime of the
`D`-stable `J` is `D`-stable (M163 Lemma 1(a), (b), here without Noetherianity); if it were
moving, `TCore` leaves transcendence degree 0 or 1; degree 1 gives `t` constant by `TCurve`,
degree 0 gives it outright, and `TConstCurv` contradicts "moving". -/

namespace QS.Fit

open TStar

/-- In a minimal prime `p` of `I`, every element has a power that a non-element of `p`
multiplies into `I`. -/
theorem exists_mul_pow_mem {R : Type*} [CommRing R] {I p : Ideal R} (hp : p ∈ I.minimalPrimes)
    {x : R} (hx : x ∈ p) : ∃ s ∉ p, ∃ n : ℕ, s * x ^ n ∈ I := by
  have hprime : p.IsPrime := hp.1.1
  have hrad := IsLocalization.AtPrime.radical_map_of_mem_minimalPrimes
    (A := Localization.AtPrime p) p I hp
  have hmem : algebraMap R (Localization.AtPrime p) x ∈
      (I.map (algebraMap R (Localization.AtPrime p))).radical := by
    rw [hrad]
    exact Ideal.mem_map_of_mem _ hx
  obtain ⟨n, hn⟩ := hmem
  rw [IsLocalization.mem_map_algebraMap_iff (M := p.primeCompl)] at hn
  obtain ⟨⟨a, b⟩, hn⟩ := hn
  rw [← map_pow, ← map_mul, IsLocalization.eq_iff_exists p.primeCompl] at hn
  obtain ⟨t, ht⟩ := hn
  refine ⟨t * b, (t * b).2, n, ?_⟩
  have e : (t : R) * (b : R) * x ^ n = t.1 * a.1 := by
    simp only at ht
    rw [← ht]
    ring
  rw [e]
  exact I.mul_mem_left _ a.2

/-- One step of M163's Lemma 1(a): differentiate `a f^(m+1) ∈ I` and multiply by `a`. -/
theorem step {I : Ideal ChartRing} {k : Constants ℂ} (hI : IsDStable k I) {a f : ChartRing}
    {m : ℕ} (h : a * f ^ (m + 1) ∈ I) : (a ^ 2 * D k f) * f ^ m ∈ I := by
  have h1 : a * D k (a * f ^ (m + 1)) - D k a * (a * f ^ (m + 1)) ∈ I :=
    I.sub_mem (I.mul_mem_left _ (hI _ h)) (I.mul_mem_left _ h)
  have e : a * D k (a * f ^ (m + 1)) - D k a * (a * f ^ (m + 1)) =
      ((m + 1 : ℕ) : ℂ) • ((a ^ 2 * D k f) * f ^ m) := by
    rw [Derivation.leibniz, Derivation.leibniz_pow, Nat.cast_smul_eq_nsmul]
    simp only [smul_eq_mul, nsmul_eq_mul, Nat.add_sub_cancel]
    ring
  rw [e] at h1
  have h2 := Submodule.smul_of_tower_mem I (((m + 1 : ℕ) : ℂ)⁻¹) h1
  rwa [smul_smul, inv_mul_cancel₀ (Nat.cast_ne_zero.mpr (Nat.succ_ne_zero m)), one_smul] at h2

theorem iterate_step {I : Ideal ChartRing} {k : Constants ℂ} (hI : IsDStable k I) (f : ChartRing)
    (n : ℕ) : ∀ a : ChartRing, a * f ^ n ∈ I → ∃ i j : ℕ, a ^ i * D k f ^ j ∈ I := by
  induction n with
  | zero =>
    intro a h
    exact ⟨1, 0, by simpa using h⟩
  | succ m ih =>
    intro a h
    obtain ⟨i, j, hij⟩ := ih _ (step hI h)
    refine ⟨2 * i, i + j, ?_⟩
    have e : a ^ (2 * i) * D k f ^ (i + j) = (a ^ 2 * D k f) ^ i * D k f ^ j := by ring
    rw [e]
    exact hij

/-- M163 Lemma 1(b): a minimal prime of a `D`-stable ideal is `D`-stable. -/
theorem isDStable_of_mem_minimalPrimes {I P : Ideal ChartRing} {k : Constants ℂ}
    (hI : IsDStable k I) (hP : P ∈ I.minimalPrimes) : IsDStable k P := by
  have hprime : P.IsPrime := hP.1.1
  intro f hf
  obtain ⟨s, hs, n, hn⟩ := exists_mul_pow_mem hP hf
  obtain ⟨i, j, hij⟩ := iterate_step hI f n s hn
  rcases hprime.mem_or_mem (hP.1.2 hij) with h | h
  · exact absurd (hprime.mem_of_pow_mem _ h) hs
  · exact hprime.mem_of_pow_mem _ h

theorem ofParts : TStar4OfParts := by
  intro hCore hCurve hConst k hk i
  rw [← Ideal.sInf_minimalPrimes, Ideal.mem_sInf]
  intro P hP
  have hprime : P.IsPrime := hP.1.1
  have hle : J k ≤ P := hP.1.2
  have hst : IsDStable k P := isDStable_of_mem_minimalPrimes (isDStable_J k) hP
  by_contra hi
  have hmov : Moving k P := ⟨i, hi⟩
  have hdl : k.dl ≠ 0 := left_ne_zero_of_mul hk
  have hlt := hCore k hk P hprime hle hst hmov
  obtain ⟨n, hn⟩ := Cardinal.lt_aleph0.mp (hlt.trans (Cardinal.ofNat_lt_aleph0))
  rw [hn] at hlt
  have hn2 : n < 2 := by exact_mod_cast hlt
  interval_cases n
  · exact hConst k hdl P hprime hle hst
      (constMod_of_trdegMod_eq_zero P (by simpa using hn) _) hmov
  · exact hConst k hdl P hprime hle hst
      (hCurve k hk P hprime hle hst hmov (by simpa using hn)) hmov

end QS.Fit

#print axioms QS.Fit.ofParts

-- referee additions: the theorem's type is the QS statement, unfolded
example : QS.TStar4OfParts = (QS.TCore → QS.TCurve → QS.TConstCurv → QS.TStar4) := rfl
example : QS.TStar4OfParts := QS.Fit.ofParts
#check @QS.Fit.ofParts
#print axioms QS.TStar.constMod_of_trdegMod_eq_zero
#print axioms QS.TStar.isDStable_J
#print axioms QS.TStar.moving_iff
#print axioms QS.TStar.trdegMod_eq_trdeg_quotient
#print axioms QS.TParts_witness_stationary.proof
#print axioms QS.TParts_witness_moving.proof
