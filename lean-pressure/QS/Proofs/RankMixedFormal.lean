module

public import QS.Proofs.RankMixedJets
public import QS.Lib.TaylorFieldSeries
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

/-! M232. **The moving arc of 14 at one real center** (the route of M207/M212 for companion 10,
`QS/Proofs/TaylorFieldMixedArc.lean`).

X157/lproject, lsurface and lcurve argue with germs of the moving arc in a differential field
("complex meromorphic germs ... by (1) and the analytic ODE theorem"). Mathlib has no analytic ODE theory,
and smooth germs have zero divisors. As for companion 10, the data are moved to formal Taylor series at one
real center `s₀` of the arc; the conclusion of `MovingArcAlgebra` is `False`, so one center suffices and no
analyticity is needed.

* `IsMovingArc D c w iw m f x y`: the hypotheses of `MovingArcAlgebra` in any commutative `ℝ`-algebra with a
  map `D` (the derivative): the base `Dw = 2wx`, `w iw = 1`, the tilt law `Dm = 1 + 2y iw`, the undivided
  equations `Q = 0` (`R₂₁`), `Da = φ` (`R₃₂`), the prescription `Df = fd₂` (`R₂₀`) and the reduced rows
  `r₃₁ = r₄₂ = r₄₃ = 0`, with the jets `x i = Dⁱx`, `y i = Dⁱy`.
* `isMovingArc_taylor`: the Taylor series at any center of an arc as in `MovingArcAlgebra` satisfy it in
  `ℝ⟦X⟧` with `D = d⁄dX`, and `w(s₀) > 0`, `x(s₀) ≠ 0`.
* `FormalMovingArc` (open, X157): no real power series satisfy it with `w(0) > 0`, `x(0) ≠ 0`.
* `movingArcAlgebra_of_formal`: `MovingArcAlgebra` from `FormalMovingArc`.

The rows move along the Taylor map through the `ℝ`-algebra `smoothAt s₀` of functions smooth at `s₀` and
the algebra homomorphism `taylorHom s₀`, using the `*_map` lemmas of `QS.Data.RankMixedRowData`. -/

@[expose] public section

namespace QS.RankMixed

open QS.RankOne QS.TaylorField PowerSeries Filter Topology
open scoped ContDiff

noncomputable section

/-! ### The formal system -/

section Formal

variable {R : Type*} [CommRing R] [Algebra ℝ R]

/-- `G = x² + y²`. -/
def fG (x y : R) : R := x ^ 2 + y ^ 2

/-- `E = G + w/4`. -/
def fE (w x y : R) : R := fG x y + w * algebraMap ℝ R 4⁻¹

/-- `S = x Dy - y Dx + (E + G) y`. -/
def fS (D : R → R) (w x y : R) : R := x * D y - y * D x + (fE w x y + fG x y) * y

/-- `a = DS + (3e/2)(w m y - x)`. -/
def fa (D : R → R) (c : Profile) (w m x y : R) : R :=
  D (fS D w x y) + algebraMap ℝ R (3 * c.e / 2) * (w * m * y - x)

/-- The right side `φ` of `Da = φ`, with `iw = 1/w`. -/
def fφ (c : Profile) (w iw m x y : R) : R :=
  w * (algebraMap ℝ R (c.higher 2 2 / 2) + algebraMap ℝ R (3 * c.higher 1 3) * m * algebraMap ℝ R 2⁻¹ +
      algebraMap ℝ R (3 * c.higher 0 4) * m ^ 2) +
    algebraMap ℝ R (3 * c.higher 0 4) * iw +
    algebraMap ℝ R c.e * (2 * w * y + w * algebraMap ℝ R (2 * c.I + c.P / 2 - 1 / 2) -
      algebraMap ℝ R (c.I ^ 2) + fG x y) * algebraMap ℝ R 4⁻¹

/-- `Q = 4 DE + 2 e w m`. -/
def fQ (D : R → R) (c : Profile) (w m x y : R) : R :=
  4 * D (fE w x y) + algebraMap ℝ R (2 * c.e) * w * m

/-- The hypotheses of `MovingArcAlgebra` for a map `D` on a commutative `ℝ`-algebra. -/
structure IsMovingArc (D : R → R) (c : Profile) (w iw m f x y : R) : Prop where
  inv : w * iw = 1
  dw : D w = 2 * w * x
  dm : D m = 1 + 2 * y * iw
  q : fQ D c w m x y = 0
  da : D (fa D c w m x y) = fφ c w iw m x y
  df : D f = Data.fd2 c w iw m f (fun i => D^[i] x) (fun i => D^[i] y)
  r31 : Data.r31 c w iw m f (fun i => D^[i] x) (fun i => D^[i] y) = 0
  r42 : Data.r42 c w iw m f (fun i => D^[i] x) (fun i => D^[i] y) = 0
  r43 : Data.r43 c w iw m f (fun i => D^[i] x) (fun i => D^[i] y) = 0

end Formal

/-- **The open step of 14 (X157/lproject, lsurface, lcurve), formally at one real center.** In L with
`e ≠ 0`, no real power series satisfy the moving-arc system with `w(0) > 0` and `x(0) ≠ 0`. -/
def FormalMovingArc : Prop :=
  ∀ (c : Profile), c.InL → c.e ≠ 0 → ∀ w iw m f x y : ℝ⟦X⟧,
    IsMovingArc (d⁄dX) c w iw m f x y → 0 < constantCoeff w → constantCoeff x ≠ 0 → False

/-! ### Smooth germs and the Taylor homomorphism -/

/-- Functions smooth at `s₀`. -/
def smoothAt (s₀ : ℝ) : Subalgebra ℝ (ℝ → ℝ) where
  carrier := {f | ContDiffAt ℝ ∞ f s₀}
  mul_mem' {f g} hf hg := by
    change ContDiffAt ℝ ∞ (fun s => f s * g s) s₀
    exact hf.mul hg
  add_mem' {f g} hf hg := by
    change ContDiffAt ℝ ∞ (fun s => f s + g s) s₀
    exact hf.add hg
  algebraMap_mem' r := by
    change ContDiffAt ℝ ∞ (fun _ => r) s₀
    exact contDiffAt_const

/-- The Taylor series at `s₀` as an `ℝ`-algebra homomorphism. -/
def taylorHom (s₀ : ℝ) : smoothAt s₀ →ₐ[ℝ] ℝ⟦X⟧ where
  toFun f := taylorSeries (f : ℝ → ℝ) s₀
  map_one' := taylorSeries_one s₀
  map_mul' f g := taylorSeries_mul f.2 g.2
  map_zero' := taylorSeries_zero s₀
  map_add' f g := taylorSeries_add f.2 g.2
  commutes' r := taylorSeries_const r s₀

theorem taylorHom_apply (s₀ : ℝ) (f : smoothAt s₀) : taylorHom s₀ f = taylorSeries (f : ℝ → ℝ) s₀ := rfl

/-- A row polynomial (any of `Data.fd2`, `r31`, `r42`, `r43`) of smooth functions has as Taylor series the
row polynomial of their Taylor series. -/
theorem taylor_row (F : ∀ (R : Type) [CommRing R] [Algebra ℝ R], R → R → R → R → (ℕ → R) → (ℕ → R) → R)
    (hF : ∀ (R S : Type) [CommRing R] [Algebra ℝ R] [CommRing S] [Algebra ℝ S] (φ : R →ₐ[ℝ] S)
      (w iw m f : R) (x y : ℕ → R),
      φ (F R w iw m f x y) = F S (φ w) (φ iw) (φ m) (φ f) (fun i => φ (x i)) (fun i => φ (y i)))
    {s₀ : ℝ} {w iw m f : ℝ → ℝ} {x y : ℕ → ℝ → ℝ} (hw : ContDiffAt ℝ ∞ w s₀)
    (hiw : ContDiffAt ℝ ∞ iw s₀) (hm : ContDiffAt ℝ ∞ m s₀) (hf : ContDiffAt ℝ ∞ f s₀)
    (hx : ∀ i, ContDiffAt ℝ ∞ (x i) s₀) (hy : ∀ i, ContDiffAt ℝ ∞ (y i) s₀) :
    taylorSeries (fun l => F ℝ (w l) (iw l) (m l) (f l) (fun i => x i l) (fun i => y i l)) s₀ =
      F ℝ⟦X⟧ (taylorSeries w s₀) (taylorSeries iw s₀) (taylorSeries m s₀) (taylorSeries f s₀)
        (fun i => taylorSeries (x i) s₀) (fun i => taylorSeries (y i) s₀) := by
  let W : smoothAt s₀ := ⟨w, hw⟩
  let IW : smoothAt s₀ := ⟨iw, hiw⟩
  let M : smoothAt s₀ := ⟨m, hm⟩
  let Fv : smoothAt s₀ := ⟨f, hf⟩
  let XJ : ℕ → smoothAt s₀ := fun i => ⟨x i, hx i⟩
  let YJ : ℕ → smoothAt s₀ := fun i => ⟨y i, hy i⟩
  have e1 : (fun l => F ℝ (w l) (iw l) (m l) (f l) (fun i => x i l) (fun i => y i l)) =
      ((F (smoothAt s₀) W IW M Fv XJ YJ : smoothAt s₀) : ℝ → ℝ) := by
    funext l
    have h1 := hF (smoothAt s₀) (ℝ → ℝ) (smoothAt s₀).val W IW M Fv XJ YJ
    have h2 := hF (ℝ → ℝ) ℝ (Pi.evalAlgHom ℝ (fun _ : ℝ => ℝ) l) w iw m f x y
    have h3 := congrFun h1 l
    simp only [Subalgebra.coe_val] at h3
    rw [h3]
    exact h2.symm
  rw [e1, ← taylorHom_apply, hF]
  rfl

/-- Taylor series of iterated derivatives. -/
theorem taylorSeries_iterate_deriv (g : ℝ → ℝ) (s₀ : ℝ) (i : ℕ) :
    taylorSeries (deriv^[i] g) s₀ = (d⁄dX : Derivation ℝ ℝ⟦X⟧ ℝ⟦X⟧)^[i] (taylorSeries g s₀) := by
  induction i with
  | zero => rfl
  | succ i ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', taylorSeries_deriv, ih]

theorem contDiffAt_iterate_deriv {g : ℝ → ℝ} {s₀ : ℝ} (hg : ContDiffAt ℝ ∞ g s₀) (i : ℕ) :
    ContDiffAt ℝ ∞ (deriv^[i] g) s₀ := by
  induction i with
  | zero => exact hg
  | succ i ih =>
    rw [Function.iterate_succ_apply']
    exact contDiffAt_deriv ih

/-- `taylor_row` for the state functions of `d`, with `1/w` and the jets of `x`, `y`. -/
theorem taylor_row_state
    (F : ∀ (R : Type) [CommRing R] [Algebra ℝ R], R → R → R → R → (ℕ → R) → (ℕ → R) → R)
    (hF : ∀ (R S : Type) [CommRing R] [Algebra ℝ R] [CommRing S] [Algebra ℝ S] (φ : R →ₐ[ℝ] S)
      (w iw m f : R) (x y : ℕ → R),
      φ (F R w iw m f x y) = F S (φ w) (φ iw) (φ m) (φ f) (fun i => φ (x i)) (fun i => φ (y i)))
    {d : RankOne.Data} {s₀ : ℝ} (hw : ContDiffAt ℝ ∞ (w d) s₀) (hw0 : w d s₀ ≠ 0)
    (hm : ContDiffAt ℝ ∞ (m d) s₀) (hf : ContDiffAt ℝ ∞ (d.f 2) s₀) (hx : ContDiffAt ℝ ∞ (x d) s₀)
    (hy : ContDiffAt ℝ ∞ (y d) s₀) :
    taylorSeries (fun l => F ℝ (w d l) (w d l)⁻¹ (m d l) (d.f 2 l) (xj d l) (yj d l)) s₀ =
      F ℝ⟦X⟧ (taylorSeries (w d) s₀) (taylorSeries (w d) s₀)⁻¹ (taylorSeries (m d) s₀)
        (taylorSeries (d.f 2) s₀) (fun i => (d⁄dX : Derivation ℝ ℝ⟦X⟧ ℝ⟦X⟧)^[i] (taylorSeries (x d) s₀))
        (fun i => (d⁄dX : Derivation ℝ ℝ⟦X⟧ ℝ⟦X⟧)^[i] (taylorSeries (y d) s₀)) := by
  have h := taylor_row F hF hw (hw.inv hw0) hm hf (fun i => contDiffAt_iterate_deriv hx i)
    (fun i => contDiffAt_iterate_deriv hy i)
  have e : taylorSeries (w d)⁻¹ s₀ = (taylorSeries (w d) s₀)⁻¹ := taylorSeries_inv hw hw0
  rw [e] at h
  simp only [taylorSeries_iterate_deriv] at h
  exact h

/-! ### The undivided equations on Taylor series -/

section Transfer

variable {d : RankOne.Data} {s₀ : ℝ}

theorem taylor_G (hx : ContDiffAt ℝ ∞ (x d) s₀) (hy : ContDiffAt ℝ ∞ (y d) s₀) :
    taylorSeries (G d) s₀ = fG (taylorSeries (x d) s₀) (taylorSeries (y d) s₀) := by
  rw [show G d = fun l => x d l ^ 2 + y d l ^ 2 from rfl, taylorSeries_add (hx.pow 2) (hy.pow 2),
    taylorSeries_pow hx, taylorSeries_pow hy]
  rfl

theorem contDiffAt_G (hx : ContDiffAt ℝ ∞ (x d) s₀) (hy : ContDiffAt ℝ ∞ (y d) s₀) :
    ContDiffAt ℝ ∞ (G d) s₀ :=
  (hx.pow 2).add (hy.pow 2)

theorem contDiffAt_E (hw : ContDiffAt ℝ ∞ (w d) s₀) (hx : ContDiffAt ℝ ∞ (x d) s₀)
    (hy : ContDiffAt ℝ ∞ (y d) s₀) : ContDiffAt ℝ ∞ (E d) s₀ :=
  (contDiffAt_G hx hy).add (hw.div_const 4)

theorem taylor_E (hw : ContDiffAt ℝ ∞ (w d) s₀) (hx : ContDiffAt ℝ ∞ (x d) s₀)
    (hy : ContDiffAt ℝ ∞ (y d) s₀) :
    taylorSeries (E d) s₀ =
      fE (taylorSeries (w d) s₀) (taylorSeries (x d) s₀) (taylorSeries (y d) s₀) := by
  rw [show E d = fun l => G d l + w d l / 4 from rfl,
    taylorSeries_add (contDiffAt_G hx hy) (hw.div_const 4), taylorSeries_div_const, taylor_G hx hy]
  simp only [fE, PowerSeries.algebraMap_eq]

theorem contDiffAt_S (hw : ContDiffAt ℝ ∞ (w d) s₀) (hx : ContDiffAt ℝ ∞ (x d) s₀)
    (hy : ContDiffAt ℝ ∞ (y d) s₀) : ContDiffAt ℝ ∞ (S d) s₀ := by
  have hx' := contDiffAt_deriv hx
  have hy' := contDiffAt_deriv hy
  have hG := contDiffAt_G hx hy
  have hE := contDiffAt_E hw hx hy
  show ContDiffAt ℝ ∞ (fun l => x d l * deriv (y d) l - y d l * deriv (x d) l + (E d l + G d l) * y d l) s₀
  exact ((hx.mul hy').sub (hy.mul hx')).add ((hE.add hG).mul hy)

theorem taylor_S (hw : ContDiffAt ℝ ∞ (w d) s₀) (hx : ContDiffAt ℝ ∞ (x d) s₀)
    (hy : ContDiffAt ℝ ∞ (y d) s₀) :
    taylorSeries (S d) s₀ = fS (d⁄dX : Derivation ℝ ℝ⟦X⟧ ℝ⟦X⟧) (taylorSeries (w d) s₀)
      (taylorSeries (x d) s₀) (taylorSeries (y d) s₀) := by
  have hx' := contDiffAt_deriv hx
  have hy' := contDiffAt_deriv hy
  have hG := contDiffAt_G hx hy
  have hE := contDiffAt_E hw hx hy
  rw [show S d = fun l => x d l * deriv (y d) l - y d l * deriv (x d) l + (E d l + G d l) * y d l
    from rfl]
  rw [taylorSeries_add ((hx.mul hy').sub (hy.mul hx')) ((hE.add hG).mul hy),
    taylorSeries_sub (hx.mul hy') (hy.mul hx'), taylorSeries_mul hx hy', taylorSeries_mul hy hx',
    taylorSeries_mul (hE.add hG) hy, taylorSeries_add hE hG, taylorSeries_deriv, taylorSeries_deriv,
    taylor_E hw hx hy, taylor_G hx hy]
  rfl

theorem taylor_a (hw : ContDiffAt ℝ ∞ (w d) s₀) (hm : ContDiffAt ℝ ∞ (m d) s₀)
    (hx : ContDiffAt ℝ ∞ (x d) s₀) (hy : ContDiffAt ℝ ∞ (y d) s₀) :
    taylorSeries (a d) s₀ = fa (d⁄dX : Derivation ℝ ℝ⟦X⟧ ℝ⟦X⟧) d.c (taylorSeries (w d) s₀)
      (taylorSeries (m d) s₀) (taylorSeries (x d) s₀) (taylorSeries (y d) s₀) := by
  have hS' := contDiffAt_deriv (contDiffAt_S hw hx hy)
  rw [show a d = fun l => deriv (S d) l + 3 * d.c.e / 2 * (w d l * m d l * y d l - x d l) from rfl,
    taylorSeries_add hS' (contDiffAt_const.mul (((hw.mul hm).mul hy).sub hx)),
    taylorSeries_const_mul, taylorSeries_sub ((hw.mul hm).mul hy) hx, taylorSeries_mul (hw.mul hm) hy,
    taylorSeries_mul hw hm, taylorSeries_deriv, taylor_S hw hx hy]
  simp only [fa, PowerSeries.algebraMap_eq]

theorem taylor_Q (hw : ContDiffAt ℝ ∞ (w d) s₀) (hm : ContDiffAt ℝ ∞ (m d) s₀)
    (hx : ContDiffAt ℝ ∞ (x d) s₀) (hy : ContDiffAt ℝ ∞ (y d) s₀) :
    taylorSeries (Q d) s₀ = fQ (d⁄dX : Derivation ℝ ℝ⟦X⟧ ℝ⟦X⟧) d.c (taylorSeries (w d) s₀)
      (taylorSeries (m d) s₀) (taylorSeries (x d) s₀) (taylorSeries (y d) s₀) := by
  have hE' := contDiffAt_deriv (contDiffAt_E hw hx hy)
  rw [show Q d = fun l => 4 * deriv (E d) l + 2 * d.c.e * w d l * m d l from rfl,
    taylorSeries_add (contDiffAt_const.mul hE') ((contDiffAt_const.mul hw).mul hm),
    taylorSeries_const_mul, taylorSeries_mul (contDiffAt_const.mul hw) hm, taylorSeries_const_mul,
    taylorSeries_deriv, taylor_E hw hx hy]
  simp only [fQ, PowerSeries.algebraMap_eq, map_ofNat]

theorem taylor_φ (hw : ContDiffAt ℝ ∞ (w d) s₀) (hw0 : w d s₀ ≠ 0) (hm : ContDiffAt ℝ ∞ (m d) s₀)
    (hx : ContDiffAt ℝ ∞ (x d) s₀) (hy : ContDiffAt ℝ ∞ (y d) s₀) :
    taylorSeries (φ d) s₀ = fφ d.c (taylorSeries (w d) s₀) (taylorSeries (w d) s₀)⁻¹
      (taylorSeries (m d) s₀) (taylorSeries (x d) s₀) (taylorSeries (y d) s₀) := by
  have hG := contDiffAt_G hx hy
  rw [show φ d = fun l =>
      w d l * (d.c.higher 2 2 / 2 + 3 * d.c.higher 1 3 * m d l / 2 + 3 * d.c.higher 0 4 * m d l ^ 2) +
        3 * d.c.higher 0 4 / w d l +
        d.c.e * (2 * w d l * y d l + w d l * (2 * d.c.I + d.c.P / 2 - 1 / 2) - d.c.I ^ 2 + G d l) / 4
    from rfl]
  simp (disch := first | assumption | fun_prop (disch := assumption)) only [taylorSeries_add,
    taylorSeries_sub, taylorSeries_mul, taylorSeries_pow, taylorSeries_const, taylorSeries_div_const,
    taylorSeries_div, taylor_G hx hy]
  simp only [fφ, fG, PowerSeries.algebraMap_eq, div_eq_mul_inv, map_mul, map_add, map_sub, map_pow,
    map_ofNat, map_one]

end Transfer

/-! ### The moving arc at one center -/

/-- **The Taylor series at any center of a moving arc satisfy the formal system** in `ℝ⟦X⟧` with
`D = d⁄dX` and `iw = w⁻¹`. -/
theorem isMovingArc_taylor {d : RankOne.Data} {a b s₀ : ℝ} (hL : d.c.InL)
    (reg : d.RegularOn (Set.Ioo a b)) (ric : d.RiccatiOn (Set.Ioo a b))
    (hQ : ∀ l ∈ Set.Ioo a b, Q d l = 0)
    (ha : ∀ l ∈ Set.Ioo a b, deriv (RankMixed.a d) l = φ d l)
    (hf : ∀ l ∈ Set.Ioo a b,
      deriv (d.f 2) l = Data.fd2 d.c (w d l) (w d l)⁻¹ (m d l) (d.f 2 l) (xj d l) (yj d l))
    (hr : ∀ l ∈ Set.Ioo a b,
      Data.r31 d.c (w d l) (w d l)⁻¹ (m d l) (d.f 2 l) (xj d l) (yj d l) = 0 ∧
      Data.r42 d.c (w d l) (w d l)⁻¹ (m d l) (d.f 2 l) (xj d l) (yj d l) = 0 ∧
      Data.r43 d.c (w d l) (w d l)⁻¹ (m d l) (d.f 2 l) (xj d l) (yj d l) = 0)
    (hs₀ : s₀ ∈ Set.Ioo a b) :
    IsMovingArc (d⁄dX : Derivation ℝ ℝ⟦X⟧ ℝ⟦X⟧) d.c (taylorSeries (w d) s₀) (taylorSeries (w d) s₀)⁻¹
      (taylorSeries (m d) s₀) (taylorSeries (d.f 2) s₀) (taylorSeries (x d) s₀)
      (taylorSeries (y d) s₀) := by
  have hU : Set.Ioo a b ∈ 𝓝 s₀ := isOpen_Ioo.mem_nhds hs₀
  obtain ⟨hh, hb, -, -, -⟩ := hL
  have hk : ContDiffAt ℝ ∞ d.k s₀ := reg.curvature.contDiffAt hU
  have hk0 : d.k s₀ ≠ 0 := (reg.positive s₀ hs₀).ne'
  have hw : ContDiffAt ℝ ∞ (w d) s₀ := by
    show ContDiffAt ℝ ∞ (fun l => d.k l ^ 2) s₀
    exact hk.pow 2
  have hw0 : w d s₀ ≠ 0 := pow_ne_zero 2 hk0
  have hx : ContDiffAt ℝ ∞ (x d) s₀ := by
    show ContDiffAt ℝ ∞ (fun l => deriv d.k l / d.k l) s₀
    exact (contDiffAt_deriv hk).div hk hk0
  have hy : ContDiffAt ℝ ∞ (y d) s₀ := by
    show ContDiffAt ℝ ∞ (fun l => d.τ l - d.c.I) s₀
    exact (reg.torsion.contDiffAt hU).sub contDiffAt_const
  have hm : ContDiffAt ℝ ∞ (m d) s₀ := by
    show ContDiffAt ℝ ∞ (fun l => -d.s l) s₀
    exact (reg.tilt.contDiffAt hU).neg
  have hf2 : ContDiffAt ℝ ∞ (d.f 2) s₀ :=
    (reg.free hb 2 le_rfl (by norm_num)).contDiffAt hU
  have tr : ∀ {f g : ℝ → ℝ}, (∀ l ∈ Set.Ioo a b, f l = g l) → taylorSeries f s₀ = taylorSeries g s₀ :=
    fun h => taylorSeries_congr (Filter.eventuallyEq_of_mem hU h)
  have tr0 : ∀ {f : ℝ → ℝ}, (∀ l ∈ Set.Ioo a b, f l = 0) → taylorSeries f s₀ = 0 :=
    fun h => (tr (g := fun _ => 0) h).trans (taylorSeries_zero s₀)
  -- the base: `Dw = 2wx` and the tilt law
  have hdw : ∀ l ∈ Set.Ioo a b, deriv (w d) l = 2 * w d l * x d l := by
    intro l hl
    have hkl : DifferentiableAt ℝ d.k l :=
      (reg.curvature.differentiableOn (by simp)).differentiableAt (isOpen_Ioo.mem_nhds hl)
    have hkl0 : d.k l ≠ 0 := (reg.positive l hl).ne'
    have hd : HasDerivAt (fun t => d.k t ^ 2) (2 * d.k l * deriv d.k l) l := by
      convert hkl.hasDerivAt.pow 2 using 1
      push_cast
      ring
    rw [show w d = fun t => d.k t ^ 2 from rfl, hd.deriv]
    simp only [x, RankOne.Data.L₀]
    field_simp
  have hdm : ∀ l ∈ Set.Ioo a b, deriv (m d) l = 1 + 2 * y d l * (w d l)⁻¹ := by
    intro l hl
    rw [show m d = fun t => -d.s t from rfl, deriv.fun_neg, ric l hl, hh, hb]
    simp only [y, w, RankOne.Data.K]
    ring
  have rowT := fun F hF => taylor_row_state (d := d) (s₀ := s₀) F hF hw hw0 hm hf2 hx hy
  refine ⟨PowerSeries.mul_inv_cancel _ (by simpa using hw0), ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · have h := tr hdw
    rw [taylorSeries_deriv, taylorSeries_mul (contDiffAt_const.mul hw) hx, taylorSeries_const_mul] at h
    simpa only [map_ofNat] using h
  · have h := tr hdm
    have hiw : ContDiffAt ℝ ∞ (fun l => (w d l)⁻¹) s₀ := hw.inv hw0
    simp (disch := first | assumption | fun_prop (disch := assumption)) only [taylorSeries_add,
      taylorSeries_mul, taylorSeries_const, taylorSeries_inv, taylorSeries_deriv] at h
    rw [h]
    simp only [map_ofNat, map_one]
  · rw [← taylor_Q hw hm hx hy]
    exact tr0 hQ
  · rw [← taylor_a hw hm hx hy, ← taylorSeries_deriv, ← taylor_φ hw hw0 hm hx hy]
    exact tr ha
  · rw [← taylorSeries_deriv, tr hf]
    exact rowT (fun R _ _ => Data.fd2 (R := R) d.c) (fun R S _ _ _ _ φ => Data.fd2_map φ d.c)
  · rw [← rowT (fun R _ _ => Data.r31 (R := R) d.c) (fun R S _ _ _ _ φ => Data.r31_map φ d.c)]
    exact tr0 fun l hl => (hr l hl).1
  · rw [← rowT (fun R _ _ => Data.r42 (R := R) d.c) (fun R S _ _ _ _ φ => Data.r42_map φ d.c)]
    exact tr0 fun l hl => (hr l hl).2.1
  · rw [← rowT (fun R _ _ => Data.r43 (R := R) d.c) (fun R S _ _ _ _ φ => Data.r43_map φ d.c)]
    exact tr0 fun l hl => (hr l hl).2.2

/-- **`MovingArcAlgebra` from the formal statement** at the midpoint of the arc. -/
theorem movingArcAlgebra_of_formal (hF : FormalMovingArc) : MovingArcAlgebra := by
  intro d a b hab hL he reg ric hk hQ ha hf hr
  have hs₀ : (a + b) / 2 ∈ Set.Ioo a b := ⟨by linarith, by linarith⟩
  refine hF d.c hL he _ _ _ _ _ _ (isMovingArc_taylor hL reg ric hQ ha hf hr hs₀) ?_ ?_
  · rw [constantCoeff_taylorSeries]
    exact pow_pos (reg.positive _ hs₀) 2
  · rw [constantCoeff_taylorSeries]
    exact div_ne_zero (hk _ hs₀) (reg.positive _ hs₀).ne'

end

end QS.RankMixed
