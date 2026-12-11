module

public import QS.Lib.ChartFraction
public import QS.Lib.PolynomialCutoff
import QS.Lib.CertChart
import Mathlib.Tactic

/-! Clearing a common power of q before retaining a formal coefficient.
The retained polynomial is computed over independent Euler jet letters. -/

@[expose] public section
namespace QS.CurveNoPoleIProof.Face
open Cert ChartCalc
noncomputable section

def weight : ℕ → (ℕ → ℕ) → ℕ → ℕ
  | 0,_,_ => 0
  | n+1,v,m => m%256*v 0 + weight n (fun j => v (j+1)) (m/256)

def monDen : ℕ → (ℕ → ℕ) → ℕ → ℕ
  | 0,_,_ => 1
  | n+1,v,m => v 0 ^ (m%256) * monDen n (fun j => v (j+1)) (m/256)

theorem monDen_eq (v : ℕ → ℕ) (n m : ℕ) (h : m < 256^n) : monDen n v m = mono v m := by
  induction n generalizing v m with
  | zero =>
    have : m = 0 := by simpa using h
    simp [monDen,this,mono_zero]
  | succ n ih =>
    rw [monDen,Expr.mono_uncons]
    rw [ih _ _ ((Nat.div_lt_iff_lt_mul (by decide)).mpr (by simpa [pow_succ] using h))]

/-- A denominator and maximal pole for the substitution in a whole row.
The extra first letter of the normalized source is q. -/
def valid (b D : ℕ) (v : ℕ → Frac) (u : ℤ × ℕ) : Bool :=
  let w := weight 38 (fun j => (v j).depth) u.2
  let den := monDen 38 (fun j => (v j).den) u.2
  decide (u.2 < 256^38 ∧ w ≤ b ∧ b-w < 256 ∧ den ∣ D ∧ 0 < den)

def prepare (b D : ℕ) (v : ℕ → Frac) (u : ℤ × ℕ) : ℤ × ℕ :=
  let w := weight 38 (fun j => (v j).depth) u.2
  let den := monDen 38 (fun j => (v j).den) u.2
  (u.1 * ((D/den:ℕ):ℤ), 256*u.2+(b-w))

def images (v : ℕ → Frac) : ℕ → CPoly
  | 0 => Branch.coord 0
  | j+1 => (v j).num

/-- A checked truncation has a multiple of q^r as its entire numerator,
with the stated residual polynomial in the remaining letters. -/
def check (b D r : ℕ) (v : ℕ → Frac) (p expected : CPoly) (scale : ℕ) : Bool := Id.run do
  if !(0 < scale && p.all (valid b D v)) then return false
  let some z := Cutoff.compose (r+1) 39 (images v) (p.map (prepare b D v)) | return false
  if !(z.all fun t => r ≤ t.2 % 256) then return false
  return Cutoff.remove r z == shiftP (scale:ℤ) 0 expected

theorem map_eval {R A : Type*} [CommRing R] [CommRing A] (f : R →+* A) (x : ℕ → R) (p : CPoly) :
    f (eval x p) = eval (f ∘ x) p := by
  simp [eval,mono,map_list_sum,map_prod,Function.comp_def,List.map_map]

private theorem mono_scaled {F : Type*} [Field F] (q : F) (y : ℕ → F) (den dep : ℕ → ℕ)
    (n m : ℕ) (hm : m < 256^n) :
    mono (fun j => y j*(den j : F)*q^(dep j)) m =
      mono y m * (mono den m : ℕ) * q^(weight n dep m) := by
  induction n generalizing y den dep m with
  | zero =>
    have : m = 0 := by simpa using hm
    simp [this,mono_zero,weight]
  | succ n ih =>
    have hdiv : m/256 < 256^n := (Nat.div_lt_iff_lt_mul (by decide)).mpr (by simpa [pow_succ] using hm)
    rw [Expr.mono_uncons _ m,Expr.mono_uncons y m,Expr.mono_uncons den m,weight]
    simp only [Nat.cast_mul,Nat.cast_pow,mul_pow,pow_add,← pow_mul]
    rw [ih (fun j => y (j+1)) (fun j => den (j+1)) (fun j => dep (j+1)) _ hdiv]
    rw [Nat.mul_comm (m%256) (dep 0)]; ring

private theorem normalized {F : Type*} [Field F] [CharZero F]
    (v : ℕ → Frac) (x y : ℕ → F) (b D : ℕ) (p : CPoly)
    (hv : ∀ j, eval x (v j).num = y j*(v j).den*(x 0)^(v j).depth)
    (h : p.all (valid b D v) = true) :
    eval (fun i => match i with | 0 => x 0 | j+1 => eval x (v j).num) (p.map (prepare b D v)) =
      (D:F)*(x 0)^b*eval y p := by
  induction p with
  | nil => simp
  | cons t p ih =>
    obtain ⟨ht,hp⟩ := Bool.and_eq_true_iff.mp h
    obtain ⟨hm,hw,hw',hn,hpos⟩ := of_decide_eq_true ht
    let W := weight 38 (fun j => (v j).depth) t.2
    let N := monDen 38 (fun j => (v j).den) t.2
    have hn' : ((D/N : ℕ) : F) * (N:F) = D := by exact_mod_cast Nat.div_mul_cancel hn
    have he : N = mono (fun j => (v j).den) t.2 := by
      exact monDen_eq _ _ t.2 hm
    have ef : (x 0)^(b-W) * (x 0)^W = (x 0)^b := by rw [← pow_add,Nat.sub_add_cancel hw]
    simp only [List.map_cons,eval_cons,ih hp,mul_add,add_left_inj]
    change ((t.1 * ((D/N : ℕ) : ℤ) : ℤ) : F) * mono _ (256*t.2+(b-W)) = _
    rw [Expr.mono_uncons]
    have hmod : (256*t.2+(b-W)) % 256 = b-W := by omega
    have hdiv : (256*t.2+(b-W)) / 256 = t.2 := by omega
    rw [hmod,hdiv]
    change _ * ((x 0)^(b-W) * mono (fun j => eval x (v j).num) t.2) = _
    simp_rw [hv]
    rw [mono_scaled (x 0) y (fun j => (v j).den) (fun j => (v j).depth) 38 _ hm,← he]
    simp only [Int.cast_mul,Int.cast_natCast]
    change (t.1:F)*_ * ((x 0)^(b-W)*(mono y t.2*(N:F)*(x 0)^W)) = _
    linear_combination (t.1:F)*mono y t.2*((x 0)^(b-W)*(x 0)^W)*hn' + (t.1:F)*mono y t.2*(D:F)*ef

/-- Soundness works in any integral rational algebra embedded in a field.
A ring map killing q kills the face. This applies to the two-coefficient map. -/
theorem sound {R F A : Type*} [CommRing R] [IsDomain R] [Field F] [CharZero F]
    [CommRing A] [Algebra ℚ A] (ι : R →+* F) (hi : Function.Injective ι) (σ : R →+* A)
    (x : ℕ → R) (y : ℕ → F) {v : ℕ → Frac} {b D r scale : ℕ} {p expected : CPoly}
    (hq : x 0 ≠ 0) (hs : σ (x 0) = 0)
    (hv : ∀ j, eval (ι ∘ x) (v j).num = y j*(v j).den*(ι (x 0))^(v j).depth)
    (hp : eval y p = 0) (hc : check b D r v p expected scale = true) :
    eval (σ ∘ x) expected = 0 := by
  simp only [check,Id.run] at hc
  split at hc
  · contradiction
  rename_i hvalid
  simp only [Bool.not_eq_true',Bool.not_eq_false,Bool.and_eq_true,decide_eq_true_eq] at hvalid
  split at hc
  rotate_left
  · contradiction
  rename_i z hz
  split at hc
  · contradiction
  rename_i hremove
  simp only [Bool.not_eq_true',Bool.not_eq_false] at hremove
  have hh := normalized v (ι ∘ x) y b D p hv hvalid.2
  rw [hp,mul_zero] at hh
  let u : ℕ → R := fun i => eval x (images v i)
  have hu : eval u (p.map (prepare b D v)) = 0 := by
    apply hi
    rw [map_zero,map_eval]
    convert hh using 2
    funext i
    cases i with
    | zero =>
      change ι (eval x [(1,256^0)]) = ι (x 0)
      rw [eval_cons,mono_unit]; simp
    | succ i => exact map_eval ι x _
  let π := Ideal.Quotient.mk (Ideal.span ({x 0^(r+1)} : Set R))
  have hnil : π (x 0)^(r+1) = 0 := by
    rw [← map_pow]
    exact Ideal.Quotient.eq_zero_iff_mem.mpr (Ideal.mem_span_singleton_self _)
  have hz' := Cutoff.compose_spec (π ∘ x) (n := r+1) hnil hz
  have hie : (fun j => eval (π ∘ x) (images v j)) = π ∘ u :=
    funext fun j => (map_eval π x _).symm
  rw [hie,← map_eval π u,hu,map_zero,← map_eval] at hz'
  obtain ⟨w,hw⟩ := Ideal.mem_span_singleton.mp (Ideal.Quotient.eq_zero_iff_mem.mp hz')
  rw [Cutoff.remove_spec x r z hremove,pow_succ,mul_assoc] at hw
  have hquot := mul_left_cancel₀ (pow_ne_zero r hq) hw
  have he := congrArg σ hquot
  rw [map_eval,map_mul,hs,zero_mul,beq_iff_eq.mp hc] at he
  rw [show eval (σ ∘ x) (shiftP (scale:ℤ) 0 expected) =
    (scale:A) * eval (σ ∘ x) expected from by
      simpa [mono_zero] using eval_shiftP (σ ∘ x) (scale:ℤ) 0 expected (fun t _ i => by simpa [digit] using Nat.mod_lt (t.2/256^i) (by decide : 0<256))] at he
  have hunit : IsUnit (scale : A) := by
    rw [← map_natCast (algebraMap ℚ A) scale]
    exact (isUnit_iff_ne_zero.mpr (Nat.cast_ne_zero.mpr hvalid.1.ne' : (scale:ℚ)≠0)).map _
  exact hunit.mul_left_cancel (he.trans (mul_zero _).symm)

end
end QS.CurveNoPoleIProof.Face
