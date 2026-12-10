Last updated 2026-12-09 21:20 by the record's referee of round 19 (Claude Opus 5.5)

# Round 19: review of the graph merge and of the record

Rules: `rules/close/RECORD_REFEREE.md`. Last merge commit 272597c. Inputs checked: `git diff 272597c --
knowledge/graph/ statements/KNOWN_THEOREMS.md`, the eleven new fact files, the reviews they quote (M163, M166, M172,
M173, M174, M176, X98, M167, M156), `rounds/R19/LANES.md` ("Open items carried over"), `rounds/R19/RESULTS.md`
(20:47) against LANES, the lanes' `result.md`, the reviews, `lean/STATEMENTS.md`, `lean/QS/`, `lean/README.md` and
`git log 272597c..HEAD`. Snapshot: `rounds/R19/STATUS.md` (572 facts). `swarm/sw facts check`: 0 errors, 2 warnings
(the superseded tools b5a0c4ca and dc6ef8d6 depend on the superseded eb941ee0; harmless).

## 1. The graph merge

Every changed or new fact matches a verdict it quotes, in statement, scope and grade, with the exceptions corrected
below. Checked in particular:
- **New facts from M163:** [61eecf32] (T*_4) is M163 REVIEW Relation 1's proposed text (status proved by
  composition, grade none with the referee's-own-finding note; the four-row sentence is Theorem A, verdict 1);
  [7a3db9fc] is Relation 2 (verdicts 2-3, exact, ACCEPTED, E_0 not computed); [e79475d4] is Relation 3 (verdicts
  9-11; the fat point and "det not printed at the other 14 points" moved to the note, scope unchanged); [19a7fd1f],
  [0d9a96d4] are open questions 1, 2. Evidence on [07a01a20] (Theorem F, Relation 4), [79b92cce] (fat point,
  numerical CLAIM, Relation 5) and [9229f3d5] (Theorem A, verdict 1; M167's kernel check as a further engine, as M167
  REVIEW proposes) match. The note on [a6f912ca] is Theorem C (verdict 4, Relation 6).
- **M166:** [cbd92fbd] is Relation 1 (verdict 1, proved, ACCEPTED; expected dimensions heuristic). Relations 2-4
  went in as CLAIM-level entries on the open question [19a7fd1f] rather than as facts; grades "ACCEPTED as CLAIM, two
  primes" (verdicts 2-4), "CLAIM" (verdict 7, attributed to the referee, not S4), the w1/w2/w3 statuses of "Cluster
  results" and the corrections of "Errors and overstatements" are all there. "Empty or of pure dimension 1" equals
  "no component of dimension >= 2": Z(kappa) is cut out by six equations in seven variables.
- **M176:** [4900edb6] (Lemmas T, L: verdicts 1-2, ACCEPTED; statement checked against `b400eeac_place.md` §§2-3),
  [29da3975] (Lemmas A, I ACCEPTED exact; cell (ii) accepted in outline, so the whole is in outline), the place-form
  entry on [b400eeac] (verdict 6, accepted in outline; covers = the review's proposed statement), the notes on
  [0d12eb98] (verdicts 8-9), [0e11e0c0] (entry II; the e7997b82 edge asked for in §3 and §7), [58f63063],
  [b3997828]. New facts instead of evidence entries are right for 4900edb6 and 29da3975: Clause L, Lemma T and the
  germ normal form are new statements, not parts of b3997828, c398917b or 58f63063.
- **[9311f53e]** (the zero-constant orbit): M174 REVIEW §3, §8 (orbit, prime ideal, four rows, type-(ii) place), M176
  REVIEW §1 item 4 (eight rows, field exactly, an independent engine), X98 REVIEW §8 (kernel proof, entry with
  covers). Grade none with the referee's-finding note, independently re-checked twice: proved is justified.
- **M172:** [225e0b22], [e1fcfded] supersede eb941ee0, dc6ef8d6. M172 REVIEW proposed a note, not new facts, but the
  old statements ("A PASS proves the certificate's conclusion") are false for arbitrary certificates (Errors, last
  item), and dc6ef8d6's statement contains the commit that LANES asks to move to 3357330; a restated fact is the
  graph's way to do both. The new statements restrict to the 11 and 23 stored certificates, as verdict 6b and the
  candidate run (`review/run_candidate.txt`) support; FORMAT notes as in M172 REVIEW Errors. Pointers in c398917b,
  a5f03b8f, 5d4db2d5 updated; all cited certificates PASS at 3357330 (M172 verdict 4).
- **M173:** the entries on [c398917b] and [fa81b4a3] carry the review's proposed grade "ACCEPTED as a (kernel)
  computation" with covers saying that as certificates they are accepted in outline (verdicts 3, 4); they change no
  status.
- **[a221f893]** (7755989, the orchestrator on the user's go): M156 REVIEW verdicts 1, 3-9 quoted correctly; a C^inf
  pair is a C^6 pair.
- **KNOWN_THEOREMS.md:** 199 lines; new entries match the merged graph.
- All evidence files cited by the changed and new facts are tracked in git.

**Corrections I made** (`updated` set on each fact):
1. [07a01a20], Theorem F entry: Singular (the referee's second engine at seed 1) moved from `depends_on` to
   `checked_by` (README: second engines never in `depends_on`).
2. [b3997828], body: "a PASS proves a certificate's conclusion at every place" now says "for the 23 stored
   certificates", with the three open gaps for new certificates (M172 REVIEW verdict 6b). It pointed to the new
   checker facts, whose statements exclude arbitrary certificates.
3. [c398917b], body: "Alternative 2 for formal germs ..." read as if the type-(ii) exclusion were proved for germs;
   now "The canonical chart of alternative 2 (type-(ii) poles) and 2 x_0^2 = h_F for formal germs ... (not the
   exclusion itself)" (M176 REVIEW, Relation to the graph: the normal form only).
4. [b400eeac], place-form entry: the note now says why the referee's "proved" is entered at level exact (Lemmas A, I
   are computations, [29da3975]; README, level propagation).
5. `statements/KNOWN_THEOREMS.md` l. 134: "It fails at all constants zero" (read as a failure of (T*_4)) now "w_0 != 0
   is needed: at all constants zero a moving algebraic curve carries every row" (9311f53e is at delta = 0).

For the orchestrator, no graph change: `swarm/M163/lane/rows/` is still untracked (X97 REVIEW; M163's scripts and
`SHA256SUMS.txt` use it; no fact cites it). In KNOWN_THEOREMS Sec. 6 item 8, [5f4242d9] was shortened to "None at
level 4 near a real helix", less precise than its old Sec. 3 entry; GRAPH_MERGE.md asks to drop rather than shorten.

## 2. Corrections the record needs (`rounds/R19/RESULTS.md`)

Errors (the record says something false or no longer true):

| Line | Now | Correct text | Source |
|---|---|---|---|
| 125-127 | "whether R20 proves it or proves `Bridge → N` is a decision for the user" | "...as a possible lasting hypothesis; the user decided (9 Dec, after this section) that R20 proves it too (`rounds/R20/proof_plan.md` l. 3, option (a))" | 8c592cc; `rounds/R20/proof_plan.md` l. 3 |
| 148-149 | "Not in the graph (LANES, Open items)." | "In the graph since R19's merge: [9311f53e], with X98's kernel proof as evidence." | `knowledge/graph/9311f53e.md` |
| 22-23, 97 | "graph tools eb941ee0, dc6ef8d6 now disputed"; "both disputed (f96b97c)" | l. 22: "(graph tools eb941ee0, dc6ef8d6 disputed in the round, f96b97c, and superseded at the merge by [225e0b22], [e1fcfded]: sound for the 23 stored certificates only; ...)"; l. 97: "both disputed (f96b97c), superseded at the merge by [225e0b22], [e1fcfded]" | `knowledge/graph/225e0b22.md`, `e1fcfded.md` |
| 150-151 | "Every checker read against a Lean soundness statement had a gap, and no stored certificate hit one (Sec. 1.3: M167, X93/M172, M177, M173)" | "**Reading the older checkers against Lean soundness statements found gaps, and no stored certificate hit one**: M167's pilot (`ctl_carry`), the Python checkers (`pivot`, found by X93's referee; `define`, `divide`, dilation weights, M172's referee). The new Lean checkers had none: kinds 1-6 proved (M169, X94); no false accept in X99's and M177's reviews (98 adversarial checks); M177's 7a had a completeness gap (E1). M173's hash pitfall costs time, never soundness." (keep "In my reading ...") | M169, X99 REVIEW "Is each soundness statement plausibly true?", M177 REVIEW headline, M173 verdict 1 |

Imprecise (scope, grade or attribution):

| Line | Now | Correct text | Source |
|---|---|---|---|
| 15 | "the four-row form (M163, S4)" | "(M163 REVIEW, S4)": (T*) is the referee's composition, withheld from the lane | M163 REVIEW l. 16-26, Relation 1 |
| 21 | "74 statements are `sorry`: all of the mathematics" | "74 statements are `sorry`: every leaf and hypothesis; proved are the two compositions, `CertA1`, the soundness of kinds 1-6 and the witnesses" | l. 49-51, 70 of the record |
| 31-33 | "Z(κ) is a fibre of a rank-6 profile map, a curve off a closed set E_0 of codimension ≥ 2" | "on Da·Db ≠ 0, Z(κ) is a fibre of a rank-6 profile map; off a set E_0 that lies in a closed set of codimension ≥ 2 (not computed), Z(κ) is empty or a curve" | M163 REVIEW verdicts 2-3 |
| 33-34 | "so first-order tangent-space arguments fail" | "so arguments through the Zariski tangent spaces of V(D^kR_i), stationary points included, fail (arguments through the radical are untouched)" | M163 REVIEW Errors 3 |
| 39 | "local dimension 1 at the planted points has an independent Singular tangent-cone certificate" | "local dimension 1 at the 18 planted points is CLAIM (mod p), confirmed by an independent Singular tangent-cone certificate" | M166 REVIEW verdict 3 |
| 22, 94-96 | "Writing checkers against soundness statements exposed gaps"; "X93's `pivot` gap"; "`define`, `divide` and dilation weights let wrong certificates PASS" | l. 22: "Reviewing the Python checkers against the Lean soundness statements exposed gaps"; l. 94: "The `pivot` gap (found by X93's referee) is real and fixed (ACCEPTED); ... M172's referee's probes: `define`, ..." | X93 REVIEW "For other lanes" 1; M172 REVIEW 6b |
| 99-102 | M177's 7a and 8a under "Checker claims" (wrong or overstated) | Move to a separate line: "Limits found: 7a could not certify a point where the divisor's head vanishes mod M (a completeness gap found by M177's referee; fixed, E1); 8a certifies the stored matrix only (flagged by the lane; a tie check is needed before [fa81b4a3], M177 REVIEW ambiguity 1)." | M177 REVIEW headline; M177 `result.md` l. 122-125, 203 |
| 112-113 | "the compositions above the core are stated and proved" | "... stated and proved (`QS.N_of_inputs_of_flowBox`, `TStar4OfParts`; the registered wrapper `NOfInputsOfTopInputs` still awaits its one-line proof)" | `lean/QS/Proofs/NOfInputsOfTopInputs.lean` (`sorry`); X96 REVIEW |
| 84 | "(403 s, 51 GB)" | "(403 s, 49 GiB)" | M167 REVIEW verdicts 1-2 |
| 86-87 | "order-560 minors in 22-25 s each under 3 GB" | "order-560 minors in 22-25 s each, at most 3.3 GB (2.93 GB in five segments)" | M173 `result.md` l. 61-63; REVIEW, Relation |
| 61-62 | "forbids ... metaprograms and `sorry` outside `QS/Proofs/`, `QS/Lib/`" | "forbids `native_decide` and local instances, metaprograms outside `QS/Tests/`, and `sorry` in `QS/Defs/`, `QS/Statements/`, `QS/Data/`" | `lean/README.md` (Forbidden; The check 3) |
| 14 | "all reviewed FAITHFUL (a few after edits)" | "all reviewed (statements and definitions FAITHFUL, a few after edits; data reproduced from their generators)" | e.g. X95, X98, M169, X91 REVIEW_1 on data rows |
| 20 | "one format" | "one polynomial format (M169's `CPoly`; kind 8 stores M173's integer and packed rows)" | `lean/QS/Defs/CertMinor.lean` |
| 69 | "`swarm/M168/review/Equiv.lean`" | add "`swarm/X92/review/Equiv.lean`" (X92 ↔ X90; M168's file proves `QS.N ↔ QS.X92.N`) | `lean/STATEMENTS.md`, N row |
| 71, 76 | "M175: `GenuineRows` [9229f3d5] careful, rest light"; "Theorem A (X97, M169; light)" | "M175: `GenuineRows`, its definitions, three jet-row data files and two witnesses careful, rest light"; "Theorem A (X97 light; `CertA1` careful in the register, reviewed light)" | M175 REVIEW l. 3-6; `lean/STATEMENTS.md`; M169 REVIEW, Re-check §2 |
| 133 | Hierarchy row, "Open" | add `Multipoles`, `QuadrupoleIsC2` (both `sorry`, used by no discharge) | `lean/QS/Proofs/` |
| 135 | "witnesses of the place lemma are 400-600 lines" | "... 400-600 lines (the lane's estimate, M174 `result.md`; the referee: 'not small')" | M174 `result.md` l. 215-216; REVIEW §3 |
| 177-179 | "every file under `QS/` a module"; "... COMMON.md: ...; `letI` allowed in proofs"; "(M169 wrote and proved its own soundness statements by the orchestrator's brief; ...)" | "ORCH.md: statement and proof from different lanes (8 Dec; M169 deviated by the orchestrator's brief, and its careful review found its statements full-strength), Lean briefs are pointers; COMMON.md: Lean through `swarm/sw lean`, wait on the PID; `lean/README.md` (the user): every file under `QS/` a module (eb2daba), `letI` allowed in proofs (a2573ee)." | e3cf05c; LANES M169 row ("RULE DEVIATION"); `git show --stat a2573ee` |
| 180 | "parked M166-a, M151-a" | "added and parked M166-a; M151-a stays parked (7 Dec)" | `git show 5bf79a9:rounds/R19/LANES.md` |
| 183-184 | "For the merge: ..." | "Merged into the graph at the close (`rounds/R19/RESULTS_REVIEW.md` §1; snapshot `rounds/R19/STATUS.md`): new facts [61eecf32], [7a3db9fc], [e79475d4], [19a7fd1f], [cbd92fbd], [9311f53e], [4900edb6], [29da3975], [225e0b22], [e1fcfded]." | `git status knowledge/graph/` |

Checked and correct: the round's span and commits; the counts (189 rows = 31 + 26 + 132, all frozen; 53 without
`sorry`, 79 with: 74 statements and 5 witnesses; every per-layer count of the table); the seven inputs, two
compositions and five discharges; the grades and pointers of Sec. 1.1 not listed above (M163 verdicts 1, 2-3, 9-11;
M166 verdicts 1-2 and the 60 GB stops; M176 verdicts 1-9, M176-a); M171 REVIEW §3 item 4 and §5; the kernel-cost
grades of M167 and M173 (hash pitfall ACCEPTED, 167 s against 4.7 s); Sec. 1.3's M172, M173, M167, M174, M176, M170
and M166 items; R20's aim; the hand-off pointers of Sec. 2's table; observations 1 and 3-6; Sec. 4's agents and
history. Not corrected, as the record follows its sources: l. 145-146 ("the branch x_0 = 0 of `curve_ii_full`" is
M174 REVIEW §8's and M176 REVIEW's own phrase, though that certificate assumes delta != 0); l. 5 ("the merge
272597c" is LANES' "last merge commit", not a git merge).
