module

public import QS.Lib.ThreefoldFibreWeighted
public import QS.Lib.BoundaryChartPoints
import QS.Lib.IntegerPolynomialIdentity
import Mathlib.Tactic.FinCases

/-! Change the frozen alphabet from u,v to s=u+v and m=u-v. The
antidiagonal weights are (1,1,2,3) on (a,s,m,η). All tables here are
obtained from the project field and row, including the cancellations in Ds. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Cert Cert.Place
noncomputable section

abbrev tiltedWeights : List ℕ := [0,0,0,1,1,2,3]

@[expose] def tiltedLetters {E : Type*} (o : TableOps E) (x : ℕ → E) (j : Fin 24) : E :=
  if j = 4 then o.mul (o.rat (1/2)) (o.add (x 4) (x 5))
  else if j = 5 then o.mul (o.rat (1/2)) (o.add (x 4) (o.mul (o.rat (-1)) (x 5)))
  else x j

theorem tiltedLetters_rep {A E : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E}
    (r : o.Represents A) (v : ℕ → E) (x : ℕ → A) (h : ∀ j,r.rel (v j) (x j)) (j : Fin 24) :
    r.rel (tiltedLetters o v j) (tiltedLetters (ringOps A) x j) := by
  unfold tiltedLetters
  split_ifs
  · exact r.mul (r.rat _) (r.add (h 4) (h 5))
  · exact r.mul (r.rat _) (r.add (h 4) (r.mul (r.rat _) (h 5)))
  · exact h _

inductive TiltedRow where
  | zeroRow | sumField | diffField | etaField
  deriving DecidableEq

namespace TiltedRow
@[expose] def bound : TiltedRow → ℕ
  | .zeroRow => 6 | .sumField => 2 | .diffField => 3 | .etaField => 4

@[expose] def run {A : Type*} (o : TableOps A) (x : ℕ → A) : TiltedRow → A
  | .zeroRow => tableExpression o (tiltedLetters o x) Data.R0_Xi
  | .sumField => o.add (tableExpression o (tiltedLetters o x) Data.D_u) (tableExpression o (tiltedLetters o x) Data.D_v)
  | .diffField => o.add (tableExpression o (tiltedLetters o x) Data.D_u)
      (o.mul (o.rat (-1)) (tableExpression o (tiltedLetters o x) Data.D_v))
  | .etaField => tableExpression o (tiltedLetters o x) Data.D_e

@[expose] def value {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) : TiltedRow → A
  | .zeroRow => Data.R0_Xi.eval (tiltedLetters (ringOps A) x)
  | .sumField => Data.D_u.eval (tiltedLetters (ringOps A) x) + Data.D_v.eval (tiltedLetters (ringOps A) x)
  | .diffField => Data.D_u.eval (tiltedLetters (ringOps A) x) - Data.D_v.eval (tiltedLetters (ringOps A) x)
  | .etaField => Data.D_e.eval (tiltedLetters (ringOps A) x)

abbrev symbolic (i : TiltedRow) := i.run (laurentOps []) (fun j => some (varPoly j))

theorem symbolic_rep {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (i : TiltedRow) :
    polyRep x i.symbolic (i.value x) := by
  let r := laurentRep x [] (by simp) (by simp)
  have h (j : ℕ) : r.rel (some (varPoly j)) (x j) := by
    intro p hp
    cases Option.some.inj hp
    exact ⟨Nat.zero_lt_one,qeval_varPoly x j⟩
  have H (T : TermTable) := tableExpression_rep r _ _ (tiltedLetters_rep r _ x h) T
  cases i
  · exact H _
  · exact r.add (H _) (H _)
  · have H' := r.add (H Data.D_u) (r.mul (r.rat (-1)) (H Data.D_v))
    simp only [map_neg,map_one,neg_one_mul] at H'
    rw [value,sub_eq_add_neg]
    exact H'
  · exact H _

@[expose] def boundTest (i : TiltedRow) : Bool := (i.symbolic.map (packedBound tiltedWeights i.bound ·.num)).getD false

end TiltedRow

end
end QS.ThreefoldFibreProof
