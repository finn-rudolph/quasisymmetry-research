module

public import QS.Proofs.IsoTestLemma2
public import QS.Proofs.IsodynamicJoinFlat
import QS.Proofs.ZeroJoinMeridianCalculus
import QS.Proofs.ZeroJoinMeridianPitch
import QS.Proofs.ZeroJoinHighCurvature
import QS.Proofs.ZeroJoinHighRadial
import QS.Lib.Vector3
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.VectorField
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-! Lane M326. G5 of M287 (the tower): every transverse derivative `X^n Λ` is a trace.

`Tower b n u` is M287's `𝒯ₙ`: `u` is smooth on `U` and `X^m u` agrees on the join with a trace for
`m ≤ n`. It is a ring (T1), closed under inverses of invariant nonvanishing functions (T2),
under `T` once `ℓ k ∈ 𝒯ₙ` (T3), and under changes that are flat at every point of the join (T0).
T4 (`X^m A` constant on the join) and T4′ (`X^m p` constant on the join) give the inputs, and the
induction of M287 runs through `X ρ = ℓ z ρ`, `X b` from G2 (up to a flat error), `ℓ = 1/(b ρ)`,
`X (z ρ) = -ℓ q t ρ` and `X k = T (ℓ q) + ℓ k²`. -/

@[expose] public section

namespace QS.Meridian.Iso

open Set Filter Topology VectorField
open QS.Meridian.High
open QS.FlatJet (Flat)
open scoped ContDiff
noncomputable section

namespace Join

variable {b : Join} {x y : E3} {u v : E3 → ℝ} {n : ℕ}

/-- `u` is smooth on `U` and agrees on the join with a trace. -/
def Base (b : Join) (u : E3 → ℝ) : Prop :=
  ContDiffOn ℝ ∞ u b.U ∧ ∃ w, b.Trace w ∧ EqOn u w b.S

/-- `𝒯ₙ` of M287 G5. -/
def Tower (b : Join) : ℕ → (E3 → ℝ) → Prop
  | 0, u => b.Base u
  | n + 1, u => b.Base u ∧ Tower b n (along b.f.X u)

theorem along_eqOn {W : E3 → E3} (he : EqOn u v b.U) :
    EqOn (along W u) (along W v) b.U := fun _ hx =>
  along_congr (eventually_of_mem (b.reg.isOpen.mem_nhds hx) he)

/-- Functions agreeing on the join have the same tangential derivative there. -/
theorem tangent_eqOn (hu : ContDiffOn ℝ ∞ u b.U) (hv : ContDiffOn ℝ ∞ v b.U)
    (he : EqOn u v b.S) : EqOn (along b.f.T u) (along b.f.T v) b.S := by
  intro y hy
  have hd : ContDiffOn ℝ ∞ (u - v) b.U := hu.sub hv
  have hz : ∀ z ∈ b.S, (u - v) z = 0 := fun z hz => sub_eq_zero.mpr (he hz)
  have hR : along b.f.R (u - v) y = 0 := by
    have h := rotation_deriv hd (b.inside hy)
    have h0 : HasDerivAt (fun φ => (u - v) (rotatePoint b.d.o b.d.e φ y)) 0 0 :=
      (hasDerivAt_const (0 : ℝ) (0 : ℝ)).congr_of_eventuallyEq
        (Eventually.of_forall fun φ => hz _ (b.rotates y hy φ))
    exact h.unique h0
  obtain ⟨p, _, _, _, h₀, _⟩ := path hy hy
  have h := p.scalar_any hd 0
  have h0 : HasDerivAt ((u - v) ∘ p.γ) 0 0 :=
    (hasDerivAt_const (0 : ℝ) (0 : ℝ)).congr_of_eventuallyEq
      (Eventually.of_forall fun s => hz _ (p.stays s))
  have he0 := h.unique h0
  rw [h₀, hR, mul_zero, add_zero] at he0
  have hT : along b.f.T (u - v) y = 0 :=
    (mul_eq_zero.mp he0).resolve_left (b.reg.b_pos (b.inside hy)).ne'
  unfold along at hT ⊢
  rw [fderiv_sub (b.reg.diff hu (b.inside hy)) (b.reg.diff hv (b.inside hy)),
    ContinuousLinearMap.sub_apply, sub_eq_zero] at hT
  exact hT

/-- The bracket `[X, T] = ℓ k T` on functions. -/
theorem T_bracket (hu : ContDiffOn ℝ ∞ u b.U) (hx : x ∈ b.U) :
    along b.f.X (along b.f.T u) x =
      along b.f.T (along b.f.X u) x + b.f.ℓ x * b.f.k x * along b.f.T u x := by
  have h := fderiv_apply_lieBracket (hu.contDiffAt (b.reg.isOpen.mem_nhds hx)) (by simp)
    (b.reg.diff b.reg.smooth_X hx) (b.reg.diff b.reg.smooth_T hx)
  rw [b.reg.bracket_XT hx, map_smul, smul_eq_mul] at h
  unfold along
  linarith

theorem flat_X (hu : ContDiffOn ℝ ∞ u b.U) (hv : ContDiffOn ℝ ∞ v b.U) (hf : Flat (u - v) y)
    (hy : y ∈ b.S) : Flat (along b.f.X u - along b.f.X v) y := by
  have hU := b.reg.isOpen.mem_nhds (b.inside hy)
  refine (hf.along ((hu.sub hv).contDiffAt hU) (b.reg.smooth_X.contDiffAt hU)).congr ?_
  filter_upwards [hU] with z hz
  rw [fderiv_sub (b.reg.diff hu hz) (b.reg.diff hv hz), ContinuousLinearMap.sub_apply]
  rfl

namespace Base

theorem congr (h : b.Base u) (he : EqOn u v b.U) : b.Base v := by
  obtain ⟨hs, w, hw, hwe⟩ := h
  exact ⟨hs.congr fun x hx => (he hx).symm, w, hw,
    fun x hx => (he (b.inside hx)).symm.trans (hwe hx)⟩

theorem of_trace (h : b.Trace u) : b.Base u := ⟨h.smooth, u, h, fun _ _ => rfl⟩

theorem add (hu : b.Base u) (hv : b.Base v) : b.Base (u + v) := by
  obtain ⟨hs, w, hw, he⟩ := hu
  obtain ⟨hs', w', hw', he'⟩ := hv
  exact ⟨hs.add hs', w + w', hw.add hw', fun x hx => by
    simp only [Pi.add_apply, he hx, he' hx]⟩

theorem mul (hu : b.Base u) (hv : b.Base v) : b.Base (u * v) := by
  obtain ⟨hs, w, hw, he⟩ := hu
  obtain ⟨hs', w', hw', he'⟩ := hv
  exact ⟨hs.mul hs', w * w', hw.mul hw', fun x hx => by
    simp only [Pi.mul_apply, he hx, he' hx]⟩

theorem const (c : ℝ) : b.Base (fun _ => c) := of_trace (Trace.const c)

theorem inv (hu : b.Base u) (hi : Inv b.f b.U u) (hz : ∀ x ∈ b.U, u x ≠ 0) :
    b.Base u⁻¹ := by
  obtain ⟨_, w, hw, he⟩ := hu
  exact of_trace ((hw.congr hi fun x hx => (he hx).symm).inv hz)

theorem T (hu : b.Base u) : b.Base (along b.f.T u) := by
  obtain ⟨hs, w, hw, he⟩ := hu
  exact ⟨b.reg.smooth_along b.reg.smooth_T hs, along b.f.T w, hw.T,
    tangent_eqOn hs hw.smooth he⟩

theorem of_const (hs : ContDiffOn ℝ ∞ u b.U) {r : ℝ} (hr : ∀ y ∈ b.S, u y = r) : b.Base u :=
  ⟨hs, _, Trace.const r, fun y hy => hr y hy⟩

theorem flat (hu : b.Base u) (hv : ContDiffOn ℝ ∞ v b.U) (hf : ∀ y ∈ b.S, Flat (u - v) y) :
    b.Base v := by
  obtain ⟨_, w, hw, he⟩ := hu
  refine ⟨hv, w, hw, fun y hy => ?_⟩
  have h := (hf y hy).value
  rw [Pi.sub_apply, sub_eq_zero] at h
  rw [← h]
  exact he hy

end Base

namespace Tower

theorem base : ∀ {n : ℕ} {u : E3 → ℝ}, b.Tower n u → b.Base u
  | 0, _, h => h
  | _ + 1, _, h => h.1

theorem smooth (h : b.Tower n u) : ContDiffOn ℝ ∞ u b.U := h.base.1

theorem mono : ∀ {n : ℕ} {u : E3 → ℝ}, b.Tower (n + 1) u → b.Tower n u
  | 0, _, h => h.1
  | _ + 1, _, h => ⟨h.1, mono h.2⟩

theorem iterate : ∀ {n : ℕ} {u : E3 → ℝ}, b.Tower n u → b.Base ((along b.f.X)^[n] u)
  | 0, _, h => h
  | _ + 1, _, h => by rw [Function.iterate_succ_apply]; exact iterate h.2

theorem congr : ∀ {n : ℕ} {u v : E3 → ℝ}, b.Tower n u → EqOn u v b.U → b.Tower n v
  | 0, _, _, h, he => Base.congr h he
  | _ + 1, _, _, h, he => ⟨Base.congr h.1 he, congr h.2 (along_eqOn he)⟩

theorem add : ∀ {n : ℕ} {u v : E3 → ℝ}, b.Tower n u → b.Tower n v → b.Tower n (u + v)
  | 0, _, _, hu, hv => Base.add hu hv
  | _ + 1, _, _, hu, hv => ⟨Base.add hu.1 hv.1, (add hu.2 hv.2).congr fun _ hx =>
      (along_add (b.reg.diff hu.smooth hx) (b.reg.diff hv.smooth hx)).symm⟩

theorem mul : ∀ {n : ℕ} {u v : E3 → ℝ}, b.Tower n u → b.Tower n v → b.Tower n (u * v)
  | 0, _, _, hu, hv => Base.mul hu hv
  | _ + 1, _, _, hu, hv => ⟨Base.mul hu.1 hv.1,
      ((mul hu.2 hv.mono).add (mul hu.mono hv.2)).congr fun _ hx =>
        (along_mul (b.reg.diff hu.smooth hx) (b.reg.diff hv.smooth hx)).symm⟩

theorem const : ∀ {n : ℕ} (c : ℝ), b.Tower n (fun _ => c)
  | 0, c => Base.const c
  | _ + 1, c => ⟨Base.const c, (const 0).congr fun _ _ => by simp [along]⟩

theorem neg (h : b.Tower n u) : b.Tower n (-u) :=
  ((const (-1)).mul h).congr fun _ _ => by simp

theorem sub (hu : b.Tower n u) (hv : b.Tower n v) : b.Tower n (u - v) :=
  (hu.add hv.neg).congr fun _ _ => by simp [sub_eq_add_neg]

theorem along_inv (hu : ContDiffOn ℝ ∞ u b.U) (hz : ∀ x ∈ b.U, u x ≠ 0) (hx : x ∈ b.U) :
    along b.f.X u⁻¹ x = -1 * (along b.f.X u x * ((u x)⁻¹ * (u x)⁻¹)) := by
  have hd := (hasDerivAt_inv (hz x hx)).comp_hasFDerivAt x (b.reg.diff hu hx).hasFDerivAt
  unfold along
  change fderiv ℝ ((fun y => y⁻¹) ∘ u) x (b.f.X x) = _
  rw [hd.fderiv, ContinuousLinearMap.smul_apply, smul_eq_mul]
  have := hz x hx
  field_simp

theorem inv (hi : Inv b.f b.U u) (hz : ∀ x ∈ b.U, u x ≠ 0) :
    ∀ {n : ℕ}, b.Tower n u → b.Tower n u⁻¹
  | 0, h => Base.inv h hi hz
  | _ + 1, h => ⟨Base.inv h.1 hi hz,
      ((const (-1)).mul (h.2.mul ((inv hi hz h.mono).mul (inv hi hz h.mono)))).congr
        fun _ hx => (along_inv hi.smooth hz hx).symm⟩

/-- T3. -/
theorem tangent : ∀ {n : ℕ} {u : E3 → ℝ}, b.Tower n (b.f.ℓ * b.f.k) → b.Tower n u →
    b.Tower n (along b.f.T u)
  | 0, _, _, hu => Base.T hu
  | _ + 1, _, hk, hu => ⟨Base.T hu.1,
      ((tangent hk.mono hu.2).add (hk.mono.mul (tangent hk.mono hu.mono))).congr
        fun _ hx => (T_bracket hu.smooth hx).symm⟩

theorem of_const : ∀ {n : ℕ} {u : E3 → ℝ}, ContDiffOn ℝ ∞ u b.U →
    (∀ m, ∃ r : ℝ, ∀ y ∈ b.S, (along b.f.X)^[m] u y = r) → b.Tower n u
  | 0, _, hs, hc => by obtain ⟨r, hr⟩ := hc 0; exact Base.of_const hs hr
  | _ + 1, _, hs, hc => by
    obtain ⟨r, hr⟩ := hc 0
    refine ⟨Base.of_const hs hr, of_const (b.reg.smooth_along b.reg.smooth_X hs) fun m => ?_⟩
    obtain ⟨r', hr'⟩ := hc (m + 1)
    exact ⟨r', fun y hy => by rw [← Function.iterate_succ_apply]; exact hr' y hy⟩

/-- T0. -/
theorem flat : ∀ {n : ℕ} {u v : E3 → ℝ}, b.Tower n u → ContDiffOn ℝ ∞ v b.U →
    (∀ y ∈ b.S, Flat (u - v) y) → b.Tower n v
  | 0, _, _, hu, hv, hf => Base.flat hu hv hf
  | _ + 1, _, _, hu, hv, hf => ⟨Base.flat hu.1 hv hf,
      flat hu.2 (b.reg.smooth_along b.reg.smooth_X hv) fun y hy =>
        flat_X hu.smooth hv (hf y hy) hy⟩

end Tower

/-! ### The inputs -/

/-- **Open (T4 of M287).** The transverse derivatives of the pairing are constant on the join. -/
theorem T4 (b : Join) (m : ℕ) : ∃ r : ℝ, ∀ y ∈ b.S, (along b.f.X)^[m] b.f.A y = r := sorry

/-- **Open (T4′ of M287).** The transverse derivatives of the pressure are constant on the
join. -/
theorem T4' (b : Join) (m : ℕ) : ∃ r : ℝ, ∀ y ∈ b.S, (along b.f.X)^[m] b.d.p y = r := sorry

/-- **Open (G2 to all orders).** The normal derivative of the pressure is the reference Lorentz
form on `X` up to a function flat at every point of the join. -/
theorem G2_flat (hy : y ∈ b.S) : Flat (along b.f.X b.d.p - forceAlong b.f.star b.f.X) y := sorry

/-- G2 for the reference field, on `U`: `X Λ = 2 ℓ b² β - 2 ⟨curl star × star, X⟩`. -/
theorem lam_X (hx : x ∈ b.U) :
    along b.f.X (Lam b) x = 2 * (b.f.ℓ x * (b.f.b x ^ 2 * (terms b.f).β x)) -
      2 * forceAlong b.f.star b.f.X x := by
  have hs := b.reg.diff b.reg.smooth_star hx
  have hsq : fderiv ℝ (fun y => inner ℝ (b.f.star y) (b.f.star y)) x (b.f.N x) =
      along b.f.N (Lam b) x := by
    unfold along
    congr 1
    exact Filter.EventuallyEq.fderiv_eq (Filter.eventually_of_mem
      (b.reg.isOpen.mem_nhds hx) fun y hy => star_sq hy)
  have h2 : inner ℝ (fderiv ℝ b.f.star x (b.f.N x)) (b.f.star x) =
      along b.f.N (Lam b) x / 2 := by
    rw [fderiv_inner_apply ℝ hs hs,
      real_inner_comm (fderiv ℝ b.f.star x (b.f.N x))] at hsq
    linarith
  unfold forceAlong
  rw [along_X, Meridian.X, map_smul, inner_smul_right, inner_smul_left, RCLike.conj_to_real,
    N_dstar hx, h2]
  ring

theorem smooth_force : ContDiffOn ℝ ∞ (forceAlong b.f.star b.f.X) b.U := by
  have hd : ContDiffOn ℝ ∞ (fderiv ℝ b.f.star) b.U :=
    b.reg.smooth_star.fderiv_of_isOpen b.reg.isOpen (by simp)
  exact ((hd.clm_apply b.reg.smooth_star).inner ℝ b.reg.smooth_X).sub
    ((hd.clm_apply b.reg.smooth_X).inner ℝ b.reg.smooth_star)

theorem tower_A (n : ℕ) : b.Tower n b.f.A := Tower.of_const b.reg.smooth_A (T4 b)

theorem tower_Xp (n : ℕ) : b.Tower n (along b.f.X b.d.p) :=
  Tower.of_const (b.reg.smooth_along b.reg.smooth_X p_smooth) fun m => by
    obtain ⟨r, hr⟩ := T4' b (m + 1)
    exact ⟨r, fun y hy => by rw [← Function.iterate_succ_apply]; exact hr y hy⟩

theorem tower_F (n : ℕ) : b.Tower n (forceAlong b.f.star b.f.X) :=
  (tower_Xp n).flat smooth_force fun _ hy => G2_flat hy

/-! ### The frame identities on `U` -/

theorem X_rho (hx : x ∈ b.U) : along b.f.X b.f.ρ x = b.f.ℓ x * (b.f.z x * b.f.ρ x) := by
  rw [along_X]
  exact congrArg (b.f.ℓ x * ·) (div_mul_cancel₀ _ (b.reg.rho_pos hx).ne').symm

theorem X_zrho (hx : x ∈ b.U) :
    along b.f.X (b.f.z * b.f.ρ) x = -(b.f.ℓ x * (b.f.q x * (b.f.t x * b.f.ρ x))) := by
  have he : EqOn (b.f.z * b.f.ρ) (fun y => -inner ℝ b.f.e (b.f.T y)) b.U := fun y hy => by
    simp only [Pi.mul_apply]
    rw [axis_T b.reg hy, neg_neg]
  rw [along_eqOn he hx, along_X]
  simp only [along, fderiv_fun_neg, ContinuousLinearMap.neg_apply]
  rw [fderiv_inner_apply ℝ (differentiableAt_const _) (b.reg.diff b.reg.smooth_T hx),
    b.reg.dT_N hx, real_inner_smul_right, fderiv_const_apply,
    ContinuousLinearMap.zero_apply, inner_zero_left, add_zero, axis_N b.reg hx]
  ring

theorem inv_b' : Inv b.f b.U b.f.b := ⟨b.reg.smooth_b, fun _ hx => b.reg.inv_b hx⟩
theorem inv_rho' : Inv b.f b.U b.f.ρ := ⟨b.reg.smooth_rho, fun x _ => b.reg.inv_rho x⟩

theorem tower_ell (hb : b.Tower n b.f.b) (hρ : b.Tower n b.f.ρ) : b.Tower n b.f.ℓ :=
  ((hb.mul hρ).inv (inv_b'.mul inv_rho') fun x hx =>
    mul_ne_zero (b.reg.b_pos hx).ne' (b.reg.rho_pos hx).ne').congr fun x hx =>
      (eq_inv_of_mul_eq_one_left (by rw [Pi.mul_apply, ← mul_assoc]; exact b.reg.ell_mul_b_rho hx)).symm

/-- The induction hypothesis `P(n)` of M287 G5. -/
structure Gen (b : Join) (n : ℕ) : Prop where
  hb : b.Tower n b.f.b
  hρ : b.Tower n b.f.ρ
  hk : b.Tower n b.f.k
  hz : b.Tower n b.f.z
  hℓ : b.Tower n b.f.ℓ

theorem gen_zero : Gen b 0 :=
  ⟨Base.of_trace b.trace_b, Base.of_trace b.trace_rho, Base.of_trace b.trace_k,
    Base.of_trace b.trace_z, tower_ell (Base.of_trace b.trace_b) (Base.of_trace b.trace_rho)⟩

theorem Gen.ρρ (G : Gen b n) :
    b.Tower n (b.f.ρ * b.f.ρ)⁻¹ :=
  (G.hρ.mul G.hρ).inv (inv_rho'.mul inv_rho') fun x hx =>
    mul_ne_zero (b.reg.rho_pos hx).ne' (b.reg.rho_pos hx).ne'

theorem Gen.t (G : Gen b n) : b.Tower n b.f.t :=
  ((Tower.tangent (G.hℓ.mul G.hk) G.hρ).mul (G.hρ.inv inv_rho' fun x hx =>
    (b.reg.rho_pos hx).ne')).congr fun _ _ => (div_eq_mul_inv _ _).symm

theorem Gen.g (G : Gen b n) : b.Tower n b.f.g :=
  ((Tower.tangent (G.hℓ.mul G.hk) G.hb).mul (G.hb.inv inv_b' fun x hx =>
    (b.reg.b_pos hx).ne')).congr fun _ _ => (div_eq_mul_inv _ _).symm

theorem Gen.q (G : Gen b n) : b.Tower n b.f.q :=
  (G.g.neg.sub G.t).congr fun x hx => by
    simp only [Pi.sub_apply, Pi.neg_apply]
    linarith [b.reg.g_eq hx]

theorem Gen.β (G : Gen b n) : b.Tower n (terms b.f).β := by
  have hbi := G.hb.inv inv_b' fun x hx => (b.reg.b_pos hx).ne'
  have hL := (tower_A n).mul hbi
  refine (G.hk.sub ((hL.mul (hL.mul G.ρρ)).mul G.hz)).congr fun x hx => ?_
  simp only [Pi.sub_apply, Pi.mul_apply, Pi.inv_apply]
  show _ = b.f.k x - b.f.L x * b.f.pitch x * b.f.z x
  simp only [Meridian.L, Meridian.pitch]
  ring

theorem lam_eq (hx : x ∈ b.U) :
    (b.f.b * b.f.b + b.f.A * b.f.A * (b.f.ρ * b.f.ρ)⁻¹) x = Lam b x := by
  have hb := (b.reg.b_pos hx).ne'
  have hρ := (b.reg.rho_pos hx).ne'
  simp only [Lam, Pi.add_apply, Pi.mul_apply, Pi.inv_apply, Pi.pow_apply, Pi.one_apply,
    Meridian.η, Meridian.L, Meridian.pitch]
  field_simp

theorem Gen.succ (G : Gen b n) : Gen b (n + 1) := by
  have hρ' : b.Tower (n + 1) b.f.ρ :=
    ⟨G.hρ.base, (G.hℓ.mul (G.hz.mul G.hρ)).congr fun _ hx => (X_rho hx).symm⟩
  have hρρ' : b.Tower (n + 1) (b.f.ρ * b.f.ρ)⁻¹ :=
    (hρ'.mul hρ').inv (inv_rho'.mul inv_rho') fun x hx =>
      mul_ne_zero (b.reg.rho_pos hx).ne' (b.reg.rho_pos hx).ne'
  have hc' := ((tower_A (n + 1)).mul (tower_A (n + 1))).mul hρρ'
  -- `X b` from G2
  have h2b : b.Tower n ((fun _ => (2 : ℝ)) * b.f.b)⁻¹ :=
    ((Tower.const 2).mul G.hb).inv (Inv.mul ⟨contDiffOn_const, fun _ _ _ => rfl⟩ inv_b')
      fun x hx => mul_ne_zero two_ne_zero (b.reg.b_pos hx).ne'
  have hXb : b.Tower n (along b.f.X b.f.b) := by
    refine ((((Tower.const 2).mul (G.hℓ.mul ((G.hb.mul G.hb).mul G.β))).sub
      (((Tower.const 2).mul (tower_F n)).add hc'.2)).mul h2b).congr fun x hx => ?_
    have hb := (b.reg.b_pos hx).ne'
    have h1 := lam_X (b := b) hx
    have hdb := b.reg.diff b.reg.smooth_b hx
    have hdc : DifferentiableAt ℝ (b.f.A * b.f.A * (b.f.ρ * b.f.ρ)⁻¹) x :=
      b.reg.diff hc'.smooth hx
    have h2 : along b.f.X (Lam b) x =
        along b.f.X b.f.b x * b.f.b x + b.f.b x * along b.f.X b.f.b x +
          along b.f.X (b.f.A * b.f.A * (b.f.ρ * b.f.ρ)⁻¹) x := by
      rw [← along_eqOn (fun y hy => lam_eq hy) hx, along_add (hdb.mul hdb) hdc,
        along_mul hdb hdb]
    simp only [Pi.sub_apply, Pi.mul_apply, Pi.add_apply, Pi.inv_apply]
    field_simp
    linear_combination (-1 : ℝ) * h1 + h2
  have hb' : b.Tower (n + 1) b.f.b := ⟨G.hb.base, hXb⟩
  have hℓ' := tower_ell hb' hρ'
  have hzρ' : b.Tower (n + 1) (b.f.z * b.f.ρ) :=
    ⟨(G.hz.mul G.hρ).base, (G.hℓ.mul (G.q.mul (G.t.mul G.hρ))).neg.congr fun _ hx =>
      (X_zrho hx).symm⟩
  have hz' : b.Tower (n + 1) b.f.z :=
    (hzρ'.mul (hρ'.inv inv_rho' fun x hx => (b.reg.rho_pos hx).ne')).congr fun x hx => by
      have := (b.reg.rho_pos hx).ne'
      simp only [Pi.mul_apply, Pi.inv_apply]
      field_simp
  have hk' : b.Tower (n + 1) b.f.k :=
    ⟨G.hk.base, ((Tower.tangent (G.hℓ.mul G.hk) (G.hℓ.mul G.q)).add
      ((G.hℓ.mul G.hk).mul G.hk)).congr fun _ hx => (curvature_X b.reg hx).symm⟩
  exact ⟨hb', hρ', hk', hz', hℓ'⟩

theorem gen : ∀ n, Gen b n
  | 0 => gen_zero
  | n + 1 => (gen n).succ

/-- G5 of M287 (the tower). -/
theorem tower (b : Join) (_hα : b.α b.c ≠ 0) (n : ℕ) :
    b.Trace ((along b.f.X)^[n] (Lam b)) := by
  have G := gen (b := b) n
  have hL : b.Tower n (Lam b) :=
    ((G.hb.mul G.hb).add (((tower_A n).mul (tower_A n)).mul G.ρρ)).congr fun _ hx =>
      lam_eq hx
  obtain ⟨_, w, hw, he⟩ := hL.iterate
  exact hw.congr (inv_Xn inv_Lam n) fun x hx => (he hx).symm

end Join
end
end QS.Meridian.Iso
