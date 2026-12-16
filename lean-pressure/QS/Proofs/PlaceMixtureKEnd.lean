module

public import QS.Proofs.PlaceMixtureK
public import QS.Proofs.PlaceMixtureLineUse

/-! Higher linear tests of X151 K. The hypotheses here start with
the actual linear chart through order two. All uses of fast tilt
have already been absorbed into Selected. -/

public section

namespace QS.PressurePlace

open Pole LiftJet
open scoped LaurentSeries WithZero

namespace Pole.K

variable {d : PressureData} {S : Set ℝ} {s : ℝ} {a : Orbit d S s}
    {v : Valuation (d.germField s) ℤᵐ⁰} {A t : ℂ} {u : Line.Triple ℂ}

/-- X151/lin_mix.py, B₄ after solving M₂ for I₄ and N₃ for e₁₃.
This needs the reduction of the Q₄ residual or an equivalent test. -/
theorem fourth
    (l : Line.Mix.Data a.curve v (d.germX s) (d.coord s 2) (d.coord s 3)
      (Lift.coefficients d s) A t u)
    (rows : LinearRows d.profiles (A^2) (d.profiles.n*t))
    (h : Selected d.profiles (A^2) (d.profiles.n*t)) : fourthQ d.profiles (A^2) := sorry

/-- At the positive square, use the affine value of b₂₀ from B₄
in the M₄ residual. No A₄₂ or comparison with N₄ is required. -/
theorem fourth_m
    (l : Line.Mix.Data a.curve v (d.germX s) (d.coord s 2) (d.coord s 3)
      (Lift.coefficients d s) A t u)
    (rows : LinearRows d.profiles (A^2) (d.profiles.n*t))
    (h : Selected d.profiles (A^2) (d.profiles.n*t))
    (hq : fourthQ d.profiles (A^2)) (hy : A^2 = 5/583) :
    cubic (Wcoef d.profiles) = 0 := sorry

end Pole.K

theorem Orbit.finite_cases {d : PressureData} {S : Set ℝ} {s : ℝ} (a : Orbit d S s)
    (hf : SomeAt (d.coord s 0) fun v =>
      Fst d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3))
    (hl : SomeAt (d.coord s 0) fun v => ∃ y,
      Lin d.profiles v (d.coord s 0) (d.germX s) (d.coord s 2 - d.germX s) (d.coord s 3) y) : False := by
  obtain ⟨_,hv,hk,hf⟩ := hf
  have hc := a.fast_fourth hv hk hf
  obtain ⟨v,hv,hk,y,hl⟩ := hl
  obtain ⟨A,t,u,rfl,l⟩ := Line.Mix.at_orbit a hv hk hl
  obtain ⟨Z,hZ,H⟩ := Line.Mix.test a hv hk hl
  have he : Z = d.profiles.n*t := hZ.unique ((limit_const v _).mul l.lim hv) hv
  subst Z
  have h := K.select hf.1 hc hl.1 H
  have hq := K.fourth (a := a) l H h
  exact K.finish a.motion.nn h hq (K.fourth_m (a := a) l H h hq)

end QS.PressurePlace
