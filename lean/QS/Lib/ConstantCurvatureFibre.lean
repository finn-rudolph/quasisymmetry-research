module

public import QS.Lib.ConstantCurvatureSystem
public import QS.Lib.IndependentSpecialization
import QS.Lib.ConstantCurvatureFaces
import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.RingTheory.AlgebraicIndependent.Basic

namespace QS.TStar.FixedCurvature

@[expose] public noncomputable def point {F : Type} [Field F] (C : ℂ →+* F) (k : Constants ℂ)
    (τ : ℂ) (c d u v e : F) : Fin 24 → F :=
  symbols (C τ) c d (c+d-C (k.dl*τ/2)) u v e (C τ⁻¹) c⁻¹ d⁻¹ C k

private theorem map_point {F L : Type} [Field F] [Field L] (f : F →+* L)
    (C : ℂ →+* F) (k : Constants ℂ) (τ : ℂ) (c d u v e : F) :
    f ∘ point C k τ c d u v e = point (f.comp C) k τ (f c) (f d) (f u) (f v) (f e) := by
  funext i
  fin_cases i <;> simp [Function.comp_apply,point,symbols]

private theorem empty_independent_closed {F : Type} [Field F] [Algebra ℚ F] [Algebra ℂ F] [IsAlgClosed F]
    (k : Constants ℂ) (τ : ℂ) (hτ : τ ≠ 0) (c d u v e : F) (hx : c+d ≠ 0)
    (eqs : Equations (algebraMap ℚ F) 1 1 (point (algebraMap ℂ F) k τ c d u v e))
    (hi : AlgebraicIndependent ℂ ![c/(c+d), (c+d)⁻¹]) : False := by
  let x := c+d
  let h := x⁻¹
  have hh : h ≠ 0 := inv_ne_zero hx
  obtain ⟨V,C,Z,hC,hZ,hres⟩ := independent_valuation_specialization hi ![(2 : ℂ),0]
  let H := Z 1
  let P := Z 0
  let Q := 1-P
  let r := IsLocalRing.residue V
  have hH : (H : F) = h := hZ 1
  have hP : (P : F) = c*h := (hZ 0).trans (div_eq_mul_inv ..)
  have hQ : (Q : F) = d*h := by
    change 1-(P : F) = d*h
    rw [hP]
    dsimp [h,x]
    field_simp
    <;> ring
  have rH : r H = 0 := (hres 1).trans (by simp)
  have rP : r P = 2 := (hres 0).trans (by change r (C 2) = 2; rw [map_ofNat,map_ofNat])
  have rQ : r Q = -1 := by rw [show r Q = 1 - r P by simp [Q],rP]; ring
  let _ : CharZero (IsLocalRing.ResidueField V) := charZero_of_injective_ringHom
    (r.comp C).injective
  obtain ⟨Pi,hPi⟩ := isUnit_iff_exists_inv.mp ((IsLocalRing.residue_ne_zero_iff_isUnit P).mp
    (rP.trans_ne (by norm_num)))
  obtain ⟨Qi,hQi⟩ := isUnit_iff_exists_inv.mp ((IsLocalRing.residue_ne_zero_iff_isUnit Q).mp
    (rQ.trans_ne (by norm_num)))
  have pInv : (Pi : F) = (c*h)⁻¹ := eq_inv_of_mul_eq_one_right
    (by rw [← hP]; exact congrArg Subtype.val hPi)
  have qInv : (Qi : F) = (d*h)⁻¹ := eq_inv_of_mul_eq_one_right
    (by rw [← hQ]; exact congrArg Subtype.val hQi)
  obtain ⟨w,hw⟩ := IsAlgClosed.exists_pow_nat_eq e (by decide : 0 < 2)
  obtain ⟨G,S,hg,hS,j,hj⟩ := normalize_valuation_coordinates V
    (![1,h*u,h*v,h*w] : Fin 4 → F) 0 rfl
  let Y := symbols (C τ) P Q (1-H*C (k.dl*τ/2)) (S 1) (S 2) (S 3 ^ 2)
    (C τ⁻¹) Pi Qi C k
  have aeq : (1-H*C (k.dl*τ/2) : V).val =
      (c+d-algebraMap ℂ F (k.dl*τ/2)) * h := by
    change 1 - (H : F)*(C _ : F) = _
    rw [hC,hH,sub_mul,mul_inv_cancel₀ hx]
    ring
  have hy (i : Fin 24) :
      (Y i : F) = point (algebraMap ℂ F) k τ c d u v e i * h ^ horizontal i * (G : F) ^ velocity i := by
    fin_cases i
    all_goals first | exact aeq |
      simp only [point,Y,symbols,Matrix.cons_val_zero,Matrix.cons_val_succ,
        Matrix.head_cons, Nat.succ_eq_add_one] <;>
        norm_num [horizontal,velocity, hC,hP,hQ,aeq,hS,pInv,qInv,← hw,mul_pow,
          mul_comm,mul_left_comm,mul_assoc]
    all_goals rw [hH,mul_sub,inv_mul_cancel₀ hx]
  let Cq := C.comp (algebraMap ℚ ℂ)
  have ev := rescale_equations eqs hh hg hy
  have valEq : Equations Cq H G Y := by
    apply Equations.of_map V.subtype Subtype.val_injective
    rw [Subsingleton.elim (V.subtype.comp Cq) (algebraMap ℚ F)]
    change Equations _ (H : F) (G : F) (fun i => (Y i : F))
    rwa [hH]
  have red := valEq.map r
  rw [rH, Subsingleton.elim (r.comp Cq) (algebraMap ℚ (IsLocalRing.ResidueField V))] at red
  apply empty_double_position _ _ red rP rQ
  · change r (1-H*C _) = 1
    simp [rH]
  · change r Pi = 1/2
    have he := congrArg r hPi
    rw [map_mul,rP,map_one] at he
    linear_combination he / 2
  · change r Qi = -1
    have he := congrArg r hQi
    rw [map_mul,rQ,map_one] at he
    linear_combination -he
  · exact (map_ne_zero (r.comp C)).mpr hτ
  · have first : S 0 = G := Subtype.ext ((hS 0).trans (one_mul _))
    have ne : r (S j) ≠ 0 := by rw [hj,map_one]; exact one_ne_zero
    fin_cases j
    · exact .inl (first ▸ ne)
    · exact .inr (.inl ne)
    · exact .inr (.inr (.inl ne))
    · exact .inr (.inr (.inr (by change r (S 3 ^ 2) ≠ 0; rw [map_pow]; exact pow_ne_zero _ ne)))

/-- A constant-curvature solution cannot have algebraically independent position parameters. -/
public theorem dependent_positions {F : Type} [Field F] [Algebra ℚ F] [Algebra ℂ F]
    (k : Constants ℂ) (τ : ℂ) (hτ : τ ≠ 0) (c d u v e : F) (hx : c+d ≠ 0)
    (eqs : Equations (algebraMap ℚ F) 1 1 (point (algebraMap ℂ F) k τ c d u v e)) :
    ¬ AlgebraicIndependent ℂ ![c/(c+d), (c+d)⁻¹] := by
  intro hi
  let L := AlgebraicClosure F
  let f := IsScalarTower.toAlgHom ℂ F L
  have he := eqs.map f.toRingHom
  let _ : CharZero L := charZero_of_injective_ringHom (algebraMap ℂ L).injective
  rw [map_one, map_point, Subsingleton.elim (f.toRingHom.comp (algebraMap ℚ F)) (algebraMap ℚ L),
    show f.toRingHom.comp (algebraMap ℂ F) = algebraMap ℂ L from RingHom.ext f.commutes] at he
  have hL := hi.map' (f := f) f.injective
  apply empty_independent_closed k τ hτ (f c) (f d) (f u) (f v) (f e)
    (by rw [← map_add]; exact (map_ne_zero _).mpr hx) he
  convert hL using 1
  funext i
  fin_cases i <;> simp [Function.comp_def]

end QS.TStar.FixedCurvature
