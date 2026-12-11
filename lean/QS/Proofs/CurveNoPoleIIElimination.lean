module

public import QS.Defs.CertElim
public import Mathlib.Analysis.Complex.Polynomial.Basic
import QS.Proofs.CertResultantSound
import QS.Proofs.CertCoprimeSound
import QS.Lib.CertElimProduct
import Mathlib.Tactic

public section
namespace QS.CurveNoPoleIIProof

open Cert Polynomial

private theorem degree_bound (x : ℕ → ℂ) (p : List CPoly) :
    (upolyOver x p).natDegree ≤ p.length - 1 := by
  induction p with
  | nil => simp [upolyOver]
  | cons a p ih =>
    change (C (Cert.eval x a) + X * upolyOver x p).natDegree ≤ p.length
    apply natDegree_add_le_of_degree_le
    · simp
    · cases p with
      | nil => simp [upolyOver]
      | cons b p =>
        refine (natDegree_mul_le).trans ?_
        rw [natDegree_X]
        simp at ih ⊢
        omega

/-- A pair of common roots annihilates the eliminant even after a specialization
drops the formal degrees. -/
theorem elim_zero (c : ResCert)
    (hcheck : resHead c = true ∧ ∀ w ∈ resPoints c, resAt c w = true)
    (hdeg : c.f.length - 1 ≠ 0 ∨ c.g.length - 1 ≠ 0) (hc : c.content ≠ 0)
    (x : ℕ → ℂ) (z : ℂ)
    (hf : (upolyOver x c.f).eval z = 0) (hg : (upolyOver x c.g).eval z = 0) :
    elimEval x c.elim = 0 := by
  obtain ⟨p,q,_,_,h⟩ := Polynomial.exists_mul_add_mul_eq_C_resultant
    (upolyOver x c.f) (upolyOver x c.g) (degree_bound x _) (degree_bound x _) hdeg
  have he := congrArg (Polynomial.eval z) h
  rw [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_mul, hf, hg,
    zero_mul, zero_mul, add_zero, Polynomial.eval_C,
    CertResultantSound.proof c hcheck.1 hcheck.2 ℂ x] at he
  exact (mul_eq_zero.mp he.symm).resolve_left (Int.cast_ne_zero.mpr hc)

theorem map_elim {A B : Type*} [CommRing A] [CommRing B] (f : A →+* B)
    (x : ℕ → A) (p : Elim) : f (elimEval x p) = elimEval (fun i => f (x i)) p := by
  simp [elimEval,emono,map_list_sum,map_list_prod,List.map_map,Function.comp_def]

/-- For a passing univariate gcd certificate with both factor lists equal to one,
the stored eliminants have no common complex zero. -/
theorem no_common_root (c : CoprimeCert) (hc : coprimeCheck c = true)
    (h₁ : c.G1 = [1]) (h₂ : c.G2 = [1]) (z : ℂ)
    (hz₁ : elimEval (fun _ => z) c.P1 = 0) (hz₂ : elimEval (fun _ => z) c.P2 = 0) : False := by
  obtain ⟨hP,hQ,hcop⟩ := CertCoprimeSound.proof c hc
  let e := Polynomial.eval₂RingHom (Int.castRingHom ℂ) z
  have root {S : List ℤ} {R : Elim} (h : elimEval (fun _ => (X : Polynomial ℤ)) R = upoly S)
      (hz : elimEval (fun _ => z) R = 0) :
      ((upoly S).map (Int.castRingHom ℚ)).eval₂ (Rat.castHom ℂ) z = 0 := by
    have t := congrArg e h
    rw [map_elim] at t
    change elimEval (fun _ => (X : Polynomial ℤ).eval₂ (Int.castRingHom ℂ) z) R = _ at t
    rw [Polynomial.eval₂_X,hz] at t
    rw [Polynomial.eval₂_map]
    exact t.symm
  simp only [h₁,h₂,upoly_cons,upoly_nil,mul_zero,add_zero,Int.cast_one,map_one,one_mul] at hP hQ
  obtain ⟨p,q,h⟩ := hcop
  have ev := congrArg (Polynomial.eval₂RingHom (Rat.castHom ℂ) z) h
  simp only [map_add,map_mul,map_one,coe_eval₂RingHom,root hP hz₁,root hQ hz₂,
    mul_zero,add_zero] at ev
  exact zero_ne_one ev

end QS.CurveNoPoleIIProof
