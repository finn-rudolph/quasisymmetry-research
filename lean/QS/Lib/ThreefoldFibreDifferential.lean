module

public import QS.Lib.ThreefoldFibreSpecialization
import QS.Lib.EtaleDerivation
import Mathlib.RingTheory.Etale.Field
import Mathlib.FieldTheory.Perfect
import Mathlib.Algebra.Polynomial.Div
import Mathlib.RingTheory.Derivation.Basic
import Mathlib.Tactic.Ring

/-! Characteristic-zero invariance of the boundary of a curve. For a
derivation preserving (h), a nonzero polynomial P(y) divisible by h
forces the kernel of specialization at h=0 to be invariant. -/

public section
namespace QS.ThreefoldFibreProof
open Polynomial
open scoped nonZeroDivisors

variable {B K S L : Type} [Field B] [CommRing K] [CommRing S] [IsDomain S]
  [Algebra K S] [Algebra B S] [Field L] [CharZero L]

private theorem principal_stable (D : Derivation K S S) {h z : S} (hh : h ∣ D h) (hz : h ∣ z) :
    h ∣ D z := by
  obtain ⟨l,hl⟩ := hh
  obtain ⟨q,rfl⟩ := hz
  rw [D.leibniz,smul_eq_mul,smul_eq_mul,hl]
  exact ⟨D q+q*l,by ring⟩

private theorem remove_power (D : Derivation K S S) (f : S →+* L) {h y : S}
    (hh : h ∣ D h) (h0 : f h = 0) (hy : f y = 0) (hDy : f (D y) ≠ 0) :
    ∀ (n : ℕ) (z : S), h ∣ y^n*z → f z = 0 := by
  intro n
  induction n with
  | zero =>
    intro z hz
    rw [pow_zero,one_mul] at hz
    obtain ⟨v,rfl⟩ := hz
    rw [map_mul,h0,zero_mul]
  | succ n ih =>
    intro z hz
    have H : h ∣ y^n*(y*D z+(n+1)*D y*z) := by
      convert principal_stable D hh hz using 1
      rw [D.leibniz,smul_eq_mul,smul_eq_mul,D.leibniz_pow,smul_eq_mul,nsmul_eq_mul,
        Nat.succ_sub_one,Nat.cast_succ,pow_succ]
      ring
    have e := ih _ H
    rw [map_add,map_mul,hy,zero_mul,zero_add,map_mul,map_mul,map_add,map_one,map_natCast] at e
    exact (mul_eq_zero.mp e).resolve_left (mul_ne_zero (by exact_mod_cast Nat.succ_ne_zero n) hDy)

/-- A nonzero stable principal ideal on a one-variable domain forces
each point of its zero locus to be invariant. The derivation on the
coefficient field B need not vanish. -/
theorem boundary_kernel_stable (D : Derivation K S S) (f : S →+* L)
    (hd : Algebra.trdeg B S ≤ 1) {h : S} (hne : h ≠ 0) (h0 : f h = 0)
    (hh : h ∣ D h) {y : S} (hy : f y = 0) : f (D y) = 0 := by
  by_contra hDy
  have hyn : y ≠ 0 := fun hz => hDy (by rw [hz,map_zero,map_zero])
  let b := f.comp (algebraMap B S)
  have ht : Transcendental B y := by
    intro ha
    obtain ⟨r,hr,z,hz⟩ := ha.exists_ne_zero_dvd (mem_nonZeroDivisors_of_ne_zero hyn)
    exact (map_ne_zero b).mpr hr (by change f (algebraMap B S r) = 0; rw [hz,map_mul,hy,zero_mul])
  obtain ⟨r,hr,v,hv⟩ := (algebraic_over_adjoin hd ht h).exists_ne_zero_dvd (mem_nonZeroDivisors_of_ne_zero hne)
  obtain ⟨p,hp⟩ : ∃ p : B[X], aeval y p = (r : S) :=
    by
    exact Algebra.adjoin_mem_exists_aeval B y r.property
  have hp0 : p ≠ 0 := fun e => hr (Subtype.ext (by change (r : S) = 0; simpa only [e,map_zero] using hp.symm))
  obtain ⟨q,he,hq⟩ := exists_eq_pow_rootMultiplicity_mul_and_not_dvd p hp0 0
  simp only [C_0,sub_zero,X_dvd_iff] at he hq
  have hdvd : h ∣ y^(rootMultiplicity 0 p)*aeval y q := by
    rw [← aeval_X_pow (R := B) y,← map_mul,← he,hp]
    exact ⟨v,hv⟩
  have e := remove_power D f hh h0 hy hDy _ _ hdvd
  have hf : f (aeval y q) = b (q.coeff 0) := by
    change f (eval₂ (algebraMap B S) y q) = _
    rw [hom_eval₂,hy,eval₂_at_zero]
  exact (map_ne_zero b).mpr hq (hf.symm.trans e)

/-- The image of the chart ring is a subfield of the algebraic residue
extension. Descent through its kernel, then separable extension, gives the
vector field on the entire residue field. -/
theorem extend_boundary_derivation {C B A L : Type} [Field C] [Field B] [CommRing A] [IsDomain A]
    [Field L] [Algebra C B] [Algebra B A] [Algebra C A] [IsScalarTower C B A]
    [Algebra B L] [Algebra C L] [IsScalarTower C B L] [CharZero B] [CharZero L]
    [Algebra.IsAlgebraic B L] (D : Derivation C A A) (f : A →ₐ[B] L)
    (hd : Algebra.trdeg B A ≤ 1) {h : A} (hne : h ≠ 0) (h0 : f h = 0) (hh : h ∣ D h) :
    ∃ d : Derivation C L L, ∀ a, d (f a) = f (D a) := by
  let M := f.range.toIntermediateField' f.range.isField_of_algebraic
  let g : A →ₐ[C] M := (f.restrictScalars C).codRestrict (M.restrictScalars C).toSubalgebra
    (fun a => ⟨a,rfl⟩)
  have hs : Function.Surjective g := fun y => by
    obtain ⟨a,ha⟩ := y.property
    exact ⟨a,Subtype.ext ha⟩
  have hk (a : A) (e : g a = 0) : g (D a) = 0 := Subtype.ext
    (boundary_kernel_stable D f.toRingHom hd hne h0 hh (congrArg Subtype.val e))
  let δ := Derivation.liftOfSurjective hs hk
  letI : CharZero M := Algebra.charZero_of_charZero B _
  letI : Algebra.IsAlgebraic M L := Algebra.IsAlgebraic.tower_top (K := B) M
  letI : Algebra.FormallyEtale M L := Algebra.FormallyEtale.of_isSeparable M L
  letI : IsScalarTower C M L := IsScalarTower.of_algebraMap_eq (fun _ => rfl)
  obtain ⟨d,hd',_⟩ := ((Algebra.linearMap M L).compDer δ).existsUnique_extend_of_formallyEtale
  exact ⟨d,fun a => (hd' (g a)).trans (congrArg Subtype.val (Derivation.liftOfSurjective_apply hs hk a))⟩

end QS.ThreefoldFibreProof
