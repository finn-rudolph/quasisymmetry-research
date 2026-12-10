module

public import QS.Defs.Places
import QS.Lib.ResidueIndependence
import QS.Lib.DerivationParameters

namespace QS.TStar

variable {F : Type} [Field F] [Algebra ℂ F] {ν : AddValuation F (WithTop ℤ)}
variable {δ : Derivation ℂ F F} {z : F} {s : ℤ}

omit [Algebra ℂ F] in
private theorem uniformizer_pow (hz : ν z = 1) (m : ℤ) : ν (z ^ m) = (m : WithTop ℤ) := by
  have hn (n : ℕ) : ν (z ^ n) = ((n : ℤ) : WithTop ℤ) := by
    rw [ν.map_pow, hz]
    change n • ((1 : ℤ) : WithTop ℤ) = _
    rw [← WithTop.coe_nsmul]
    simp
  cases m with
  | ofNat n => simpa only [Int.ofNat_eq_natCast, zpow_natCast] using hn n
  | negSucc n => rw [zpow_negSucc, ν.map_inv, hn]; rfl

/-- The residue derivation on a bounded element detects equality in its shift bound. -/
public theorem graded_residue_eq_zero_iff {d : Derivation ℤ (ResField ν) (ResField ν)} {φ : ResField ν}
    (h : IsGraded ν δ s z d φ) (hs : HasShift ν δ s) (hz : ν z = 1) (a : valRing ν) :
    d (resMap ν a) = 0 ↔ (s : WithTop ℤ) < ν (δ (a : F)) := by
  have hbound : (s : WithTop ℤ) ≤ ν (δ (a : F)) :=
    (le_add_of_nonneg_left ((mem_valRing ν _).mp a.property)).trans (hs a)
  have hv : ν (z ^ (-s) * δ a) = ((-s : ℤ) : WithTop ℤ) + ν (δ a) := by
    rw [ν.map_mul, uniformizer_pow hz]
  have h0 : 0 ≤ ν (z ^ (-s) * δ a) := by
    rw [hv]
    calc
      0 = ((-s : ℤ) : WithTop ℤ) + s := by rw [← WithTop.coe_add]; simp
      _ ≤ _ := add_le_add le_rfl hbound
  let b : valRing ν := ⟨_, (mem_valRing ν _).mpr h0⟩
  rw [h.1 a b rfl, residue_zero_iff_pos]
  change 0 < ν (z ^ (-s) * δ a) ↔ _
  rw [hv]
  generalize ν (δ (a : F)) = w
  cases w using WithTop.recTopCoe with
  | top => simp
  | coe n => rw [← WithTop.coe_add, WithTop.coe_pos, WithTop.coe_lt_coe]; omega

/-- In residue dimension one a nonzero graded derivation moves every transcendental residue,
provided it kills the constants. -/
public theorem graded_moves_residue_parameter
    (hc : ∀ c : ℂ, c ≠ 0 → ν (algebraMap ℂ F c) = 0)
    (hno : ¬ ∃ f : Fin 2 → F, ResidueIndep ν f)
    {d : Derivation ℤ (ResField ν) (ResField ν)} {φ : ResField ν}
    (h : IsGraded ν δ s z d φ) (hs : HasShift ν δ s) (hz : ν z = 1)
    (x a : valRing ν) (hx : ResidueIndep ν ![(x : F)]) (ha : d (resMap ν a) ≠ 0) :
    d (resMap ν x) ≠ 0 := by
  intro hX
  let cO := valuationRingConstants ν hc
  let α := (resMap ν).comp cO
  let := α.toAlgebra
  have kill (c : ℂ) : d (algebraMap ℂ (ResField ν) c) = 0 := by
    change d (resMap ν (cO c)) = 0
    apply (graded_residue_eq_zero_iff h hs hz _).mpr
    change (s : WithTop ℤ) < ν (δ (algebraMap ℂ F c))
    simp
  let g : Fin 1 → valRing ν := fun _ => x
  have hxi : AlgebraicIndependent ℂ (fun i => resMap ν (g i)) :=
    (residueIndep_iff_residues hc rfl g).mp (by simpa [g, Matrix.vec_single_eq_const] using hx)
  have htr := transcendental_of_derivation_ne_zero d kill (fun i => resMap ν (g i)) (fun _ => hX) ha
  let family : Fin 2 → valRing ν := fun i => (finSuccEquiv 1 i).elim a g
  apply hno
  refine ⟨fun i => (family i : F), (residueIndep_iff_residues hc rfl family).mpr ?_⟩
  convert ((hxi.option_iff_transcendental _).mpr htr).comp (finSuccEquiv 1) (finSuccEquiv 1).injective using 1
  funext i
  change resMap ν ((finSuccEquiv 1 i).elim a g) = (finSuccEquiv 1 i).elim _ _
  cases finSuccEquiv 1 i <;> rfl

end QS.TStar
