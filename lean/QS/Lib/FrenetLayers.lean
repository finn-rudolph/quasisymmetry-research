module

public import QS.Lib.ChartExpressions
public import QS.Lib.CertSum
import QS.Proofs.ChartRowAlphabet
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Exact division of a two-variable Laurent polynomial by a face weight.
At the wall use U = tz², V = 1/z. Above the wall use U = tz, V = 1/(tz²).
Only the first two slots change. A successful division exhibits the whole
polynomial as a face plus V times an integral polynomial (UV for even rows). -/

@[expose] public section
namespace QS.TStar.Frenet.Layer
open Cert

structure Chart where
  wall : Bool
  even : Bool
  tPower : ℕ
  zPower : ℕ

def amp {F : Type} [Field F] (c : Chart) (t z : F) : F := if c.wall then t*z^2 else t*z
def small {F : Type} [Field F] (c : Chart) (t z : F) : F := if c.wall then z⁻¹ else (t*z^2)⁻¹

def valid (c : Chart) (i j e w : ℕ) : Bool :=
  if c.wall then (i == c.tPower+e) && (j+w == c.zPower+2*e)
  else (i+w == c.tPower+e) && (j+2*w == c.zPower+e)

private theorem power_identity {F : Type} [Field F] (c : Chart) (t z : F) (ht : t ≠ 0) (hz : z ≠ 0)
    {i j e w : ℕ} (h : valid c i j e w = true) :
    t^i*z^j = t^c.tPower*z^c.zPower * (amp c t z)^e * (small c t z)^w := by
  cases hc : c.wall
  · obtain ⟨hi,hj⟩ : i+w = c.tPower+e ∧ j+2*w = c.zPower+e := by simpa [valid,hc] using h
    have H : t^i*z^j*(t*z^2)^w = t^c.tPower*z^c.zPower*(t*z)^e := by
      calc
        _ = t^(i+w)*z^(j+2*w) := by rw [mul_pow,pow_add,pow_add,pow_mul]; ring
        _ = _ := by rw [hi,hj,pow_add,pow_add,mul_pow]; ring
    simpa only [small,amp,hc,Bool.false_eq_true,ite_false,ite_true,inv_pow,div_eq_mul_inv] using
      (eq_div_iff (pow_ne_zero _ (mul_ne_zero ht (pow_ne_zero _ hz)))).mpr H
  · obtain ⟨hi,hj⟩ : i = c.tPower+e ∧ j+w = c.zPower+2*e := by simpa [valid,hc] using h
    have H : t^i*z^j*z^w = t^c.tPower*z^c.zPower*(t*z^2)^e := by
      calc
        _ = t^i*z^(j+w) := by rw [pow_add]; ring
        _ = _ := by rw [hi,hj,pow_add,pow_add,mul_pow,pow_mul]; ring
    simpa only [small,amp,hc,Bool.false_eq_true,ite_false,ite_true,inv_pow,div_eq_mul_inv] using (eq_div_iff (pow_ne_zero _ hz)).mpr H

def Chart.ampFactor (c : Chart) : ℕ := if c.even then 1 else 0

def splitMon (c : Chart) (m : ℕ) : Option (Bool × ℕ) := do
  let i := m%256
  let j := m/256%256
  let w₀ := i+c.zPower-(c.tPower+j)
  let e₀ := if c.wall then i-c.tPower else i+w₀-c.tPower
  let w := if c.wall then c.zPower+2*e₀-j else w₀
  let tail := w != 0
  let e := if tail then e₀-c.ampFactor else e₀
  let d := if tail then w-1 else 0
  let _ ← Branch.requireB (e < 256 && d < 256 &&
    valid c i j (if tail then e+c.ampFactor else e) (if tail then d+1 else d))
  return (tail,e + 256*(d + 256*(m/256/256)))

def split (c : Chart) : CPoly → Option (CPoly × CPoly)
  | [] => some ([],[])
  | (k,m)::ts => do
    let (b,n) ← splitMon c m
    let (f,r) ← split c ts
    return if b then (f,(k,n)::r) else ((k,n)::f,r)

variable {F : Type} [Field F]

private theorem mono_cons (x : ℕ → F) (a m : ℕ) (ha : a < 256) :
    mono x (a+256*m) = x 0^a * mono (fun i => x (i+1)) m := by
  rw [ChartCalc.Expr.mono_uncons]
  simp [Nat.add_mul_div_left, Nat.mod_eq_of_lt ha, Nat.div_eq_of_lt ha]

private theorem reindex_mono (c : Chart) (x y : ℕ → F) (b : Bool) (m e d : ℕ)
    (he : e < 256) (hd : d < 256) (hs : ∀ i, x (i+2) = y (i+2))
    (h : x 0^(m%256)*x 1^(m/256%256) = x 0^c.tPower*x 1^c.zPower*
      y 0^(if b then e+c.ampFactor else e)*y 1^(if b then d+1 else d)) :
    mono x m = x 0^c.tPower*x 1^c.zPower*((if b then y 0^c.ampFactor*y 1 else 1)*
      mono y (e+256*(d+256*(m/256/256)))) := by
  rw [ChartCalc.Expr.mono_uncons x m,ChartCalc.Expr.mono_uncons (fun i => x (i+1)),
    mono_cons y _ _ he,mono_cons (fun i => y (i+1)) _ _ hd]
  change x 0^_*(x 1^_*mono (fun i => x (i+2)) _) = _*(_*(y 0^e*(y 1^d*mono (fun i => y (i+2)) _)))
  rw [funext hs]
  cases b <;> simp only [Bool.false_eq_true,ite_false,ite_true,pow_add,pow_one,pow_zero] at h ⊢
  · rw [← mul_assoc,h]
    ring
  · rw [← mul_assoc,h]
    ring

private theorem splitMon_spec (c : Chart) (x y : ℕ → F)
    (ht : x 0 ≠ 0) (hz : x 1 ≠ 0) (hy : y 0 = amp c (x 0) (x 1))
    (hv : y 1 = small c (x 0) (x 1)) (hs : ∀ i, x (i+2) = y (i+2))
    {m n : ℕ} {b : Bool} (h : splitMon c m = some (b,n)) :
    mono x m = x 0^c.tPower*x 1^c.zPower*
      ((if b then y 0^c.ampFactor*y 1 else 1)*mono y n) := by
  unfold splitMon at h
  simp only [Option.bind_eq_bind,Option.bind_eq_some_iff,Branch.requireB_some,
    Option.pure_def,Option.some.injEq,exists_const,Bool.and_eq_true,decide_eq_true_eq,Prod.mk.injEq] at h
  obtain ⟨⟨⟨he,hd⟩,valid⟩,be,rfl⟩ := h
  rw [← be] at *
  have powId := power_identity c (x 0) (x 1) ht hz valid
  rw [←hy,←hv] at powId
  apply reindex_mono _ _ _ _ _ _ _ he hd hs
  simpa only [Bool.false_eq_true,ite_false,ite_true] using powId

theorem split_spec (c : Chart) (x y : ℕ → F)
    (ht : x 0 ≠ 0) (hz : x 1 ≠ 0) (hy : y 0 = amp c (x 0) (x 1))
    (hv : y 1 = small c (x 0) (x 1)) (hs : ∀ i, x (i+2) = y (i+2))
    {p f r : CPoly} (h : split c p = some (f,r)) :
    eval x p = x 0^c.tPower*x 1^c.zPower*(eval y f + y 0^c.ampFactor*y 1*eval y r) := by
  induction p generalizing f r with
  | nil => cases h; simp
  | cons t ts ih =>
    obtain ⟨k,m⟩ := t
    simp only [split,Option.bind_eq_bind,Option.bind_eq_some_iff,Option.pure_def,Option.some.injEq] at h
    obtain ⟨⟨b,n⟩,hb,⟨a,d⟩,hts,h⟩ := h
    have he := splitMon_spec c x y ht hz hy hv hs hb
    have H := ih hts
    cases b <;> cases h <;> simp only [eval_cons,he,H,Bool.false_eq_true,ite_false,ite_true,one_mul] <;> ring

end QS.TStar.Frenet.Layer
