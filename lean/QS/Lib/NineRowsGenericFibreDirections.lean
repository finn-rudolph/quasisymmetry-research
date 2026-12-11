module

public import Mathlib.Data.Fin.VecNotation
public import QS.Data.NZeroC3Full135
public import QS.Data.NZeroC3Full123
public import QS.Data.NZeroC3Hyper135
public import QS.Data.NZeroC3Hyper123

public section
namespace QS.NineRowsGenericFibreProof
open Cert Data.C3

inductive Direction
  | d135
  | d123
  deriving DecidableEq

@[expose] noncomputable def Direction.full : Direction → List (ℕ × CPoly)
  | .d135 => full135
  | .d123 => full123

@[expose] noncomputable def Direction.hyper : Direction → List (ℕ × CPoly)
  | .d135 => hyper135
  | .d123 => hyper123

@[expose] def Direction.pos : Direction → Fin 3 → ℚ
  | .d135 => ![1,3,5]
  | .d123 => ![1,2,3]

@[expose] noncomputable def Direction.fullAt (d : Direction) (i : ℕ) : CPoly := (d.full.getD i (0,[])).2
@[expose] noncomputable def Direction.hyperAt (d : Direction) (i : ℕ) : CPoly := (d.hyper.getD i (0,[])).2

theorem Direction.full_length (d : Direction) : d.full.length = 14 := by cases d <;> rfl
theorem Direction.hyper_length (d : Direction) : d.hyper.length = 14 := by cases d <;> rfl

end QS.NineRowsGenericFibreProof
