module

public import QS.Proofs.ZeroJoinHighPath
public import QS.Statements.MagneticTimeAnalytic
import QS.Proofs.MagneticTimeAnalytic
import QS.Lib.Vector3
public import Mathlib.Analysis.Analytic.Order
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.Analytic
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Tactic.FieldSimp

/-! Magnetic-time analyticity and propagation of a zero of infinite
tangential order on the joining torus. -/

@[expose] public section

namespace QS.Meridian.High.Join

open Set Filter Topology
open scoped ContDiff
noncomputable section

variable {b : Join} {x : E3} {u v : E3 → ℝ}

namespace Path

variable (p : b.Path)

theorem onU (t) : p.γ t ∈ b.U := b.inside (p.stays t)
theorem pos (t) : 0 < b.f.b (p.γ t) := b.reg.b_pos (p.onU t)

theorem curve (t) : AnalyticAt ℝ p.γ t := by
  have h : IsMagneticTrajectory b.V b.B univ p.γ :=
    ⟨isOpen_univ,ordConnected_univ,univ_nonempty,fun {t} _ => (p.stays t).1,
      fun t _ => (p.velocity t).hasDerivWithinAt⟩
  have he := b.setting.band.equilibrium
  have hm : IsScalarMHD b.V b.B b.p :=
    ⟨he.isOpen,he.field_smooth,he.pressure_smooth,he.solenoidal,he.balance⟩
  exact (MagneticTimeAnalytic.proof _ _ _ hm).1 _ _ h t trivial

theorem speed (t) : HasDerivAt p.γ (b.f.b (p.γ t) • b.f.T (p.γ t)) t :=
  by rw [← field (p.stays t)]; exact p.velocity t

theorem scalar (hu : ContDiffOn ℝ ∞ u b.U) (t) :
    HasDerivAt (u ∘ p.γ) (b.f.b (p.γ t) * along b.f.T u (p.γ t)) t := by
  have h := (b.reg.diff hu (p.onU t)).hasFDerivAt.comp_hasDerivAt t (p.speed t)
  rwa [map_smul,smul_eq_mul] at h

theorem slope (hu : ContDiffOn ℝ ∞ u b.U) :
    deriv (u ∘ p.γ) = (b.f.b ∘ p.γ) * (along b.f.T u ∘ p.γ) :=
  funext fun t => (p.scalar hu t).deriv

theorem speed_an (t) : AnalyticAt ℝ (b.f.b ∘ p.γ) t := by
  have h : b.f.b ∘ p.γ = fun r => ‖deriv p.γ r‖ := by
    funext r
    rw [(p.velocity r).deriv,strength (p.stays r)]
    rfl
  rw [h]
  apply ContDiffAt.analyticAt
  refine (p.curve t).deriv.contDiffAt.norm ℝ ?_
  rw [(p.velocity t).deriv]
  exact b.setting.band.equilibrium.nonzero _ (p.stays t).1

theorem along_an (hu : ContDiffOn ℝ ∞ u b.U)
    (ha : ∀ t, AnalyticAt ℝ (u ∘ p.γ) t) (t) :
    AnalyticAt ℝ (along b.f.T u ∘ p.γ) t := by
  have h : along b.f.T u ∘ p.γ = deriv (u ∘ p.γ) / (b.f.b ∘ p.γ) := by
    rw [p.slope hu]
    funext r
    simp only [Pi.div_apply,Pi.mul_apply,Function.comp_apply]
    exact (mul_div_cancel_left₀ _ (p.pos r).ne').symm
  rw [h]
  exact (ha t).deriv.div (p.speed_an t) (p.pos t).ne'

theorem equal_along (hu : ContDiffOn ℝ ∞ u b.U) (hv : ContDiffOn ℝ ∞ v b.U)
    (he : EqOn u v b.S) (t : ℝ) : along b.f.T u (p.γ t) = along b.f.T v (p.γ t) := by
  have h : u ∘ p.γ = v ∘ p.γ := funext fun t => he (p.stays t)
  have hd := p.scalar hu t
  rw [h] at hd
  exact mul_left_cancel₀ (p.pos t).ne' (hd.unique (p.scalar hv t))

end Path

theorem eq_tangent (hu : ContDiffOn ℝ ∞ u b.U) (hv : ContDiffOn ℝ ∞ v b.U)
    (he : EqOn u v b.S) : EqOn (along b.f.T u) (along b.f.T v) b.S := by
  intro x hx
  obtain ⟨p,_,_,_,h₀,_⟩ := path hx hx
  rw [← h₀]
  exact p.equal_along hu hv he 0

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
    fun p => p.along_an hu.smooth (hu.an p)⟩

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
    simp only [h₀,sub_zero,p.slope hu.smooth,analyticOrderAt_mul (p.speed_an 0) (hu.T.an p 0)] at hd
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

theorem tangent_jet (f : Meridian) (j : ℕ) (u : E3 → ℝ) :
    jet f (List.replicate j false) u = (along f.T)^[j] u := by
  induction j generalizing u with
  | zero => rfl
  | succ j ih =>
    rw [List.replicate_succ,Function.iterate_succ_apply]
    exact ih _

theorem visible (hu : b.Trace u) (hx : x ∈ b.S) (hn : ¬ EqOn u 0 b.S) :
    Visible b.f x u := by
  by_contra hz
  apply hn
  apply hu.propagate hx
  intro j
  by_contra he
  exact hz ⟨List.replicate j false,by rwa [tangent_jet]⟩

end
end QS.Meridian.High.Join
