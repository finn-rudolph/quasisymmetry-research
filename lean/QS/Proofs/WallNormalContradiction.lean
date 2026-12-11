module

public import QS.Proofs.WallNormalIntegral
public import QS.Proofs.WallNormalPlace
import Mathlib.RingTheory.Algebraic.Integral
import Mathlib.Tactic.LinearCombination

/-! A unit conormal minor forces each of the four generators into the square
of its own ideal. Nakayama then kills the nonzero reciprocal spin. -/
namespace QS.TStar.WallNormal
open IntegerPolynomialIdentity PolarFace

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

private theorem maximal_generators (p : RegularChartPoint k δ ν) (hx : 0 ≤ ν p.x)
    (hb : 0 ≤ ν p.spinAmplitude) (hz : ν p.z < 0)
    (hB : resMap ν (p.polarJet hx hb).b=4)
    (hL : 3*resMap ν (p.polarJet hx hb).l=4*resMap ν (p.polarJet hx hb).x)
    (hP : 2*resMap ν (p.polarJet hx hb).p=resMap ν (p.polarJet hx hb).l) :
    ∀ i, (integral p hx hb hz).generators i ∈ IsLocalRing.maximalIdeal (valRing ν) := by
  let : CharZero (ResField ν) := charZero_resField p.place
  let j := p.polarJet hx hb
  let v := integral p hx hb hz
  have he : resMap ν j.x = 3*resMap ν v.X := by
    calc
      _ = resMap ν (3*v.X) := congrArg (resMap ν) (three_mul_third (placeConstants p.place) j.x).symm
      _ = _ := by rw [map_mul,map_ofNat]
  intro i
  apply (IsLocalRing.residue_eq_zero_iff _).mp
  fin_cases i
  · change resMap ν (j.b-4)=0; rw [map_sub,map_ofNat,hB,sub_self]
  · change resMap ν (j.l-4*v.X)=0; rw [map_sub,map_mul,map_ofNat]
    change 3*resMap ν j.l=4*resMap ν j.x at hL; rw [he] at hL
    linear_combination hL/3
  · change resMap ν (j.p-2*v.X)=0; rw [map_sub,map_mul,map_ofNat]
    change 3*resMap ν j.l=4*resMap ν j.x at hL; rw [he] at hL
    change 2*resMap ν j.p=resMap ν j.l at hP
    linear_combination hL/6 + hP/2
  · exact (resMap_eq_zero_iff _).mpr (p.inv_spin_pos hz)

private theorem scalar_unit (p : RegularChartPoint k δ ν) (hx : ResidueIndep ν ![p.x])
    (hb : 0 ≤ ν p.spinAmplitude) (hz : ν p.z < 0) :
    let v := integral p hx.singleton_val.ge hb hz
    IsUnit (scalar.eval ![v.X,v.H]) := by
  let := ((resMap ν).comp (placeConstants p.place)).toAlgebra
  let j := p.polarJet hx.singleton_val.ge hb
  let v := integral p hx.singleton_val.ge hb hz
  let c := placeConstants p.place
  have he : resMap ν j.x = 3*resMap ν v.X := by
    calc
      _ = resMap ν (3*v.X) := congrArg (resMap ν) (three_mul_third c j.x).symm
      _ = _ := by rw [map_mul,map_ofNat]
  have ht : Transcendental ℂ (resMap ν v.X) := by
    intro h
    apply hx.transcendental_residue p.place j.x
    rw [he]
    exact (show IsAlgebraic ℂ (3:ResField ν) from isAlgebraic_natCast 3).mul h
  have hh : resMap ν v.H = algebraMap ℂ (ResField ν) ((1/3)*k.hF) := by
    change resMap ν (c (1/3)*c k.hF) = resMap ν (c ((1/3)*k.hF))
    rw [c.map_mul]
  apply (IsLocalRing.residue_ne_zero_iff_isUnit _).mp
  change resMap ν (scalar.eval ![v.X,v.H]) ≠ 0
  rw [Expr.map_eval]
  convert scalar_ne _ ((1/3)*k.hF) ht using 2
  congr 1; funext i; fin_cases i
  · rfl
  · exact hh

private theorem forcing_unit (p : RegularChartPoint k δ ν) (hx : 0 ≤ ν p.x)
    (hb : 0 ≤ ν p.spinAmplitude) (hz : ν p.z < 0) (hd : k.dl ≠ 0) :
    IsUnit (integral p hx hb hz).A := by
  let c := placeConstants p.place
  change IsUnit (c (1/3) * c (-(k.dl/2)))
  rw [←c.map_mul]
  apply IsUnit.map _ (isUnit_iff_ne_zero.mpr _)
  exact mul_ne_zero (by norm_num) (neg_ne_zero.mpr (div_ne_zero hd (by norm_num)))

/-- The exceptional profile produces a contradiction already in the first-order
neighborhood of the wall. -/
public theorem wall_normal_rows (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hb : 0 ≤ ν p.spinAmplitude) (hz : ν p.z < 0)
    (hB : resMap ν (p.polarJet hx.singleton_val.ge hb).b=4)
    (hL : 3*resMap ν (p.polarJet hx.singleton_val.ge hb).l=4*resMap ν (p.polarJet hx.singleton_val.ge hb).x)
    (hP : 2*resMap ν (p.polarJet hx.singleton_val.ge hb).p=resMap ν (p.polarJet hx.singleton_val.ge hb).l)
    (profile : WallProfile k) : False := by
  let v := integral p hx.singleton_val.ge hb hz
  let I := Ideal.span (Set.range v.generators)
  let q := Ideal.Quotient.mk (I^2)
  let J := I.cotangentIdeal
  obtain ⟨D,hD⟩ := quotient_derivation p.place p.regular (I^2)
  let w := v.map q
  let y := fun i => q (integralLetters p hx.singleton_val.ge hb hz i)
  let a := w.env D y
  have stable (u) (hu : u ∈ J) : D u ∈ J := by
    obtain ⟨b,hb,rfl⟩ := hu
    change D (q b) ∈ J
    rw [hD]
    exact Ideal.mk_mem_cotangentIdeal.mpr (deriv_mem p.place p.regular I b hb)
  have mem (i : Fin 4) : w.generators i ∈ J := by
    have h : q (v.generators i) ∈ J := Ideal.mk_mem_cotangentIdeal.mpr (Ideal.subset_span ⟨i,rfl⟩)
    fin_cases i <;> exact h
  have hs (i j) := cotangent_mul_zero I (mem i) (mem j)
  have m := ((integral_motion p hx.singleton_val.ge hb hz).map q D hD).reduce hs
  have an (i : ℕ) (hi : i ∈ normals) : a i ∈ J := by
    simp only [normals,List.mem_cons,List.not_mem_nil,or_false] at hi
    rcases hi with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
    exacts [mem 0,mem 1,mem 2,stable _ (mem 1),stable _ (mem 2),
      stable _ (stable _ (mem 1)),stable _ (stable _ (mem 2)),mem 3]
  have sq (i) (hi : i ∈ normals) (j) (hj : j ∈ normals) : a i*a j = 0 :=
    cotangent_mul_zero I (an i hi) (an j hj)
  have hr := base_zero p hx.singleton_val.ge hb hz q a sq
    (integral_letters p hx.singleton_val.ge hb hz profile q D hD m)
  have hunit : IsUnit (scalar.eval (fun i => a i.val)) := by
    have h := (scalar_unit p hx hb hz).map q
    change IsUnit (q (scalar.eval ![v.X,v.H])) at h
    rw [Expr.map_eval] at h
    convert h using 2
    congr 1; funext i; fin_cases i <;> rfl
  have zeros := columns_zero D a sq (m.speed y) hr hunit
  have wA : IsUnit w.A := (forcing_unit p hx.singleton_val.ge hb hz hd).map q
  have ws : w.s=0 := wA.mul_right_inj.mp (by simpa only [mul_zero] using (show w.A*w.s=0 from zeros 7))
  have allzero := generators_zero v.generators (maximal_generators p hx.singleton_val.ge hb hz hB hL hP)
    (show ∀ i, q (v.generators i)=0 by intro i; fin_cases i; exacts [zeros 0,zeros 1,zeros 2,ws])
  have s0 : p.z⁻¹=0 := congrArg (fun t : valRing ν => (t:F)) (allzero 3)
  have hz' := inv_eq_zero.mp s0
  simp [hz'] at hz

end QS.TStar.WallNormal
