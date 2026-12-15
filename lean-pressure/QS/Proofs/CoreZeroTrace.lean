module

public import QS.Proofs.CoreZeroBounds
import QS.Lib.Vector3
import Mathlib.Tactic.Ring
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! X196. Real cubic tensors on the normal plane. The linear algebra
needed for (R8) is the same for Ψ''' and for Ψ'''' with a fixed L slot.
Every longitudinal derivative belongs in the errors. -/

@[expose] public section

namespace QS.CoreZero

open Asymptotics Filter Scale

noncomputable section

/-- Components NNN, NNL, NLL, LLL of a symmetric cubic. -/
structure Cubic where
  x : Scalar
  y : Scalar
  z : Scalar
  w : Scalar

namespace Cubic

variable (q : Cubic)

def plusN := q.x - q.z + 2 * (fun _ : ℕ => Complex.I) * q.y
def plusL := q.y - q.w + 2 * (fun _ : ℕ => Complex.I) * q.z

/-- The four rows before contraction. l is i μ, a is the physical
pairing. j and k are the N,L derivatives of the current, or the
corresponding second derivatives with one L slot. -/
structure Rows (s l a u v j k : Scalar) : Prop where
  sn : (u - l * q.plusN) =O[atTop] s
  sl : (v - l * q.plusL) =O[atTop] s
  jn : (q.x + q.z - a * j) =O[atTop] s
  jl : (q.y + q.w - a * k) =O[atTop] s

theorem traceRows {q : Cubic} {s l a u v j k : Scalar} (hl : l =O[atTop] (1 : Scalar))
    (h : q.Rows s l a u v j k) :
    (u - (fun _ : ℕ => Complex.I) * v - l * a * (j + (fun _ : ℕ => Complex.I) * k)) =O[atTop] s := by
  have hb := Scale.add (Scale.sub h.sn (imag h.sl)) (left hl (Scale.add h.jn (imag h.jl)))
  have key : u - l * q.plusN - (fun _ : ℕ => Complex.I) * (v - l * q.plusL) +
      l * (q.x + q.z - a * j + (fun _ : ℕ => Complex.I) * (q.y + q.w - a * k)) =
      u - (fun _ : ℕ => Complex.I) * v - l * a * (j + (fun _ : ℕ => Complex.I) * k) := by
    funext n
    simp only [plusN, plusL, Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.ofNat_apply]
    ring_nf
    simp only [Complex.I_sq]
    ring
  rw [key] at hb
  exact hb

end Cubic

namespace Trial

variable (r : Trial)

/-- The fixed slot w is the last one written in the derivative of Ψ. -/
def cubic (T : E3 → E3 → E3 → E3 → ℝ) : Cubic :=
  ⟨fun j => ↑(T (r.x j) (r.N j) (r.N j) (r.N j)),
   fun j => ↑(T (r.x j) (r.N j) (r.N j) (r.L j)),
   fun j => ↑(T (r.x j) (r.N j) (r.L j) (r.L j)),
   fun j => ↑(T (r.x j) (r.L j) (r.L j) (r.L j))⟩

def d3 (Ψ : E3 → ℝ) (x u v w : E3) :=
  fderiv ℝ (fderiv ℝ (fderiv ℝ Ψ)) x u v w

def d4 (Ψ : E3 → ℝ) (x t u v w : E3) :=
  fderiv ℝ (fderiv ℝ (fderiv ℝ (fderiv ℝ Ψ))) x t u v w

def tangentD (f : E3 → ℝ) : Scalar := fun j => ↑(fderiv ℝ f (r.x j) (r.L j))

structure Differentiated (Ψ J : E3 → ℝ) (L : E3 → E3) (s l a : Scalar) : Prop where
  first : (r.cubic (d3 Ψ)).Rows s l a (r.y r.N) r.z (r.normalD J) (r.tangentD J)
  second : ∀ g : Scalar, s =O[atTop] g → r.y r.N =O[atTop] g → r.z =O[atTop] g →
    r.normalD J =O[atTop] g →
    (r.cubic (fun x => d4 Ψ x (L x))).Rows g l a (r.m r.N) (r.m r.L)
      (r.mixedD J r.N) (r.mixedD J r.L)

theorem Differentiated.trace {r : Trial} {Ψ J : E3 → ℝ} {L : E3 → E3} {s l a : Scalar}
    (h : r.Differentiated Ψ J L s l a) (hl : l =O[atTop] (1 : Scalar))
    (hb : (l * a) =O[atTop] (1 : Scalar)) (hu : (1 : Scalar) =O[atTop] (l * a))
    (hj : r.tangentD J = 0) : r.TraceBounds J s (l * a) := by
  refine ⟨hb, hu, ?_, fun g hs hn ht hj' => Cubic.traceRows hl (h.second g hs hn ht hj')⟩
  have he := Cubic.traceRows hl h.first
  rw [hj, mul_zero, add_zero] at he
  exact he

end Trial

namespace Background

theorem Critical.current_zero {b : Background} {W : Set E3} {p : ℕ → E3}
    (h : b.Critical W p) (hw : b.Ready W) (v : Amplitudes) :
    (b.trial p v).tangentD (current b.B b.Φ) = 0 := by
  funext j
  have he := h.level j
  rw [fderiv_eq_inner_gradient, b.core.extended.regular.speed _ (h.memU hw j),
    real_inner_smul_left] at he
  have hs := (mul_eq_zero.mp he).resolve_left (h.speed j)
  rw [← fderiv_eq_inner_gradient] at hs
  have hh := current_tangent b.fill b.core (h.memU hw j) (h.speed j) hs
  rw [h.strength, mul_zero] at hh
  change (fderiv ℝ (current b.B b.Φ) (p j) (binormal b.B (p j)) : ℂ) = 0
  rw [hh, Complex.ofReal_zero]

end Background

end

end QS.CoreZero
