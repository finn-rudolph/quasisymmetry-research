module

public import QS.Statements.QZeroJets
import QS.Proofs.QZeroOscillator
import QS.Proofs.QZeroPencil
import Mathlib.Analysis.Calculus.Deriv.Star
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace QS

open TStar Set
open scoped ComplexConjugate

public theorem QZeroJets.proof : QZeroJets := by
  intro K g a b k _ _ ode imag rows s hs t ht
  obtain ⟨A,B,d,bA,nd,hF,basis⟩ := QZeroOscillator.basis hs ode imag
  let z := fun r => conj (K r)/K r
  have kn (r) (hr : r ∈ Ioo a b) : K r ≠ 0 := by
    intro h
    exact imag r hr (by simp [h])
  have kb (r) (hr : r ∈ Ioo a b) : z r * K r = conj (K r) := div_mul_cancel₀ _ (kn r hr)
  have slope (r) (hr : r ∈ Ioo a b) : K r*(A+B*z r) = g r := by
    rw [(basis r hr).2, ← kb r hr]
    ring
  have bslope (r) (hr : r ∈ Ioo a b) : K r*(conj B-A*z r) = conj (g r) := by
    rw [(basis r hr).2, map_add,map_mul,map_mul,bA, RingHomCompTriple.comp_apply,RingHom.id_apply, ← kb r hr]
    ring
  have bzero : B = 0 := by
    by_contra hB
    have infinite := QZeroOscillator.phase_infinite hs (fun r hr => (ode r hr).1) kn
      (fun r hr => (basis r hr).1) nd
    let v := QZeroPencil.values A B (conj B) d (complexConstants k)
    have roots (r) (hr : r ∈ Ioo a b) :=
      QZeroPencil.zero_rows (K := K r) (z := z r) (A := A) (B := B) (C := conj B) (d := d)
        (complexConstants k) (kn r hr) (div_ne_zero ((map_ne_zero _).mpr (kn r hr)) (kn r hr))
    have vanish (r) (hr : r ∈ Ioo a b) :
        (QZeroPencil.pencil v QZeroPencil.C3).eval (z r) = 0 ∧
        (QZeroPencil.pencil v QZeroPencil.H03).eval (z r) = 0 ∧
        (QZeroPencil.pencil v QZeroPencil.W11).eval (z r) = 0 := by
      apply roots r hr
      · rw [← (basis r hr).1, ← bslope r hr, ← slope r hr, ← kb r hr]
        ring
      · dsimp only
        rw [kb r hr, slope r hr, bslope r hr]
        exact ⟨(rows r hr).1,(rows r hr).2.2.1,(rows r hr).2.1⟩
    have ident (p : Polynomial ℂ) (hh : ∀ r ∈ Ioo a b, p.eval (z r) = 0) : p = 0 := by
      apply p.eq_zero_of_infinite_isRoot
      exact infinite.mono (by rintro _ ⟨r,hr,rfl⟩; exact hh r hr)
    exact QZeroPencil.obstruction (complexConstants k) hB ((map_ne_zero _).mpr hB) hF
      (ident _ fun r hr => (vanish r hr).1)
      (ident _ fun r hr => (vanish r hr).2.1)
      (ident _ fun r hr => (vanish r hr).2.2)
  have gA (r) (hr : r ∈ Ioo a b) : g r = A*K r := by simpa only [bzero,zero_mul,add_zero] using (basis r hr).2
  have deriv0 (r) (hr : r ∈ Ioo a b) : HasDerivAt (fun x => K x*conj (K x)) 0 r := by
    have h := (ode r hr).1
    have hb : HasDerivAt (fun x => conj (K x)) (conj (g r)) r := h.star
    convert h.mul hb using 1
    rw [gA r hr,map_mul,bA]
    ring
  refine ⟨isOpen_Ioo.is_const_of_deriv_eq_zero isPreconnected_Ioo
    (fun r hr => (deriv0 r hr).differentiableAt.differentiableWithinAt)
    (fun r hr => (deriv0 r hr).deriv) hs ht, ?_⟩
  rw [gA s hs, gA t ht, mul_div_cancel_right₀ _ (kn s hs), mul_div_cancel_right₀ _ (kn t ht)]

end QS
