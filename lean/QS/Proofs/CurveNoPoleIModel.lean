module

public import QS.Proofs.CurveNoPoleIFormal
public import QS.Proofs.CurveNoPoleIFirstData
public import QS.Data.CurveNoPoleIModelBounded
public import QS.Data.CurveNoPoleIModelWall

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert ChartCalc
noncomputable section

def isWall : FiniteChart → Bool
  | .boundedOne | .boundedTwo => false
  | _ => true

namespace Formal
def args (wall : Bool) : ℕ → Frac := if wall then Wall.args else Bounded.args
def face (wall : Bool) : Fin 12 → CPoly := if wall then Wall.face else Bounded.face
def faceDen (wall : Bool) : Fin 12 → ℕ := if wall then Wall.faceDen else Bounded.faceDen

theorem args_tail (wall : Bool) (i : ℕ) (hi : 38 ≤ i) : args wall i = ⟨[],1,0⟩ := by
  obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le hi
  rw [Nat.add_comm]
  cases wall <;> rfl

end Formal
end
end QS.CurveNoPoleIProof
