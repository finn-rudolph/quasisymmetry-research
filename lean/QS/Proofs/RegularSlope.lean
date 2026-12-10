module

public import QS.Statements.RegularSlope
import QS.Proofs.RegularSlopeBound
import Mathlib.Tactic.NormNum

namespace QS
namespace TStar.RegularChartPoint

open Polynomial

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

private noncomputable def interiorPoly (h : ℂ) : Polynomial ℂ :=
  C 13230 * X^8 - C (19775*h) * X^6 + C (12712*h^2) * X^4 -
    C (1844*h^3) * X^2 + C (672*h^4)

private noncomputable def pivotPoly (h : ℂ) : Polynomial ℂ :=
  C 6265 * X^4 - C (2168*h) * X^2 + C (976*h^2)

private theorem interiorPoly_ne (h : ℂ) : interiorPoly h ≠ 0 := by
  intro he
  have hh := congrArg (fun P : Polynomial ℂ => P.coeff 8) he
  simp only [interiorPoly,coeff_add,coeff_sub,coeff_C_mul,coeff_X_pow,coeff_C,coeff_zero] at hh
  norm_num at hh

private theorem pivotPoly_ne (h : ℂ) : pivotPoly h ≠ 0 := by
  intro he
  have hh := congrArg (fun P : Polynomial ℂ => P.coeff 4) he
  simp only [pivotPoly,coeff_sub,coeff_add,coeff_C_mul,coeff_X_pow,coeff_C,coeff_zero] at hh
  norm_num at hh

private noncomputable abbrev amplitude (p : RegularChartPoint k δ ν) := p.beta*(p.t*p.z)
private noncomputable abbrev pivot (p : RegularChartPoint k δ ν) :=
  40 * amplitude p - 7*p.x^2 + 4*algebraMap ℂ F k.hF

/-- X78, the mixed sum at 1 < w < 2, with its regular denominator cleared. -/
private theorem interior_mixed_face (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hw : ν p.t + 2 • ν p.z < 0)
    (hB : 0 < ν (amplitude p)) :
    0 < ν (Polynomial.aeval p.x (interiorPoly k.hF)) := sorry

/-- At the endpoint, the singular speed pivot in the C3 and trace faces
gives the quartic from X78, before imposing either mixed cubic. -/
private theorem singular_pivot_face (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hw : ν p.t + 2 • ν p.z < 0)
    (hB : ν (amplitude p) = 0) (hden : 0 < ν (pivot p)) :
    0 < ν (Polynomial.aeval p.x (pivotPoly k.hF)) := sorry

/-- X78's two endpoint resultants on the nonsingular speed chart.
Their monic gcd is X² for h = 1 and X²⁰ for h = 0. Both divide X²⁰. -/
private theorem endpoint_mixed_resultants (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hw : ν p.t + 2 • ν p.z < 0)
    (hB : ν (amplitude p) = 0) (hden : ν (pivot p) = 0) :
    0 < ν (p.x^20) := sorry

private theorem half_bound (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hx : ResidueIndep ν ![p.x]) : 0 ≤ ν p.t + 2 • ν p.z := by
  by_contra! hw
  have hB : 0 ≤ ν (amplitude p) := by
    rw [amplitude,ν.map_mul,p.beta_val hd,zero_add]
    exact p.tz_bounded hd p.x_bounded
  rcases hB.eq_or_lt with hB | hB
  · have hden : 0 ≤ ν (pivot p) := by
      have hA (n : ℕ) : 0 ≤ ν (n : F) := (mem_valRing _ _).mp (natCast_mem _ n)
      have hP : 0 ≤ ν (-(7*p.x^2)) := by
        rw [ν.map_neg,ν.map_mul,ν.map_pow,hx.singleton_val,nsmul_zero,add_zero]
        exact hA 7
      apply ν.map_le_add
      · rw [sub_eq_add_neg]
        exact ν.map_le_add ((ν.map_mul _ _).symm ▸ add_nonneg (hA 40) hB.le) hP
      · rw [ν.map_mul]
        exact add_nonneg (hA 4) (place_const_nonneg p.place _)
    rcases hden.eq_or_lt with hden | hden
    · have H := endpoint_mixed_resultants p hd hx hw hB.symm hden.symm
      simpa [ν.map_pow,hx.singleton_val] using H
    · exact (hx.val_aeval _ (pivotPoly_ne _)).not_gt (singular_pivot_face p hd hx hw hB.symm hden)
  · exact (hx.val_aeval _ (interiorPoly_ne _)).not_gt (interior_mixed_face p hd hx hw hB)

end TStar.RegularChartPoint

open TStar

public theorem RegularSlope.proof : RegularSlope := by
  intro k hd I hI hJ _ _ F _ _ _ _ _ δ hi ν hp val ht hr
  let p := RegularChartPoint.ofPrime I hJ hi hp hr ht
  refine ⟨p.x_bounded,?_,fun hx => RegularChartPoint.half_bound p hd hx⟩
  change 0 ≤ ν (p.point (coord .t * spin k))
  rw [map_mul]
  exact p.tz_bounded hd p.x_bounded

end QS
