# M274 · QS.Rigidity restated in the shape of the paper's theorem

**Restated, with one witness proved; the theorem itself is a `sorry`.** The hypothesis is now one notion of
quasisymmetry on every flux surface: Boozer angles of that surface, a coprime pair `M, N` and a smooth periodic `b`
(constants included) with `|B| = b(Mθ − Nφ)`. There is no split into constant and nonconstant strength. The field is
not assumed nonzero and the pressure is not assumed constant on the flux surfaces, as in the paper. The six
conclusions of fc0f10e6 are kept. What needs attention:

1. **The statement asks more than was proved in two places** (field nowhere zero; pressure constant on each surface).
   The second closes by a short argument by hand. The first does not, and it puts the truth of the statement at risk
   if the field can vanish on an open band of flux surfaces (flags 1 and 2 below).
2. **Conclusions 3 to 6 go beyond the paper's theorem.** They are proved only under the hypotheses of fc0f10e6. If
   the reviewer wants the statement to carry no more risk than the paper's theorem, cut it after conclusion 2.
3. **The full `check.sh` was not run** (as before: 50 heavy modules are not compiled in this worktree).

The earlier report, on the reading with a split hypothesis, is `result_1.md`. It is superseded.

## Statements

| Lean name | File | English | Source |
|---|---|---|---|
| `QS.Rigidity` | `lean-pressure/QS/Statements/Rigidity.lean` | `lean-pressure/statements/Rigidity.md` | the paper's Theorem `thm:main` with its definitions (`swarm/M274/paper_main.tex`); conclusions 3 to 6 from [fc0f10e6](../../knowledge/graph/fc0f10e6.md) |
| `QS.Rigidity_witness` | `lean-pressure/QS/Statements/Rigidity_witness.lean` | the same file, Witness | the resonant filling of 41 |
| definitions `QS.HasConstantStrength`, `IsMagnetohydrostatic`, `IsFluxLabel`, `IsQuasisymmetricOn`, `IsQuasisymmetricFilling`, `HasPreferredPhase` | `lean-pressure/QS/Defs/QuasisymmetricFilling.lean` | the same file | the paper; fc0f10e6 |

Proof files: `QS/Proofs/Rigidity.lean` (`QS.Rigidity.proof := sorry`), `QS/Proofs/Rigidity_witness.lean` (proved),
`QS/Proofs/RigidityScope.lean` (proved lemmas for the witness), `QS/Proofs/RigidityZeros.lean` (proved, flag 2).
`QS/Proofs/RigidityCompare.lean` is deleted (flag 9).
Three rows `draft M274` in `lean-pressure/STATEMENTS.md` are updated. Commits `0d44a0e`, `5adbd52` and `c4882cf`.

**Hypothesis**, `IsQuasisymmetricFilling U Γ B p s`:

| Paper | Lean |
|---|---|
| `U` a solid torus | `IsOpenSolidTorus U` (frozen) |
| `B`, `p` smooth, `(∇×B)×B = ∇p`, `∇·B = 0` in `U` | `IsMagnetohydrostatic U B p`: the frozen `IsEquilibrium` without its field `nonzero` |
| `Γ ⊂ U` a closed field line | `IsMagneticAxis U Γ B` (frozen) |
| regular flux surface label `s` | `IsFluxLabel U Γ B s`: on `U \ Γ` smooth, positive, bounded above, `∇s ≠ 0`, `B·∇s = 0`; every level compact and connected; `Γ` with the levels up to `t` is a compact neighbourhood of `Γ`; `s` takes arbitrarily small values; every neighbourhood of `Γ` contains `{s < ε}` for some `ε > 0` |
| Boozer angles on `S_s`, constants `I, G, O, R` | `IsJointChart` (frozen): the lifted inverse map `X`, with `I = b_θ`, `G = b_φ`, `R = −c_θ`, `O = c_φ` |
| quasisymmetric on every flux surface | `∀ t ∈ s '' (U \ Γ), IsQuasisymmetricOn (leaf (U \ Γ) s t) B s`: a chart, `Nat.Coprime M.natAbs N.natAbs`, `ContDiff ℝ ∞ b`, `b` periodic, `‖B (X u)‖ = b (M u.1 − N u.2)` |

**Conclusion**, for one `o`, `e`, `r`, with `t` over `s '' (U \ Γ)`: (1) `IsAxisCircle Γ o e r`; (2)
`IsRotationSymmetry U Γ B s (s '' (U \ Γ)) o e`; (3) the strength is not constant on the levels below some `t₀`;
(4) `HasPreferredHelicity` on every level of nonconstant strength; (5) `HasPreferredPhase` on every level of constant
strength; (6) `ForceFreeProfileOn U Γ B s (s '' (U \ Γ))`. Items 1, 2, 4 and 6 use frozen predicates.

## Where the precise statement differs from what was proved

Proved: fc0f10e6 with X186 (accepted), and 9bf982ee with the frozen `QS.PressureRigidity`. One line each.

*The statement asks more (a gap, left open, not repaired):*

1. **Field nowhere zero.** Proved with `B ≠ 0` on all of `U`; here `B ≠ 0` only on `Γ` (a closed field line).
2. **Zeros can only be whole surfaces, and a band of them would break conclusion 2.** Proved in Lean
   (`QS.IsQuasisymmetricFilling.field_zero_or_ne_zero`, `QS/Proofs/RigidityZeros.lean`): on each flux surface of a
   quasisymmetric filling, `B` is identically zero or nowhere zero. So the gap of flag 1 is exactly the surfaces on
   which `B ≡ 0`. By hand: where `B ≡ 0` on an open band, any label and any angles satisfy the hypotheses with
   `b = 0`, so a label without symmetry there would contradict "every flux surface is preserved". Whether an
   equilibrium with an axis can vanish on a band was not decided. Smooth equilibria that vanish on open sets exist
   (Gavrilov, Constantin–La–Vicol, sources below); I did not check whether one fits these hypotheses.
3. **Conclusion 6 on a surface where `B ≡ 0`.** There the equation `curl B = λB` leaves `λ` free, so conclusion 6
   would fail on such a surface; under the proved hypotheses there is none.
4. **Pressure constant on each flux surface.** Assumed in the proved theorems (`IsRegularLabel.pressure`); not
   assumed here. By hand it follows from the angles: `β = I dϑ + G dφ` is closed, so `curl B` is tangent to the
   surface, so `∇p = curl B × B` is normal to it and `p` is constant on the connected surface. Not formalized.
5. **Conclusions 3 to 6 under the wider hypotheses.** They are proved in fc0f10e6 only with `B ≠ 0` and the pressure
   condition; the paper's theorem claims only conclusions 1 and 2.

*The statement asks less (hypothesis narrower than what was proved; no gap):*

6. **Smooth profile.** Here `b` is `C^∞`; proved for any `2π`-periodic function `b`.
7. **Normalized label.** Here `s` is positive and bounded with infimum `0`, so its values are `(0, c)`; proved for a
   label with any open interval of values. "Surrounding" and "shrinking" are otherwise the same conditions.
8. **Angles on every surface.** Here Boozer angles are assumed on every surface; fc0f10e6 assumes none on a surface of
   constant strength (X186 constructs them), and 9bf982ee has no such surface.

*Neither direction:*

9. **No formal comparison with frozen 44.** Because of 1, 4, 6 and 7 the restated theorem neither implies
   `QS.PressureRigidity` in Lean nor follows from it, so the comparison lemma of the earlier draft is removed.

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
- **Closed field line.** A periodic orbit that is not a point, embedded as a `C¹` closed curve. This gives `B ≠ 0`
  on `Γ` and nothing more.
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
`Γ` the unit circle: the hypothesis holds for every constant pressure; the values of the label are `(0, 1/4)`; the
axis is the unit circle; the rotations about the vertical axis are symmetries in the sense of conclusion 2; no level
has constant strength; every level has Boozer angles in the preferred marking with strength a function of the first
angle. The hypothesis asks for a smooth profile, which the existing example proofs did not give: I proved that the
inverse of the normalized primitive of a smooth positive periodic weight is smooth
(`QS.FillingExample.contDiff_reparam_infty`) and from it `contDiff_resStrength`.

One witness was asked for. It has no surface of constant strength, no zero of the field and constant pressure. The
two further examples of the earlier draft (pressure with nonzero gradient; force-free with nonconstant multiplier)
are not restated: each needs the smoothness of its own profile.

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
- The arguments by hand in flag 2 (a band of zeros) and flag 4 (pressure) are internally checked and not in Lean.
- No referee has read the restated statement. The blind packet is regenerated in `swarm/M274/review/blind/`
  (11 files; the statements import frozen definition files and the new one, no companion statement).

## Checks

- Targeted `lake build` of `QS.Defs.QuasisymmetricFilling`, `QS.Statements.Rigidity`,
  `QS.Statements.Rigidity_witness`, `QS.Proofs.Rigidity`, `QS.Proofs.RigidityScope`, `QS.Proofs.Rigidity_witness`,
  `QS.Proofs.RigidityZeros`: all built; the only warning is the `sorry` of `QS.Rigidity.proof`.
- `#print axioms` (`lean-pressure/scratch/M274.lean`): `QS.Rigidity.proof` uses `sorryAx`; the witness proof, the
  four audited lemmas of `RigidityScope` and the two of `RigidityZeros` use only `propext`, `Classical.choice`, `Quot.sound`.
- `python3 swarm/M274/partial_check.py` (steps 1 and 2 of `check.py` on the whole package): pass; 350 rows, 136
  frozen with matching hashes, no forbidden construct, the three M274 rows match their files.
- Full `lean-pressure/check.sh`: **not run**.

## The search for a torus of constant strength

Stopped as instructed. Finished and exact: the family of the examples has no torus of constant strength
(`explore/solovev_quadratic.py`); and in the one formal foliation with `|∇ψ|²` affine in `R²` on every level (series
through degree 12) all tori have constant strength or none, the field vanishing on the axis in the first case
(`explore/affine_series2.py`). The numerical search (`explore/bernoulli_numeric.py`) is
**unfinished**: its last run was stopped at order 14 of 26, and an earlier run that seemed to converge used a flawed
basis and is not evidence. Its output file is marked unfinished.

## Rule issue

`rules/lean/STATEMENT_LANE.md` ends with "`lean/check.sh` passes". A statement lane in `lean-pressure/` cannot run
that check in 3 GB, because the build step needs the heavy data modules compiled.

Sources for flag 2: [Gavrilov, A steady Euler flow with compact support](https://arxiv.org/pdf/1810.08020);
[Constantin, La, Vicol, Remarks on a paper by Gavrilov](https://arxiv.org/pdf/1903.11699). A steady Euler flow `u`
with pressure `P` is an equilibrium with `B = u` and `p = −(P + |u|²/2)`.
