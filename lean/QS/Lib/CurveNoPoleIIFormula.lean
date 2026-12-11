module

public import QS.Defs.CertSeries
public import QS.Lib.ChartExpressions

@[expose] public section
namespace QS.CurveNoPoleIIProof

/-- Arithmetic common to the stored coefficient expressions and the chart polynomials.
Keep numerator and denominator separate so filling in the letters gives the stored
expression syntactically, including the original integer literals. -/
inductive Formula where
  | v (i : Fin 24)
  | num (n d : ℕ)
  | neg (a : Formula)
  | add (a b : Formula)
  | mul (a b : Formula)
  | pow (a : Formula) (n : ℕ)

namespace Formula
open Cert.Place

def fill (u : Fin 24 → Expr) : Formula → Expr
  | .v i => u i
  | .num n d => .coeff ⟨[(Int.ofNat n,nat_lit 0)],d⟩
  | .neg a => .neg (a.fill u)
  | .add a b => .add (a.fill u) (b.fill u)
  | .mul a b => .mul (a.fill u) (b.fill u)
  | .pow a n => .pow (a.fill u) n

def polynomial (u : Fin 24 → ChartCalc.Expr) : Formula → ChartCalc.Expr
  | .v i => u i
  | .num n d => .rat ((n : ℚ) / d)
  | .neg a => .neg (a.polynomial u)
  | .add a b => .add (a.polynomial u) (b.polynomial u)
  | .mul a b => .mul (a.polynomial u) (b.polynomial u)
  | .pow a n => .pow (a.polynomial u) n

def usesOnly (ok : Fin 24 → Bool) : Formula → Bool
  | .v i => ok i
  | .num _ _ => true
  | .neg a | .pow a _ => a.usesOnly ok
  | .add a b | .mul a b => a.usesOnly ok && b.usesOnly ok

end Formula
end QS.CurveNoPoleIIProof
