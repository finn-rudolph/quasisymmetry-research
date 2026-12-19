# M274 · QS.Rigidity in the shape of the paper's theorem, with a nowhere-zero field

**Stated, with one witness proved; the theorem itself is a `sorry`.** This report carries over `result_2.md` and
adds the one edit the user decided on 19 Dec 2026 (INBOX 12:00): `QS.Rigidity` now assumes that `B` is nowhere zero
on `U`. Nothing else in the statement changed. What needs attention:

1. **One difference from what was proved remains on the side of asking more:** the pressure is not assumed constant
   on the flux surfaces (flag 4). It closes by a short argument by hand, which is not in Lean.
2. **Conclusions 3 to 6 go beyond the paper's theorem.** They are proved in fc0f10e6, whose hypotheses now differ
   from these on the side of asking more only by flag 4.
3. **The full `check.sh` was not run** (as before: 50 heavy modules are not compiled in this worktree).

## The edit of 12:00

- `IsQuasisymmetricFilling` has one new field, `nonzero : ∀ x ∈ U, B x ≠ 0`
  (`lean-pressure/QS/Defs/QuasisymmetricFilling.lean`). `QS.Rigidity` and `QS.Rigidity_witness` are unchanged as
  text; they change through this structure. With comments removed, the files the statements depend on differ from the
  earlier revision in exactly this one line (`review/blind` against `review/blind_2`).
- The witness proof supplies the new field from the resonant filling (`h.equilibrium.nonzero`). It is still proved.
- `lean-pressure/statements/Rigidity.md`: a sixth property "Nonzero field" of a quasisymmetric filling; the theorem
  sentence; a line under the exact source saying that the excerpt does not state it and that it is the user's
  decision; the sentences that allowed zeros removed; "Relation to what was proved" now lists four differing respects.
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
`c4882cf` (the restatement) and `d7710d9` (this edit).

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
`IsRotationSymmetry U Γ B s (s '' (U \ Γ)) o e`; (3) the strength is not constant on the levels below some `t₀`;
(4) `HasPreferredHelicity` on every level of nonconstant strength; (5) `HasPreferredPhase` on every level of constant
strength; (6) `ForceFreeProfileOn U Γ B s (s '' (U \ Γ))`. Items 1, 2, 4 and 6 use frozen predicates.

## Where the precise statement differs from what was proved

Proved: fc0f10e6 with X186 (accepted), and 9bf982ee with the frozen `QS.PressureRigidity`. One line each. The
numbering is that of `result_2.md`.

*The statement asked more; closed by the user's decision of 19 Dec 2026 (`B` nowhere zero on `U`):*

1. **Field nowhere zero. Closed.** The proved theorems assume `B ≠ 0` on all of `U`; so does the statement now.
2. **A band of surfaces with `B ≡ 0` would have broken conclusion 2. Closed.** No such surface is admitted any more.
   The lemma behind this flag stays proved in Lean for a single chart (`QS.IsJointChart.field_zero_or_ne_zero`): on a
   regular level with Boozer angles the field is identically zero or nowhere zero.
3. **Conclusion 6 on a surface where `B ≡ 0`. Closed.** For the same reason.

*The statement asks more (a gap, left open, not repaired):*

4. **Pressure constant on each flux surface.** Assumed in the proved theorems (`IsRegularLabel.pressure`); not
   assumed here. By hand it follows from the angles: `β = I dϑ + G dφ` is closed, so `curl B` is tangent to the
   surface, so `∇p = curl B × B` is normal to it and `p` is constant on the connected surface. Not formalized.
5. **Conclusions 3 to 6.** The paper's theorem claims only conclusions 1 and 2. In fc0f10e6 conclusions 3 to 6 are
   proved with the pressure condition of flag 4; that is now the only hypothesis they would need beyond these.

*The statement asks less (hypothesis narrower than what was proved; no gap):*

6. **Smooth profile.** Here `b` is `C^∞`; proved for any `2π`-periodic function `b`.
7. **Normalized label.** Here `s` is positive and bounded with infimum `0`, so its values are `(0, c)`; proved for a
   label with any open interval of values. "Surrounding" and "shrinking" are otherwise the same conditions.
8. **Angles on every surface.** Here Boozer angles are assumed on every surface; fc0f10e6 assumes none on a surface of
   constant strength (X186 constructs them), and 9bf982ee has no such surface.

*Neither direction:*

9. **No formal comparison with frozen 44.** Because of 4, 6 and 7 the restated theorem neither implies
   `QS.PressureRigidity` in Lean nor follows from it. No comparison lemma is provided.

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
- **Surrounding and shrinking (changes the theorem).** "An embedded torus surrounding `Γ`" and "shrink to `Γ` as
  `s → 0`" are read as in 9bf982ee: the axis with all levels up to `t` is a compact neighbourhood of the axis, the
  infimum of `s` is `0`, and small values of `s` occur only near the axis. A weaker reading of "surrounding" (the
  axis in the bounded side of each torus) would widen the hypothesis.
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
strength a function of the first angle. The hypothesis asks for a smooth profile, which the existing example proofs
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
  nonconstant strength the data of the hypothesis are one.

## Not stated, not done

- Nothing in the theorem was left unstated. No library was missing.
- The argument by hand in flag 4 (pressure) is internally checked and not in Lean.
- Blind packets: `swarm/M274/review/blind/` holds the earlier revision and is left untouched, since a referee is
  reading it; `swarm/M274/review/blind_2/` holds this revision (11 files). They differ in the one line named above.

## Checks, rerun after the edit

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
