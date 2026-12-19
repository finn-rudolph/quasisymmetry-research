# M274 · QS.Rigidity, the statement

**Stated, with its witness proved; the theorem itself is a `sorry`.** `QS.Rigidity` is written in English and in
Lean, beside the frozen `QS.PressureRigidity` and without importing any companion statement. Three things need a
decision or attention:

1. **One reading changes what the theorem says** (hypothesis on tori of constant strength, below). I took the reading
   of the graph fact and of the review. It costs the proof a construction that no companion has: joint Boozer charts
   on tori of constant strength.
2. **No witness has a torus of constant strength, and none is known.** All three witnesses are angular fillings. The
   graph has no filling with such a torus, and the explicit family of the examples contains none (exact check below).
   The new alternative of the hypothesis is therefore not shown to occur.
3. **The full `check.sh` was not run.** Its build step needs 50 heavy modules that are not compiled in this worktree.
   I ran its register and forbidden-construct steps on the whole package and built and audited the new modules.

## Statements

| Lean name | File | English | Source |
|---|---|---|---|
| `QS.Rigidity` | `lean-pressure/QS/Statements/Rigidity.lean` | `lean-pressure/statements/Rigidity.md` | [fc0f10e6](../../knowledge/graph/fc0f10e6.md); [X186 result](../X186/result.md#suggested-paper-wording), [proof §1](../X186/proof.md), [REVIEW](../X186/REVIEW.md#verdicts) (filling scope, last verdict row, force-free paragraph) |
| `QS.Rigidity_witness` | `lean-pressure/QS/Statements/Rigidity_witness.lean` | the same file, Witnesses | the fillings of 41 and 43 |
| definitions `QS.HasConstantStrength`, `IsQuasisymmetricFilling`, `HasPreferredPhase` | `lean-pressure/QS/Defs/QuasisymmetricFilling.lean` | the same file | fc0f10e6, X186 |

Proof files: `QS/Proofs/Rigidity.lean` (`QS.Rigidity.proof := sorry`), `QS/Proofs/Rigidity_witness.lean` (proved),
`QS/Proofs/RigidityScope.lean` and `QS/Proofs/RigidityCompare.lean` (small proved lemmas, below). Three rows
`draft M274` are in `lean-pressure/STATEMENTS.md`. Lean commits `0b3c675` and `0658ac5`.

`IsQuasisymmetricFilling U Γ B p s I` has the first six fields of the frozen `IsAngularFilling` word for word
(`IsOpenSolidTorus`, `IsEquilibrium`, `IsMagneticAxis`, `IsRegularLabel`, `enclosed`, `shrinking`). Its last field is:
for every `t ∈ I`, the leaf has `HasConstantStrength` (`‖B x‖ = ‖B y‖` for all `x`, `y` on it) or the frozen
`IsPrimitiveRepresentation` for some chart, pair and waveform. The conclusion, for one `o`, `e`, `r`:

| # | Source sentence | Lean |
|---|---|---|
| 1 | The axis is a circle. | `IsAxisCircle Γ o e r` (frozen) |
| 2 | One Euclidean rotation group preserves B and all prescribed tori. | `IsRotationSymmetry U Γ B s I o e` (frozen) |
| 3 | Strength varies on an inner interval. | `∃ t₀ ∈ I, ∀ t ∈ I, t ≤ t₀ → ¬ HasConstantStrength (leaf …) B` |
| 4 | Every varying torus has helicity ±(1,0) in the positive meridian and zero-linking longitude. | `∀ t ∈ I, ¬ HasConstantStrength … → HasPreferredHelicity (leaf …) B s o e r` (frozen) |
| 5 | Constant profiles admit the same choice. | `∀ t ∈ I, HasConstantStrength … → HasPreferredPhase (leaf …) B s o e r` |
| 6 | For J = lambda B the multiplier is a smooth flux profile on the regular interval. | `ForceFreeProfileOn U Γ B s I` (frozen) |

"Pressure may be constant throughout" is a remark on the hypotheses: `IsRegularLabel` only asks for equal pressure on
each leaf. The resonant witness has constant pressure.

## Readings

**A. Tori of constant strength: is a joint chart assumed? This changes what the theorem says.**
- Reading (b), chosen: on each torus, strength is constant, or there is a primitive representation with a nonconstant
  waveform. No chart is assumed on a torus of constant strength. This is the graph text ("allow constant strength on
  any regular tori. On each remaining torus supply a nonconstant profile …") and the review's scope ("On each leaf
  either strength is constant or it varies in one primitive integral phase …").
- Reading (a): on every torus there is a joint Boozer chart in which strength is a periodic function, possibly
  constant, of a primitive phase. This is the theorem as worded in X186's proof §1 and its suggested paper wording.
- (a) implies (b): `QS.hasConstantStrength_or_representation` in `RigidityScope.lean`, proved. The converse needs a
  joint chart on a torus of constant strength. X186's proof §1 builds the joint angles on every regular torus from the
  equations (closed coframe, covering argument of X162 §1), so the proof uses only (b). I followed the rule to take
  the reading the proof uses. The theorem in reading (b) is the stronger one.
- **Cost.** Under (b) the Lean proof must construct a joint chart on each torus of constant strength: conclusion 5
  asserts one. No companion does this. Companion 01 (`QS.JointBoozerAtlas`) assumes a chart on every leaf
  (`HasJointCharts`) and derives the atlas. Under (a) this construction is not needed.
- If the user prefers (a): in `IsQuasisymmetricFilling`, replace the field `strength` by
  `∀ t ∈ I, ∃ X M N b, IsJointChart (leaf (U \ Γ) s t) B s X ∧ Nat.Coprime M.natAbs N.natAbs ∧
  Function.Periodic b (2 * Real.pi) ∧ ∀ u, ‖B (X u)‖ = b (M * u.1 - N * u.2)`, and the paragraph "Strength on each
  torus" of the English accordingly. Nothing else changes.

**B. "Constant profiles admit the same choice" (conclusion 5). This adds a conjunct.**
- Chosen: on a torus of constant strength there is a joint chart with the preferred marking, in which the strength is a
  periodic function of the first angle, the phase with `(M, N) = (1, 0)`. The function is then constant, so the content
  is the chart with its marking.
- Weaker reading: the sentence is only the remark that a constant profile is a function of every phase, and nothing is
  concluded on these tori beyond the rotation. I did not take it: the brief asks for all conclusions, and X186's proof
  carries one transported marking and the joint angles across every regular torus.
- On varying tori the same statement follows from conclusion 4 (`QS.HasPreferredHelicity.hasPreferredPhase`, proved),
  so conclusion 5 holds on every torus.

**C. "Strength varies on an inner interval" (conclusion 3).** Read with the label, which increases outwards: all tori
with `t ≤ t₀` for some `t₀ ∈ I`. X186 says "on every sufficiently small regular torus". No difference in meaning.

**D. Helicity on varying tori (conclusion 4).** The frozen `HasPreferredHelicity` has three parts, as in 42 and 44:
a primitive representation in the preferred marking exists; every primitive representation has core windings
`±(M, -N)`; in the preferred marking `(M, N) = ±(1, 0)`. X186 states the third. The first two are the contract's
chart-free form of the same sentence, kept so that the clause means on a varying torus what it means in 44. Their
truth on one varying torus needs only that torus, the circle and the rotation: the torus is a torus of revolution
around the core. The Lean proof of 42 is not leafwise in one step: it transports the meridian from the axis through
the joint atlas of 01, which uses a chart on every inner torus. Under reading A(b) the inner tori of constant strength
have no assumed chart, so that step needs the chart lemma below or a direct planar argument.

**E. The rotation line.** As in 44, the rotations are about the line through the centre of the circle, normal to its
plane: X186 obtains the rotation from 9bf982ee on an inner solid and continues it.

## Tori of constant strength compared with QS.PressureRigidity

`QS.PressureRigidity` has no such torus: its hypothesis gives every torus a nonconstant waveform
(`QS.IsAngularFilling.not_hasConstantStrength`, proved). The differences in `QS.Rigidity`:

- **Helicity.** 44 asserts `HasPreferredHelicity` on every torus. Here it is asserted only on varying tori. On a
  torus of constant strength it would be false: its first part asks for a primitive representation, whose waveform is
  nonconstant.
- **The line.** In 44 every primitive representation on every torus has windings `±(M, -N)`, so the data fix the line.
  On a torus of constant strength the data fix no line: every coprime pair represents the constant profile in every
  joint chart. `QS.Rigidity` asserts only that the preferred line `(1, 0)` is available there (conclusion 5).
- **Inner interval.** Conclusion 3 is new. In 44 it is part of the hypothesis.
- **Unchanged.** The circle, the rotation of `B` and of every torus (constant or not), and the force-free profile on
  all of `I` are the frozen predicates of 44.

`QS.Rigidity → QS.PressureRigidity` is proved (`QS.pressureRigidity_of_rigidity` in `RigidityCompare.lean`). That
file is the only one that imports a statement other than `QS.Rigidity`, and the proof of `QS.Rigidity` does not need
it.

## Witnesses

`QS.Rigidity_witness`, **proved** (`QS.Rigidity_witness.proof`, axioms `propext`, `Classical.choice`, `Quot.sound`):

- the resonant filling of 41 is a quasisymmetric filling for every constant pressure `p₀`, with zero curl;
- for it the conclusion predicates can be read off: `IsAxisCircle` and `IsRotationSymmetry` with `(o, e, r) =
  (0, e_z, 1)`, and `HasPreferredPhase` on every torus. This tests that the new predicate of conclusion 5 can hold. It
  does so on varying tori only, where `QS.Rigidity` asserts it through conclusion 4;
- the varying-pressure filling of 41 is one for every `p₀`, with `∇p ≠ 0` off the axis;
- there is a quasisymmetric filling at zero pressure with a nowhere-zero force-free multiplier taking two values off
  the axis (the strong premise of conclusion 6);
- in the two explicit fillings no torus has constant strength (stated in the witness, so that this is on record).

The proof uses the angular fillings of lanes M192 and M199 (`QS.Proofs.FillingExampleFillings`,
`QS.Proofs.ForceFreeExampleFilling`) and the lemmas of `RigidityScope.lean`. It imports no companion statement.

**A torus of constant strength next to varying tori: no witness has one.** What I checked:

- The graph has no such filling. The isodynamic collars of 0eb11dc3 have no axis, and fc0f10e6 makes no existence
  claim.
- Exact: the equilibria `ψ = a q² + c q + d q z² + g z²` (`q = R²`), which contain the fields of the varying example
  and of the example of 43, have no torus of constant strength. `swarm/M274/explore/solovev_quadratic.py`, output
  `solovev_quadratic.txt`: the only levels of constant nonzero strength are the spheroids `c R² + g z² = const`
  (`a = d = 0`) and the cylinders `R = const` (`d = g = 0`). Internally checked.
- Exact through degree 12 of `ψ`, internally checked: near a regular axis there is, in a normal form, exactly one
  formal foliation on whose every level `|∇ψ|²` is affine in `R²`, the property that lets the profiles be retuned on
  fixed surfaces. On it `(|B|² - a(ψ)) R²` is one constant for all levels (coefficients checked through order 4 in
  `ψ`), so either every torus has constant strength, and then `B` vanishes on the axis, or none has.
  `swarm/M274/explore/affine_series2.py`, output `affine_series2.txt`.
- Heuristic: a single torus of constant strength in an analytic axisymmetric filling is a free-boundary problem of
  Bernoulli type for the Grad–Shafranov equation (`|∇ψ|² = κ R² - F²` on the unknown level). I expect solutions, but
  have neither a proof nor an example.

If no such filling exists, `QS.Rigidity` says no more than `QS.PressureRigidity`.

## Lean representation and junk values

- **Norm.** `‖B x‖` is the Euclidean norm on `E3 = EuclideanSpace ℝ (Fin 3)`.
- **Empty leaf.** `HasConstantStrength` holds on the empty set. Every leaf with `t ∈ I` is nonempty
  (`IsRegularLabel.image_eq`), and the statement only speaks of `t ∈ I`.
- **Derivatives.** `curl`, `divergence`, `gradient p` are used on the open `U`, where `B` and `p` are smooth;
  `gradient s` on the open `U \ Γ`, where `s` is smooth. `fderiv X` is used for charts that are `ContDiff ℝ 1`.
- **Division.** The only division is by `‖gradient s‖²` in the frozen `HasBoozerCoefficients`, at points of a leaf,
  where `gradient s ≠ 0`.
- **Values off the domain.** `B`, `p`, `s` are total functions and the statement constrains them only on `U`. The
  multiplier `μ` of conclusion 6 is constrained on `U` and described on `U \ Γ`. The waveform `b` of conclusion 5 is
  total and `2π`-periodic.
- **Torus.** As in the frozen definitions, a leaf is assumed compact and connected, not a torus. It is one as a
  regular level with a nowhere-zero tangent field. The English says so.
- **Order.** `t ≤ t₀` is in ℝ. `I` is open, so `t₀ ∈ I` leaves room below.
- **New definitions hide no theorem.** `HasConstantStrength` and `IsQuasisymmetricFilling` are hypotheses.
  `HasPreferredPhase` is an existential in the conclusion.

## Checks

- Built through `swarm/sw lean-pressure M274 lake build` with the standard cache: `QS.Defs.QuasisymmetricFilling`,
  `QS.Statements.Rigidity`, `QS.Statements.Rigidity_witness`, `QS.Proofs.Rigidity`, `QS.Proofs.RigidityScope`,
  `QS.Proofs.RigidityCompare`, `QS.Proofs.Rigidity_witness`. One warning: the `sorry` of `QS.Rigidity.proof`.
- `#print axioms` (`lean-pressure/scratch/M274.lean`, not in git): `QS.Rigidity.proof` uses `sorryAx`, new with this
  lane. The witness proof and the seven lemmas of `RigidityScope` and `RigidityCompare` use only `propext`,
  `Classical.choice`, `Quot.sound`.
- `python3 swarm/M274/partial_check.py`: steps 1 and 2 of `check.py`, with its own functions, on the whole package:
  350 rows, 136 frozen with matching hashes, 4318 project files, 0 forbidden constructs.
- **Not run:** `check.sh` as a whole. `lake build --no-build QS` lists 50 modules without compiled files here
  (large data such as `QS.Data.AlgStarAxes`, `QS.Data.PressureQuarticDataA`), which do not fit 3 GB. The pressure
  guide leaves the full check to the orchestrator's batch.
- Blind packet for the referee: `swarm/M274/review/blind/` (11 files). The import closure of the two statements is
  the frozen `Space`, `Curves`, `Equilibrium`, `LeafAngles`, `Filling`, `Rotation`, `Marking`, `FillingExamples` and
  the new `QuasisymmetricFilling`.

## What could not be stated

Nothing in the source was left out. Not stated, because the source does not claim it: the existence of a filling with
a torus of constant strength.

## For the proof lane and the orchestrator

- Under reading (b) the proof needs a lemma that a regular torus of constant strength in a quasisymmetric filling has
  a joint chart. It is the coframe argument of X162 §1 and holds on any regular leaf.
- The remaining sources of the proof are X186's `proof.md`, `rotation.md` and `sources.md`: 9bf982ee on an inner
  solid of varying tori (by conclusion 3, from df0ad718), then the collar continuation of cb833b77.
- The frozen filling predicates are reused unchanged, so the proof of 44 applies to an inner solid once that solid is
  shown to be an angular filling. Its field `solid` then asks for an embedding of `S¹ × D²` onto the inner solid
  `Γ ∪ {s < t₀}`. No proof under `QS/Proofs/` uses `solid` (it only occurs where examples construct it), so lemmas
  without that field avoid this.
