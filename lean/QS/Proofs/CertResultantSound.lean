module

public import QS.Statements.CertResultantSound
import QS.Lib.CertElimGrid
import QS.Lib.CertElimDegree
import QS.Lib.CertElimPoint
import Mathlib.Combinatorics.Nullstellensatz
import Mathlib.Data.Int.Interval

namespace QS
open Cert

public theorem CertResultantSound.proof : CertResultantSound := by
  intro c hc hgrid A _ x
  obtain ⟨hf,hg,hsf,hsg,he⟩ := resHead_spec hc
  have hbounds := resBounds_spec c
  have hex (t) (ht : t ∈ c.elim) := expsLe_spec _ _ (he t ht)
  have hlen (t) (ht : t ∈ c.elim) : t.2.length ≤ c.r := hbounds.1 ▸ (hex t ht).1
  let f := formalU (c.f.map (termsPoly c.r digit))
  let g := formalU (c.g.map (termsPoly c.r digit))
  let E := termsPoly c.r (fun (e : List ℕ) i => e.getD i 0) c.elim
  let m := c.f.length-1
  let n := c.g.length-1
  let lhs := f.resultant g m n
  let rhs := MvPolynomial.C c.content * E
  let D (i : Fin c.r) := (resBounds c).getD i 0
  let S (i : Fin c.r) := Finset.Icc (1 : ℤ) (D i + 1)
  have heq : lhs - rhs = 0 := by
    apply MvPolynomial.eq_zero_of_eval_zero_at_prod_finset _ S
    · intro i
      have h₁ : lhs.degreeOf i ≤ D i := by
        dsimp only [D]
        rw [hbounds.2 i i.isLt]
        exact degreeOf_resultant _ _ _ _ _ _ _ (formalU_terms_degree _ _ _) (formalU_terms_degree _ _ _)
      have h₂ : rhs.degreeOf i ≤ D i :=
        (MvPolynomial.degreeOf_C_mul_le ..).trans (termsPoly_degree _ _ _ _ _ fun t ht => (hex t ht).2 i)
      have hh := (MvPolynomial.degreeOf_sub_le i lhs rhs).trans (max_le h₁ h₂)
      simpa [S, Int.card_Icc] using Nat.lt_succ_of_le hh
    · intro z hz
      have hzi (i : Fin c.r) := Finset.mem_Icc.mp (hz i)
      let w (i : Fin c.r) := (z i).toNat
      have hw (i : Fin c.r) : (w i : ℤ) = z i := Int.toNat_of_nonneg (by have := (hzi i).1; omega)
      have hwg : List.ofFn w ∈ resPoints c := by
        apply grid_mem_ofFn _ hbounds.1
        intro i
        have ⟨ha,hb⟩ := hzi i
        change _ ≤ (D i : ℤ)+1 at hb
        have := hw i
        dsimp only [D] at hb
        omega
      have hv := resAtVals_sound _ _ _ _ (by simpa [evalAllAt_map] using hf)
        (by simpa [evalAllAt_map] using hg) (hgrid _ hwg)
      have hh (qs : List CPoly) : (evalAllAt (List.ofFn w) qs).length = qs.length := by simp [evalAllAt_map]
      rw [hh, hh] at hv
      have hev : MvPolynomial.eval z = MvPolynomial.eval₂Hom (Int.castRingHom ℤ) (fun i => (w i : ℤ)) := by
        simp only [hw]; rfl
      rw [hev, map_sub, sub_eq_zero]
      dsimp only [lhs, rhs, f, g, E]
      rw [← Polynomial.resultant_map_map, map_mul, MvPolynomial.eval₂Hom_C, universalE_at _ _ hlen,
          universalU_at, universalU_at]
      exact hv
  let φ := MvPolynomial.eval₂Hom (Int.castRingHom A) (fun i : Fin c.r => x i)
  have hh := congrArg φ (sub_eq_zero.mp heq)
  dsimp only [lhs, rhs, φ, f, g, E] at hh
  rw [← Polynomial.resultant_map_map, universalU_eval _ _ _ hsf, universalU_eval _ _ _ hsg,
    map_mul, MvPolynomial.eval₂Hom_C, universalE_eval _ _ _ hlen] at hh
  exact hh

end QS
