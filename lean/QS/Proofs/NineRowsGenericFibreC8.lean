module

public import QS.Lib.NineRowsGenericFibreDirections
public import QS.Lib.NineRowsGenericFibreCompare
public import QS.Data.CertElimC8
public import QS.Data.NZeroC8Res123
import QS.Lib.CertElimUniversal
import QS.Lib.CertChart
import QS.Proofs.CertCoprime_witness_accept
import QS.Proofs.CertResultant_witness_accept
import QS.Proofs.NZeroC8Res123Accept
import QS.Proofs.CertCoprimeSound
import QS.Proofs.CertResultantSound
import Mathlib.Tactic.Ring

/-! M165 C8, the two directions at K=0. Tie the primitive resultants and
the constant face coefficients to the actual inputs of the common-factor
certificate. Thus a direction can be selected for every nonzero g. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar.Grading Polynomial
noncomputable section

def Direction.eliminant : Direction → ResCert
  | .d135 => Data.C8.res135
  | .d123 => Data.NZeroC8Res123.cert

def Direction.guard : Direction → Elim
  | .d135 => Data.C8.gcd.P1
  | .d123 => Data.C8.gcd.P2

private theorem map_elim {A B : Type*} [CommRing A] [CommRing B]
    (f : A →+* B) (x : ℕ → A) (p : Elim) : f (elimEval x p) = elimEval (fun j => f (x j)) p := by
  simp [elimEval,emono,map_list_sum,map_list_prod,List.map_map,Function.comp_def]

theorem choose_direction {K : Type} [Field K] [CharZero K] (g : K) (hg : g ≠ 0) :
    ∃ d : Direction, elimEval (fun _ => g) d.guard ≠ 0 := by
  obtain ⟨h₁,h₂,hc⟩ := CertCoprimeSound.proof _ CertCoprime_witness_accept.proof
  let φ := eval₂RingHom (Int.castRingHom K) g
  let ρ := eval₂RingHom (algebraMap ℚ K) g
  have hX : φ X = g := eval₂_X ..
  have hm (p : Polynomial ℤ) : ρ (p.map (Int.castRingHom ℚ)) = φ p := by
    change eval₂ _ g _ = _
    rw [eval₂_map]
    congr 1
    exact Subsingleton.elim _ _
  have hg1 : φ (upoly Data.C8.gcd.G1) = g^2 := by
    change φ (upoly [0,0,1]) = _
    simp [φ,upoly,pow_two]
  have hg2 : φ (upoly Data.C8.gcd.G2) = g^2 := hg1
  have h₁' := congrArg φ h₁
  have h₂' := congrArg φ h₂
  rw [map_elim,hX,map_mul,hg1] at h₁'
  rw [map_elim,hX,map_mul,hg2] at h₂'
  obtain ⟨p,q,h⟩ := hc.map ρ
  by_contra! hbad
  have e1 := (mul_eq_zero.mp (h₁'.symm.trans (hbad .d135))).resolve_left (pow_ne_zero 2 hg)
  have e2 := (mul_eq_zero.mp (h₂'.symm.trans (hbad .d123))).resolve_left (pow_ne_zero 2 hg)
  rw [hm,hm,e1,e2,mul_zero,mul_zero,add_zero] at h
  exact zero_ne_one h

def elimPacked (p : Elim) : CPoly := p.map fun t => (t.1,t.2.headD 0)

def isOneLetter (p : Elim) : Bool :=
  p.all fun t => t.2 == [t.2.headD 0] && decide (t.2.headD 0 < 256)

theorem elimPacked_value {K : Type*} [CommRing K] (g : K) (p : Elim)
    (hp : isOneLetter p = true) :
    Cert.eval (fun _ => g) (elimPacked p) = elimEval (fun _ => g) p := by
  unfold elimPacked Cert.eval elimEval
  rw [List.map_map]
  congr 1
  apply List.map_congr_left
  intro t ht
  obtain ⟨he,hm⟩ := Bool.and_eq_true_iff.mp (List.all_eq_true.mp hp t ht)
  let m := t.2.headD 0
  have hl : t.2 = [m] := beq_iff_eq.mp he
  have hm' : m < 256^1 := of_decide_eq_true hm
  change (t.1 : K) * mono (fun _ => g) m = _ * emono _ t.2
  rw [mono_eq_prod_of_lt _ hm',hl]
  simp [emono,digit_zero,Nat.mod_eq_of_lt (of_decide_eq_true hm : m < 256)]

def guardTie (d : Direction) : Bool :=
  let r := d.eliminant
  isOneLetter r.elim && isOneLetter d.guard &&
    proportional (ordinaryOps.mul (some (sortedPoly (elimPacked r.elim)))
      (some (sortedPoly (r.f.headD [])))) (elimPacked d.guard)

private theorem guard_ties (d : Direction) : guardTie d = true := by cases d <;> decide +kernel

theorem guard_factors {K : Type} [Field K] [CharZero K] (g : K) (d : Direction)
    (hg : elimEval (fun _ => g) d.guard ≠ 0) :
    elimEval (fun _ => g) d.eliminant.elim ≠ 0 ∧ Cert.eval (fun _ => g) (d.eliminant.f.headD []) ≠ 0 := by
  obtain ⟨⟨he,hG⟩,hc⟩ := (show (_ ∧ _) ∧ _ from by simpa only [guardTie,Bool.and_eq_true] using guard_ties d)
  let x : ℕ → K := fun _ => g
  have hs (p : CPoly) : (ordinaryRep x).rel (some (sortedPoly p)) (Cert.eval x p) := by
    intro r hr; cases Option.some.inj hr; exact ⟨Nat.zero_lt_one,sortedPoly_value x p⟩
  obtain ⟨hn,hv⟩ := proportional_value x ((ordinaryRep x).mul (hs _) (hs _)) hc
  change Cert.eval (fun _ => g) _ * _ = _ * Cert.eval (fun _ => g) _ at hv
  rw [elimPacked_value _ _ he,elimPacked_value _ _ hG] at hv
  have H := hv ▸ mul_ne_zero ((map_ne_zero (algebraMap ℚ K)).mpr hn) hg
  exact ⟨left_ne_zero_of_mul H,right_ne_zero_of_mul H⟩

private theorem degree_bound {K : Type} [Field K] (x : ℕ → K) (f : List CPoly) :
    (upolyOver x f).natDegree ≤ f.length-1 := by
  rw [← formalU_eval]
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro j hj
  rw [formalU_coeff]
  simp [List.getD,List.getElem?_eq_none (by simp; omega : (f.map (Cert.eval x)).length ≤ j)]

private theorem resultant_checks (d : Direction) :
    resHead d.eliminant = true ∧ ∀ w ∈ resPoints d.eliminant, resAt d.eliminant w = true := by
  cases d
  · exact CertResultant_witness_accept.proof
  · exact NZeroC8Res123Accept.proof

/-- The accepted resultant rules out a common root of the two Newton faces. -/
theorem no_common_face_root {K : Type} [Field K] [CharZero K] (d : Direction) (g : K)
    (he : elimEval (fun _ => g) d.eliminant.elim ≠ 0) (y : K) :
    ¬((upolyOver (fun _ => g) d.eliminant.f).eval y = 0 ∧
      (upolyOver (fun _ => g) d.eliminant.g).eval y = 0) := by
  let x : ℕ → K := fun _ => g
  let r := d.eliminant
  have hp : r.f.length - 1 ≠ 0 := by cases d <;> decide
  have hc : r.content ≠ 0 := by cases d <;> decide
  have hs := CertResultantSound.proof r (resultant_checks d).1 (resultant_checks d).2 K x
  obtain ⟨p,q,_,_,hb⟩ := exists_mul_add_mul_eq_C_resultant (upolyOver x r.f) (upolyOver x r.g)
    (degree_bound x r.f) (degree_bound x r.g) (.inl hp)
  rintro ⟨hy,hy'⟩
  have hz := congrArg (evalRingHom y) hb
  simp only [map_add,map_mul,coe_evalRingHom,eval_C] at hz
  change (upolyOver x r.f).eval y = 0 at hy
  change (upolyOver x r.g).eval y = 0 at hy'
  rw [hy,hy',zero_mul,zero_mul,add_zero,hs] at hz
  exact (mul_ne_zero (Int.cast_ne_zero.mpr hc) he) hz.symm

theorem c8_nonzero_g {K : Type} [Field K] [CharZero K] (g : K) (hg : g ≠ 0) :
    ∃ d : Direction, Cert.eval (fun _ => g) (d.eliminant.f.headD []) ≠ 0 ∧
      ∀ y : K, ¬((upolyOver (fun _ => g) d.eliminant.f).eval y = 0 ∧
        (upolyOver (fun _ => g) d.eliminant.g).eval y = 0) := by
  obtain ⟨d,hd⟩ := choose_direction g hg
  obtain ⟨he,hf⟩ := guard_factors g d hd
  exact ⟨d,hf,no_common_face_root d g he⟩

end
end QS.NineRowsGenericFibreProof
