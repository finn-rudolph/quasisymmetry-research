module

public import QS.Statements.RegularWallMoving
import QS.Proofs.MovingWallF
import QS.Proofs.MovingWallG
import QS.Proofs.ConstantWallAmplitude
import QS.Proofs.ExceptionalWallProfile
import QS.Proofs.ExceptionalWallSlope
import QS.Proofs.WallNormalContradiction
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Tactic.LinearCombination

namespace QS
namespace TStar.RegularChartPoint

open Matrix Polynomial PolarFace

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

private noncomputable abbrev B (p : RegularChartPoint k δ ν) := p.t*p.z^2

private theorem transcendental_int {K : Type} [Field K] [Algebra ℂ K] {x : K}
    (h : Transcendental ℂ x) : Transcendental ℤ x := by
  let tower : IsScalarTower ℤ ℂ K := IsScalarTower.of_algebraMap_eq' (Subsingleton.elim _ _)
  intro hZ
  exact h (@IsAlgebraic.extendScalars ℤ ℂ K _ _ _ _ _ _ tower (Int.cast_injective (α := ℂ)) x hZ)

/-- On the open determinant chart, the two projected common-root certificates
force a polynomial relation in the amplitude. -/
private theorem moving_amplitude_eliminants (p : RegularChartPoint k δ ν)
    (hx : ResidueIndep ν ![p.x]) (hB : ν (B p) = 0)
    (hB' : ν (δ (B p)) = 0) :
    ∃ q : Polynomial ℂ, q ≠ 0 ∧ 0 < ν (aeval (B p) q) := by
  by_cases hind : ResidueIndep ν ![B p]
  · exfalso
    have hpole : ν p.z < 0 := by
      by_contra! hz
      rw [B,ν.map_mul,ν.map_pow] at hB
      exact (p.positive.trans_le (le_add_of_nonneg_right (nsmul_nonneg hz 2))).ne' hB
    let := ((resMap ν).comp (placeConstants p.place)).toAlgebra
    let : CharZero (ResField ν) := charZero_resField p.place
    let a := p.polarJet hx.singleton_val.ge hB.ge
    let j := a.map (resMap ν)
    obtain ⟨d,dx,dl,ddl,dp,ddp,db,dc⟩ := p.polar_residue_motion hx.singleton_val.ge hB.ge hpole
    let m : WallMotion j := ⟨d,dx,dl,ddl,dp,ddp,db,dc k.hF⟩
    have ht := hx.transcendental_residue p.place a.x
    have hbC : Transcendental ℂ j.b := hind.transcendental_residue p.place a.b
    have hb := transcendental_int hbC
    have face (r : Row) : value j r = 0 := p.residue_face_zero hpole hx.singleton_val.ge hB.ge r
    let z := MovingWall.chart j
    let E := j.x⁻¹ • d
    have M := MovingWall.chart_motion j m ht.ne_zero
    have R := MovingWall.chart_faces j ht.ne_zero (face .w11) (face .w30) (face .w31) (face .c3)
    have oc := MovingWall.open_chart E z _ _ _ _ _ hb M R
    rcases oc.factors with hf | hg
    · have hdb : E (z 0) ≠ 0 := by
        have hn := (resMap_ne_zero_iff (derivValRing δ p.regular a.b)).mpr hB'
        rw [show derivValRing δ p.regular a.b = _ from
          p.polar_amplitude_deriv hx.singleton_val.ge hB.ge hpole] at hn
        simp only [map_mul,map_sub,map_ofNat] at hn
        exact mul_ne_zero (inv_ne_zero ht.ne_zero) (m.db ▸ hn)
      have hy : z 3-1 ≠ 0 := by
        intro he
        have h : j.k.hF = j.x^2 := by
          have hr : j.k.hF/j.x^2 = 1 := sub_eq_zero.mp he
          exact (div_eq_one_iff_eq (pow_ne_zero _ ht.ne_zero)).mp hr
        apply ht.pow (by decide : 0 < 2)
        change IsAlgebraic ℂ (j.x^2)
        rw [←h]; exact isAlgebraic_algebraMap _
      apply MovingWall.F.impossible E z _ oc hb hf hdb hy j.k.omF (2*j.k.hF*j.k.omG)
        j.k.hFF j.x⁻¹
      · change j.x⁻¹*d _ = 0; rw [show d j.k.omF = 0 from dc k.omF,mul_zero]
      · change j.x⁻¹*d _ = 0
        simp only [d.leibniz,show d (2 : ResField ν) = 0 from d.map_natCast 2,
          show d j.k.hF = 0 from dc k.hF,show d j.k.omG = 0 from dc k.omG,smul_eq_mul,mul_zero,add_zero]
      · change j.x⁻¹*d _ = 0; rw [show d j.k.hFF = 0 from dc k.hFF,mul_zero]
      · change j.x⁻¹*d j.x⁻¹ = -j.x⁻¹*(j.k.hF/j.x^2-1)
        rw [d.leibniz_inv,smul_eq_mul,show d j.x = _ from m.dx]
        field_simp [show j.x ≠ 0 from ht.ne_zero]
      · simp only [MovingWall.profileValue,div_eq_mul_inv,inv_pow]
    · exact MovingWall.G.impossible E z _ oc hb hg
  obtain ⟨c,hc⟩ := exists_const_residue_of_not_indep p.place hB.ge hind
  refine ⟨Polynomial.X-Polynomial.C c,sub_ne_zero.mpr (Polynomial.X_ne_C c),?_⟩
  simpa only [map_sub,aeval_X,aeval_C] using hc

/-- The amplitude has zero residue derivative at a regular moving centre. -/
private theorem amplitude_derivative_positive (p : RegularChartPoint k δ ν)
    (hx : ResidueIndep ν ![p.x]) (hB : ν (B p) = 0) : 0 < ν (δ (B p)) := by
  rcases (p.regular.1 _ hB.ge).eq_or_lt with hD | hD
  · exfalso
    obtain ⟨q,hq,hval⟩ := moving_amplitude_eliminants p hx hB hD.symm
    by_cases hind : ResidueIndep ν ![B p]
    · exact (hind.val_aeval q hq).not_gt hval
    obtain ⟨c,hc⟩ := exists_const_residue_of_not_indep p.place hB.ge hind
    have hv := p.regular.2 _ hc
    simp only [map_sub,Derivation.map_algebraMap,sub_zero,← hD] at hv
    exact hv.false
  · exact hD

private theorem wall_false (p : RegularChartPoint k δ ν) (hd : k.dl*k.hF ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hwall : ν p.t + 2 • ν p.z = 0) : False := by
  have hB : ν (B p) = 0 := by rwa [B,ν.map_mul,ν.map_pow]
  have hpole : ν p.z < 0 := by
    by_contra! hn
    exact (p.positive.trans_le (le_add_of_nonneg_right (nsmul_nonneg hn 2))).ne' hwall
  let := ((resMap ν).comp (placeConstants p.place)).toAlgebra
  let : CharZero (ResField ν) := charZero_resField p.place
  let a := p.polarJet hx.singleton_val.ge hB.ge
  let j := a.map (resMap ν)
  obtain ⟨d,dx,dl,ddl,dp,ddp,db,dc⟩ := p.polar_residue_motion hx.singleton_val.ge hB.ge hpole
  let m : WallMotion j := ⟨d,dx,dl,ddl,dp,ddp,db,dc k.hF⟩
  have resB (c : ℕ) (hc : 0 < ν (B p-c)) : j.b = (c : ResField ν) := by
    have he := (resMap_eq_zero_iff (a.b-(c : valRing ν))).mpr hc
    rw [map_sub,map_natCast,sub_eq_zero] at he
    exact he
  have face (r : Row) : value j r = 0 :=
    p.residue_face_zero hpole hx.singleton_val.ge hB.ge r
  have ht := hx.transcendental_residue p.place a.x
  have fixed (h4 : ν (B p-4) = 0) (hDb : 0 < ν (δ (B p))) : False := by
    have hb : j.b ≠ 0 := (resMap_ne_zero_iff _).mpr hB
    have hne := (resMap_ne_zero_iff (a.b-4)).mpr h4
    rw [map_sub,map_ofNat,sub_ne_zero] at hne
    have hDb' := (resMap_eq_zero_iff (derivValRing δ p.regular a.b)).mpr hDb
    rw [show derivValRing δ p.regular a.b = a.b*(2*a.p-a.l) from
      p.polar_amplitude_deriv hx.singleton_val.ge hB.ge hpole] at hDb'
    simp only [map_mul,map_sub,map_ofNat] at hDb'
    have hdx : d j.x ≠ 0 := by
      intro he
      have h := sub_eq_zero.mp (m.dx.symm.trans he)
      apply ht.pow (by decide : 0 < 2)
      change IsAlgebraic ℂ (j.x^2)
      rw [←show algebraMap ℂ (ResField ν) k.hF = _ from h]
      exact isAlgebraic_algebraMap _
    exact constant_amplitude_false j m
      ((_root_.map_ne_zero ((resMap ν).comp (placeConstants p.place))).mpr (right_ne_zero_of_mul hd))
      ht.ne_zero hdx hb hne (m.db.trans hDb') (face .w11) (face .w30)
  have he : 0 < ν (B p-4) := by
    have hn := ν.map_le_sub hB.ge ((mem_valRing _ _).mp (ofNat_mem _ 4))
    exact hn.lt_of_ne (fun eq => fixed eq.symm (amplitude_derivative_positive p hx hB))
  have h4 : j.b = 4 := by
    simpa only [Nat.cast_ofNat] using resB 4 (by simpa only [Nat.cast_ofNat] using he)
  have hLr := PolarFace.four_amplitude_slope k j m rfl (right_ne_zero_of_mul hd) ht h4
    (face .w11) (face .c3) (dc k.omF) (dc k.omG) (dc k.hFF)
  have hk := PolarFace.four_amplitude_profile k j m rfl (right_ne_zero_of_mul hd) ht h4 hLr
    (face .c3) (face .h30) (face .h40)
  have hp := (m.half_jets (h4 ▸ (by norm_num)) (h4 ▸ m.d.map_natCast 4)).1
  apply WallNormal.wall_normal_rows p (left_ne_zero_of_mul hd) hx hB.ge hpole h4 hLr _ hk
  change 2*j.p=j.l
  linear_combination 2*hp

end TStar.RegularChartPoint

open TStar

public theorem RegularWallMoving.proof : RegularWallMoving := by
  intro k hd I hI hJ _ _ F _ _ _ _ _ δ hi ν hp val ht hr hx hw
  let p := RegularChartPoint.ofPrime I hJ hi hp hr ht
  exact RegularChartPoint.wall_false p hd hx hw

end QS
