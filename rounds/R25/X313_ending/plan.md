# Plan: formalizing X313's shorter ending (planner, 21 Dec)

The planner is an Opus agent, not a lane. It built no Lean and submitted no cluster job.

**Sources read.**
- X313: [result](../../../swarm/X313/result.md), [route](../../../swarm/X313/route.md),
  [endings](../../../swarm/X313/endings.md), [evaluation](../../../swarm/X313/evaluation.md),
  [certificates](../../../swarm/X313/certificates.md), [price.txt](../../../swarm/X313/price.txt), the three
  [statement drafts](../../../swarm/X313/statements/) and [REVIEW](../../../swarm/X313/REVIEW.md).
- [X312 REVIEW](../../../swarm/X312/REVIEW.md) lines 39–80.
- M279 on branch `M279`: `swarm/M279/result.md`, `result_1.md` and `REVIEW.md`.
- [M273 cost map](../../../swarm/M273/cost_map.md) and its `modules.tsv`.
- X315's [result](../../../swarm/X315/result.md), [REVIEW](../../../swarm/X315/REVIEW.md) and `build.txt`.
- The Lean files named below, and the R25 [aim](../aim.md), LANES, JOBS and the
  [P1 plan](../rigidity_formalization/plan.md).

**Labels.**
- **Verified** means I read it in a reviewed file or in Lean source.
- **Inferred** means it is my own reading, not checked by a referee or a build.
- **Static** means it was computed by [static.py](static.py) from the import headers and recorded times. Its output
  is in [static.txt](static.txt).

Evidence levels are those of COMMON: proved, exact, CLAIM, numerical, heuristic.

## 0. Answers

**The route.**
- 30 keeps its frozen statement. Its proof calls a new **29′** (P5 and Π give constant data) in place of 29 (P6
  gives constant data).
- 19 stays as it is. P6 ⇒ P5 ∧ Π is a short lemma.
- 29′ splits as X313 says:
  - early pairs: E, which uses 28, 25E and 23F;
  - a first cubic: 24 at r = 3, then 26′ (with 20, 25C and 26C), then 23H;
  - particular through three: 23K, or 22 followed by 23F or 23H.
- Level six is used in 23F and 23H, on the two moving conic types.
- The 101 modules of 23's moving proof and of 25's fifth-level checks leave the closure.

**Q1. Natural language first? Yes, for two parts. Both are lanes that run before the statements they feed.**

1. **NL1: 19π in Lean's own terms.** This is the part that is not ready.
   - X313's [evaluation](../../../swarm/X313/evaluation.md) works in its metric frame `[[C,b],[b,K]]`, with its own
     normalizations.
   - Lean's 19 works in the orthonormal frame `(N_f, L_f, T_f)` with `Q d m = (m−1)·n·C d m 0` and the
     `terminal` and `beforeFree` of `QS/Defs/PressureShape.lean`.
   - Nobody has yet written the frame dictionary, the linearization at degree five in Lean's chart, the adjoint
     weights in Lean's normalization, or the identification of M279's 264 and 348 lower factors `fac i` with
     coefficients of Lean's lower shapes.
   - M279 estimated the Lean proof at 1–2 weeks (heuristic).
   - Split NL1 into **NL1a**, at statement level and short: the slot convention, Π's definition and 19π's
     statement. Then **NL1b**, at proof level: the Lean-ready proof of 19π.
2. **NL2: 25 at P5 as a Lean delta.**
   - X313 lists the changes file by file (route, "Concrete changes"). Its REVIEW accepts them in outline only.
   - Still to write:
     - a map, declaration by declaration, of every level-five use in 25;
     - what 25E and 25C return, with the link to `d, J, s` preserved;
     - the third bounded ratio ρ = 3/4 and the frequency filter, in Lean's terms;
     - a migration design that lets the old and new routes coexist.
   - Split it the same way: **NL2a** for the statements, **NL2b** for the per-declaration map.

These parts are written well enough and need no lane of their own:
- E's ODE glue and 26′'s field exchange (X313 route, "Common compactness argument"; X312 conics 23–31; accepted);
- 26C and the 4/3 conic (X158 C, M279's ThirdChain);
- 23K, which is the existing `FixedK.rigidity`;
- the final arithmetic (M279, ACCEPTED);
- 22, and 24 at r = 3.

**Q2. Statement lanes? Yes, two careful ones.**
- **S1** covers the ending:
  - new Defs: the conic of type a ∈ {1, 2, 4/3}, the allowed lower wave, slots and Π;
  - 26C first, because it needs no NL1;
  - then 19π, 23F, 23H and 29′, once NL1a is done.
- **S2** covers the clock part: 25E, 25C and 26′, once NL2a is done.
- Interfaces that stay unchanged:
  - 30 (frozen) and its witness;
  - 41, 44 and `QS.Rigidity`;
  - 17–22, 24, 27, 28 and 08;
  - the frozen Defs (`P5`, `P6`, `C`, `Q`, `HasConicOn`, `TaylorRowsThrough`).
- E and 23K are lemmas inside the assembly. They need no statements.
- Dropped at the end, with their witnesses and proofs: 23, 25, 26 and 29. These four are used by the definite chain
  and by `QS/Tests` only (verified, by grep).

**Q3. Proof writers, in order** (§4 has the table).
1. **Wave 1, now:** NL1, NL2 and S1. Each is independent of the others.
2. **Wave 2:**
   - **T1**, 26C: the pilot for lower jets on a conic with a wave;
   - **A**, the assembly: 29′, E, P6 ⇒ Π and the switch of 30. It runs locally, takes the statements as
     arguments, and checks early that they fit;
   - **S2**;
   - **D0**: decouple 25's seven heavy checks from `Curve`. It starts after the census reports.
3. **Wave 3:**
   - **P19π**, the proof of 19π. It is the hardest part;
   - **T2**, 23F, and **T3**, 23H. Both take 19π as a hypothesis, so they run alongside P19π;
   - **C1**: `Curve` at P5, plus 25E.
4. **Wave 4:**
   - **C2**: 25C, the frequency filter and 26′;
   - **R**: retire the old route, run the integrated `check.sh`, then the clean full build.
5. At most four lanes run at a time.
6. Cluster work is needed for T1–T3 (lower jets of about 20 GB or more), for C1, C2 and D0 (they need the verified
   cache), and for R.
7. NL1, NL2, S1, S2 and A run locally.

**Q4. Gains** (§6).
- **Static cut.** 101 modules leave the closure of 44 and of `QS.Rigidity`. The removal is exact (internally
  checked) and agrees with X313's price.txt. These modules account for 60,565 s of recorded module time, 28 % of
  the closure (heuristic).
- **Longest import chain of the main theorem:** 8.5 h today, 5.6 h after the cut, and 4.7 h with
  `ClockProfileSteps`'s earlier successful times (heuristic).
- **Peak:** 673 GiB today, about 380 GiB after (`ClockProfileIdentity`; heuristic, from records).
- **Outsider build:** hours, not a day, both today and after the ending. I have no precise estimate, because no
  recent clean full build exists.
  - Today it is about 9–12 h on a node with 768 GB or more.
  - After the ending, the main theorem's closure takes about 5–6 h on a 512 GB node.
  - A full `lake build` still takes about 8–9 h after the ending, because of 20's witness `CubicExampleRows`: at
    least 29,085 s by its record. This is a matter for the census, not for this plan.
- **Cost of the new work:** unmeasured. The largest unknown is the lower jets with waves. Without waves they took
  249 s and 21.5 GB (full speed) and 877 s and 88 GB (half speed). None of the new work lies on the critical path
  unless it exceeds about 5 h.
- **Clarity.** One theorem, 19π, states what level six contributes. The tests are three numbers. 25 stops at P5.
  Four general uses of P6 disappear: 23's moving terminal rows, 25's fifth shape, 25's harmonic filters and 25's
  bounded comparisons.

**What is not ready, and what must be decided first.**
- 19π has no Lean form yet. NL1a must fix its statement before S1 can freeze 23F, 23H and 29′.
- I recommend stating 19π independently of the route: the tested slots equal explicit generated polynomials.
  Then 23F and 23H do not depend on how 19π is proved, and route (a) remains a drop-in fallback for its proof.
- The user's decisions are listed in §8. The first ones needed are 1, 2 and 6.

## 1. What changes, in one diagram

~~~text
today:  19 (P6) ──→ 29 = of_companions(23, 25, 26, 28) ──→ 30 → 41 → 44, QS.Rigidity
                     23: particular through 3 + P6 → constant (moving: FullFifth, HalfY5, ...)
                     25: rows through 4 + active → transcendental (FiveShape, FiveCompare, MatchedLast, Bounded)
                     26: P6 + particular through 2 → particular through 3 (uses 25)

after:  19 (P6) ─[P6 ⇒ P5 ∧ Π]→ 29′ = P5 ∧ Π → constant ──→ 30 → 41 → 44, QS.Rigidity  (30's statement unchanged)
        29′ uses:  E      = 28 + 25E + 23F                (early pair: impossible)
                   cubic  = 24(r=3) | 20 + 25C + 26C → 26′ → 23H   (first cubic: impossible)
                   rest   = 23K (constant k) | 22 → 23F or 23H     (particular through 3)
        23F, 23H use 19π: on a type 1 or 2 conic with its lower wave, the tested fifth slots of 19's rows are
        explicit polynomials. Proof by route (b) (adjoint, M279's evaluators) or, as fallback, route (a).
~~~

## 2. Natural-language lanes

### NL1 · 19π, Lean-ready (Astra persistent; the user's standing rule for hard cores)

**Deliverable NL1a (statement level; the first stop, about one session):**
1. **The slot convention.** Is a fifth row on a conic subarc a finite sum `Σ c_{j,e} K^j b^e` with e ∈ {0, 1}, or
   one in k and Dk? Fix the parity and the relation to 23's existing
   [`Expansion`](../../../lean-pressure/QS/Proofs/QuarticRigidityCoefficients.lean) (`K^10 F = p(K) + η q(K)`,
   η = −b). Fix the uniqueness lemma: the existing `Orbit.independent` (line 35) is verified to exist.
   Recommendation: reuse `Expansion` and `Orbit.independent`, moved to `QS/Lib`. They cost 17 s and 18 s today and
   would otherwise leave with the cut.
2. **Π's definition.** I recommend: for every open U ⊆ J, every conic of type 1 or 2 with its allowed wave, and
   every slot representation of `Q d 5`, `C d 5 2` and `C d 5 3` on U, the numbers H, L and B vanish. With this
   form P6 ⇒ Π follows from uniqueness alone: the rows are zero, so every representation is zero. 23F needs
   representations to exist; 19π supplies them.
3. **19π's statement, independent of the route.** On a type 1 or 2 conic subarc with its wave, under P5 and
   `CompatibleOn`, representations exist whose H, L and B equal explicit polynomials generated into `QS/Data`.
   - Their variables are A, ω, I, the wave and the remaining free lower constants.
   - NL1a decides where to cut between 19π and the P5 pivots, using M279's chain interfaces:
     - `FullPole.regular_tests_excluded` takes F, D, H and L₈₃;
     - `HalfChain.half_B_excluded` takes Q, M, P and B.
   - Recommendation: 19π states the slots in terms of the lower constants. The pivots are left to T2 and T3, so
     that 19π stays a statement about 19 alone.
4. **The hypotheses.** Include `CompatibleOn`: b₀₃ = 0 (M279 REVIEW, Important 1). X312 and X313 set c₀₃ = 0.
   Also say which inputs may be erased, with the reason in Lean: the fifth strength, I₆, j₄ and the quartic pairs.
   19's increments (`HasIncrementsOn`) are the precedent: `QuarticRigidity_of` removes the degree-four addition
   in the same way.

**Deliverable NL1b (proof level; several sessions):**
1. **The frame dictionary.** X313's REVIEW used `(N_f/k, kL_f, T_f)`, a diagonal rescaling of Lean's frame. Write
   it out for every scalar that 19π touches.
2. **The linearization at degree five, in Lean's chart.**
   - The fifth row is linear in the fifth displacement and the free solve.
   - The invariant `6Q₅ = 4nc₀ + (D + 2εb/K)c₁`, `6C₅ᵢ = cᵢ` annihilates the free part.
   - State each step as a lemma about the definitions in `PressureShape.lean` (`terminal`, `beforeFree`, `free`,
     `advance`, `shape`).
3. **The adjoint weights in Lean's normalization,** checked by a program against M279's
   `gen/projected_*.py` and against 19's recursion on random conic data. Slot counts: 42, 79 and 74 universal; 41
   and 44 nonzero for regular L and B.
4. **The identification of each `fac i`** with a slot of a lower shape (degrees ≤ 4) or of a lower source.
5. **A Lean skeleton:** the lemma list with statements, the order of proof, and which steps are ring identities
   and which are kernel checks.

The check is a program, in the scratch tree, that compares the adjoint contraction with a direct evaluation of 19's
recursion on conic data at rational points. It covers both wave branches and type 2. There is no cluster use.

**If NL1b finds that the structural proof is too large,** route (a) proves the same statement. M279 measured it at
442 s and 62 GiB (V = 0 branch, full speed). The wave branch and type 2 are unmeasured. M279 built the bridge as
far as the terminals, and 13 of its 18 pivots are proved. Taking route (a) is the user's decision (§8).

### NL2 · 25 at P5 as a Lean delta (Opus xhigh)

**NL2a (statements):**
- **25E.** At one real Taylor center with P5, an active early pair and k dependent on the clock: only (2,2)
  survives through degree three, and `p_d = Y = 0` as series.
- **25C.** On 20's dependent moving analytic subarc, cubic first: (a, m) = (4/3, 3) or (2, 1), exclusively.
- **26′.** On a smooth J with P5, cubic first: there is a moving type 2 subarc with an active low cubic and no high
  cubic.

For each, say what it returns, as equalities about the input `d, J, s`. This addresses REVIEW item 4: `Curve.reduce`
returns `Nonempty Curve`.

**NL2b (the map):**
1. **Every use of `u.rows` and `rows.2 4`.** M279's census found about two dozen direct users of the `rows` field.
   For each, say whether it reads level five, and what replaces it.
2. **What stays:**
   - `StationaryEnd` 127–158, `Bounded` 55–69 and `FullEnd` 44–64;
   - `CalmFirst` and `CalmBounds` at ratio 3/4;
   - Spin, `Full.exclude`, and the divergent, mixed-pole and zero-place proofs. Their heavy checks read lower rows
     only (X313 route).
3. **What is replaced:**
   - the bounded classification, with a third alternative `BoundedAt v (1/4)`;
   - the Half and Matched filters, replaced by the frequency filter;
   - `NoEarly` is stronger than E, because it includes the absence of the high cubic. Use it only where proved.
4. **The migration design.** The option I recommend: a weaker structure `Curve3` (rows through three), with
   `Curve.toCurve3`, migrated lemma by lemma.
   - Old and new routes then coexist on `swarm`, and each step is a small merge.
   - The other option is an in-place retype on an integration branch.
   - Either way, do **not** edit `ActiveClockFieldRecovery` or `ActiveClockFieldTerminal`. They have 1,027 and
     1,028 users in the closure, including 13, 20, 27 and 28 (static).
   - They need no edit. `recover_late` already takes `2 ≤ r ≤ 4` (verified, `ActiveClockFieldRecovery.lean`
     line 89), and 24's statement already allows r = 3.
5. **The rebuild cost of each touched file** ([static.txt](static.txt) §5).

## 3. Statements

The rules are STATEMENT_LANE and a careful referee. A FAITHFUL verdict freezes a statement without asking. The
names below are proposals.

| # | Proposed Lean name | Content (plain words) | Source | Ready? |
|---|---|---|---|---|
| D1 | `PressureData.HasConicTypeOn` | K, σ, τ of a conic of type a ∈ {1, 2, 4/3}, A > 1, ω ≠ 0, n = aω. Adds 4/3 next to the frozen `HasConicOn` (a ∈ {1, 2}), with a lemma linking the two. | X313 ProjectedPressureRows "A conic of type a" | yes |
| D2 | `PressureData.HasLowerWaveOn` | The allowed lower pair is `(U₀+iV₀)Z` at (2,2) for a = 1, at (3,1) for a = 2, and `(U₀+iV₀)Z²` at (3,3) for a = 4/3. All other pairs through degree three vanish. | same | yes |
| D3 | slots (maybe `Expansion` moved) | The finite representation of a function on a conic subarc, with uniqueness | 23's `Expansion` and `Orbit.independent` | after NL1a |
| D4 | `Pressure.Pi` | §2, NL1a item 2 | X313 "Test predicate Π" | after NL1a |
| 19π | `ConicFifthSlots` | §2, NL1a item 3 | X313 19π, evaluation | after NL1a |
| 23F | `FullSpeedTest` | type 1, wave, P5, `CompatibleOn` ⇒ H ≠ 0 or L ≠ 0 for every representation | X313 DefiniteReduction 23F | after D3 and D4 |
| 23H | `HalfSpeedTest` | type 2, wave, P5, `CompatibleOn` ⇒ B ≠ 0 | same | after D3 and D4 |
| 26C | `ThirdSpeedExclusion` | there is no open type 4/3 arc with P5, j₂ = 0, and a first cubic of index three alone | X313 ClockAndCubicP5 26C | **yes, now** |
| 29′ | `PressureP5Rigidity` | 29 with `Pressure.P6 d J` replaced by `Pressure.P5 d J ∧ Pressure.Pi d J` | X313 29′ | after D4 |
| 25E | `EarlyPairConic` | NL2a | X313 25E | after NL2a |
| 25C | `CubicPairConic` | NL2a | X313 25C | after NL2a |
| 26′ | `CubicFirstConic` | NL2a | X313 26′ | after NL2a |

**Lemmas inside the assembly (no statement lane needed):**
- P6 ⇒ P5 ∧ Π. P6 is P5 together with C₅₂ = C₅₃ = C₅₄ = Q₅ = 0 (verified, `QS/Defs/PressureRows.lean`).
- **E.** At each center, 28 gives dependence, or else a contradiction. Then 25E gives `p_d = Y = 0` at every
  point. Riccati gives the type 1 conic, which can reuse 22's conic lemmas in `QS/Lib/ParticularConicExtend`
  (inferred). With Π, 23F then gives a contradiction.
- **23K:** `FixedK.rigidity` (`QS/Proofs/QuarticRigidityConstant.lean`). It uses P5 only (verified: `lower_P5`).

**Witnesses** (decision 4).
- Write them in English in the statement lanes. Defer the Lean witnesses.
- 29′ reuses 29's two witnesses. P6 data satisfy P5 ∧ Π. The X164 matched P5 conic shows that Π cannot be
  dropped.
- No new witness should need heavy data. The witness `CubicExampleRows` already takes ≥ 29,085 s.

**At the end** retire 23, 25, 26 and 29, with their witnesses, `QS/Tests` interface files, `DEPENDENCIES.md` rows
and `CALCULATIONS.md` sections:
- "23 · Moving curvature";
- "25 · Fifth-order inputs and bounded comparisons";
- "25 · Half and matched harmonic filters".

They are frozen rows, so this needs the user's go (decision 5).

## 4. Lanes, order and dependencies

The labels are mine. The orchestrator assigns M and X numbers.

| Lane | Model | Depends on | Work | Where | New `QS/Data` |
|---|---|---|---|---|---|
| NL1 | Astra persistent | — | §2 NL1a, then NL1b | local Python | — |
| NL2 | Opus xhigh | — | §2 NL2a, then NL2b. May read the census's results. | local, static | — |
| S1 | statement lane + careful referee | NL1a for D3, D4, 19π, 23F, 23H, 29′ | D1, D2 and 26C first, then the rest | local (Statements import Defs only) | — |
| S2 | same | NL2a | 25E, 25C, 26′ | local | — |
| A | Opus xhigh | S1, S2 frozen | `PressureP5Rigidity.of_companions`; E; 23K by import; P6 ⇒ Π; the new `DefiniteCircle.of_companions` taking 29′. 30's statement is untouched. | local; a small cluster check if the local cache lacks 22's Lib. Switching the `.proof` wrappers waits for R. | — |
| T1 | Opus xhigh | S1's D1, D2, 26C | 26C: lower jets on the 4/3 conic with the Z² wave, its pivots, Q₂[−1], Q₃[−1], Q₄[−1], Q₄[0], M279's ThirdChain. It builds the conic-with-wave framework that T2 and T3 reuse. | cluster for checks above 3 GB | 4/3 lower jets and pivots |
| T2 | Opus xhigh | T1's framework, S1's 23F and 19π | 23F: type 1 jets with the (2,2) wave, 15 lower pivots, U = 0, both V branches, the pole step (H = 0 first), L, using M279's FullPole, FullChain and FullCert | cluster | type 1 lower jets with wave |
| T3 | Opus xhigh | same, 23H | 23H: type 2 jets with the (3,1) wave, pivots, M279's HalfChain and HalfCert | cluster | type 2 lower jets with wave |
| P19π | Astra persistent, or Opus xhigh if NL1b keeps it mechanical | NL1b, S1's 19π | proof of 19π (route (b)), with M279's FullEval and HalfEval | local if structural; cluster for checks above 3 GB | weights and factor lists |
| D0 | Opus xhigh (tooling) | census results | make the seven heavy checks independent of `Curve` (below) | one cluster check | — |
| C1 | Opus xhigh | S2, D0 (recommended) | `Curve3` (or the retype) and 25E with the link to the input | cluster | — |
| C2 | Opus xhigh | C1, T1 (for 26C), S2 | 25C (third ratio 3/4, frequency filter, four ordinary checks), 26′ | cluster | 3/4 bounded signature; ordinary checks |
| R | ORCH and Opus xhigh | all | switch 30, retire the old route, integrated `check.sh`, the clean full build | cluster | — |

**Calendar order** (at most four at a time):

| Wave | Lanes | Notes |
|---|---|---|
| 1 | NL1, NL2, S1 | S1 starts with D1, D2 and 26C. It adds D3, D4, 19π, 23F, 23H and 29′ when NL1a lands. |
| 2 | T1, S2, A, D0 | A runs as soon as the statements of S1 and S2 are frozen. D0 waits for the census. |
| 3 | P19π, T2, T3, C1 | T2 and T3 take 19π as an argument. |
| 4 | C2, R | R also measures the clean full build. |

**The critical path is probably the 25 side:** NL2 → S2 → (D0) → C1 → C2. Each step that touches `Curve` needs a
cluster rebuild. The ending side (NL1 → S1 → P19π) is the riskiest, but its consumers do not wait for it.

**D0, concretely.**
- `ClockProfileIdentity`, `ClockOrdinaryPoleDivergentCheck`, `ClockProfileSteps`, `ClockZeroPlaceSlowChecks`,
  `ClockSylvesterTests`, `ClockDivergentCheck` and `ClockZeroPlaceSmallChecks` together take 33,662 s, with peaks
  up to 380 GiB.
- They reach `Curve` only through long chains of Lib modules, for example `…LiftCode → Fourth → Curve` (static, from
  import paths).
- `ClockCurveExclusionLiftCode` defines `Form` and `Packed` data and does not use `u : Curve`, although it imports
  `ClockCurveExclusionFourth` (verified by reading).
- Splitting such files into a part without `Curve` and a part with it would let a `Curve` change rebuild 564
  modules: 15,414 s with a peak of 26 GB. The alternative is 571 modules, 49,076 s and 380 GiB (static,
  heuristic).
- First run measurement M4 (§6). If Lake does not rebuild the heavy checks after an interface change of `Curve`, D0
  is unnecessary.

**What M279 provides** (decision 2). The evaluators, the four certificates, the conversions, the pole step and the
26C chain are independent of the route and ACCEPTED. Locally they take 38 s, 64 s and about 8 s, at 1.9–2.3 GB.
Harvesting them saves T1–T3 and P19π from rebuilding the arithmetic. The route (a) bridge files
(`ProjectedBridge*`) can stay on the branch.

## 5. New calculations in `QS/Data`

Each needs a generator in `gen/`, a replay command, hashes and a `CALCULATIONS.md` entry (standing rule).
`native_decide` is not allowed.

| Data | Start the generator from | Evidence for its size | Lane |
|---|---|---|---|
| Lower jets with the Z² wave on the 4/3 conic, and their P5 slots | X313 `certificates.py` (`third()`), M279 `gen/projected_third_convert.py` | new; unmeasured | T1 |
| Lower jets with the (2,2) wave on the type 1 conic, and 15 pivots | 23's `gen/quartic_conic.py`, `quartic_basis.py`, `quartic_pivots.py`; X312's `regular.py` | without wave: `FullLowerJets` 249 s, 21.5 GB (M273) | T2 |
| Lower jets with the (3,1) wave on the type 2 conic, and pivots | same | without wave: `HalfLowerJets` 877 s, 88 GB | T3 |
| 19π weights and factor lists (47 and 44 slots; 264 and 348 factors) | M279 `gen/projected_*.py` | `FullEval` 22 s, 1.9 GB; `HalfEval` 43–53 s, 2.3 GB | P19π |
| Certificates (2 × 4,787, 981 and 1,060 products), conversions, the pole step | M279, ACCEPTED | chains 38 s, 64 s and 8 s locally | T1–T3 |
| The 3/4 bounded signature and four ordinary differences | X152 `partners.txt`, X164 items 3 and 6, the existing bounded code | small (inferred) | C2 |

Erase whatever 19π and the pivots do not need before generating, for example the quartics. This can make the
tables smaller than the zero-wave tables of 23. Measurement M1 decides.

## 6. Gains, in numbers

All entries come from [static.txt](static.txt). Module seconds are single-module figures from different
protocols: M273 measurements with records as fallback, and X315's Lake times for the 444 modules downstream of
its edits. They are **heuristic**. The count of removed modules is **exact** (internally checked, the same as
X313's [price.txt](../../../swarm/X313/price.txt) and its REVIEW audit).

| Quantity | Today | After the cut | Evidence |
|---|---:|---:|---|
| Modules in the closure of 44 | 3,994 | 3,893 | exact |
| Module seconds in the closure of 44 | 218,567 | 158,003 | heuristic |
| Longest import chain, 44 or `QS.Rigidity` | 30,566 s = 8.5 h (`FiveShape` 21,591 + `FiveCompare` 7,808) | 20,002 s = 5.6 h (`ProfileSteps` 7,204, a timeout + `ProfileIdentity` 10,621); about 4.7 h with the earlier 3,676–4,439 s runs of `ProfileSteps` | heuristic |
| Longest chain, whole package | 30,566 s | 29,450 s via `CubicExampleRows` (20's witness, a record) | heuristic |
| Highest single-module peak | 673 GiB `FiveCompare`, then 540 `MatchedLast`, 380 `ProfileIdentity`, 364 `FiveShape` | 380 GiB `ProfileIdentity`, then 338 `AlgStarDirect`, 180 `PlaceSpinLiftDropVerify` | heuristic, from records |

**These gains need three things.**
- The old modules must be **deleted**. `lake build` builds every file under `QS/`; with the cut alone the package
  chain stays at 8.4 h.
- The new work must be cheap. X313's threshold: the replacement of 23 must cost less than 8,225 own seconds to
  pay on its own.
- The new work must stay off the critical path, below about 5 h.

**The outsider's build** (the user's question).
- In both cases it takes hours, not a day.
- Today: about 9–12 h on a node with 768 GB or more. The chain is 8.5 h. Memory contention between the 300 GiB
  modules adds more.
- After: about 5–6 h for the main theorem's closure on a 512 GB node, since 380 GiB is about 410 GB. A full
  `lake build` takes about 8–9 h until `CubicExampleRows` gets cheaper.
- All of these are heuristic. No clean full build has been measured.

**Measurements to specify (none submitted).**

| # | What | Decides | Size |
|---|---|---|---|
| M1 | **Lower jets with waves.** Build the three generated tables and their pivot modules with `--profile` (wall, kernel, peak). | The table layout and splitting for T1–T3. Whether the gain survives. | 1 node, 128 GB, 4 h. Part of T1 and T2. |
| M2 | **19π check.** Build the module that proves 19π, or route (a)'s probe with the wave if the user falls back. | The cost of 19π. | 64 GB, 2 h |
| M3 | **Clean full build** of the new tree, from nothing, with Lake's per-module times and the peak RSS of each job step. | The outsider's numbers, replacing every estimate above | 1 node, 768 GB, 24 h limit. After R and after the census cleanup (the user's order). |
| M4 | **Rebuild scope.** Take a copy of the verified cache (run 33884030-0). Add a dummy public declaration to `ClockCurveExclusionCurve`, then ask Lake, without building (`lake build --no-build` or its equivalent), which of the seven heavy checks would rebuild. | Whether D0 is needed | 15 min, 8 GB |

## 7. Risks

1. **19π.** Its Lean form is unbuilt, and there is no frame dictionary yet. This is the main risk. Mitigation:
   state it independently of the route; NL1b runs a program check before any Lean; route (a) is the measured
   fallback.
2. **Lower jets with waves.** The size is unknown. 23's half-speed table without waves already needs 88 GB.
3. **Rebuilds in the 25 refactor.** One change to `Curve` rebuilds 571 modules (49,076 s, up to 380 GiB). D0 and
   `Curve3` coexistence reduce this.
4. **Statement drift.** If 25E or 25C is stated so that the old proofs do not adapt, the work has to be redone.
   NL2a and the early assembly A catch this.
5. **The coexistence period.** Until R, `swarm` builds both routes, so it is heavier than today.
6. **Remaining peaks.** `ProfileIdentity` (380 GiB, 25's mixed poles) and `AlgStarDirect` (338 GiB, 20) lie
   outside this plan. The M297 and M328 shortcuts at CLAIM level concern 21's and 25's divergent end, not these
   peaks.

## 8. Decisions for the user

1. **Route for 19π's proof.** Route (b), the structural adjoint proof, is X313's design and reads better. Route
   (a), the kernel evaluation, is measured and partly built on M279. The user set route (a) aside before choosing
   the ending. I recommend (b), with (a) as the fallback if NL1b judges (b) too large. The statement of 19π is the
   same in both cases.
2. **Harvest M279's arithmetic modules** (evaluators, certificates, conversions, pole step, chains) into `swarm`.
   I recommend yes. They are route-independent and ACCEPTED.
3. **Keep 19 as it is,** still producing P6. Trimming 19 to 19′ is X313's optional step 5, and I recommend
   deferring it. With 19 kept, the physical necessity of Π comes free from P6.
4. **Witnesses for the new companions.** I recommend English text now and Lean witnesses later, reusing 29's.
5. **Retire 23, 25, 26 and 29** (frozen rows) and delete the 101 modules once the new route passes the integrated
   check. Without the deletion there is no build gain.
6. **Where the work lands.** The ending's new files merge into `swarm` as additive drafts. For the 25 refactor:
   either `Curve3` coexistence on `swarm` (recommended) or a long-lived integration branch.
7. **`CompatibleOn` in 23F, 23H and 19π** (b₀₃ = 0). I recommend yes, as in 29.
8. **D0.** Decouple the heavy checks from `Curve`. I recommend yes, if M4 shows that Lake rebuilds them.

## 9. Reproduction

~~~sh
SW_CORES=4-7 SW_MEM_GB=3 swarm/sw run ORCH rounds/R25/X313_ending/static.py > rounds/R25/X313_ending/static.txt
~~~

[static.py](static.py) reads the import headers of `lean-pressure/QS`, `swarm/M273/modules.tsv` and
`swarm/X315/build.txt`. It applies X313's eleven deleted edges and prints:
- the cut;
- the module seconds;
- the longest chains;
- the peaks;
- the rebuild scope of each 25 file.

It builds nothing.
