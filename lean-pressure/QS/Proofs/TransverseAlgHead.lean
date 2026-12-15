module

public import QS.Proofs.TransverseInvConic
public import QS.Proofs.TransverseInvCorrect
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Companion 13. Top coefficient calculus for a free tilt. The coefficient field is
closed under E = D/(p-X). Differentiating a polynomial raises its degree
bound by one and acts by n-E on its coefficient at the bound n. -/

@[expose] public section

namespace QS.RankTransverse.V

open QS.MomentField Polynomial

noncomputable section

variable {F : Type*} [Field F] [CharZero F] [Algebra ℝ F]

namespace Tilt

/-- The value u is a polynomial in x of degree at most n over A,
with coefficient c at exponent n, possibly zero. -/
inductive Head (A : IntermediateField ℝ F) (x : F) : ℕ → F → F → Prop where
  | const {a : F} : a ∈ A → Head A x 0 a a
  | tilt : Head A x 1 x 1
  | add {n : ℕ} {a b c d : F} :
    Head A x n a c → Head A x n b d → Head A x n (a+b) (c+d)
  | mul {m n : ℕ} {a b c d : F} :
    Head A x m a c → Head A x n b d → Head A x (m+n) (a*b) (c*d)
  | up {m : ℕ} {a c : F} : Head A x m a c → Head A x (m+1) a 0

namespace Head

variable {A : IntermediateField ℝ F} {x a c : F} {m : ℕ}

theorem leftZero {b d : F} (h : Head A x m a 0) (g : Head A x m b d) :
    Head A x m (a+b) d := by simpa using h.add g

theorem rightZero {b : F} (h : Head A x m a c) (g : Head A x m b 0) :
    Head A x m (a+b) c := by simpa using h.add g

theorem sumZero {b : F} (h : Head A x m a 0) (g : Head A x m b 0) :
    Head A x m (a+b) 0 := h.leftZero g

theorem pad (h : Head A x m a c) (n : ℕ) : Head A x (m+n+1) a 0 := by
  induction n with
  | zero => exact h.up
  | succ n ih => exact ih.up

theorem neg (h : Head A x m a c) : Head A x m (-a) (-c) := by
  simpa using (Head.const (x := x) (A.neg_mem A.one_mem)).mul h

theorem sub {b d : F} (h : Head A x m a c) (g : Head A x m b d) :
    Head A x m (a-b) (c-d) := by
  simpa only [sub_eq_add_neg] using h.add g.neg

theorem pow (h : Head A x m a c) (n : ℕ) : Head A x (m*n) (a^n) (c^n) := by
  induction n with
  | zero => simpa using (Head.const (x := x) A.one_mem)
  | succ n ih => simpa only [Nat.mul_succ, pow_succ] using ih.mul h

/-- Reverse the polynomial, so evaluation at zero reads the top slot. -/
theorem poly (h : Head A x m a c) (hx : x ≠ 0) :
    ∃ f : A[X], aeval x⁻¹ f = (x⁻¹)^m*a ∧ aeval (0:F) f = c := by
  induction h with
  | @const a ha => exact ⟨C ⟨a,ha⟩,by simp,by simp⟩
  | tilt => exact ⟨1,by simp [hx],by simp⟩
  | add _ _ ih ig =>
    obtain ⟨p,hp,ep⟩ := ih
    obtain ⟨q,hq,eq⟩ := ig
    exact ⟨p+q,by rw [map_add,hp,hq,mul_add],by rw [map_add,ep,eq]⟩
  | mul _ _ ih ig =>
    obtain ⟨p,hp,ep⟩ := ih
    obtain ⟨q,hq,eq⟩ := ig
    exact ⟨p*q,by rw [map_mul,hp,hq,pow_add]; ring,by rw [map_mul,ep,eq]⟩
  | up _ ih =>
    obtain ⟨p,hp,ep⟩ := ih
    exact ⟨p*X,by rw [map_mul,hp,aeval_X,pow_succ]; ring,by simp⟩

theorem vanishes (h : Head A x m a c) (hx : Transcendental A x) (ha : a = 0) : c = 0 := by
  obtain ⟨p,hp,e⟩ := h.poly hx.ne_zero
  have hi : Transcendental A x⁻¹ := fun h' => hx (IsAlgebraic.inv_iff.mp h')
  have he : p = 0 := (transcendental_iff_injective.mp hi) (by rw [hp,ha,mul_zero,map_zero])
  rw [← e,he,map_zero]

variable {z : Jet F}

theorem diff (h : Head A z.X m a c) (w : Flow z) (hk : z.D z.K ≠ 0)
    (hp : z.p ∈ A) (ht : z.T ∈ A) (hr : z.r ∈ A)
    (he : ∀ u ∈ A, z.euler u ∈ A) :
    Head A z.X (m+1) (z.D a) (m*c - z.euler c) := by
  induction h with
  | @const a ha =>
    have l : z.p-z.X ≠ 0 := fun e => hk (by rw [w.dK,e,mul_zero])
    have r := ((Head.const (x := z.X) hp).up.sub .tilt).mul (.const (he a ha))
    rw [show (z.p-z.X)*z.euler a = z.D a by rw [Jet.euler,mul_div_cancel₀ _ l]] at r
    simpa using r
  | tilt =>
    have h0 : 2*z.r*z.T-z.r^2 ∈ A :=
      A.sub_mem (A.mul_mem (A.mul_mem (ofNat_mem A 2) hr) ht) (pow_mem hr _)
    have r := ((Head.tilt (A := A) (x := z.X)).pow 2).add ((Head.const h0).up.up)
    rw [w.dX,add_sub_assoc]
    simpa [w.euler.one] using r
  | add _ _ ih ig =>
    rw [w.der.add,w.euler.add]
    convert ih.add ig using 1
    ring
  | @mul m n a b c d u v ih ig =>
    have h₁ : m+1+n=m+n+1 := by omega
    have t := ih.mul v
    rw [h₁] at t
    rw [w.der.mul,w.euler.mul]
    convert t.add (u.mul ig) using 1
    push_cast
    ring
  | up _ ih =>
    rw [w.euler.zero,mul_zero,sub_self]
    exact ih.up

end Head

end Tilt

end

end QS.RankTransverse.V
