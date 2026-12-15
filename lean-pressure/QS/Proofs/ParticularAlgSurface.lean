module

public import QS.Proofs.ParticularAlgFrame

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
      Angular O (w.U.coeff 1) (w.V.coeff 2) (w.U.coeff 3) := sorry

/-- Remaining jet comparison in X153 F, using X158 (5) in place
of a zero residual. The pair records M₈ and N₇ with arbitrary
affine terms. No Fourier hypothesis here. -/
theorem fast_tests (h : Chart d J s) {F : Type} [Field F] [Algebra ℂ F]
    (w : Frame d s F) (hd : DegreeOne F)
    (hr : Regular (w.expansion h).n) (hn : w.L ((w.expansion h).n.coeff 0) = 0) :
    Tests (w.expansion h) w.X w.U := sorry

theorem fast_of_transcendental_norm (h : Chart d J s)
    (hv : PoleBound (residual d s)) (hG : taylorAt d.Gc s ∉ alg (taylorAt d.k s)) :
    FastPlace (residual d s) := by
  obtain ⟨F, f, a, w, O, hd, ho⟩ := fast_branch h hv hG
  have ht := fast_tests h w hd ((w.expansion h).regular hv) ((w.expansion h).horizontal hv)
  exact ht.force (w.generated_n h) hd ho hv

end

end QS.ParticularAlg
