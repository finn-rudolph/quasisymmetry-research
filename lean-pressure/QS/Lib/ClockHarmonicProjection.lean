module

public import QS.Lib.ClockHarmonicReflection
public import QS.Lib.ActiveClockFieldPacked
import Mathlib.Tactic.Ring

/-! Extracting the coefficients [d,j] of X152 A. After the substitution
the first three digits are S,k,1/k. A single square substitution reduces
the first degree to 0 or 1. Multiply by K^32 to read two ordinary
polynomials. All support, denominator and carry checks are explicit. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Harmonic

open Cert ActiveClock Packed TaylorField Polynomial
noncomputable section

def env (u : Curve) (X : ℕ → ℂ) : ℕ → Ser
  | 0 => S u
  | 1 => u.k
  | 2 => u.k⁻¹
  | i+3 => c (X i)

/-- The mean is parameter 2. -/
def sineSq : Packed := Packed.plus (Packed.const (-1)) (Packed.plus (times (times (Packed.const 2) (v 5)) (sq (v 2)))
  (neg (sq (sq (v 2)))))

def raise (p : Packed) : ℕ → Packed
  | 0 => Packed.const 1
  | n+1 => times (raise p n) p

theorem raise_ok {R : Type*} [CommRing R] {x : ℕ → R} {p : Packed} {a : R}
    (h : Gives x p a) (n : ℕ) : Gives x (raise p n) (a^n) := by
  induction n with
  | zero => simpa only [raise,pow_zero,Int.cast_one] using num x 1
  | succ n ih => rw [raise,pow_succ]; exact ih.mul h

def flattenTerm (a : ℤ × ℕ) :=
  let n := digit a.2 0 / 2
  times (raw [(a.1,a.2-2*n)]) (raise sineSq n)

def flatten (p : Packed) : Packed :=
  let r := collect (p.terms.map flattenTerm)
  ⟨r.terms,p.ok && r.ok⟩

variable {u : Curve} {X : ℕ → ℂ} {b : ℂ}

private theorem peel (y : ℕ → Ser) (m n : ℕ) (h : n ≤ digit m 0) :
    mono y m = mono y (m-n) * y 0 ^ n := by
  induction n generalizing m with
  | zero => simp
  | succ n ih =>
    have hn : digit m 0 ≠ 0 := by omega
    rw [mono_sub_unit y hn, ih _ (by rw [digit_sub_unit hn]; simp; omega),
      pow_succ,← mul_assoc]
    simp only [pow_zero]
    rw [show m - 1 - n = m - (n+1) by omega]

theorem flatten_ok (h : u.Conic b) (hm : X 2 = u.meanAt) (p : Packed) :
    Gives (env u X) (flatten p) (val (env u X) p) := by
  let y := env u X
  have he : Gives y sineSq (y 0 ^ 2) := by
    change Gives y sineSq (S u ^ 2)
    rw [S_sq h,← hm,show u.k⁻¹ ^ 4 = (u.k⁻¹ ^ 2)^2 by ring]
    simpa only [sineSq,y,env,sub_eq_add_neg,add_assoc,Int.cast_neg,Int.cast_one,Int.cast_ofNat] using
      (num y (-1)).add ((((num y 2).mul (var y 5)).mul (var y 2).square).add
        (var y 2).square.square.neg)
  intro hg
  have hr := (Bool.and_eq_true_iff.mp hg).2
  change val y (collect _) = _
  rw [collect_val hr,List.map_map]
  unfold val Cert.eval
  congr 1
  apply List.map_congr_left
  intro a ha
  have hn := peel y a.2 (2*(digit a.2 0 / 2)) (by omega)
  rw [hn,pow_mul,← mul_assoc]
  have hx : Gives y (raw [(a.1,a.2-2*(digit a.2 0/2))])
      ((a.1:Ser)*mono y (a.2-2*(digit a.2 0/2))) := by
    intro _
    simp [val,raw]
  exact (hx.mul (raise_ok he _)) (List.all_eq_true.mp hr _ (List.mem_map.mpr ⟨_,ha,rfl⟩))

def degree (m : ℕ) := (64 + digit m 1 - digit m 2)/2

def valid (m : ℕ) : Bool :=
  decide (digit m 0 ≤ 1 ∧ 2 * degree m + digit m 2 = 64 + digit m 1)

def read (p : CPoly) (d j : ℕ) : CPoly :=
  p.filterMap fun a => if digit a.2 0 = j ∧ degree a.2 = d then
    some (a.1, a.2 / 256 / 256 / 256) else none

theorem mono_head {R : Type*} [CommRing R] (y : ℕ → R) (m : ℕ) :
    mono y m = y 0 ^ digit m 0 * mono (fun i => y (i+1)) (m / 256) := by
  rw [mono_eq_prod y (Nat.le_succ m),Finset.prod_range_succ',
    mono_eq_prod _ (Nat.div_le_self m 256),mul_comm]
  simp only [digit_succ]

private theorem splitCode (u : Curve) (X : ℕ → ℂ) (m : ℕ) (hv : valid m = true) :
    u.K^32 * mono (env u X) m =
      c (mono X (m/256/256/256)) * u.K^(degree m) * S u ^ digit m 0 := by
  rw [mono_head,mono_head (fun i => env u X (i+1)),
    mono_head (fun i => env u X (i+1+1))]
  have ht (a : ℕ) : mono (fun i => env u X (i+1+1+1)) a = c (mono X a) := by
    unfold mono
    rw [map_prod]
    exact Finset.prod_congr rfl fun i _ => (map_pow c _ _).symm
  have hp : u.K^32 * u.k ^ digit m 1 * u.k⁻¹ ^ digit m 2 = u.K ^ degree m := by
    rw [K,← pow_mul,← pow_add,inv_pow,← div_eq_mul_inv,
      div_eq_iff (pow_ne_zero _ u.nk),← pow_mul,← pow_add,(of_decide_eq_true hv).2]
  rw [ht,← hp]
  simp only [digit_succ,env]
  ring

def asPoly (X : ℕ → ℂ) (j : ℕ) : CPoly → ℂ[X]
  | [] => 0
  | a::p =>
    (if digit a.2 0 = j then monomial (degree a.2)
      ((a.1:ℂ)*mono X (a.2/256/256/256)) else 0) + asPoly X j p

theorem read_ok (X : ℕ → ℂ) (d j : ℕ) (p : CPoly) :
    Cert.eval X (read p d j) = (asPoly X j p).coeff d := by
  induction p with
  | nil => simp [read,asPoly]
  | cons a p ih =>
    rw [asPoly,coeff_add,← ih]
    by_cases h : digit a.2 0 = j
    · by_cases he : degree a.2 = d <;>
        simp [read,coeff_monomial,h,he]
    · simp [read,h]

theorem chart (u : Curve) (X : ℕ → ℂ) {p : CPoly}
    (hp : p.all (fun a => valid a.2) = true) :
    u.K^32 * Cert.eval (env u X) p = aeval u.K (asPoly X 0 p) + S u * aeval u.K (asPoly X 1 p) := by
  induction p with
  | nil => simp [asPoly]
  | cons a p ih =>
    obtain ⟨ha,hp'⟩ := Bool.and_eq_true_iff.mp hp
    rw [eval_cons,mul_add,ih hp',mul_left_comm _ (a.1:Ser),splitCode u X _ ha,asPoly,asPoly]
    have hs := (of_decide_eq_true ha).1
    rcases (show digit a.2 0 = 0 ∨ digit a.2 0 = 1 by omega) with hz|hz <;>
      simp only [hz,↓reduceIte,zero_ne_one,one_ne_zero,map_add,map_zero,aeval_monomial,
        algebraMap_C,map_mul,map_intCast,pow_one,pow_zero] <;> ring

def verified (p : Packed) :=
  (flatten p).ok && (flatten p).terms.all (fun a => valid a.2)

theorem projection (h : u.Conic b) (hm : X 2 = u.meanAt) {p : Packed}
    (hp : verified p = true) (hz : Gives (env u X) p 0) (d j : ℕ) (hj : j ≤ 1) :
    Cert.eval X (read (flatten p).terms d j) = 0 := by
  obtain ⟨ho,ha⟩ := Bool.and_eq_true_iff.mp hp
  have he := chart u X ha
  have ht := flatten_ok h hm p ho
  rw [hz (Bool.and_eq_true_iff.mp ho).1] at ht
  rw [show Cert.eval (env u X) (flatten p).terms = 0 from ht,mul_zero] at he
  obtain ⟨h₀,h₁⟩ := separate h he.symm
  rw [read_ok]
  rcases (show j = 0 ∨ j = 1 by omega) with rfl|rfl <;> simp [h₀,h₁]

end
end QS.ClockCurve.Curve.Harmonic
