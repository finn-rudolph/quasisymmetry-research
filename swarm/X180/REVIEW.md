# X180 statement referee report · careful review

2026-12-14 09:54 EST (from `date`). Reviewed commit `77f6acf0a630406f644d8a5abfee96d61186058e` (tracked tree clean).
Referee: Fable 5.2, cores 0–1, 4 GB. The blind reconstruction is
[review/back_translation.md](review/back_translation.md), written before any source was read and left unchanged
(sha256 `63e7ada5…`).

## Important

**All four statements and the new definition file `QS/Defs/IndependentClock.lean` are FAITHFUL. No Lean edit is
required.** The Lean text says what companions 27–28, the graph entries [c85d154f], [f7336e11], [dd58d814], the
cited parts of X165 (norm, REVIEW_1, examples), X161 (theorem) and X164 (controls), and the two English files say,
with the same hypotheses, quantifiers, clocks, fields, signs and constants. No junk value can satisfy a hypothesis
or a conclusion. I found no error in the Lean or in the English.

**The package check passes on my rerun** at this commit ([The check](#the-check)). The four new proofs are whole
`sorry` stubs, as the brief allows, so nonvacuity is not yet proved in Lean.

**One finding the lane did not flag, and which touches the graph.** The clause "if `G_c = 0` then `r = 2`" of 27 is
true about no data. On a real Taylor germ, `G_c = 0` and the Riccati equation give `k² = A + √(A²−1)·cos(2n(l − l₀))`,
so `k² ∈ ℂ(ξ²)` and `k` is algebraic over `ℂ(ξ)`: the premise contradicts the independence under which the clause
is stated. The clause is in the source ([c85d154f]: "For a real Taylor germ the bound also holds at p²+Y² = 0";
X165 norm lines 7 and 152; REVIEW_1 row 1), so the Lean is faithful, and the statement stays true and provable.
Details and a proposed sentence for the English are in [The zero-norm clause](#the-zero-norm-clause).

My own exact checks (not Lean proofs; they test my transliteration of the frozen recursion, written from the
comment-free packet; [script](review/witness_check.py), [transcript](review/witness_check.txt), 37 checks, exit 0):

- The first witness of 27 holds: on X165's family at `A² = 112/85` with the listed constants, Riccati, `Q₂`, `C₃₂`,
  `Q₃` vanish identically; `G_c = 9n²(A²−1)/4 > 0`; the first pair has squared amplitude `n²v²(A²−1) > 0`.
- The first witness of 28 holds: at `A² = 5308912/2419885` with the cubic of index one, Riccati, `Q₂`, `C₃₂`, `Q₃`,
  `C₄₃` vanish identically, and `C₄₂`, `Q₄` do not. Their `[k⁴]` coefficients are `−(108/37)n³` and `(540/37)n⁴`,
  the numbers of X165 examples. So the frozen Lean rows agree with the source's rows through level five on this
  family, normalization included.
- Controls: with the sign of `a₁₁` reversed, with `v` doubled, or with `b 2 0` and `b 0 2` exchanged, `P4` fails.
- The three increments quoted in the English of 28 hold: `2(p_d a₁₁ + n b₁₁)/3` in `Q₂`; `−b₂₂/2` and
  `2p_d a₂₂ + 3n b₂₂` in `C₃₂`, `Q₃`; `(3a₃₃ − a₃₁)/5` in `C₄₃`.

Three more facts the user should have in view:

1. **Part 3 of 27 may be about nothing.** No data are known with the `P4` rows flat, an early pair active and `k`
   transcendental over `ℂ(ξ)`; whether any exist is open question 1 of X165 REVIEW_1. If 28 is true, such data
   cannot also have `C₄₃` flat. The lane says this plainly (result.md, Witness audit) and the English says the
   second witness "imposes no reconstructed row". This follows the plan (implementation.md: for an impossible or
   unknown conjunction give the realizable portions and say which equations they satisfy).
2. **Parts 1 and 2 of 27 need no row.** `g·n = p/h` reduced with `h ∈ {1, 2}`, `ξʰ = u^{|p|}`, and the equivalence
   of the two independence tests follow from `CompatibleOn` and the active pair. They are the clock comparison the
   brief asked for, stated as conclusions; 28 and the interface tests use them. Harmless.
3. **The second witness of 28 is not recomputed.** Its `P4` and `C₄₃` claims are the `P5` solution of X164 controls
   at a root of a degree-14 polynomial, the same data as the frozen witness of 25. I checked only what needs no
   root ([Witnesses](#witnesses)).

## Verdicts

### Statements

| Lean name | Verdict | Says, in plain mathematics |
|---|---|---|
| `QS.IndependentClockDimension` | **FAITHFUL** | Companion 27, [c85d154f], X165 norm §§1–3, REVIEW_1 §1. Real smooth data on an open set, `k > 0`, `n ≠ 0`, `g > 0`, 19's selection rule; at a center `s` the Riccati residual, `Q₂`, `C₃₂`, `Q₃` are flat and (1,1) or (2,2) is nonzero. Then (1) `g·n = p/h` reduced, `h ∈ {1,2}`, `ξʰ = u^{|p|}` for `ξ = e^{i|n|l}`, `u = e^{il/g}`; (2) `k` is transcendental over `ℂ(u)` iff over `ℂ(ξ)`; (3) if it is, the field `E = ℂ(ξ, Dᵃk, Dᵃx, Dᵃp_d, DᵃY_c)` has `trdeg_ℂ E = 2` and is finite over `ℂ(k,ξ)`, or has `trdeg_ℂ E = 3` with `x` transcendental over `ℂ(k,ξ)` and is finite over `ℂ(k,ξ,x)`; and if the series of `G_c` is zero, the degree is 2. |
| `QS.IndependentClockDimension_witness` | **FAITHFUL** | The two English witnesses, on ℝ. (a) Analytic `P4` data, `n > 0`, `g·n = 1`, `pp = pp2 = pp4 = 0`, `k` algebraic over `ℂ(ξ)` at 0, `a₁₁(0) = 0`, (2,2) absent, `G_c > 0` and (1,1) nonzero everywhere. Verified exactly. (b) Analytic Riccati data, `g = 1`, `n = −1`, zero pressure jets, `k` transcendental over `ℂ(ξ)` and `x` over `ℂ(k,ξ)` at 0, all six pairs of squared length one. No row is asserted, as the English says. |
| `QS.IndependentClockExclusion` | **FAITHFUL** | Companion 28, [f7336e11], [dd58d814], X161 theorem, X165 REVIEW_1 rows 2–7. Same data; if in addition `C₄₃` is flat at `s`, then `k` is algebraic over `ℂ(ξ)` and over `ℂ(u)`. This is the contrapositive of "independent `k`, `ξ` and the four rows exclude both early pairs". |
| `QS.IndependentClockExclusion_witness` | **FAITHFUL** | The two English witnesses, on ℝ, both analytic with moving `k`, `P4`, `C₄₃ ≡ 0`, `n > 0`, `k` algebraic over both clocks at 0. (a) `g·n = 1`, `pp > 0`, (1,1) and (3,1) nonzero everywhere, (2,2) and (3,3) absent, `C₄₂` and `Q₄` each nonzero somewhere. Verified exactly. (b) `g·n = 1/2`, `pp = 0`, `pp2 ≠ 0`, and everywhere `G_c = 0`, (2,2) nonzero, both quartic pairs of squared length one. |

### Definitions

| File | Verdict | Notes |
|---|---|---|
| `QS/Defs/IndependentClock.lean` (new) | **FAITHFUL** | `pairClockAt d s` is the Taylor series at `s` of `e^{i|n|l}`, real absolute value, initial phase included: X165 REVIEW_1's `ξ = exp(i|w|l/g_ax)` with `w = g·n`, and `Dξ = I n ξ`, `I = i·sgn n`. `pairClockField = ℂ(ξ)`. `pairStateField` adjoins `ξ` and the series of every derivative, order zero included, of `k`, `x`, `p_d`, `Y_c`: the differential field `ℂ⟨k, ξ, x, p, Y⟩_D` of [c85d154f], as an ordinary field. |
| The nine frozen files it imports | unchanged | `TransportPairs`, `PressureProfiles`, `DiskPolynomial`, `PressureSources`, `PressureShape`, `PressureRows`, `PressureArc`, `PressureGerms`, `PressureClock`: frozen after the reviews of X175, X178, X179; the hash step of the check passes. My transliteration of the recursion reproduces X165's constants (above). |

## The zero-norm clause

Not an error, and not a difference between the three texts: source, English and Lean agree. It is a clause that
is trivially true.

- Hypotheses used: `RegularOn`, `s ∈ J`, the Riccati part of `TaylorRowsThrough`, and "the series of `G_c` at `s` is
  zero".
- `G_c = p_d² + Y_c²` with real series, so both series vanish. Then `Dk/k = nσ`, `τ = I₂ − n/k²`, and Riccati becomes
  `D²k = n²(k⁻³ − k)`, that is `2w w″ − w′² + 4n²(w² − 1) = 0` for `w = k²` (the lane and X165 norm reach this
  equation).
- For every initial pair `(w(0) > 0, w′(0))` the conic `A + √(A²−1)·cos(2nz + φ)` with
  `A = (w₀² + 1 + w₁²/(4n²))/(2w₀) ≥ 1` is a solution, and the formal solution is unique. So
  `k² = A + (√(A²−1)/2)(e^{iφ}ξ^{±2} + e^{−iφ}ξ^{∓2}) ∈ ℂ(ξ)`.
- Hence `k` is algebraic over `ℂ(ξ)`, the guard of part 3 fails, and `E = ℂ(ξ, k)` has transcendence degree 1.
  The second witness of 28 and the witness of 24 are such data.
- Checks T5 of the script confirm the three identities symbolically. The conic is already in the graph
  ([3a5e47e5] at matched frequency; X164 REVIEW, "Relation to the graph", item 3, with `σ = D log k/n`,
  `τ = I₂ − n/K`); what was not
  noticed is that it empties the clause.

Consequences:

- The Lean clause `taylorAt d.Gc s = 0 → r = 2` can be proved either as the source does (first integral, `x`
  algebraic over `k`) or in two lines from the contradiction. Removing it would give a logically equivalent
  statement.
- Under independence `G_c ≠ 0` always, which is what the polar pivots `8G_c/3`, `−G_c` of the proof need.
- No witness of the clause can exist, so none is missing.

Proposed edit, English only (optional; the Lean stays as it is). In
`lean-pressure/statements/IndependentClockDimension.md`, after the sentence "If $G_c=0$, only the first alternative
can hold." add:

> This last sentence is about no data. With $p_d=Y_c=0$ the Riccati equation is $D^2k=n^2(k^{-3}-k)$, whose
> solutions with $k(s)>0$ are $k^2=A+\sqrt{A^2-1}\cos(2n(l-l_0))$, $A\ge1$. Then $k^2\in\mathbb C(\xi^2)$, so
> $k$ is algebraic over $\mathbb C(\xi)$. Independence of $k,\xi$ therefore implies $G_c\ne0$.

The same remark belongs in `swarm/X180/result.md` after "This accounts for the explicit dimension-two clause under
independence."

## Comparison of the three texts

Every difference between the sources, `result.md`, the English files and the Lean (through my blind reading):

| # | Difference | Kind | Flagged by the lane |
|---|---|---|---|
| 1 | X165 norm proves the bound for `G ≠ 0` in any differential field over ℂ; 27 is stated for real Taylor data only. | Harmless. Companion 27 says "On real Taylor data"; the general field lemma is left to the proof. | Yes ("Meaning-changing scope") |
| 2 | Rows are flat residuals at one center, not identities on an interval. | Harmless. This is the source's "real Taylor germ" with "all row equations differential identities"; the same `TaylorRowsThrough` as frozen 24–26; the hypothesis is weaker, the theorem stronger. | Yes ("Meaning-changing row convention") |
| 3 | [c85d154f] says degree at most three; 27 says exactly two or three, with `E` finite over `ℂ(k,ξ)` or `ℂ(k,ξ,x)`. | Harmless. Degree ≥ 2 is the independence; finiteness is X165 norm line 152 and REVIEW_1 §1 last bullet, and companion 27 asks for it. | Yes ("Meaning-changing dimension convention") |
| 4 | The clause for `G_c = 0` is the same in all three, and vacuous. | Trivially true clause ([above](#the-zero-norm-clause)). | **No** |
| 5 | No witness has the rows together with independence. | Inherent: an open existence question. | Yes |
| 6 | Parts 1–2 of 27 are stated after "Suppose P4 holds" but need no row. | Harmless. | Partly (called conclusions; not said to be row-free) |
| 7 | The sources say the pairs vanish under independence; 28 says an active pair forces `k` algebraic over each clock. | Harmless: contrapositive, and the English gives both forms. The clause over `u` is the one 29 combines with 25. | Yes |
| 8 | [f7336e11] also says the differential field is finite over the clock field; 28 does not. | Harmless: it is 28 with the `P4` clause of 24, type-checked in `IndependentClockInterfaces`. | Yes |
| 9 | `E` is generated with `ξ`, and with `x`, `p_d`, `Y_c` instead of `σ`, `τ`; the profile clock `u` is not adjoined. | Harmless: same field as `ℂ⟨k, σ, τ⟩_D(ξ)` since `n ≠ 0`, `k ≠ 0`; `u` is algebraic over `ℂ(ξ)`, so the degree is the same. | Yes |
| 10 | "Pair nonzero" in the sources, "active at `s`" in the Lean. | Harmless: `a² + b²` is constant near `s` by the oscillator law. | Yes |
| 11 | The English of 27 points to the witness of 24 for a `G_c = 0`, `g·n = −1/2` example; the Lean witness of 27 does not contain it. | Harmless: a pointer. That example has `k` algebraic over the clock. | – |
| 12 | The Lean witness (a) of 28 leaves `pp2` and the quartic strength coefficients free; X165 sets them to zero. | Harmless in an existence claim. | – |
| 13 | Sources and English: in dimension three "`k`, `ξ`, `x` are algebraically independent". Lean: `x` is transcendental over `ℂ(k,ξ)`, inside the guard "`k` transcendental over `ℂ(ξ)`". | Harmless: equivalent, since `ξ` is transcendental over ℂ for `n ≠ 0`. | – |

Points my blind reading left open, now settled:

- `r` counts over ℂ and includes the clock: the sources say "ordinary transcendence degree" of the whole field.
- "Finite" is meant, not only algebraic: X165 norm line 152, by differentiating minimal polynomials.
- The frequency of `ξ` is `|n| = |w|/g`, of `u` it is `1/g`; `q = 1, 2` only (REVIEW_1, conventions).
- The extra row of 28 is `C₄₃` alone; `C₄₂`, `Q₄` are deliberately absent (witness (a) of 28 shows they can fail).
- The rows themselves: my transliteration of the Lean recursion reproduces the source's numbers.

## Ambiguities for the user

1. **Taylor data or identities (27, 28).** (a) Rows flat at one real center, the Lean; (b) rows holding on an
   interval. (a) is the stronger theorem, is what the sources prove, and is what 29 supplies. Recommendation: keep (a).
2. **How much of the dimension result to state (27).** (a) Degree two or three with finiteness over the named
   coordinates, the Lean; (b) only degree at most three, the graph sentence. 28's proof needs (a).
   Recommendation: keep (a).
3. **The clause for `G_c = 0` (27).** (a) Keep it, as the source has it, the Lean; (b) drop it, logically the same;
   (c) replace it by "`G_c` flat at `s` implies `k` algebraic over `ℂ(ξ)`", outside the guard, which is new
   content. Recommendation: (a), with the English sentence above.
4. **Direction of 28.** (a) Active pair implies algebraic over both clocks, the Lean; (b) independence implies both
   pairs vanish. Equivalent. Recommendation: keep (a); 29 uses it against 25 as it stands.
5. **Which clock generates `E` (27).** (a) `ξ` only, the Lean; (b) also `u`. Same degree and same finiteness.
   Recommendation: keep (a).

## Witnesses

| Claim | Stated | Proved in Lean | What it tests | My check |
|---|---|---|---|---|
| 27 (a) | Yes | No (stub) | All hypotheses of 27 at every center, with `h = 1`, zero pressure jets and `G_c > 0`; part 3 is not reached (`k` algebraic). | Exact: Riccati and the three rows vanish; `G_c`, the amplitude and the oscillator law as stated. |
| 27 (b) | Yes | No (stub) | That the two transcendence conditions of the three-dimensional alternative can hold for Riccati data with `n < 0` and all six pairs. It does **not** test the rows. | Exact for Riccati and the pairs; independence of `e^z`, `e^{iz}`, `z` is standard. |
| 28 (a) | Yes | No (stub) | All hypotheses of 28 at every center with moving `k` and `pp > 0`; that `P5` is not implied (both other level-five rows fail). | Exact, including the source's two nonzero coefficients. |
| 28 (b) | Yes | No (stub) | All hypotheses of 28 with `h = 2` and `G_c = 0`; that quartic pairs are invisible to the four rows. | Not recomputed for `P4`, `C₄₃` (X164 controls 40–77, graded ACCEPTED, exact in X164 REVIEW; same data as the frozen witness of 25). Exact for Riccati, `p_d = Y_c = 0`, the pair law and amplitude. |

No witness claims a spatially closed axis, and none needs one. Hypotheses with `n < 0` and flat rows are covered by
the frozen witness of 24, to which the English of 27 points.

## The check

`SW_CORES=0-1 SW_MEM_GB=4 swarm/sw lean-pressure X180 check.sh` at `77f6acf`: **PASS**, exit 0
([transcript](review/check_77f6acf.txt)).

- Register and hashes: 130 rows, 104 frozen, 352 project files.
- Forbidden constructs: 0 hits.
- Build: exit 0. 54 declarations use `sorry`, among them the four X180 stubs
  `QS/Proofs/IndependentClock{Dimension,Exclusion}{,_witness}.lean:5`. None is in `QS/Defs/`, `QS/Statements/` or
  `QS/Tests/`.
- Axioms: 5276 declarations checked, only the permitted ones.
- Status: the four X180 rows are `draft`, each `sorry` on itself only.

These numbers equal the lane's.

Other mechanical points:

- The blind packet regenerated at this commit is identical to the one I read (`diff -r`, 14 files).
- `python3 lean-pressure/interfaces.py --files`: 33 paper statements, 0 import problems.
- The statements import the ten definition files and Mathlib only: no data, tests, proofs or libraries.
- `QS/Tests/IndependentClockInterfaces.lean` builds without `sorry`. It checks `pairClockAt` against the clock
  library by `rfl`, the derivative and conjugation at `n < 0`, that 27 gives 28's two finite fields from
  independence over `u`, the four-row use of 28, the corollary with 24, and the use in 29 with 25, 26, 23.
- No data file belongs to this lane, so there is no generator to rerun.
- My exact check: `swarm/sw run X180 -u swarm/X180/review/witness_check.py`, 1 s, exit 0, script sha256
  `22acb035…`. Coefficient functions live in `F[k, 1/k] ⊕ σ·F[k, 1/k]` with `Dk = −(n/2)kσ`,
  `Dσ = n(Ak⁻² − k⁻⁴)`, `σ² = −1 + 2Ak⁻² − k⁻⁴`, and `F = ℚ[n]/(n⁴ − c₁c₂²)`, `A = n²/c₂`, for `A² = c₁`,
  `c₂ = 56/(243c₁)`, that is `n² = 56/(243A)`. Products are truncated at the total degree the step needs,
  never below it. Zero means zero normal form; the two nonvanishing claims rest on a nonzero exact coefficient
  and a float value at `l = 0.3`. It is internally checked evidence for the witnesses, not a certificate and
  not a Lean proof.

## For the graph and other lanes

- **[c85d154f].** Its sentence "For a real Taylor germ the bound also holds at p²+Y² = 0" is true and empty: at a
  real germ `p² + Y² = 0` with Riccati forces `k² ∈ ℂ(ξ²)`, so `k`, `ξ` are dependent. No revocation; a note would
  prevent a reader from looking for independent data with zero norm. The same holds for row 1 of the verdict table
  of X165 REVIEW_1 ("In a real Taylor germ G = 0 gives dimension two").
- **Proof lane of 27.** The clause for `G_c = 0` needs no finite-extension argument. Open question 1 of X165
  REVIEW_1 can be read with `G_c ≠ 0` from the start.
- **Proof lanes of the witnesses.** Constants that pass in the Lean indexing (`b i j` = coefficient of `uⁱvʲ`):
  - 27 (a): `A² = 112/85`, `n² = 56/(243A)`, `g = 1/n`, `I₂ = 3An/2`, `I₄ = (18575556673/7181299296)·An`,
    `b 2 0 = 21791/17298`, `b 0 2 = 115295/51894`, `b 3 0 = 16658873113/10771948944`,
    `b 1 2 = 1500947077/10771948944`, all other profile constants zero; `k² = A + √(A²−1)cos(nl)`,
    `σ = √(A²−1)sin(nl)/k²`, `τ = n/(2k²)`; `(a₁₁, b₁₁) = (1972/8649)·n·(−k²σ, k² − A)`.
  - 28 (a): the same family at `A² = 5308912/2419885` with the profile formulas of `swarm/X165/examples.txt`,
    `v = 36/37`, `(a₃₁, b₃₁) = V_a(−k²σ, k² − A)`, `V_a = −(58676507714214142240/580772104607475459)·An³`.
- Nothing here changes a frozen file or another lane's statement.
