module

public import QS.Proofs.AlgSignedLimitCore
public import QS.Proofs.ZeroJoinHighFraction
public import QS.Lib.ParticularAlgConstants
public import QS.Proofs.AlgFastBranchTransfer
import Mathlib.Tactic.Ring

/-! Specialize along the differential core of the given centre. The
centre itself need not be invariant. The fraction field retains the
velocity, and equations at the generic point hold at the original
centre as well. This works over any residue field. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg ParticularAlg.EndPoint ParticularAlg.Fast.Branch

noncomputable section

variable {A : Subalgebra ℂ Germ} {V : ValuationSubring Germ}
  {D : Derivation ℂ Germ Germ} {F : Type} [Field F] [Algebra ℂ F]

structure Projection (A : Subalgebra ℂ Germ) (V : ValuationSubring Germ)
    (D : Derivation ℂ Germ Germ) (F : Type) [Field F] [Algebra ℂ F] where
  φ : A.toSubring →+* F
  δ : Derivation ℤ F F
  constants : ∀ c : ℂ, φ ⟨algebraMap ℂ Germ c,A.algebraMap_mem c⟩ = algebraMap ℂ F c
  deriv : ∀ a b : A.toSubring, D a.val = b.val → δ (φ a) = φ b
  small : ∀ a, φ a = 0 → V.valuation a.val < 1

theorem Projection.kill (p : Projection A V D F) (z : F) (hz : IsAlgebraic ℂ z) :
    p.δ z = 0 := by
  obtain ⟨c,rfl⟩ := Fast.complex_of_algebraic hz
  rw [← p.constants,← map_zero p.φ]
  exact p.deriv _ _ (D.map_algebraMap _)

theorem project {a b : Germ} (hs : Stable A D) (hb : ∀ z ∈ A, V.valuation z ≤ 1)
    (ma : a ∈ A) (mb : b ∈ A)
    (ha : V.valuation a < 1) (hb' : V.valuation b < 1)
    (da : ∃ t ∈ A, D a = a*t)
    (db : ∃ t ∈ A, ∃ u ∈ A, D b = b*t+a*u) :
    ∃ (F : Type) (_ : Field F) (_ : Algebra ℂ F)
      (p : Projection A V D F), p.φ ⟨a,ma⟩ = 0 ∧ p.φ ⟨b,mb⟩ = 0 := by
  obtain ⟨R,_,_,_,q,_,⟨_,h₁⟩,⟨_,h₂⟩⟩ :=
    ConicEnd.project hs hb ma mb ha hb' da db
  suffices ∀ (L : Type) [Field L] [Algebra R L] [IsFractionRing R L],
      ∃ (i : Algebra ℂ L) (p : Projection A V D L), p.φ ⟨a,ma⟩ = 0 ∧ p.φ ⟨b,mb⟩ = 0 from
    ⟨FractionRing R,inferInstance,this (FractionRing R)⟩
  intro L _ _ _
  let := ((algebraMap R L).comp (algebraMap ℂ R)).toAlgebra
  let j := algebraMap R L
  have hj : Function.Injective j := IsFractionRing.injective R L
  obtain ⟨T,ht,hT⟩ := Meridian.High.fraction_diff (K := L) q.δ.toLinearMap.toAddMonoidHom
    (fun x y => by
      change q.δ (x*y) = q.δ x*y+x*q.δ y
      rw [q.δ.leibniz,smul_eq_mul,smul_eq_mul]
      ring)
  let δ : Derivation ℤ L L := Derivation.mk' T.toIntLinearMap fun x y => by
    change T (x*y) = x*T y+y*T x
    rw [ht]
    ring
  let φ : A.toSubring →+* L := j.comp q.proj.toRingHom
  have hz (u : A.toSubring) : φ u = j (q.proj u) := rfl
  have hc (c : ℂ) : φ ⟨algebraMap ℂ Germ c,A.algebraMap_mem c⟩ = algebraMap ℂ L c := by
    change j (q.proj (algebraMap ℂ A c)) = _
    rw [q.proj.commutes]
    rfl
  have hd (x y : A.toSubring) (he : D x.val = y.val) : δ (φ x) = φ y := by
    change T (algebraMap R L (q.proj x)) = algebraMap R L (q.proj y)
    rw [hT]
    change j (q.δ (q.proj x)) = j (q.proj y)
    rw [q.comm]
    exact congrArg j (congrArg q.proj (Subtype.ext he))
  have hk (x : A.toSubring) (he : φ x = 0) : V.valuation x.val < 1 :=
    q.small x ((map_eq_zero_iff j hj).mp he)
  refine ⟨inferInstance,⟨φ,δ,hc,hd,hk⟩,?_,?_⟩
  · exact (hz _).trans ((congrArg j h₁).trans (map_zero j))
  exact (hz _).trans ((congrArg j h₂).trans (map_zero j))

end

end QS.Conic20
