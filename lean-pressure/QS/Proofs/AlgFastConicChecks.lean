module

public import QS.Proofs.AlgFastConicRows
public import QS.Lib.IndependentClockDimensionShellSystem
public import QS.Lib.IndependentClockDimensionDoublePoint

/-! Two uses of the same corrected rows. In the compact chart clear
the norm guard before retaining the homogeneous terms. In the regular
p chart the guard has weight −2. Both the top and the next layer
there agree with the rows of companion 27. -/

@[expose] public section

namespace QS.Conic20

open ActiveClock ActiveClock.Polar ActiveClock.Packed IndependentClock IndependentClock.Shell
  IndependentClock.Pole.Formula IndependentClock.Pole.Formula.Term

noncomputable section

def extra := [31,32,33,34,38]
def rates := ratesState ++ extra
def piv := pivotState ++ extra
def quad := quadState ++ extra

theorem spin_ok : Verified fullB 2 3 rates (times (c 288) Shell.angular) :=
  verified (by decide +kernel)

def pressure := Packed.times fullM (Packed.v 43)

-- Three norm reductions on the full pressure row with its two jet substitutions.
set_option maxHeartbeats 2400000 in
theorem pressure_ok : Verified pressure 3 4 quad Shell.reduced :=
  verified (by decide +kernel)

def matchesLayers (p q : Packed) (d : ℕ) (is : List ℕ) :=
  uses p is && Pole.Double.test d p &&
  check (Pole.layer p d) (Pole.layer q d) &&
  check (Pole.layer p (d-1)) (Pole.layer q (d-1))

theorem spin_layers : matchesLayers fullB B 3 rates = true := by decide +kernel
theorem pressure_layers : matchesLayers fullM M 6 quad = true := by decide +kernel

end

end QS.Conic20
