module

public import QS.Statements.QZeroJets
import Mathlib.Analysis.Calculus.Deriv.Star
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Topology.Separation.Connected
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! For K″ = hK with real h, the two solutions K and K̄ are independent as soon
as Im(K̄ g) ≠ 0. Their Wronskians give constant coefficients for g in this basis.
The projective coordinate K̄/K has nonzero derivative everywhere on the interval. -/

public section

namespace QS.QZeroOscillator

open scoped ComplexConjugate Topology
open Set

private theorem wronskian {a b h : ℝ} {f p y q : ℝ → ℂ}
    (hf : ∀ s ∈ Ioo a b, HasDerivAt f (p s) s ∧ HasDerivAt p ((h : ℂ)*f s) s)
    (hy : ∀ s ∈ Ioo a b, HasDerivAt y (q s) s ∧ HasDerivAt q ((h : ℂ)*y s) s) :
    ∃ d : ℂ, ∀ s ∈ Ioo a b, f s*q s-y s*p s = d := by
  let w := fun s => f s*q s-y s*p s
  have dw (s) (hs : s ∈ Ioo a b) : HasDerivAt w 0 s := by
    obtain ⟨df, dp⟩ := hf s hs
    obtain ⟨dy, dq⟩ := hy s hs
    convert (df.mul dq).sub (dy.mul dp) using 1
    ring
  exact isOpen_Ioo.exists_is_const_of_deriv_eq_zero (f := w) isPreconnected_Ioo
    (fun s hs => (dw s hs).differentiableAt.differentiableWithinAt) (fun s hs => (dw s hs).deriv)

private theorem determinant_ne {K g : ℂ} (h : (conj K*g).im ≠ 0) : K*conj g-conj K*g ≠ 0 := by
  intro he
  have e := congrArg Complex.im he
  simp only [Complex.sub_im,Complex.mul_im,Complex.conj_im,Complex.conj_re,Complex.zero_im] at e h
  apply h
  linear_combination -e/2

theorem basis {K g : ℝ → ℂ} {a b h s₀ : ℝ} (hs₀ : s₀ ∈ Ioo a b)
    (ode : ∀ s ∈ Ioo a b, HasDerivAt K (g s) s ∧ HasDerivAt g ((h : ℂ)*K s) s)
    (imag : ∀ s ∈ Ioo a b, (conj (K s)*g s).im ≠ 0) :
    ∃ A B d : ℂ, conj A = -A ∧ d ≠ 0 ∧ (h : ℂ) = A^2 + B*conj B ∧
      ∀ s ∈ Ioo a b, K s*conj (g s)-conj (K s)*g s = d ∧ g s = A*K s + B*conj (K s) := by
  let Kb := fun s => conj (K s)
  let gb := fun s => conj (g s)
  have bar (s) (hs : s ∈ Ioo a b) : HasDerivAt Kb (gb s) s ∧ HasDerivAt gb ((h : ℂ)*Kb s) s := by
    refine ⟨(ode s hs).1.star, ?_⟩
    have hb : HasDerivAt gb (conj ((h : ℂ)*K s)) s := (ode s hs).2.star
    simpa only [map_mul,Complex.conj_ofReal] using hb
  have shift (s) (hs : s ∈ Ioo a b) :
      HasDerivAt g ((h : ℂ)*K s) s ∧ HasDerivAt (fun r => (h : ℂ)*K r) ((h : ℂ)*g s) s :=
    ⟨(ode s hs).2, (ode s hs).1.const_mul _⟩
  obtain ⟨d,hd⟩ := wronskian ode bar
  obtain ⟨E,hE⟩ := wronskian shift bar
  obtain ⟨L,hL⟩ := wronskian ode shift
  have nd : d ≠ 0 := (hd s₀ hs₀) ▸ determinant_ne (imag s₀ hs₀)
  have bd : conj d = -d := by
    rw [← hd s₀ hs₀]
    simp [Kb, gb, map_sub, map_mul]
  have bE : conj E = E := by
    rw [← hE s₀ hs₀]
    simp [Kb, gb, map_sub, map_mul]; ring
  let A := E/d
  let B := L/d
  have bA : conj A = -A := by simp [A, map_div₀, bE, bd, div_neg]
  have slope (s) (hs : s ∈ Ioo a b) : g s = A*K s + B*Kb s := by
    dsimp only [A,B]
    field_simp [nd]
    rw [← hd s hs, ← hE s hs, ← hL s hs]
    ring
  refine ⟨A,B,d,bA,nd,?_,fun s hs => ⟨hd s hs,slope s hs⟩⟩
  have barSlope : gb s₀ = -A*Kb s₀ + conj B*K s₀ := by
    simpa only [gb,Kb,map_add,map_mul,bA,RingHomCompTriple.comp_apply,RingHom.id_apply] using
      congrArg conj (slope s₀ hs₀)
  have dk : HasDerivAt (fun s => A*K s + B*Kb s) (A*g s₀ + B*gb s₀) s₀ :=
    ((ode s₀ hs₀).1.const_mul A).add ((bar s₀ hs₀).1.const_mul B)
  have dg := (ode s₀ hs₀).2.unique (dk.congr_of_eventuallyEq
    (Filter.eventuallyEq_of_mem (isOpen_Ioo.mem_nhds hs₀) slope))
  have kn : K s₀ ≠ 0 := by
    intro hn
    exact imag s₀ hs₀ (by simp [hn])
  apply mul_right_cancel₀ kn
  rw [dg, slope s₀ hs₀, barSlope]
  ring

theorem phase_infinite {K g : ℝ → ℂ} {a b s₀ : ℝ} {d : ℂ} (hs₀ : s₀ ∈ Ioo a b)
    (der : ∀ s ∈ Ioo a b, HasDerivAt K (g s) s) (kn : ∀ s ∈ Ioo a b, K s ≠ 0)
    (det : ∀ s ∈ Ioo a b, K s*conj (g s)-conj (K s)*g s = d) (nd : d ≠ 0) :
    ((fun s => conj (K s)/K s) '' Ioo a b).Infinite := by
  let z := fun s => conj (K s)/K s
  have dz (s) (hs : s ∈ Ioo a b) : HasDerivAt z (d/(K s)^2) s := by
    have hk := der s hs
    have hb : HasDerivAt (fun r => conj (K r)) (conj (g s)) s := hk.star
    convert hb.div hk (kn s hs) using 1
    rw [← det s hs]
    ring
  apply (isPreconnected_Ioo.image z (fun s hs => (dz s hs).continuousAt.continuousWithinAt)).infinite_of_nontrivial
  by_contra! single
  have hconst : z =ᶠ[𝓝 s₀] (fun _ => z s₀) :=
    Filter.eventuallyEq_of_mem (isOpen_Ioo.mem_nhds hs₀) fun s hs =>
      single (mem_image_of_mem _ hs) (mem_image_of_mem _ hs₀)
  exact div_ne_zero nd (pow_ne_zero _ (kn s₀ hs₀))
    ((dz s₀ hs₀).unique ((hasDerivAt_const s₀ (z s₀)).congr_of_eventuallyEq hconst))

end QS.QZeroOscillator
