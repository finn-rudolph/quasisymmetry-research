module

public import QS.Defs.FlatCollar
public import QS.Statements.FamilyTranslation
public import QS.Statements.SymmetryOfMatch
public import QS.Statements.TranslationDefect
import QS.Proofs.FrontierBand
import Mathlib.Analysis.Calculus.InverseFunctionTheorem.ContDiff
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Convex.Basic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

/-! Lane M310, B4.5 §1 (the setting and objects) and §4, choice 1: the normalized collar.

Normalization (iii) and the first objects are proved here from B4.1a and B4.1d: on a band
interval `J ∋ t₀` with positive speed `w`, the primitive `Ψ = ψ ∘ s` with `ψ(t) = ∫_{t₀}^t w`,
`∇Ψ = w(s) ∇s = B × Z`, vanishing on the join, the pairing profile `A = A_s ∘ ψ⁻¹` in flux
(smooth by the inverse function theorem), and the form `l` of B4.1d.

Open: `exists_productChart`, the rotation-invariant collar `W` and the product chart
`χ(ψ, m, φ) = T_φ Fl^X_ψ(γ₀(m))` with `X = ∇ψ̄/|∇ψ̄|²`, `ψ̄` the rotation mean of `Ψ`, `γ₀` the
meridian of the join by arclength, on `[-ε, ε] × ℝ²`, and the slab maxima `F`. -/

public section

namespace QS.FlatFrontierCollar

open Set Filter Topology
open scoped ContDiff

/-- **The product chart** (M280 proofs/B4.5 §1, "Product chart" and "Slabs"; §4, choice 1).
For a frontier setting with the known side below, positive speed, the radial primitive vanishing
on the join, the pairing profile in flux and the form `l`, there are a rotation-invariant collar
`W`, a meridian length `L`, a width `ε`, the product chart `χ` and the slab maxima `F` that
complete these data to a valid flat collar. Uses B4.1c (the join is rotation invariant). -/
theorem exists_productChart (_h41c : SymmetryOfMatch) (d : FlatCollar)
    (_hfront : FrontierSetting d.V d.B d.p d.s d.I d.X d.M d.N d.Φ d.Z d.o d.e d.t₀)
    (_hbelow : MatchesRotationOn d.V d.s (d.I ∩ Iio d.t₀) d.Z d.o d.e)
    (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n)
    (_hspeed : ContDiffOn ℝ ∞ d.w d.I) (_hpos : ∀ t ∈ d.I, 0 < d.w t)
    (_hprim : IsActionPrimitive d.V d.B d.Z d.Ψ) (_hrad : HasRadialPrimitive d.V d.s d.I d.Ψ d.w)
    (_hcent : ∀ x ∈ leaf d.V d.s d.t₀, d.Ψ x = 0)
    (_hprof : ContDiffOn ℝ ∞ d.A (d.Ψ '' d.V))
    (_hpair : ∀ x ∈ d.V, angularPairing d.B d.Z x = d.A (d.Ψ x))
    (_hl : ContDiffOn ℝ ∞ d.l d.V)
    (_hform : ∀ x ∈ d.V, ∀ ξ : E3,
      lieMagneticForm d.B d.Z x ξ = d.l x * inner ℝ (gradient d.s x) ξ) :
    ∃ (W : Set E3) (χ : ℝ × ℝ × ℝ → E3) (L ε : ℝ) (F : ℝ → ℝ),
      ({ d with W := W, χ := χ, L := L, ε := ε, F := F } : FlatCollar).Valid := sorry

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}

/-- A free circle action preserving the label restricts to the part over `J`. -/
theorem freeCircleAction_sep {Φ : ℝ → E3 → E3} {Z : E3 → E3} (h : IsFreeCircleAction V Φ Z)
    (hs : ∀ x ∈ V, ∀ v : ℝ, s (Φ v x) = s x) (J : Set ℝ) :
    IsFreeCircleAction {x ∈ V | s x ∈ J} Φ Z where
  smooth := h.smooth.mono (prod_mono subset_rfl fun _ hx => hx.1)
  generator_smooth := h.generator_smooth.mono fun _ hx => hx.1
  nonzero x hx := h.nonzero x hx.1
  image_eq v := by
    ext y
    constructor
    · rintro ⟨x, hx, rfl⟩
      have hy : Φ v x ∈ V := by rw [← h.image_eq v]; exact ⟨x, hx.1, rfl⟩
      exact ⟨hy, by rw [hs x hx.1 v]; exact hx.2⟩
    · intro hy
      have hx : Φ (-v) y ∈ V := by rw [← h.image_eq (-v)]; exact ⟨y, hy.1, rfl⟩
      refine ⟨Φ (-v) y, ⟨hx, by rw [hs y hy.1]; exact hy.2⟩, ?_⟩
      rw [← h.add y hy.1, add_neg_cancel, h.zero y hy.1]
  zero x hx := h.zero x hx.1
  add x hx := h.add x hx.1
  free x hx := h.free x hx.1
  velocity x hx := h.velocity x hx.1

/-- The positive-speed band interval around `t₀`. -/
theorem exists_interval_pos {w : ℝ → ℝ} (hw : ContDiffOn ℝ ∞ w I) (hI : IsOpen I) {t₀ : ℝ}
    (ht₀ : t₀ ∈ I) (hpos : 0 < w t₀) :
    ∃ J : Set ℝ, IsBandInterval I J ∧ t₀ ∈ J ∧ ∀ t ∈ J, 0 < w t := by
  have hc : ContinuousAt w t₀ := hw.continuousOn.continuousAt (hI.mem_nhds ht₀)
  have hev : ∀ᶠ t in 𝓝 t₀, t ∈ I ∧ 0 < w t :=
    Filter.Eventually.and (hI.mem_nhds ht₀) (hc.eventually (lt_mem_nhds hpos))
  obtain ⟨δ, hδ, hball⟩ := Metric.eventually_nhds_iff.1 hev
  have hmem : ∀ t ∈ Ioo (t₀ - δ) (t₀ + δ), dist t t₀ < δ := fun t ht => by
    rw [Real.dist_eq, abs_lt]; constructor <;> linarith [ht.1, ht.2]
  refine ⟨Ioo (t₀ - δ) (t₀ + δ), ⟨fun t ht => (hball (hmem t ht)).1, isOpen_Ioo,
    ordConnected_Ioo, ⟨t₀, by constructor <;> linarith⟩⟩, ⟨by linarith, by linarith⟩,
    fun t ht => (hball (hmem t ht)).2⟩

/-- The radial primitive `ψ(t) = ∫_{t₀}^t w` on a band interval. -/
theorem primitive_props {w : ℝ → ℝ} {J : Set ℝ} (hJ : IsBandInterval I J)
    (hw : ContDiffOn ℝ ∞ w I) {t₀ : ℝ} (ht₀ : t₀ ∈ J) :
    (∀ t ∈ J, HasDerivAt (fun t => ∫ τ in t₀..t, w τ) (w t) t) ∧
      ContDiffOn ℝ ∞ (fun t => ∫ τ in t₀..t, w τ) J := by
  have hwJ : ContinuousOn w J := hw.continuousOn.mono hJ.1
  have hd : ∀ t ∈ J, HasDerivAt (fun t => ∫ τ in t₀..t, w τ) (w t) t := by
    intro t ht
    have hsub : uIcc t₀ t ⊆ J := hJ.2.2.1.uIcc_subset ht₀ ht
    exact intervalIntegral.integral_hasDerivAt_right ((hwJ.mono hsub).intervalIntegrable)
      (hwJ.stronglyMeasurableAtFilter hJ.2.1 t ht) (hwJ.continuousAt (hJ.2.1.mem_nhds ht))
  refine ⟨hd, (contDiffOn_infty_iff_deriv_of_isOpen hJ.2.1).2 ⟨fun t ht =>
    (hd t ht).differentiableAt.differentiableWithinAt, ?_⟩⟩
  exact (hw.mono hJ.1).congr fun t ht => (hd t ht).deriv

theorem strictMonoOn_of_pos {ψ w : ℝ → ℝ} {J : Set ℝ} (hJ : IsOpen J) (hc : OrdConnected J)
    (hd : ∀ t ∈ J, HasDerivAt ψ (w t) t) (hpos : ∀ t ∈ J, 0 < w t) : StrictMonoOn ψ J := by
  refine strictMonoOn_of_deriv_pos (convex_iff_ordConnected.2 hc)
    (fun t ht => (hd t ht).continuousAt.continuousWithinAt) ?_
  intro t ht
  rw [hJ.interior_eq] at ht
  rw [(hd t ht).deriv]
  exact hpos t ht

/-- The profile in flux: `A_s ∘ ψ⁻¹` is smooth on `ψ(J)` when `ψ' > 0`. -/
theorem contDiffOn_comp_invFunOn {ψ w A₀ : ℝ → ℝ} {J : Set ℝ} (hJ : IsOpen J)
    (hc : OrdConnected J) (hψs : ContDiffOn ℝ ∞ ψ J) (hd : ∀ t ∈ J, HasDerivAt ψ (w t) t)
    (hpos : ∀ t ∈ J, 0 < w t) (hA : ContDiffOn ℝ ∞ A₀ J) :
    ContDiffOn ℝ ∞ (fun a => A₀ (Function.invFunOn ψ J a)) (ψ '' J) := by
  have hinj : InjOn ψ J := (strictMonoOn_of_pos hJ hc hd hpos).injOn
  have hleft : LeftInvOn (Function.invFunOn ψ J) ψ J := hinj.leftInvOn_invFunOn
  rintro _ ⟨t, ht, rfl⟩
  refine ContDiffAt.contDiffWithinAt ?_
  have hψc : ContDiffAt ℝ ∞ ψ t := hψs.contDiffAt (hJ.mem_nhds ht)
  set f' : ℝ ≃L[ℝ] ℝ := ContinuousLinearEquiv.unitsEquivAut ℝ (Units.mk0 (w t) (hpos t ht).ne')
  have hf' : HasFDerivAt ψ (f' : ℝ →L[ℝ] ℝ) t := by
    have h := (hd t ht).hasFDerivAt
    convert h using 1
    ext
    simp [f']
  have hn : (∞ : WithTop ℕ∞) ≠ 0 := by simp
  have hloc := hψc.to_localInverse hf' hn
  have hg : ∀ᶠ y in 𝓝 t, Function.invFunOn ψ J (ψ y) = y :=
    mem_of_superset (hJ.mem_nhds ht) fun y hy => hleft hy
  have heq := (hψc.hasStrictFDerivAt hf' hn).localInverse_unique hg
  have hginv : ContDiffAt ℝ ∞ (Function.invFunOn ψ J) (ψ t) :=
    hloc.congr_of_eventuallyEq heq
  have hgt : Function.invFunOn ψ J (ψ t) = t := hleft ht
  have hA' : ContDiffAt ℝ ∞ A₀ (Function.invFunOn ψ J (ψ t)) := by
    rw [hgt]; exact hA.contDiffAt (hJ.mem_nhds ht)
  exact hA'.comp (ψ t) hginv

theorem gradient_comp {ψ : ℝ → ℝ} {c : ℝ} {x : E3} (hψ : HasDerivAt ψ c (s x))
    (hs : DifferentiableAt ℝ s x) : gradient (fun y => ψ (s y)) x = c • gradient s x := by
  have h := hψ.comp_hasFDerivAt x hs.hasFDerivAt
  simp only [gradient]
  rw [show (fun y => ψ (s y)) = ψ ∘ s from rfl, h.fderiv, map_smul]

/-- **The collar** (M280 proofs/B4.5 §1 and §4, choice 1), from B4.1a, B4.1c, B4.1d and the
product chart. -/
theorem exists_flatCollar_pos (h41a : FamilyTranslation) (h41c : SymmetryOfMatch)
    (h41d : TranslationDefect)
    {X : ℝ → ℝ × ℝ → E3} {M N : ℤ} {Φ : ℝ → E3 → E3} {Z : E3 → E3} {o e : E3} {t₀ : ℝ}
    (h : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hbelow : MatchesRotationOn V s (I ∩ Iio t₀) Z o e)
    (hjet : ∀ n, HasFluxStrengthJet B X t₀ n)
    (hpos : ∃ x ∈ leaf V s t₀, 0 < inner ℝ (cross (B x) (Z x)) (gradient s x)) :
    ∃ d : FlatCollar, d.Valid ∧ IsBandInterval I d.I ∧ d.V = {x ∈ V | s x ∈ d.I} ∧
      d.B = B ∧ d.s = s ∧ d.X = X ∧ d.o = o ∧ d.t₀ = t₀ ∧ d.Z = Z ∧ d.e = e := by
  have L := h.band.label
  -- B4.1a: label invariance, the pairing profile and the speed
  have ha := (h41a V B p s I h.band X h.translation.family M N h.translation.coprime).2 Φ Z
    h.translation
  simp only [] at ha
  obtain ⟨hinv, A₀, w, hA₀, hw, hAw, -⟩ := ha
  -- B4.1d: the form l
  obtain ⟨-, l, hl, hform, -⟩ := h41d V B p s I h.band X M N Φ Z h.translation
  -- the speed is positive at the join
  obtain ⟨x₀, hx₀, hx₀pos⟩ := hpos
  have hwt₀ : 0 < w t₀ := by
    rw [(hAw x₀ hx₀.1).2, hx₀.2, inner_smul_left, real_inner_self_eq_norm_sq] at hx₀pos
    simp only [conj_trivial] at hx₀pos
    by_contra hle
    push Not at hle
    nlinarith [sq_nonneg ‖gradient s x₀‖]
  -- normalization (iii): a band interval with positive speed
  obtain ⟨J, hJ, ht₀J, hwJ⟩ := exists_interval_pos hw L.interval_open h.mem hwt₀
  set V' := {x ∈ V | s x ∈ J} with hV'
  have hV'o : IsOpen V' := FrontierBand.isOpen_sep h.band hJ.2.1
  have hfront : FrontierSetting V' B p s J X M N Φ Z o e t₀ :=
    { band := FrontierBand.regularBand_sep h.band hJ
      quasisymmetric := FrontierBand.quasisymmetric_sep h.quasisymmetric hJ
      translation := ⟨FrontierBand.jointFamily_sep h.translation.family hJ.1 subset_rfl,
        h.translation.coprime,
        freeCircleAction_sep h.translation.action (fun x hx v => (hinv x hx v).1) J,
        fun t ht => h.translation.orbit t (hJ.1 ht)⟩
      unit := h.unit
      mem := ht₀J
      known := Or.inl fun t ht x hx => hbelow t ⟨hJ.1 ht.1, ht.2⟩
        (by rw [FrontierBand.leaf_sep ht.1] at hx; exact hx) }
  have hbelow' : MatchesRotationOn V' s (J ∩ Iio t₀) Z o e := fun t ht x hx =>
    hbelow t ⟨hJ.1 ht.1, ht.2⟩ (by rw [FrontierBand.leaf_sep ht.1] at hx; exact hx)
  -- the primitive
  obtain ⟨hψd, hψs⟩ := primitive_props (w := w) hJ hw ht₀J
  set ψ : ℝ → ℝ := fun t => ∫ τ in t₀..t, w τ with hψ
  have hprim : IsActionPrimitive V' B Z (fun x => ψ (s x)) := by
    refine ⟨hψs.comp (L.smooth.mono fun _ hx => hx.1) fun _ hx => hx.2, fun x hx => ?_⟩
    have hsd : DifferentiableAt ℝ s x :=
      (L.smooth.contDiffAt (L.isOpen.mem_nhds hx.1)).differentiableAt (by simp)
    rw [gradient_comp (hψd (s x) hx.2) hsd, (hAw x hx.1).2]
  have hrad : HasRadialPrimitive V' s J (fun x => ψ (s x)) w :=
    ⟨ψ, hψs, hψd, fun _ _ => rfl⟩
  have hcent : ∀ x ∈ leaf V' s t₀, ψ (s x) = 0 := by
    intro x hx
    rw [hx.2, hψ]
    exact intervalIntegral.integral_same
  -- the pairing profile in flux
  have hinj : InjOn ψ J := (strictMonoOn_of_pos hJ.2.1 hJ.2.2.1 hψd hwJ).injOn
  have hleft : LeftInvOn (Function.invFunOn ψ J) ψ J := hinj.leftInvOn_invFunOn
  have himage : (fun x => ψ (s x)) '' V' ⊆ ψ '' J := by
    rintro _ ⟨x, hx, rfl⟩; exact ⟨s x, hx.2, rfl⟩
  have hprof : ContDiffOn ℝ ∞ (fun a => A₀ (Function.invFunOn ψ J a))
      ((fun x => ψ (s x)) '' V') :=
    (contDiffOn_comp_invFunOn hJ.2.1 hJ.2.2.1 hψs hψd hwJ (hA₀.mono hJ.1)).mono himage
  have hpair : ∀ x ∈ V', angularPairing B Z x =
      (fun a => A₀ (Function.invFunOn ψ J a)) ((fun x => ψ (s x)) x) := by
    intro x hx
    simp only
    rw [hleft hx.2, (hAw x hx.1).1]
  -- the chart
  let d₀ : FlatCollar := ⟨V', B, p, s, J, X, M, N, Φ, Z, o, e, t₀, w, fun x => ψ (s x),
    fun a => A₀ (Function.invFunOn ψ J a), l, ∅, fun _ => 0, 1, 1, fun _ => 0⟩
  obtain ⟨W, χ, Lm, ε, F, hv⟩ := exists_productChart h41c d₀ hfront hbelow' hjet
    (hw.mono hJ.1) hwJ hprim hrad hcent hprof hpair (hl.mono fun _ hx => hx.1)
    (fun x hx => hform x hx.1)
  exact ⟨_, hv, hJ, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

end QS.FlatFrontierCollar

end
