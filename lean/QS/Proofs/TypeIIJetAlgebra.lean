module

public import QS.Lib.QuadraticSeriesJet
public import QS.Lib.WeightedChartWords
public import QS.Data.TypeIICofactors
public import QS.Defs.TStarSystem
import Mathlib.Tactic

/-! The two initial canonical identities. All table coefficients come from the frozen
field and R1. Slots 0 through 11 are the first and second coefficients of c,d,a,u,v,η
after normalization, 12 and 13 belong to the speed, and 14 through 27 are the profiles. -/

@[expose] public section
namespace QS.TStar.TypeIIJets

open ChartWords ChartCalc ChartCalc.QuadraticJet

def weightOf : Fin 24 → ℤ :=
  ![-2,1,1,1,1,1,2,2,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0]

def coordOf (i : ℕ) : Coord := (![Coord.t,.c,.d,.a,.u,.v,.eta] ⟨i%7,Nat.mod_lt _ (by decide)⟩)
def height (i : ℕ) : ℤ := (weightOf ⟨i%7,(Nat.mod_lt _ (by decide)).trans (by decide : 7 < 24)⟩) + 1
def speed : Jet := ⟨.rat 1,.var 12,.var 13⟩

def regularJet (a : ℚ) (i : ℕ) : Jet := ⟨.rat a,.var i,.var (i+1)⟩
def reciprocalJet (i : ℕ) : Jet :=
  let a := Expr.var i
  ⟨.rat 2,times (.rat (-4)) a,plus (times (.rat 8) (a.pow 2)) (times (.rat (-4)) (.var (i+1)))⟩

def alphabet (i : Fin 24) : Jet :=
  match i.val with
  | 0 => .constant (.rat (-1/4))
  | 1 => regularJet (1/2) 0
  | 2 => regularJet (1/2) 2
  | 3 => regularJet 0 4
  | 4 => regularJet (-1) 6
  | 5 => regularJet (-1) 8
  | 6 => regularJet 0 10
  | 7 => .constant (.rat (-4))
  | 8 => reciprocalJet 0
  | 9 => reciprocalJet 2
  | n => .constant (.var (n+4))

def derivativeJet (m : ℤ) (u : Jet) : Jet :=
  speed.mul ⟨times (.rat (-m)) u.c0, times (.rat (1-m)) u.c1, times (.rat (2-m)) u.c2⟩

def shiftedTerm (h : ℤ) (u : ℚ × Word) : Jet :=
  let n := (h-weight weightOf u.2).toNat
  if n > 2 then .constant (.rat 0) else (term alphabet u.1 u.2).shift n

def rowJet (h : ℤ) (p : Row) : Jet :=
  let terms := (p.filter (fun u => (h-weight weightOf u.2).toNat ≤ 2)).map (shiftedTerm h)
  ⟨Expr.sum (terms.map Jet.c0),Expr.sum (terms.map Jet.c1),Expr.sum (terms.map Jet.c2)⟩

def component (i : ℕ) (n : ℕ) : Expr :=
  let j : Fin 24 := ⟨i%7,(Nat.mod_lt _ (by decide)).trans (by decide : 7 < 24)⟩
  let d := derivativeJet (weightOf j) (alphabet j)
  let f := rowJet (height i) (words (fieldTable (coordOf i)))
  if n = 1 then plus d.c1 f.c1.neg else plus d.c2 f.c2.neg

def residual (i n : ℕ) : Expr := if i = 7 then .var 12 else component i n

def row := words Data.R1_W12

def target : Expr :=
  plus (times (.rat 2) ((Expr.var 4).pow 2)) (Expr.var 15).neg

def multiplier (c : List (ℤ × Option ℕ)) : Expr :=
  Expr.sum (c.map fun (a,i) => match i with
    | none => Expr.rat a
    | some j => times (.rat a) (.var j))

def linearIdentity : Expr :=
  plus (plus (rowJet 5 row).c1 (times (.rat 60) (.var 12)))
    (times (.rat 60) (plus (component 1 1) (component 2 1)))

def chunk (i : ℕ) := (row.drop (750*i)).take 750

def piece (i : ℕ) : Expr := Expr.sum ((TypeIIData.quadraticPieces[i]?.getD []).map fun (q,m) =>
  m.foldr (fun n e => times (.var n) e) (.rat q))

noncomputable def pieceCheck (i : ℕ) := (plus (rowJet 5 (chunk i)).c2 (piece i).neg).zeroCheck 0

def compactRow : Expr := plus (piece 0) (plus (piece 1) (plus (piece 2) (piece 3)))

def quadraticIdentity : Expr :=
  let combination := Expr.sum (TypeIIData.cofactors.map fun (i,n,c) => times (multiplier c) (residual i n))
  plus (plus compactRow (times (.rat 12) target)) combination.neg

theorem row_bounds : bounded row weightOf 5 := by decide +kernel
theorem field_bounds (i : Fin 7) : bounded (words (fieldTable (coordOf i))) weightOf (height i) := by
  fin_cases i <;> decide +kernel

theorem compact_eq {K : Type*} [Field K] [CharZero K] (x : ℕ → K)
    (hc : ∀ i : Fin 4, pieceCheck i) : compactRow.value x = (rowJet 5 row).c2.value x := by
  have he (i : Fin 4) := Expr.value_zero_of_check x (B := 0) (by simp [Cert.mono_zero]) _ (hc i)
  have part (i : Fin 4) : (piece i).value x = (rowJet 5 (chunk i)).c2.value x := by
    have h := he i
    simp only [plus_value,Expr.value] at h
    linear_combination -h
  have hs : row.length ≤ 3000 := by decide +kernel
  have append (p q : Row) : (rowJet 5 (p++q)).c2.value x = (rowJet 5 p).c2.value x+(rowJet 5 q).c2.value x := by
    simp only [rowJet,List.filter_append,List.map_append,Expr.sum_value,List.sum_append]
  have hr : chunk 0 ++ (chunk 1 ++ (chunk 2 ++ chunk 3)) = row := by
    change row.take 750 ++ ((row.drop 750).take 750 ++ ((row.drop 1500).take 750 ++ (row.drop 2250).take 750)) = row
    have last : (row.drop 2250).take 750 = row.drop 2250 := List.take_of_length_le (by simp; omega)
    rw [last,show row.drop 2250 = (row.drop 1500).drop 750 by simp, List.take_append_drop,
      show row.drop 1500 = (row.drop 750).drop 750 by simp, List.take_append_drop, List.take_append_drop]
  rw [← hr,append,append,append]
  simp only [compactRow,plus_value]
  exact congrArg₂ (·+·) (part 0) (congrArg₂ (·+·) (part 1) (congrArg₂ (·+·) (part 2) (part 3)))

end QS.TStar.TypeIIJets
