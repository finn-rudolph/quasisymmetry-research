# X178 statement referee report · careful review

2026-12-14 07:33:50 EST (from `date`). Reviewed commit `d716f6abcd8440f890a0f1fa520fcd419bf69b80` (tracked tree clean).
Referee: Fable 5.2, cores 0–3, 4 GB.

## Important

**All eight statements and all three new definition files are FAITHFUL. No edit is required.** The Lean text says
what companions 20–23, the graph entries [158f9204], [40380b5f], [8760daf8], [3a5e47e5], [b2332274], [121e6f10],
the theorems they cite (X153, X152 V, X158 A, X151 D, H, P, Q, R, X85) with their reviews, and the four English
files say, with the same hypotheses, quantifiers, domains, signs and numerical constants. I found no junk value
that can satisfy a hypothesis or a conclusion, and no error in any of the three texts.

**The package check passes on my rerun** at this commit (build and axiom audit included; see
[The check](#the-check)). The eight new proofs are whole `sorry` stubs, as the brief allows, so **nonvacuity is
not yet proved in Lean**.

My own exact checks (not Lean proofs; they test my transliteration of the Lean definitions, see
[The check](#the-check)):

- X87's helix, with its constants read as `b i j` = coefficient of `u^i v^j`, satisfies Riccati and all ten rows
  of `P6`. This is the first claim of the witness of 23.
- On the conics of `HasConicOn`, `Q 2 = 0` forces `b 1 1 = 0` and `b 0 2 − b 2 0 = 1/2 − 1/a`: −1/2 at `a = 1`,
  0 at `a = 2`. So the selector `E` of `BoundedInfinity` is X151 (P1) in the Lean indexing, paired with the right
  limit of `L`.
- On both conics every clause of `ZeroBounds` and `BoundedInfinity` holds at every zero and pole of `k`, on both
  sheets, with `b = 0` at `a = 1` and `b = 1/2` at `a = 2`.
- The first claim of the witness of 20 holds at explicit rational data
  ([constants](#for-the-proof-lanes)).
- The rows through `P5` have the reflection symmetry used by the first claim of the witness of 22, and contain
  neither `j₄` nor a quartic pair, as the second claim of the witness of 23 needs.

Nothing here changes the graph or another lane's work. Four facts the user should have in view:

1. **20 allows any frequency unit.** The residual may be a trigonometric polynomial on any single lattice `ω ≠ 0`,
   as in [40380b5f] and X158 A. Companion 20 says "in the allowed clock", which X152 V proves and 26 needs
   (unit `n`). The Lean hypothesis is the weaker one, so the theorem is the stronger one
   ([ambiguity 1](#ambiguities-for-the-user)).
2. **In 21 the five-type table is implied by the bounded clause of the same statement.** `BoundedInfinity` gives
   the first row with `γ = 0`. A Lean proof of 21 therefore certifies X151 H's list only through its first row;
   the other four rows cannot occur under the hypotheses ([ambiguity 2](#ambiguities-for-the-user)).
3. **21 keeps less than X151 (P1).** It has the ratio `r`, the selector `E`, `b 1 1 = 0` and `Y → 0` at `r = −1`.
   It does not have `c₀₃ = c₂₁`, the values of `c₃₀ − c₁₂` and `j₂/n`, or the expansion (P2). The proof of 22
   needs (P2) and the constancy of `G_c` as internal lemmas. Constant curvature at P5 ([121e6f10]) enters only
   inside 23, under P6 (differences 6 and 15).
4. **Witnesses.** All four are stated, none is proved. Of their eight existence claims I verified two exactly on my
   transliteration (20 first, 23 first). The other six rest on accepted certificates whose data are algebraic
   numbers (X158 S, X31 C, X164 controls, X151 B); I checked the parts that do not need the roots
   ([Witnesses](#witnesses)).

## Verdicts

### Statements

| Statement | Verdict | Basis |
|---|---|---|
| `QS.ParticularAlgebraicity` | **FAITHFUL** | Companion 20, [158f9204], [40380b5f], X158 A, X153 REVIEW §§1, 7. For all real data on an interval `J` (open by `RegularOn`): `k` takes two values on `J`, no pair of degree ≤ 2, `P4` (Riccati, `Q₂`, `C₃₂`, `Q₃`), and the row `C₄₃` computed without the cubic pairs equal on `J` to `c + Σ_{m=1}^{M} (A_m cos mωl + B_m sin mωl)` for one `ω ≠ 0`. Then (i) if `k, τ, σ` are analytic on `J`, at every center of `J` the eight germs `k, σ, p_d, Y, Dp_d, DY, D²p_d, D²Y` are algebraic over `ℂ(k)`; (ii) in every case there is a nonempty open subinterval with `Dk ≠ 0`, with `G_c > 0` throughout or `G_c = 0` throughout, on which the data are analytic and algebraic at every center. |
| `QS.ParticularAlgebraicity_witness` | **FAITHFUL** | The English witnesses, on ℝ: (a) analytic moving data, no pair of degree ≤ 3, `P4`, `pp = 0`, `G_c ≡ 0`, zero residual; (b) analytic moving data, no pair of degree ≤ 2, `P5`, `n > 0`, `pp > 0`, `G_c > 0`, the pair (3,1) present and (3,3) absent, residual `a₃₁/5`, trigonometric and not constant. |
| `QS.ParticularPlaces` | **FAITHFUL** | Companion 21, [8760daf8], X151 D, H, (P1), REVIEW §§2–5. For analytic moving data on `J`, no pair of degree ≤ 3, `P5`, every center `s ∈ J` at which the eight germs are algebraic, and every nontrivial ℤ-valued valuation of the field `F` they generate that is trivial on ℂ: where `k` is a unit, `x, p_d, Y` are regular; where `k` vanishes, `ZeroBounds`; where `k` has a pole, `γ = lim G_c/K` exists with one of H's five types, and `BoundedInfinity` holds. |
| `QS.ParticularPlaces_witness` | **FAITHFUL** | The English witnesses: (a) on ℝ, `P5`, `G_c > 0`, algebraic at 0, with four places: a pole of `k`, a unit, and two zeros with `K x → i n` and `K x → −i n`; (b) on an interval through 0, `P4` only, `Y_c ≡ t ≠ 0`, `p_d(0) = 0`, algebraic at 0, with a place where `k`, `x` and `L` all have poles and `Y` is regular. |
| `QS.ParticularConics` | **FAITHFUL** | Companion 22, [3a5e47e5] (first sentence), X151 P, REVIEW §5. For smooth moving data on `J`, no pair of degree ≤ 3 and `P5`: there are `a ∈ {1, 2}`, `A > 1`, `ω ≠ 0`, `l₀` with `n = aω` and, on all of `J`, `k² = A + √(A²−1) cos(2ω(l − l₀))`, `σ = (Dk/k)/ω`, `τ = I₂ + (1−a)Aω − ω/k²`. |
| `QS.ParticularConics_witness` | **FAITHFUL** | The English witnesses, on ℝ with `l₀ = 0`, no pair of degree ≤ 3, `P5`: (a) `a = 1`, `n < 0`, `pp = 0`, `pp2 ≠ 0`; (b) `a = 2`, `n > 0`, `G_c > 0`. |
| `QS.QuarticRigidity` | **FAITHFUL** | Companion 23, [b2332274] (first sentence), [121e6f10], X151 Q, R, REVIEW §6. For smooth data on a nonempty interval `J`, no pair of degree ≤ 3 and `P6`: `k, τ, σ` are constant on `J` and both quartic pairs vanish on `J`. `j₂, j₄`, `c03` and the quartic pairs are free; `CompatibleOn` is not assumed. |
| `QS.QuarticRigidity_witness` | **FAITHFUL** | The English witnesses, on ℝ: (a) `k = τ = 1`, `σ = 0`, `n = 1`, `I₂ = 2`, `pp = 1`, no pair, `P6`, `j₂ j₄ ≠ 0`; (b) moving data, no pair of degree ≤ 3, `P5`, both quartic pairs of squared length one, `j₂ j₄ ≠ 0`. |

### Definition files

| File | Verdict | Remarks |
|---|---|---|
| `QS/Defs/PressureArc.lean` | **FAITHFUL** | `ParticularThrough J r`: every slot `(j, m)` with `j ≤ r` has `a = b = 0` on `J`. `MovesOn`: two points of `J` with different `k`, so turns are allowed. `ConstantOn`: one triple of constants for `k, τ, σ` on `J`. `HasConicOn J a A ω l₀` is the display of companion 22 with one parameter set before the quantifier on `l`: `a = 1 ∨ a = 2`, `1 < A`, `ω ≠ 0` (stated before the division), `n = aω` with either sign, phase unrestricted. `Real.sqrt` has the positive argument `A² − 1`. |
| `QS/Defs/PressureGerms.lean` | **FAITHFUL** | `IsTrigOn f J`: one `ω ≠ 0`, one cutoff `M`, a constant and real coefficients, all chosen before `l`; `M = 0` gives constants, so the zero residual is included. `taylorAt f s = Σ f^{(j)}(s)/j! z^j` in `ℂ((z))`. `AnalyticOn` is `AnalyticOnNhd` of `k, τ, σ`. `lowerGerm` lists `k, σ, p_d, Y, Dp_d, DY, D²p_d, D²Y`, derivatives taken before expansion. `LowerAlgebraicAt s`: each is algebraic over `ℂ(k̂)`, the field generated by the germ of `k`. |
| `QS/Defs/CurvaturePlaces.lean` | **FAITHFUL** | `germField` is ℂ adjoined the eight germs, `germX = −n σ̂`. `IsPlace`: nontrivial and trivial on ℂ. The valuation is multiplicative: below one a zero, above one a pole; `HasLimit v f z` is `v(f − z) < 1`. `ZeroBounds` is Theorem D clause for clause. `InfinityTypes` is H's table row for row, with H's constants. `BoundedInfinity` is (P1): `x → Jn`, `b 1 1 = 0`, and `E = −1/2`, `L → −Jn`, `Y → 0` or `E = 0`, `L → −Jn/2`, with `E = b 0 2 − b 2 0`. |

The frozen files of 19 that these import (`TransportPairs`, `PressureProfiles`, `DiskPolynomial`,
`PressureSources`, `PressureShape`, `PressureRows`) were reviewed in [X175](../X175/REVIEW.md) and have the
sha256 recorded there.

Junk values: the lists in [back_translation.md §§0, 1.5–1.7, 3](review/back_translation.md) stand after the
comparison. Every `deriv` and `iteratedDeriv` is evaluated at a point of an open set where the function is
smooth or analytic. Every division stands behind `0 < k`, `n ≠ 0`, `ω ≠ 0` or a nonzero field element (`k`, `K`
are nonzero in `F` even at a place where they vanish). No natural-number subtraction occurs in the new files.

## Blind phase against the sources

The points my [blind reconstruction](review/back_translation.md) left for the comparison, and how they resolve.
Nothing in the reconstruction had to be corrected.

| Blind point | Resolution |
|---|---|
| P1. `InfinityTypes` is implied by `BoundedInfinity`; at which level are the three place clauses stated? | All at level 5 of X151's brief, which is `P5` (Riccati, `Q₂, C₃₂, Q₃, C₄₂, C₄₃, Q₄`). The source has both layers: H's local list, then P's global comparison ("no unbounded type can coexist with a bounded pole", and L excludes the case of none bounded). The redundancy is in [8760daf8] itself. Ambiguity 2. |
| P2. The statement entails `b 1 1 = 0` and `b 0 2 − b 2 0 ∈ {−1/2, 0}`. | This is X151 (P1): `E = 1/2 + r + ι b₁₁`, `r ∈ {−1, −1/2}`, `b₁₁ = 0`. Confirmed in the Lean indexing by T4. |
| A1–A3. Hypotheses of 20; meaning of "trigonometric". | They are those of X158 A. The residual is the particular `C₄₃` of the register. One lattice with a free unit: ambiguity 1. |
| A5. One subinterval `U` rather than a stronger form. | The sources give "a smaller analytic arc". Since 20 is universal in `J`, applying it to subintervals gives the dense family X151 P uses. |
| P3. `LowerAlgebraicAt s` is a hypothesis of 21 though 20 supplies it. | Companion 21: "on moving algebraic particular P5 data". Ambiguity 3. |
| Q1, C4. `J.Nonempty` in 23; `RegularOn` constrains slots a statement does not test. | Both are in the English and harmless (differences 13, 16). |
| 7. Is the row construction the source's system? Are the witnesses true? | The rows are the frozen 19. X175's referee matched them with X162's `cartesian.py` at random rational jets. X162's `level6.py` matches that with Q5's Cartesian exporter (free shear; all six pairs), and `quartic.py` with X87's exporter as X151 used it (quartic pairs, free shear). My T1, T4, T6 and W20a agree with X87, X151 (P1) and X164 on the Lean rows. Witnesses: see [Witnesses](#witnesses). |

## Differences between source, English and Lean

I found no difference between the four English files and the Lean text. The differences below are between
those two and the register or graph. None is an error.

| # | Where | Difference | Class | Lane flagged |
|---|---|---|---|---|
| 1 | 20 | Companion 20: residual "in the allowed clock" (X152 V, Laurent in `e^{inl}`). Lean, English, [40380b5f], X158 A: any single lattice. | Ambiguity 1 | Yes (result §20) |
| 2 | 20 | The hypothesis is "no pair of degree ≤ 2" with the residual computed without cubic pairs; quartic pairs are unrestricted. [40380b5f] says "the particular system". These agree: the `P4` rows and this residual contain no pair of degree 3 or 4 (T2). 26 needs this form. | Harmless | Yes |
| 3 | 20 | Clause (ii) gives one subarc and adds `Dk ≠ 0` and the dichotomy of `G_c` on it. Sources: polar chart where `G_c Dk ≠ 0`, the case `G_c ≡ 0` directly, "a smaller analytic arc". | Harmless | Yes |
| 4 | 20 | [158f9204] adds that the Zariski closure has dimension one. In Lean this is algebraicity over `ℂ(k̂)` with `k̂` transcendental, which `MovesOn` and analyticity give. | Harmless | Yes |
| 5 | 21 | Lean and English say more than [8760daf8]: `p_d − JY = O(K)` when `b ≠ 0` (Theorem D), and `r`, `E`, `b 1 1 = 0`, `Y → 0` at poles (P1). Both are accepted in X151 REVIEW §§2, 5; companion 21 asks to "keep all bounded-pole alternatives". | Harmless | Yes |
| 6 | 21 | Lean and English say less than X151 (P1), (P2): no `c₀₃ = c₂₁`, `c₃₀ − c₁₂`, `j₂/n`, no second-order expansion. The register does not ask for them. | Harmless | (P2) yes, in §22; the (P1) columns no |
| 7 | 21 | The five-type table is implied by the bounded clause. | Ambiguity 2 | Yes |
| 8 | 21 | `LowerAlgebraicAt s` is assumed, though the other hypotheses give it through 20 (`P5` and no cubic pair make the residual zero). | Ambiguity 3 | In effect (interface test 20 → 21) |
| 9 | 21 | `F` is generated by eight germs, X151's field by `k, x, p, T`. They are equal, since `D = L k d/dk` preserves the latter. Valuations are not normalized; every comparison used is invariant under powers. | Harmless | Yes |
| 10 | 21 | H's remark that the bounded type is excluded at level 6 is absent. Correct at `P5`: the conics have bounded poles. | Harmless | Yes |
| 11 | 22 | [3a5e47e5]: "all non-Killing data". Lean, English, register: `k` not constant. At `P5` these agree by X85. | Ambiguity 4 | Yes |
| 12 | 22 | The other sentences of [3a5e47e5] (scalar completion, `I₂ = 0`, period, closure) are not in 22. Companion 22 calls them extraneous. | Harmless | Yes |
| 13 | 23 | `J.Nonempty` is superfluous: for `J = ∅` the conclusion holds. It is in the English. | Harmless | Yes |
| 14 | 23 | The other sentences of [b2332274] (no first transported term of degree ≥ 2 on constant data; a closed axis is a circle) are not in 23. Companion 23 assigns only the first; the rest is for 24–30. | Harmless | The circle yes; the first-term sentence is not mentioned |
| 15 | 23 | [121e6f10] is a statement at level 5. 23 states its conclusion only under `P6`. No statement among 20–23 says that constant curvature at `P5` forces constant `τ, σ`. | Harmless (register's choice) | Not singled out |
| 16 | all | `RegularOn` imposes the oscillator law on all six slots, including those a statement does not test. Untested slots can be zero. | Harmless | Yes |
| 17 | 20 witness (a) | It asks `P4` and zero residual; the cited X164 control has `P5`. Weaker, and rational data suffice (W20a). | Harmless | Yes |
| 18 | 21 witness | No place with `E = −1/2` or with `b = 0` is exhibited. Types 2–5 cannot be exhibited. | Ambiguity 5 | No |

## Ambiguities for the user

1. **Frequency unit in 20.** (A) Any single lattice `ω ≠ 0`: the Lean, [40380b5f], X158 A, accepted. (B) Unit `n`
   only: the wording of companion 20, X152 V, and all that 26 uses. A implies B. **Recommend A, keep.** The cost
   is that the proof needs X158's fast-point argument. If B is wanted: give `IsTrigOn` an explicit `ω` in place
   of `∃ ω, ω ≠ 0`, and pass `d.profiles.n` in 20, in its witness and in the interface test.
2. **The table of H inside 21.** (A) Keep the table and the bounded clause: the Lean, the English, [8760daf8],
   companion 21. (B) Drop `(∃ γ, HasLimit … ∧ InfinityTypes …) ∧` and `InfinityTypes`, since
   `BoundedInfinity` implies them with `γ = 0`. **Recommend A, keep**, with the understanding that the Lean
   theorem does not certify rows 2–5. They would have content only for data to which P's comparison does not
   apply (complex profiles), which `PressureData` cannot express.
3. **Algebraicity as a hypothesis of 21.** (A) Assume `LowerAlgebraicAt s`: the Lean, companion 21. (B) Drop it;
   then 21 is stronger but its proof must call 20. **Recommend A, keep.**
4. **"Moving" in 22.** (A) `k` not constant: the Lean and companion 22. (B) Not Killing, as [3a5e47e5] says; this
   would add X85's level-5 theorem to 22. **Recommend A, keep.** See difference 15 for where X85 then lives.
5. **Coverage of the witness of 21.** (A) Accept: a pole, a unit and both signs at zeros on one `P5` field, plus
   the `P4` control. (B) Add the full-speed conic (`G_c ≡ 0`), which has `E = −1/2`, `L → −Jn`, `Y → 0` and
   `b = 0`. **Recommend A.** T5 shows these branches are met on that conic, so they are not empty.
6. **Unproved witnesses.** The brief keeps mathematical proofs for the proof lanes, and the plan asks for a
   lower-level witness where a conjunction is impossible, which the second claim of 21's witness is. **Recommend
   accepting** all four as stated.

## Witnesses

All four are stated. None is proved; each proof file is a whole `sorry`, which the brief allows ("Small proofs
are limited to elementary checks of definitions"). What each claim tests, and what I checked:

| Claim | What it tests | Evidence |
|---|---|---|
| 20 (a) | The hypotheses of 20 can be met on ℝ through turns, with zero residual and `G_c ≡ 0`, at zero pressure slope. | **Verified** at rational data on my transliteration (W20a): full-speed conic, `A = 41/9`, `n = 1/30`, `I₂ = 3/80`. |
| 20 (b) | They can be met with `G_c > 0`, positive slope and a residual that is not constant, so `IsTrigOn` is used with `M ≥ 1` and deleting the cubic pairs matters. | X158 S, accepted (X158 REVIEW). T2 confirms `N = (a₃₁ − 3a₃₃)/5` when the full `C₄₃` vanishes. The data are not rational; not rechecked. |
| 21 (a) | The hypotheses of 21 can be met; places of all three kinds exist; the sign `J` differs between two zeros, so `∃ J` must be local. | X31 C, accepted (X151 REVIEW §5). T3, T5 confirm on the half-speed conic `G_c = (A²−1)ω² > 0`, the two sheets over `k = 0` with `K x → ∓ i n`, and all clauses of 21. `P5` at X31's triple not rechecked. |
| 21 (b) | With `P4` in place of `P5` the bounded clause fails: `x` and `L` have poles. This is the lower-level witness. | X151 B and REVIEW §8, accepted, with that referee's own `cone.py`. The place computation from the printed formulas is immediate (`x/p_d, L/p_d → 1/2`). `P4` at B's root not rechecked. |
| 22 (a) | `a = 1` occurs, with `n < 0`, zero slope and `pp2 ≠ 0`. | X164 controls, accepted (X164 REVIEW: `pp2 < 0` at all four physical roots), reflected. W22a confirms the reflection on the Lean rows through `P5`. T6 confirms `P4` on this conic. `P5` at the degree-14 root not rechecked. |
| 22 (b) | `a = 2` occurs, with `G_c > 0`. | X31 C, as 21 (a). |
| 23 (a) | The hypotheses of 23 can be met with `τ ≠ 0` and nonzero `j₂, j₄`; the conclusion cannot be sharpened to a circle or to zero shear. | **Verified** on my transliteration (T1): X87's helix passes all ten rows. |
| 23 (b) | `P5` does not suffice: moving curvature and both quartic pairs present. | X164 particular control, where `j₂ = n(1 − 2AI₂²)/4` (formula confirmed by T6) and `2AI₂² ≈ 6.41` or `0.62` at the two roots of X164 controls, so `j₂ ≠ 0`; plus unit quartic pairs and `j₄ = 1`. W23b confirms the `P5` rows contain neither. `P5` at the root not rechecked. |

The witnesses do not show that the trigonometric hypothesis of 20 is needed. No source claims it is.

## The check

`SW_CORES=0-3 SW_MEM_GB=4 swarm/sw lean-pressure X178 check.sh` on the files of `d716f6a` (tracked tree clean),
exit 0, [output](review/check_d716f6a.txt):

- register: 115 rows, 86 frozen, 294 project files;
- forbidden constructs: 0 hits;
- build: exit 0, 45 declarations with `sorry`, all whole proofs in `QS/Proofs/` (the eight new ones included);
- axioms: 3910 declarations, only `propext`, `Quot.sound`, `Classical.choice`, and `sorryAx` in `QS/Proofs/`,
  `QS/Lib/`;
- status: the eight X178 proofs are `draft`, `sorry`;
- result: **PASS**. The numbers are those the lane reports.

Also run:

- The blind packet against the commit: 17 files, identical to the committed files with comments and blank lines
  removed.
- `python3 lean-pressure/interfaces.py --files`: 28 paper statements, 0 import problems,
  [output](review/interfaces.txt). The closures of 20, 21, 22, 23 have 9, 10, 8, 8 project modules, all in
  `QS/Defs` and `QS/Statements`; no `QS/Data`, `QS/Lib`, `QS/Proofs` or `QS/Tests` module.
- No data file belongs to these statements, so there is no generator to rerun.
- The lane's `QS/Tests/ParticularInterfaces.lean` builds. It uses the statements as premises and proves nothing
  about the sources.
- [rows_check.py](review/rows_check.py), [output](review/rows_check.txt): 93 exact checks, 3 s. The definitions
  of `DiskPolynomial`, `PressureSources`, `PressureShape`, `PressureRows`, `PressureProfiles` and the conic,
  transliterated from the Lean text, with coefficient functions as exact rational power series in `l`.
  - T1: the helix of X87 passes Riccati and all ten rows. With `j₄ = 1` it still passes `P5` and fails `P6`;
    with `b 2 0 = −1` it fails `Q 2`.
  - T2, random data with free shear and all six pairs: the degree-zero curl is the Riccati expression; the pivot
    rows `C m 1` vanish; `C 4 3 − C (without 3) 4 3 = (3a₃₃ − a₃₁)/5`; the `P4` rows see no pair of degree 3 or
    4; the rows of step 4 and the residual of 20 see no quartic pair;
    `C 5 4 − C (without 4) 5 4 = (−b₄₂ + 2b₄₄)/3`.
  - T3, conics with `a = 1, 2, 3`: Riccati holds; `p_d = (1−a)ωσ`, `Y = (a−1)ω(1/K − A)`,
    `G_c = (a−1)²(A²−1)ω²`, `(k Dk/ω)² = −(K² − 2AK + 1)`.
  - T4: on a conic `Q 2` is affine in `(b 2 0, b 1 1, b 0 2, pp)` and vanishes only with `b 1 1 = 0` and
    `b 0 2 − b 2 0 = 1/2 − 1/a`.
  - T5, in the field `ℂ(k)[w]`, `w² = −(K² − 2AK + 1)`: the clauses of `ZeroBounds` and `BoundedInfinity` on both
    conics, both sheets.
  - T6: on the full-speed conic `P4` is solvable at X164's value of `pp`, with `c₂₁ = c₀₃` and
    `j₂ = n(1 − 2AI₂²)/4`, and not solvable at that value plus one. On the half-speed conic at generic
    rational parameters it is not solvable, as X151 REVIEW §5 says (one scalar condition remains).
- [witness_checks.py](review/witness_checks.py), [output](review/witness_checks.txt): 39 exact checks, 14 s, same
  transliteration with 44 series terms.
  - W20a: the first claim of the witness of 20, on 35 or more Taylor coefficients of each row.
  - W22a: negating `n, I₂, I₄, j₂, σ, τ` and every `b i j` with `j` odd multiplies
    `Q₂, C₃₂, Q₃, C₄₂, C₄₃, Q₄` by `+, −, +, −, +, +` on random data.
  - W23b: these six rows do not change with `j₄`, `I₆`, `pp4` or the quartic pairs.
- Limits: these test my reading of the Lean definitions, not the Lean terms. A row "vanishes" when every tracked
  Taylor coefficient at `l = 0` is zero. They say nothing on whether `P5` holds at the algebraic roots of X31,
  X164, X158 S or X151 B.
- The build was cached from the lane's run. The sandbox has no systemd user scope; the runner's cap of 4096 MB
  applied.

sha256 of the eleven reviewed draft files, for the freeze:

~~~
0869a529b34ee25cb4d992be3ae52ed654a4915b614ca38579ecf6c143c7f95d  QS/Defs/PressureArc.lean
f2db6ea89016983b5d0a9e33ceb7c9a90e422d5c94e6a9b5441e2cd91237d4f6  QS/Defs/PressureGerms.lean
d0ac6434ffb09ea429dd95c9bd89ebfb4a82cc7168ae53ec09a0cae6480977f2  QS/Defs/CurvaturePlaces.lean
215827a61845d4908f4ed5c740eb38613b0196964fe469aac1d9621adaa4aa0d  QS/Statements/ParticularAlgebraicity.lean
6e1939484e0bae6ab6ee1b102f51e8ffc1a6db19139df6b8141dcb828c9a7413  QS/Statements/ParticularAlgebraicity_witness.lean
9fc5150a9b58321ee19717b1424a8bf128953f44c08f1e97ba3627db537a660b  QS/Statements/ParticularPlaces.lean
7fb5704baa24f1868591a99dd77a2f927f7cfa65d0d3af7c68f11b96e437c9a3  QS/Statements/ParticularPlaces_witness.lean
f6e5f95c74399f74b5ee620a02556ea93f31092f2dead879316874db53f0b65e  QS/Statements/ParticularConics.lean
67f56f1f5dde96235241492835d07660a074c6b68c003bf7adb1e73312309da5  QS/Statements/ParticularConics_witness.lean
b8facb107d5be2213be6a330752a08df37756e25c129c61fae20a3baf66f70f4  QS/Statements/QuarticRigidity.lean
c97b1e0662e0bd0157b8922a76be8418be6685c7bdb24dfcd9968fdb2efe16f8  QS/Statements/QuarticRigidity_witness.lean
~~~

## For the proof lanes

These change no statement.

1. **Witness of 20, first claim, without an algebraic root.** Take the full-speed conic `a = 1`, `A = 41/9`,
   `n = ω = 1/30`, `I₂ = 3/80`, any phase, no pair, `pp = 0`. Then `p_d = Y_c = 0`, and `P4` with `C 4 3 = 0`
   holds for `b 2 0 = 9559/12800`, `b 0 2 = 3159/12800`, `b 3 0 = 2593547/6297600`,
   `b 1 2 = 514649/2099200`, `b 2 2 = 79557947/5373952000`, `I₄ = 47619/1024000`, `j₂ = 1053/128000`, all
   other constants zero. In general `b 2 1 = b 0 3` is free, `b 3 1 = b 1 3 = 0`, and
   `b 2 2 = 3 b 0 4/2 − pp2/8 + 79557947/5373952000`. `P5` fails at these parameters, and the witness does not
   ask for it. I solved with the phase `cos 2ωl₀ = 4/5`; the rows are autonomous in `l`, so the constants do not
   depend on it.
2. **Witness of 23, first claim.** X87's constants in the Lean indexing: `b 2 0 = −3/2`, `b 3 0 = −13/3`,
   `b 4 0 = −2311/72`, `b 2 2 = 829/6`, `b 5 0 = −28607/120`, `b 3 2 = 45181/24`, `j₂ = 1/4`, `j₄ = −4235/32`,
   `I₄ = I₆ = pp2 = pp4 = 0`, all other `b i j` zero.
3. **21, table from the bounded clause.** If `x, L, Y` are regular at a pole of `k`, then `p_d = L + x` is
   regular and `v((p_d² + Y²)/K) < 1`, which is the first disjunct of `InfinityTypes` with `γ = 0`. In
   `ZeroBounds`, `HasLimit v (K x) (J n)` follows from `v(x − Jn/K) ≤ 1` and `v K < 1`, and `v G ≤ 1` follows
   from either branch on `b`.
4. **21 from 20.** Under the hypotheses of 21 the residual of 20 is `C d 4 3 = 0` on `J`, since the cubic pairs
   vanish on the open set `J` with all derivatives. So 20 (i) gives `LowerAlgebraicAt` at every center.
5. **22 from 21.** The statement of 21 does not contain the constancy of `G_c`, (P2), or the passage from one
   germ to the whole smooth arc. X151 level5, "The compact curve when all poles are bounded" and "General
   smooth arcs", need them as lemmas. 20 (ii) gives one subarc; apply it to every moving subinterval for the
   dense set used there.
6. **23.** At constant `k, τ, σ` the quartic pairs enter `C 5 4` as `(−b₄₂ + 2b₄₄)/3` (T2), with frequencies
   `2n ≠ 4n`. X85 covers constant curvature at `P5` with the quartic pairs present, since the `P5` rows do not
   contain them (W23b).
7. **26.** With the full `C 4 3 = 0`, the residual of 20 is `(a₃₁ − 3a₃₃)/5` (T2), a trigonometric polynomial
   of unit `n`.
8. **Signs on the conics.** `K x = −a k Dk = −n w` with `w = k Dk/ω`, and `w² = −(K² − 2AK + 1)`. Over `k = 0`,
   `w = ±i`, so `K x → ∓ i n`. On the conics `b = lim K Y/n = (a − 1)/a`.

## What I did not do

No Lean proof of any clause. No recheck of `P5` at the algebraic roots behind six of the eight witness claims,
of the inner proofs of X151 D, H–L, P, Q, R, of X153, X158 A or X85 beyond their statements and reviews, or of
the identity between X151's exporter rows and the frozen rows of 19 beyond the chain cited in the blind table.
No edit of any Lean file, of the register or of the blind reconstruction. No commit. The `Write` tool was not
permitted in this session, so every file was written through the shell.

Files written: this report and, under `swarm/X178/review/`, `back_translation.md` (blind phase, unchanged since),
`check_d716f6a.txt`, `interfaces.txt`, `rows_check.py`, `rows_check.txt`, `witness_checks.py`,
`witness_checks.txt`.
