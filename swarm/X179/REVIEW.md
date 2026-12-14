# X179 statement referee report · careful review

2026-12-14 08:58 EST (from `date`). Reviewed commit `443a23ff2bfbf3702e4072b82dc588008d0bc4a4` (tracked tree clean).
Referee: Fable 5.2, cores 0–1, 4 GB. The blind reconstruction is [review/back_translation.md](review/back_translation.md),
written before any source was read and left unchanged.

## Important

**All six statements and the new definition file `QS/Defs/PressureClock.lean` are FAITHFUL. No edit is required.**
The Lean text says what companions 24–26, the graph entries [2831fc81], [aaa773f7], [dca0c785], the theorems they
cite (X152 D with the rate lemma, X152 R, X152 V §5, X162 fields §1 and review item 7) and the three English files
say, with the same hypotheses, quantifiers, levels, fields, signs and constants. No junk value can satisfy a
hypothesis or a conclusion. I found no error in any of the three texts.

**The package check passes on my rerun** at this commit ([The check](#the-check)). The six new proofs are whole
`sorry` stubs, as the brief allows, so **nonvacuity is not yet proved in Lean**.

My own exact checks (not Lean proofs; they test my transliteration of the frozen recursion, written from the
comment-free packet):

- X87's helix satisfies Riccati and all ten rows of `P6`. This is the first claim of the witness of 26.
- The witness of 24 holds at explicit data: `n = −2√2`, `g·n = −1/2`, the pair `(n/36)(Kσ, K − 2)`, zero pressure
  and shear jets, and one set of strength coefficients ([constants](#for-the-proof-lanes)). The squared amplitude
  is 1/54. With the pair's sign reversed, or with another amplitude, `P4` has no solution, so the sign convention
  and the constant 1/54 are both tested.

Nothing here changes the graph or another lane's work. Four facts the user should have in view:

1. **24 and 25 assume Taylor identities at one center, not identities on an arc.** X152 R is displayed with the
   hierarchy holding on the axis; its proof and D work on formal Taylor series at one real point. The Lean
   hypothesis is the weaker one, so the theorem is the stronger one. The register asked for this reading and the
   lane flagged it ([ambiguity 1](#ambiguities-for-the-user)).
2. **25 cannot be expected to have a witness of its own hypotheses.** If 28 is true, flat rows through level six
   with an active early pair occur at no Taylor center; if 29 is true, `P6` on an arc leaves no pair at all. The
   same holds for the `r = 4` case of 24 and for the branch of 26 where a cubic pair is present. The lower-level
   controls that the brief asked for are the right substitute, and they are what is stated.
3. **24 has seven conclusions but four independent ones.** The 4-jet clause implies the clause over all
   derivatives, which implies nonconstancy; torsion follows from tilt and Riccati; the finite-field clause follows
   from the tilt and torsion clauses by separability. The English lists the same seven, so nothing is lost, and a
   proof can be ordered accordingly.
4. **Witnesses.** All three are stated, none is proved. Of their five existence claims I verified two exactly
   (24; 26 first). The other three rest on accepted certificates at algebraic numbers (X164 controls, X158 S); I
   checked the parts that do not need the roots ([Witnesses](#witnesses)).

## Verdicts

### Statements

| Statement | Verdict | Basis |
|---|---|---|
| `QS.ActiveClockField` | **FAITHFUL** | Companion 24, [2831fc81] (first sentence), X152 D parts 1–2, rate lemma, X152 REVIEW D, X162 fields §1. For all real data regular and compatible on an open `J`, every `s ∈ J` and every `r ∈ {2, 3, 4}`: if the Riccati residual and the rows `Q_m`, `C_{mi}` (`2 ≤ m ≤ r+1`, `2 ≤ i < m`) are flat at `s` and some slot pair of degree ≤ `r` is nonzero at `s`, then some `D^a k(s) ≠ 0` with `a > 0`; `u` is algebraic over `ℂ(D^a k : a ≥ 0)`, over `ℂ(k, …, D⁴k)`, and over `ℂ(k, …, D³k)` when neither (1,1) nor (2,2) is nonzero at `s`; `σ` and `τ` are algebraic over `ℂ(u, D^a k : a ≥ 0)`; and if `k` is algebraic over `ℂ(u)`, then `ℂ(u)(k, σ, τ)` is finite over `ℂ(u)` and contains every derivative series of `k, σ, τ, x, p_d, Y` and of both phases of every slot pair of degree ≤ `r`. |
| `QS.ActiveClockField_witness` | **FAITHFUL** | The English witness, on ℝ: analytic data, `P4`, `pp = pp2 = pp4 = 0`, `n < 0`, `n² = 8`, `g·n = −1/2`, `Dk(0) = 0`, `D²k(0) ≠ 0`, `k` algebraic over the clock at 0, `a₂₂(0) = 0`, and for all `l`: `G_c = 0` and `a₂₂² + b₂₂² = 1/54`. Verified exactly ([The check](#the-check)). |
| `QS.ClockCurveExclusion` | **FAITHFUL** | Companion 25, [aaa773f7], X152 R, REVIEW R. Same data; if Riccati and the ten rows are flat at `s` and some slot pair of degree ≤ 4 is nonzero at `s`, the Taylor series of `k` at `s` is transcendental over `ℂ(u)`. With `u` transcendental over ℂ (`g > 0`) this is R's "`k` and `u` are algebraically independent". |
| `QS.ClockCurveExclusion_witness` | **FAITHFUL** | The English witness, on ℝ: analytic moving data, `P5`, `n > 0`, `g·n = 1/2`, `pp = 0`, `pp2 ≠ 0`, and at every `s`: `k` algebraic over the clock, (2,2) nonzero, both quartic pairs of squared length one. |
| `QS.CubicFirstExclusion` | **FAITHFUL** | Companion 26, [dca0c785] (rational-plateau evidence), X152 V §5, X152 REVIEW smooth corollary, X162 REVIEW item 7. For smooth data regular and compatible on a nonempty open interval `J`: no pair of degree ≤ 2 on `J` and `P6` on `J` give no pair of degree 3 on `J`. |
| `QS.CubicFirstExclusion_witness` | **FAITHFUL** | The three English witnesses, on ℝ: (a) `k = τ = n = 1`, `σ = 0`, no pair through degree four, `P6`, `j₂ j₄ ≠ 0`; (b) analytic moving data, no pair of degree ≤ 2, `P5`, `n > 0`, `g·n = 1`, `pp > 0`, (3,1) nonzero everywhere, (3,3) absent, residual `C₄₃` without the cubic pairs equal to `a₃₁/5` and not constant; (c) moving data, no pair of degree ≤ 2, `P4`, `g·n = 1`, all four pairs of degrees 3 and 4 of squared length one. |

### Definition file

| Definition in `QS/Defs/PressureClock.lean` | Verdict | Remarks |
|---|---|---|
| `TransportPairs.ActiveAt`, `PressureData.ActiveThroughAt` | **FAITHFUL** | `a² + b² > 0` at `s`; some slot `(j, m)` with `j ≤ r`. For `r ≤ 4` and compatible data this forces `j₂ = j₄ = 0`, `g·n = p/h` in lowest terms and `h ∣ m` (checked in Lean by `QS/Tests/ClockInterfaces.lean`). |
| `Pressure.TaylorRowsThrough` | **FAITHFUL** | The table of the English: Riccati and 3, 6, 10 rows for `r = 2, 3, 4`. The pivot column `i = 1` is omitted because it vanishes by construction. `r` is unbounded in the definition; every use has `2 ≤ r ≤ 4`. `P_{r+2}` on an open `J` implies it at each `s ∈ J` (proved in the same test file). |
| `Pressure.derivativeSeries` | **FAITHFUL** | Taylor series of `D^a f`; equal to the `a`-th formal derivative of the Taylor series of `f` without any regularity assumption. |
| `PressureData.clockAt`, `clockField` | **FAITHFUL** | `u = e^{is/g}·exp(iz/g)`, the Taylor series at `s` of `e^{il/g}`, differentiated in real arclength. `ℂ(u)` does not depend on `s`. |
| `curvatureJetField`, `curvatureField`, `curvatureClockField` | **FAITHFUL** | `ℂ(k, …, D^b k)` with `b + 1` generators, `F_k`, `F_k(u)`. Fields over ℂ generated by real Taylor series, as the field-library plan prescribes. |
| `FiniteClockStateAt` | **FAITHFUL** | `E = ℂ(u)(k, σ, τ)` finite over `ℂ(u)`, containing the listed derivative series. |

The frozen files these import (`TransportPairs`, `PressureProfiles`, `DiskPolynomial`, `PressureSources`,
`PressureShape`, `PressureRows`, `PressureArc`, `PressureGerms`) were reviewed in [X175](../X175/REVIEW.md) and
[X178](../X178/REVIEW.md); their hashes pass. My blind unfolding of them agrees with `statements/PressureRows.md`
line for line, and my transliteration reproduces X87's helix.

## Comparison of the three texts

Every difference I found between the sources, the lane's `result.md` and English, and the Lean.

| # | Difference | Class | Flagged by the lane |
|---|---|---|---|
| 1 | 24, 25: rows flat at one center (Lean, English) against rows holding on the axis (R as displayed; D "the hierarchy holds"). | Ambiguity, resolved by the register and by R's last proof paragraph | Yes |
| 2 | 24: levels P4–P6 only; D holds for every `L ≥ 4`. | Harmless restriction (no rows beyond level six exist in 19) | Yes |
| 3 | 24: active branch only. D part 1 without activity and D part 3 are not stated. | Harmless restriction | Yes |
| 4 | 24: the level-five refinement of [2831fc81] (`u` over `ℂ(k, Dk, D²k)`, dimension ≤ 3) is not stated. | Harmless restriction | Yes |
| 5 | 24: the finite-field clause is not in D. It is the register's synthesis from X162 fields §1 and R's proof. | Harmless addition; a consequence of the other clauses | Yes |
| 6 | 25: only `(k, u)` at level six; R also gives `(k, Dk)` and all `L ≥ 6`. | Harmless restriction, as the register allows | Yes |
| 7 | 26: conclusion is the cubic pairs only; [dca0c785] goes on to constant data and no quartic pair. | Harmless restriction; the rest is 23 | Yes |
| 8 | 26: scope is 19's selection rule (rational plateau, zero shear); the X158 evidence of [dca0c785] allows oscillators without a rational period. | Ambiguity, resolved by the register's sources | Yes |
| 9 | `RegularOn` asks the oscillator law in all six slots even when `r < 4`. | Harmless: unused slots can be set to zero without changing any row or conclusion | Yes |
| 10 | Redundant conclusions in 24 (fact 3 above); the pair clause of `FiniteClockStateAt` is automatic for compatible data. | Harmless; the English has the same clauses | Partly |
| 11 | 26: `J.Nonempty` and `IsPreconnected J` are not needed, since the statement for an open set follows from its intervals. | Harmless; the English also says nonempty connected | No |
| 12 | Witness of 26 (b): both clauses about the residual follow from `P5`, absence of (3,3) and the increment `(3a₃₃ − a₃₁)/5`. | Harmless; they document the sign of the residual | Partly |
| 13 | Witness of 24: `pp4 = 0` constrains nothing, since `pp4` enters no row through level six. | Harmless | Partly |
| 14 | Witness of 25 is at P5, and witness (a) of 26 is on the branch where the conclusion is immediate. | Harmless; inherent to an exclusion (fact 2 above) | Yes |

No difference is an error. Between `result.md`, the English and the Lean I found no disagreement: the row counts
3, 6, 10, the cutoff `r = L − 2`, the clock, the sign `D(a + ib) = imn(a + ib)`, the residual `(a₃₁ − 3a₃₃)/5`
and every witness constant agree.

Points my blind reading left open, now settled:

- `b 0 3 = 0` inside `CompatibleOn` is the cubic phase gauge of companions 18–19, not a restriction.
- The jet orders are those of the rate lemma: transcendence degree ≤ 5 with an early pair gives `D⁴k`; ≤ 4
  without gives `D³k`.
- The direction in 25 is right: `k` over `ℂ(u)`. 24 gives the opposite direction, `u` over the derivative field.

## Ambiguities for the user

1. **Taylor data or identities (24, 25).** (a) Rows flat at one real center, the Lean; (b) rows holding on an arc,
   R as displayed. (a) is the stronger theorem; D and R's proof support it; 29 needs it at a Taylor center.
   Recommendation: keep (a).
2. **Scope of 26.** (a) 19's selection rule, the Lean; (b) the wider X158 theorem without a rational period.
   Recommendation: keep (a); it is what 29 uses and what the register cites.
3. **Endpoint of 26.** (a) Cubic pairs vanish, the Lean; (b) also constant data and no quartic pair, the graph
   entry. Recommendation: keep (a); 23 supplies the rest (the composition is tested in Lean).
4. **Range of 24.** (a) All three levels with the D bounds, the Lean; (b) level six only, which the register
   permits. Recommendation: keep (a); the lower levels are where the witnesses live.

## Witnesses

| Claim | Stated | Proved in Lean | What it tests | My check |
|---|---|---|---|---|
| 24 | Yes | No (stub) | Hypotheses of 24 at `r = 2` at every center; the zero-norm case `G_c = 0`; the premise of the finite-field clause; that nonconstancy cannot be sharpened to `Dk(s) ≠ 0`. | Exact, including the profile solve and two negative controls. Analyticity, the turn at 0 and algebraicity over the clock are immediate from `K = 2 + √3(u + u⁻¹)/2`. |
| 25 | Yes | No (stub) | That 25 fails with only the rows through level five: the four rows `C₅₂, C₅₃, C₅₄, Q₅` are needed. Also the hypotheses of 24 at `r = 3`. | Not recomputed (roots of a degree-14 polynomial). Rests on X164 controls, ACCEPTED exact with an independent solve. I checked: `g·n = 1/2` permits exactly the pairs used; `K` is affine in `u + u⁻¹`; quartic pairs do not enter `P5`. |
| 26 (a) | Yes | No (stub) | That regularity, compatibility, no early pair and `P6` are jointly satisfiable. | Exact: all ten rows and Riccati vanish; with `j₄ = 0` three level-six rows do not. |
| 26 (b) | Yes | No (stub) | That `P6` cannot be weakened to `P5`; the sign and nonconstancy of the residual. | Not recomputed (root of a degree-28 polynomial). Rests on X158 S, ACCEPTED. I checked the pair is `i b_C √(A²−1) e^{inl}`, of index one, with the right oscillator sign. |
| 26 (c) | Yes | No (stub) | That `P4` sees no pair of degree 3 or 4. | Follows from (b) and the fact that a pair of degree `j` first enters row `m = j + 1`. |

No witness claims a spatially closed axis, and none needs one.

## The check

`SW_CORES=0-1 SW_MEM_GB=4 swarm/sw lean-pressure X179 check.sh` at `443a23f`: **PASS**, exit 0
([transcript](review/check_443a23f.txt)).

- Register and hashes: 125 rows, 97 frozen, 342 project files.
- Forbidden constructs: 0 hits.
- Build: exit 0. 50 declarations use `sorry`, among them the six X179 stubs
  `QS/Proofs/{ActiveClockField,ClockCurveExclusion,CubicFirstExclusion}{,_witness}.lean:5`. None is in
  `QS/Defs/`, `QS/Statements/` or `QS/Tests/`.
- Axioms: 5260 declarations checked, only the permitted ones.
- Status: the six X179 rows are `draft`, each `sorry` on itself only.

These numbers equal the lane's.

Other mechanical points:

- The blind packet regenerated at this commit is identical to the one I read (`diff -r`, 15 files).
- `python3 lean-pressure/interfaces.py --files`: 31 paper statements, 0 import problems.
- `QS/Tests/ClockInterfaces.lean` builds without `sorry`. It proves `P4`, `P5`, `P6` on an open set give
  `TaylorRowsThrough` at `r = 2, 3, 4`, and type-checks the uses 24 → 25, 19 → 25 and 26 → 23.
- No data file belongs to this lane, so there is no generator to rerun.
- My exact check: an independent sympy transliteration of `DiskPolynomial`, `PressureSources`, `PressureShape` and
  `PressureRows`, run inline through `swarm/sw run X179 -c`. [Transcript](review/witness_check.txt), ending
  `RESULT PASS`, exit 0. **The script itself is not saved**: both attempts to save it with the file tool were
  denied in this session, and I did not write it another way. Only the transcript is kept, so the check is
  reproducible from the description here and not from a committed program. It is internally checked evidence,
  not a certificate.
  - Helix: coefficient ring ℚ, `D = 0`, products truncated at total degree 7.
  - Conic: coefficient ring `ℚ(√2)[unknowns][k, 1/k, s]` modulo `s² = −1 + 4/k² − 1/k⁴`, with `Dk = nks` and
    `Ds = n/k⁴ − n(1 + s²)` (the relation is preserved by `D`); products truncated at total degree 5; the 17
    coefficient equations of `Q₂`, `C₃₂`, `Q₃` solved for `b 2 0, b 1 1, b 0 2, b 3 0, b 2 1, b 1 2, I₄`.
  - Both truncations keep one degree more than any derivative has to see.

## For the proof lanes

Data that satisfy the witness of 24 (unique for the listed unknowns once the rest is fixed):

- `n = −2√2`, `g = √2/8`, `I₂ = n/6`, `j₂ = j₄ = 0`, `pp = pp2 = pp4 = 0`, `I₆ = 0`;
- `k² = 2 + √3 cos(2nl)`, `σ = Dk/(nk)`, `τ = I₂ − n/k²`;
- `(a₂₂, b₂₂) = (n/36)(k²σ, k² − 2)`, every other pair zero;
- `b 2 0 = 19/36`, `b 1 1 = 0`, `b 0 2 = 1/36`, `b 3 0 = 11/27`, `b 2 1 = 0`, `b 1 2 = 13/54`, `b 0 3 = 0`,
  `I₄ = √2/36`; strength coefficients of degree 4 and 5 are free (zero works).

X87's helix values pass in the Lean indexing `b i j` = coefficient of `u^i v^j`: `b 2 0 = −3/2`, `b 3 0 = −13/3`,
`b 4 0 = −2311/72`, `b 2 2 = 829/6`, `b 5 0 = −28607/120`, `b 3 2 = 45181/24`, `I₂ = 2`, `pp = 1`, `j₂ = 1/4`,
`j₄ = −4235/32`, the rest zero, with `k = τ = n = 1`, `σ = 0` and any `g > 0`.

For 24, prove the 4-jet and 3-jet clauses and the tilt clause; the other four conclusions follow as in fact 3.
Those implications are my hand arguments ([back-translation §6](review/back_translation.md)), not checked in Lean.
