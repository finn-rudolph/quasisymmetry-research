module

public import QS.Proofs.CurveNoPoleIWeights
public import QS.Proofs.CurveNoPoleIBalance
import QS.Lib.CertChart
import QS.Proofs.GermCellOrbit
import QS.Proofs.TStarPrimes
import QS.Proofs.Places
import Mathlib.Tactic

/-! Dilating a genuine chart solution scales x, ℓ and c-d alike. -/

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert TStar Grading HahnSeries LaurentSeries
noncomputable section

def rescale (a : ℂ) (k : Constants ℂ) : Constants ℂ :=
  ⟨a^(3:ℤ)*k.dl,a^(2:ℤ)*k.hF,a^(2:ℤ)*k.hFF,a^(2:ℤ)*k.hFFF,a^(2:ℤ)*k.hFFFF,
   k.omF,a^(-1:ℤ)*k.omG,k.lFF,a^(-1:ℤ)*k.lFG,a^(-2:ℤ)*k.lGG,
   k.mFFF,a^(-1:ℤ)*k.mFFG,a^(-2:ℤ)*k.mFGG,a^(-3:ℤ)*k.mGGG⟩

variable (ψ : ChartRing →ₐ[ℂ] Series) (a : ℂ)

def scaledCoord (i : Coord) : Series := C a ^ coordWeight i * ψ (coord i)

def evalScaled : Poly →ₐ[ℂ] Series := MvPolynomial.aeval
  (Sum.elim (scaledCoord ψ a) (fun j => (scaledCoord ψ a (position j))⁻¹))

private theorem eval_x (i : Coord) : evalScaled ψ a (x i) = scaledCoord ψ a i := by simp [evalScaled,x]
private theorem eval_xi (i : Fin 3) : evalScaled ψ a (xi i) = (scaledCoord ψ a (position i))⁻¹ := by
  simp [evalScaled,xi]

private theorem coord_unit (i : Fin 3) : ψ (coord (position i)) ≠ 0 :=
  ((IsUnit.of_mul_eq_one _ (coord_mul_inv i)).map ψ).ne_zero

def dilate (ha : a ≠ 0) : ChartRing →ₐ[ℂ] Series :=
  Ideal.Quotient.liftₐ relations (evalScaled ψ a) (fun _ hg => by
    suffices relations ≤ RingHom.ker (evalScaled ψ a).toRingHom from this hg
    apply Ideal.span_le.mpr
    rintro _ ⟨j,rfl⟩
    have H : scaledCoord ψ a (position j) ≠ 0 :=
      mul_ne_zero (zpow_ne_zero _ ((map_ne_zero _).mpr ha)) (coord_unit ψ j)
    change evalScaled ψ a (relation j) = 0
    rw [relation,map_sub,map_mul,eval_x,eval_xi,mul_inv_cancel₀ H,map_one,sub_self])

variable {a} (ha : a ≠ 0)

theorem dilate_coord (i) : dilate ψ a ha (coord i) = C a ^ coordWeight i * ψ (coord i) := eval_x ψ a i

private theorem dilate_inv (i : Fin 3) : dilate ψ a ha (proj (xi i)) =
    C a ^ (-coordWeight (position i)) * ψ (proj (xi i)) := by
  have hi : ψ (coord (position i)) * ψ (proj (xi i)) = 1 := by rw [← map_mul,coord_mul_inv,map_one]
  change evalScaled ψ a (xi i) = _
  rw [eval_xi,scaledCoord,mul_inv_rev,zpow_neg,eq_inv_of_mul_eq_one_left hi]
  rw [inv_inv,mul_comm]

private theorem letters (k : Constants ℂ) (i : Fin 24) :
    (dilate ψ a ha) (chartSymbols (rescale a k) i) = C a ^ dilationWeight i * ψ (chartSymbols k i) := by
  fin_cases i
  · exact dilate_coord ψ ha .t
  · exact dilate_coord ψ ha .c
  · exact dilate_coord ψ ha .d
  · exact dilate_coord ψ ha .a
  · exact dilate_coord ψ ha .u
  · exact dilate_coord ψ ha .v
  · exact dilate_coord ψ ha .eta
  · exact dilate_inv ψ ha 0
  · exact dilate_inv ψ ha 1
  · exact dilate_inv ψ ha 2
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing (a^(3:ℤ)*k.dl)) =
        C a ^ (3 : ℤ) * ψ (algebraMap ℂ ChartRing k.dl)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing (a^(2:ℤ)*k.hF)) =
        C a ^ (2 : ℤ) * ψ (algebraMap ℂ ChartRing k.hF)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing (a^(2:ℤ)*k.hFF)) =
        C a ^ (2 : ℤ) * ψ (algebraMap ℂ ChartRing k.hFF)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing (a^(2:ℤ)*k.hFFF)) =
        C a ^ (2 : ℤ) * ψ (algebraMap ℂ ChartRing k.hFFF)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing (a^(2:ℤ)*k.hFFFF)) =
        C a ^ (2 : ℤ) * ψ (algebraMap ℂ ChartRing k.hFFFF)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing k.omF) =
        C a ^ (0 : ℤ) * ψ (algebraMap ℂ ChartRing k.omF)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing (a^(-1:ℤ)*k.omG)) =
        C a ^ (-1 : ℤ) * ψ (algebraMap ℂ ChartRing k.omG)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing k.lFF) =
        C a ^ (0 : ℤ) * ψ (algebraMap ℂ ChartRing k.lFF)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing (a^(-1:ℤ)*k.lFG)) =
        C a ^ (-1 : ℤ) * ψ (algebraMap ℂ ChartRing k.lFG)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing (a^(-2:ℤ)*k.lGG)) =
        C a ^ (-2 : ℤ) * ψ (algebraMap ℂ ChartRing k.lGG)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing k.mFFF) =
        C a ^ (0 : ℤ) * ψ (algebraMap ℂ ChartRing k.mFFF)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing (a^(-1:ℤ)*k.mFFG)) =
        C a ^ (-1 : ℤ) * ψ (algebraMap ℂ ChartRing k.mFFG)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing (a^(-2:ℤ)*k.mFGG)) =
        C a ^ (-2 : ℤ) * ψ (algebraMap ℂ ChartRing k.mFGG)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]
  · change (dilate ψ a ha) (algebraMap ℂ ChartRing (a^(-3:ℤ)*k.mGGG)) =
        C a ^ (-3 : ℤ) * ψ (algebraMap ℂ ChartRing k.mGGG)
    rw [GermCell.constant_value,GermCell.constant_value]
    simp only [Algebra.algebraMap_self_apply,map_mul,map_zpow₀,zpow_zero,one_mul]

private theorem eval_table (f : ChartRing →ₐ[ℂ] Series) (k : Constants ℂ) (T : TermTable) :
    f (proj (specialize k T)) = T.eval (fun i => f (chartSymbols k i)) := by
  rw [proj_specialize,map_mul]
  change _ * f.toRingHom (T.numerator _) = _
  rw [numerator_map]
  congr 1
  exact DFunLike.congr_fun (Subsingleton.elim (f.toRingHom.comp (algebraMap ℚ ChartRing))
    (algebraMap ℚ Series)) T.scale

private theorem dilate_table (k : Constants ℂ) (T : TermTable) (d : ℤ) (h : weightCheck T d = true) :
    dilate ψ a ha (proj (specialize (rescale a k) T)) = C a ^ d * ψ (proj (specialize k T)) := by
  rw [eval_table,eval_table]
  simp_rw [letters ψ ha]
  exact table_dilate _ _ ((map_ne_zero _).mpr ha) _ _ h

theorem dilate_x (k : Constants ℂ) :
    dilate ψ a ha (xMean (rescale a k)) = C a * ψ (xMean k) := by
  simp only [xMean,map_add,map_mul,dilate_coord,GermCell.constant_value,rescale,coordWeight,
    Algebra.algebraMap_self_apply,map_div₀,map_zpow₀,map_mul,map_ofNat,zpow_one]
  have hn := (map_ne_zero (C : ℂ →+* Series)).mpr ha
  simp only [zpow_neg,zpow_ofNat]
  field_simp

theorem dilate_ell (k : Constants ℂ) :
    dilate ψ a ha (ell (rescale a k)) = C a * ψ (ell k) := by
  simp only [ell,map_neg,map_mul,D,chartDerivation_coord,field,curv,dilate_inv]
  rw [dilate_table ψ ha k _ _ (field_weights .t)]
  change -(C a ^ (-1 : ℤ) * _ * (C a ^ (2 : ℤ)* _)) = _
  have hn := (map_ne_zero (C : ℂ →+* Series)).mpr ha
  simp only [zpow_neg,zpow_ofNat,pow_one]
  field_simp

theorem dilate_spin : dilate ψ a ha (coord .c - coord .d) = C a*ψ (coord .c - coord .d) := by
  simp only [map_sub,dilate_coord,coordWeight,zpow_one,mul_sub]

theorem dilate_germ {k : Constants ℂ} {V : Series} (hg : IsGerm k ψ V) :
    IsGerm (rescale a k) (dilate ψ a ha) (C a * V) := by
  let k' := rescale a k
  let φ := dilate ψ a ha
  let U : Series := C a*V
  let d := laurentDerivation ℂ
  have const (c : ℂ) : d (C c) = 0 := by
    simpa only [HahnSeries.algebraMap_apply',PowerSeries.algebraMap_apply,ofPowerSeries_C,
      Algebra.algebraMap_self_apply] using d.map_algebraMap c
  have hf (i : Coord) : U * d (scaledCoord ψ a i) = evalScaled ψ a (field k' i) := by
    have he := dilate_table ψ ha k (fieldTable i) _ (field_weights i)
    change U * d (C a ^ coordWeight i * ψ (coord i)) = φ (proj (field k' i))
    rw [show φ (proj (field k' i)) = _ from he,zpow_add₀ ((map_ne_zero _).mpr ha),zpow_one]
    rw [d.leibniz,← map_zpow₀,const,smul_zero,add_zero,smul_eq_mul]
    rw [show proj (specialize k (fieldTable i)) = D k (coord i) by rw [D,chartDerivation_coord]; rfl,hg.2.1]
    change (C a*V)*(_*derivative ℂ (ψ (coord i))) = _ * (V*derivative ℂ (ψ (coord i)))
    ring
  let E := evalScaled ψ a
  let δ := polyDerivation (field k')
  have gen (j : Coord ⊕ Fin 3) : E (δ (MvPolynomial.X j)) = U*d (E (MvPolynomial.X j)) := by
    cases j with
    | inl i =>
      change E ((polyDerivation (field k')) (MvPolynomial.X _)) = U*d (evalScaled ψ a (x i))
      rw [eval_x,hf,polyDerivation,MvPolynomial.mkDerivation_X]
      rfl
    | inr i =>
      change evalScaled ψ a ((polyDerivation (field k')) (MvPolynomial.X _)) = U*d (evalScaled ψ a (xi i))
      rw [polyDerivation,MvPolynomial.mkDerivation_X,Sum.elim_inr,map_mul,map_neg,map_pow,eval_xi,
        d.leibniz_inv,smul_eq_mul,← hf]
      ring
  have hd (f : ChartRing) : φ (D k' f) = U * d (φ f) := by
    obtain ⟨P,rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations f
    change φ (D k' (proj P)) = _
    rw [D,chartDerivation_proj]
    change E (δ P) = U*d (E P)
    induction P using MvPolynomial.induction_on with
    | C c =>
      rw [← MvPolynomial.algebraMap_eq,δ.map_algebraMap,map_zero,E.commutes,d.map_algebraMap,mul_zero]
    | add p q hp hq => rw [map_add,map_add,hp,hq,map_add,map_add,mul_add]
    | mul_X p j hp =>
      rw [δ.leibniz,smul_eq_mul,smul_eq_mul,map_add,map_mul,map_mul,hp,gen,map_mul,d.leibniz]
      simp only [smul_eq_mul]
      ring
  have stable : IsDStable k' (RingHom.ker φ.toRingHom) := by
    intro f hf
    change φ (D k' f) = 0
    rw [hd,show φ f = 0 from hf,map_zero,mul_zero]
  have kill : J k' ≤ RingHom.ker φ.toRingHom := (J_le_iff_rows stable).2 (by
    intro i
    change φ (proj (specialize k' (rowTable i))) = 0
    rw [show φ (proj (specialize k' (rowTable i))) = _ from dilate_table ψ ha k _ _ (row_weights i),
      show ψ (proj (specialize k (rowTable i))) = 0 from hg.1 _ (Ideal.subset_span ⟨(0,i),rfl⟩),mul_zero])
  refine ⟨fun f hf => kill hf,hd,mul_ne_zero ((map_ne_zero _).mpr ha) hg.2.2.1,?_⟩
  rw [dilate_coord,← map_zpow₀,orderTop_mul,C_apply,orderTop_single (zpow_ne_zero _ ha),WithTop.coe_zero,
    zero_add]
  exact hg.2.2.2

end
end QS.CurveNoPoleIProof
