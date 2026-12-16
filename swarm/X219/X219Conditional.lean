module

public import QS.Data.ClockDiskInputRow42
public import QS.Proofs.PlaceZeroSignedQuarticApply
public import QS.Proofs.PlaceZeroSignedSlow

/-! Use C₄₂ only on the surviving opposite-sign candidate. -/

@[expose] public section

namespace QS.PressurePlace.SignedZero

open scoped LaurentSeries WithZero
open Cert Rows Face QS.PressurePlace.SignedZero.Quartic

noncomputable section

variable {d : PressureData} {U : Set ℝ} {s : ℝ} {v : Valuation (d.germField s) ℤᵐ⁰}

theorem exceptional (h42 : d.RegularOn U → d.RatesOn U → ∀ {l : ℝ}, l ∈ U →
      PressureInput.val (QS.PressurePlace.Quartic.expanded d) l QS.PressurePlace.Quartic.row42 =
        120 * Pressure.C d 4 2 l)
    (hSigned : QS.PressurePlace.SignedZero.Quartic.checkE QS.PressurePlace.Quartic.row42 = true)
    (a : Orbit d U s) (hv : IsPlace v) (hk : v (d.coord s 0) < 1)
    {J A : ℂ} {R q : d.germField s} (hp : R + q = d.coord s 2)
    (hq : q + q = d.coord s 2 - algebraMap ℂ (d.germField s) J * d.coord s 3)
    (ex : Exceptional a.curve v (constants d s) J (d.germX s) R q A) : False := by
  have hr := PressureRowModel.ratesOn_of_riccatiOn a.reg a.rows.1.1
  exact exceptional_of_checks (fun _ hl => h42 a.reg hr hl)
    hSigned a hv hk hp hq ex

end

end QS.PressurePlace.SignedZero

namespace QS.PressurePlace.Orbit

open scoped WithZero

variable {d : PressureData} {U : Set ℝ} {s : ℝ} (a : Orbit d U s)
  {v : Valuation (d.germField s) ℤᵐ⁰}

include a

/-- D §2. Vanishing leading speed. -/
theorem zero_slow (hv : IsPlace v) (hk : v (d.coord s 0) < 1) {j : ℂ}
    (hj : j ^ 2 = -1)
    (hz : ZeroData v d.profiles.n (d.coord s 0) (d.germX s) (d.coord s 2) (d.coord s 3) j j 1) :
    v (d.coord s 2 ^ 2 + d.coord s 3 ^ 2) ≤ 1 ∧
    v (d.germX s - algebraMap ℂ (d.germField s) (j * d.profiles.n) / (d.coord s 0 ^ 2)) ≤ 1 :=
  SignedZero.Slow.slow (u := Rows.constants d s) a.motion a.constants_inverse
    (Face.raw_germ a.reg a.mem a.part a.rows.1 a.curve) hv hk hj hz (SignedZero.profile_real hj)

/-- The last one-sided edge of X151 D §3. The larger signed
component might still have a pole of exponent strictly below two. -/
theorem zero_one_sided (h42 : d.RegularOn U → d.RatesOn U → ∀ {l : ℝ}, l ∈ U →
      PressureInput.val (QS.PressurePlace.Quartic.expanded d) l QS.PressurePlace.Quartic.row42 =
        120 * Pressure.C d 4 2 l)
    (hSigned : QS.PressurePlace.SignedZero.Quartic.checkE QS.PressurePlace.Quartic.row42 = true)
    (hv : IsPlace v) (hk : v (d.coord s 0) < 1)
    (hp : v (d.coord s 0 ^ 2 * d.coord s 2) < 1)
    (hy : v (d.coord s 0 ^ 2 * d.coord s 3) < 1)
    (j : ℂ) (hj : j ^ 2 = -1)
    (hq : v (d.coord s 2 - algebraMap ℂ (d.germField s) j * d.coord s 3) ≤ v (d.coord s 0 ^ 2)) :
    v (d.coord s 2 + algebraMap ℂ (d.germField s) j * d.coord s 3) ≤ 1 :=
  SignedZero.one_sided (u := Rows.constants d s) a.motion a.constants_inverse
    (Face.raw_germ a.reg a.mem a.part a.rows.1 a.curve) hv hk hp hy hj hq (SignedZero.profile_real hj)
    (fun _ _ _ he hf hx => SignedZero.exceptional h42 hSigned a hv hk he hf hx)


end QS.PressurePlace.Orbit

open QS.PressurePlace
#print axioms SignedZero.Slow.check_raw_h
#print axioms SignedZero.Slow.carry_h
#print axioms SignedZero.Slow.h_small
#print axioms SignedZero.ok_plus_h
#print axioms SignedZero.plus_h
#print axioms SignedZero.ok_minus_h
#print axioms SignedZero.minus_h
#print axioms SignedZero.Quartic.jetE_zero
#print axioms SignedZero.Quartic.project_zero
#print axioms SignedZero.Quartic.candidate_chart
#print axioms SignedZero.exceptional_of_checks
#print axioms SignedZero.exceptional
#print axioms Orbit.zero_slow
#print axioms Orbit.zero_one_sided
