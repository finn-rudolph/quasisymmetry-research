# M170: careful statement review

Referee: Claude (Opus 5.5), 9 Dec 2026, 13:09-13:18 EST (`date`). Rules: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`.
Lane commit reviewed: `7354fd0` (branch `M170`, worktree `~/Code/mhd_wt/M170`, tree clean apart from this review).

Files written: `swarm/M170/review/back_translation.md` (step 1, blind, 13:11), `review/blind/` (the packet),
`review/check_run.txt` (my run of `lean/check.sh`), `review/fit_run.txt` and `review/fit_recheck.lean`,
`review/fit_recheck_run.txt` (the fit test, rerun and its type checked).

## Verdicts

| Statement | Kind | Verdict |
|---|---|---|
| `QS/Defs/TStarPrimes.lean` (`IsDStable`, `Moving`, `ConstMod`, `trdegMod`) | careful | **FAITHFUL** |
| `QS.TCore` | careful | **FAITHFUL** (four-row form, as decided) |
| `QS.TCurve` | careful | **FAITHFUL** (four-row form and guard δ·h_F ≠ 0, as decided) |
| `QS.TConstCurv` | careful | **FAITHFUL** (four-row form, as decided) |
| `QS.TStar4OfParts` | light | **FAITHFUL** (and provable: the fit test proves it) |
| `QS.TParts_witness_stationary` | witness | **FAITHFUL**, proved |
| `QS.TParts_witness_moving` | witness | **FAITHFUL AFTER EDITS** (docstring only; the `Prop` is right), proved |

**Edit (the only one required).** `lean/QS/Statements/TParts_witness_moving.lean`, docstring, replace

    moving, has transcendence degree at least 2, and `t` is not constant modulo it. So every
    hypothesis of `TCore` and `TCurve` but the rows can be met, with their conclusions false. -/

with

    moving, has transcendence degree at least 2, and `t` is not constant modulo it. So every
    hypothesis of `TCore` but the rows can be met with its conclusion false, and the conclusions of
    `TCurve` and `TConstCurv` are not automatic for a moving `D`-stable prime. -/

Reason: the witness has transcendence degree ≥ 2 (in fact 7), so `TCurve`'s hypothesis `trdegMod I = 1` is not met;
"every hypothesis of `TCurve` but the rows" is false. `TCurve.md` and `result.md` §4 already say it correctly. Not
flagged by the lane. It changes no statement.

**Optional (no verdict depends on it).** `result.md` §2 lists readings 3 and 4 under "Changes what the theorem says".
Neither does: reading 3 is the source's own form ((P5) has no dimension condition), and reading 4 is logically
equivalent to the source (see the table). They could move to "Do not change it". `result.md` is not a frozen file;
this is cosmetic.

## Step 1 (blind) in short

`ChartRing` = `ℂ[t^±1,c^±1,d^±1,a,u,v,η]`, the coordinate ring of `U = {tcd ≠ 0}`; primes = irreducible closed
`S ⊆ U`. For a prime `I = I(S)`: `IsDStable` = S is D-invariant; `Moving` = the field is not identically zero on S
(the induced derivation of ℂ(S) is nonzero; the seven coordinates suffice since `D(1/x) = −Dx/x²`); `ConstMod I t`
= t is constant on S (Nullstellensatz); `trdegMod I` = dim S. `J k ≤ I` with D-stability = the four rows vanish on S.
The three parts read: (TCore) a moving invariant irreducible `S ⊆ V(J)` has dim ≤ 1; (TCurve) a moving invariant
irreducible curve in `V(J)` has t constant; (TConstCurv, δ ≠ 0 only) an invariant irreducible `S ⊆ V(J)` with t
constant is stationary. Details, junk analysis and the satisfiability discussion: `review/back_translation.md`.

## Step 2: Lean, English text, source

Sources read: `statements/N_proof_nodes.md` §§4-5; graph facts a282cf5c, c398917b, 90f798f4
(`swarm/sw facts show`); M156 `composition.tex` (C4), (C5) and Step 2; M163 `result.md` Theorem A (graded ACCEPTED in
M163 REVIEW, item 1), Theorems F, G.

| # | Difference | Class | Flagged by lane |
|---|---|---|---|
| 1 | Four rows `J₄ ≤ I` for the source's eight rows on S. `J₄ ⊆ J₈`, so each Lean part applies to more primes: formally stronger than its source; equal to it by M163 Theorem A.2 (ACCEPTED, exact). | harmless (decided) | yes (reading 1; all three English texts give Theorem A as the reason) |
| 2 | `TCurve` at δ·h_F ≠ 0; (P4) at δ ≠ 0. | harmless (decided; weaker) | yes (`TCurve.md`, reading 2). With #1: neither stronger nor weaker than (P4) formally, weaker given Theorem A. |
| 3 | `TConstCurv` in every dimension. | none: §5's (P5) has no dimension condition; a282cf5c uses 90f798f4 for S of any dimension | yes (reading 3; listed as a change, it is not) |
| 4 | `TConstCurv` without the standing hypothesis "D ≠ 0 on S". Source: `Moving → ConstMod → ¬Moving`; Lean: `ConstMod → ¬Moving`. These are logically equivalent (if `¬Moving`, the Lean conclusion holds outright). | harmless (equivalent) | yes (reading 4; listed as a change, it is not) |
| 5 | Primes for subvarieties, `trdeg` for dim, `ConstMod` for "t constant on S", `Moving` for "D ≠ 0 on S" (§5: "the induced derivation of ℂ(S) is not zero"). | harmless (equivalent for D-stable primes, Nullstellensatz; M156 (C4) uses the same ideal form) | yes (readings 5-9) |
| 6 | Quantifiers: §5, a282cf5c, M156 (C4): "fix complex constants with δh_F ≠ 0 [δ ≠ 0], then every irreducible D-invariant S ⊂ Z …". Lean: `∀ k, guard → ∀ I, …`. All invariant S, not only components, in source and Lean alike. | identical | n/a |
| 7 | Complex constants and points (§4: "Section 5 is complex algebra at fixed complex constants"). | identical | n/a |
| 8 | Guards: TCore δh_F ≠ 0 (a282cf5c: w₀h_F ≠ 0, δ = w₀/(2i)); TConstCurv δ ≠ 0 ((P5), 90f798f4). | identical | n/a |
| 9 | Witness docstring (`TParts_witness_moving`), see the edit above. | error in a comment | no |

English texts (`TCore.md`, `TCurve.md`, `TConstCurv.md`) state exactly the Lean statements; their "Objects" section
defines the four notions as the Lean does, and their witness sections describe the Lean witnesses correctly. Docstrings
of the statements agree (except #9).

## The points the prompt asked about

- **`Algebra.trdeg` of `FractionRing (ChartRing ⧸ I)`.** A `Cardinal.{0}`: the supremum of the cardinalities of
  ℂ-algebraically independent subsets (Mathlib `RingTheory/AlgebraicIndependent/Basic.lean:44`). For prime I it is the
  transcendence degree of the function field, = dim S ∈ {0,…,7}; `< 2`, `= 1`, `= 0`, `2 ≤` are comparisons with
  `Nat` numerals cast to `Cardinal`, no truncation. Junk: `I = ⊤` gives the zero ring, no independent set, value 0
  (`trdeg_eq_zero_of_not_injective`); a proper non-prime I gives the total ring of fractions. **Every statement and
  both witnesses assume `I.IsPrime`** (which excludes ⊤); `TStar4OfParts` quantifies over no ideal. The ℂ-algebra
  structure on the fraction ring is the tower one (the lane's `trdegMod_eq_trdeg_quotient` uses the scalar tower and
  compiles). No junk enters.
- **`Moving`, `ConstMod`.** Faithful, see #5. `Moving` is used only together with `IsDStable` (TCore, TCurve, the
  moving witness) or as the conclusion of TConstCurv, whose hypotheses include `IsDStable`; there it is exactly §5's
  "the induced derivation of ℂ(S) is (not) zero". `ConstMod I t` for prime I = "t ∈ ℂ in ℂ(S)" = "t algebraic over ℂ
  in ℂ(S)" (ℂ algebraically closed); with `t` a unit, the constant is nonzero automatically.
- **Together.** `TCore ∧ TCurve ∧ TConstCurv` = (T) ∧ (P4)|_{h_F≠0} ∧ (P5), with Theorem A for the rows; (T) is
  a282cf5c's statement (in §5 spread over (P1)-(P3) and (P5), as `TCore.md` says). Order of quantifiers as in §5 and
  the facts (#6).
- **Reading 4.** Equivalent to the source (#4); no ambiguity.
- **Witnesses.** If (T\*₄) is true, `J k ≤ I ∧ Moving k I` is never satisfiable at δh_F ≠ 0 (`TStar4` ⟺ no prime over
  `J k` is moving, as `√J` is the intersection of those primes). So no witness can meet all hypotheses of `TCore` or
  `TCurve`; this is the content of the theorems, not a defect. The two witnesses test what can be tested:
  `stationary` meets all hypotheses of `TConstCurv` at once, inside δh_F ≠ 0 (so `J k ≠ ⊤` there), with `trdegMod = 0`
  and `ConstMod` true; `moving` meets prime + D-stable + Moving with `trdegMod ≥ 2` and `ConstMod` false (I = 0). So
  every definition takes both truth values, `trdegMod` is not degenerate, and the conclusions of the parts are not
  automatic without the rows. Not tested (and not available from any source): `trdegMod I = 1` for a D-stable prime
  (an algebraic orbit or a stationary curve), a positive-dimensional D-stable prime over `J`. The stationary proof
  uses `decide +kernel` (allowed); both depend on the three standard axioms only (my `#print axioms` in
  `review/fit_recheck_run.txt`).
- **The fit test.** `swarm/M170/fit/TStar4OfParts.lean` compiles against the statements as committed
  (`review/fit_run.txt`, 13:13): `QS.Fit.ofParts` depends on `propext, Classical.choice, Quot.sound` only. In a copy
  (`review/fit_recheck.lean`) I checked `QS.Fit.ofParts : QS.TStar4OfParts` and
  `QS.TStar4OfParts = (QS.TCore → QS.TCurve → QS.TConstCurv → QS.TStar4)` by `rfl`. The proof is the one I wrote down
  blind (minimal primes of the D-stable J are D-stable, char 0, no Noetherianity; then trdeg 0/1/≥2). **It changes no
  verdict**: faithfulness is about the sources; it shows that the parts are strong enough for their use (the guards
  compose, `TConstCurv` is needed only at trdeg ≤ 1) and that the light `TStar4OfParts` is true, not an extra
  assumption. Moving it to `QS/Proofs/TStar4OfParts.lean` (as `public theorem TStar4OfParts.proof`) is K1's or the
  orchestrator's call.

## The brief's claim "curves and surfaces of stationary points exist"

No source found; the sources say the opposite of a claim:
- a282cf5c: "Sets of stationary points (only point orbits) are neither excluded nor needed."
- M142 `result.md` l. 214, 249: "An S with D identically 0 (a family of stationary points) is covered by no review";
  "a family of stationary (Killing) points of dimension ≥ 2 would then fall under (T), and no review excludes one".
  M142 REVIEW Link 6: "if present". X75 REVIEW l. 499, X84 REVIEW_3 l. 774: "would".
- The likely origin: `statements/invariant_curves_surfaces.dictionary.md` l. 20 and M146 `BRIEF_NOTES.md` l. 59,
  "Without D != 0 the statement would also have to exclude curves or surfaces of stationary points" (a statement would
  have to exclude them, not: they exist).
- Evidence against, at generic data: M163 Theorem F (ACCEPTED, M163 REVIEW item 7): the Killing data of level 5 form an
  irreducible 10-dimensional set, and at its generic points p is an isolated point of `Z_∞(κ)`; Theorem G.5 (ACCEPTED, item 11):
  also isolated at the certified resonant data. Special constants are not excluded. So existence is open.
- It changes no statement: "moving" is a hypothesis of every source. The brief's sentence should read "without it
  the statements would also have to exclude curves and surfaces of stationary points, whose existence is open".
  It is not repeated in `rounds/R19/formalization_plan/`.

## Ambiguities for the user

None that changes a statement. One recorded choice, for the later proof lanes:
- `TConstCurv` in every dimension (the source's form, kept) or restricted to `trdegMod I < 2` (all the route needs,
  as the fit test shows). Recommendation: keep the source's form, as the lane did; weaken only if a proof lane (K2-K5)
  finds the general form harder, and then as a new reviewed statement.

## Check

`SW_MEM_GB=5 swarm/sw lean M170 lean/check.sh` on the tree of 7354fd0 (13:13, `review/check_run.txt`): **PASS**.
22 register rows, 15 frozen with matching hashes; 0 forbidden constructs; build exit 0; sorry only in
`QS.N.proof`, `QS.TStar4.proof` (frozen) and `QS.TCore.proof`, `QS.TCurve.proof`, `QS.TConstCurv.proof`,
`QS.TStar4OfParts.proof` (statement lane); 977 declarations with allowed axioms; both witnesses proved. No data
generated by the lane, so no sha256 to compare. Memory: 5 GB was enough for every run.

## For the graph and other lanes

- Nothing changes the graph.
- K1: the fit proof (`swarm/M170/fit/TStar4OfParts.lean`, ~100 lines, standard axioms) closes `TStar4OfParts`.
- The brief's sentence on stationary curves and surfaces is unsupported (above); worth correcting where briefs are
  drafted, so that no proof lane tries to prove or use it.

## Re-check

9 Dec 2026, 13:19-13:20 EST (`date`), commit `01cf900` against `7354fd0` (`git diff 7354fd0 01cf900 -- lean/`).

- `lean/QS/Statements/TParts_witness_moving.lean`: the docstring now has the proposed text verbatim; the `def` is
  unchanged. No other file under `lean/QS/` changed.
- `lean/STATEMENTS.md`: the seven M170 rows changed from `draft M170` to `reviewed 9 Dec, FAITHFUL …`; the other
  columns and every frozen row are unchanged.
- `lean/check.sh` on 01cf900 (my run, `review/check_recheck_run.txt`): PASS. Hashes of the 15 frozen files match, 0
  forbidden constructs, build exit 0, the same 6 `sorry` declarations, 977 declarations with allowed axioms, both
  witnesses proved. The fit test `swarm/M170/fit/TStar4OfParts.lean` still compiles with the three standard axioms.

**Verdict after edits: all seven FAITHFUL** (`TStarPrimes`, `TCore`, `TCurve`, `TConstCurv`, `TStar4OfParts`, both
witnesses). Nothing else changes.
