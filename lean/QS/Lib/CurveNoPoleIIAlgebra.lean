module

public import QS.Lib.CertBranchSubstitution
public import QS.Defs.CertPlacePoly
public import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Tactic

@[expose] public section
namespace QS.CurveNoPoleIIProof
open Cert
noncomputable section

/-- A polynomial consequence, with an explicit nonzero factor on its output. -/
def relation (q f : CPoly) (terms : List (CPoly × CPoly)) := checkSum ((q,f)::terms)

theorem consequence (x : ℕ → ℂ) {q f : CPoly} {terms : List (CPoly × CPoly)}
    (hc : relation q f terms = true) (hq : eval x q ≠ 0)
    (h : ∀ t ∈ terms, eval x t.2 = 0) : eval x f = 0 := by
  have hs : (terms.map (fun t => eval x t.1 * eval x t.2)).sum = 0 := by
    apply List.sum_eq_zero
    intro v hv
    obtain ⟨t,ht,rfl⟩ := List.mem_map.mp hv
    rw [h t ht,mul_zero]
  have hz := checkSum_sound x _ hc
  simp only [List.map_cons,List.sum_cons,hs,add_zero] at hz
  exact (mul_eq_zero.mp hz).resolve_left hq

theorem unitTerm (x : ℕ → ℂ) (a : ℤ) (ha : a ≠ 0) :
    eval x [(a,0)] ≠ 0 := by simp [eval_cons,mono_zero,ha]

theorem unitPower (x : ℕ → ℂ) (a : ℤ) (ha : a ≠ 0) (k j : ℕ)
    (hc : digit (k * 256^j) j = k) (hx : x j ≠ 0) :
    eval x [(a,k*256^j)] ≠ 0 := by
  have hm := Branch.mono_remove x (show k ≤ digit (k*256^j) j from hc.symm.le)
  rw [Nat.sub_self,mono_zero,one_mul] at hm
  simp [eval_cons,hm,ha,hx]

def scaledPoint (ws : List ℤ) (a : ℂ) (x : ℕ → ℂ) (i : ℕ) := a ^ (ws[i]?.getD 0) * x i

private theorem mono_shift (x : ℕ → ℂ) (m : ℕ) :
    mono x m = mono (fun i => x (i + 1)) (m / 256) * x 0 ^ (m % 256) := by
  rw [mono_eq_prod x (Nat.le_succ m), Finset.prod_range_succ', digit_zero,
    mono_eq_prod (fun i => x (i + 1)) (Nat.div_le_self m 256)]
  simp only [digit_succ]

private theorem mono_scaled (ws : List ℤ) (a : ℂ) (ha : a ≠ 0) (x : ℕ → ℂ) (m : ℕ) :
    mono (scaledPoint ws a x) m = a ^ Branch.weight ws m * mono x m := by
  induction ws generalizing m x with
  | nil =>
    have e : scaledPoint [] a x = x := by funext i; simp [scaledPoint]
    simp [e,Branch.weight]
  | cons w ws ih =>
    rw [mono_shift (scaledPoint _ _ _),mono_shift x]
    have e : (fun i => scaledPoint (w::ws) a x (i+1)) =
        scaledPoint ws a (fun i => x (i+1)) := by funext i; simp [scaledPoint]
    rw [e,ih]
    change _ * (a^w * x 0)^(m%256) =
      a ^ (w*(↑(m%256):ℤ) + Branch.weight ws (m/256)) * _
    rw [zpow_add₀ ha,zpow_mul,zpow_natCast,mul_pow]
    ring

theorem eval_scaled {ws : List ℤ} {e : ℤ} {p : CPoly} (h : Branch.hasWeight ws e p = true)
    (a : ℂ) (ha : a ≠ 0) (x : ℕ → ℂ) :
    eval (scaledPoint ws a x) p = a^e * eval x p := by
  induction p with
  | nil => simp
  | cons t p ih =>
    obtain ⟨ht,hp⟩ : intIsZero ((Branch.weight ws t.2).sub e) = true ∧
        Branch.hasWeight ws e p = true := by simpa [Branch.hasWeight] using h
    have he := sub_eq_zero.mp ((intIsZero_iff _).mp ht)
    rw [eval_cons,eval_cons,mono_scaled _ _ ha,he,ih hp]
    ring

theorem consequence1 (x : ℕ → ℂ) {q f a p : CPoly}
    (hc : relation q f [(a,p)] = true) (hq : eval x q ≠ 0)
    (hp : eval x p = 0) : eval x f = 0 := by
  apply consequence x hc hq
  simp [hp]

theorem consequence2 (x : ℕ → ℂ) {q f a p b g : CPoly}
    (hc : relation q f [(a,p),(b,g)] = true) (hq : eval x q ≠ 0)
    (hp : eval x p = 0) (hg : eval x g = 0) : eval x f = 0 := by
  apply consequence x hc hq
  simp [hp,hg]

theorem unitPolynomialPower (x : ℕ → ℂ) (a : ℤ) (ha : a ≠ 0) {p r : CPoly} {e : ℕ}
    (hc : Branch.timesPower p e [(a,0)] = some r) (hp : eval x p ≠ 0) :
    eval x r ≠ 0 := by
  rw [Branch.timesPower_eval hc]
  exact mul_ne_zero (unitTerm x a ha) (pow_ne_zero _ hp)

end
end QS.CurveNoPoleIIProof
