module

public import Mathlib.Algebra.MvPolynomial.Derivation
public import Mathlib.Basic.Complex.Basic
public import Mathlib.Data.Fin.VecNotation
public import Mathlib.RingTheory.Ideal.Quotient.Operations
public import Mathlib.Tactic.Ring

/-! The chart of `statements/N_proof_nodes.md` §4, in the presentation with three inverse
variables. The construction of a derivation works for any seven polynomial components. -/

@[expose] public section

namespace QS.TStar

/-- The seven chart coordinates, in the order of the field components in `field.txt`. -/
inductive Coord where
  | t | c | d | a | u | v | eta
  deriving DecidableEq, Repr

/-- The coordinates that are units on the chart. -/
def position : Fin 3 → Coord := ![.t, .c, .d]

abbrev Poly := MvPolynomial (Coord ⊕ Fin 3) ℂ

noncomputable section

def x (i : Coord) : Poly := MvPolynomial.X (.inl i)
def xi (i : Fin 3) : Poly := MvPolynomial.X (.inr i)

/-- The three polynomials imposing the inverse relations. -/
def relation (i : Fin 3) : Poly := x (position i) * xi i - 1

def relations : Ideal Poly := Ideal.span (Set.range relation)

/-- The complex Laurent chart ring ℂ[t±,c±,d±,a,u,v,η]. -/
abbrev ChartRing := Poly ⧸ relations

def proj : Poly →ₐ[ℂ] ChartRing := Ideal.Quotient.mkₐ ℂ relations

def coord (i : Coord) : ChartRing := proj (x i)

/-- Prescribe the seven components and differentiate each inverse by the inverse rule. -/
def polyDerivation (F : Coord → Poly) : Derivation ℂ Poly Poly :=
  MvPolynomial.mkDerivation ℂ (Sum.elim F (fun i => -(xi i)^2 * F (position i)))

private theorem preservesRelations (F : Coord → Poly) (p : Poly) (hp : p ∈ relations) :
    polyDerivation F p ∈ relations := by
  induction hp using Submodule.span_induction with
  | mem g hg =>
    obtain ⟨i, rfl⟩ := hg
    have h : polyDerivation F (relation i) = -(xi i * F (position i)) * relation i := by
      simp only [relation, map_sub, Derivation.map_one_eq_zero, sub_zero, Derivation.leibniz,
        smul_eq_mul, polyDerivation, x, xi, MvPolynomial.mkDerivation_X, Sum.elim_inl,
        Sum.elim_inr]
      ring
    rw [h]
    exact relations.mul_mem_left _ (Ideal.subset_span ⟨i, rfl⟩)
  | zero => simp
  | add _ _ _ _ hp hq =>
    rw [map_add]
    exact relations.add_mem hp hq
  | smul r p hp ih =>
    rw [smul_eq_mul, Derivation.leibniz, smul_eq_mul, smul_eq_mul]
    exact relations.add_mem (relations.mul_mem_left _ ih) (relations.mul_mem_right _ hp)

theorem proj_derivation_zero (F : Coord → Poly) (p : Poly) (h : proj p = 0) :
    proj (polyDerivation F p) = 0 :=
  Ideal.Quotient.eq_zero_iff_mem.mpr (preservesRelations F p (Ideal.Quotient.eq_zero_iff_mem.mp h))

/-- The induced ℂ-derivation on the quotient itself. -/
def chartDerivation (F : Coord → Poly) : Derivation ℂ ChartRing ChartRing :=
  Derivation.liftOfSurjective (Ideal.Quotient.mkₐ_surjective ℂ relations)
    (d := polyDerivation F) (proj_derivation_zero F)

theorem chartDerivation_proj (F : Coord → Poly) (p : Poly) :
    chartDerivation F (proj p) = proj (polyDerivation F p) :=
  Derivation.liftOfSurjective_apply (Ideal.Quotient.mkₐ_surjective ℂ relations)
    (proj_derivation_zero F) p

theorem chartDerivation_coord (F : Coord → Poly) (i : Coord) :
    chartDerivation F (coord i) = proj (F i) := by
  simp [coord, chartDerivation_proj, polyDerivation, x]

end
end QS.TStar
