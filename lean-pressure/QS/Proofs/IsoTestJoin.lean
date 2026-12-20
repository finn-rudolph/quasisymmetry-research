module

public import QS.Defs.IsodynamicReference
public import QS.Proofs.ZeroJoinHighCurve
import QS.Proofs.NonzeroJoinLines
import QS.Proofs.ZeroJoinTorus
import QS.Proofs.ZeroJoinSlab
import QS.Proofs.PropagateFlow
public import QS.Statements.MagneticTimeAnalytic
import QS.Proofs.MagneticTimeAnalytic
import QS.Lib.FrenetCross
import QS.Lib.Vector3
public import Mathlib.Analysis.Analytic.Order
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.Analytic
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-! Lane M326. The geometry of 34's two coefficient tests at an isodynamic join with
any pairing (M287 §1.2 and §2.0, P1–P2). `Iso.Join` is 34's `Meridian.High.Join` without
`ha : α c = 0` and without the angular leaves: it carries the hypotheses of Proposition A
(`QS.IsodynamicJoinTests`) except the pairing and the order. The magnetic paths move with
velocity `B = b (T + pitch R)` on the join. -/

@[expose] public section

namespace QS.Meridian.Iso

open Set Filter Topology NonzeroJoin
open QS.Meridian.High
open scoped ContDiff
noncomputable section

/-- The hypotheses of Proposition A that the geometry of the tests reads. -/
structure Join where
  d : IsoJoin
  c : ℝ
  α : ℝ → ℝ
  U : Set E3
  core : d.Core
  orbit : d.Orbit
  speed : d.a d.t₀ ≠ 0
  center : d.Center c
  adapted : d.Adapted α U
  jets : d.Jets α

/-- P1: `lines_return` of 34 (`ZeroJoinHighPath`) with the orbit of the action given in
one joint chart of the leaf, instead of the angular leaves. -/
theorem lines_return' {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (band : IsRegularBand V B p s I)
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ}
    (act : IsRegularAngularAction V B s I Φ K Ψ A a) {t : ℝ} (ht : t ∈ I) (ha : a t ≠ 0)
    {X : ℝ × ℝ → E3} {M N : ℤ} (hX : IsJointChart (leaf V s t) B s X)
    (horb : HasAngularOrbit Φ K X M N 1)
    {y z : E3} (hy : y ∈ leaf V s t) (hz : z ∈ leaf V s t) :
    ∃ (γ : ℝ → E3) (τ₁ w : ℝ), τ₁ ≠ 0 ∧ IsMagneticTrajectory (leaf V s t) B univ γ ∧
      γ 0 = y ∧ γ τ₁ = Φ w z := by
  set k : ℝ × ℝ := (1:ℝ) • ((N : ℝ), (M : ℝ)) with hk
  have hK : ∀ u, K (X u) = fderiv ℝ X u k := fun u => (horb u).1
  have hΦ : ∀ u, ∀ v : ℝ, Φ v (X u) = X (u + v • k) := fun u => (horb u).2
  obtain ⟨β, hβ⟩ := chart_field_direction band hX
  have hdet := chart_independent band act ha hX hβ hK
  have hrange : Set.range X = leaf V s t := hX.range_eq
  obtain ⟨uy, rfl⟩ : y ∈ Set.range X := hrange ▸ hy
  obtain ⟨u, hu⟩ : z ∈ Set.range X := hrange ▸ hz
  obtain ⟨uz, rfl, htime⟩ : ∃ v, X v = z ∧ (v - uy).1*k.2 - k.1*(v - uy).2 ≠ 0 := by
    by_cases h : (u - uy).1*k.2 - k.1*(u - uy).2 = 0
    · simp only [Prod.fst_sub,Prod.snd_sub] at h
      by_cases h2 : k.2 = 0
      · have h1 : k.1 ≠ 0 := fun he => hdet (by simp [he,h2])
        refine ⟨(u.1,u.2+2*Real.pi), ((hX.fibers _ _).2
          ⟨⟨0,by simp⟩,⟨1,by simp⟩⟩).trans hu, ?_⟩
        simp only [Prod.fst_sub,Prod.snd_sub]
        rw [show (u.1 - uy.1) * k.2 - k.1 * (u.2+2*Real.pi - uy.2) = -(k.1 * (2*Real.pi)) by
          linear_combination h]
        exact neg_ne_zero.mpr (mul_ne_zero h1 (by positivity))
      · refine ⟨(u.1+2*Real.pi,u.2), ((hX.fibers _ _).2
          ⟨⟨1,by simp⟩,⟨0,by simp⟩⟩).trans hu, ?_⟩
        simp only [Prod.fst_sub,Prod.snd_sub]
        rw [show (u.1+2*Real.pi - uy.1)*k.2 - k.1*(u.2 - uy.2) = 2*Real.pi*k.2 by
          linear_combination h]
        exact mul_ne_zero (by positivity) h2
    · exact ⟨u,hu,h⟩
  set d := uz - uy
  set Dt := β.1 * k.2 - β.2 * k.1
  set τ₁ := (d.1 * k.2 - k.1 * d.2) / Dt
  set w := (β.2 * d.1 - β.1 * d.2) / Dt
  have hmeet : uy + τ₁ • β = uz + w • k := by
    have hd : uz = uy + d := by simp [d]
    rw [hd]
    ext
    · simp only [Prod.fst_add, Prod.smul_fst, smul_eq_mul, τ₁, w]
      field_simp
      ring
    · simp only [Prod.snd_add, Prod.smul_snd, smul_eq_mul, τ₁, w]
      field_simp
      ring
  have hXd : Differentiable ℝ X := hX.contDiff.differentiable (by simp)
  set c : ℝ → E3 := fun τ => X (uy + τ • β) with hc
  have hcS : ∀ τ, c τ ∈ leaf V s t := fun τ => hrange ▸ ⟨_, rfl⟩
  have hcd : ∀ τ, HasDerivAt c ((strengthSq B (c τ))⁻¹ • B (c τ)) τ := by
    intro τ
    have h1 : HasDerivAt (fun τ : ℝ => uy + τ • β) β τ := by
      simpa using ((hasDerivAt_id τ).smul_const β).const_add uy
    have := (hXd (uy + τ • β)).hasFDerivAt.comp_hasDerivAt τ h1
    rw [hβ] at this
    exact this
  have hFcont : ContinuousOn (strengthSq B) V := by
    have := band.equilibrium.field_smooth.continuousOn
    exact (continuous_norm.comp_continuousOn this).pow 2
  have hcc : Continuous c := continuous_iff_continuousAt.mpr fun τ => (hcd τ).continuousAt
  have hGc : Continuous fun τ => strengthSq B (c τ) :=
    hFcont.comp_continuous hcc fun τ => (hcS τ).1
  have hGpos : ∀ τ, 0 < strengthSq B (c τ) := fun τ => by
    simp only [strengthSq]
    exact pow_pos (norm_pos_iff.mpr (band.equilibrium.nonzero _ (hcS τ).1)) 2
  obtain ⟨C, hC⟩ := (band.label.compact t ht).bddAbove_image
    (hFcont.mono fun x hx => hx.1)
  have hCb : ∀ τ, strengthSq B (c τ) ≤ C := fun τ => hC ⟨c τ, hcS τ, rfl⟩
  obtain ⟨γ, σ₁, hn, hγ, hγ0, hγ1⟩ :=
    reparam_ne hcS hcd hGc hGpos hCb τ₁ (div_ne_zero htime hdet)
  refine ⟨γ, σ₁, w, hn, hγ, ?_, ?_⟩
  · rw [hγ0]; simp [c]
  · rw [hγ1, hΦ]
    simp only [c, hmeet]

namespace Join

variable (b : Join)

/-- 34's reference of the join. -/
abbrev f : Meridian := Meridian.reference b.d.o b.d.e b.d.Ψ b.α
abbrev S : Set E3 := b.d.S
abbrev B : E3 → E3 := b.d.B

theorem adapted_ref : b.f.Adapted b.U b.d.V b.d.Ψ b.d.s b.d.A :=
  ⟨⟨b.adapted.isOpen, b.core.unit, b.adapted.stable,
     orbitMean_rotatePoint b.core.unit b.d.o b.d.Ψ,
     b.adapted.smooth, b.adapted.profile, b.adapted.axis, b.adapted.submersion⟩,
    b.adapted.subset, b.adapted.actual, b.adapted.actualSmooth, b.adapted.nonzero⟩

theorem reg : b.f.Regular b.U := b.adapted_ref.regular
theorem inside : b.S ⊆ b.U := b.adapted.inside
theorem compact : IsCompact b.S := b.core.band.label.compact _ b.core.mem
theorem rotates : ∀ x ∈ b.S, ∀ φ, rotatePoint b.d.o b.d.e φ x ∈ b.S :=
  rotatePoint_mem_leaf b.core.action.action b.core.unit b.core.action.label_invariant
    (eqOn_of_matchesRotationToAllOrders b.core.flat)

variable {b} {x y : E3} {u v : E3 → ℝ}

theorem flux (hx : x ∈ b.S) : b.f.ψ x = b.c := by
  have h := congrArg (fun u => u 0) (b.jets x hx 0).1
  simp only [iteratedFDeriv_zero_apply] at h
  exact h.symm.trans (b.center x hx)

/-- M287 `pair'`: the reference pairing is the constant `α c` on the join. -/
theorem pair (hx : x ∈ b.S) : b.f.A x = b.α b.c := by
  rw [Meridian.A, flux hx]
  rfl

/-- M287 `field'`: the field is the reference field on the join. -/
theorem field (hx : x ∈ b.S) : b.B x = b.f.star x := by
  have he := congrArg (fun u => u 0) (b.jets x hx 0).2
  simp only [iteratedFDeriv_zero_apply] at he
  exact he

/-- The reference field in its two components, `b T + (A/ρ²) R`. -/
theorem star_eq (hx : x ∈ b.U) :
    b.f.star x = b.f.b x • b.f.T x + (b.f.A x / b.f.ρ x ^ 2) • b.f.R x := by
  rw [Meridian.star, Meridian.P, smul_add, smul_smul]
  congr 2
  have hb := (b.reg.b_pos hx).ne'
  unfold Meridian.pitch Meridian.L
  field_simp

/-- The paths of the join: magnetic field lines on the leaf. -/
structure Path (b : Join) where
  γ : ℝ → E3
  stays : ∀ t, γ t ∈ b.S
  velocity : ∀ t, HasDerivAt γ (b.B (γ t)) t

/-- P2: a field line from `x` reaches the rotation orbit of `y` at a nonzero time. -/
theorem path (hx : x ∈ b.S) (hy : y ∈ b.S) :
    ∃ (p : b.Path) (t w : ℝ), t ≠ 0 ∧ p.γ 0 = x ∧ p.γ t = rotatePoint b.d.o b.d.e w y := by
  obtain ⟨Y, M, N, hY, horb⟩ := b.orbit
  obtain ⟨γ,t,w,hn,hγ,h₀,h₁⟩ :=
    lines_return' b.core.band b.core.action b.core.mem b.speed hY horb hx hy
  let p : b.Path := ⟨γ,fun t => hγ.interior (mem_univ t),
    fun t => (hγ.velocity t trivial).hasDerivAt univ_mem⟩
  exact ⟨p,t,w,hn,h₀,h₁.trans (flow_eq_rotatePoint_on_leaf b.core.action.action b.core.unit
    b.core.action.label_invariant (eqOn_of_matchesRotationToAllOrders b.core.flat) y hy w)⟩

/-- The derivative along the rotation of an invariant-free smooth function at a point of `U`. -/
theorem rotation_deriv (hu : ContDiffOn ℝ ∞ u b.U) (hx : x ∈ b.U) :
    HasDerivAt (fun φ => u (rotatePoint b.d.o b.d.e φ x)) (along b.f.R u x) 0 := by
  have ht := hasDerivAt_rotatePoint (o := b.d.o) b.core.unit x 0
  rw [rotatePoint_zero] at ht
  have hd : HasFDerivAt u (fderiv ℝ u x) (rotatePoint b.d.o b.d.e 0 x) := by
    rw [rotatePoint_zero]; exact (b.reg.diff hu hx).hasFDerivAt
  exact hd.comp_hasDerivAt (0:ℝ) ht

namespace Path

variable (p : b.Path)

theorem onU (t) : p.γ t ∈ b.U := b.inside (p.stays t)
theorem pos (t) : 0 < b.f.b (p.γ t) := b.reg.b_pos (p.onU t)

theorem velocity' (t) : HasDerivAt p.γ (b.f.star (p.γ t)) t := by
  rw [← field (p.stays t)]; exact p.velocity t

theorem curve (t) : AnalyticAt ℝ p.γ t := by
  have h : IsMagneticTrajectory b.d.V b.B univ p.γ :=
    ⟨isOpen_univ,ordConnected_univ,univ_nonempty,fun {t} _ => (p.stays t).1,
      fun t _ => (p.velocity t).hasDerivWithinAt⟩
  have he := b.core.band.equilibrium
  have hm : IsScalarMHD b.d.V b.B b.d.p :=
    ⟨he.isOpen,he.field_smooth,he.pressure_smooth,he.solenoidal,he.balance⟩
  exact (MagneticTimeAnalytic.proof _ _ _ hm).1 _ _ h t trivial

/-- The derivative of a smooth function along a path. -/
theorem scalar_any (hu : ContDiffOn ℝ ∞ u b.U) (t) :
    HasDerivAt (u ∘ p.γ) (b.f.b (p.γ t) *
      (along b.f.T u (p.γ t) + b.f.pitch (p.γ t) * along b.f.R u (p.γ t))) t := by
  have h := (b.reg.diff hu (p.onU t)).hasFDerivAt.comp_hasDerivAt t (p.velocity' t)
  rwa [Meridian.star, map_smul, smul_eq_mul, ← along, along_P] at h

/-- P4: the derivative of an invariant function along a path. -/
theorem scalar (hu : Inv b.f b.U u) (t) :
    HasDerivAt (u ∘ p.γ) (b.f.b (p.γ t) * along b.f.T u (p.γ t)) t := by
  have h := p.scalar_any hu.smooth t
  rwa [R_invariant b.reg.unit (b.reg.diff hu.smooth (p.onU t)) (hu.eq _ (p.onU t)),
    mul_zero, add_zero] at h

theorem slope (hu : Inv b.f b.U u) :
    deriv (u ∘ p.γ) = (b.f.b ∘ p.γ) * (along b.f.T u ∘ p.γ) :=
  funext fun t => (p.scalar hu t).deriv

theorem cross_an {u v : ℝ → E3} {t} (hu : AnalyticAt ℝ u t) (hv : AnalyticAt ℝ v t) :
    AnalyticAt ℝ (fun s => cross (u s) (v s)) t := by
  apply ContDiffAt.analyticAt
  rw [← contDiffWithinAt_univ]
  obtain ⟨U,hU,h⟩ := (hu.contDiffAt (n := ω)).contDiffOn le_rfl (fun _ => rfl)
  obtain ⟨V,hV,h'⟩ := (hv.contDiffAt (n := ω)).contDiffOn le_rfl (fun _ => rfl)
  exact ((contDiffOn_cross (h.mono inter_subset_left)
    (h'.mono inter_subset_right)).contDiffAt (inter_mem hU hV)).contDiffWithinAt

theorem R_an (t) : AnalyticAt ℝ (b.f.R ∘ p.γ) t :=
  cross_an analyticAt_const ((p.curve t).sub analyticAt_const)

theorem rho_an (t) : AnalyticAt ℝ (b.f.ρ ∘ p.γ) t :=
  ((p.R_an t).contDiffAt.norm ℝ (b.reg.axis _ (p.onU t))).analyticAt

/-- The toroidal part of the velocity, `(α c / ρ²) R`, is analytic along a path. -/
theorem tor_an (t) :
    AnalyticAt ℝ (fun s => (b.α b.c / b.f.ρ (p.γ s) ^ 2) • b.f.R (p.γ s)) t :=
  (analyticAt_const.div ((p.rho_an t).pow 2)
    (pow_ne_zero _ (b.reg.rho_pos (p.onU t)).ne')).smul (p.R_an t)

theorem bT_eq (s) : b.f.b (p.γ s) • b.f.T (p.γ s) =
    deriv p.γ s - (b.α b.c / b.f.ρ (p.γ s) ^ 2) • b.f.R (p.γ s) := by
  rw [(p.velocity' s).deriv, star_eq (p.onU s), pair (p.stays s)]
  abel

/-- P5: the poloidal speed is analytic along a path. -/
theorem speed_an (t) : AnalyticAt ℝ (b.f.b ∘ p.γ) t := by
  have h : b.f.b ∘ p.γ = fun r =>
      ‖deriv p.γ r - (b.α b.c / b.f.ρ (p.γ r) ^ 2) • b.f.R (p.γ r)‖ := by
    funext r
    rw [← p.bT_eq, norm_smul, b.reg.norm_T (p.onU r), mul_one, Real.norm_eq_abs,
      abs_of_pos (p.pos r)]
    rfl
  rw [h]
  apply ContDiffAt.analyticAt
  refine ((p.curve t).deriv.sub (p.tor_an t)).contDiffAt.norm ℝ ?_
  rw [Pi.sub_apply, ← p.bT_eq]
  exact smul_ne_zero (p.pos t).ne' (norm_ne_zero_iff.mp (by rw [b.reg.norm_T (p.onU t)]; simp))

theorem along_an (hu : Inv b.f b.U u)
    (ha : ∀ t, AnalyticAt ℝ (u ∘ p.γ) t) (t) :
    AnalyticAt ℝ (along b.f.T u ∘ p.γ) t := by
  have h : along b.f.T u ∘ p.γ = deriv (u ∘ p.γ) / (b.f.b ∘ p.γ) := by
    rw [p.slope hu]
    funext r
    simp only [Pi.div_apply,Pi.mul_apply,Function.comp_apply]
    exact (mul_div_cancel_left₀ _ (p.pos r).ne').symm
  rw [h]
  exact (ha t).deriv.div (p.speed_an t) (p.pos t).ne'

/-- P6. -/
theorem T_an (t) : AnalyticAt ℝ (b.f.T ∘ p.γ) t := by
  have he : b.f.T ∘ p.γ = fun s => (b.f.b (p.γ s))⁻¹ •
      (deriv p.γ s - (b.α b.c / b.f.ρ (p.γ s) ^ 2) • b.f.R (p.γ s)) := by
    funext s
    rw [← p.bT_eq, inv_smul_smul₀ (p.pos s).ne']
    rfl
  rw [he]
  exact ((p.speed_an t).inv (p.pos t).ne').smul ((p.curve t).deriv.sub (p.tor_an t))

theorem N_an (t) : AnalyticAt ℝ (b.f.N ∘ p.γ) t := by
  rw [show b.f.N ∘ p.γ = fun s => cross (b.f.T (p.γ s)) (b.f.E (p.γ s))
    from funext fun s => (b.reg.cross_TE (p.onU s)).symm]
  exact cross_an (p.T_an t)
    (((p.rho_an t).inv (b.reg.rho_pos (p.onU t)).ne').smul (p.R_an t))

/-- The derivative of the tangent along the reference field. -/
theorem dT_star (hx : x ∈ b.U) :
    inner ℝ (fderiv ℝ b.f.T x (b.f.star x)) (b.f.N x) = b.f.b x * b.f.k x := by
  rw [Meridian.star, Meridian.P, map_smul, map_add, map_smul, b.reg.dT_T hx, b.reg.dT_R hx,
    inner_smul_left, inner_add_left, inner_smul_left, inner_smul_left, inner_smul_left,
    real_inner_self_eq_norm_sq, b.reg.norm_N hx, real_inner_comm, b.reg.NR hx]
  simp

/-- P7. -/
theorem k_an (t) : AnalyticAt ℝ (b.f.k ∘ p.γ) t := by
  have he : b.f.k ∘ p.γ = fun s => inner ℝ ((b.f.b (p.γ s))⁻¹ •
      deriv (b.f.T ∘ p.γ) s) (b.f.N (p.γ s)) := by
    funext s
    have h := (b.reg.diff b.reg.smooth_T (p.onU s)).hasFDerivAt.comp_hasDerivAt s (p.velocity' s)
    rw [h.deriv, inner_smul_left, dT_star (p.onU s)]
    simp only [Function.comp_apply, RCLike.conj_to_real]
    field_simp [(p.pos s).ne']
  rw [he]
  exact ((((p.speed_an t).inv (p.pos t).ne').smul
    (p.T_an t).deriv).contDiffAt.inner ℝ (p.N_an t).contDiffAt).analyticAt

/-- The normal slope of the radius in terms of the frame. -/
theorem z_eq (hx : x ∈ b.U) :
    b.f.z x = inner ℝ (cross b.f.e (b.f.N x)) (b.f.R x) / b.f.ρ x ^ 2 := by
  have h := b.reg.dR_N hx
  rw [R_deriv] at h
  rw [h, inner_smul_left, real_inner_self_eq_norm_sq]
  have hρ := (b.reg.rho_pos hx).ne'
  simp only [RCLike.conj_to_real]
  change _ = _ * ‖b.f.R x‖ ^ 2 / b.f.ρ x ^ 2
  rw [show ‖b.f.R x‖ = b.f.ρ x from rfl]
  field_simp

theorem z_an (t) : AnalyticAt ℝ (b.f.z ∘ p.γ) t := by
  have he : b.f.z ∘ p.γ = fun s =>
      inner ℝ (cross b.f.e (b.f.N (p.γ s))) (b.f.R (p.γ s)) / b.f.ρ (p.γ s) ^ 2 :=
    funext fun s => z_eq (p.onU s)
  rw [he]
  exact (((cross_an analyticAt_const (p.N_an t)).contDiffAt.inner ℝ
    (p.R_an t).contDiffAt).analyticAt).div ((p.rho_an t).pow 2)
    (pow_ne_zero _ (b.reg.rho_pos (p.onU t)).ne')

end Path

theorem eq_tangent_inv (hu : Inv b.f b.U u) (hv : Inv b.f b.U v)
    (he : EqOn u v b.S) : EqOn (along b.f.T u) (along b.f.T v) b.S := by
  intro x hx
  obtain ⟨p,_,_,_,h₀,_⟩ := path hx hx
  rw [← h₀]
  have h : u ∘ p.γ = v ∘ p.γ := funext fun t => he (p.stays t)
  have hd := p.scalar hu 0
  rw [h] at hd
  exact mul_left_cancel₀ (p.pos 0).ne' (hd.unique (p.scalar hv 0))

/-- An invariant function constant on the join has no tangential derivative there. -/
theorem tangent_const (hu : Inv b.f b.U u) {r : ℝ} (he : ∀ x ∈ b.S, u x = r) :
    ∀ x ∈ b.S, along b.f.T u x = 0 := by
  intro x hx
  have h := eq_tangent_inv hu (v := fun _ => r) ⟨contDiffOn_const, fun _ _ _ => rfl⟩
    (fun y hy => he y hy) hx
  rw [h]
  simp [along]

structure Trace (b : Join) (u : E3 → ℝ) : Prop extends Inv b.f b.U u where
  an : ∀ (p : b.Path) t, AnalyticAt ℝ (u ∘ p.γ) t

namespace Trace

theorem add (hu : b.Trace u) (hv : b.Trace v) : b.Trace (u+v) :=
  ⟨hu.toInv.add hv.toInv,fun p t => (hu.an p t).add (hv.an p t)⟩
theorem sub (hu : b.Trace u) (hv : b.Trace v) : b.Trace (u-v) :=
  ⟨hu.toInv.sub hv.toInv,fun p t => (hu.an p t).sub (hv.an p t)⟩
theorem mul (hu : b.Trace u) (hv : b.Trace v) : b.Trace (u*v) :=
  ⟨hu.toInv.mul hv.toInv,fun p t => (hu.an p t).mul (hv.an p t)⟩
theorem neg (hu : b.Trace u) : b.Trace (-u) :=
  ⟨hu.toInv.neg,fun p t => (hu.an p t).neg⟩
theorem const (c : ℝ) : b.Trace (fun _ => c) :=
  ⟨⟨contDiffOn_const,fun _ _ _ => rfl⟩,fun _ _ => analyticAt_const⟩
theorem inv (hu : b.Trace u) (hz : ∀ x ∈ b.U, u x ≠ 0) : b.Trace u⁻¹ := by
  refine ⟨⟨hu.smooth.inv hz,fun x hx w => congrArg _root_.Inv.inv (hu.eq x hx w)⟩,
    fun p t => (hu.an p t).inv (hz _ (p.onU t))⟩

theorem T (hu : b.Trace u) : b.Trace (along b.f.T u) :=
  ⟨⟨b.reg.smooth_along b.reg.smooth_T hu.smooth,
    fun _ hx => b.reg.inv_along hu.smooth hu.eq hx (b.reg.equiv_T hx)⟩,
    fun p => p.along_an hu.toInv (hu.an p)⟩

theorem congr (hu : b.Trace u) (hv : Inv b.f b.U v) (he : EqOn u v b.S) : b.Trace v := by
  refine ⟨hv, fun p t => ?_⟩
  rw [show v ∘ p.γ = u ∘ p.γ from funext fun r => (he (p.stays r)).symm]
  exact hu.an p t

theorem order (p : b.Path) (n : ℕ) (hu : b.Trace u)
    (hz : ∀ j : ℕ, (along b.f.T)^[j] u (p.γ 0) = 0) :
    (n : ℕ∞) ≤ analyticOrderAt (u ∘ p.γ) 0 := by
  induction n generalizing u with
  | zero => simp
  | succ n ih =>
    have h₀ : (u ∘ p.γ) 0 = 0 := hz 0
    have hd := (hu.an p 0).analyticOrderAt_deriv_add_one
    simp only [h₀,sub_zero,p.slope hu.toInv,
      analyticOrderAt_mul (p.speed_an 0) (hu.T.an p 0)] at hd
    rw [← hd,Nat.cast_succ]
    refine add_le_add_left ?_ _
    exact le_add_left (ih hu.T (fun j => by simpa only [Function.iterate_succ_apply] using hz (j+1)))

theorem propagate (hu : b.Trace u) (hx : x ∈ b.S)
    (hz : ∀ j : ℕ, (along b.f.T)^[j] u x = 0) : EqOn u 0 b.S := by
  intro y hy
  obtain ⟨p,t,w,_,h₀,h₁⟩ := path hx hy
  have h : u ∘ p.γ = 0 :=
    (AnalyticOnNhd.analyticOrderAt_eq_top_iff_eq_zero 0 (hu.an p)).mp
      (ENat.eq_top_iff_forall_ge.mpr (fun n => order p n hu (h₀.symm ▸ hz)))
  have he := congrFun h t
  rw [Function.comp_apply,h₁] at he
  exact (hu.eq y (b.inside hy) w).symm.trans he

end Trace

theorem visible (hu : b.Trace u) (hx : x ∈ b.S) (hn : ¬ EqOn u 0 b.S) :
    Visible b.f x u := by
  by_contra hz
  apply hn
  apply hu.propagate hx
  intro j
  by_contra he
  exact hz ⟨List.replicate j false,by rwa [Join.tangent_jet]⟩

variable (b)

theorem inv_A : Inv b.f b.U b.f.A := (invariants b.reg).A

theorem trace_k : b.Trace b.f.k :=
  ⟨⟨b.reg.smooth_k,fun _ hx => b.reg.inv_k hx⟩,fun p => p.k_an⟩
theorem trace_b : b.Trace b.f.b :=
  ⟨⟨b.reg.smooth_b,fun _ hx => b.reg.inv_b hx⟩,fun p => p.speed_an⟩
theorem trace_rho : b.Trace b.f.ρ :=
  ⟨⟨b.reg.smooth_rho,fun x _ => b.reg.inv_rho x⟩,fun p => p.rho_an⟩
theorem trace_z : b.Trace b.f.z :=
  ⟨⟨b.reg.smooth_z,fun _ hx => b.reg.inv_z hx⟩,fun p => p.z_an⟩
theorem trace_t : b.Trace b.f.t := by
  apply (b.trace_rho.T.mul (b.trace_rho.inv fun _ h => (b.reg.rho_pos h).ne')).congr
    ⟨b.reg.smooth_t,fun _ hx => b.reg.inv_t hx⟩
  intro x _
  exact (div_eq_mul_inv _ _).symm
theorem trace_g : b.Trace b.f.g := by
  apply (b.trace_b.T.mul (b.trace_b.inv fun _ h => (b.reg.b_pos h).ne')).congr
    ⟨b.reg.smooth_g,fun _ hx => b.reg.inv_g hx⟩
  intro x _
  exact (div_eq_mul_inv _ _).symm

/-- P10, `trace_A`: the pairing is the constant `α c` on the join. -/
theorem trace_A : b.Trace b.f.A :=
  (Trace.const (b := b) (b.α b.c)).congr b.inv_A fun _ hx => (pair hx).symm

theorem trace_L : b.Trace b.f.L :=
  (b.trace_A.mul (b.trace_b.inv fun _ h => (b.reg.b_pos h).ne')).congr
    ⟨b.reg.smooth_L,fun _ hx => b.reg.inv_L hx⟩ fun _ _ => (div_eq_mul_inv _ _).symm

theorem trace_pitch : b.Trace b.f.pitch :=
  (b.trace_L.mul ((b.trace_rho.mul b.trace_rho).inv fun _ h =>
    mul_ne_zero (b.reg.rho_pos h).ne' (b.reg.rho_pos h).ne')).congr
    ⟨b.reg.smooth_omega,fun _ hx => b.reg.inv_pitch hx⟩ fun _ _ => by
      simp only [Pi.mul_apply, Pi.inv_apply, Meridian.pitch, div_eq_mul_inv, sq]

theorem trace_eta : b.Trace b.f.η := b.trace_L.mul b.trace_pitch

theorem trace_beta : b.Trace (terms b.f).β := b.trace_k.sub (b.trace_eta.mul b.trace_z)

end Join
end
end QS.Meridian.Iso
