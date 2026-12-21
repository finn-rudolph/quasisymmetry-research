module

public import Mathlib.Algebra.Group.Hom.Defs
public import Mathlib.Algebra.Ring.Defs
public import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Lane M310, B4.5 sub-companion R, layer A: the rows (4) with forcing and their consequences
A1–A5 (the constraint (6), `P e`, `X e`, `P s`, `P r`, `P w`), as exact identities in a commutative
ring with two derivations. Source: M288 `rows_identities.md` §2 and its generated file
`swarm/M288/lean/FlatRows.lean` (commit 522e188, compiled by the M288 referee; see M288 REVIEW),
here as a module of the pressure package with unchanged statements and proofs.
Names follow `QS.Meridian.High.Data` (ZeroJoinHighSystem); the variables are unscaled, `D = i n`
is a field of `Data`, and the rows carry forcing terms `φ₁..φ₄, φh`. -/

@[expose] public section

namespace QS.FlatRows

/-- Coefficients of the rows (4). -/
structure Data (R : Type) where
  c : R
  ci : R
  δ : R
  B : R
  A : R
  H : R
  κ : R
  m : R
  α : R
  β : R
  f : R
  py : R
  pd : R
  pu : R
  bar : R
  jy : R
  jd : R
  ju : R
  ly : R
  ld : R
  lu : R
  D : R

/-- T, X are derivations; P = T + ω D on modes, so P (a*b) = T a*b + a*P b. `comm` is (Br). -/
structure Frame {R : Type} [CommRing R] (g : Data R) where
  T : R →+ R
  X : R →+ R
  P : R →+ R
  Tmul : ∀ a b, T (a*b) = T a*b + a*T b
  Xmul : ∀ a b, X (a*b) = X a*b + a*X b
  Pmul : ∀ a b, P (a*b) = T a*b + a*P b
  TD : T g.D = 0
  XD : X g.D = 0
  comm : ∀ x, X (P x) = P (X x) + g.κ*P x + g.m*g.D*x
  inv : g.c*g.ci = 1
  jd : T g.c = -g.jd
  defect : T g.δ = g.α*g.δ - g.c*g.H
  ta : T g.A = 0
  bar : g.pu = g.A*g.bar

structure State (R : Type) where
  y : R
  d : R
  u : R
  e : R
  s : R
  h : R
  w : R
  r : R
  φ₁ : R
  φ₂ : R
  φ₃ : R
  φ₄ : R
  φh : R

variable {R : Type} [CommRing R] {g : Data R}

/-- The rows (4) with forcing, and the definitions of e, s, w, r. -/
structure Rows (p : Frame g) (z : State R) : Prop where
  Py : p.P z.y = z.φ₁ + g.α*z.y + g.β*z.d + g.A*g.H*g.c*z.u
  Pu : p.P z.u = z.φ₂ + g.pd*z.d + g.pu*z.u + g.py*z.y + g.B*g.D*z.y
  Xy : p.X z.y = z.φ₃ + g.c*z.e + g.jd*z.d + g.δ*z.h + g.ju*z.u + g.jy*z.y
  Xd : p.X z.d = z.φ₄ + g.ld*z.d + g.lu*z.u + g.ly*z.y + g.D*g.f*z.u
  Pd : p.P z.d = z.e
  Xu : p.X z.u = z.s + g.c*g.B*g.D*z.d
  Ph : p.P z.h = z.φh
  w : z.w = p.X z.h + g.A*p.X z.s
  r : z.r = g.A*p.X z.h

namespace Frame

variable (p : Frame g)

theorem X_one : p.X 1 = 0 := by
  have h := p.Xmul 1 1
  simp only [mul_one, one_mul] at h
  linear_combination -h

theorem T_one : p.T 1 = 0 := by
  have h := p.Tmul 1 1
  simp only [mul_one, one_mul] at h
  linear_combination -h

theorem Xci : p.X g.ci = -(g.ci*g.ci*p.X g.c) := by
  have h := congrArg p.X p.inv
  rw [p.Xmul, p.X_one] at h
  linear_combination g.ci*h - (p.X g.ci)*p.inv

theorem Tci : p.T g.ci = g.ci*g.ci*g.jd := by
  have h := congrArg p.T p.inv
  rw [p.Tmul, p.T_one, p.jd] at h
  linear_combination g.ci*h - (p.T g.ci)*p.inv

end Frame

namespace Rows

variable {p : Frame g} {z : State R} (q : Rows p z)
include q

/-- A1, form c * P e. -/
theorem cPe : g.c*p.P z.e =
      (p.X z.φ₁) - (p.P z.φ₃) + (p.X g.α)*z.y + (p.X g.β)*z.d + g.α*z.φ₃ + g.β*z.φ₄ - (p.T g.jd)*z.d -
      (p.T g.ju)*z.u - (p.T g.jy)*z.y - g.δ*z.φh - g.ju*z.φ₂ - g.jy*z.φ₁ - g.κ*z.φ₁ + g.H*g.c*z.h +
      g.α*g.c*z.e + g.α*g.jd*z.d + g.α*g.ju*z.u + g.β*g.ld*z.d + g.β*g.lu*z.u + g.β*g.ly*z.y - g.D*g.m*z.y
      - g.α*g.κ*z.y - g.β*g.jy*z.d - g.β*g.κ*z.d - g.ju*g.pd*z.d - g.ju*g.pu*z.u - g.ju*g.py*z.y +
      g.A*g.H*(p.X g.c)*z.u + g.A*g.H*g.c*z.s + g.A*g.c*(p.X g.H)*z.u + g.D*g.β*g.f*z.u + g.H*g.c*(p.X
      g.A)*z.u - g.B*g.D*g.ju*z.y - g.A*g.H*g.c*g.jy*z.u - g.A*g.H*g.c*g.κ*z.u + g.A*g.B*g.D*g.H*g.c^2*z.d := by
  have h := p.comm z.y
  rw [q.Py, q.Xy] at h
  simp only [map_add, p.Xmul, p.Pmul, p.jd, p.defect] at h
  linear_combination
    (-1)*h + (g.α)*q.Xy + (g.β)*q.Xd + (g.A*g.H*g.c)*q.Xu + (-g.jy)*q.Py + (-g.ju)*q.Pu + (-g.jd)*q.Pd +
    (-g.δ)*q.Ph

/-- A1: P e = J D u + γ B D d + M D y + α e + A H s + H h + ci (ε_y y + ε_d d + ε_u u + S_e). -/
theorem Pe : p.P z.e =
      g.H*z.h + g.ci*(p.X z.φ₁) + g.α*z.e - g.ci*(p.P z.φ₃) + g.A*g.H*z.s + g.A*(p.X g.H)*z.u + g.H*(p.X
      g.A)*z.u + g.ci*(p.X g.α)*z.y + g.ci*(p.X g.β)*z.d + g.α*g.ci*z.φ₃ + g.β*g.ci*z.φ₄ - g.ci*(p.T
      g.jd)*z.d - g.ci*(p.T g.ju)*z.u - g.ci*(p.T g.jy)*z.y - g.ci*g.δ*z.φh - g.ci*g.ju*z.φ₂ -
      g.ci*g.jy*z.φ₁ - g.ci*g.κ*z.φ₁ + g.α*g.ci*g.jd*z.d + g.α*g.ci*g.ju*z.u + g.β*g.ci*g.ld*z.d +
      g.β*g.ci*g.lu*z.u + g.β*g.ci*g.ly*z.y - g.A*g.H*g.jy*z.u - g.A*g.H*g.κ*z.u - g.D*g.ci*g.m*z.y -
      g.α*g.ci*g.κ*z.y - g.β*g.ci*g.jy*z.d - g.β*g.ci*g.κ*z.d - g.ci*g.ju*g.pd*z.d - g.ci*g.ju*g.pu*z.u -
      g.ci*g.ju*g.py*z.y + g.A*g.H*g.ci*(p.X g.c)*z.u + g.D*g.β*g.ci*g.f*z.u - g.B*g.D*g.ci*g.ju*z.y +
      g.A*g.B*g.D*g.H*g.c*z.d := by
  linear_combination
    (g.ci)*cPe q + (-(p.P z.e) + g.H*z.h + g.α*z.e + g.A*g.H*z.s + g.A*(p.X g.H)*z.u + g.H*(p.X g.A)*z.u
    - g.A*g.H*g.jy*z.u - g.A*g.H*g.κ*z.u + g.A*g.B*g.D*g.H*g.c*z.d)*p.inv

/-- A2: X e = f B D² y + D ((f py + lu B) y + U₁ d + U₂ u) + ν_y y + ν_d d + ν_u u + (ld + κ) e + S_x. -/
theorem Xe : p.X z.e =
      (p.P z.φ₄) + (p.T g.ld)*z.d + (p.T g.lu)*z.u + (p.T g.ly)*z.y + g.κ*z.e + g.ld*z.e + g.lu*z.φ₂ +
      g.ly*z.φ₁ + g.D*(p.T g.f)*z.u + g.D*g.m*z.d + g.D*g.f*z.φ₂ + g.α*g.ly*z.y + g.β*g.ly*z.d +
      g.lu*g.pd*z.d + g.lu*g.pu*z.u + g.lu*g.py*z.y + g.B*g.D*g.lu*z.y + g.B*g.D*g.D*g.f*z.y +
      g.D*g.f*g.pd*z.d + g.D*g.f*g.pu*z.u + g.D*g.f*g.py*z.y + g.A*g.H*g.c*g.ly*z.u := by
  have h := p.comm z.d
  rw [q.Pd, q.Xd] at h
  simp only [map_add, p.Pmul, p.Tmul, p.TD] at h
  linear_combination
    (1)*h + (g.ly)*q.Py + (g.lu + g.D*g.f)*q.Pu + (g.ld)*q.Pd

/-- A3: P s = D (Y_s y + C_d d + V₁ u + I h) + ς_y y + ς_d d + ς_u u + py c e + pu s + py δ h + S_s. -/
theorem Ps : p.P z.s =
      (p.X z.φ₂) + (p.X g.pd)*z.d + (p.X g.pu)*z.u + (p.X g.py)*z.y + g.pd*z.φ₄ + g.py*z.φ₃ + g.pu*z.s -
      g.κ*z.φ₂ + g.B*g.D*z.φ₃ + g.D*(p.X g.B)*z.y + g.c*g.py*z.e + g.jd*g.py*z.d + g.ld*g.pd*z.d +
      g.δ*g.py*z.h + g.ju*g.py*z.u + g.jy*g.py*z.y + g.lu*g.pd*z.u + g.ly*g.pd*z.y - g.D*g.m*z.u -
      g.κ*g.pd*z.d - g.κ*g.pu*z.u - g.κ*g.py*z.y + g.B*g.D*g.δ*z.h + g.B*g.D*g.ju*z.u + g.B*g.D*g.jy*z.y +
      g.D*g.f*g.pd*z.u - g.B*g.D*g.κ*z.y - g.D*g.c*(p.T g.B)*z.d + g.B*g.D*g.jd*z.d + g.B*g.D*g.jd*z.d +
      g.B*g.D*g.c*g.pu*z.d := by
  have h := p.comm z.u
  rw [q.Pu, q.Xu] at h
  simp only [map_add, p.Xmul, p.Pmul, p.Tmul, p.TD, p.XD, p.jd] at h
  linear_combination
    (-1)*h + (g.py + g.B*g.D)*q.Xy + (g.pd)*q.Xd + (g.pu)*q.Xu + (-g.B*g.D*g.c)*q.Pd

/-- A4, the constraint (6): H w + Σ k_x x + S_0 = 0, every coefficient explicit. No r, no inverse of A. -/
theorem constraint :
      -(p.P (p.P z.φ₄)) + g.H*z.w + g.α*(p.P z.φ₄) + (p.X g.H)*z.h + g.ci*(p.X (p.X z.φ₁)) - g.ly*(p.P
      z.φ₁) - g.lu*(p.P z.φ₂) - (p.T (p.T g.ld))*z.d - (p.T (p.T g.lu))*z.u - (p.T (p.T g.ly))*z.y - (p.T
      g.jy)*z.e - (p.T g.κ)*z.e - g.ci*(p.X (p.P z.φ₃)) - 2*(p.T g.ld)*z.e - 2*(p.T g.lu)*z.φ₂ - 2*(p.T
      g.ly)*z.φ₁ + 2*(p.X g.α)*z.e + g.A*(p.X (p.X g.H))*z.u + g.H*(p.X (p.X g.A))*z.u + g.ci^2*(p.X
      g.c)*(p.P z.φ₃) + g.ci*g.ld*(p.P z.φ₃) + g.α*(p.T g.ld)*z.d + g.α*(p.T g.lu)*z.u + g.ci*(p.X (p.X
      g.α))*z.y + g.ci*(p.X (p.X g.β))*z.d + g.α*g.ci*(p.X z.φ₃) + g.β*g.ci*(p.X z.φ₄) + g.α*g.lu*z.φ₂ -
      g.D*g.f*(p.P z.φ₂) - g.D*(p.T (p.T g.f))*z.u - g.D*(p.T g.m)*z.d - g.H*g.ld*z.h - g.ly*(p.T g.α)*z.y
      - g.ly*(p.T g.β)*z.d - g.ci*(p.T g.jd)*z.φ₄ - g.ci*(p.T g.ju)*z.s - g.ci*(p.T g.jy)*z.φ₃ - g.α*(p.T
      g.ly)*z.y - g.lu*(p.T g.pd)*z.d - g.lu*(p.T g.pu)*z.u - g.lu*(p.T g.py)*z.y - g.ci*(p.X (p.T
      g.jd))*z.d - g.ci*(p.X (p.T g.ju))*z.u - g.ci*(p.X (p.T g.jy))*z.y - g.ci^2*(p.X g.c)*(p.X z.φ₁) -
      g.ci*(p.X g.δ)*z.φh - g.ci*(p.X g.ju)*z.φ₂ - g.ci*(p.X g.jy)*z.φ₁ - g.ci*(p.X g.κ)*z.φ₁ -
      g.ci*g.jy*(p.X z.φ₁) - g.ci*g.ld*(p.X z.φ₁) - g.ci*g.ju*(p.X z.φ₂) - g.ci*g.δ*(p.X z.φh) -
      g.ju*g.py*z.e - g.lu*g.pd*z.e - g.lu*g.py*z.φ₁ - g.lu*g.pu*z.φ₂ - g.lu*g.pu^2*z.u - 3*g.D*g.m*z.e -
      3*g.ci*g.κ*(p.X z.φ₁) - 2*g.D*(p.T g.f)*z.φ₂ - 2*g.H*g.κ*z.h - 2*g.pd*(p.T g.lu)*z.d - 2*g.pu*(p.T
      g.lu)*z.u - 2*g.py*(p.T g.lu)*z.y - 2*g.β*(p.T g.ly)*z.d - 2*g.α*g.κ*z.e + 2*g.A*(p.X g.H)*z.s +
      2*g.H*(p.X g.A)*z.s + 2*g.ci*g.κ*(p.P z.φ₃) + 2*(p.X g.A)*(p.X g.H)*z.u + 2*g.ci*(p.X g.α)*z.φ₃ +
      2*g.ci*(p.X g.β)*z.φ₄ + 2*g.ci*g.κ^2*z.φ₁ + g.D*g.α*(p.T g.f)*z.u + g.D*g.α*g.m*z.d +
      g.D*g.α*g.f*z.φ₂ + g.ci^2*(p.T g.jd)*(p.X g.c)*z.d + g.ci^2*(p.T g.ju)*(p.X g.c)*z.u +
      g.ci*g.ld*(p.T g.ju)*z.u + g.ci^2*(p.T g.jy)*(p.X g.c)*z.y + g.ci*g.ld*(p.T g.jy)*z.y +
      g.ci*g.δ*(p.X g.α)*z.h + g.ci*g.jy*(p.X g.α)*z.y + g.ci*g.ld*(p.X g.β)*z.d + g.ci^2*g.δ*(p.X
      g.c)*z.φh + g.ci^2*g.ju*(p.X g.c)*z.φ₂ + g.ci^2*g.jy*(p.X g.c)*z.φ₁ + g.ci^2*g.κ*(p.X g.c)*z.φ₁ +
      g.α*g.ci*(p.X g.jd)*z.d + g.α*g.ci*(p.X g.ju)*z.u + g.β*g.ci*(p.X g.ld)*z.d + g.β*g.ci*(p.X
      g.lu)*z.u + g.β*g.ci*(p.X g.ly)*z.y + g.α*g.ci*g.jd*z.φ₄ + g.α*g.ci*g.ju*z.s + g.α*g.lu*g.pd*z.d +
      g.α*g.lu*g.pu*z.u + g.β*g.ci*g.lu*z.s + g.β*g.ci*g.ly*z.φ₃ + g.ci*g.δ*g.ld*z.φh +
      g.ci*g.ju*g.ld*z.φ₂ + g.ci*g.jy*g.ld*z.φ₁ + g.ci*g.κ*g.ld*z.φ₁ - g.A*g.H*(p.X g.jy)*z.u -
      g.A*g.H*(p.X g.κ)*z.u - g.A*g.H*g.jy*z.s - g.A*g.H*g.ld*z.s - g.A*g.jy*(p.X g.H)*z.u - g.A*g.ld*(p.X
      g.H)*z.u - g.B*g.D*(p.T g.ju)*z.d - g.B*g.D*g.ju*z.e - g.B*g.D*g.lu*z.φ₁ - g.B*g.D^2*g.f*z.φ₁ -
      g.D*g.lu*(p.T g.B)*z.y - g.D*g.f*(p.T g.pd)*z.d - g.D*g.f*(p.T g.pu)*z.u - g.D*g.f*(p.T g.py)*z.y -
      g.D*g.ci*(p.X g.m)*z.y - g.D*g.ci*g.m*z.φ₃ - g.D*g.f*g.pd*z.e - g.D*g.f*g.py*z.φ₁ -
      g.D*g.f*g.pu*z.φ₂ - g.D*g.f*g.pu^2*z.u - g.H*g.jy*(p.X g.A)*z.u - g.H*g.ld*(p.X g.A)*z.u -
      g.D^2*g.f*(p.T g.B)*z.y - g.ci*g.lu*(p.T g.jd)*z.u - g.ci*g.ly*(p.T g.jd)*z.y - g.ci*g.jd*(p.T
      g.jy)*z.d - g.ci*g.δ*(p.T g.jy)*z.h - g.ci*g.ju*(p.T g.jy)*z.u - g.ci*g.jy*(p.T g.jy)*z.y -
      g.ci^2*(p.X g.α)*(p.X g.c)*z.y - g.ci*g.ld*(p.X g.α)*z.y - g.ci^2*(p.X g.β)*(p.X g.c)*z.d -
      g.ci*g.jy*(p.X g.β)*z.d - g.α*g.ci^2*(p.X g.c)*z.φ₃ - g.β*g.ci^2*(p.X g.c)*z.φ₄ - g.ci*g.pd*(p.X
      g.ju)*z.d - g.ci*g.pu*(p.X g.ju)*z.u - g.ci*g.py*(p.X g.ju)*z.y - g.β*g.ci*(p.X g.jy)*z.d -
      g.α*g.ci*(p.X g.κ)*z.y - g.β*g.ci*(p.X g.κ)*z.d - g.ci*g.ju*(p.X g.pd)*z.d - g.ci*g.ju*(p.X
      g.pu)*z.u - g.ci*g.ju*(p.X g.py)*z.y - g.α*g.ci*g.ld*z.φ₃ - g.β*g.ci*g.jy*z.φ₄ - g.β*g.lu*g.py*z.d -
      g.ci*g.ju*g.pd*z.φ₄ - g.ci*g.ju*g.py*z.φ₃ - g.ci*g.ju*g.pu*z.s - g.ci*g.ju^2*g.py*z.u -
      g.lu*g.pd*g.pu*z.d - g.lu*g.pu*g.py*z.y - 3*g.A*g.H*g.κ*z.s - 3*g.A*g.κ*(p.X g.H)*z.u -
      3*g.H*g.κ*(p.X g.A)*z.u - 3*g.ci*g.κ*(p.X g.α)*z.y - 3*g.ci*g.κ*(p.X g.β)*z.d - 3*g.α*g.ci*g.κ*z.φ₃
      - 3*g.β*g.ci*g.κ*z.φ₄ - 2*g.B*g.D*(p.T g.lu)*z.y - 2*g.B*g.D^2*(p.T g.f)*z.y - 2*g.D*g.pd*(p.T
      g.f)*z.d - 2*g.D*g.pu*(p.T g.f)*z.u - 2*g.D*g.py*(p.T g.f)*z.y + 2*g.A*g.H*g.κ^2*z.u +
      2*g.ci*g.κ*(p.T g.jd)*z.d + 2*g.ci*g.κ*(p.T g.ju)*z.u + 2*g.ci*g.κ*(p.T g.jy)*z.y + 2*g.ci*g.jd*(p.X
      g.α)*z.d + 2*g.ci*g.ju*(p.X g.α)*z.u + 2*g.ci*g.lu*(p.X g.β)*z.u + 2*g.ci*g.ly*(p.X g.β)*z.y +
      2*g.α*g.ci*g.κ^2*z.y + 2*g.β*g.ci*g.κ^2*z.d + 2*g.ci*g.δ*g.κ*z.φh + 2*g.ci*g.ju*g.κ*z.φ₂ +
      2*g.ci*g.jy*g.κ*z.φ₁ + g.A*g.H*g.ci*(p.X (p.X g.c))*z.u + g.A*g.H*g.ci*(p.X g.c)*z.s +
      g.A*g.H*g.jd*g.ly*z.u + g.A*g.H*g.jy*g.ld*z.u + g.A*g.H*g.κ*g.ld*z.u + g.A*g.ci*(p.X g.H)*(p.X
      g.c)*z.u + g.B*g.D*g.α*g.ju*z.d + g.D*g.ci^2*g.m*(p.X g.c)*z.y + g.D*g.β*g.ci*(p.X g.f)*z.u +
      g.D*g.α*g.f*g.pd*z.d + g.D*g.α*g.f*g.pu*z.u + g.D*g.β*g.ci*g.f*z.s + g.D*g.ci*g.ld*g.m*z.y +
      g.H*g.ci*(p.X g.A)*(p.X g.c)*z.u + g.α*g.ci^2*g.κ*(p.X g.c)*z.y + g.β*g.ci^2*g.jy*(p.X g.c)*z.d +
      g.β*g.ci^2*g.κ*(p.X g.c)*z.d + g.ci^2*g.ju*g.pd*(p.X g.c)*z.d + g.ci^2*g.ju*g.pu*(p.X g.c)*z.u +
      g.ci^2*g.ju*g.py*(p.X g.c)*z.y + g.α*g.ci*g.jd*g.lu*z.u + g.α*g.ci*g.jd*g.ly*z.y +
      g.α*g.ci*g.κ*g.ld*z.y + g.β*g.ci*g.jd*g.ly*z.d + g.β*g.ci*g.δ*g.ly*z.h + g.β*g.ci*g.ju*g.ly*z.u +
      g.ci*g.ju*g.ld*g.pu*z.u + g.ci*g.ju*g.ld*g.py*z.y - g.A*g.H*g.c*g.ly*z.φ₂ - g.A*g.H*g.ci^2*(p.X
      g.c)^2*z.u - g.A*g.c*g.ly*(p.T g.H)*z.u - g.B*g.D*g.ci*(p.X g.ju)*z.y - g.B*g.D*g.ci*g.ju*z.φ₃ -
      g.B*g.D*g.ci*g.ju^2*z.u - g.B*g.D*g.ju*g.pu*z.d - g.B*g.D*g.lu*g.pu*z.y - g.B*g.D^2*g.f*g.pu*z.y -
      g.D*g.ci*g.f*(p.T g.jd)*z.u - g.D*g.ci*g.ju*(p.X g.B)*z.y - g.D*g.β*g.f*g.py*z.d -
      g.D*g.ci*g.jd*g.m*z.d - g.D*g.ci*g.δ*g.m*z.h - g.D*g.ci*g.ju*g.m*z.u - g.D*g.ci*g.jy*g.m*z.y -
      g.D*g.f*g.pd*g.pu*z.d - g.D*g.f*g.pu*g.py*z.y - g.α*g.ci^2*g.jd*(p.X g.c)*z.d - g.α*g.ci^2*g.ju*(p.X
      g.c)*z.u - g.β*g.ci^2*g.ld*(p.X g.c)*z.d - g.β*g.ci^2*g.lu*(p.X g.c)*z.u - g.β*g.ci^2*g.ly*(p.X
      g.c)*z.y - g.α*g.ci*g.δ*g.κ*z.h - g.α*g.ci*g.ju*g.ld*z.u - g.α*g.ci*g.jy*g.κ*z.y -
      g.β*g.ci*g.jy*g.lu*z.u - g.ci*g.jd*g.ju*g.py*z.d - g.ci*g.δ*g.ju*g.py*z.h - g.ci*g.ju*g.jy*g.py*z.y
      - g.ci*g.ju*g.lu*g.pd*z.u - g.ci*g.ju*g.ly*g.pd*z.y - 3*g.α*g.ci*g.jd*g.κ*z.d -
      3*g.α*g.ci*g.ju*g.κ*z.u - 3*g.β*g.ci*g.κ*g.lu*z.u - 3*g.β*g.ci*g.κ*g.ly*z.y - 2*g.A*g.H*g.c*(p.T
      g.ly)*z.u - 2*g.β*g.ci*g.κ*g.ld*z.d + 2*g.A*g.H*g.jy*g.κ*z.u + 2*g.D*g.ci*g.f*(p.X g.β)*z.u +
      2*g.D*g.ci*g.κ*g.m*z.y + 2*g.β*g.ci*g.jy*g.κ*z.d + 2*g.ci*g.ju*g.κ*g.pd*z.d +
      2*g.ci*g.ju*g.κ*g.pu*z.u + 2*g.ci*g.ju*g.κ*g.py*z.y + g.A*g.B*g.D*g.H*g.c*z.φ₄ +
      g.A*g.D*g.H*g.c*(p.X g.B)*z.d + g.B*g.D*g.ci^2*g.ju*(p.X g.c)*z.y + g.B*g.D*g.ci*g.ju*g.ld*z.y +
      g.D*g.α*g.ci*g.f*g.jd*z.u - g.A*g.H*g.ci*g.ld*(p.X g.c)*z.u - g.A*g.H*g.c*g.ly*g.pd*z.d -
      g.A*g.H*g.c*g.lu*g.py*z.u - g.A*g.H*g.c*g.ly*g.pu*z.u - g.A*g.H*g.c*g.ly*g.py*z.y -
      g.B*g.D*g.ci*g.jd*g.ju*z.d - g.B*g.D*g.ci*g.δ*g.ju*z.h - g.B*g.D*g.ci*g.ju*g.jy*z.y -
      g.D*g.β*g.ci^2*g.f*(p.X g.c)*z.u - g.D*g.β*g.ci*g.f*g.jy*z.u - g.D*g.ci*g.f*g.ju*g.pd*z.u -
      3*g.D*g.β*g.ci*g.f*g.κ*z.u - 2*g.A*g.H*g.ci*g.κ*(p.X g.c)*z.u + 2*g.A*g.B*g.D*g.H*(p.X g.c)*z.d +
      2*g.A*g.B*g.D*g.c*(p.X g.H)*z.d + 2*g.B*g.D*g.H*g.c*(p.X g.A)*z.d + 2*g.B*g.D*g.ci*g.ju*g.κ*z.y -
      g.A*g.B*g.D*g.H*g.c*g.jy*z.d - g.A*g.D*g.H*g.c*g.f*g.py*z.u - 3*g.A*g.B*g.D*g.H*g.c*g.κ*z.d = 0 := by
  have h := p.comm z.e
  rw [q.Pe, q.Xe] at h
  simp only [map_add, map_sub, p.Xmul, p.Pmul, p.Tmul, p.TD, p.XD, p.jd, p.ta, p.Xci] at h
  linear_combination
    (1)*h + (g.κ + g.ld)*Pe q + (-g.α)*Xe q + (g.ci*(p.T g.jy) - g.ci*(p.X g.α) + g.D*g.ci*g.m +
    g.α*g.ci*g.κ + g.ci*g.ju*g.py - g.β*g.ci*g.ly + g.B*g.D*g.ci*g.ju)*q.Xy + (g.ci*(p.T g.jd) -
    g.ci*(p.X g.β) + g.β*g.ci*g.jy + g.β*g.ci*g.κ + g.ci*g.ju*g.pd - g.α*g.ci*g.jd - g.β*g.ci*g.ld -
    g.A*g.B*g.D*g.H*g.c)*q.Xd + (g.ci*(p.T g.ju) - g.A*(p.X g.H) - g.H*(p.X g.A) + g.A*g.H*g.jy +
    g.A*g.H*g.κ + g.ci*g.ju*g.pu - g.α*g.ci*g.ju - g.β*g.ci*g.lu - g.A*g.H*g.ci*(p.X g.c) -
    g.D*g.β*g.ci*g.f)*q.Xu + ((p.T g.ly) + g.α*g.ly + g.lu*g.py + g.B*g.D*g.lu + g.B*g.D^2*g.f +
    g.D*g.f*g.py)*q.Py + ((p.T g.lu) + g.D*(p.T g.f) + g.lu*g.pu + g.D*g.f*g.pu + g.A*g.H*g.c*g.ly)*q.Pu
    + ((p.T g.ld) + g.D*g.m + g.β*g.ly + g.lu*g.pd + g.D*g.f*g.pd)*q.Pd + (g.H)*q.w + ((p.T g.jy)*z.e -
    (p.X g.α)*z.e + g.D*g.m*z.e + g.α*g.κ*z.e + g.ju*g.py*z.e - g.β*g.ly*z.e + g.B*g.D*(p.T g.ju)*z.d +
    g.B*g.D*g.ju*z.e + g.B*g.D*g.ju*g.pu*z.d - g.B*g.D*g.α*g.ju*z.d - g.B*g.D*g.β*g.lu*z.d -
    g.B*g.D^2*g.β*g.f*z.d - g.A*g.B*g.D*g.H*(p.X g.c)*z.d)*p.inv

/-- A5. -/
theorem Pr : p.P z.r =
      g.A*(p.X z.φh) - g.A*g.κ*z.φh - g.A*g.D*g.m*z.h := by
  have hPr : p.P z.r = g.A*p.P (p.X z.h) := by rw [q.r, p.Pmul, p.ta]; ring
  have hh := p.comm z.h
  rw [q.Ph] at hh
  linear_combination
    (1)*hPr + (-g.A)*hh

/-- A5: P w = pu w + (I D + py δ - bar) r - m D h + A Σ w_x x + S_w. Uses pu = A bar; no inverse of A. -/
theorem Pw : p.P z.w =
      (p.X z.φh) + g.A*(p.X (p.X z.φ₂)) + g.pu*z.w - g.bar*z.r - g.κ*z.φh + g.A*(p.X (p.X g.pd))*z.d +
      g.A*(p.X (p.X g.pu))*z.u + g.A*(p.X (p.X g.py))*z.y + g.A*g.py*(p.X z.φ₃) + g.A*g.pd*(p.X z.φ₄) +
      g.A*g.κ^2*z.φ₂ + g.δ*g.py*z.r - g.A*(p.X g.κ)*z.φ₂ - g.D*g.m*z.h - 2*g.A*g.κ*(p.X z.φ₂) + 2*g.A*(p.X
      g.pd)*z.φ₄ + 2*g.A*(p.X g.pu)*z.s + 2*g.A*(p.X g.py)*z.φ₃ + g.A*g.B*g.D*(p.X z.φ₃) + g.A*g.D*(p.X
      (p.X g.B))*z.y + g.A*g.c*g.py*(p.P z.φ₄) + g.A*g.py*(p.X g.c)*z.e + g.A*g.py*(p.X g.δ)*z.h +
      g.A*g.py*(p.X g.jd)*z.d + g.A*g.py*(p.X g.ju)*z.u + g.A*g.py*(p.X g.jy)*z.y + g.A*g.pd*(p.X
      g.ld)*z.d + g.A*g.pd*(p.X g.lu)*z.u + g.A*g.pd*(p.X g.ly)*z.y + g.A*g.κ^2*g.pd*z.d +
      g.A*g.ld^2*g.pd*z.d + g.A*g.jd*g.py*z.φ₄ + g.A*g.ju*g.py*z.s + g.A*g.jy*g.py*z.φ₃ +
      g.A*g.ld*g.pd*z.φ₄ + g.A*g.lu*g.pd*z.s + g.A*g.ly*g.pd*z.φ₃ + g.A*g.κ^2*g.pu*z.u +
      g.A*g.jy^2*g.py*z.y + g.A*g.κ^2*g.py*z.y + g.B*g.D*g.δ*z.r - g.A*g.D*(p.X g.m)*z.u - g.A*g.pd*(p.X
      g.κ)*z.d - g.A*g.pu*(p.X g.κ)*z.u - g.A*g.py*(p.X g.κ)*z.y - 2*g.A*g.D*g.m*z.s - 2*g.A*g.κ*(p.X
      g.pd)*z.d - 2*g.A*g.κ*(p.X g.pu)*z.u - 2*g.A*g.κ*(p.X g.py)*z.y - 2*g.A*g.κ*g.pd*z.φ₄ -
      2*g.A*g.κ*g.py*z.φ₃ - 2*g.A*g.κ*g.pu*z.s + 2*g.A*g.D*(p.X g.B)*z.φ₃ + 2*g.A*g.ld*(p.X g.pd)*z.d +
      2*g.A*g.lu*(p.X g.pd)*z.u + 2*g.A*g.ly*(p.X g.pd)*z.y + 2*g.A*g.c*(p.X g.py)*z.e + 2*g.A*g.jd*(p.X
      g.py)*z.d + 2*g.A*g.δ*(p.X g.py)*z.h + 2*g.A*g.ju*(p.X g.py)*z.u + 2*g.A*g.jy*(p.X g.py)*z.y +
      g.A*g.B*g.D*(p.X g.δ)*z.h + g.A*g.B*g.D*(p.X g.ju)*z.u + g.A*g.B*g.D*(p.X g.jy)*z.y +
      g.A*g.B*g.D*g.ju*z.s + g.A*g.B*g.D*g.jy*z.φ₃ + g.A*g.B*g.D*g.jy^2*z.y + g.A*g.B*g.D*g.κ^2*z.y +
      g.A*g.D*g.c*(p.X g.B)*z.e + g.A*g.D*g.pd*(p.X g.f)*z.u + g.A*g.D*g.f*g.pd*z.s + g.A*g.D*g.κ*g.m*z.u
      + g.A*g.c*g.py*(p.T g.ld)*z.d + g.A*g.c*g.py*(p.T g.lu)*z.u + g.A*g.c*g.py*(p.T g.ly)*z.y +
      g.A*g.c*g.jy*g.py*z.e + g.A*g.c*g.ld*g.py*z.e + g.A*g.c*g.ly*g.pd*z.e + g.A*g.c*g.lu*g.py*z.φ₂ +
      g.A*g.c*g.lu*g.py^2*z.y + g.A*g.c*g.ly*g.py*z.φ₁ + g.A*g.jd*g.jy*g.py*z.d + g.A*g.jd*g.ld*g.py*z.d +
      g.A*g.jd*g.ly*g.pd*z.d + g.A*g.δ*g.jy*g.py*z.h + g.A*g.δ*g.ly*g.pd*z.h + g.A*g.jd*g.lu*g.py*z.u +
      g.A*g.jd*g.ly*g.py*z.y + g.A*g.ju*g.jy*g.py*z.u + g.A*g.ju*g.ly*g.pd*z.u + g.A*g.jy*g.ly*g.pd*z.y +
      g.A*g.ld*g.lu*g.pd*z.u + g.A*g.ld*g.ly*g.pd*z.y - g.A*g.B*g.D*(p.X g.κ)*z.y - g.A*g.D*(p.T g.B)*(p.X
      g.c)*z.d - g.A*g.D*g.c*(p.T g.B)*z.φ₄ - g.A*g.D*g.c*(p.X (p.T g.B))*z.d - g.A*g.c*g.κ*g.py*z.e -
      2*g.A*g.B*g.D*g.κ*z.φ₃ - 2*g.A*g.D*g.κ*(p.X g.B)*z.y - 2*g.A*g.jd*g.κ*g.py*z.d -
      2*g.A*g.κ*g.ld*g.pd*z.d - 2*g.A*g.δ*g.κ*g.py*z.h - 2*g.A*g.ju*g.κ*g.py*z.u - 2*g.A*g.jy*g.κ*g.py*z.y
      - 2*g.A*g.κ*g.lu*g.pd*z.u - 2*g.A*g.κ*g.ly*g.pd*z.y + 2*g.A*g.B*g.D*(p.X g.jd)*z.d +
      2*g.A*g.B*g.D*g.jd*z.φ₄ + 2*g.A*g.D*g.δ*(p.X g.B)*z.h + 2*g.A*g.D*g.ju*(p.X g.B)*z.u +
      2*g.A*g.D*g.jy*(p.X g.B)*z.y + 2*g.A*g.D*g.f*(p.X g.pd)*z.u + 3*g.A*g.D*g.jd*(p.X g.B)*z.d +
      g.A*g.B*g.D*g.pu*(p.X g.c)*z.d + g.A*g.B*g.D*g.c*g.jy*z.e + g.A*g.B*g.D*g.c*g.pu*z.φ₄ +
      g.A*g.B*g.D*g.jd*g.jy*z.d + g.A*g.B*g.D*g.δ*g.jy*z.h + g.A*g.B*g.D*g.ju*g.jy*z.u +
      g.A*g.D*g.c*g.κ*(p.T g.B)*z.d + g.A*g.D*g.c*g.py*(p.T g.f)*z.u + g.A*g.D*g.c*g.pu*(p.X g.B)*z.d +
      g.A*g.D*g.c*g.m*g.py*z.d + g.A*g.D*g.c*g.f*g.py*z.φ₂ + g.A*g.D*g.c*g.f*g.py^2*z.y +
      g.A*g.D*g.f*g.jd*g.py*z.u + g.A*g.D*g.f*g.ld*g.pd*z.u + g.A*g.α*g.c*g.ly*g.py*z.y +
      g.A*g.β*g.c*g.ly*g.py*z.d + g.A*g.B^2*g.D^2*g.c*g.ju*z.d + g.A*g.c*g.lu*g.pd*g.py*z.d +
      g.A*g.c*g.lu*g.pu*g.py*z.u + g.A^2*g.H*g.c^2*g.ly*g.py*z.u - g.A*g.B*g.D*g.c*g.κ*z.e -
      g.A*g.B*g.D^2*g.c*g.m*z.d - g.A*g.D*g.c*g.ld*(p.T g.B)*z.d - g.A*g.D*g.c*g.lu*(p.T g.B)*z.u -
      g.A*g.D*g.c*g.ly*(p.T g.B)*z.y - g.A*g.D^2*g.c*g.f*(p.T g.B)*z.u - 3*g.A*g.B*g.D*g.jd*g.κ*z.d -
      2*g.A*g.B*g.D*g.δ*g.κ*z.h - 2*g.A*g.B*g.D*g.ju*g.κ*z.u - 2*g.A*g.B*g.D*g.jy*g.κ*z.y -
      2*g.A*g.D*g.f*g.κ*g.pd*z.u + 2*g.A*g.B*g.D*g.c*(p.X g.pu)*z.d + 2*g.A*g.B*g.D*g.jd*g.ld*z.d +
      2*g.A*g.B*g.D*g.jd*g.lu*z.u + 2*g.A*g.B*g.D*g.jd*g.ly*z.y + 2*g.A*g.B*g.D^2*g.f*g.jd*z.u +
      g.A*g.B*g.D*g.c*g.ju*g.py*z.d + g.A*g.B*g.D*g.c*g.ld*g.pu*z.d + g.A*g.B*g.D*g.c*g.lu*g.pd*z.d +
      g.A*g.B*g.D*g.c*g.lu*g.pu*z.u + g.A*g.B*g.D*g.c*g.lu*g.py*z.y + g.A*g.B*g.D*g.c*g.ly*g.pu*z.y +
      g.A*g.B*g.D^2*g.c*g.f*g.pd*z.d + g.A*g.B*g.D^2*g.c*g.f*g.pu*z.u + g.A*g.B*g.D^2*g.c*g.f*g.py*z.y +
      g.A*g.D*g.c*g.f*g.pd*g.py*z.d + g.A*g.D*g.c*g.f*g.pu*g.py*z.u - 2*g.A*g.B*g.D*g.c*g.κ*g.pu*z.d := by
  have hPw : p.P z.w = p.P (p.X z.h) + g.A*p.P (p.X z.s) := by
    rw [q.w, map_add, p.Pmul, p.ta]; ring
  have hh := p.comm z.h
  rw [q.Ph] at hh
  have hs := p.comm z.s
  rw [q.Ps] at hs
  simp only [map_add, map_sub, p.Xmul, p.XD] at hs
  linear_combination
    (1)*hPw + (-1)*hh + (-g.A)*hs + (g.A*g.c*g.py)*Xe q + (g.A*(p.X g.py) + g.A*g.D*(p.X g.B) +
    g.A*g.jy*g.py + g.A*g.ly*g.pd - g.A*g.κ*g.py + g.A*g.B*g.D*g.jy - g.A*g.B*g.D*g.κ)*q.Xy + (g.A*(p.X
    g.pd) + g.A*g.jd*g.py + g.A*g.ld*g.pd - g.A*g.κ*g.pd - g.A*g.D*g.c*(p.T g.B) + 2*g.A*g.B*g.D*g.jd +
    g.A*g.B*g.D*g.c*g.pu)*q.Xd + (g.A*(p.X g.pu) + g.A*g.ju*g.py + g.A*g.lu*g.pd - g.A*g.D*g.m -
    g.A*g.κ*g.pu + g.A*g.B*g.D*g.ju + g.A*g.D*g.f*g.pd)*q.Xu + (-g.pu)*q.w + (g.bar - g.δ*g.py -
    g.B*g.D*g.δ)*q.r + (-(p.X z.h))*p.bar

end Rows


/-! ### R.6: the weight-five part of `P` of the constraint

M288 `rows_identities.md` §4 and `rows_check.py` lines 947–959 (the identities of the abstract layer
with `J := c⁻¹ β f`, `M := c⁻¹ (-m - j_u B)`, `C_E := M c - U₁ - m`, `S₁ := f C_d c⁻¹ + C_Y`). The
weight-five part is `L = L_f(d, u) + c_s s + J I h + c_w w + H I r` with
`L_f = S₁ (β d + γ u) - 4 m (γ B d + J u)`. -/

noncomputable section

namespace Data

variable (g : Data R)

/-- `γ = A H c`. -/
def ga : R := g.A * g.H * g.c
/-- `J = c⁻¹ β f`. -/
def J : R := g.ci * g.β * g.f
/-- `M = c⁻¹ (-m - j_u B)`. -/
def M : R := g.ci * (-g.m - g.ju * g.B)
/-- `U₁ = f p_d + m`. -/
def U1 : R := g.f * g.pd + g.m
/-- `V₁ = B j_u + p_d f - m`. -/
def V1 : R := g.B * g.ju + g.pd * g.f - g.m
/-- `C_E = M c - U₁ - m`. -/
def CE : R := g.M * g.c - g.U1 - g.m

end Data

namespace Frame

variable (p : Frame g)

/-- `U₂ = T f + f p_u`. -/
def U2 : R := p.T g.f + g.f * g.pu
/-- `C_d = B j_d - T(c B) + p_u c B`. -/
def Cd : R := g.B * g.jd - p.T (g.c * g.B) + g.pu * g.c * g.B
/-- `C_Y = -T(f B) - U₂ B`. -/
def CY : R := -p.T (g.f * g.B) - p.U2 * g.B
/-- `S₁ = f C_d c⁻¹ + C_Y`. -/
def S1 : R := g.f * p.Cd * g.ci + p.CY
/-- The coefficient of `d` in the weight-five part, raw form. -/
def Ld : R := g.J * p.Cd + g.H * g.A * g.V1 * g.c * g.B + p.CY * g.β + g.CE * g.ga * g.B
/-- The coefficient of `u` in the weight-five part, raw form. -/
def Lu : R := g.J * g.V1 + g.H * g.A * p.Cd * g.f + p.CY * g.ga + g.CE * g.J
/-- The coefficient of `s` in the weight-five part, raw form. -/
def Ls : R := p.T g.J + g.J * g.pu + g.H * g.A * (g.V1 - g.m) + g.CE * g.A * g.H

include p in
/-- (F2) `V₁ + C_E = -4 m`. -/
theorem F2 : g.V1 + g.CE = -4 * g.m := by
  simp only [Data.V1, Data.CE, Data.M, Data.U1]
  linear_combination (-g.m - g.B * g.ju) * p.inv

/-- (F1) `S₁ = 2 f B j_d c⁻¹ - 2 T(f B)`. -/
theorem F1 : p.S1 = 2 * g.f * g.B * g.jd * g.ci - 2 * p.T (g.f * g.B) := by
  simp only [S1, Cd, CY, U2, p.Tmul, p.jd]
  linear_combination (-(p.T g.B) * g.f + g.B * g.f * g.pu) * p.inv

/-- The coefficient of `d` in `L_f`: `S₁ β - 4 m γ B`. -/
theorem L_d : p.Ld = p.S1 * g.β - 4 * g.m * g.ga * g.B := by
  simp only [Ld, S1, Cd, CY, U2, Data.J, Data.V1, Data.CE, Data.M, Data.U1, Data.ga, p.Tmul,
    p.jd]
  linear_combination (-g.A * g.B * g.H * g.c * g.m - g.A * g.B ^ 2 * g.H * g.c * g.ju) * p.inv

/-- The coefficient of `u` in `L_f`: `S₁ γ - 4 m J`. -/
theorem L_u : p.Lu = p.S1 * g.ga - 4 * g.m * g.J := by
  simp only [Lu, S1, Cd, CY, U2, Data.J, Data.V1, Data.CE, Data.M, Data.U1, Data.ga, p.Tmul,
    p.jd]
  linear_combination (-g.β * g.ci * g.f * g.m + g.A * g.H * (p.T g.B) * g.c * g.f -
    g.B * g.β * g.ci * g.f * g.ju - 2 * g.A * g.B * g.H * g.f * g.jd -
    g.A * g.B * g.H * g.c * g.f * g.pu) * p.inv

/-- The coefficient of `s`: `c_s = T J + p_u J - 5 m A H`. -/
theorem c_s : p.Ls = p.T g.J + g.pu * g.J - 5 * g.m * g.A * g.H := by
  simp only [Ls, Data.V1, Data.CE, Data.M, Data.U1]
  linear_combination (-g.A * g.H * g.m - g.A * g.B * g.H * g.ju) * p.inv

/-- `L_f` on the null direction: `L_d γ - L_u β = 4 m (β J - γ² B) = 4 m Δ`. -/
theorem null : p.Ld * g.ga - p.Lu * g.β = 4 * g.m * (g.β * g.J - g.ga ^ 2 * g.B) := by
  simp only [Ld, Lu, Cd, CY, U2, Data.J, Data.V1, Data.CE, Data.M, Data.U1, Data.ga, p.Tmul,
    p.jd]
  linear_combination (g.β ^ 2 * g.ci * g.f * g.m + g.B * g.β ^ 2 * g.ci * g.f * g.ju -
    g.A ^ 2 * g.B * g.H ^ 2 * g.c ^ 2 * g.m - g.A ^ 2 * g.B ^ 2 * g.H ^ 2 * g.c ^ 2 * g.ju -
    g.A * g.H * (p.T g.B) * g.β * g.c * g.f + 2 * g.A * g.B * g.H * g.β * g.f * g.jd +
    g.A * g.B * g.H * g.β * g.c * g.f * g.pu) * p.inv

end Frame

end

noncomputable section

/-! ### Layer K: the concrete coefficients (M288 `rows_identities.md` §5)

The chart supplies two derivations `T = a⁻¹ ∂_m`, `X = ∂_ψ` with the bracket (H4)
`X T x = T X x + ℓ k T x`, the mode constant `D = i n`, the units `ρ, b`, and the rules (H5)
`Tρ = tρ`, `Tb = -(q + t) b`, `TA = 0`. With `ℓ = 1/(bρ)`, `L = A/b`, `ω = A/(bρ²)`,
`η = A²/(b²ρ²)`, the values of §5 make a `Frame` (relations K1–K4), so A1–A5 and R.6 hold for the
concrete coefficients. K5–K7 are the dictionary to E1b §0. -/

/-- The concrete setting of layer K. -/
structure Concrete (R : Type) [CommRing R] where
  T : R →+ R
  X : R →+ R
  Tmul : ∀ a b, T (a*b) = T a*b + a*T b
  Xmul : ∀ a b, X (a*b) = X a*b + a*X b
  D : R
  TD : T D = 0
  XD : X D = 0
  ρ : R
  b : R
  ρi : R
  bi : R
  A : R
  t : R
  z : R
  k : R
  q : R
  ρinv : ρ * ρi = 1
  binv : b * bi = 1
  Tρ : T ρ = t * ρ
  Tb : T b = -(q + t) * b
  TA : T A = 0
  XT : ∀ x, X (T x) = T (X x) + bi * ρi * k * T x

namespace Concrete

variable (K : Concrete R)

/-- `ℓ = 1/(bρ)`. -/
def ell : R := K.bi * K.ρi
/-- `L = A/b`. -/
def L : R := K.A * K.bi
/-- `ω = A/(bρ²)`. -/
def ω : R := K.A * K.bi * K.ρi ^ 2
/-- `η = A²/(b²ρ²)`. -/
def η : R := K.A ^ 2 * K.bi ^ 2 * K.ρi ^ 2

/-- The coefficients of §5. -/
def data : Data R where
  c := -K.ell
  ci := -(K.b * K.ρ)
  δ := -K.bi
  B := -K.ρi ^ 2
  A := K.A
  H := -K.ρ * (K.q + (1 + K.η) * K.t)
  κ := K.ell * K.k
  m := K.X K.ω - K.ell * K.k * K.ω
  α := -K.η * K.t
  β := K.k - K.η * K.z
  f := -K.ell * (1 + K.η)
  py := -2 * K.ω * K.t
  pd := -2 * K.ω * K.z
  pu := 2 * K.η * K.t
  bar := 2 * K.A * K.t * K.bi ^ 2 * K.ρi ^ 2
  jy := -K.ell * K.k
  jd := K.ell * K.q
  ju := K.X K.L + K.ell * K.k * K.L
  ly := -K.ell * (K.q + (1 + K.η) * K.t)
  ld := -K.ell * (1 + K.η) * K.z
  lu := K.ell * (K.q + (1 + K.η) * K.t) * K.L
  D := K.D

theorem T_one : K.T 1 = 0 := by
  have h := K.Tmul 1 1
  simp only [mul_one, one_mul] at h
  linear_combination -h

theorem Tρi : K.T K.ρi = -K.t * K.ρi := by
  have h := congrArg K.T K.ρinv
  rw [K.Tmul, K.T_one, K.Tρ] at h
  linear_combination K.ρi * h - (K.T K.ρi + K.t * K.ρi) * K.ρinv

theorem Tbi : K.T K.bi = (K.q + K.t) * K.bi := by
  have h := congrArg K.T K.binv
  rw [K.Tmul, K.T_one, K.Tb] at h
  linear_combination K.bi * h - (K.T K.bi - (K.q + K.t) * K.bi) * K.binv

/-- (K1) `T c = -j_d`, that is `T ℓ = q ℓ`. -/
theorem K1 : K.T K.data.c = -K.data.jd := by
  simp only [data, ell, map_neg, K.Tmul, K.Tρi, K.Tbi]
  ring

/-- (K2) `α δ - T δ = c H`. -/
theorem K2 : K.T K.data.δ = K.data.α * K.data.δ - K.data.c * K.data.H := by
  simp only [data, ell, η, map_neg, K.Tbi]
  linear_combination K.bi * (K.q + (1 + K.A ^ 2 * K.bi ^ 2 * K.ρi ^ 2) * K.t) * K.ρinv

/-- (K3) `p_u = A p̄`. -/
theorem K3 : K.data.pu = K.data.A * K.data.bar := by
  simp only [data, η]
  ring

/-- The chart frame of the concrete coefficients: `P = T + ω D` on modes. -/
def frame : Frame K.data where
  T := K.T
  X := K.X
  P := K.T + AddMonoidHom.mulLeft (K.ω * K.D)
  Tmul := K.Tmul
  Xmul := K.Xmul
  Pmul a b := by
    simp only [AddMonoidHom.add_apply, AddMonoidHom.coe_mulLeft, K.Tmul]
    ring
  TD := K.TD
  XD := K.XD
  comm x := by
    simp only [AddMonoidHom.add_apply, AddMonoidHom.coe_mulLeft, map_add, K.XT, K.Xmul, K.XD,
      data, ell]
    ring
  inv := by
    simp only [data, ell]
    linear_combination (K.bi * K.b) * K.ρinv + K.binv
  jd := K.K1
  defect := K.K2
  ta := K.TA
  bar := K.K3

/-- (K5) `J = (1 + η) β`. -/
theorem K5_J : K.data.ci * K.data.β * K.data.f = (1 + K.η) * K.data.β := by
  simp only [data, ell]
  linear_combination (1 + K.η) * (K.k - K.η * K.z) * (K.bi * K.b * K.ρinv + K.binv)

/-- (K5) `I = δ B = 1/(bρ²)`. -/
theorem K5_I : K.data.δ * K.data.B = K.bi * K.ρi ^ 2 := by
  simp only [data]
  ring

/-- (K5) `f B₀ = (1 + η)/(bρ³)`. -/
theorem K5_fB : K.data.f * K.data.B = (1 + K.η) * K.bi * K.ρi ^ 3 := by
  simp only [data, ell]
  ring

/-- (K6) `j_y + κ = 0`. -/
theorem K6 : K.data.jy + K.data.κ = 0 := by
  simp only [data]
  ring

/-- (K7) `c f B₀ = -(1 + η)/(b²ρ⁴)`. -/
theorem K7 : K.data.c * K.data.f * K.data.B = -(1 + K.η) * K.bi ^ 2 * K.ρi ^ 4 := by
  simp only [data, ell]
  ring

/-- (K5) for E1b Step 3: `J r_d² - B₀ β r_u² = β ((1 + η) r_d² + ρ⁻² r_u²)`. -/
theorem K5_q (rd ru : R) : K.data.J * rd ^ 2 - K.data.B * K.data.β * ru ^ 2 =
    K.data.β * ((1 + K.η) * rd ^ 2 + K.ρi ^ 2 * ru ^ 2) := by
  have h := K.K5_J
  simp only [Data.J] at h ⊢
  rw [h]
  simp only [data]
  ring

theorem TA_sq : K.T (K.A ^ 2) = 0 := by
  rw [sq, K.Tmul, K.TA]; ring

/-- `T η = 2 η q`. -/
theorem Tη : K.T K.η = 2 * K.η * K.q := by
  simp only [η, K.Tmul, sq, K.TA, K.Tbi, K.Tρi]
  ring

/-- (K8) `S₁ = -4 f B₀ Ŝ / (1 + η) = -4 (bρ³)⁻¹ ((1 + η)(q - t) + η q)`, with
`Ŝ = q - t + η q/(1 + η)`; no division is needed. With (F1), (F2), (L_d), (L_u):
`L_f = -4 {f B₀ Ŝ (β d + γ u) + m_s (γ B₀ d + J u)}`, R.6. -/
theorem K8 : K.frame.S1 = -4 * K.bi * K.ρi ^ 3 * ((1 + K.η) * (K.q - K.t) + K.η * K.q) := by
  rw [Frame.F1]
  have hfB : K.data.f * K.data.B = (1 + K.η) * K.bi * K.ρi ^ 3 := K.K5_fB
  have hT : K.frame.T (K.data.f * K.data.B) =
      K.bi * K.ρi ^ 3 * (2 * K.η * K.q + (1 + K.η) * (K.q - 2 * K.t)) := by
    rw [hfB]
    show K.T ((1 + K.η) * K.bi * K.ρi ^ 3) = _
    simp only [pow_succ, pow_zero, one_mul, K.Tmul, map_add, K.T_one, K.Tη, K.Tbi, K.Tρi]
    ring
  rw [hT, mul_assoc 2 K.data.f, hfB]
  simp only [data, ell]
  linear_combination (-2 * (1 + K.η) * K.bi * K.ρi ^ 3 * K.q) * (K.bi * K.b * K.ρinv + K.binv)

end Concrete

end

end QS.FlatRows

end
