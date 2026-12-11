module

public import QS.Lib.BoundaryChartPoints
public import QS.Lib.RowWeightTables
import Mathlib.Tactic.FinCases

/-! A straight-line description of the frozen row before Laurent normalization.
The two tags are the nominal velocity and state degrees. -/

@[expose] public section
namespace QS.TStar.Grading

inductive RowProgram where
  | zero (v s : ℤ)
  | table (T : TermTable) (v s : ℤ)
  | add (a b : RowProgram)
  | mul (a b : RowProgram)
  | diff (charge : ℤ) (p : RowProgram)

namespace RowProgram

def degree (mode : Fin 3) : RowProgram → ℤ
  | .zero v s | .table _ v s => if mode=0 then v else s
  | .add p _ => p.degree mode
  | .mul p q => p.degree mode + q.degree mode
  | .diff _ p => p.degree mode + 1

noncomputable def original : RowProgram → Universal
  | .zero _ _ => 0
  | .table T _ _ => T.eval letter
  | .add p q => p.original + q.original
  | .mul p q => p.original * q.original
  | .diff m p => universalD p.original + (m : Universal)*(letter 3-2*letter 1)*p.original

def lower (b : Fin 4) : RowProgram := .table (rowTable b) (seedBound 0 b.castSucc.castSucc.castSucc.castSucc)
  (seedBound 1 b.castSucc.castSucc.castSucc.castSucc)
def basis : Fin 6 → RowProgram := ![lower 0,lower 1,lower 2,lower 3,.diff 0 (lower 1),.diff 0 (lower 2)]
def upperTerm (b : Fin 4) (j : Fin 6) : RowProgram :=
  .mul (.table (UpperSeed.coefficients b j) (seedBound 0 (Fin.natAdd 4 b)-basisBound 0 j)
    (seedBound 1 (Fin.natAdd 4 b)-basisBound 1 j)) (basis j)

def seed (b : Fin 8) : RowProgram :=
  if h : b.val < 4 then lower ⟨b.val,h⟩ else
    (List.ofFn (upperTerm ⟨b.val-4,by omega⟩)).foldr .add (.zero (seedBound 0 b) (seedBound 1 b))

def row (i : Fin 24) : RowProgram :=
  (RowProgram.diff (seedCharge (seedIndex i)))^[i.val%3] (seed (seedIndex i))

private theorem original_basis (j : Fin 6) :
    (basis j).original =
      let r (b : Fin 4) := (rowTable b).eval letter
      ![r 0,r 1,r 2,r 3,universalD (r 1),universalD (r 2)] j := by
  fin_cases j <;> first | rfl | simp [basis,lower,original,Matrix.cons_val]

private theorem original_seed (b : Fin 8) : (seed b).original = universalSeed b := by
  dsimp only [seed,universalSeed]
  split
  next => rfl
  next =>
    have H (ps : List RowProgram) (v s : ℤ) :
        (ps.foldr RowProgram.add (RowProgram.zero v s)).original = (ps.map original).sum := by
      induction ps with
      | nil => rfl
      | cons a ps ih => exact congrArg (a.original + ·) ih
    rw [H,List.map_ofFn,Fin.sum_ofFn]
    apply Finset.sum_congr rfl
    intro j _
    change _ * (basis j).original = _
    rw [original_basis]; rfl

theorem original_row (i : Fin 24) : laurentNormal (row i).original = universalRow i := by
  unfold row universalRow
  congr 1
  generalize i.val % 3 = n
  induction n with
  | zero => exact original_seed _
  | succ n ih =>
    rw [Function.iterate_succ_apply',Function.iterate_succ_apply']
    change universalD _ + _ * _ = _
    rw [ih]

/-- Homogenize each source word at its two nominal degrees. -/
def tableValue {E : Type*} (o : TableOps E) (v : Fin 24 → E) (z h : E)
    (V S : ℤ) (T : TermTable) : E :=
  o.mul (o.rat T.scale) (o.sum (T.chunks.flatten.map fun t =>
    let w := factors t.2
    let dz := (S-(w.map (rowLetterWeight 1)).sum).toNat
    let dh := (V-(w.map (rowLetterWeight 0)).sum).toNat
    o.mul (o.product (List.replicate dh h)) (o.mul (o.product (List.replicate dz z))
      (o.mul (o.rat t.1) (o.product (w.map v))))))

def slope {E : Type*} (o : TableOps E) (x : Fin 24 → E) (z h : E) (i : Fin 24) : E :=
  if hi : i.val < 7 then tableValue o x z h (rowLetterWeight 0 i+1) (rowLetterWeight 1 i+1)
    (fieldTable (fieldCoord ⟨i.val,hi⟩))
  else if hi' : i.val < 10 then
    o.mul (o.mul (o.rat (-1)) (o.mul (x i) (x i)))
      (tableValue o x z h 1 2 (fieldTable (position ⟨i.val-7,by omega⟩)))
  else o.rat 0

universe u

def evaluate {E : Type u} (o : TableOps E) (x : Fin 24 → E) (z h : E) : RowProgram → E
  | .zero _ _ => o.rat 0
  | .table T V S => tableValue o x z h V S T
  | .add p q => o.add (p.evaluate o x z h) (q.evaluate o x z h)
  | .mul p q => o.mul (p.evaluate o x z h) (q.evaluate o x z h)
  | .diff m p =>
    let y j := (x j,slope o x z h j)
    o.add (p.evaluate o.jet y (z,o.rat 0) (h,o.rat 0)).2
      (o.mul (o.mul (o.rat m) (o.add (x 3) (o.mul (o.rat (-2)) (o.mul h (x 1))))) (p.evaluate o x z h))

end RowProgram
end QS.TStar.Grading
