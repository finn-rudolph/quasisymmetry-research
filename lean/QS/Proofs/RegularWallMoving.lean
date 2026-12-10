module

public import QS.Statements.RegularWallMoving
import QS.Proofs.ConstantWallAmplitude
import QS.Proofs.ExceptionalWallProfile
import QS.Proofs.ExceptionalWallSlope
import QS.Proofs.EightRowsAreFour
import QS.Proofs.RegularWallMinor
import QS.Lib.ValuationLinearSystem
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Tactic.LinearCombination

namespace QS
namespace TStar.RegularChartPoint

open Matrix Polynomial PolarFace

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

private noncomputable abbrev B (p : RegularChartPoint k δ ν) := p.t*p.z^2

/-- The two resultant eliminations over ℚ(B), including the denominators cleared
in the Bézout step. On the F factor use q''' and its two derivatives. On the
complement use EG and its two derivatives after solving G for h/x². -/
private theorem moving_amplitude_eliminants (p : RegularChartPoint k δ ν) (hd : k.dl*k.hF ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hB : ν (B p) = 0)
    (hB1 : ν (B p - 1) = 0) (hB4 : ν (B p - 4) = 0)
    (hB' : ν (δ (B p)) = 0) :
    ∃ q : Polynomial ℂ, q ≠ 0 ∧ 0 < ν (aeval (B p) q) := sorry

private theorem wall_amplitudes (p : RegularChartPoint k δ ν) (hd : k.dl*k.hF ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hB : ν (B p) = 0) :
    (ν (B p-4) = 0 → 0 < ν (δ (B p)) → False) →
    0 < ν (B p-1) ∨ 0 < ν (B p-4) := by
  intro hfixed
  by_contra! H
  have h1 := H.1.antisymm (ν.map_le_sub hB.ge (by simp))
  have h4 := H.2.antisymm (ν.map_le_sub hB.ge ((mem_valRing _ _).mp (ofNat_mem _ 4)))
  rcases (p.regular.1 _ hB.ge).eq_or_lt with hD | hD
  · obtain ⟨q,hq,hval⟩ := moving_amplitude_eliminants p hd hx hB h1 h4 hD.symm
    by_cases hind : ResidueIndep ν ![B p]
    · exact (hind.val_aeval q hq).not_gt hval
    obtain ⟨c,hc⟩ := exists_const_residue_of_not_indep p.place hB.ge hind
    have hv := p.regular.2 _ hc
    simp only [map_sub,Derivation.map_algebraMap,sub_zero,← hD] at hv
    exact hv.false
  · exact hfixed h4 hD

private noncomputable abbrev integralX (p : RegularChartPoint k δ ν) (hx : ResidueIndep ν ![p.x]) :
    valRing ν := ⟨p.x,(mem_valRing _ _).mpr hx.singleton_val.ge⟩
private noncomputable abbrev residueL (p : RegularChartPoint k δ ν) :=
  resMap ν (⟨p.l,(mem_valRing _ _).mpr p.l_bounded⟩ : valRing ν)

private theorem unit_amplitude_false (p : RegularChartPoint k δ ν) (hx : ResidueIndep ν ![p.x])
    (he : let X := resMap ν (integralX p hx)
          let L := residueL p
          let h := resMap ν (placeConstants p.place k.hF)
          L^2-2*L*X+2*X^2-2*h = 0 ∧
            4*L^3-18*L^2*X+28*L*X^2-4*h*L-17*X^3+9*h*X = 0) : False := by
  let := ((resMap ν).comp (placeConstants p.place)).toAlgebra
  let X := resMap ν (integralX p hx)
  let L := residueL p
  let H := algebraMap ℂ (ResField ν) k.hF
  obtain ⟨hA,hC⟩ := he
  change L^2-2*L*X+2*X^2-2*H = 0 at hA
  change 4*L^3-18*L^2*X+28*L*X^2-4*H*L-17*X^3+9*H*X = 0 at hC
  let q : Polynomial ℂ := C 9*Polynomial.X^6 - C (42*k.hF)*Polynomial.X^4 +
    C (65*k.hF^2)*Polynomial.X^2 - C (32*k.hF^3)
  apply hx.transcendental_residue p.place (integralX p hx)
  refine ⟨q,fun he => ?_,?_⟩
  · have h := congrArg (fun f : Polynomial ℂ => f.coeff 6) he
    simp only [q,coeff_sub,coeff_add,coeff_C,coeff_C_mul,coeff_X_pow,coeff_zero] at h
    norm_num at h
  · simp only [q,map_sub,map_add,map_mul,map_pow,aeval_X,aeval_C,map_ofNat]
    change 9*X^6 - 42*H*X^4 + 65*H^2*X^2 - 32*H^3 = 0
    linear_combination 2*(8*H*L^2-6*L*X^3-14*H*L*X+15*X^4-15*H*X^2+8*H^2)*hA -
      (4*H*L-3*X^3+3*H*X)*hC

private noncomputable abbrev wallSpeed (p : RegularChartPoint k δ ν) (a : ℂ) :=
  algebraMap ℂ F a * (p.l - 4*p.x/3)
private noncomputable abbrev wallSpin (p : RegularChartPoint k δ ν) := (B p-4)/4
private noncomputable abbrev forcing (p : RegularChartPoint k δ ν) (a : ℂ) :=
  2*p.beta*(algebraMap ℂ F a)^2 / p.z

private noncomputable def wallColumns (p : RegularChartPoint k δ ν) (a : ℂ) : Fin 9 → F :=
  let D := algebraMap ℂ F a • δ
  let n := wallSpeed p a
  let v := wallSpin p
  let T := forcing p a
  ![n,D n,D (D n),v,D v,D (D v),D (D (D v)),T,algebraMap ℂ F k.mFFF*T]

private noncomputable abbrev wallCut (p : RegularChartPoint k δ ν) (a : ℂ) :=
  min (ν (wallSpeed p a)) (min (ν (wallSpin p)) (ν (forcing p a)))

/-- The nine conormal equations at the +2 square root. One may use 1/z in the
original field: Z-2 = (B-4)/4 and T = 2/z modulo products of two normals.
Here a² h = 1 and aD is the normalized derivation. -/
private theorem wall_normal_rows (p : RegularChartPoint k δ ν) (hd : k.dl*k.hF ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hB : 0 < ν (B p-4)) (hL : 0 < ν (3*p.l-4*p.x))
    (hprof : WallProfile k) (hrows : ∀ i, p.point (row8 k i) = 0)
    (a : ℂ) (ha : a^2*k.hF = 1) :
    ∀ i, wallCut p a < ν ((WallMinor.matrix (algebraMap ℂ F a*p.x) *ᵥ wallColumns p a) i) := sorry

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
  have hrows (i : Fin 8) := p.vanishes _ ((EightRowsAreFour.proof k).2 i)
  have face (r : Row) : value j r = 0 :=
    p.residue_face_zero hpole hx.singleton_val.ge hB.ge r (.inr (.inr (.inr ⟨hB,hrows⟩)))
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
  rcases wall_amplitudes p hd hx hB fixed with he | he
  · exact unit_amplitude_false p hx (PolarFace.unit_amplitude_faces m (by simpa only [Nat.cast_one] using resB 1 (by simpa only [Nat.cast_one] using he))
      (face .w11) (face .w30) (face .w31))
  have hLr := PolarFace.four_amplitude_slope k j m rfl (right_ne_zero_of_mul hd) ht (by simpa only [Nat.cast_ofNat] using resB 4 (by simpa only [Nat.cast_ofNat] using he))
    (face .w11) (face .c3) (dc k.omF) (dc k.omG) (dc k.hFF)
  have hL : 0 < ν (3*p.l-4*p.x) := (resMap_eq_zero_iff (3*a.l-4*a.x)).mp
    (by rw [map_sub,map_mul,map_mul,map_ofNat,map_ofNat,sub_eq_zero]; exact hLr)
  have hk := PolarFace.four_amplitude_profile k j m rfl (right_ne_zero_of_mul hd) ht (by simpa only [Nat.cast_ofNat] using resB 4 (by simpa only [Nat.cast_ofNat] using he)) hLr
    (face .c3) (face .h30) (face .h40)
  obtain ⟨s,hs⟩ := IsAlgClosed.exists_pow_nat_eq k.hF (by decide : 0 < 2)
  have hs' : s ≠ 0 := by
    rintro rfl
    exact (right_ne_zero_of_mul hd) (by simpa using hs.symm)
  let a := s⁻¹
  have ha : a^2*k.hF = 1 := by rw [←hs]; simp [a,hs']
  let A := WallMinor.matrix (placeConstants p.place a * integralX p hx)
  have hmap : (valRing ν).subtype.mapMatrix A = WallMinor.matrix (algebraMap ℂ F a*p.x) :=
    WallMinor.map_matrix _ _
  have hdet : ν (A.det : F) = 0 := by
    rw [show (A.det : F) = _ from (valRing ν).subtype.map_det A,hmap]
    exact WallMinor.determinant_unit hx a (inv_ne_zero hs')
  have hz : p.z ≠ 0 := by intro H; simp [B,H] at hB
  have hforce : forcing p a ≠ 0 := by
    let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
    exact div_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (p.beta_ne (left_ne_zero_of_mul hd)))
      (pow_ne_zero _ ((map_ne_zero (algebraMap ℂ F)).mpr (inv_ne_zero hs')))) hz
  have hμ : wallCut p a ≠ ⊤ := (lt_of_le_of_lt
    ((min_le_right ..).trans (min_le_right ..)) (lt_top_iff_ne_top.mpr (ν.ne_top_iff.mpr hforce))).ne
  have h := wall_normal_rows p hd hx he hL hk hrows a ha
  rw [←hmap] at h
  have H := (valuation_mulVec_gt_iff A _ hdet hμ).mp h
  exact (lt_min (H 0) (lt_min (H 3) (H 7))).false

end TStar.RegularChartPoint

open TStar

public theorem RegularWallMoving.proof : RegularWallMoving := by
  intro k hd I hI hJ _ _ F _ _ _ _ _ δ hi ν hp val ht hr hx hw
  let p := RegularChartPoint.ofPrime I hJ hi hp hr ht
  exact RegularChartPoint.wall_false p hd hx hw

end QS
