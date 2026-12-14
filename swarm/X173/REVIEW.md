# X173 statement referee report · 14 December 2026

**All three statements, their three definition files and their three witnesses are FAITHFUL at `b77534a`. No edit
is needed before freezing.** The package check passes. Nothing here changes the graph.

Careful review under `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, finished Mon Dec 14 02:50 EST 2026. The blind
phase is [back_translation.md](review/back_translation.md), written from the comment-free packet before I read any
source; it is unchanged since (sha256 `014733dc…6a87a`). I made no commit and edited no Lean file of the project.

## Verdicts

| File | Declarations | Verdict |
|---|---|---|
| `QS/Statements/ClosedFrenetCircle.lean` | `QS.ClosedFrenetCircle` | **FAITHFUL** |
| `QS/Statements/PeriodicMomentRigidity.lean` | `QS.PeriodicMomentRigidity` | **FAITHFUL** |
| `QS/Statements/MagneticTimeAnalytic.lean` | `QS.MagneticTimeAnalytic` | **FAITHFUL** |
| `QS/Defs/Frenet.lean` | `Frenet.curvature`, `normal`, `binormal`, `torsion`, `HasConstantFrenetData`, `IsConstantSpeedOrbit` | **FAITHFUL** |
| `QS/Defs/Moments.lean` | `Moments.r`, `S`, `G`, `T`, `IsPeriodicMomentSolution` | **FAITHFUL** |
| `QS/Defs/MagneticTime.lean` | `IsScalarMHD`, `IsMagneticTrajectory`, `magneticTimes`, `IsLocalMagneticFlow` | **FAITHFUL** |
| `QS/Statements/ClosedFrenetCircle_witness.lean` | `QS.ClosedFrenetCircle_witness` | **FAITHFUL**, true, tests the hypotheses |
| `QS/Statements/PeriodicMomentRigidity_witness.lean` | `QS.PeriodicMomentRigidity_witness` | **FAITHFUL**, true, tests the hypotheses |
| `QS/Statements/MagneticTimeAnalytic_witness.lean` | `QS.MagneticTimeAnalytic_witness` | **FAITHFUL**, true, tests the hypotheses |

In each case the Lean, the English in `lean-pressure/statements/`, and the cited source say the same thing. The
blind reconstruction matched the English clause by clause for all three. Every junk value (derivatives of
non-differentiable functions, `0⁻¹`, division by `w` or `κ`, values off an open domain) is excluded by a hypothesis;
the table is in the back-translation, sections 1.3, 2.3 and 3.3.

"True" for a witness means my hand check plus an exact symbolic check
([witness_check.py](review/mechanical/witness_check.py), [output](review/mechanical/witness_check.txt)), not a Lean
proof in the project. The lane left all six proofs as whole-proof `sorry` stubs, as the brief allows.

## Differences between Lean, English and source

No difference is an error. "Flagged" means the lane's `result.md` says it.

### 08 · `ClosedFrenetCircle`

Sources: companion 08, X162/geometry §3 last paragraph and §5, overview p. 5, X162/REVIEW "From the circle to the
given solid".

| Difference | Kind | Flagged |
|---|---|---|
| Lean and English ask for a C³ curve. The sources say "closed regular arclength curve" and every use is smooth. | ambiguity (1 below) | yes |
| "Closed" is periodicity with any period P > 0, repeats allowed. The embedded case is the separate conjunct "injective on [0, P) gives P = 2π/κ". The companion says "an embedding gives one traversal". | ambiguity (2 below) | yes |
| The conclusion also says the binormal is the constant unit axis e of the circle. The companion sentence names only zero torsion, the circle and the centre; X162 §3 has it as the fixed vector τT + κL. | harmless, part of the cited argument | yes |
| The embedded conjunct concludes `BijOn` as well as P = 2π/κ. Only the period carries content; the rest repeats the hypothesis and periodicity. | harmless | yes |
| The corollary is abstract: any map K, used only on Γ, with one C¹ orbit of least period 2π and constant speed c. It concludes c = r as well as the unique n ∈ {e, −e} with K = n × (x − o) on Γ. The sources state it for K = A₀B/F on the core. | ambiguity (3 below) | yes |
| The corollary gives equality in value on Γ only, not of derivatives. X162 §5 and X154/circle say "in value". | none, agrees | yes |
| Torsion sign is τ = N′·L with L = T × N. S6 and X156 use the same convention; the conclusion τ = 0 does not depend on it. | none, agrees | yes |
| `n × (x − o)` is the derivative at angle 0 of the frozen Rodrigues `rotatePoint o e v`. | none, agrees | yes |

My hand proof of both conjuncts, using only the stated hypotheses, is in the back-translation, section 1.4.

### 10 · `PeriodicMomentRigidity`

Sources: companion 10, X156/rigidity §1 and §5, X156/REVIEW verdict 5 and §2, X156/moments (1), (6)–(8).

| Difference | Kind | Flagged |
|---|---|---|
| S, G, T and both equations agree symbol for symbol with X156/rigidity (1), after expanding ν = 1/w and a = S′. Indices (p₁, p₂, p₃) are in the S″ row and (p₀, p₁, p₂) in the T′ row, as in X156/moments (8). | none, agrees | yes |
| Functions are on ℝ with one common period L, m included. The graph entry says "on an interval" and has a second, local assertion for nonconstant forcing. | ambiguity (4 below) | yes |
| E > 0 is a hypothesis in source, English and Lean. It follows from x² + y² = E − w/4 and w > 0. | harmless redundancy | no |
| The cubic P(t) = p₀ + 3p₁t + 3p₂t² + p₃t³ appears in the English commentary only. It just names the coefficients. | harmless | n/a |
| α and β are free inputs, forced by periodicity to be the two means. | none, agrees with X156/moments | yes |

The periodicity of m carries the theorem: x ≡ 0, y ≡ y₀ ≠ 0, constant w, linearly drifting m, zero forcing satisfies
every other hypothesis (checked exactly in `witness_check.py`). This agrees with the lane's remark and with the last
integral of X156/rigidity §5. I did not re-referee the proof of the theorem; it is ACCEPTED in X156/REVIEW.

### 31 · `MagneticTimeAnalytic`

Sources: graph 6102a54e, companion 31, S6 lines 622–646 (also 620, 833), Q5 §5d.

| Difference | Kind | Flagged |
|---|---|---|
| Zeros of B are allowed (`IsScalarMHD` has no nonvanishing clause). S6 works in a setting with B ≠ 0; the graph and companion say "any smooth Euclidean scalar MHD equilibrium". | ambiguity (5 below) | yes |
| Conclusion (1) covers every integral curve on every nonempty open interval, not only lines of one flow. | harmless, equivalent by uniqueness of integral curves | yes |
| Conclusion (2) covers every local flow in the sense of the definition, including non-maximal ones and the empty one. | harmless, each is a restriction of the maximal flow | yes |
| English says D ⊆ ℝ × U. Lean has no such clause; it follows from "Φ₀(x) = x" and "the trajectory stays in U". | harmless | yes |
| The composition law and the guard "time fibre nonempty" in (2) are redundant. | harmless | no |
| (2) is analyticity of the whole operator t ↦ DΦ_t(x) at fixed x. S6 line 646 says "time analyticity for both Φ_t and DΦ_t". | none, agrees | yes |
| Analyticity is in a neighbourhood of each time (`AnalyticOnNhd`), on open sets only. No claim at a boundary, in x, or jointly. | none, agrees with "interior" and with the companion's "does not confer analyticity in space" | yes |

I did not re-referee the proof; it is ACCEPTED in Q5 §5d. I did check that its three identities
(acceleration, unit determinant, skew invariant) and its local estimates never divide by |B|, so the version with
zeros is what that proof proves.

### Definitions

- `Frenet.curvature`, `normal`, `binormal`, `torsion` are the standard arclength formulas ‖γ″‖, γ″/‖γ″‖, T × N,
  N′·(T × N). They are correct only for unit-speed curves and where the curvature is positive, which
  `HasConstantFrenetData` supplies. The docstrings say so.
- `IsConstantSpeedOrbit` uses the frozen `IsClosedCurve η (2π)`, so the period is the least one.
- `Moments.*` are expressions only, separate from the periodic system, as companion 10 asks for the use in 15.
- `IsScalarMHD` is the frozen `IsEquilibrium` without "B ≠ 0 on U". `IsLocalMagneticFlow` records time domain,
  initial point, composition, velocity and smoothness, as `implementation.md` asks of a flow.

## Ambiguities for the user

1. **08, regularity.** C³ (least regularity at which the torsion is defined pointwise) or C^∞ (all uses). Keep C³:
   it is true as stated and implies the smooth case.
2. **08, "closed".** Periodic with any period and repeats allowed, or embedded. Keep the lane's reading: the
   embedded case is the third conjunct, and the general case costs nothing.
3. **08, corollary.** Abstract K on a given circle with one constant-speed orbit of least period 2π, or the
   physical K = A₀B/F. Keep the abstract form: the interface test derives the physical use from it.
4. **10, domain.** Periodic data on ℝ with one period including m, or the graph's interval version with its extra
   local assertion. Keep the periodic form: companion 10 selects it and the local assertion belongs to the proof.
5. **31, zeros of B.** Allowed, or excluded as in S6's setting. Keep them allowed: the graph says "any", the proof
   never divides by the strength, and both users (33, 34) get what they need.

All five were flagged by the lane with the same reading.

## Mechanical

- **Check.** `SW_MEM_GB=4 swarm/sw lean-pressure X173 check.sh` at `b77534a`, cores 4–7: **PASS**, exit 0.
  33 register rows, 24 frozen hashes intact, 65 project files, 0 forbidden constructs, build exit 0, 430
  declarations with only the allowed axioms, 19 named `sorry` stubs (13 inherited, 6 new, all in `QS/Proofs/`).
  The [output](review/mechanical/check.txt) is identical to the lane's `check.txt`.
- **Imports.** `python3 lean-pressure/interfaces.py --files`: 10 statements, 0 import problems, identical to the
  lane's `interfaces.txt`. 10 and 31 import no physical definitions. 08 reaches `Filling.lean` only through the
  frozen `Rotation.lean`, for `IsAxisCircle`; it has no filling premise.
- **Blind packet.** Each of the 15 packet files equals the committed file with comments removed.
- **Register.** All nine files have a `draft X173` row with complete declaration lists. Statements are closed
  `def X : Prop` with a source docstring; imports are specific.
- **Data.** None of these statements uses generated data, so there is no generator to rerun.
- **Witnesses.** All three are stated, unproved. Each clause holds exactly
  ([witness_check.txt](review/mechanical/witness_check.txt), all ok). What each one tests:
  - 08: the hypothesis of the first conjunct at the least period 4π and at 8π, where injectivity fails as it must;
    the circle predicate; a clockwise orbit, which selects n = −e and so exercises that branch; c = r = 2.
  - 10: the full hypothesis for arbitrary coefficients, with both subtractions nonzero in general. These stationary
    solutions are the only ones the theorem allows, so no stronger witness exists. The example
    (p₀, …, p₃) = (−6, 4, −3, 3), (α, β) = (4, −4) is the ε = 1, m = 1 control of X156/moments.
  - 31: the equilibrium, the flow and the trajectory hypotheses for arbitrary smooth profiles, so with B
    non-analytic, with zeros, with constant or varying pressure, and with a first variation that depends on t.
- **Extra.** As a cross-check of the Lean semantics I proved `PeriodicMomentRigidity_witness` in a scratch file
  outside the project ([copy](review/mechanical/witness10_scratch.lean.txt),
  [output](review/mechanical/witness10_scratch.txt)): it compiles with axioms `propext`, `Classical.choice`,
  `Quot.sound` only. This is a referee check, not the project's proof.

sha256 of the nine draft files at `b77534a`, for the freeze:

| File | sha256 |
|---|---|
| `QS/Defs/Frenet.lean` | `a04346345419981aafbf00f0e4e5b11bc72db3ec54d8c9565ab88709f7f8c59a` |
| `QS/Defs/Moments.lean` | `e221562cca283c805630f321d1f83d6df9499c843049fced43735a9f8abdcab7` |
| `QS/Defs/MagneticTime.lean` | `1b201fe204e538a96f8e5df6a20d51703b3e5627429b789479a94f2f2fbc1548` |
| `QS/Statements/ClosedFrenetCircle.lean` | `ccffc797fb567e47a0e1a3d0f4d7c8ddf2632df5393f2b150e5712b7a06d97e4` |
| `QS/Statements/ClosedFrenetCircle_witness.lean` | `580a60aa436a05f01a290638051f98d48fd4d7b246ac217b782b2c417437a470` |
| `QS/Statements/MagneticTimeAnalytic.lean` | `a3991aed73df48280e1bcf7478b14c1e89b90a1613abdb6a9f622aa8da65ac40` |
| `QS/Statements/MagneticTimeAnalytic_witness.lean` | `5cef5d26c4278c4f58a83c5e5acfa69a9853302b389d32512182bae89cf67ce8` |
| `QS/Statements/PeriodicMomentRigidity.lean` | `6e72679f469b6d8dd2fc79c1f1c9a3efe6434e817045fb51adaa2f96c8392851` |
| `QS/Statements/PeriodicMomentRigidity_witness.lean` | `76cc2d050454449cb3bf7d7f5ee5bca17928cf8e942c998a8c8644b33834acad` |

## For the graph and other lanes

Nothing changes the graph. Three points for downstream authors, none a mismatch:

- **09 into 10.** 09 must deliver m itself periodic with the same period as w, x, y. Without that 10 is false.
  The dictionary in the lane's `MomentInterfaces.lean` (g = 2E² − λ²E/2, C = λ − γ/2, (α, β) = (V²λ, ZVλ)/8,
  p = (3/A₀)(b₄, c₄, d₄, e₄)) agrees with X156/moments (6)–(8). As the lane says, 15 cannot call 10, because
  there m′ = 1 + 2y/w.
- **Uses of 08 (11, 16, 30, 32, 36, 40).** The `Frenet.*` definitions mean curvature and torsion only for an
  arclength parametrisation, so each user reparametrises the magnetic orbit first. For the corollary, the
  `IsClosedCurve` hypothesis on a K-orbit does follow from the frozen `IsFreeCircleAction` (period from `add` and
  `free`, injectivity from `free` and `image_eq`, nonzero velocity from `nonzero`), but the interface test takes
  it as an input, so that small lemma is still to be written.
- **Flow work into 31.** A user of the second conclusion must supply a flow meeting `IsLocalMagneticFlow`: open
  domain, joint smoothness, interval time fibres containing 0. The standard local flow does.

## Evidence

- [review/back_translation.md](review/back_translation.md): blind phase.
- [review/blind/](review/blind/): the packet.
- [review/mechanical/](review/mechanical/): check and import-audit outputs, the witness script and its output, the
  scratch proof and its output.
- A gitignored copy of the scratch proof remains at `lean-pressure/scratch/X173_review.lean`.

Two notes on process. The time at the top of the back-translation was the one supplied with the task, because the
first turn had no shell. In the first turn I did not read `rules/COMMON.md` or `lean/README.md`, as instructed;
I read both before this phase, and nothing in them changes the blind text.
