module

public import QS.Statements.RegularAngularAction
public import QS.Statements.CoreActionExtension
public import QS.Statements.PrimitiveRanks
public import QS.Statements.ZeroHessianCircle
public import QS.Statements.RankOneCircle
public import QS.Statements.DefiniteCircle
public import QS.Statements.CircleRotation
public import QS.Statements.PropagateRotation
public import QS.Statements.AngularRigidity
import QS.Proofs.PropagateCore
import QS.Proofs.PropagateFlow
import QS.Proofs.CoreRotationBasics
import QS.Proofs.AngularAssemblyAxis

/-! Assembly of 41 (`statements/AngularRigidity.md`) from the frozen statements
02, 05, 06, 11, 16, 30, 35 and 40, each an explicit antecedent.

* `coreData`: 02 on the regular band of the filling, then 05, gives core data.
* `axisCircle`: 06 gives a primitive signature of rank `d ∈ {0, 1, 2}` for those
  core data; 11, 16 or 30 then gives the circle.
* `localThenPropagate`: 40 on the same core data gives a signed normal `n = ±e`,
  `K = R` on `Γ` and on every level below a cutoff; 35 carries this, with the same
  `o, n`, to every level of `I` and gives the band symmetry.
* `rotation` (route 1): `K = R` on all of `U`, so the action is the rotation on `U`
  (`flow_eq_rotatePoint`), which gives the symmetry on `U`, the axis included.
* `rotationUnion` (route 2): the band symmetry joined with the axis symmetry of
  `AngularAssemblyAxis`.
* `strong`: the internal form, with the action identified on the whole solid.
* `angularRigidity_of_parts`: the implication; `AngularRigidity.proof` applies it.
  `angularRigidity_of_parts_union` is the same implication through route 2. -/

public section

namespace QS

namespace AngularAssembly

/-- 02 and 05: every angular filling carries oriented core data. -/
theorem coreData (action : RegularAngularAction) (extension : CoreActionExtension)
    {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (fill : IsAngularFilling U Γ B p s I) :
    ∃ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ),
      HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ := by
  obtain ⟨Φ, K, Ψ, A, a, act, -⟩ := action _ _ _ _ _ fill.isRegularBand fill.angular
  obtain ⟨ε, Φ', K', Ψ', F₀, A₀, Ψ₀, -, -, -, -, core, -⟩ :=
    extension _ _ _ _ _ _ fill _ _ _ _ _ act
  exact ⟨Φ', K', Ψ', _, _, F₀, A₀, Ψ₀, core⟩

/-- 06 with 11, 16 and 30: for any core data the axis is a circle. -/
theorem axisCircle (ranks : PrimitiveRanks) (zero : ZeroHessianCircle) (one : RankOneCircle)
    (two : DefiniteCircle)
    {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (fill : IsAngularFilling U Γ B p s I)
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ : ℝ}
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀) :
    ∃ (o e : E3) (r : ℝ), IsAxisCircle Γ o e r := by
  obtain ⟨-, -, d, σ, sig, -, -⟩ := ranks _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core
  rcases sig.cases with rfl | rfl | rfl
  · obtain ⟨-, o, e, κ, -, -, circle, -⟩ := zero _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ _ core sig
    exact ⟨o, e, _, circle⟩
  · obtain ⟨o, e, κ, -, -, circle, -⟩ := one _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ _ core sig
    exact ⟨o, e, _, circle⟩
  · obtain ⟨o, e, κ, -, -, circle, -⟩ := two _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ _ core sig
    exact ⟨o, e, _, circle⟩

/-- 40 then 35 for given core data and a given circle: a signed normal `n = ±e` of the
same circle, `K = R` on `Γ` and on every level of `I`, and the band symmetry of 35. -/
theorem localThenPropagate (localRotation : CircleRotation) (propagate : PropagateRotation)
    {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (fill : IsAngularFilling U Γ B p s I)
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ : ℝ}
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    {o e : E3} {r : ℝ} (circle : IsAxisCircle Γ o e r) :
    ∃ n : E3, (n = e ∨ n = -e) ∧ IsAxisCircle Γ o n r ∧ Set.EqOn K (rotationField o n) Γ ∧
      MatchesRotationOn (U \ Γ) s I K o n ∧ IsRotationSymmetry (U \ Γ) ∅ B s I o n := by
  obtain ⟨n, sign, t₀, -, interval, -, axis, shell⟩ :=
    localRotation _ _ _ _ _ _ fill _ _ _ _ _ _ _ _ core o e r circle
  have oriented : IsAxisCircle Γ o n r := by
    rcases sign with rfl | rfl
    · exact circle
    · exact circle.neg
  exact ⟨n, sign, oriented, axis, propagate _ _ _ _ _ fill.isRegularBand fill.angular
    _ _ _ _ _ core.extended.regular o n oriented.1 _ interval shell⟩

/-- `K = R` on `Γ` and on every level of `I` is `K = R` on the whole solid. -/
theorem eqOn_solid {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (fill : IsAngularFilling U Γ B p s I) {K : E3 → E3} {o n : E3}
    (axis : Set.EqOn K (rotationField o n) Γ) (full : MatchesRotationOn (U \ Γ) s I K o n) :
    Set.EqOn K (rotationField o n) U := by
  intro x hx
  by_cases hΓ : x ∈ Γ
  · exact axis hΓ
  · have hv : x ∈ U \ Γ := ⟨hx, hΓ⟩
    exact full (s x) (fill.label.image_eq ▸ Set.mem_image_of_mem s hv) ⟨hv, rfl⟩

/-- Route 1 (M235's): with `K = R` on all of `U` the action on `U` is the rotation
(`flow_eq_rotatePoint`), which preserves `U`, the field on `U` (`field_invariant` of
the core data, `Γ` included) and every level. The axis symmetry follows. -/
theorem rotation (localRotation : CircleRotation) (propagate : PropagateRotation)
    {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (fill : IsAngularFilling U Γ B p s I)
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ : ℝ}
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    {o e : E3} {r : ℝ} (circle : IsAxisCircle Γ o e r) :
    ∃ n : E3, (n = e ∨ n = -e) ∧ IsAxisCircle Γ o n r ∧
      Set.EqOn K (rotationField o n) U ∧ (∀ x ∈ U, ∀ v, Φ v x = rotatePoint o n v x) ∧
      IsRotationSymmetry U Γ B s I o n ∧ ∀ v, rotatePoint o n v '' Γ = Γ := by
  obtain ⟨n, sign, oriented, axis, full, -⟩ :=
    localThenPropagate localRotation propagate fill core circle
  have hK := eqOn_solid fill axis full
  have flow := flow_eq_rotatePoint core.extended.action oriented.1 hK
  exact ⟨n, sign, oriented, hK, flow, isRotationSymmetry_of_core fill.equilibrium.isOpen core
    oriented.1 hK, image_axis core fill.axis.1 (fun x hx => flow x (fill.axis.1 hx))⟩

/-- Route 2 (X185, application step 6): the band symmetry of 35 joined with the axis
symmetry, which uses only `K = R` on `Γ` from 40 and the core clauses (orbit,
generator, velocity). Neither `K = R` off the core levels nor `field_invariant`
at `Γ` enters. -/
theorem rotationUnion (localRotation : CircleRotation) (propagate : PropagateRotation)
    {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (fill : IsAngularFilling U Γ B p s I)
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ} {F₀ A₀ Ψ₀ : ℝ}
    (core : HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀)
    {o e : E3} {r : ℝ} (circle : IsAxisCircle Γ o e r) :
    ∃ n : E3, (n = e ∨ n = -e) ∧ IsAxisCircle Γ o n r ∧ IsRotationSymmetry U Γ B s I o n := by
  obtain ⟨n, sign, oriented, axis, -, band⟩ :=
    localThenPropagate localRotation propagate fill core circle
  exact ⟨n, sign, oriented, symmetry_union fill.axis.1 band
    (axis_symmetry core fill.axis.1 oriented.1 axis)⟩

/-- The internal form of 41: core data whose action is the rotation about the axis
circle on the whole solid. -/
theorem strong (action : RegularAngularAction) (extension : CoreActionExtension)
    (ranks : PrimitiveRanks) (zero : ZeroHessianCircle) (one : RankOneCircle)
    (two : DefiniteCircle) (localRotation : CircleRotation) (propagate : PropagateRotation)
    {U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (fill : IsAngularFilling U Γ B p s I) :
    ∃ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ),
      HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ ∧
      ∃ (o e : E3) (r : ℝ), IsAxisCircle Γ o e r ∧
        Set.EqOn K (rotationField o e) U ∧ (∀ x ∈ U, ∀ v, Φ v x = rotatePoint o e v x) ∧
        IsRotationSymmetry U Γ B s I o e ∧ ∀ v, rotatePoint o e v '' Γ = Γ := by
  obtain ⟨Φ, K, Ψ, A, a, F₀, A₀, Ψ₀, core⟩ := coreData action extension fill
  obtain ⟨o, e, r, circle⟩ := axisCircle ranks zero one two fill core
  obtain ⟨n, -, oriented, rest⟩ := rotation localRotation propagate fill core circle
  exact ⟨Φ, K, Ψ, A, a, F₀, A₀, Ψ₀, core, o, n, r, oriented, rest⟩

end AngularAssembly

/-- 41 from 02, 05, 06, 11, 16, 30, 35 and 40. -/
theorem angularRigidity_of_parts (action : RegularAngularAction)
    (extension : CoreActionExtension) (ranks : PrimitiveRanks) (zero : ZeroHessianCircle)
    (one : RankOneCircle) (two : DefiniteCircle) (localRotation : CircleRotation)
    (propagate : PropagateRotation) : AngularRigidity := by
  intro U Γ B p s I fill
  obtain ⟨-, -, -, -, -, -, -, -, -, o, e, r, circle, -, -, symm, -⟩ :=
    AngularAssembly.strong action extension ranks zero one two localRotation propagate fill
  exact ⟨o, e, r, circle, symm⟩

/-- The same implication through route 2, as a cross-check of the union with the band. -/
theorem angularRigidity_of_parts_union (action : RegularAngularAction)
    (extension : CoreActionExtension) (ranks : PrimitiveRanks) (zero : ZeroHessianCircle)
    (one : RankOneCircle) (two : DefiniteCircle) (localRotation : CircleRotation)
    (propagate : PropagateRotation) : AngularRigidity := by
  intro U Γ B p s I fill
  obtain ⟨Φ, K, Ψ, A, a, F₀, A₀, Ψ₀, core⟩ := AngularAssembly.coreData action extension fill
  obtain ⟨o, e, r, circle⟩ := AngularAssembly.axisCircle ranks zero one two fill core
  obtain ⟨n, -, oriented, symm⟩ :=
    AngularAssembly.rotationUnion localRotation propagate fill core circle
  exact ⟨o, n, r, oriented, symm⟩

end QS
