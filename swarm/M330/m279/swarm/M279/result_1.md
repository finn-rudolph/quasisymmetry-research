# M279 result: a Lean prototype of X313's ending

**No GAP found.** The arithmetic of X313's ending is now kernel-checked for all three of its tests: full-speed L,
half-speed B and 26C. Together they take about 115 s on the workstation.
- Each chain runs from the raw regular tests to a contradiction.
- At full speed the chain starts from 19's tests with the fourth pole restored (F, D, H, L₈₃), in X313's order of
  deletions.

What is not formalized is the **bridge**: that 19's frozen pressure recursion on regular data produces those tests
(and the evaluator's slot values). Its cost decides whether a port pays. The cluster requests `bench` and `bench-e`
measure the direct bridge. Both are **still pending**, registered 07:46 and 08:28 and not yet submitted when I wrote
this.

No frozen statement was changed or added. All new files are drafts with `draft M279` rows in
`lean-pressure/STATEMENTS.md`. The old proof is untouched: no module of it was edited.

## Statements

All are proved, with no `sorry`. `#print axioms` on every root gives `propext, Classical.choice, Quot.sound`; the
kernel checks alone (`contract`) use only `propext`. Points: `pt1 A ω I V` = (A, A⁻¹, ω, ω⁻¹, I, V).

| statement | status | file |
|---|---|---|
| `FullChain.regular_L_excluded`: 1 < A, ω ≠ 0, V = 0 or 4V = ω(1 − 2AI²), and X312's regular F (r₃ residue), D (C₄₂[0]), J (r₄ residue) and `Lreg` = 172800·L all vanish at `pt1` ⇒ False | proved | `QS/Proofs/ProjectedFullChain.lean` |
| `FullChain.regular_contraction_excluded`: the same with L replaced by the 19π stencil contraction of the 47 slot values | proved | same |
| `FullChain.Lreg_eq_contraction`: Lreg = Σ_s w_s·S_s at any values with A·A⁻¹ = ω·ω⁻¹ = 1; each S_s is a checked sum of products of 264 lower coefficients `fac i` | proved | same, data `QS/Data/ProjectedFullEval.lean` |
| `HalfChain.half_B_excluded`: 1 < A, ω ≠ 0, and `Breg` = 1440·B and X313's Q = Q₃[0], M = 3ωC₄₂[0] − 2AQ₄[−1], P = j₂Q₄[−1]\|_{V=0} all vanish ⇒ False | proved | `QS/Proofs/ProjectedHalfChain.lean` |
| `HalfChain.half_contraction_excluded`, `Breg_eq_contraction` (44 nonzero slots, 348 factors) | proved | same, data `QS/Data/ProjectedHalfEval.lean` |
| `ThirdChain.third_excluded`: 1 < A, ω ≠ 0, and X313's `Third` (26C) inputs Q₂[−1], Q₃[−1], Q₄[−1], Q₄[0] vanish ⇒ False (Q₂[−1] = 0 is ω²(9Ar² + A − 18r) = 27/4, r = I/ω − A/3) | proved | `QS/Proofs/ProjectedThirdChain.lean`, data `QS/Data/ProjectedThirdConvert.lean` |
| `FullCert.no_zero0/1`, `HalfCert.no_zeroH`, `no_zeroT`: X313's four integer certificates (full-0, full-1, half, 26C), sound over ℝ | proved | `QS/Proofs/ProjectedFullCert.lean`, `ProjectedHalfCert.lean` |
| `FullPole.regular_tests_excluded`: 1 < A, ω ≠ 0, V-branch, and F, D, `Hreg` = 9H and `L83` = 360·L₈₃ (19's fifth-level tests with the fourth pole restored, X313 `Project` with all terms) vanish ⇒ False. Derives J = 0 from H and then L = 0, in X313's order of deletions | proved | `QS/Proofs/ProjectedFullPole.lean`, data `QS/Data/ProjectedFullPole.lean` |
| `FullPole.H_rel`: Hreg + 2ω²I²·rawJ = 0, i.e. H = −8ω²I²J/3; `FullPole.L_rel`: −Lreg + 480·L83 + q·rawJ = 0 (q: 4 terms), i.e. L₈₃ = L + q·J | proved (kernel `hcheck`, `lcheck`) | same |
| `Step.sound`, `eval_shiftP`, `eval_below`, `mono_split`: a conversion step as a checked sum of products, and moving polynomials between variable layouts | proved | `QS/Lib/ProjectedStep.lean` |
| `checkProducts_sound` | proved | `QS/Lib/ProjectedCheck.lean` |
| **Bridge** (not formalized): 19's recursion on regular data gives these raw F, D, H, L₈₃ (full speed), Q, M, P, B (half speed) and the slot values `fac i`; the 19π adjoint identity | not proved, costed below | — |

The conversions are data: 8 + 3 + 3 kernel-checked `Step`s.
- Full speed (`gen/projected_convert.py`, X312 `eliminate.py`): substitute V, map to R = A², v = ω/(AI),
  u = AI², strip, grevlex `reduce_by`.
- Half speed (`gen/projected_half_convert.py`, X313 `bivar`): I = ω(r + A), ω² = 2/S.
- 26C (`gen/projected_third_convert.py`, X313 `bivar` with ratio 4/3): I = ω(r + A/3), ω² = 27/(4S).

The pole step comes from `gen/projected_pole.py`. Each generator replays X312/X313 in Python and asserts equality
with their outputs and with the certificate JSON (sha256 736e4158…).

## Measurements

These are local runs on the workstation (i9-13900H, one core, 3 GB share) through `swarm/M279/cluster/bench.py
--small`, Lake's build step with `--profile`. Times are wall seconds including imports.

| new module | wall | kernel | peak |
|---|---:|---:|---:|
| Lib.ProjectedCheck | 3.0–3.5 | 0.0 | 1.4 GB |
| Lib.ProjectedStep | 1.5–2.5 | 0.1 | 1.4 GB |
| Data.ProjectedFullEval (L evaluator) | 21.4–23.4 | 14.0–16.0 | 1.9 GB |
| Data.ProjectedFullConvert | 5.0 | 2.6 | 1.6 GB |
| Data.ProjectedFullCert (2 × 4,787 products) | 3.1–4.0 | 2.1–2.9 | 1.0 GB |
| Proofs.ProjectedFullCert, FullChain | 0.7, 3.2 | — | 1.4 GB |
| **full-speed chain, 7 modules** | **38.4** | | **1.9 GB** |
| Data.ProjectedFullPole, Proofs.ProjectedFullPole (Lake step) | 1.8, 1.3 | — | 1.2 GB |
| Data.ProjectedHalfEval (B evaluator) | 46.6–53.0 | 35.7–41.3 | 2.3 GB |
| Data.ProjectedHalfConvert | 5.9 | 3.7 | 1.8 GB |
| Data.ProjectedHalfCert (981 + 1,060 products) | 1.0 | 0.3 | 0.9 GB |
| Proofs.ProjectedHalfCert, HalfChain | 1.1, 3.7 | — | 1.4 GB |
| **half-speed chain, 7 modules (2 shared)** | **63.9** | | **2.3 GB** |
| Data.ProjectedThirdConvert, Proofs.ProjectedThirdChain (26C, Lake step) | 5.2, 2.7 | — | 1.4 GB |

Calibration: 23's `QuarticRigidityFullRaw` takes 18.1 s here against 29.5 s in M273's cluster table, so this
machine is about 0.6× the cluster's time. That is one point; `bench` re-times three calibration modules next to the
new ones.

For comparison, 23's moving chain in M273's table:

- Full speed: 10 modules, 3,362.8 s elapsed, 3,226.5 s kernel, peak 237 GB. `FullFifth` is 2,994 s / 237 GB,
  `FullLowerJets` 249 s / 21.5 GB, then `FullRaw` 29.5, `FullBasis` 11.6, `FullTests` 10.8, `FullPivots` 8.0,
  `FullCert` 8.0.
- Half speed: 26 modules, 5,336.5 s, 91.9 GB. `HalfY5` is 1,014 s / 92 GB and `HalfLowerJets` 877 s / 88 GB; the six
  `HalfSplit*` modules take 324–940 s each.

The new numbers **exclude the bridge**, so they are not yet a replacement price. X313's own threshold still applies:
"If the replacement of 23 alone costs more than 8,225 own seconds, that component alone has no measured-time
advantage."

### Bridge probes

I generated these with `swarm/M279/probe_gen.py`. Each one runs 19's frozen recursion in 23's tables, with the
sixteen lower constants replaced by X312's regular pivot values, and forces `terminalO m` with a fingerprint
through `decide +kernel`. Variants: P (substituted), R (P with A·A⁻¹ cancelled), G (23's generic data, same
fingerprint), E (R with the upper inputs g₅ⱼ, j₄, I₆, pp₄ set to zero; 23's quartic amplitudes already are).

| step | P | R | E | G |
|---|---|---|---|---|
| 2 | 3–6 s, 1.5 GB | — | — | 13.9 s, 1.35 GB |
| 3 | 10–18 s, 2.2 GB | 14.6 s, 2.35 GB | 9.4–14.6 s, 2.2–2.4 GB | 158 s, 2.0 GB |
| 4 | killed at 2.84 GB after 21 s | killed at 2.85 GB after 22 s | killed at 2.72 GB after 21 s | not run |
| 5 | cluster `bench` | cluster `bench` | cluster `bench-e` | cluster `bench` (= 23's `checks5` computation) |

- Erasing the upper inputs does not make step 4 fit in 3 GB. The memory wall is the kernel's evaluation of the
  recursion itself.
- `projected_pole.py` asserts, in X313's Python engine, that F, D, J, H and L₈₃ are the same with and without the
  erased inputs. X313's review accepts this independence as exact ("Fifth strength, I₆, j₄ and both quartic
  oscillators cancel"). A Lean port using E would still have to prove it.

- **Validation**, kernel-checked in a scratch file (`checks/M279Val3.lean`, 29 s, 2.4 GB). On the substituted data,
  19's rows Q₂, Q₃ and C₃₂ are nonempty and reduce to zero modulo 23's conic z² = 2A − k² − k⁻², n⁻¹ = ω⁻¹ and
  A·A⁻¹ = 1. 23's generic Q₂ does not. So X312's pivot values are in 23's conventions through step 3.
- Step 4 is no clean test: X312 itself leaves Q₄, C₄₂ and C₄₃ (the r₄ pole and D; `checks/remaining.py`).
- Regular data make the recursion about 10× faster at step 3 but use slightly more memory.

## What a full port needs, and what it costs

1. **23F (full-speed L), the bridge.** Keep 23's lower part (`FullLowerJets`, `FullRaw`, `FullPivots`: about
   290 s). Replace `FullFifth` + `FullCert` (3,002 s, 237 GB) by one of two routes.
   - **(a) Recursion bridge.** Run 23's own step-5 terminal on the pivot-substituted inputs. The P5/R5 probes
     measure exactly this; it is the core of a regular `checks5`. Then read L off the regular Q₅, C₅₂, C₅₃ jets.
     X313 route.md defines L on the slots k^j(Dk)^e of 23's chart, so this needs one more conversion `Step` from 23's
     chart (k, z, A, ω, n⁻¹, I₂) to (A, ω, I), of the size of `ProjectedFullConvert` (5 s). Then the new
     FullConvert, FullCert and FullChain (about 12 s here).
     - The evaluator is then unnecessary in Lean.
     - The r₃, r₄ poles are carried automatically.
     - Lean work: 23's representation theorems (`four_ok` etc.) are proved for its own `input`. They must hold for
       inputs whose leaves are pivot values, with the pivot equations as real identities from `FullPivots`.
     - Price: R5's time and memory, which `bench` answers.
   - **(b) Evaluator bridge.** Keep `ProjectedFullEval` (21 s) and prove the 19π adjoint identity as a theorem
     about 19's recursion: the fifth-level functional equals the stencil contraction of lower-shape slot values.
     This needs X313's metric frame M = [[C, b], [b, K]] against 23's Frenet tables. It also needs `fac i` as
     coefficients of 19's lower shapes. The pole step L₈₃ = L + q·J is already done (`FullPole`).
     - The kernel cost is small.
     - The human cost is new Lean mathematics. X313 evaluation.md lines 7–70 list what it consists of:
       1. The frame and its rules: M = [[C, b], [b, K]], b² = 2AK − K² − 1, DK = 2ωb, Db = 2ω(A − K), on the moving
          arc. These are 23's conic in its other chart.
       2. The velocities F_j, W_j in this frame, and the four degree-five forcing terms T, X, d, f, as expressions in
          the shapes through four, their first derivatives and the lower sources (19 lines 91–143).
       3. The matching equations t = T/5, x = X/2 + Dt + nRt/2, x_u + y_v = d. Then the undivided fifth curl c and
          the identification 6Q₅ = 4nc₀ + (D + 2εb/K)c₁, 6C₅ᵢ = cᵢ, independent of the free s₀.
       4. The finite adjoint, i.e. the pullbacks of D, b·, R on (i, k, e) slots. This is linear algebra on fixed
          supports, which `ProjectedFullEval` already checks as data, after the slot values are identified.
     - Items 1–3 are one structural theorem about 19's rows at degree five, proved once for general data. It replaces
       `FullFifth` and its evaluation theorems. 23's lower part (`FullLowerJets`, `FullRaw`, `FullPivots`) can still
       supply the shapes through four. So (b) does reuse 23 below degree five.
     - I estimate items 1–3 at one to two weeks of Lean work. Item 4 plus the identification of `fac i` with
       coefficients of 23's lower jets is a few days.
     - X313 itself warns that the product count barely drops (1,306 of 1,633 at full speed). The saving is the
       intermediate shapes and tables, and no Lean gain is asserted (evaluation.md line 94).
   - Recommendation:
     - (b) is X313's plan (REVIEW.md, "What it answers", item 1: "Prove 19π beside 19, with a temporary
       adapter"). Only (b) removes the general level-six computation: "An adapter using 19 still imports general
       P6" (item 3), and route (a) is such an adapter.
     - (a) is worth it only as an interim saving, and only if R5 (or E5) finishes well below G5 (about 3,000 s /
       237 GB).
     - Either way, the arithmetic after the bridge is done and costs about 50 s per speed.
2. **H. Done** (`QS/Proofs/ProjectedFullPole.lean`, 3 s). H = Q₅[−4] = −8ω²I²r₄/3 (X313 REVIEW.md lines 103 and
   142, `review/single.py:80`). Per the same review, the regular **82-term** L is the right test only *after*
   H = 0; with the fourth pole restored, 19's L has 83 terms.
   - `gen/projected_pole.py` recomputes X313's pole-restored H and L₈₃, as in `single.py` `crosscheck`. It finds
     L₈₃ − L = q·J with q of 4 terms.
   - The kernel checks `H_rel` and `L_rel`. `regular_tests_excluded` then takes F, D, H, L₈₃, which are 19's tests
     as X313 states them.
   - So the bridge has to deliver 19's tests F, D, H, L₈₃ themselves, not J or the 82-term L.
     - Route (a): H and L₈₃ are jets of the same R5 terminal.
     - Route (b), as X313 has it (evaluation.md line 92): H comes from the j = 4 pole response (X312 scalar
       79–101). Once J = 0 the shapes are regular, so the regular evaluator gives 19's L. `FullPole` is the
       polynomial form of the same step.
3. **B (23H).** Measured as above: evaluator 46.6 s, conversion 5.9 s, certificate 1.0 s, chain 3.7 s.
   - Replaced: `HalfY5` (1,014 s / 92 GB), `HalfC52`, `HalfPU23`, `HalfPV32`, the `HalfSplit*` group and
     `HalfCert`, about 4,100 s in M273's table.
   - Kept: `HalfLowerJets` (877 s / 88 GB), `HalfRaw`, `HalfPivots`, `HalfBasis`, `HalfTests`.
   - The bridge question is the same as for L. A half-speed probe needs Regular(2)'s sixteen pivots including U, a
     small extension of `probe_gen.py`; I did not build it.
4. **26C. Done** (`QS/Proofs/ProjectedThirdChain.lean`; certificate 1 s, conversion 5.2 s, chain 2.7 s).
   - `gen/projected_third_convert.py` replays X313 `third()` (`Third`, 8 + 8 pivots, `bivar` with ratio 4/3) and
     checks it against `third()` and the certificate JSON. Three `Step`s, strip exponents again all zero.
   - Q₂[−1] = 0 enters as relB: at r = I/ω − A/3, the scaled Q₂[−1] is 4ω²(4ω²(9Ar² + A − 18r) − 27).
   - The bridge runs through 25's cubic data, not 23's.
5. **Clock and cubic changes (24′, 25E, 25C, 26′).** Not prototyped, no measurement. They are restructurings of
   statements (P5 instead of P6; return a conic or pointwise identities instead of a contradiction; the frequency
   filter), not kernel computations. X313's ledger credits 25's three groups with 51,620.8 s gross and adds new
   proofs it does not price.
6. **Retyping of 25.** Not attempted; a static estimate instead.
   - The P6 type enters 25's proof in one place: `ClockCurve.Curve` (`QS/Lib/ClockCurveExclusionCurve.lean`), field
     `rows : TaylorRowsThrough d s 4`, where r = 4 is level six (`QS/Defs/PressureClock.lean`). P5 is r = 3.
   - A grep for direct uses of a `rows` field finds 39 files in all QS, about two dozen of them 25's `Clock*` Lib
     modules. The pattern also catches other structures' `rows`, so this is an upper bound.
   - Those direct users split in two:
     - level-five readers (`ClockDiskInputFiveCurve`, `ClockHarmonicFifth`, `ClockBoundedRows` …) fall in X313's cut
       groups;
     - the rest read rows m ≤ 4 and need only the field type changed.
   - The rest of 25's roughly 1,244 modules (M273) consume derived objects. They need no edit, but a type change
     in `Curve` makes Lake rebuild all of them.
   - So the retyping is cheap in edits (one structure, about two dozen direct users). It is expensive in one
     rebuild of what remains of 25: M273 gives about 72,000 s gross, minus X313's cut of 51,620.8 s.
   - 24′ changes in the same way: 20 `ActiveClockField*` Lib modules and 2 of its proofs name `TaylorRowsThrough`.
   - Scale of the cut groups for comparison: "fifth-order inputs, bounded comparisons" (68 modules, 18,070 s,
     195 GB), "harmonic filters" (24, 9,171 s, 276 GB) and the disk input.
   - A census script with per-module seconds was not written: the tool call was denied.

## Route departures

- None in the mathematics: the conversions replay X312 eliminate.py and X313 `bivar` exactly, checked against
  their outputs.
- The full-speed theorem assumes A > 1 and ω ≠ 0 only. I ≠ 0 is derived from F = 0, since at I = 0 the residue is
  3 + 2(A − A⁻¹)ω² > 0. This is X313's box 23F.
- The half-speed theorem takes P = j₂Q₄[−1]\|_{V=0} as given, as X313 does. Deriving it from "j₂ = 0 or V = 0" is
  one line in a port.
- The 26C theorem takes Q₂[−1] = 0 as a hypothesis and derives ω²S = 27/4 itself. X313 `third()` asserts the
  Q₂[−1] formula and starts from ω²S = 27/4.

## Proposed changes to frozen statements

None.

## Observations

- **No strip factor occurs.** In all fourteen conversions (8 full speed, 3 half speed, 3 for 26C) the exponents of
  R, R − 1, v, u (full) and A, A ± 1, S (half, 26C) are zero.
  - Only the units A, ω and, at full speed, the factor I are needed.
  - So the hypotheses A ≠ ±1 and S ≠ 0 are not used for stripping. S ≠ 0 still follows from ω²S = const.
  - The multipliers are small: at most 297 terms at full speed, 972 at half speed, 265 for 26C.
- **Order of deletions, checked.** Restoring the fourth pole changes L by a 4-term multiple of J only, and
  H = −8ω²I²J/3 exactly. The regular 82-term L is therefore safe after H = 0, and the Lean chain now proves this
  step instead of assuming it.
- The conversion costs 5–6 s per speed. In X313's "no resultant, no root isolation" claim the certificates are
  even cheaper than the evaluators: 3 s against 21 s at full speed.
- `Step`, `shiftP`/`below` and `mono_split` are reusable for any certificate whose data live in different
  variable layouts. Codes must stay below 2⁶⁴ (README), which is why the layouts are split rather than merged.
- A kernel validation of pivot values (rows vanish modulo the conic, with a generic control) costs seconds and
  would catch convention mismatches early in a port.
- `ProjectedHalfCert` has two unused-simp-argument warnings. I left them, since that file is in the pending
  cluster task list with its sha256.

## Proof checks (lean-pressure/README)

- Standard cached Lake builds of each new module on the workstation; no clean build, as directed: `QS.Lib.ProjectedCheck`,
  `QS.Lib.ProjectedStep`, `QS.Data.Projected{Full,Half}{Cert,Eval,Convert}`, `QS.Data.ProjectedFullPole`,
  `QS.Data.ProjectedThirdConvert`, `QS.Proofs.Projected{Full,Half}{Cert,Chain}`, `QS.Proofs.ProjectedFullPole`,
  `QS.Proofs.ProjectedThirdChain`.
  All succeed.
- `#print axioms` on the roots: `swarm/M279/checks/M279AxiomsChain.lean` and `cluster/probes/M279Axioms.lean`.
- Revision: branch M279. The Lean sources were last changed at `a9ebfd8`; later commits touch only `swarm/M279/`.
- The sixteen new modules built together from cache at that revision (4.2 s, all up to date). Warnings: only the
  two unused simp arguments in `ProjectedHalfCert`.
- Named obligations: none in Lean. The bridge is the open part, stated as hypotheses.

## Unfinished and pending

- Cluster request **bench** (`swarm/M279/cluster/README.md`, registered 07:46, not yet submitted). It covers the
  seven first-round modules and the axioms, three calibration modules, and the probes P/R/G at steps 2–5 on one
  node (8 cores, 380 GB, 24 h, resumable). It decides whether route (a) is a worthwhile interim saving; route (b)
  is X313's plan either way.
  - It does not include the conversion, chain and pole modules added later. They are cheap, under 10 s each here,
    so local numbers suffice.
- Cluster request **bench-e** (same README, registered 08:28, not yet submitted): probes E3–E5 on one node
  (4 cores, 380 GB, 8 h). E5 against `bench`'s R5 shows whether erasing the upper inputs pays at step 5.
- Not pursued, with an estimate each:
  - a half-speed probe (1 h);
  - the census of 25 with per-module seconds (30 min; the script's file write was denied);
  - the read-off of L from 23's step-5 jets, which turns route (a) into a proof once R5 is affordable (half a day);
  - generalizing 23's representation theorems to substituted inputs (a day or two of Lean).
