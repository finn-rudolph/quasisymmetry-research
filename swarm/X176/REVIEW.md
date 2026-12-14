# X176 statement referee report · careful review

2026-12-14 05:20:51 EST (from `date`). Reviewed commit `c24f09c4616b58564f1412f9fbe3bbdb0760fb96` (last commit
touching `lean-pressure/`: `19299bd`; the later commit changes only `swarm/X176/`). Referee: Fable 5.2, cores 0–3, 4 GB.

## Important

**All four statements and the new definition file are FAITHFUL. No edit is required.** The Lean text says what
companions 09 and 11, the graph entries [fa7660ff] and [fbde3d73] (in the companions' scope), X156/moments (1)–(8)
and the two English files say, with the same hypotheses, quantifiers, signs, units and normalizations. I found no
junk value that can satisfy a hypothesis or a conclusion, and no error in any of the three texts.

**The package check passes on my rerun** at this commit (build and axiom audit included, see
[The check](#the-check)). The four new proofs are whole `sorry` stubs, as the brief allows, so **nonvacuity is not
yet proved in Lean**. My own exact check of both example families (205 identities, all pass) is under
[Witnesses](#witnesses).

Nothing here changes the graph or another lane's work. Three facts the user should have in view:

1. Two assertions of [fbde3d73] are in no companion: the round quartic `q(a₁²+b₁²)²` and the smooth root label.
   Companion 11 says they are unnecessary. Global rotation is left to 36–41 (ambiguity 3).
2. The signed witness of 09 is not closed-form. Its label `v` exists by X154 (87) at exponent two (convergent
   series, accepted in X154/REVIEW and X156/REVIEW §2). I checked the formal solution and everything that depends
   on it, not the convergence.
3. No example can exercise a nonzero `λ₀`, `γ`, `k′` or `τ − λ₀/2` in 09: by 10 and 11 every filling at rank zero
   has a circular axis with `λ₀ = 0`. For `γ` this is my own hand argument, not a source: with the rotation of 41,
   `λ = (∇A·∇Ψ ∓ AΔ*Ψ)/(R²‖B‖²)` vanishes to second order on the axis once `Ψ` starts in degree four. The
   witnesses do exercise both mean subtractions, both quartic signs, the zero quartic and arbitrary field units.

Order of reading: the blind packet and Mathlib (phase 1, [back_translation.md](review/back_translation.md),
unchanged since, sha256 `c000de559c60edf7…`); then `rules/COMMON.md`, `lean/README.md`, `lean-pressure/README.md`,
the [brief](BRIEF.md), [notes](NOTES.md), [result](result.md), both English files, the commented originals, the
register, the proof stubs and [the interface tests](../../lean-pressure/QS/Tests/ZeroHessianInterfaces.lean); and
the sources: graph [fa7660ff](../../knowledge/graph/fa7660ff.md) and [fbde3d73](../../knowledge/graph/fbde3d73.md),
the [contract](../../rounds/R24/formalization/README.md) and [companions 05–11](../../rounds/R24/formalization/companions.md),
[X156/moments](../X156/moments.md), [X156/result](../X156/result.md) and [X156/REVIEW](../X156/REVIEW.md),
[Q5 moments](../../rounds/R22/strategy/review/moments.md), S6 lines 895–911,
[X162/geometry §§2–5](../X162/geometry.md) and its REVIEW, [X164/audit §§1–2](../X164/audit.md) and its REVIEW,
[X154/finite_control](../X154/finite_control.md), X173 and X174 results and reviews, and the English of 05, 06, 08
and 10. I did not reread the inner proofs: this review is about what the statements say, not whether [fa7660ff]
and [fbde3d73] are proved.

## Verdicts

### Statements

| Statement | Verdict | Basis |
|---|---|---|
| `QS.ZeroHessianMoments` | **FAITHFUL** | Companion 09, [fa7660ff], X156/moments (1)–(8). For any filling and any core data of 05 with `F₀ = 1` and Hessian rank zero: `D³Ψ = 0` on `Γ`; identity transverse return; constants `E, λ₀, γ` such that for every one-turn magnetic parametrization and every initial shear `h` there are a periodic `m` with `m(0) = h`, constants `α, β` and five quartic coefficients satisfying the full hypothesis of 10 with `w = k²`, `x = k′/k`, `y = τ − λ₀/2`, `g = 2E² − λ₀²E/2`, `C = λ₀ − γ/2`, `(p₀…p₃) = (3/A₀)(b₄, c₄, d₄, e₄)`, `α = V(Vλ)/8`, `β = Z(Vλ)/8`, and both means. |
| `QS.ZeroHessianMoments_witness` | **FAITHFUL** | The English witness, X154 (87) at exponent two and X156/moments 213–233: for each `p₀` and `ε = ±1` some solid, `b > 0` and smooth label `v` with `Ψ = εv²`, `B = (K × ∇Ψ + K)/R²`, `p = p₀ − 32v³/3`, `A ≡ 1`, `a(t) = 2εt`, `F₀ = A₀ = 1`, `Ψ₀ = 0`, rank zero, and on `η(l) = (cos l, sin l, 0)` with `m ≡ 1`: `E = 1/4`, `λ₀ = γ = 0`, `(a₄…e₄) = ε(4, −2, 4/3, −1, 1)`, `(α, β) = (4ε, −4ε)`. |
| `QS.ZeroHessianCircle` | **FAITHFUL** | Companion 11 and the circularity assertion of [fbde3d73], X156/result item 3: for any filling and any core data with arbitrary `F₀` and Hessian rank zero, `λ = 0` on `Γ`, and `Γ` is the whole round circle of radius `1/κ`, with a C³ one-turn arclength parametrization along `B/‖B‖` of curvature `κ` and torsion zero. |
| `QS.ZeroHessianCircle_witness` | **FAITHFUL** | The English witness: the resonant solid, circle, label and interval of 41 with `B = b e_φ/R` for every `b > 0`, any constant pressure, rotation, `Ψ ≡ c`, `A ≡ b`, `a ≡ 0`, `F₀ = b²`, `A₀ = b`, `Ψ₀ = c`, rank zero. |

### Definition file

| File | Verdict | Remarks |
|---|---|---|
| `QS/Defs/PhysicalMoments.lean` | **FAITHFUL** | `Moments.V = T × DT·T` is X156's `V = kL` as a field on the solid (`T = B/‖B‖`, Frenet frame of the field lines). `Vlambda = dλ(V)` is the inner `Vλ`. `W = N/k` on the curve. `HasQuartic` is the ordinary fourth Taylor term on straight normal displacements `a₁N + b₁L`, divided by 24, in `u = ka₁`, `v = b₁/k + mu` with binomial factors 1, 4, 6, 4, 1. `forcingMean` is `(1/P)∫₀ᴾ w[a + 2bm + c(m² + w⁻²)]`. `HasPhysicalMoments` instantiates the frozen `IsPeriodicMomentSolution` with the dictionary of X156 (6)–(8) and X173's "Inputs from 09", slot for slot. |

The other 18 project files in the import closure are frozen with FAITHFUL reviews (X171–X174). I read them blind
and found nothing against those verdicts.

Junk values: the table in [back_translation.md §7](review/back_translation.md) stands after the comparison and
agrees with the lane's audit. Every derivative is taken where the function is smooth on an open set, every inverse
stands behind a positivity clause (`B ≠ 0` on `U`, `F₀ > 0`, `A₀ > 0`, `P > 0`, `q > 0` on the witness solid), and
the curvature in `1/k`, `k′/k`, `1/w` is positive by a clause of the conclusion itself, so a curve with zero
curvature cannot meet the conclusion through `0⁻¹ = 0`. All numerals are real by their expected types; the only
natural number is the rank `0`.

## Blind phase against the sources

My blind reconstruction agrees with the English and the sources on every hypothesis and conclusion. The nine
points I set aside in [back_translation.md §10](review/back_translation.md) resolve as follows.

| Blind point | Resolution |
|---|---|
| 1. `F₀ = 1` in 09 only | As the sources have it. X156/moments line 16: "Normalize the constant core strength to one"; graph: "with unit core strength". Companion 11: "Undo the normalization". |
| 2. `σ` carries no information at rank zero | It is the sign handed over by 06. X156 allows either quartic sign, zero or flat. The lane says "Either sign suffices for the zero form". |
| 3. Full ambient Hessian | Equal to the transverse Hessian on a critical orbit (English 06, Setting; X174/REVIEW on `NormalJets`). |
| 4. `HasCoreData` is a hypothesis | Same form as the frozen 06 ("action with the core data of 05"). 05 supplies it. Neither statement assumes 06's rank-zero data, a moment solution or a circle. Ambiguity 1. |
| 5. 11 concludes only the axis circle; Frenet clause redundant | Companion 11's scope. The Frenet clause states "zero torsion" of [fbde3d73]. Ambiguity 3. |
| 6. Quantifier order and the shear `h` in 09 | X156: `E, λ, γ` constant on the core; "m is an arbitrary constant" in the controls. Ambiguity 2. |
| 7. Slot conventions | Agree symbol for symbol with X156/moments (1), (6)–(8), including `S″` with `(p₁, p₂, p₃)`, `T′` with `(p₀, p₁, p₂)`, the factors 1/8 and 1/24, `τ = N′·L`, `m′ = 2y/w`. |
| 8. Flat witness is degenerate | Intended: "arbitrary field units and a completely flat primitive". The signed witnesses give the nonzero quartic. |
| 9. Signed witness is existential | X154 (87), `k = 2`: a real-analytic label `v = x² + y² + O₃` with `p = p₀ − (32/3)v³`, proved convergent there. X156/REVIEW §2 accepts both signs. |

## Differences between source, English and Lean

Each difference is an error, harmless, or an ambiguity. **I found no error.** English and Lean agree clause for
clause; the differences below are between these two and the sources. "Flagged" means the lane's `result.md` or
English says it.

| # | Difference | Class | Flagged |
|---|---|---|---|
| 1 | X156/REVIEW's scope: pressure globally nonconstant, one marking with one fixed helicity. Lean and English: the filling of 41, pressure only constant on leaves, chart and phase per torus. | Harmless. The plan prescribes this scope (companions.md, line 5); X162/REVIEW item 3 and X164/REVIEW accept rank zero with constant pressure and flat primitive. | Yes |
| 2 | Graph and X156: `A₀ ≠ 0`. Lean and English: `A₀ > 0` by 05's orientation. | Harmless. Reversing the action flips `A₀` and the quartic together. | Yes |
| 3 | Sources: "zero normal Hessian". Lean: `HasPrimitiveSignature Γ K Ψ 0 σ`, full rank zero and a sign with no role. | Harmless (blind points 2, 3). | Yes |
| 4 | Sources construct the action and core constants. Lean and English: any data with 05's core data. | Ambiguity 1. | Yes |
| 5 | Graph: "periodic m = −s_c". Lean and English: for every real `h` a periodic `m` with `m(0) = h`, the coefficients and `β` chosen after `h`. | Ambiguity 2. | Yes |
| 6 | Lean and English choose `E, λ₀, γ` before the parametrization and the shear. | Harmless: they are values on `Γ`, and any two parametrizations differ by a shift. | Yes |
| 7 | Lean and English also conclude that every magnetic parametrization is smooth, of unit speed, with `k > 0`. X156 takes these as inputs. | Harmless: they follow from `F₀ = 1`, smooth `B` and 05's positive curvature, and they guard the Frenet expressions. | Yes |
| 8 | X156: `V = kL`, `W = N/k`, `Z = W − mV` with `m` extended off the core. Lean: `V = T × DT·T` on the solid, `W` and `m` only on the curve, outer direction `W(l) − m(l)V(η(l))`. | Harmless: `T × DT·T = kL`, and X156 says only the values of `m` on the core enter. The inner `Vλ` is differentiated as a function, so the variation of `V` is included, as in X156 (4). | Yes |
| 9 | Lean and English state both mean identities beside the two rows. | Harmless redundancy: integrate the rows over a period. The graph lists them. | No (as redundancy) |
| 10 | `w′ = 2wx` and `E > 0` are clauses of the conclusion. | Harmless: automatic for `w = k²`, `x = k′/k`, and `E = x² + y² + w/4`. | No |
| 11 | S6 (910) has `4S″ = −(24/A₀)(D − ⟨D⟩)` with `v = b₁/k − s_c u`; X156 translates by `S_S6 = −2S`, `s_c = −m`. | None: equal to the first row with `p = 3/A₀` times `(c₄, d₄, e₄)`. The lane's compiled test recovers `−8S″ = V²λ − 24D/A₀` and its companion. | Yes |
| 12 | 09 repeats `D³Ψ = 0` and the identity return, already in 06's rank-zero branch. | Harmless: [fa7660ff] states them; no premise is added. | Yes |
| 13 | [fbde3d73] also has global rotation, the round quartic and the smooth root. Lean and English 11: circle, zero torsion, `λ = 0` on `Γ`. | Ambiguity 3. | Yes |
| 14 | Lean and English 11 add a C³ one-turn arclength parametrization with curvature `κ` and torsion 0. `κ = √F₀/A₀` and `P = 2π/κ` are implied, not stated. | Harmless: this is how "τ = 0" is said in 08's convention; the rest follows from the circle. | Partly |
| 15 | X156's control: any constant `m`, `(α, β) = (4ε, −4mε)`, analytic label. Witness: `m ≡ 1`, a C^∞ label, some solid and `b`. | Harmless: `m = 1` makes both subtractions nonzero. | Yes |
| 16 | The 09 witness asserts the hypotheses and the moment data for one `η`; not the cubic, the return or all `h`. The 11 witness asserts the hypotheses only. | Ambiguity 4. | Yes |
| 17 | English: functions on `U`, `V`, `I`. Lean: total functions constrained only there. | Harmless. | Yes |

## Ambiguities for the user

1. **Hypotheses of 09 and 11.** Any action data meeting 05's core data plus rank zero (lane), or the data that 05
   constructs from the filling. Recommend: keep. It is the form of the frozen 06, and the compiled test feeds 06's
   output into both.
2. **Shear in 09.** For every initial value `h` a periodic `m` (lane), or one periodic `m` (graph wording).
   Equivalent: shifting `m` by `h` re-expands the same quartic, leaves the first forcing unchanged and turns `β`
   into `β − hα` (checked, part D of my transcript). Recommend: keep; a centred shear could hide a subtraction.
3. **Scope of 11.** The axis only: circle, zero torsion, `λ = 0` (lane, companion 11), or all of [fbde3d73].
   Recommend: keep. Rotation is 36–41. The round quartic and the smooth root then have no Lean statement.
4. **Witness content.** One parametrization and shear 1 in 09, hypotheses only in 11 (lane), or also the remaining
   conclusions. Recommend: keep; the compiled test derives them from statement and witness.
5. **Units in 09.** `F₀ = 1` as a hypothesis (lane, graph), or physical units throughout. Recommend: keep; 11
   undoes the normalization and I checked the rescaling field by field (proof note 1).

All five were flagged by the lane with the same reading.

## Witnesses

Stated: two. Proved: none; both are whole `sorry` stubs. The brief limits small proofs to elementary checks of
definitions and keeps mathematical proofs for Opus, so this is within the brief.

Do they test the hypotheses? Yes.

- `ZeroHessianCircle_witness` meets all three antecedents of 11 for every `b > 0`, so with `F₀ = b² ≠ 1`, constant
  pressure and a constant primitive. At `b = 1` it meets the antecedents of 09 with zero quartic.
- `ZeroHessianMoments_witness` meets the antecedents of 09 and of 11 with a nonzero quartic of either sign and
  varying pressure, and gives conclusion 3 of 09 with both subtractions nonzero, `(α, β) = (4ε, −4ε)`.
- Not tested, because no such filling exists: `λ₀ ≠ 0`, `γ ≠ 0`, moving `k` or `τ`, a non-circular axis.

My own checks ("internally checked" in the sense of COMMON.md):

- Exact, sympy, Cartesian, from the Lean definitions: [witness_check.txt](review/witness_check.txt), source and
  output in one file, 205 identities, all pass, exit 0. It shares nothing with the lane's Lean tests or X156's
  cylindrical check.
  - Flat field, symbolic `b > 0`: divergence, curl, force, `B·∇s = 0`, `B·K = b`, `∇Ψ = B × K`, the
    decomposition, the five invariances of the rotation, `[K, B] = 0`, `div K = 0`; on `Γ`: the orbit, `F = b²`,
    curvature vector `−x`, `∇F = 2F₀ DT·T`, `K = (A₀/F₀)B`; the conclusion of 11; and the variational solution,
    which returns with `ξ(2π) − w = −4πw₀B(γ(0))`.
  - Signed field: the label equation is `4q(v²)_qq + (v²)_zz = 16qv`; its only nondegenerate leading term is
    `(q−1)²/4 + z²`; the series is unique through degree 5. Exactly, for the truncated label and both signs:
    `div B = 0`, `B × K = ∇Ψ`, `B·K = 1`, the decomposition with `a = 2εv`, and the force residual equal to
    `−(2v/q)·E·∇v` with `E` the residual of the label equation, so force balance is exactly that equation.
  - Signed field on `Γ`, at three rational points, both signs, labels truncated at degree 2 and 3 (same values):
    `F = 1`, `K = B`, `DT·T = −x`; `Ψ, dΨ, Hess Ψ, D³Ψ = 0`; `V = e_z`; `λ = 0`, `dλ(W) = 0`, `Vλ = 0`;
    `α = 4ε`, `β = −4ε` (and `−4hε` at constant shear `h`); the quartic with the stated five coefficients, equal
    to `ε(a₁² + b₁²)²`. Other points of `Γ` follow by rotation.
  - The two moment rows, the energy and the match with the frozen example of 10, `(p₀…p₃) = ε(−6, 4, −3, 3)`.
- By hand (blind phase): the filling clauses for the flat field, including that every joint chart turns the
  rotation into a translation along `±(N, M)`.
- Not checked by me: convergence of the label series (X154), the chart, compactness and connectedness clauses for
  the signed field, or any clause by a Lean proof.

## The check

`SW_CORES=0-3 SW_MEM_GB=4 swarm/sw lean-pressure X176 check.sh` on the files of `c24f09c` (tracked tree clean),
exit 0, 29 s with the build cached, [output](review/mechanical/check.txt):

- register: 83 rows, 65 frozen, 193 project files, all frozen hashes intact;
- forbidden constructs: 0 hits;
- build: exit 0, 31 declarations with `sorry`, all in `QS/Proofs/`: 27 inherited and the 4 new whole-proof stubs
  (line 5 of each file);
- axioms: 2633 declarations, only `propext`, `Quot.sound`, `Classical.choice`, and `sorryAx` in `QS/Proofs/` and
  `QS/Lib/`;
- status: the four new statements are `draft`, each `sorry` only through its own stub;
- result: **PASS**. Apart from the scope name in the runner's first line the output is identical to the lane's
  [check.txt](check.txt).

Also run:

- `check.sh blind` on the four targets again: 23 files, identical to the packet I read blind.
- `python3 lean-pressure/interfaces.py --files`: 19 paper statements, 0 import problems, identical to the lane's
  [interfaces.txt](interfaces.txt). Both new statements import definitions only.
- The lane's diff from `4aeb196` adds twelve files under `lean-pressure/` (one definition file, four statements,
  four proof stubs, one test file, two English files) and five register rows (`draft X176`, declaration lists
  complete). No frozen file, rule or file of `lean/` changed.
- No data file belongs to these statements, so there is no generator to rerun.
- The sandbox has no systemd user scope; the runner's cap of 4096 MB applied.

sha256 of the five reviewed draft files, for the freeze:

~~~
1f5daad233308e65388caa09e914f5685d9e7c3078b0282f8165af60ebf29499  QS/Defs/PhysicalMoments.lean
67a4561ffcf7c4ea0f0380b938895e346cff9d2a1812be97a966c5e2d6ec7d5b  QS/Statements/ZeroHessianMoments.lean
b724cf5a2a7675a6119fbdbb5e6ad11c7986dc68dd994c0c83c8930c8ef32bc6  QS/Statements/ZeroHessianMoments_witness.lean
a68eb684ed8fe050eda1000dfb1c5a4f081e5ad7e820d526cbb5eb4d60937ebe  QS/Statements/ZeroHessianCircle.lean
7424f1ffdd838501e8e53dde258fc1026df7f1abf775a83033f66c5037413fde  QS/Statements/ZeroHessianCircle_witness.lean
~~~

## For the proof lanes

These change no statement.

1. **11 from 09.** With `b = √F₀`, the data `B/b`, `p/b²`, `(Ψ, A, a)/b`, `(1, A₀/b, Ψ₀/b)` and the same
   `U, Γ, s, I, Φ, K` meet `IsAngularFilling`, `HasCoreData` at `F₀ = 1` and rank zero. I went through every
   field: force balance scales by `1/b²`, the Boozer rows and the waveform by `1/b`, the decomposition by `1/b²`,
   `∇‖B‖² = 2F₀ DT·T` becomes the unit form, `K = (A₀/F₀)B` becomes `K = (A₀/b)(B/b)`. The orbit and orientation
   clauses quantify over all charts of the new field; each is a chart of the old one with `b·` waveform, so they
   transfer. `λ`, `T`, `DT·T` are unchanged, and `η(l) = γ(l/b)` has `η′ = B/‖B‖`.
2. In `HasPhysicalMoments`, `first_mean` and `second_mean` follow from `first` and `second` by integrating over
   `P`; `w_deriv` and `energy_pos` are automatic.
3. The clause "for every `h`" follows from one `h` by the shift of ambiguity 2.
4. All parametrizations in 09 are shifts of the axis orbit of the filling, with `P` the least period.
5. After 10 gives `x = y = 0`, the system reduces to `E = k²/4` and
   `α = (3k²/A₀)(c₄ + 2d₄h + e₄(h² + k⁻⁴))`, `β = (3k²/A₀)(b₄ + 2c₄h + d₄(h² + k⁻⁴))`; `γ` drops out.
6. The witnesses are not elementary. As in X174's note 6, the orbit clauses need the chart rigidity of 01. The
   signed witness also needs X154's solid and convergent label. Its quartic, `α` and `β` depend only on
   `v = (R−1)² + z² + O₃`.

## What I did not do

No Lean proof of any clause and no scratch Lean file. No reading of the inner proofs behind [fa7660ff],
[fbde3d73] and X154. No edit of any Lean file or of the blind reconstruction. No commit. Files written:
`swarm/X176/REVIEW.md` and, under `swarm/X176/review/`, `witness_check.txt` and `mechanical/` (check output,
interface output, the regenerated blind packet). The session did not let me save a separate script file, so the
source of the witness check is the first part of its transcript.
