# M274 · QS.Rigidity in the shape of the paper's theorem, with a nowhere-zero field

**Stated, with one witness proved; the theorem itself is a `sorry`.** The careful referee found both statements and
all six definitions FAITHFUL (`REVIEW.md`, at `1269938`). This report carries over `result_3.md` with the text
corrections that review recommends. No Lean file changed since `d7710d9`. What needs attention:

1. **One explicit hypothesis of the proved theorems is not assumed here:** pressure constant on each flux surface
   (flag 4). It follows from the chart equations; the referee verified the argument, also for `C¹` angles. It is not
   in Lean, and a proof of `QS.Rigidity` from X186 must supply it.
2. **Conclusions 3 to 6 go beyond the paper's theorem.** They are those of fc0f10e6, which needs flag 4 and no more.
3. **The full `check.sh` was not run** (as before: 50 heavy modules are not compiled in this worktree).

## The text corrections of this revision

All from `REVIEW.md`. They touch `lean-pressure/statements/Rigidity.md` and this report only.

- **Flag 9 and the comparison in `Rigidity.md` replaced.** My claim that the restated theorem does not imply frozen
  44 was wrong: `QS.Rigidity` implies `QS.PressureRigidity` mathematically. The referee's text is used in both places.
- **The witness's preferred chart.** `Rigidity.md` now says "a periodic function of the first angle (automatically
  smooth here)", which is what `HasPreferredPhase` asks.
- **The reading of "surrounding".** My claim that a weaker reading would widen the hypothesis was wrong (Readings).
- **Smoothness of profiles.** Not flagged before: under the hypotheses every represented profile is smooth, so the
  smooth `b` of the hypothesis and the merely periodic `b` of conclusions 4 and 5 differ only literally (flag 6).

## The edit of 12:00

- `IsQuasisymmetricFilling` has one new field, `nonzero : ∀ x ∈ U, B x ≠ 0`
  (`lean-pressure/QS/Defs/QuasisymmetricFilling.lean`). `QS.Rigidity` and `QS.Rigidity_witness` are unchanged as
  text; they change through this structure. With comments removed, the files the statements depend on differ from the
  earlier revision in exactly this one line (`review/blind` against `review/blind_2`).
- The witness proof supplies the new field from the resonant filling (`h.equilibrium.nonzero`). It is still proved.
- `lean-pressure/statements/Rigidity.md`: a sixth property "Nonzero field" of a quasisymmetric filling; the theorem
  sentence; a line under the exact source saying that the excerpt does not state it and that it is the user's
  decision; the sentences that allowed zeros removed. (Its comparison paragraph has since been replaced, see above.)
- Register: the hash of the definitions row, and the source cells of the definitions and theorem rows.
- Comments that the edit made false are corrected (header and two docstrings of the definitions file,
  `QS/Proofs/Rigidity.lean`, `QS/Proofs/RigidityZeros.lean`). In `RigidityZeros.lean` the corollary for a filling is
  removed, since its conclusion is now a hypothesis; the lemma for a chart stays.
- Not done, to keep the edit to one line: `IsMagnetohydrostatic` together with `nonzero` is the frozen `IsEquilibrium`
  field for field. The reviewer may prefer to use `IsEquilibrium` and drop `IsMagnetohydrostatic`.

## Statements

| Lean name | File | English | Source |
|---|---|---|---|
| `QS.Rigidity` | `lean-pressure/QS/Statements/Rigidity.lean` | `lean-pressure/statements/Rigidity.md` | the paper's Theorem `thm:main` with its definitions (`swarm/M274/paper_main.tex`); the user's decision of 19 Dec that `B` is nowhere zero; conclusions 3 to 6 from [fc0f10e6](../../knowledge/graph/fc0f10e6.md) |
| `QS.Rigidity_witness` | `lean-pressure/QS/Statements/Rigidity_witness.lean` | the same file, Witness | the resonant filling of 41 |
| definitions `QS.HasConstantStrength`, `IsMagnetohydrostatic`, `IsFluxLabel`, `IsQuasisymmetricOn`, `IsQuasisymmetricFilling`, `HasPreferredPhase` | `lean-pressure/QS/Defs/QuasisymmetricFilling.lean` | the same file | the paper; the user's decision; fc0f10e6 |

Proof files: `QS/Proofs/Rigidity.lean` (`QS.Rigidity.proof := sorry`), `QS/Proofs/Rigidity_witness.lean` (proved),
`QS/Proofs/RigidityScope.lean` (proved lemmas for the witness), `QS/Proofs/RigidityZeros.lean` (proved, not used by
the statement, see flag 2). Three rows `draft M274` in `lean-pressure/STATEMENTS.md`. Commits `0d44a0e`, `5adbd52`,
`c4882cf` (the restatement), `d7710d9` (the nowhere-zero field) and `d901d87` (text corrections, no Lean change).

**Hypothesis**, `IsQuasisymmetricFilling U Γ B p s`:

| Paper | Lean |
|---|---|
| `U` a solid torus | `IsOpenSolidTorus U` (frozen) |
| `B`, `p` smooth, `(∇×B)×B = ∇p`, `∇·B = 0` in `U` | `IsMagnetohydrostatic U B p`: the frozen `IsEquilibrium` without its field `nonzero` |
| not in the excerpt; **the user's decision of 19 Dec** | `nonzero : ∀ x ∈ U, B x ≠ 0` |
| `Γ ⊂ U` a closed field line | `IsMagneticAxis U Γ B` (frozen) |
| regular flux surface label `s` | `IsFluxLabel U Γ B s`: on `U \ Γ` smooth, positive, bounded above, `∇s ≠ 0`, `B·∇s = 0`; every level compact and connected; `Γ` with the levels up to `t` is a compact neighbourhood of `Γ`; `s` takes arbitrarily small values; every neighbourhood of `Γ` contains `{s < ε}` for some `ε > 0` |
| Boozer angles on `S_s`, constants `I, G, O, R` | `IsJointChart` (frozen): the lifted inverse map `X`, with `I = b_θ`, `G = b_φ`, `R = −c_θ`, `O = c_φ` |
| quasisymmetric on every flux surface | `∀ t ∈ s '' (U \ Γ), IsQuasisymmetricOn (leaf (U \ Γ) s t) B s`: a chart, `Nat.Coprime M.natAbs N.natAbs`, `ContDiff ℝ ∞ b`, `b` periodic, `‖B (X u)‖ = b (M u.1 − N u.2)` |

**Conclusion**, for one `o`, `e`, `r`, with `t` over `s '' (U \ Γ)`: (1) `IsAxisCircle Γ o e r`; (2)
`IsRotationSymmetry U Γ B s (s '' (U \ Γ)) o e`; (3) the strength is not constant on the levels at or below some attained `t₀`;
(4) `HasPreferredHelicity` on every level of nonconstant strength; (5) `HasPreferredPhase` on every level of constant
strength; (6) `ForceFreeProfileOn U Γ B s (s '' (U \ Γ))`. Items 1, 2, 4 and 6 use frozen predicates.

## Where the precise statement differs from what was proved

Proved: fc0f10e6 with X186 (accepted), and 9bf982ee with the frozen `QS.PressureRigidity`. One line each. The
numbering is that of `result_2.md` and of `REVIEW.md`.

*The statement asked more; closed by the user's decision of 19 Dec 2026 (`B` nowhere zero on `U`):*

1. **Field nowhere zero. Closed.** The proved theorems assume `B ≠ 0` on all of `U`; so does the statement now.
2. **A band of surfaces with `B ≡ 0` would have broken conclusion 2. Closed.** No such surface is admitted any more.
   The lemma behind this flag stays proved in Lean for a single chart (`QS.IsJointChart.field_zero_or_ne_zero`): on a
   regular level with Boozer angles the field is identically zero or nowhere zero.
3. **Conclusion 6 on a surface where `B ≡ 0`. Closed.** For the same reason.

*An explicit hypothesis of the proved theorems that is not assumed here, and follows:*

4. **Pressure constant on each flux surface.** Assumed in the proved theorems (`IsRegularLabel.pressure`); not
   assumed here. It follows from the chart equations: with `B ≠ 0` they make the angles smooth, the covariant row is
   closed, so `curl B` is tangent to the surface, `∇p = curl B × B` is normal to it and `p` is constant on the
   connected surface. The referee verified this (`REVIEW.md`, 4 and 6) and names the lemmas a proof can use. Not
   formalized. The referee's finding: no mathematical hypothesis is outstanding for X186.
5. **Conclusions 3 to 6.** The paper's theorem claims only conclusions 1 and 2. fc0f10e6 gives all six with the
   pressure condition of flag 4, which follows here.

*The statement asks less (hypothesis narrower than what was proved; no gap):*

6. **Smooth profile.** Here `b` is `C^∞`; proved for any `2π`-periodic function `b`. This is a literal difference
   only: under the other hypotheses the angles `X` are smooth and `b(z) = |B(X(Mz/d, −Nz/d))|` with `d = M² + N²`,
   so every represented profile is smooth and no example is lost.
7. **Normalized label.** Here `s` is positive and bounded with infimum `0`, so its values are `(0, c)`; proved for a
   label with any open interval of values. "Surrounding" and "shrinking" are otherwise the same conditions.
8. **Angles on every surface.** Here Boozer angles are assumed on every surface; fc0f10e6 needs them supplied only on
   surfaces of varying strength (X186's own wording assumes them on all), and 9bf982ee has no other surface.

*Comparison (the referee's text, replacing my earlier flag 9):*

9. The accepted extension fc0f10e6 gives all six conclusions with leafwise pressure explicitly assumed. This pressure
   property follows here from the chart equations. The extension requires supplied angles only on varying leaves.
   Frozen 44 requires varying strength on every leaf, so its inner variation is automatic and its constant-leaf case
   empty. Both older formulations permit general open label intervals and require no explicit smoothness of the
   periodic profiles. After smooth relabeling and the chart regularity argument, the new theorem implies 44
   mathematically. No Lean comparison is supplied.

*Same as proved, though the paper words it differently:* Boozer angles (`C¹` diffeomorphism with constants `I, G, O,
R` is the frozen `IsJointChart`, signs as in the table); the axis; the solid torus; the levels as compact connected
sets; the rotation (all rotations about the line through the centre normal to the circle's plane; they also preserve
`U`); arbitrary angles in the hypothesis, with the paper's meridian and longitude convention entering only through
the preferred marking of conclusions 4 and 5.

## Readings chosen

Those marked **(changes the theorem)** alter what is asserted; the others fix notation.

- **The label is given, not chosen (changes the theorem).** The paper says `B` has nested flux surfaces if a label
  exists, and is quasisymmetric on every flux surface. I quantify over every label: for each regular flux label on
  whose levels `B` is quasisymmetric, the rotation preserves each of its levels. Where all field lines are closed
  (the witness) labels with different levels exist, so "every flux surface" needs the label named.
- **Shrinking (changes the theorem).** "Shrink to `Γ` as `s → 0`" is read without vacuity: the infimum of `s` is `0`
  and small values of `s` occur only near the axis. A limit that may be vacuous would widen the hypothesis.
- **Surrounding.** "An embedded torus surrounding `Γ`" is read as in 9bf982ee: the axis with all levels up to `t` is
  a compact neighbourhood of the axis. Corrected: I had written that a weaker reading of "surrounding" would widen
  the hypothesis. It would not. The referee shows that this condition follows from the others, the shrinking
  included (`REVIEW.md`, 7). It is kept in the definition for clarity.
- **Nowhere zero.** `B(x) ≠ 0` at every point of `U`, the axis included.
- **Closed field line.** A periodic orbit that is not a point, embedded as a `C¹` closed curve.
- **`B·∇s = 0` "in `U`".** Asked on `U \ Γ`, where `s` is defined.
- **Embedded torus.** Each level is asked to be compact and connected. It is a smooth embedded surface as a regular
  level, and a torus through the angles assumed on it. No separate torus predicate is defined.
- **Angle convention.** Not part of the hypothesis: an integral change of angles turns any Boozer angles into ones
  that follow the convention and keeps the form `b(Mϑ − Nφ)` with a coprime pair, so the hypothesis is the same.
- **Coprime.** `gcd(|M|, |N|) = 1`; this admits `(±1, 0)` and `(0, ±1)` and excludes `(0, 0)`.
- **Smoothness.** `B`, `p` are `C^∞` on the open set `U`, `s` on `U \ Γ`, `b` on `ℝ`; nothing is asked at `∂U`.
- **"Preserves `B`".** `B(T_v x) = Q_v B(x)` on `U` for every angle `v`.

## Witness

`QS.Rigidity_witness` is **proved** (`QS.Rigidity_witness.proof`; axioms `propext`, `Classical.choice`,
`Quot.sound`). It states, for the field `B = e_φ/R` of `QS.FillingExample` with `s = (q−1)² + qz²`, `U = {s < 1/4}`,
`Γ` the unit circle: the hypothesis holds for every constant pressure, the nowhere-zero field included; the values of
the label are `(0, 1/4)`; the axis is the unit circle; the rotations about the vertical axis are symmetries in the
sense of conclusion 2; no level has constant strength; every level has Boozer angles in the preferred marking with
strength a periodic function of the first angle (automatically smooth here). The hypothesis asks for a smooth profile, which the existing example proofs
did not give: I proved that the inverse of the normalized primitive of a smooth positive periodic weight is smooth
(`QS.FillingExample.contDiff_reparam_infty`) and from it `contDiff_resStrength`.

One witness was asked for. It has no surface of constant strength and constant pressure. The two further examples of
the first draft (pressure with nonzero gradient; force-free with nonconstant multiplier) are not restated: each
needs the smoothness of its own profile.

## How Lean represents things

- `s`, `B`, `p` are total functions. Only values of `s` on `U \ Γ` and of `B`, `p` on `U` enter: levels are
  `leaf (U \ Γ) s t`, the values are `s '' (U \ Γ)`, and derivatives are taken at points of the open sets `U` and
  `U \ Γ`, where smoothness is assumed, so the junk value of `fderiv` does not occur.
- The quotient by `‖∇s‖²` in the Boozer coefficients is taken on levels, where `∇s ≠ 0`.
- `ContDiff ℝ ∞` is `C^∞`, not analytic. In conclusion 6, `ContDiffOn ℝ ∞ L (s '' (U \ Γ))` is on a set that the
  hypotheses make an open interval.
- `HasPreferredPhase` asks only that its `b` be periodic; on a surface of constant strength it is constant.
- Conclusion 4 quantifies over the frozen primitive representations, whose `b` need not be smooth; on a surface of
  nonconstant strength the data of the hypothesis are one. In both places smoothness is automatic (flag 6).

## Not stated, not done

- Nothing in the theorem was left unstated. No library was missing.
- The pressure argument of flag 4 is not in Lean. It is checked by me and by the careful referee.
- Blind packets: `swarm/M274/review/blind_2/` holds the current Lean revision (11 files); `review/blind/` holds the
  one before the edit of 12:00. They differ in the one line named above.

## Checks

Run after the edit of 12:00 (`d7710d9`); the referee repeated the first two at `1269938` with the same outcome. No
Lean file changed since, so the builds were not run again for the text corrections. The register check was.

- Targeted `lake build` of `QS.Defs.QuasisymmetricFilling`, `QS.Statements.Rigidity`,
  `QS.Statements.Rigidity_witness`, `QS.Proofs.Rigidity`, `QS.Proofs.RigidityScope`, `QS.Proofs.Rigidity_witness`,
  `QS.Proofs.RigidityZeros`: all built; the only warning is the `sorry` of `QS.Rigidity.proof`.
- `#print axioms` (`lean-pressure/scratch/M274.lean`): `QS.Rigidity.proof` uses `sorryAx`; the witness proof, the
  four audited lemmas of `RigidityScope` and `QS.IsJointChart.field_zero_or_ne_zero` use only `propext`,
  `Classical.choice`, `Quot.sound`.
- `python3 swarm/M274/partial_check.py` (steps 1 and 2 of `check.py` on the whole package): pass; 350 rows, 136
  frozen with matching hashes, no forbidden construct, the three M274 rows match their files.
- Full `lean-pressure/check.sh`: **not run**.

## The search for a torus of constant strength

Stopped as instructed, unchanged since `result_2.md`. Finished and exact: the family of the examples has no torus of
constant strength (`explore/solovev_quadratic.py`); and in the one formal foliation with `|∇ψ|²` affine in `R²` on
every level (series through degree 12) all tori have constant strength or none, the field vanishing on the axis in
the first case (`explore/affine_series2.py`). The numerical search (`explore/bernoulli_numeric.py`) is
**unfinished**: its last run was stopped at order 14 of 26, and an earlier run that seemed to converge used a flawed
basis and is not evidence. Its output file is marked unfinished.

## Rule issue

`rules/lean/STATEMENT_LANE.md` ends with "`lean/check.sh` passes". A statement lane in `lean-pressure/` cannot run
that check in 3 GB, because the build step needs the heavy data modules compiled.
