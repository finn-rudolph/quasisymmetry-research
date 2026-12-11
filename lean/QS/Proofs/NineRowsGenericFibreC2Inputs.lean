module

public import QS.Lib.NineRowsGenericFibreCompare
public import QS.Data.NZeroC2Lifts
import QS.Proofs.NZeroC2LiftsAccept
import QS.Proofs.CertSumSound
import Mathlib.Tactic.FinCases

/-! M165 C2. Each of the five stored combinations is an identity among
the actual normalized velocity tops, with its primitive row factors restored. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading Cert Cert.Place Cert.Data.NZeroC2Lifts MvPolynomial
noncomputable section

def packedBoundary (i : Fin 9) : CPoly := ![p1,p3,p5,p7,p9,p11,p13,p15,p17] i

def liftTerms : Fin 5 → List (CPoly × Fin 9) := ![
  [(p0,0),(p2,1),(p4,2),(p6,3),(p8,4),(p10,5),(p12,6),(p14,7),(p16,8)],
  [(p19,0),(p20,1),(p21,2),(p22,3),(p23,4),(p24,6),(p25,7)],
  [(p27,0),(p28,1),(p29,2),(p30,3),(p31,4),(p32,5),(p33,6),(p34,7),(p35,8)],
  [(p37,0),(p38,1),(p39,2),(p40,3),(p41,4),(p42,5),(p43,6),(p44,7)],
  [(p46,0),(p47,1),(p48,2),(p49,3),(p50,4),(p51,5),(p52,6),(p53,7)]]

def boundaryPolynomial (i : Fin 9) : Option Place.Poly :=
  ordinaryOps.nine (unitAlphabet ordinaryOps (cpVar 0) (cpVar 1) (cpVar 2) (cpVar 3) (cpVar 4)) i

def boundaryScale (i : Fin 9) : ℚ := comparisonScale (boundaryPolynomial i) (packedBoundary i)

-- The evaluator takes two charged derivatives of the three frozen seed tables.
set_option maxHeartbeats 1400000 in
theorem boundaryChecks (i : Fin 9) : proportional (boundaryPolynomial i) (packedBoundary i) = true := by
  fin_cases i <;> decide +kernel

end
end QS.NineRowsGenericFibreProof
