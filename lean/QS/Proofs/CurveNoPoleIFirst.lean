module

public import QS.Proofs.CurveNoPoleIFirstData
public import QS.Proofs.CurveNoPoleIResonance
import QS.Proofs.CurveNoPoleIFaces
import QS.Proofs.CurveNoPoleIResponseChecks
public import QS.Proofs.CurveNoPoleIExponentR1
public import QS.Proofs.CurveNoPoleIExponentR2
public import QS.Proofs.CurveNoPoleIExponentS43
public import QS.Proofs.CurveNoPoleIExponentS2

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert TStar Indicial HahnSeries
noncomputable section

/-- Clause P of M155's addendum, on the actual twelve cleared equations:
their formal leading coefficients and first variations at d both vanish. -/
theorem first_equations {ch m k φ B} (h : Lifted ch m k φ B) (d : ℕ)
    (hd : d ∉ allowed ch m)
    (hs : ∀ j < d, j ∉ allowed ch m → ∀ i, (expanded ch m k φ i).coeff (j : ℤ) = 0) :
    Realizes (forms ch) (firstLetters ch m k φ d) (amplitude ch m k φ d) := by
  intro i
  exact Response.spec (firstLetters ch m k φ d) (Response.checked ch i) (actual_faces h hd hs i)

theorem Lifted.canonical {ch m k φ B} (h : Lifted ch m k φ B) : ∃ ψ V, Canonical ch k ψ V := by
  apply support_of_first h
  intro d hd hs
  let x := firstLetters ch m k φ d
  let A := amplitude ch m k φ d
  have H : Realizes (forms ch) x A := first_equations h d hd hs
  by_contra! bad
  change ∃ i, A i ≠ 0 at bad
  have hex (hsign : ch.exceptional) : (x 24)^2-1 = 0 := by
    change ((expanded ch m k φ 2).coeff 0)^2-1 = 0
    rw [h.signed hsign]
    split <;> norm_num
  cases ch with
  | boundedOne => exact nonrootR1 h.positive hd (R1.root0 (x := x) (A := A) H bad)
  | boundedTwo => exact nonrootR2 h.positive hd (R2.root0 (x := x) (A := A) H bad)
  | wallFourThirds =>
    exact nonrootInt h.positive hd 3 (S43.root0 (x := x) (A := A) H bad h.spin)
  | wallPlus | wallMinus =>
    exact nonrootExceptional h.positive hd rfl (S2.root0 (x := x) (A := A) H bad (hex rfl))
  | wallTwo =>
    have hW : x 24 ≠ 0 := h.spin.1
    have hsq : (x 24)^2-1 ≠ 0 := sub_ne_zero.mpr h.spin.2
    by_cases he : 4*(x 24)^2-1 = 0
    · exact nonrootInt h.positive hd 2 (S2.root1 (x := x) (A := A) H bad he hW)
    · exact nonrootGeneric h.positive hd (S2.root2 (x := x) (A := A) H bad hW hsq he)

end
end QS.CurveNoPoleIProof
