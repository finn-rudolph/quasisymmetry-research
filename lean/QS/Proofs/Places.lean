module

public import QS.Defs.Places
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-! Lemmas on the definitions of `QS/Defs/Places.lean`: each says that a definition means what
`lean/statements/PlaceLemma.md` says it means, on the frozen data. -/

public section

namespace QS.TStar

/-- `k = 1/t`: `curv` is the inverse of the coordinate `t`. -/
theorem coord_t_mul_curv : coord .t * curv = 1 := by
  have h : proj (relation 0) = 0 :=
    Ideal.Quotient.eq_zero_iff_mem.mpr (Ideal.subset_span ⟨0, rfl⟩)
  rw [relation, map_sub, map_mul, map_one, sub_eq_zero] at h
  exact h

private theorem f12 : factors 12 = [11] := by decide +kernel
private theorem f26 : factors 26 = [1, 0] := by decide +kernel
private theorem f27 : factors 27 = [2, 0] := by decide +kernel
private theorem f28 : factors 28 = [3, 0] := by decide +kernel
private theorem f50 : factors 50 = [1, 1] := by decide +kernel
private theorem f51 : factors 51 = [2, 1] := by decide +kernel
private theorem f53 : factors 53 = [4, 1] := by decide +kernel
private theorem f75 : factors 75 = [2, 2] := by decide +kernel
private theorem f78 : factors 78 = [5, 2] := by decide +kernel
private theorem f100 : factors 100 = [3, 3] := by decide +kernel
private theorem f611 : factors 611 = [10, 0, 0] := by decide +kernel
private theorem f635 : factors 635 = [10, 1, 0] := by decide +kernel
private theorem f659 : factors 659 = [10, 2, 0] := by decide +kernel

private theorem proj_two : proj (2 : Poly) = 2 := map_ofNat proj 2

/-- The frozen component `D t` is `t (2 (c + d - a) - δ t)` (`statements/N_proof_nodes.md` §4). -/
theorem D_coord_t (k : Constants ℂ) : D k (coord .t) =
    coord .t * (2 * (coord .c + coord .d - coord .a) - algebraMap ℂ ChartRing k.dl * coord .t) := by
  rw [D, chartDerivation_coord, field, specialize]
  simp [fieldTable, TermTable.eval, TermTable.numerator, Data.D_t, Data.D_t_terms0, f26, f27, f28,
    f611, symbols, coord, proj_two]
  ring

/-- The frozen component `D c` is `c (u + σ)`: `sigma` is the `σ` of
`statements/N_proof_nodes.md` §4. -/
theorem D_coord_c (k : Constants ℂ) : D k (coord .c) = coord .c * (coord .u + sigma k) := by
  rw [D, chartDerivation_coord, field, specialize]
  simp [fieldTable, TermTable.eval, TermTable.numerator, Data.D_c, Data.D_c_terms0, f50, f51, f53,
    f635, symbols, coord, proj_two, sigma]
  ring

/-- The frozen component `D d` is `d (v - σ)`. -/
theorem D_coord_d (k : Constants ℂ) : D k (coord .d) = coord .d * (coord .v - sigma k) := by
  rw [D, chartDerivation_coord, field, specialize]
  simp [fieldTable, TermTable.eval, TermTable.numerator, Data.D_d, Data.D_d_terms0, f51, f75, f78,
    f659, symbols, coord, proj_two, sigma]
  ring

/-- The frozen component `D a` is `h_F - a² - 2 δ t c`. -/
theorem D_coord_a (k : Constants ℂ) : D k (coord .a) =
    algebraMap ℂ ChartRing k.hF - coord .a ^ 2 -
      2 * algebraMap ℂ ChartRing k.dl * coord .t * coord .c := by
  rw [D, chartDerivation_coord, field, specialize]
  simp [fieldTable, TermTable.eval, TermTable.numerator, Data.D_a, Data.D_a_terms0, f12, f100,
    f635, symbols, coord, proj_two]
  ring

/-- `ℓ = -D t / t` is `2 (a - c - d) + δ t` (the dictionary of `swarm/M155/result.md` §1.5). -/
theorem ell_eq (k : Constants ℂ) :
    ell k = 2 * (coord .a - coord .c - coord .d) + algebraMap ℂ ChartRing k.dl * coord .t := by
  rw [ell, D_coord_t]
  linear_combination
    (-(2 * (coord .c + coord .d - coord .a) - algebraMap ℂ ChartRing k.dl * coord .t)) *
      coord_t_mul_curv

/-- `z = σ - δ t / 2`: `z` and `σ` differ by a multiple of `t`. -/
theorem spin_eq (k : Constants ℂ) :
    spin k = sigma k - algebraMap ℂ ChartRing (k.dl / 2) * coord .t := by
  have h : algebraMap ℂ ChartRing k.dl = 2 * algebraMap ℂ ChartRing (k.dl / 2) := by
    rw [← map_ofNat (algebraMap ℂ ChartRing) 2, ← map_mul]
    congr 1
    ring
  rw [spin, sigma, h]
  ring

/-- `x` is the mean of `a` and `b = a + δ t` (`statements/N_proof_nodes.md` §4 (R4), §5). -/
theorem xMean_eq (k : Constants ℂ) :
    2 * xMean k = coord .a + (coord .a + algebraMap ℂ ChartRing k.dl * coord .t) := by
  have h : algebraMap ℂ ChartRing k.dl = 2 * algebraMap ℂ ChartRing (k.dl / 2) := by
    rw [← map_ofNat (algebraMap ℂ ChartRing) 2, ← map_mul]
    congr 1
    ring
  rw [xMean, h]
  ring

/-- `r_1 = u`: the jets of `jetR` start as in `statements/N_proof_nodes.md` §4. -/
theorem jetR_one (k : Constants ℂ) : jetR k 1 = coord .u := by
  simp [jetR]

/-- `s_1 = v`. -/
theorem jetS_one (k : Constants ℂ) : jetS k 1 = coord .v := by
  simp [jetS]

section Place

variable {F' : Type} [CommRing F']

/-- A shift at least `s` is a shift at least `s'` for every `s' ≤ s`. -/
theorem HasShift.mono {ν : AddValuation F' (WithTop ℤ)} {δ : F' → F'} {s s' : ℤ}
    (h : HasShift ν δ s) (hs : s' ≤ s) : HasShift ν δ s' := fun f =>
  (add_le_add le_rfl (WithTop.coe_le_coe.mpr hs)).trans (h f)

/-- The exact shift is unique. -/
theorem IsExactShift.unique {ν : AddValuation F' (WithTop ℤ)} {δ : F' → F'} {s s' : ℤ}
    (h : IsExactShift ν δ s) (h' : IsExactShift ν δ s') : s = s' := by
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · exact h.2 (h'.1.mono hlt)
  · exact h'.2 (h.1.mono hlt)

/-- For a valuation that is trivial on `ℂ`, the empty family has algebraically independent
residues: the condition "transcendence degree `0`" of a curve place asks only that no element
of the valuation ring has a transcendental residue. -/
theorem residueIndep_empty [Algebra ℂ F'] {ν : AddValuation F' (WithTop ℤ)}
    (h : ∀ c : ℂ, c ≠ 0 → ν (algebraMap ℂ F' c) = 0) (f : Fin 0 → F') : ResidueIndep ν f := by
  refine ⟨fun i => i.elim0, fun P hP => ?_⟩
  obtain ⟨c, rfl⟩ : ∃ c : ℂ, P = MvPolynomial.C c :=
    ⟨MvPolynomial.isEmptyAlgEquiv ℂ (Fin 0) P, by
      simpa using ((MvPolynomial.isEmptyAlgEquiv ℂ (Fin 0)).symm_apply_apply P).symm⟩
  have hc : c ≠ 0 := fun h0 => hP (by simp [h0])
  simpa using h c hc

/-- M146's (T) at the order `s + 1` gives shift at least `s` (for a map with `δ 0 = 0` on a
field). -/
theorem IsTransversal.hasShift {F' : Type} [Field F'] {ν : AddValuation F' (WithTop ℤ)}
    {δ : F' → F'} {s : ℤ} (h : IsTransversal ν δ s) (h0 : δ 0 = 0) : HasShift ν δ s := by
  intro f
  by_cases hf : f = 0
  · rw [hf, h0, AddValuation.map_zero]
    exact le_top
  by_cases hv : ν f = 0
  · rw [hv, zero_add]
    exact (h.2 f hv).le
  · exact (h.1 f hv ((AddValuation.ne_top_iff ν).mpr hf)).ge

/-- The valuation ring is `{ν ≥ 0}`. -/
theorem mem_valRing {F' : Type} [Field F'] (ν : AddValuation F' (WithTop ℤ)) (x : F') :
    x ∈ valRing ν ↔ 0 ≤ ν x := by
  rw [valRing, Valuation.mem_valuationSubring_iff]
  rfl

end Place

end QS.TStar
