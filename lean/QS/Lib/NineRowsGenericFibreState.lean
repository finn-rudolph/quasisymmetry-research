module

public import QS.Lib.NineRowsGenericFibreDirections
public import QS.Lib.NineRowsGenericFibreCompare
public import QS.Lib.BigradedRowHomogenization
import Mathlib.Tactic.FinCases

/-! Evaluate the actual normalized radial rows at z=0 and either C3
direction. The thirteen profile letters remain independent until evaluation. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof

open TStar TStar.Grading Cert Cert.Place
noncomputable section

def stateAlphabet {E : Type*} (o : TableOps E) (d : Direction) (x : ℕ → E) : Fin 24 → E :=
  let q := d.pos
  let k : Constants E :=
    ⟨o.rat 1,x 5,x 6,x 7,x 8,x 9,x 10,x 11,x 12,x 13,x 14,x 15,x 16,x 17⟩
  symbols (o.rat (q 0)) (o.rat (q 1)) (o.rat (q 2)) (x 0) (x 1) (x 2) (x 3)
    (o.rat (q 0)⁻¹) (o.rat (q 1)⁻¹) (o.rat (q 2)⁻¹) id k

def statePolynomial (d : Direction) (i : Fin 9) : Option Place.Poly :=
  (RowProgram.row (nineIndex i)).evaluate ordinaryOps (stateAlphabet ordinaryOps d cpVar)
    (ordinaryOps.rat 0) (cpVar 4)

def stateCheck (d : Direction) (i : Fin 9) : Bool :=
  proportional (statePolynomial d i) (d.fullAt i)

def statePoint {A : Type} [CommRing A] (c : ℂ →+* A) (k : Constants ℂ)
    (a u v e h : A) : ℕ → A
  | 0 => a
  | 1 => u
  | 2 => v
  | 3 => e
  | 4 => h
  | 5 => c k.hF
  | 6 => c k.hFF
  | 7 => c k.hFFF
  | 8 => c k.hFFFF
  | 9 => c k.omF
  | 10 => c k.omG
  | 11 => c k.lFF
  | 12 => c k.lFG
  | 13 => c k.lGG
  | 14 => c k.mFFF
  | 15 => c k.mFFG
  | 16 => c k.mFGG
  | 17 => c k.mGGG
  | _ => 0

theorem statePolynomial_rep {A : Type} [CommRing A] [Algebra ℚ A] (d : Direction)
    (x : ℕ → A) (i : Fin 9) : polyRep x (statePolynomial d i)
      ((RowProgram.row (nineIndex i)).ringEval (stateAlphabet (ringOps A) d x) 0 (x 4)) := by
  let r := ordinaryRep x
  apply RowProgram.evaluate_rep (RowProgram.row (nineIndex i)) r
    (v := stateAlphabet ordinaryOps d cpVar) (x := stateAlphabet (ringOps A) d x)
    (Z := ordinaryOps.rat 0) (H := cpVar 4) (z := 0) (h := x 4)
  · intro j
    fin_cases j
    · exact r.rat (d.pos 0)
    · exact r.rat (d.pos 1)
    · exact r.rat (d.pos 2)
    · exact ordinaryRep_var x 0
    · exact ordinaryRep_var x 1
    · exact ordinaryRep_var x 2
    · exact ordinaryRep_var x 3
    · exact r.rat (d.pos 0)⁻¹
    · exact r.rat (d.pos 1)⁻¹
    · exact r.rat (d.pos 2)⁻¹
    · exact r.rat 1
    · exact ordinaryRep_var x 5
    · exact ordinaryRep_var x 6
    · exact ordinaryRep_var x 7
    · exact ordinaryRep_var x 8
    · exact ordinaryRep_var x 9
    · exact ordinaryRep_var x 10
    · exact ordinaryRep_var x 11
    · exact ordinaryRep_var x 12
    · exact ordinaryRep_var x 13
    · exact ordinaryRep_var x 14
    · exact ordinaryRep_var x 15
    · exact ordinaryRep_var x 16
    · exact ordinaryRep_var x 17
  · simpa only [map_zero] using r.rat 0
  · exact ordinaryRep_var x 4

end
end QS.NineRowsGenericFibreProof
