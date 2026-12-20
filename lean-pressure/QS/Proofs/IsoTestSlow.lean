module

public import QS.Proofs.IsoTestView
public import QS.Proofs.IsoTestLemma2
public import QS.Proofs.IsoTestTower
public import QS.Proofs.IsodynamicJoinLayer
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-! Lane M326. The slow test `obs` of Proposition A at any pairing (M287 §2.6).

* Step 2: the instance `View.layer` of M317's `Layer₀` at the flux order `j`, with
  `Z = Z_j`, `Y = p ∘ X^j`, `F = Y H / p J`, `W = (p b)²` (V2–V7 in `K`).
* Step 3: `obstruction₀` gives the Wronskian of `E F` in the clock `E = W · dot`; the E-clock
  versions of 34's `Ratio.wronskian`, `Ratio.affine` (N1–N4) give `dot F = 0`, so `F` is a
  constant `r`; `G3` turns `F = r` into the law `T (X^j Λ) = 2 r b² J / ρ` on the join, which
  Lemma 2 (`Join.lemma2`) excludes.
* Step 4: `second` and `Join.obs_visible`. -/

@[expose] public section

namespace QS.Meridian.Iso

open Set Filter Topology
open QS.Meridian.High
open scoped ContDiff
noncomputable section

/-- The order hypotheses of the slow test, and the pairing. -/
structure Join.Order (b : Join) (j : ℕ) : Prop where
  pos : 0 < j
  lower : ∀ i < j, ∃ r : ℝ, ∀ y ∈ b.S, (along b.f.X)^[i] (Join.Lam b) y = r
  exact : ¬ ∃ r : ℝ, ∀ y ∈ b.S, (along b.f.X)^[j] (Join.Lam b) y = r
  pairing : b.α b.c ≠ 0

namespace Join.Order

variable {b : Join} {j : ℕ} (o : b.Order j)
include o

theorem iso : ∀ y ∈ b.S, Lam b y = Classical.choose (o.lower 0 o.pos) :=
  Classical.choose_spec (o.lower 0 o.pos)

end Join.Order

namespace Point

variable (b : Point)

def lam := b.ofFun (Join.inv_Lam (b := b.join)).smooth
theorem rlam : b.Rel b.lam (Join.Lam b.join) := b.rel _

/-- The function `ρ / (2 b²)`, a trace. -/
abbrev cfun : E3 → ℝ := b.f.ρ * ((fun _ => (2:ℝ)) * (b.f.b * b.f.b))⁻¹

theorem trace_cfun : b.join.Trace b.cfun :=
  b.join.trace_rho.mul (((Join.Trace.const 2).mul (b.join.trace_b.mul b.join.trace_b)).inv
    fun _ hx => by
      have := (b.reg.b_pos hx).ne'
      simp only [Pi.mul_apply]
      positivity)

def cH := b.ofFun b.trace_cfun.smooth
theorem rcH : b.Rel b.cH b.cfun := b.rel _

/-- G3 in the jet ring: `H = ρ / (2 b²) · T Λ`. -/
theorem H_eq_c : b.data.H = b.cH * b.T b.lam := by
  refine b.pair.H.same (b.rcH.mul b.rlam.T) fun y hy => ?_
  have hb := (b.reg.b_pos hy).ne'
  simp only [terms, Pi.mul_apply, Pi.sub_apply, Pi.inv_apply]
  rw [Join.T_Lam (b := b.join) hy]
  field_simp

variable {b}

theorem Rel.Xn {a : b.Q} {u : E3 → ℝ} (ha : b.Rel a u) (n : ℕ) :
    b.Rel ((⇑b.X)^[n] a) ((along b.f.X)^[n] u) := by
  induction n with
  | zero => exact ha
  | succ n ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply']; exact ih.X

namespace View

variable {K : Type} [Field K] (v : b.View K)

/-- 34's `on_zero` for invariant functions. -/
theorem zero_of_inv {a : b.Q} {u : E3 → ℝ} (ha : b.Rel a u) (hu : Inv b.f b.U u)
    (he : EqOn u 0 b.join.S) : v.p a = 0 := by
  apply (v.zero _).mpr
  intro n
  induction n generalizing a u with
  | zero => exact ha.val.trans (he b.mem)
  | succ n ih =>
    rw [Function.iterate_succ_apply]
    refine ih (a := b.T a) (u := along b.f.T u) ha.T (Join.inv_T hu) ?_
    intro z hz
    exact Join.tangent_const hu (r := 0) (fun y hy => he hy) z hz

theorem on_const {a : b.Q} {u : E3 → ℝ} (ha : b.Rel a u) (hu : Inv b.f b.U u) {r : ℝ}
    (he : ∀ y ∈ b.join.S, u y = r) : v.p a = v.num r := by
  have h := v.zero_of_inv (ha.sub (b.rc r)) (hu.sub ⟨contDiffOn_const, fun _ _ _ => rfl⟩)
    (fun y hy => by simp [he y hy])
  rwa [v.p.map_sub, sub_eq_zero] at h

variable {j : ℕ} (o : b.join.Order j)

/-- V2: the lower flux coefficients of `Λ` are constants. -/
theorem lower (o : b.join.Order j) : ∀ i < j, v.T (v.p ((⇑b.X)^[i] b.lam)) = 0 := by
  intro i hi
  obtain ⟨r, hr⟩ := o.lower i hi
  rw [v.on_const (b.rlam.Xn i) (Join.inv_Xn Join.inv_Lam i) hr, v.Tnum]

/-- V3: `p H = 0`. -/
theorem pH (o : b.join.Order j) : v.p b.data.H = 0 :=
  v.zero_of_inv b.pair.H (invariants b.reg).H fun _ hy => Join.H_zero o.iso hy

theorem g_eq (o : b.join.Order j) : v.p b.g = v.p b.eta * v.p b.t := by
  have h := v.pH o
  rw [b.H_eq, v.p.map_mul, v.p.map_sub, v.p.map_mul] at h
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left v.rho_ne)

/-- V4: `p pu · W = T W`, `W = (p b)²`. -/
theorem pu_W (o : b.join.Order j) :
    v.p b.data.pu * v.p b.speed ^ 2 = v.T (v.p b.speed ^ 2) := by
  rw [sq, v.prod, v.map, b.Tb, b.pu_eq, v.p.map_mul, v.p.map_mul, v.p.map_mul, v.g_eq o]
  simp only [map_ofNat]
  ring

theorem J_ne (o : b.join.Order j) : v.p b.data.J ≠ 0 := by
  intro h
  have hz := (v.track b.pair.J (Join.trace_J b.join)).vanish h
  apply Join.curved b.mem
  intro y hy
  have h1 := (Join.J_eq (b.join.inside hy)).symm.trans (hz hy)
  have h2 : 1 + b.f.η y ≠ 0 := by linarith [Join.eta_nonneg (b := b.join) (b.join.inside hy)]
  exact (mul_eq_zero.mp h1).resolve_left h2

theorem delta_ne (o : b.join.Order j) : v.p b.data.Δ ≠ 0 := by
  intro h
  have hz := (v.track b.pair.Δ (Join.trace_delta b.join o.iso)).vanish h
  apply Join.curved b.mem
  intro y hy
  have h1 := (Join.delta_eq o.iso hy).symm.trans (hz hy)
  have h2 : 1 + b.f.η y ≠ 0 := by linarith [Join.eta_nonneg (b := b.join) (b.join.inside hy)]
  rw [mul_assoc] at h1
  exact mul_self_eq_zero.mp ((mul_eq_zero.mp h1).resolve_left h2)

theorem i_ne (o : b.join.Order j) : v.p (b.data.block b.T).i ≠ 0 := by
  change v.p (b.data.I * b.data.Δ) ≠ 0
  rw [v.p.map_mul]
  exact mul_ne_zero v.Ine (v.delta_ne o)

theorem scale_d (x) : v.p (b.data.block b.T).d * v.T x = v.p (b.data.block b.T).i * v.dot x := by
  change v.p b.data.Δ*v.T x = v.p (b.data.I*b.data.Δ)*v.dot x
  rw [v.p.map_mul,mul_comm (v.p b.data.I),mul_assoc,← v.scale x]

theorem dp (x) : v.p ((b.data.block b.T).d * b.T x) = v.p (b.data.block b.T).i * v.dot (v.p x) := by
  rw [v.p.map_mul,← v.map,v.scale_d]

theorem order_T (a : b.Q) (n : ℕ) (h : ∀ i < n, v.T (v.p ((⇑b.X)^[i] a)) = 0) :
    QS.IsoJoin.Zp v.p b.X n (b.T a) ∧
      v.p ((⇑b.X)^[n] (b.T a)) = v.T (v.p ((⇑b.X)^[n] a)) :=
  QS.IsoJoin.smooth b.prodX b.T v.T _ (fun a => b.comm a) (fun a => v.map a) n a h

variable [CharZero K]

/-- The clock of the layer. -/
abbrev E (y : K) : K := v.p b.speed ^ 2 * v.dot y

theorem E_prod (y z : K) : v.E (y*z) = v.E y * z + y * v.E z := by
  simp only [E, v.dprod]; ring

/-- Step 2 (M287 §2.6): the rescaled layer at flux order `j`. -/
def layer (o : b.join.Order j) : QS.IsoJoin.Layer₀ b.Q K where
  g := b.data.block b.T
  J := b.data.J
  H := b.data.H
  T := b.T
  p := v.p
  D := v.dot
  Z := QS.IsoJoin.Zideal (p := v.p) (X := b.X) b.prodX j
  Y := ⟨⟨fun a => v.p ((⇑b.X)^[j] a), by
      change v.p ((⇑b.X)^[j] 0) = 0
      rw [iterate_map_zero, v.p.map_zero]⟩, fun a c => by
      change v.p ((⇑b.X)^[j] (a + c)) = v.p ((⇑b.X)^[j] a) + v.p ((⇑b.X)^[j] c)
      rw [iterate_map_add, v.p.map_add]⟩
  F := v.p ((⇑b.X)^[j] b.data.H) / v.p b.data.J
  W := v.p b.speed ^ 2
  prod := v.dprod
  ker := fun a ha => (QS.IsoJoin.Zp_iff j a).mp ha 0 o.pos
  smooth := fun a ha => (v.order_T a j fun i hi => by
    rw [(QS.IsoJoin.Zp_iff j a).mp ha i hi, map_zero]).1
  coeff := fun a c hc => QS.IsoJoin.coeff b.prodX j a hc
  minor := fun _ ha _ hc _ hd _ he h => QS.IsoJoin.minor b.prodX j ha hc hd he h
  dp := v.dp
  dy := fun a ha => by
    have hs := v.order_T a j fun i hi => by rw [(QS.IsoJoin.Zp_iff j a).mp ha i hi, map_zero]
    change v.p ((⇑b.X)^[j] ((b.data.block b.T).d * b.T a)) =
      v.p (b.data.block b.T).i * v.dot (v.p ((⇑b.X)^[j] a))
    rw [QS.IsoJoin.coeff b.prodX j _ hs.1, hs.2, v.scale_d]
  pa := by
    have ha : v.p (b.data.block b.T).a = v.p (b.data.block b.T).t := by
      simp only [Data.block, Data.dd, Data.du, v.p.map_add, v.p.map_mul, v.p.map_neg, v.pH o,
        mul_zero, zero_add]
    rw [ha]
    change v.p (b.data.pu * b.data.Δ) * _ = v.p (b.data.I * b.data.Δ) * v.dot _
    rw [v.p.map_mul, v.p.map_mul, dot_eq, mul_right_comm, v.pu_W o]
    have := v.inv
    unfold View.I at this
    linear_combination (-(v.p b.data.Δ * v.T (v.p b.speed ^ 2))) * this
  pt := by
    change v.p (b.data.pu * b.data.Δ) * _ = v.p (b.data.I * b.data.Δ) * v.dot _
    rw [v.p.map_mul, v.p.map_mul, dot_eq, mul_right_comm, v.pu_W o]
    have := v.inv
    unfold View.I at this
    linear_combination (-(v.p b.data.Δ * v.T (v.p b.speed ^ 2))) * this
  hW := pow_ne_zero 2 v.speed_ne
  zH := by
    change QS.IsoJoin.Zp v.p b.X j b.data.H
    rw [b.H_eq_c]
    exact QS.IsoJoin.Zp_mul b.prodX _ (v.order_T b.lam j (v.lower o)).1
  yH := (div_mul_cancel₀ _ (v.J_ne o)).symm

/-! ### Step 3: the clock `E = W · dot` (M287 N1–N4) -/

variable {x : K}

theorem inverse_track {u : E3 → ℝ} (h : v.Track x u) (hx : x ≠ 0)
    (hu : ∀ y ∈ b.U, u y ≠ 0) : v.Track x⁻¹ u⁻¹ := by
  have hs := h.trace.inv hu
  obtain ⟨a,ha,rfl⟩ := h.rep
  refine ⟨hs,b.ofFun hs.smooth,b.rel _,?_⟩
  apply mul_right_cancel₀ hx
  rw [inv_mul_cancel₀ hx,← v.p.map_mul,← v.p.map_one]
  exact congrArg v.p (((b.rel hs.smooth).mul ha).same Rel.one fun _ hy => inv_mul_cancel₀ (hu _ hy))

section Clock

variable {v}

/-- N2: a ratio whose `dot` is tracked by a positive function does not exist. -/
theorem Ratio.no_pos (hx : v.Ratio x) {a : E3 → ℝ} (ha : v.Track (v.dot x) a)
    (hpos : ∀ y ∈ b.join.S, 0 < a y) : False := by
  obtain ⟨s,hs,⟨d,hd⟩,n,hn⟩ := hx
  obtain ⟨z,hz,h₀⟩ := hd.exists_ne hs
  obtain ⟨p,t,w,ht,hstart,hend⟩ := Join.path hz hz
  obtain ⟨g,hg,hval⟩ := track_ratio hn hd ha p (by rwa [hstart])
  have hm : StrictMono g := strictMono_of_deriv_pos fun u => by
    rw [(hg u).deriv]
    have h₁ := p.pos u
    have h₂ := b.reg.rho_pos (p.onU u)
    exact mul_pos h₁ (mul_pos (one_div_pos.mpr (mul_pos h₁ (pow_pos h₂ _))) (hpos _ (p.stays u)))
  have en : n (p.γ t) = n z := by rw [hend]; exact hn.trace.eq _ (b.join.inside hz) _
  have ed : d (p.γ t) = d z := by rw [hend]; exact hd.trace.eq _ (b.join.inside hz) _
  exact ht (hm.injective (by rw [hval t (by rwa [ed]),hval 0 (by rwa [hstart]),ed,en,hstart]))

theorem Ratio.E (hx : v.Ratio x) : v.Ratio (v.E x) :=
  (Analytic.ratio ⟨_, by rw [sq]; exact v.speed.mul v.speed⟩).mul hx.dot

/-- N3. -/
theorem Ratio.E_no_one (hx : v.Ratio x) : v.E x ≠ 1 := by
  intro he
  have hd : v.dot x = (v.p b.speed * v.p b.speed)⁻¹ := by
    rw [← sq]
    exact eq_inv_of_mul_eq_one_right he
  refine hx.no_pos (a := (b.f.b * b.f.b)⁻¹) ?_ fun y hy => by
    have := b.reg.b_pos (b.join.inside hy)
    simp only [Pi.inv_apply, Pi.mul_apply]
    positivity
  rw [hd]
  exact v.inverse_track (v.speed.mul v.speed) (mul_ne_zero v.speed_ne v.speed_ne)
    fun y hy => by
      have := (b.reg.b_pos hy).ne'
      simp only [Pi.mul_apply]
      positivity

/-- N4, the Wronskian in the clock `E`. -/
theorem Ratio.wronskianE (hx : v.Ratio x) (h : 3*(v.E x)^2 - 2*x*v.E (v.E x) = 0) :
    v.E x = 0 := by
  by_contra hn
  let z := -2*x*(v.E x)⁻¹
  have hz : v.Ratio z := ((Analytic.two.neg.ratio.mul hx).mul (hx.E.inv hn))
  have he : z*v.E x = -2*x := by unfold z; rw [mul_assoc,inv_mul_cancel₀ hn,mul_one]
  apply hz.E_no_one
  have hd := congrArg v.E he
  have hm : v.E (-2) = 0 := by
    change v.p b.speed ^ 2 * v.dot (-2) = 0
    rw [map_neg, v.d_two, neg_zero, mul_zero]
  rw [v.E_prod z (v.E x), v.E_prod (-2) x, hm] at hd
  apply mul_right_cancel₀ (pow_ne_zero 2 hn)
  linear_combination (v.E x)*hd - v.E (v.E x)*he - h

/-- N4, the affine case in the clock `E`. -/
theorem Ratio.affineE (hx : v.Ratio x) (h : v.E (v.E x) = 0) : v.E x = 0 := by
  by_contra hn
  apply (hx.mul (hx.E.inv hn)).E_no_one
  have hd := congrArg v.E (show x*(v.E x)⁻¹*v.E x = x by
    rw [mul_assoc,inv_mul_cancel₀ hn,mul_one])
  rw [v.E_prod,h,mul_zero,add_zero] at hd
  exact mul_right_cancel₀ hn (hd.trans (one_mul _).symm)

end Clock

/-- The flux coefficient of `H` (V7): `Y H = p (ρ / 2b²) · T λ`, `λ = p (X^j Λ)`. -/
theorem yH_eq (o : b.join.Order j) :
    v.p ((⇑b.X)^[j] b.data.H) = v.p b.cH * v.T (v.p ((⇑b.X)^[j] b.lam)) := by
  have hs := v.order_T b.lam j (v.lower o)
  rw [b.H_eq_c, QS.IsoJoin.coeff b.prodX j _ hs.1, hs.2]

/-- The tracked value `λ` of the `j`-th flux derivative of `Λ`. -/
theorem track_lam (o : b.join.Order j) :
    v.Track (v.p ((⇑b.X)^[j] b.lam)) ((along b.f.X)^[j] (Join.Lam b.join)) :=
  v.track (b.rlam.Xn j) (Join.tower b.join o.pairing j)

theorem ratio_F (o : b.join.Order j) :
    v.Ratio (v.p ((⇑b.X)^[j] b.data.H) / v.p b.data.J) := by
  rw [v.yH_eq o]
  exact Ratio.frac ⟨_, (v.track b.rcH b.trace_cfun).mul (v.track_lam o).T⟩
    ⟨_, v.track b.pair.J (Join.trace_J b.join)⟩ (v.J_ne o)

include v in
/-- Steps 3–4: the slow test is not flat at a point of the join. -/
theorem exclude (o : b.join.Order j) : b.data.obs b.T ≠ 0 := by
  intro hz
  have hw := (v.layer o).obstruction₀ (v.i_ne o) (v.J_ne o) hz
  have hF := v.ratio_F o
  change 3 * (v.E (v.E _))^2 - 2 * v.E _ * v.E (v.E (v.E _)) = 0 at hw
  have h1 := hF.E.wronskianE hw
  have h2 := hF.affineE h1
  have h3 : v.dot (v.p ((⇑b.X)^[j] b.data.H) / v.p b.data.J) = 0 :=
    (mul_eq_zero.mp h2).resolve_left (pow_ne_zero 2 v.speed_ne)
  obtain ⟨r, hr⟩ := hF.constant h3
  -- the law on the join
  have hK : v.p b.cH * v.T (v.p ((⇑b.X)^[j] b.lam)) = v.num r * v.p b.data.J := by
    rw [← v.yH_eq o, ← hr, div_mul_cancel₀ _ (v.J_ne o)]
  have heq := ((v.track b.rcH b.trace_cfun).mul (v.track_lam o).T).equal
    ((Track.num r).mul (v.track b.pair.J (Join.trace_J b.join))) hK
  apply o.exact
  refine Join.lemma2 o.pos o.lower (r := r) (fun y hy => ?_) b.mem
  have h := heq hy
  have hb := (b.reg.b_pos (b.join.inside hy)).ne'
  have hρ := (b.reg.rho_pos (b.join.inside hy)).ne'
  simp only [Pi.mul_apply, Pi.inv_apply] at h
  rw [eq_div_iff hρ]
  field_simp at h
  linear_combination h

end View

theorem second {j : ℕ} (b : Point) (o : b.join.Order j) : b.data.obs b.T ≠ 0 := by
  let hd := b.arc.domain
  let hc := b.arc.charZero
  let hk := charZero_of_injective_algebraMap
    (IsFractionRing.injective b.arc.Q (FractionRing b.arc.Q))
  obtain ⟨v⟩ := b.realize (K := FractionRing b.arc.Q)
  exact v.exclude o

end Point

theorem Join.obs_visible {b : Join} {j : ℕ} (o : b.Order j) {x : E3} (hx : x ∈ b.S) :
    Visible b.f x ((terms b.f).obs (along b.f.T)) :=
  let a : Point := ⟨b,x,hx⟩
  a.pair.obs.visible.mp (a.second o)

end
end QS.Meridian.Iso
