# X181 statement referee report · careful review

2026-12-14 10:42 EST (from `date`). Reviewed commit `f402d1f8c47127150ca408281aa246b840895e1c` (tracked tree clean).
Referee: Fable 5.2, cores 0–1, 4 GB. The blind reconstruction is
[review/back_translation.md](review/back_translation.md), written before any source was read and left unchanged
(sha256 `f7647bd3…`).

## Important

**All four statements and the new definition file `QS/Defs/DefiniteExample.lean` are FAITHFUL. No Lean edit is
required.** The Lean text says what companions 29 and 30, the graph entries [b2332274], [dca0c785], [e775be49],
[497c0ed0], [f7336e11], [75fd8d98], [9bf982ee], the cited parts of X162 (proof §§3–4, disk §4, REVIEW), X164
(audit §3, controls), X165 (REVIEW_1, rough) and X87 (helix), and the two English files say, with the same
hypotheses, quantifiers, signs and constants. No junk value can satisfy a hypothesis or a conclusion. I found no
error in the Lean or in the English.

**The package check passes on my rerun** at this commit ([The check](#the-check)). The four new proofs are whole
`sorry` stubs, as the brief allows, so nonvacuity is not yet proved in Lean.

My own exact check (not a Lean proof; it tests my transliteration of the frozen recursion, written from the
comment-free packet; [script](review/helix_check.py), [transcript](review/helix_check.txt), exit 0):

- The first witness of 29 holds. On X87's helix (`k = τ = n = pp = 1`, `σ = 0`, `I₂ = 2`, `j₂ = 1/4`,
  `j₄ = −4235/32`, `b 0 3 = 0`, no pair) the Riccati residual, all ten rows of `P6` and the four pivots `C_{m1}`
  vanish exactly.
- Controls: with `τ = 2`, `j₄ = 0`, `pp = 0` or `b 0 3 = 1` some row fails. With `j₄ = 0` only `C₅₂`, `C₅₄`, `Q₅`
  fail, so `P5` still holds there; X179's referee found the same three rows.

Four facts the user should have in view:

1. **29 adds no new mathematics to the package.** `QS/Tests/PressureP6Interfaces.lean` proves, without `sorry`,
   `ClockCurveExclusion → IndependentClockExclusion → CubicFirstExclusion → QuarticRigidity → PressureP6Rigidity`.
   So 29 is true if the frozen 23, 25, 26, 28 are. Those four are stubs with accepted graph evidence.
2. **The tests derive the circle of 30, not yet its parametrization.** `QS/Tests/DefiniteCircleInterfaces.lean`
   goes from 17, 18, 19, 29, 08 to the round circle `Γ` in the original units, with radius `1/(d·k)`. The four
   other conjuncts (the unit-speed curve along `B`, its period, curvature, zero torsion) need the change of
   arclength `η(l) = γ(dl)/d`. The lane says so (result.md, "From a filling to 29 and back", item 4). They follow
   from the circle and the hypotheses, as my blind reading found (§1.1 there).
3. **The second witness of 29 is not recomputed.** It is the frozen witness of 25 with fewer clauses; the test
   module proves the projection. The underlying data are the matched conic of X164 controls, graded ACCEPTED.
4. **The witness of 30 is checked by hand, not by machine.** Every clause with a formula holds (blind §2.2 and
   [Witnesses](#witnesses)). The joint chart and the two clauses that quantify over all charts are argued in
   general; the lane's sketch (result.md, "Constant-pressure witness", third bullet) is the same argument.

## Verdicts

### Statements

| Lean name | Verdict | Says, in plain mathematics |
|---|---|---|
| `QS.PressureP6Rigidity` | **FAITHFUL** | Companion 29, [b2332274], [dca0c785], [e775be49], [497c0ed0], [f7336e11], X162 proof §§3–4. Real smooth `k > 0`, `τ`, `σ` on a nonempty open interval `J`; `n ≠ 0`, `g > 0`, `B₀₃ = 0`; six pairs of degrees 1–4 with `Da = −mn·b`, `Db = mn·a`; either no pair, or `j₂ = j₄ = 0`, `g·n = p/h` reduced and only pairs with `h ∣ m`; Riccati and the ten rows `Q₂, C₃₂, Q₃, C₄₂, C₄₃, Q₄, C₅₂, C₅₃, C₅₄, Q₅` hold on `J`. Then `k`, `τ`, `σ` are constant on `J`. No closure, no earlier exclusion assumed. |
| `QS.PressureP6Rigidity_witness` | **FAITHFUL** | The two English witnesses, on ℝ. (a) `g = n = k = τ = pp = 1`, `I₂ = 2`, `σ = 0`, `j₂ j₄ ≠ 0`, regular, compatible, `P6`. Verified exactly. (b) Regular, compatible, `P5` only, `k` not constant, `n > 0`, `g·n = 1/2`, `pp = 0`, `pp2 ≠ 0`, (2,2) nonzero everywhere, both quartic pairs of squared length one. |
| `QS.DefiniteCircle` | **FAITHFUL** | Companion 30, [9bf982ee], [75fd8d98], X162 proof §§3–4, X164 audit §3. For every angular filling, every oriented core data of it and a common Hessian signature of `Ψ` on `Γ` of rank two and sign `ε = ±1`: there are a centre `o`, a unit vector `e`, `κ > 0`, `P > 0` and a `C³` curve `η` of period `P`, injective on `[0, P)`, with `η(ℝ) = Γ = {x : (x−o)·e = 0, ‖x−o‖ = 1/κ}`, `η′ = B/‖B‖`, curvature `κ`, torsion 0. Pressure may be constant. |
| `QS.DefiniteCircle_witness` | **FAITHFUL** | The English witness: for every constant pressure and `ε = ±1`, the field `B = (K×∇Ψ + √(64−96s)·K)/R²` with `Ψ = εs`, `s = (R²−4)² + (24−4R²)z²`, `K = e_z × x`, on `U = {R² < 5, s < 1/4}` with `Γ = {R = 2, z = 0}`, `I = (0, 1/4)`, satisfies the three hypotheses of 30 with `a = ε`, `F₀ = 16`, `A₀ = 8`, `Ψ₀ = 0`. Checked by hand. |

### Definitions

| File | Verdict | Notes |
|---|---|---|
| `QS/Defs/DefiniteExample.lean` (new) | **FAITHFUL** | `s`, `U`, `Γ`, `pairing`, `field` are the English formulas. `s(y) = 16ψ₀(y/2)` and `pairing = 8·√(1 − 24·s/16)` for X165 rough's `ψ₀ = (R²−1)² + (6−4R²)Z²`, `I = √(C − 24t)` at `μ = 0`, `C = 1`: lengths doubled, strength quadrupled, as the header says. The bound `q < 5` selects the component of `{s < 1/4}` around the core. On `U`, `q > 7/2` and `64 − 96s > 40`, so the inverse and the square root are never at a junk value; the test module proves both positivities. |
| The 20 frozen files the targets import | unchanged | `Space`, `Curves`, `Equilibrium`, `LeafAngles`, `Filling`, `Rotation`, `FillingExamples`, `RegularBand`, `AngularAction`, `Frenet`, `AxialData`, `CoreAction`, `NormalJets`, `TransportPairs`, `PressureProfiles`, `DiskPolynomial`, `PressureSources`, `PressureShape`, `PressureRows`, `PressureArc`: frozen after the reviews of X171–X175 and X178; the hash step of the check passes. My blind unfolding of them agrees with the English of 19 formula for formula, and my transliteration reproduces X87's helix. |

## Comparison of the three texts

Every difference between the sources, `result.md`, the English files and the Lean (through my blind reading):

| # | On | Difference | Kind | Flagged by the lane |
|---|---|---|---|---|
| 1 | 29 | The application is to the whole periodic line. The Lean takes every nonempty connected open interval, with no closure. | Harmless: [b2332274] says "every connected smooth arc"; same domain as frozen 23 and 26; the theorem is stronger. | Yes ("Meaning-changing choice of domain") |
| 2 | 29 | Companion 29 says "18's dichotomy". The Lean assumes `CompatibleOn`: the six slots of degree ≤ 4 only, alternatives that may overlap, and no actual initial plateau. | Harmless: 18's dichotomy implies it, so the hypothesis is weaker. It is what 19's `HasPressureRows` supplies and what frozen 25, 26, 28 assume. | Yes ("Meaning-changing choice of transport hypotheses") |
| 3 | 29 | The same argument also shows that all six pairs vanish on `J` (25 with 28, then 26, then 23). The Lean concludes only that `k`, `τ`, `σ` are constant. | Harmless: companion 29 asks for "constant curvature, torsion and tilt". | Yes |
| 4 | 29 | `J.Nonempty` is not needed (the conclusion is trivial on ∅). | Harmless; as in frozen 23, 26. | Partly (the English says "nonempty") |
| 5 | 29 | English: `I_* = I₂q + I₄q² + I₆q³`. Lean: `angular = I₂ + I₄q + I₆q²`. | Harmless notation: `I_* = q·angular` is the coefficient of `dθ`; the Lean uses `angular·(u dv − v du)`. Same as 19. | – |
| 6 | 29 | In the sources `2πg` is the length of the axis. In the Lean `g` occurs only in `g > 0` and in `g·n = p/h`. | Harmless: the rows do not contain `g`; closure is not assumed. | Yes |
| 7 | 29 | The Lean docstring cites fewer places than the English (no disk §4, REVIEW 5–11, X164 audit §3). | Harmless: pointers only. | – |
| 8 | 29 witness (a) | The witness of 23 leaves `g` and `B₀₃` free. Here `g = 1` and, through `CompatibleOn`, `b 0 3 = 0`. | Harmless: X87's helix has `c03 = 0`; verified exactly. | Yes |
| 9 | 29 witness (b) | X164's conic has no quartic pair; the Lean adds two of squared length one. | Harmless: quartic pairs first enter the four rows of level six. Same data as the frozen witness of 25. | Yes |
| 10 | 30 | The source starts from a filling whose primitive is definite. The Lean takes the core data of 05 and the rank-two signature of 06 as hypotheses. | Harmless: 05 gives the data, 06 the signature; the hypotheses are word for word those of frozen 17. The test module composes 06 with 11, 16, 30. | Yes ("Meaning-changing hypotheses") |
| 11 | 30 | X162 proof opens with pressure "nonconstant somewhere in the solid". The Lean allows constant pressure. | Harmless: the accepted scope is [9bf982ee], second evidence ("Drop global pressure nonconstancy"), X164 audit §3. The witness is at constant pressure. | Yes |
| 12 | 30 | The sources conclude "the axis is a circle". The Lean adds the unit-speed curve along `B` with period, curvature `κ` and zero torsion. | Harmless: consequences of the circle and the hypotheses. The conclusion is character for character that of frozen 16 and of the geometric part of 11. | Yes |
| 13 | 30 | The theorem of X162 also gives the rotation of `B` and of every torus. 30 does not. | Harmless: companion 30 is the axis only; propagation is in later companions. | Yes ("Propagation to the solid is outside 30") |
| 14 | 30 | `ε` is any sign and is not tied to the sign of `a`. The sources fix signs along the way ("`M = 1` after sign"). | Harmless: either sign with `A₀ > 0`; the witness has both. | Yes |
| 15 | 30 | The English paragraph on units (`η(l) = γ(dl)/d`, `P = 2πg/d`, `κ = d·k`) is not in the Lean. | Harmless: it describes the proof. It agrees with the relations forced by the hypotheses, `κ = √F₀/A₀` and `P = 2π/κ` (blind §1.7). | Yes |
| 16 | 30 witness | X165 rough is one field. The Lean has both signs of `ε` and every constant pressure. | Harmless: `ε = −1` is the scaled original, `ε = +1` its reflection in the equatorial plane; a constant pressure does not enter force balance. | Yes |

Points my blind reading left open (its §6), now settled:

1. Circle only, no axisymmetry of `B`: intended (difference 13).
2. Core data assumed, including the free action across the axis, `κ_B ≠ 0`, `A₀ > 0`: these are the conclusions of
   05, as in frozen 16 and 17 (difference 10).
3. Rank exactly two, either sign: the definite branch of 06 (difference 14).
4. Nonconstant strength on every leaf in one primitive phase: the hypothesis of [9bf982ee].
5. Charts `C¹`, output `C³`: the convention of 08's `HasConstantFrenetData`.
6. Radius `1/κ` with the same `κ`, orientation along `+B`: as in 16.
7. The witness of 30 has constant pressure only. The test module shows the varying-pressure witness of 17 also
   satisfies the hypotheses of 30.
8. 29 is local and allows `τ ≠ 0`: intended; the witness has `τ = 1`. Closure enters in 30 through 08.
9. `CompatibleOn`: differences 2 and 6. `b 0 3 = 0` is the cubic gauge of X162 proof step 3 (`c₀₃ = 0`).
10. Normalizations and truncation degrees: those of 19, frozen.
11. Rows of `P6`: Riccati and the columns `i ≠ 1` for `m = 2, …, 5`, as in 19. The pivots vanish on the helix.
12. The numbers of both witnesses of 29 are those of X87 helix and X164 controls.

## Ambiguities for the user

1. **Domain of 29.** (a) Any nonempty connected open interval, the Lean; (b) the whole line with periodic data.
   (a) is the graph's statement and is what 23 and 26 use. Recommendation: keep (a).
2. **Transport hypothesis of 29.** (a) The finite `CompatibleOn`, the Lean; (b) the full dichotomy of 18 with an
   actual plateau. (b) implies (a), and 19 supplies (a). Recommendation: keep (a).
3. **Conclusion of 29.** (a) `k`, `τ`, `σ` constant, the Lean; (b) also "all six pairs vanish on `J`". (b) follows
   from the same four statements and no present companion needs it. Recommendation: keep (a).
4. **Hypotheses of 30.** (a) Core data and rank-two signature given, the Lean; (b) a bare filling with a
   definiteness condition. (a) composes with 05 and 06 and matches 16, 17. Recommendation: keep (a).
5. **Conclusion of 30.** (a) Circle with its unit-speed curve along `B`, the Lean; (b) circle only. (a) costs the
   proof lane a rescaling and makes 11, 16, 30 interchangeable. Recommendation: keep (a).
6. **Sign in 30.** (a) `ε` free, the Lean; (b) normalize `ε = +1`. (b) would need an orientation convention that
   05 does not fix. Recommendation: keep (a).

## Witnesses

| Claim | Stated | Proved in Lean | What it tests | My check |
|---|---|---|---|---|
| 29 (a) | Yes | No (stub) | All hypotheses of 29 on ℝ with free shear (`j₂ j₄ ≠ 0` forces the alternative without pairs); that the conclusion cannot be sharpened to `τ = 0`. | Exact: Riccati, ten rows and four pivots vanish; four controls fail. |
| 29 (b) | Yes | No (stub) | That `P6` cannot be weakened to `P5`, in the alternative with pairs at `h = 2`. | Not recomputed. Projection from the frozen witness of 25, proved in the test module; `g·n = 1/2` forces `(p, h) = (1, 2)`, so the listed pairs are the permitted ones. |
| 30 | Yes | No (stub) | The three hypotheses of 30 together, both signs, constant pressure. | By hand: solid torus, nested tori, `Δ*s = 48`, `A·A′ = −48`, force-free, `B = 2K` on `Γ`, `‖B‖² = 16`, `B·K = 8`, `∂_R‖B‖² = −16`, Hessian entries 32 and 16, strengths `(64−96h)/(4±√h) + 16h`. Charts and the clauses over all charts: argued, not computed. |

Not covered by either witness of 29: `P6` with a nonzero pair (impossible if 29 is true). Moving `k` at `P5` with
free shear and no pair of degree ≤ 3 is witness (b) of frozen 23, so it is not repeated here.

## The check

`SW_CORES=0-1 SW_MEM_GB=4 swarm/sw lean-pressure X181 check.sh` at `f402d1f`: **PASS**, exit 0
([transcript](review/check.txt)).

- Register and hashes: 135 rows, 109 frozen, 393 project files.
- Forbidden constructs: 0 hits.
- Build: exit 0. 58 declarations use `sorry`, among them the four X181 stubs
  `QS/Proofs/{DefiniteCircle,PressureP6Rigidity}{,_witness}.lean:5`. None is in `QS/Defs/`, `QS/Statements/` or
  `QS/Tests/`.
- Axioms: 5748 declarations checked, only the permitted ones.
- Status: the four X181 rows are `draft`, each `sorry` on itself only.

These numbers equal the lane's.

Other mechanical points:

- The blind packet regenerated at this commit is identical to the one I read (`diff -r`, 25 Lean files and
  `FILES.txt`).
- `python3 lean-pressure/interfaces.py --files`: 35 paper statements, 0 import problems.
- The statements import 21 definition files and Mathlib only: no data, tests, proofs or libraries.
- `QS/Tests/PressureP6Interfaces.lean` and `QS/Tests/DefiniteCircleInterfaces.lean` build without `sorry`. Beyond
  facts 1 and 2 above they prove: `P6` on an open set makes the Taylor series of the Riccati residual and of all
  ten rows zero at every centre, which is the form 25 and 28 take; 29 with its witness gives a constant datum
  with `τ = 1`; witness (b) of 29 follows from the witness of 25; `B = X_l` on the normalized axis; 06 followed
  by 11, 16 or 30 gives one conclusion for all ranks; the witnesses of 30 and of 17 both satisfy the hypotheses
  of 30; and the two positivities on `DefiniteExample.U`.
- No data file belongs to this lane, so there is no generator to rerun.
- My exact check: `swarm/sw run X181 swarm/X181/review/helix_check.py`, exit 0, script sha256 `b2d7c0b0…`.
  Exact rational arithmetic in sympy, constant axial data, so the coefficientwise derivative is zero. It is
  internally checked evidence for the witness, not a certificate and not a Lean proof.

## For the graph and other lanes

- Nothing here changes the graph, a frozen file or another lane's statement.
- **Proof lane of 29.** The proof term is the `example` at line 46 of `QS/Tests/PressureP6Interfaces.lean`,
  applied to the proofs of 23, 25, 26, 28. Its steps `low` and `throughThree`, with the second part of 23, also
  show that all six pairs vanish on `J`.
- **Proof lane of 30.** What the tests leave is the rescaling of result.md item 4. The values are forced:
  `κ = √F₀/A₀`, `P = 2π/κ`.
- **Proof lane of the witness of 29.** Constants that pass in the Lean indexing (`b i j` = coefficient of
  `uⁱvʲ`): `g = n = 1`, `I₂ = 2`, `I₄ = I₆ = 0`, `j₂ = 1/4`, `j₄ = −4235/32`, `pp = 1`, `pp2 = pp4 = 0`,
  `b 2 0 = −3/2`, `b 3 0 = −13/3`, `b 4 0 = −2311/72`, `b 2 2 = 829/6`, `b 5 0 = −28607/120`,
  `b 3 2 = 45181/24`, every other `b i j = 0`, `k = τ = 1`, `σ = 0`, all modes zero.
- **Proof lane of the witness of 30.** On `U`: `7/2 < q < 9/2`, `0 ≤ s`, `s = 0` exactly on `Γ`, `64 − 96s > 40`;
  the axis curve is `γ(t) = (2cos 2t, 2sin 2t, 0)` with period `π`; the conclusion of 30 holds there with `o = 0`,
  `e = (0,0,1)`, `κ = 1/2`, `P = 4π`.
