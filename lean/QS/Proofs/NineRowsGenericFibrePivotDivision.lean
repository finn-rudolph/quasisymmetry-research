module

public import QS.Proofs.NineRowsGenericFibreQuadraticRows
public import QS.Proofs.NineRowsGenericFibreEdgeBridge
public import QS.Proofs.NineRowsGenericFibrePivotDet
import Mathlib.Tactic.Ring

/-! Divide the genuine row remainders by the nonzero h before reducing
modulo a power of r; cancellation in that quotient would be invalid. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar.Grading
noncomputable section

def pivotIdeal {A : Type} [CommRing A] (h r : A) (n : ℕ) := Ideal.span ({h*r^(n+1)} : Set A)

theorem cancel_pivotIdeal {A : Type} [CommRing A] [IsDomain A] (h r a : A) (n : ℕ) (hh : h≠0) :
    h*a ∈ pivotIdeal h r n ↔ faceQuot r n a=0 := by
  change _ ∈ Ideal.span {_} ↔ Ideal.Quotient.mk (faceIdeal r n) a=0
  rw [Ideal.Quotient.eq_zero_iff_mem,Ideal.mem_span_singleton,faceIdeal,Ideal.mem_span_singleton]
  constructor
  · rintro ⟨s,hs⟩; exact ⟨s,mul_left_cancel₀ hh (by simpa only [mul_assoc] using hs)⟩
  · rintro ⟨s,rfl⟩; exact ⟨s,(mul_assoc ..).symm⟩

theorem pivotIdeal_le {A : Type} [CommRing A] (h r : A) (n : ℕ) : pivotIdeal h r n ≤ faceIdeal r n := by
  rw [pivotIdeal,Ideal.span_le,Set.singleton_subset_iff]
  exact Ideal.mul_mem_left _ _ (Ideal.mem_span_singleton_self _)

def neededResidual (c : CollisionCase) (j : Fin 4) : Prop := c≠.k135 ∨ j.val<2

theorem actual_divided_root {A : Type} [CommRing A] [IsDomain A] [Algebra ℚ A]
    (h r z : A) (n : ℕ) (y : ℕ → A) (p : QuadPivot A)
    (D : Fin 9 → A × A) (c : CollisionCase) (X : ℕ → A ⧸ faceIdeal r n)
    (hh : h≠0) (hr : ∀ i, familyRow i y z h=0)
    (he : ∀ i, quadRow p y z h i=(h*(D i).1,h*(D i).2))
    (hJ : IsUnit (PivotTrace.jacobian (fun j => traceRow p y z h (pivotRowId j))).det)
    (hs : faceQuot r n p.s0=(c.pivot 4).qeval X ∧ faceQuot r n p.s1=(c.pivot 5).qeval X)
    (hp : ∀ j, faceQuot r n (D (pivotRowId j)).1=0 ∧ faceQuot r n (D (pivotRowId j)).2=0)
    (hD : ∀ j, neededResidual c j → ∃ a : A ⧸ faceIdeal r n, IsUnit a ∧
      faceQuot r n (D (dividingRowId j)).1=a*(c.residual j).1.qeval X ∧
      faceQuot r n (D (dividingRowId j)).2=a*(c.residual j).2.qeval X) :
    hasResidualRoot X c (faceQuot r n (y 4)) := by
  let π := faceQuot r n
  let I := pivotIdeal h r n
  have hline (i : Fin 9) : (traceRow p y z h i).remainder (y 4)=h*((D i).1+(D i).2*y 4) := by
    have H := (quadRow_trace p y z h i).trans (he i)
    obtain ⟨hr,hi⟩ := Prod.mk.inj H
    rw [PivotTrace.remainder,hr,hi]
    ring
  have hsmall (j : Fin 3) : (traceRow p y z h (pivotRowId j)).remainder (y 4) ∈ I := by
    rw [hline,cancel_pivotIdeal h r _ n hh,map_add,map_mul,(hp j).1,(hp j).2,zero_mul,add_zero]
  obtain ⟨hq,hl⟩ := pivotRow_transfer p y z h I hr hsmall hJ
  have hq' : π (y 4*y 4-p.s0-p.s1*y 4)=0 := Ideal.Quotient.eq_zero_iff_mem.mpr (pivotIdeal_le h r n hq)
  simp only [map_sub,map_mul] at hq'
  constructor
  · rw [← hs.1,← hs.2]
    linear_combination hq'
  intro j
  by_cases hj : neededResidual c j
  · obtain ⟨a,ha,hA,hB⟩ := hD j hj
    have hv := hl (dividingRowId j)
    rw [hline,cancel_pivotIdeal h r _ n hh,map_add,map_mul,hA,hB,mul_assoc,← mul_add] at hv
    exact ha.mul_right_eq_zero.mp hv
  · have hc : c=.k135 := Classical.byContradiction (fun hn => hj (Or.inl hn))
    subst c
    fin_cases j <;> first | exact (hj (Or.inr (by decide))).elim | simp [CollisionCase.residual,Cert.Place.Poly.qeval,eval_nil]

def dividedQuad {A : Type} [CommRing A] [Algebra ℚ A] {h : A} (p : QuadPivot (HSplit A h)) (y : ℕ → A) (z : A)
    (i : Fin 9) : A × A :=
  let C := algebraMap A (HSplit A h)
  let v := quadRow p (C ∘ y) (C z) ⟨0,1⟩ i
  (v.1.im,v.2.im)

theorem dividedQuad_exact {A : Type} [CommRing A] [Algebra ℚ A] {h : A} (p : QuadPivot (HSplit A h)) (y : ℕ → A) (z : A)
    (i : Fin 9) (h0 : quadRow (p.map (splitBase h).toRingHom) y z 0 i = (0,0)) :
    let D := dividedQuad p y z i
    quadRow (p.map (splitEnd h).toRingHom) y z h i=(h*D.1,h*D.2) := by
  let S := HSplit A h
  let H : S := ⟨0,1⟩
  let C := algebraMap A S
  let row := quadRow p (C ∘ y) (C z) H i
  have hH : splitEnd h H=h := by simp [splitEnd_apply,H]
  have hc (f : S →ₐ[A] A) : f.toRingHom ∘ C ∘ y=y := funext (fun j => f.commutes (y j))
  have hB := quadRow_map (splitBase h).toRingHom p (C ∘ y) (C z) H i
  rw [hc,show (splitBase h).toRingHom (C z)=z from (splitBase h).commutes z,
    show (splitBase h).toRingHom H=0 from splitBase_apply h H,h0] at hB
  have hE := quadRow_map (splitEnd h).toRingHom p (C ∘ y) (C z) H i
  rw [hc,show (splitEnd h).toRingHom (C z)=z from (splitEnd h).commutes z,
    show (splitEnd h).toRingHom H=h from hH] at hE
  change (splitBase h row.1,splitBase h row.2)=(0,0) at hB
  rw [splitBase_apply,splitBase_apply] at hB
  rw [← hE]
  change (splitEnd h row.1,splitEnd h row.2)=(h*row.1.im,h*row.2.im)
  rw [splitEnd_apply,splitEnd_apply,(Prod.mk.inj hB).1,(Prod.mk.inj hB).2]
  simp [mul_comm]

end
end QS.NineRowsGenericFibreProof
