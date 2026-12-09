module

public import Mathlib.Algebra.Algebra.Rat
public import Mathlib.Algebra.BigOperators.Group.List.Basic
public import Mathlib.Data.Fin.VecNotation

@[expose] public section

namespace QS.TStar

/-- Fourteen fixed coefficients from `statements/N_proof_nodes.md` §4.
The theorem uses `Constants ℂ`. -/
structure Constants (K : Type*) where
  dl : K
  hF : K
  hFF : K
  hFFF : K
  hFFFF : K
  omF : K
  omG : K
  lFF : K
  lFG : K
  lGG : K
  mFFF : K
  mFFG : K
  mFGG : K
  mGGG : K

/-- The alphabet for the generated monomials. The source calls η `e`. -/
def symbols {K A : Type*} (t c d a u v e ti ci di : A) (C : K → A) (k : Constants K) :
    Fin 24 → A :=
  ![t, c, d, a, u, v, e, ti, ci, di, C k.dl, C k.hF, C k.hFF, C k.hFFF, C k.hFFFF,
    C k.omF, C k.omG, C k.lFF, C k.lFG, C k.lGG, C k.mFFF, C k.mFFG, C k.mFGG, C k.mGGG]

/-- A sparse polynomial with one rational scale. Each term pairs its integer coefficient
with a monomial. Short lists group the terms for elaboration. -/
structure TermTable where
  scale : ℚ
  chunks : List (List (ℤ × ℕ))

/-- Bijective base 24. Zero is the empty product. Appending symbol i to a product m
gives the code 1 + i + 24*m, for i between 0 and 23 inclusive. -/
def factors : ℕ → List (Fin 24)
  | 0 => []
  | n + 1 => ⟨n % 24, Nat.mod_lt _ (by decide)⟩ :: factors (n / 24)
termination_by n => n
decreasing_by exact Nat.lt_succ_of_le (Nat.div_le_self _ _)

def TermTable.numerator {A : Type*} [CommRing A] (s : TermTable) (z : Fin 24 → A) : A :=
  (s.chunks.map fun chunk => (chunk.map fun (c, m) =>
    (c : A) * ((factors m).map z).prod).sum).sum

/-- Substitute values of all symbols, then apply the common coefficient scale. -/
def TermTable.eval {A : Type*} [CommRing A] [Algebra ℚ A] (s : TermTable) (z : Fin 24 → A) : A :=
  algebraMap ℚ A s.scale * s.numerator z

end QS.TStar
