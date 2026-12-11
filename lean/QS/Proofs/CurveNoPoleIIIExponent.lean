module

public import QS.Statements.M155Alt3FirstExponentClosings
public import Mathlib.Basic.Complex.Basic
import QS.Proofs.M155Alt3FirstExponentClosings
import QS.Proofs.CertBranchSound
import QS.Lib.CertChart
import QS.Lib.CertBranchEval
import Mathlib.Data.ZMod.Basic
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic

/-! The rational-root test following the frozen M155 terminal exponent identity.
The five nonlinear factors have no projective root at the indicated finite primes. -/

public section
namespace QS.CurveNoPoleIIIProof
open Cert Cert.Data.M155Alt3FirstExponentClosing0

private theorem primitive_pair (m : ℕ) [NeZero m] (hm : m ≠ 1) (q : ℚ)
    (ha : (q.num : ZMod m) = 0) (hb : (q.den : ZMod m) = 0) : False := by
  let := ZMod.nontrivial_iff.mpr hm
  obtain ⟨a,b,h⟩ := q.isCoprime_num_den
  have h' := congrArg (Int.castRingHom (ZMod m)) h
  simp [ha,hb] at h'

private theorem quadratic_nonzero (m : ℕ) [NeZero m] (hm : m ≠ 1) (a b c : ℤ)
    (check : ∀ u v : ZMod m, a*u^2+b*u*v+c*v^2 = 0 → u=0 ∧ v=0) (q : ℚ) :
    (a : ℚ)*q^2+b*q+c ≠ 0 := by
  intro hz
  have hd : (q.den : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr q.den_nz
  have e : a*q.num^2+b*q.num*q.den+c*(q.den : ℤ)^2=0 := by
    apply (Int.cast_injective (α := ℚ))
    rw [← Rat.num_div_den q] at hz
    push_cast
    field_simp [hd] at hz
    linarith only [hz]
  have he := congrArg (Int.castRingHom (ZMod m)) e
  obtain ⟨u,v⟩ := check q.num q.den (by simpa using he)
  exact primitive_pair m hm q u v

private theorem cubic_nonzero (m : ℕ) [NeZero m] (hm : m ≠ 1) (a b c d : ℤ)
    (check : ∀ u v : ZMod m, a*u^3+b*u^2*v+c*u*v^2+d*v^3=0 → u=0 ∧ v=0) (q : ℚ) :
    (a : ℚ)*q^3+b*q^2+c*q+d ≠ 0 := by
  intro hz
  have hd : (q.den : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr q.den_nz
  have e : a*q.num^3+b*q.num^2*q.den+c*q.num*(q.den : ℤ)^2+d*(q.den : ℤ)^3=0 := by
    apply (Int.cast_injective (α := ℚ))
    rw [← Rat.num_div_den q] at hz
    push_cast
    field_simp [hd] at hz
    linarith only [hz]
  have he := congrArg (Int.castRingHom (ZMod m)) e
  obtain ⟨u,v⟩ := check q.num q.den (by simpa using he)
  exact primitive_pair m hm q u v

private theorem target_factor (x : ℕ → ℂ) :
    let r := x 30
    Cert.eval x target = r*(r-5)*(r+2)*(r+3)*(8*r^2-59*r+65)*(8*r^2-11*r-40)*
      (40*r^2-1243*r+5529)*(40*r^2-683*r-200)*(143492*r^3-2805516*r^2+16999595*r-32205205) := by
  dsimp only
  simp only [target,target_0,List.flatten_cons,List.flatten_nil,List.append_nil,eval_cons,eval_nil]
  repeat' rw [mono_eq_prod_of_lt x (N := 31) (by decide +kernel)]
  norm_num [Finset.prod_range_succ,digit]; ring

/-- After the leading equations and the 3-by-3 minor have vanished, the only
positive rational exponent allowed by the frozen identity is five. -/
theorem exponent_eq_five (q : ℚ) (hq : 0 < q) (x : ℕ → ℂ) (hr : x 30 = q)
    (hX : x 24 ≠ 0) (h₀ : Cert.eval x eq0 = 0) (h₁ : Cert.eval x eq1 = 0)
    (h₂ : Cert.eval x eq2 = 0) : q = 5 := by
  have H := CertBranchSound.proof cert M155Alt3FirstExponentClosings.proof ℂ x
    (fun f hf => by
      change f ∈ [eq0,eq1,eq2] at hf
      simp only [List.mem_cons,List.not_mem_nil,or_false] at hf
      rcases hf with rfl|rfl|rfl <;> assumption)
    (fun f hf => by
      obtain rfl : f = hyp0 := by simpa [cert] using hf
      change Cert.eval x (Branch.coord 24) ≠ 0
      simpa only [Branch.eval_coord] using hX)
  change Cert.eval x target = 0 at H
  rw [target_factor,hr] at H
  have h : q*(q-5)*(q+2)*(q+3)*(8*q^2-59*q+65)*(8*q^2-11*q-40)*
      (40*q^2-1243*q+5529)*(40*q^2-683*q-200)*(143492*q^3-2805516*q^2+16999595*q-32205205) = 0 := by
    exact_mod_cast H
  rcases (by simpa only [mul_eq_zero] using h :
    (((((((q=0 ∨ q-5=0) ∨ q+2=0) ∨ q+3=0) ∨ 8*q^2-59*q+65=0) ∨ 8*q^2-11*q-40=0) ∨
      40*q^2-1243*q+5529=0) ∨ 40*q^2-683*q-200=0) ∨ 143492*q^3-2805516*q^2+16999595*q-32205205=0) with
    (((((((h|h)|h)|h)|h)|h)|h)|h)|h
  · linarith
  · linarith
  · linarith
  · linarith
  · exact False.elim (quadratic_nonzero 17 (by decide) 8 (-59) 65 (by decide +kernel) q (by norm_num; linarith only [h]))
  · exact False.elim (quadratic_nonzero 17 (by decide) 8 (-11) (-40) (by decide +kernel) q (by norm_num; linarith only [h]))
  · exact False.elim (quadratic_nonzero 11 (by decide) 40 (-1243) 5529 (by decide +kernel) q (by norm_num; linarith only [h]))
  · exact False.elim (quadratic_nonzero 7 (by decide) 40 (-683) (-200) (by decide +kernel) q (by norm_num; linarith only [h]))
  · exact False.elim (cubic_nonzero 31 (by decide) 143492 (-2805516) 16999595 (-32205205) (by decide +kernel) q (by norm_num; linarith only [h]))

end QS.CurveNoPoleIIIProof
