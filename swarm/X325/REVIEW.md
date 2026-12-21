# X325 · Careful statement review

Independent referee, rule [STATEMENT_REFEREE_CAREFUL](../../rules/lean/STATEMENT_REFEREE_CAREFUL.md), on the lane's
commit `10d83f52f3790bb0701a41c99be30f0c3e087c27`, 2026-12-21 06:55 EST. All Lean paths are under
[lean-pressure](../../lean-pressure/). I edited no Lean file and committed nothing. The blind reconstruction
[review/back_translation.md](review/back_translation.md) was written before I read any source and is unchanged.

## Result

**All nine statements and the definitions D1–D4 with the generated values are FAITHFUL. No edit is required.**
They say what their stated sources say: [the brief](BRIEF.md), the table in
[the ending plan §3](../../rounds/R25/X313_ending/plan.md), X324's NL1a at `d427098` and M329's NL2a at `671b3da`.

Three points need a decision, because NL1a and NL2a departed from X313's wording or from the brief's list. The lane
flagged all three. They are listed under [Decisions for the user](#decisions-for-the-user).

The full `check.sh` did **not finish** here: its build was killed. Hashes and the forbidden-construct scan passed.
The lane's own ten modules build from the cache, with standard axioms. See [The check](#the-check).

## Verdicts

| # | Lean | Verdict | Compared with |
|---|---|---|---|
| D1 | `PressureData.HasConicTypeOn` | FAITHFUL | X313 "A conic of type a" |
| D2 | `PressureData.HasLowerWaveOn` | FAITHFUL | X313 wave table |
| D3 | `Pressure.ConicExpansion`, `FifthSlots`, `.H`, `.L`, `.B` | FAITHFUL | X313 "Test predicate Π", NL1a §1 |
| D4 | `Pressure.Pi` | FAITHFUL | X313 Π, plan §2 NL1a item 2, NL1a §2 |
| values | `Pressure.FifthValues.H`, `.L`, `.B` (generated) | FAITHFUL | X313 evaluation, NL1a §3; regenerated, same sha256 |
| 26C | `ThirdSpeedExclusion` | FAITHFUL | plan table, X158 C first case, X313 26C and its review |
| 19π | `ConicFifthSlots` | FAITHFUL | plan §2 NL1a item 3, NL1a §§1–3 |
| 23F | `FullSpeedTest` | FAITHFUL | plan table, NL1a §4, the brief's decision on `CompatibleOn` |
| 23H | `HalfSpeedTest` | FAITHFUL | same |
| 29′ | `PressureP5Rigidity` | FAITHFUL | NL1a §4 (identical text), X313 29′; frozen 29 with `P6` replaced |
| 25E | `EarlyPairConic` | FAITHFUL to NL2a §2. Weaker than X313's 25E: decision 1 | NL2a §2 (identical text) |
| 25F | `ConicCubicFrequency` | FAITHFUL to NL2a §5. Not in the brief's list: decision 1 | NL2a §5 (identical text) |
| 25C | `CubicPairConic` | FAITHFUL | NL2a §3 (identical text), X313 25C's subarc form, frozen 20's output |
| 26′ | `CubicFirstConic` | FAITHFUL | NL2a §4 (identical text), X313 26′ |

The proved link `PressureData.hasConicOn_iff` (`QS/Lib/ConicType.lean`) is correct and has no `sorry`: the frozen
`HasConicOn` is `HasConicTypeOn` restricted to a ∈ {1, 2}.

## What was compared, and how

For each statement I compared four texts: my blind reading, the Lean with its docstring, the English page
`statements/X.md`, and the sources. The blind reading matched the English page in every statement. In particular:

- **Conic and wave (D1, D2).** K = A + √(A²−1) cos(2ω(l−l₀)), σ = Dk/(kω), τ = I₂ + (1−a)Aω − ω/K, n = aω, A > 1,
  ω ≠ 0, a ∈ {1, 2, 4/3}. The wave is (U+iV)Z at (2,2) for a = 1, at (3,1) for a = 2, and (U+iV)Z² at (3,3) for
  a = 4/3, with Z = K − A − ib and b = kDk/ω. Lean writes Z = ξ + iη with η = −b: the same number. All other pairs
  through degree three vanish, the zero wave is allowed, quartics are left to `RegularOn`. This is X313's table.
- **Slots (D3).** X313 writes the tests in slots of k and w = Dk; Lean uses K¹⁰F = p(K) + η q(K). The dictionary is
  [k^j w^e] = [K^((j−e)/2) b^e]/ω^e. It gives H = p_{Q₅}[8], and for L the indices 10, 10, 11, q[10], 12 with the
  **plus** sign 4Aω on q_{C₅₃}[10] (because η = −b), and B = p_{C₅₂}[12] − (5A²+1) p_{C₅₂}[14]. I checked each index
  and sign by hand, and independently by computation (below).
- **Π (D4).** X313 tests every nonempty open subinterval. Lean tests every S ⊆ J that is nonempty, preconnected and
  `RegularOn` (which contains `IsOpen S`). Under `RegularOn J`, which 29′ assumes, the two are the same. Openness
  matters: on a single point a representation is far from unique, and Π would be too strong.
- **29′** is the frozen 29 with `Pressure.P6 d J` replaced by `(Pressure.P5 d J ∧ Pressure.Pi d J)`, as the plan
  says, character for character.
- **25C's hypotheses** are exactly the output of the frozen 20 (`ParticularAlgebraicity`) on its subarc: Dk ≠ 0, the
  G_c dichotomy, `AnalyticOn`, `LowerAlgebraicAt` at every point. So 20 feeds 25C without a bridge.

### Every difference, classified

"Flagged" means that the lane's `result.md` or `NOTES.md` names it.

| # | Statement | Difference | Class | Flagged |
|---|---|---|---|---|
| 1 | 25E | X313's 25E also concludes that (3,1) vanishes ("both cubics vanish"), and the plan says "only (2,2) survives through degree three". Lean concludes only: (1,1) and (3,3) inactive at s, and zero Taylor series of p_d and Y. | **ambiguity** (decision 1) | yes, and NL2a "Departure 2" |
| 2 | 25F | A ninth statement that the brief's list does not contain. NL2a §5 proposes it to carry the frequency test that 25E no longer has. | **ambiguity** (decision 1) | yes |
| 3 | 25F | At a = 2 the conclusion is empty. | harmless: both cubic indices pass the period test at type 2 (X313 "the cubic choice"; NL2a: "the statement claims nothing") | yes |
| 4 | 25E | "(2,2) is active" is not in the conclusion. | harmless: it follows from the hypothesis "(1,1) or (2,2) active" and "(1,1) inactive" | yes |
| 5 | 25E | No `J.Nonempty`, no `IsPreconnected J`. | harmless: the statement is at one point s ∈ J, and J is open by `RegularOn` | no (it is the frozen 25's form) |
| 6 | 25C | X313's main form is at one Taylor centre; Lean is on 20's subarc. | harmless: X313 names this weaker interface as sufficient for 26′, and the plan asks for it | yes, and NL2a "Departure 1" |
| 7 | 25C | The 4/3 alternative stays in the conclusion, although 26C excludes it later and 26′ contradicts it. | harmless: this is X158 L's dichotomy; 26C is the separate step | yes |
| 8 | 25C | The hypothesis allows G_c ≡ 0, where the conclusion cannot hold (a conic of type 2 or 4/3 has G_c = (1−a)²ω²(A²−1) > 0). | harmless: there the statement says that the case does not occur. It is 20's output unchanged. | partly ("takes 20's full analytic output") |
| 9 | 26C | X313 states 26C inside its common data (B₀₃ = 0, selection rule, g > 0). Lean assumes only regular data, the 4/3 conic, its wave with U²+V² > 0, and j₂ = 0. So Lean is **stronger**. | harmless for faithfulness: the plan's table words it so, and X158 C keeps c₀₃ free. It matters to the proof lane: see [Other lanes](#graph-and-other-lanes) | yes |
| 10 | 26C | "U²+V² > 0" (my blind note asked whether it is needed). | harmless: it is the source's "index three active" | — |
| 11 | 23F, 23H | X313 words the hypothesis as "an active lower wave implies j₂ = 0". Lean assumes all of `CompatibleOn`. So Lean is narrower. | harmless: the user's decision in the brief | yes |
| 12 | 23F, 23H, Π | "For every representation t" is empty if no representation exists. | harmless, with a consequence for the assembly: 19π supplies existence under exactly the same hypotheses. The plan chose this form. | yes |
| 13 | 19π | Lean assumes P5 and the full `CompatibleOn`. At my sample points the identity holds without P5 and without the selection rule, and fails when B₀₃ ≠ 0 (below). | harmless: the plan says "under P5 and `CompatibleOn`". A weaker Lean statement, sufficient for every planned use. | yes |
| 14 | 19π | X313's 19π has a second half, "necessity" (a physical disk, or all ten rows, makes the numbers vanish). Lean's 19π does not contain it. | harmless: with Π quantified over all representations, P6 ⇒ Π follows from uniqueness, and the plan lists it as a lemma of the assembly. Physical necessity stays with 19. | yes |
| 15 | values | The plan says "generated into `QS/Data`". The file is `QS/Defs/ConicFifthValues.lean`, as NL1a §3 proposes. | **ambiguity** (decision 2) | yes |
| 16 | values | `point` has a coordinate A⁻¹ that no term uses; ω⁻¹ occurs only in L. | harmless | yes |
| 17 | D4 | `RegularOn S` inside Π instead of "open". | harmless (see above) | yes |
| 18 | 26′ | X313 and the English page also say "k moves". Lean does not conclude `MovesOn J`. | harmless: it follows from the subarc with Dk ≠ 0 | yes |
| 19 | 29′ page | The page says "nonempty connected open subinterval", Lean says nonempty, preconnected, `RegularOn S`. | harmless (same as 17) | yes |

I found no error, and no difference that the lane did not flag except the two trivial ones (5, 10).

## Decisions for the user

1. **25E without (3,1), plus the extra statement 25F.** Reading A (NL2a, the lane): 25E returns only (1,1) and (3,3)
   inactive and p_d = Y = 0 as series; 25F removes (3,1) once the type 1 conic is known on an interval. Reading B
   (X313, the plan): 25E itself also returns (3,1) inactive, and there is no 25F. **I recommend A.** The frequency
   test is an argument on an interval, and 25F states it once for 25C and for E. If you choose B, the exact edit is
   to add `¬d.modes.ActiveAt s 3 1 ∧` after `¬d.modes.ActiveAt s 1 1 ∧` in `EarlyPairConic`, and to drop 25F or
   keep it as a lemma.
2. **Where the generated polynomials live.** Reading A (NL1a, the lane): `QS/Defs/ConicFifthValues.lean`, so that
   the statement imports only Defs. Reading B (the plan, and the README's "generated tables in `QS/Data/`"):
   `QS/Data/`. **I recommend A**, because the three lists are part of what 19π says and not a checked certificate;
   the register row already carries the generator command and the sha256. It is the first generated file in Defs.
   Decide before freezing: a later move changes the import of a frozen statement.
3. **P5 in 19π.** Reading A (the plan, NL1a, the lane): keep P5 as a hypothesis. Reading B: drop it, since the
   identity holds without it. **I recommend A**: it is what the plan asks, and it keeps the fallback proof possible.
   B would be a stronger statement that no planned step uses.

## The check

Commands, in the lane's worktree, cores and memory as assigned (the scope's cap was 4096 MB). Logs are in
[review/mech](review/mech/).

| Step | Result |
|---|---|
| `swarm/sw lean-pressure X325 check.sh` | **UNFINISHED, exit 3.** Step 1 (register and hashes): passed, 419 rows, 193 frozen, 4794 files. Step 2 (forbidden constructs): 0 hits. Step 3 (build of everything): `lake build` was killed (exit −9) four to seven minutes in, after 14 modules, long before the 900 s limit. This fits the 4 GB cap; I did not identify the module. Step 4 (axioms) did not run. Log: `check_full.txt`. |
| Why | 1,073 of the QS modules have no compiled files in this worktree, many of them cluster-sized, and the brief forbids a local clean build. The integrated check has to run where the cache is. |
| Build of the lane's ten modules (`QS.Lib.ConicType` and the nine `QS.Proofs.X`) | passed, 6029 jobs, nine `declaration uses sorry` warnings, one per placeholder. Log: `build_targets.txt`. |
| `#print axioms` (scratch file) | The nine statements, D1–D4, `FifthSlots.H/L/B`, `FifthValues.H/L/B` and `hasConicOn_iff`: only `propext`, `Classical.choice`, `Quot.sound`. The nine `X.proof`: these and `sorryAx`. Log: `axioms.txt`. |
| Register | Every new file in `QS/Defs` and `QS/Statements` has a row `draft X325`; the generated file's row has the command and the sha256. |
| Generator | I replayed `gen/conic_fifth.py` in memory, without writing the Lean file. The bytes are identical to the committed file: sha256 `6fee86a1dcda86188a545dfac95ad6e9b18a17f9fef98ddabf53b1a7272380d1`, equal to the register. The file differs from X324's draft at `d427098` only in its header comment. Lengths 388, 496, 90 (also by `decide` in Lean), denominators 270, 540, 60, no repeated exponent, no zero coefficient. Log: `replay_generator.txt`. |
| Lane's witness scripts | `third_witness.py` and `frequency_witness.py` rerun: exit 0, output identical to the committed logs. |

### Independent checks of mine

They are not required by the rule. I wrote the rows again in Python, from the Lean definitions in the blind packet
alone, with exact rational arithmetic ([rows_check.py](review/mech/rows_check.py)). It uses none of the code of
X158, X313, X324 or X325. Its unit tests pass: transport of all six pairs, the Riccati row, the pivot rows
C₂₁ … C₅₁, and the increment C₄₃ − C₄₃(without cubics) = (3a₃₃ − a₃₁)/5.

- **19π's identity (exact arithmetic at eight random rational points, four per type; as evidence for the identity
  this is a sample, level CLAIM, not a proof).** On type 1 and type 2 conics, with
  random I₆, j₄, pp4, fifth strengths and quartic amplitudes, with zero and nonzero waves, and without P5:
  H, L and B read from Lean's rows through Lean's slot formulas equal `FifthValues.H`, `.L`, `.B` read from the Lean
  file. The K-ranges are those of NL1a: Q₅, C₅₂, C₅₃ in [−8,4], [−6,4], [−5,4] at type 1 and [−10,4], [−8,4],
  [−7,4] at type 2, so the K¹⁰ representation exists. This confirms the indices and signs of D3, the variable
  order, and that the values do not depend on the erased inputs. Logs: `rows_check.txt`, `rows_check_seeds23.txt`.
- **B₀₃ is needed in 19π (exact, one point per type).** With B₀₃ = 3/7 the identity fails for H, L and B. So
  `CompatibleOn` is not decoration there. Log: `rows_check_43.txt`.
- **The two 4/3 controls (exact, in ℚ(ω) with ω⁴ = 64881/1616).** With the data of the 26C page, Lean's rows give
  Q₂ = C₃₂ = Q₃ = 0, while C₄₂, C₄₃, Q₄ are not zero: the hypotheses of 26C hold with P4, and P5 fails, as 26C
  says it must. With U = 0, V = 4ω³/243 and B₀₄ = −3864195/2611456 they give P4 and C₄₃ = 0 with (3,3) active, and
  C₄₂ ≠ 0; its constant even coefficient equals the lane's logged value exactly. Log: `rows_check_43.txt`.
- **Logic in Lean (scratch).** From 19π and 23F, or 19π and 23H, Π fails on a compatible P5 conic subarc of that
  type. So the universal quantifiers fit together as the plan intends. Log: `axioms.txt` (exit 0).

### Witnesses

All nine pages state witnesses in English, as the brief allows; none is proved in Lean. Each tests the hypotheses
of its statement:

- **26C:** a 4/3 conic with U = V = 1 and j₂ = 0 that satisfies P4 (recomputed by me, above), so only P5 is excluded.
- **19π, 23F, 23H:** for each type, one example with an active wave and both quartics (29's second example; 26's
  second example, X158 S) and one with the zero wave (22's two particular conics), all at P5 with B₀₃ = 0. For
  29's example the page's U = 0, V = n(1 − 2AI₂²)/4 agrees with the frozen formula (a₂₂, b₂₂) ∝ (Kσ, K − A),
  because b = Kσ.
- **29′:** the helix (P6, constant curvature, Π holds with nothing to test) and the moving type 1 example, which has
  P5 and fails Π. So Π cannot be dropped.
- **25E:** 25's example; k² = A + √(A²−1)(u + u⁻¹)/2 lies in the clock field since 2n = 1/g.
- **25F:** type 1 (25's example), type 2 with (3,1) active (26's second example), and 4/3 with (3,3) active and
  C₄₃ = 0 (recomputed by me). They show that the two exemptions in the conclusion are necessary.
- **25C, 26′:** X158 S between turns, where G_c = (A²−1)ω² > 0; and 26's third witness, with both cubics at P4,
  which shows that P5 is needed.

I recomputed only the two 4/3 controls. The examples of the frozen pages 22, 25, 26 and 29 I took as stated
there; X158 S lives at an algebraic A of degree 28.

## Graph and other lanes

- **A new node 25F** (`ConicCubicFrequency`), not in the plan's table. The assembly step E must call it at a = 1 to
  get "(3,1) absent" before 23F, and 25C's proof uses it. Whoever consumes 25E must not expect (3,1) from it.
- **26C is stated with B₀₃ free.** X313's own computation sets B₀₃ = 0, so it does not prove the Lean statement by
  itself. The proof lane has to keep B₀₃ in the pivots, as X158 C does. j₄ and g do not enter P5.
- **Existence comes from 19π.** Π, 23F and 23H quantify over all representations. Every use of 23F or 23H against
  Π needs one call of 19π on the same subarc.
- **`gen/` now writes into `QS/Defs`** (decision 2). The proof lanes of 19π, 23F and 23H must use the variable
  order of `FifthValues.point`, with V before U.
- **The full check cannot finish in a lane's worktree for `lean-pressure`** under 4 GB. The rule's step 3 asks the
  referee to run it. Here it can only confirm hashes and the scan; the build and axiom steps need the integrated
  run.

## Files of this review

Not committed, as a referee does not commit: this file, [review/back_translation.md](review/back_translation.md)
(blind, unchanged), `review/blind/` (the packet), `review/mech/` (my two scripts, the generator replay and all
logs), and the ignored `lean-pressure/scratch/X325Referee.lean`. The logs cited above count as evidence only once
someone commits them. The unfinished full check left 14 freshly built modules in the worktree's
build directory; they are not tracked.
