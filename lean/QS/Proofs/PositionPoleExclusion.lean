module

public import QS.Proofs.PositionPoleReduction
public import QS.Lib.SmallestValuationCutoff
import Mathlib.Tactic

/-! The residual conic and the first surviving normal vector on the bounded chart. -/

public section
namespace QS.TStar.PositionPole

@[expose] def normal {A : Type*} [CommRing A] (x : ℕ → A) : Fin 5 → A :=
  ![x 1,x 3,(x 2)^2-8*((x 0)^2-1),x 4,x 5]

theorem map_normal {A B : Type*} [CommRing A] [CommRing B] (q : A →+* B) (x : ℕ → A) (i : Fin 5) :
    q (normal x i) = normal (q ∘ x) i := by
  fin_cases i <;> simp [normal,map_ofNat]

/-- The two Macaulay obstructions over the rational function field in r.
The matrices, binomial witness and specialization argument are in
`swarm/X130/position_pole.md`, under Residue equations. -/
theorem transcendental_conic {F : Type} [Field F] [CharZero F] (D : Derivation ℚ F F)
    (r l m e : F) (sys : ResidueSystem D r l m e) (hr : Transcendental ℚ r) :
    l=0 ∧ e=0 ∧ m^2=8*(r^2-1) := sorry

/-- The determinant of the normal system on the conic. The derivative row
choices and two exact determinants are in `swarm/X130/position_pole.md`. -/
theorem conic_normal_zero {A F : Type} [CommRing A] [Algebra ℚ A] [Field F] [CharZero F]
    (q : A →+* F) (hu : ∀ a, q a ≠ 0 → IsUnit a)
    (D : Derivation ℚ A A) (x : ℕ → A) (dyn : Dynamics D x)
    (hsq : ∀ i j, normal x i*normal x j=0)
    (hconic : ∀ i, q (normal x i)=0)
    (hr : Transcendental ℚ (q (x 0)) ∨
      q (x 2)= -4*q (x 0) ∧ (q (x 0))^2= -1)
    (hunit : 1-(q (x 0))^2 ≠ 0) : ∀ i, normal x i=0 := sorry

theorem bounded_exclusion {F : Type} [Field F] [CharZero F] [Algebra ℂ F]
    {φ : ChartRing →ₐ[ℂ] F} {δ : Derivation ℂ F F}
    {ν : AddValuation F (WithTop ℤ)} {k : Constants ℂ}
    (hν : IsPlace ν) (hdl : k.dl ≠ 0) (hi : ∀ z, δ (φ z) = φ (D k z))
    (hr : ∀ j : Fin 3, φ (row k j.castSucc)=0) (P : BoundedChart k φ δ ν) : False := by
  let O := valRing ν
  let K := ResField ν
  letI := ((placeConstants hν).comp (algebraMap ℚ ℂ)).toAlgebra
  letI : CharZero K := charZero_resField hν
  let ρ := resMap ν
  let x := normalParameters P (RingHom.id O)
  have nx {A : Type} [CommRing A] [Algebra ℚ A] (q : O →+* A) :
      q ∘ x = normalParameters P q :=
    funext fun _ => ChartCalc.Expr.map_ringValue q _ _
  let E := (P.scale:F) • δ
  obtain ⟨d,_,hd,_⟩ := cutoff_derivation hν E P.regular 0
  let π : O →ₐ[ℚ] K := { __ := ρ, commutes' := RingHom.map_rat_algebraMap ρ }
  have sur : Function.Surjective π := IsLocalRing.residue_surjective
  have hk (a : O) (ha : π a = 0) : π (d a) = 0 := by
    apply (resMap_eq_zero_iff _).mpr
    rw [hd]
    exact ((resMap_eq_zero_iff _).mp ha).trans_le (P.regular _)
  let dK := Derivation.liftOfSurjective sur hk
  have dres (z : O) : dK (ρ z)=ρ (d z) := Derivation.liftOfSurjective_apply sur hk _
  have zeroP : ρ P.scale = 0 := (resMap_eq_zero_iff _).mpr P.positive
  have dyn := quotient_dynamics P hν hi hr ρ (by simp [zeroP]) dK d hd dres
  rw [←nx] at dyn
  let y := ρ ∘ x
  have a0 : y 4 = 0 := by
    change ρ (P.scale*P.letters 3) = 0
    rw [map_mul,zeroP,zero_mul]
  have b0 : y 5 = 0 := by
    change ρ (P.scale*(P.letters 0*P.letters 10)) = 0
    rw [map_mul,zeroP,zero_mul]
  have pos : y 0 = ρ (P.letters 1)-ρ (P.letters 2) := by
    change ρ (P.letters 1-P.letters 2) = _
    rw [map_sub]
  have s1 : ρ (P.letters 1)+ρ (P.letters 2)=1 := by rw [←map_add,position_sum,map_one]
  have unit : 1-(y 0)^2 ≠ 0 := by
    rw [pos,show 1-(ρ (P.letters 1)-ρ (P.letters 2))^2 =
      4 * ρ (P.letters 1)*ρ (P.letters 2) by linear_combination -(ρ (P.letters 1)+ρ (P.letters 2)+1)*s1]
    exact mul_ne_zero (mul_ne_zero (by norm_num) (((units P 1).map ρ).ne_zero)) (((units P 2).map ρ).ne_zero)
  have res := residue_of_dynamics dK y dyn unit a0 b0
  have conic : y 1=0 ∧ y 3=0 ∧ (y 2)^2=8*((y 0)^2-1) ∧
      (Transcendental ℚ (y 0) ∨ y 2= -4*y 0 ∧ (y 0)^2= -1) := by
    by_cases alg : IsAlgebraic ℚ (y 0)
    · obtain ⟨l,e,m,r⟩ := stationary_conic _ _ _ _ _ res alg
      exact ⟨l,e,by rw [m]; linear_combination 8*r,Or.inr ⟨m,r⟩⟩
    · obtain ⟨l,e,m⟩ := transcendental_conic _ _ _ _ _ res alg
      exact ⟨l,e,m,Or.inl alg⟩
  have zn (i : Fin 5) : ρ (normal x i) = 0 := by
    rw [map_normal]
    change normal y i=0
    fin_cases i <;> first
      | exact conic.1 | exact conic.2.1 | exact sub_eq_zero.mpr conic.2.2.1 | exact a0 | exact b0
  have bunit : ν ((normal x 4 : O) : F) = ν (P.scale:F) := by
    have ht : ν (P.letters 0:F)=0 := (resMap_ne_zero_iff _).mp (((units P 0).map ρ).ne_zero)
    have hb : (P.letters 10:F)=algebraMap ℂ F k.dl := by
      rw [P.value]
      change (P.scale:F)^(0:ℤ)*φ (algebraMap ℂ ChartRing k.dl)=_
      rw [zpow_zero,one_mul,φ.commutes]
    change ν ((P.scale:F)*((P.letters 0:F)*(P.letters 10:F))) = _
    rw [ν.map_mul,ν.map_mul,ht,hb,hν.trivial_on_const _ hdl,add_zero,add_zero]
  obtain ⟨n,hn,qp,sq,i,ne⟩ := exists_first_cutoff (normal x) P.scale P.nonzero
    (fun j => (resMap_eq_zero_iff _).mp (zn j)) 4 bunit
  let q := Ideal.Quotient.mk (cutoffIdeal ν n)
  obtain ⟨d',dn,hd',he⟩ := cutoff_derivation hν E P.regular n
  have sys := quotient_dynamics P hν hi hr q qp dn d' hd' he
  rw [←nx] at sys
  let θ := cutoffResidue (ν := ν) hn.le
  have trans (j : Fin 5) : θ (normal (q ∘ x) j) = 0 := by
    rw [←map_normal]
    exact zn j
  apply ne
  rw [map_normal]
  exact conic_normal_zero θ (fun a ha => (cutoff_isUnit_iff hn.le a).mpr ha) dn _ sys
    (fun j k => by rw [←map_normal,←map_normal]; exact sq j k) trans conic.2.2.2 unit i

end QS.TStar.PositionPole
