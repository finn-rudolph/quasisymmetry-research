module

public import QS.Lib.NineRowsGenericFibreMacaulay
public import QS.Statements.CertMinorSound
import QS.Proofs.CertMinorSound
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Finsupp.LinearCombination

/-! C3 dimension bounds on the actual monomial span in any zero algebra of
the given generators. In particular the algebra can be their quotient ring. -/

public section
namespace QS.NineRowsGenericFibreProof

open Cert Cert.Macaulay

noncomputable section

@[expose] def columnSpan {A : Type*} [CommRing A] [Algebra ℚ A]
    (x : ℕ → A) (ws : List ℕ) (n : ℕ) : Submodule ℚ A :=
  Submodule.span ℚ (Set.range fun j : Fin (columns ws n).length => mono x ((columns ws n)[j]))

private theorem row_bound {A : Type*} [CommRing A] [Algebra ℚ A] {N : ℕ}
    (x : ℕ → A) (ws : List ℕ) (n : ℕ) (hnc : N = (columns ws n).length)
    (rs : List (List (ℕ × ℤ))) (h :
      ∀ r ∈ rs, (∑ j : Fin (columns ws n).length, (entryOf r j : A)*mono x ((columns ws n)[j])) = 0) :
    Module.finrank ℚ (columnSpan x ws n) +
      (Matrix.of fun (i : Fin rs.length) (j : Fin N) => (entryOf rs[i] j : ℚ)).rank ≤ N := by
  subst N
  let v (j : Fin (columns ws n).length) := mono x ((columns ws n)[j])
  let F := Fintype.linearCombination ℚ v
  let M := Matrix.of fun (i : Fin rs.length) (j : Fin (columns ws n).length) => (entryOf rs[i] j : ℚ)
  have hr : Submodule.span ℚ (Set.range M.row) ≤ LinearMap.ker F := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i,rfl⟩
    change F (M.row i) = 0
    simp only [F, Fintype.linearCombination_apply, Algebra.smul_def, M, Matrix.row_apply,
      Matrix.of_apply, map_intCast, v]
    exact h _ (List.getElem_mem ..)
  have hle := Submodule.finrank_mono hr
  have hsum := F.finrank_range_add_finrank_ker
  rw [Fintype.range_linearCombination, Module.finrank_pi, Fintype.card_fin] at hsum
  change Module.finrank ℚ (Submodule.span ℚ (Set.range v)) + M.rank ≤ _
  rw [Matrix.rank_eq_finrank_span_row]
  omega

/-- The certified rank controls the degree-n quotient. The column count is
checked separately from the certificate's stored ncols field. -/
theorem macaulay_bound_of_minor {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A)
    (ws : List ℕ) (n : ℕ) (fs : List (ℕ × CPoly)) (c : MinorCert)
    (hw : ∀ w ∈ ws, 0 < w) (hn : n < 256) (ht : c.rows = rows ws n fs)
    (hhom : homogeneous ws fs = true) (hc : c.ncols = (columns ws n).length)
    (hhead : minorHead c = true) (hseg : ∀ k ≤ c.cps.length, minorSeg c k = true)
    (hz : ∀ dp ∈ fs, eval x dp.2 = 0) :
    Module.finrank ℚ (columnSpan x ws n) + c.rowSel.length ≤ c.ncols := by
  have hbound := row_bound x ws n hc c.rows (by
    intro r hr
    obtain ⟨dp, hd, _, s, _, h⟩ := macaulay_row_value x hw hn hhom (ht ▸ hr)
    rw [h, hz dp hd, mul_zero])
  have hr := (CertMinorSound.proof c hhead hseg).2
  exact (Nat.add_le_add_left hr _).trans hbound

theorem columns_vanish_of_bound_zero {A : Type*} [CommRing A] [Algebra ℚ A]
    (x : ℕ → A) (ws : List ℕ) (n : ℕ) (h : Module.finrank ℚ (columnSpan x ws n) = 0)
    {m : ℕ} (hm : m ∈ columns ws n) : mono x m = 0 := by
  let v (j : Fin (columns ws n).length) := mono x ((columns ws n)[j])
  let j : Fin (columns ws n).length := ⟨_, List.idxOf_lt_length_of_mem hm⟩
  have he : v j = mono x m := congrArg (mono x) (List.getElem_idxOf j.isLt)
  let _ := Module.Finite.span_of_finite ℚ (Set.finite_range v)
  have hbot : Submodule.span ℚ (Set.range v) = ⊥ := Submodule.finrank_eq_zero.mp h
  have hmem : v j ∈ Submodule.span ℚ (Set.range v) := Submodule.subset_span ⟨j,rfl⟩
  rwa [he, hbot, Submodule.mem_bot] at hmem

end
end QS.NineRowsGenericFibreProof
