module

public import QS.Proofs.ParticularAlgResonance
import QS.Proofs.AlgFastBranchFinish
import Mathlib.Tactic.LinearCombination

/-! Geometry and the remaining coefficient checks at the last surface
of X153 P,S,F. Their interface uses only the state germs. -/

@[expose] public section

namespace QS.ParticularAlg

open Pressure LaurentSeries Fast

noncomputable section

variable {d : PressureData} {J : Set ℝ} {s : ℝ}

/-- X153 P,S and the first half of F, with the modified derivative
test of X158 §§2–3 at the boundary. Only the branch carrying the
angular curve is required. -/
theorem fast_branch (h : Chart d J s)
    (hv : PoleBound (residual d s)) (hG : taylorAt d.Gc s ∉ alg (taylorAt d.k s)) :
    ∃ (F : Type) (_ : Field F) (_ : Algebra ℂ F) (w : Frame d s F)
      (O : Subalgebra ℂ F⸨X⸩), DegreeOne F ∧
      Angular O (w.U.coeff 1) (w.V.coeff 2) (w.U.coeff 3) :=
  Fast.Branch.construct h hv hG

variable {F : Type} [Field F] [Algebra ℂ F]

/-- Slots in the first three comparisons of X153 F. Only the
affine dependence of L R on t is used. -/
structure Early (w : Frame d s F) : Prop where
  v : w.V.coeff 1 = 0
  p : w.L (w.V.coeff 2) = (algebraMap ℂ F (d.profiles.n : ℂ))^2 + 2*(w.X.coeff 1)^2
  r : w.L (w.L (w.U.coeff 3)) = 0
  slope : w.L (w.V.coeff 2) = 0 → ∃ b : ℂ,
    w.L (w.U.coeff 3) = algebraMap ℂ F ((d.profiles.n : ℂ)^2/4) * w.U.coeff 1 + algebraMap ℂ F b
  z : w.L (w.V.coeff 2) = 0 → (∃ c : ℂ, algebraMap ℂ F c = w.U.coeff 1) →
    ∃ a : ℂ, algebraMap ℂ F a = w.V.coeff 2

/-- Order ≤ 3. The needed part of the quartic hypothesis at this
stage is vanishing of the negative coefficients of N. -/
theorem fast_early (h : Chart d J s) (w : Frame d s F)
    (hr : Regular (w.expansion h).n) : Early w := sorry

/-- Order ≤ 8. Only the quadratic parts in R,H are needed,
with arbitrary constants allowed in the affine terms. -/
theorem fast_pair (h : Chart d J s) (w : Frame d s F)
    (hr : Regular (w.expansion h).n) (hs : Early w)
    (hp : w.L (w.V.coeff 2) = 0) (hi : Initial w) :
    ∃ e a b d₀ A B D, FastEquations (w.U.coeff 3) (w.U.coeff 4)
      ((w.expansion h).n.coeff 0) e a b d₀ A B D := sorry

theorem Early.x {w : Frame d s F} (hs : Early w) (hp : w.L (w.V.coeff 2) = 0) :
    ∃ c : ℂ, algebraMap ℂ F c = w.X.coeff 1 := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  apply complex_of_algebraic
  apply IsAlgebraic.of_pow (by decide : 0 < 2)
  have he : (w.X.coeff 1)^2 = algebraMap ℂ F (-((d.profiles.n : ℂ)^2)/2) := by
    rw [map_div₀, map_neg, map_pow, map_ofNat]
    linear_combination (hp - hs.p)/2
  rw [he]
  exact isAlgebraic_algebraMap _

theorem fast_tests (h : Chart d J s) (w : Frame d s F) (hd : DegreeOne F)
    (hr : Regular (w.expansion h).n) : Tests (w.expansion h) w.X w.U := by
  have hs := fast_early h w hr
  refine ⟨w.first.2.2, w.zlog h hd, hs.r, ?_⟩
  intro hp
  obtain ⟨b,hb⟩ := hs.slope hp
  have ha : (d.profiles.n:ℂ)^2/4 ≠ 0 :=
    div_ne_zero (pow_ne_zero _ (Complex.ofReal_ne_zero.mpr h.regular.transverse)) (by norm_num)
  have ht := first_scalar hd w.first.2.2 ha hb
  have hi : Initial w := ⟨hs.x hp, ⟨0, by rw [map_zero, hs.v]⟩, ht, hs.z hp ht⟩
  exact ⟨⟨_,b,ha,hb⟩, hi.recurrence h, fast_pair h w hr hs hp hi⟩

theorem fast_of_transcendental_norm (h : Chart d J s)
    (hv : PoleBound (residual d s)) (hG : taylorAt d.Gc s ∉ alg (taylorAt d.k s)) :
    FastPlace (residual d s) := by
  obtain ⟨F, f, a, w, O, hd, ho⟩ := fast_branch h hv hG
  have ht := fast_tests h w hd ((w.expansion h).regular hv)
  exact ht.force (w.generated_n h) hd ho hv

end

end QS.ParticularAlg
