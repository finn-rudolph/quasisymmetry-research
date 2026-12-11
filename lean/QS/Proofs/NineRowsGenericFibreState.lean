module

public import QS.Lib.NineRowsGenericFibreState
import Mathlib.Tactic.FinCases

public section
namespace QS.NineRowsGenericFibreProof
open TStar TStar.Grading Cert Cert.Place
noncomputable section

def dirComplex (d : Direction) (j : Fin 3) : ℂ := d.pos j

theorem dirComplex_ne (d : Direction) (j : Fin 3) : dirComplex d j ≠ 0 := by
  exact Rat.cast_ne_zero.mpr (show d.pos j ≠ 0 by cases d <;> fin_cases j <;> decide)

private theorem physical_state_symbols {A : Type} [CommRing A] [Algebra ℚ A] (c : ℂ →+* A)
    (k : Constants ℂ) (hd : k.dl = 1) (d : Direction) (a u v e h : A) :
    chartLetters c k (c ∘ dirComplex d) (fun j => c (dirComplex d j)⁻¹) a u v e =
      stateAlphabet (ringOps A) d (statePoint c k a u v e h) := by
  have hc (z : ℚ) : c (z : ℂ) = algebraMap ℚ A z :=
    DFunLike.congr_fun (show c.comp (algebraMap ℚ ℂ) = algebraMap ℚ A from Subsingleton.elim _ _) z
  have hinv (j : Fin 3) : c (dirComplex d j)⁻¹ = algebraMap ℚ A (d.pos j)⁻¹ :=
    (congrArg c (Rat.cast_inv (d.pos j)).symm).trans (hc _)
  have h1 : c k.dl = algebraMap ℚ A 1 := by rw [hd,map_one,map_one]
  have hpos (j : Fin 3) : c (dirComplex d j) = algebraMap ℚ A (d.pos j) := hc _
  simp only [chartLetters,stateAlphabet,symbols,ringOps,Function.comp_apply,id_eq,
    hpos,hinv,h1,statePoint]

/-- A successful C3 comparison identifies the state polynomial with its
specified primitive row in any complex algebra, including nonreduced ones. -/
theorem stateCheck_value {A : Type} [CommRing A] [Algebra ℚ A] (c : ℂ →+* A)
    (k : Constants ℂ) (hd : k.dl = 1) (d : Direction) (i : Fin 9) (a u v e h : A)
    (chk : stateCheck d i = true) :
    let q : Fin 3 → ℂ := fun j => d.pos j
    let x := statePoint c k a u v e h
    let vals := chartLetters c k (c ∘ q) (fun j => c (q j)⁻¹) a u v e
    let s := comparisonScale (statePolynomial d i) (d.fullAt i)
    s ≠ 0 ∧ homogenizedAt (c.comp (algebraMap ℚ ℂ)) (nineIndex i) vals 0 h =
      algebraMap ℚ A s * Cert.eval x (d.fullAt i) := by
  let x := statePoint c k a u v e h
  have hs := physical_state_symbols c k hd d a u v e h
  have hp := RowProgram.homogenizedAt_program c k (dirComplex d) (dirComplex_ne d)
    (nineIndex i) a u v e 0 h
  have hr := proportional_value x (r := statePolynomial d i) (p := d.fullAt i) (statePolynomial_rep d x i) chk
  refine ⟨hr.1,hp.trans ?_⟩
  exact (congrArg (fun z => (RowProgram.row (nineIndex i)).ringEval z 0 h) hs).trans hr.2

end
end QS.NineRowsGenericFibreProof
