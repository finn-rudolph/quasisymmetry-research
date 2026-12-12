Last updated 2026-12-11 23:00 by the record's referee of round 20 (Claude Opus 5.5)

# Round 20 close: the record's referee

Checked: every change to `knowledge/graph/` since ccdc9cb (all uncommitted, the work of the graph merge), against
the 13 reviews changed since ccdc9cb (X103, X105, X106, X109, X111, X112, X113, X114, X116, X117, X118, X127, X128);
and every claim, grade and pointer of `rounds/R20/RESULTS.md` against LANES, JOBS, `proof_plan.md`, the lanes'
`result.md`/`NOTES.md`, the reviews, `git log ccdc9cb..944201d`, `lean/STATEMENTS.md` at ccdc9cb and 944201d, the
Lean trees at both commits and `rounds/R20/check_17e5eca.txt`. Part of the record check (counts, Lean trees, LANES,
JOBS) was delegated to a sub-agent and spot-checked by me; its scratch files are in my scratchpad, not in the
repository.

## 1. The graph merge

`swarm/sw facts check` after my corrections: 576 facts, 0 errors, 2 warnings (b5a0c4ca, dc6ef8d6 depend on the
superseded eb941ee0; both untouched since ccdc9cb). Every file cited as evidence in a changed fact is tracked in git.

| Fact | Change | Against the review |
|---|---|---|
| 29da3975 | new first entry, exact, ACCEPTED: (a) by X116, (b) and (c) by M176 Lemmas A and I | matches X116 REVIEW verdicts 1-5 and §4: δ ≠ 0, h_F arbitrary, J and V ≠ 0 unused; M176 REVIEW verdicts 3 and 4. The outline entry is kept and its note updated |
| b400eeac | Theorem B_N entry: accepted in outline → ACCEPTED | matches X116 REVIEW verdict 7 and §4: δ ≠ 0, every h_F; "Missing" deleted; Theorem B in general stays CLAIM. Footing 4900edb6, 29da3975, b3997828: all ACCEPTED |
| 58f63063 | fourth entry, exact, ACCEPTED: X128's germ form of the pole part | matches X128 REVIEW V1-V8 and §3, except the scope and two details: **corrected** (below) |
| 91338fc7 (new) | the Dx-carried log pole: `QS.scaledLogPole_rows` with w ≠ 0; exact, ACCEPTED | matches X127 REVIEW §3.1 (ACCEPTED), §3.3, §6. The statement matches the Lean lemma (`lean/QS/Proofs/NoLogPoleTX.lean` l. 29-35). The review proposed new evidence for 0e11e0c0 (i); the merge made it a fact with its own, narrower statement and links to it from 0e11e0c0. The content and the grade are the same; accepted as is |
| b3997828 | Lean entry, level proved, grade none, with `covers` | matches X109 REVIEW §4, §5 and the evidence line. The `covers` follows §5's verdict: not P, not C's recursion or Lemma C1, not T (ii)-(iii). The note gives the reason for grade none. The clause E gap is a body note with no status change: the statement is true (§4) |
| bdd41e7f (new, open) | cell (ii) on germs at δ = 0 | X116 REVIEW open question 1; `review/own_fan_nodl.txt` |
| 9650e2df (new, open) | realizability of the pole cells by germs | X128 REVIEW open question 2 |
| 0e11e0c0, 4900edb6, 5dc10038, 0d40f6e8, beca9ab9 | body notes | match their sources: X116 verdict 7; X127 §6; X111's evidence line and §4; X111 §3.1, §4.2; X112 §5, §8 |
| a221f893 | body note on the Lean proof, not an evidence entry | quotes 17e5eca's commit message, job 32663958 and the evidence lines of X103, X109, X111, X112 and X127, and claims no grade. Correct. The job's output is `rounds/R20/cluster_out/X138_check/check_32663958.txt`: at 637b618 `QS.N.proof` still listed `CurveNoPoleI`-`III` and `no_threefold_over_position_surface` |
| 664491e9 (new tool, open, external) | Lean v4.36.0, Mathlib v4.36.0, `lean/check.sh` | correct against `lean/lean-toolchain`, `lake-manifest.json` and `lean/README.md` (The check) |
| `layout.toml` | the four new ids | correct |

No review proposal that the graph needs was left out:
- X105, X106, X114 and X118 say "no graph change".
- X103, X113 and X117 propose none.
- X116's open question 2 was answered by X128.
- X128's open question 1 (one Lean evaluator for both formats) is a tooling question. It is moot, because both fans
  were formalized directly.

**Corrections I made in 58f63063** (fourth entry and body; `updated` set to this review):

1. `covers`: "the pole part at h_F != 0 ..." → "the pole part at delta h_F != 0 ...". X128 REVIEW V1 states the result
   for δ·h_F ≠ 0. V8 says δ ≠ 0 is needed by `GermCellII.of_field` and by the three δP/2 exclusions.
2. `note`: "M158's two type-(iii) cancellation pieces at (1, 1, gamma < 1, 1)" → "the brief's two type-(iii) pieces
   where a quadrupole cancels outside M158's seven cancellation cells, (1, 1, gamma < 1, 1) and its mirror".
   - The pieces come from the X128 brief writer's chart M4 (`swarm/X128/BRIEF.md` l. 100-103 and l. 182-183: "a
     quadrupole can cancel outside M158's seven cancellation cells").
   - X128 REVIEW §3 calls them "the brief's two type-(iii) pieces".
3. Body: "in X116's format" → "in X116's format extended by affine-hull witnesses and guarded divide/solve/scale
   steps (X128 REVIEW §4, §6)". I also added "(and delta != 0)" after "h_F != 0" in the same sentence.

Not changed, because it predates ccdc9cb: the third entry of 58f63063 (M158) has the same `covers` without δ ≠ 0,
which M158 REVIEW verdict 1 requires ("delta != 0 and w_0 h_F != 0"). The next merge should add "delta" there.

## 2. Corrections the record needs (`rounds/R20/RESULTS.md`)

Line numbers are those of the file as the record agent left it.

1. **l. 10.** "(its commit message)" → "(its commit message; the full output is `rounds/R20/check_17e5eca.txt`)". The
   file must be committed with the close.
2. **l. 33-34.** "The 1,627 draft rows are certificate data of the proof lanes; they feed only proofs" → "The 1,627
   draft rows are the proof lanes' generated data (1,625 files in `QS/Data/`, 1,428 of them X134's replays) and two
   definition files (X103's `QS/Defs/JetExpressions`, X125's `QS/Defs/CollisionHorner`); they feed only proofs". The
   first sentence holds: the 865 frozen files at 944201d have 1,431 imports, of frozen rows (1,350) and Mathlib (81)
   only.
3. **l. 41-42.** "the orchestrator deleted the affected files (JOBS 12-11 14:35)" → "the orchestrator deleted the
   four affected traces in `lean_X134f`, replaced `lean_X138`'s 9,846 shared traces by private copies, and made the
   check job refuse to start on a shared trace (JOBS 12-11 14:35)".
4. **l. 59 (table).** "Place lemma (ten clauses, four witnesses)" → "Place lemma (ten statements, four witnesses)".
   The ten Lean statements are Lemma 0 and clauses E, S, G, R, F, the first sentence of C and part (i) of T (X109
   REVIEW §5). They are not ten clauses, and P has no Lean form.
5. **l. 86.** After "(N) does not need it" add "[bdd41e7f]". The graph merge made it an open fact.
6. **l. 104.** "X127 added w ≠ 0, which the frozen caller supplies" → "X127 added w ≠ 0, which its only caller,
   `NoLogPoleTX.proof`, supplies (kernel-checked)". The caller is the proof of a frozen statement, not a frozen file
   (X127 REVIEW §3.3).
7. **Sec. 1.2 (missing result).** Add a bullet. X127's weighted minimum is a refereed new proof on (N)'s route that
   entered the graph as a new fact. Proposed text: "**The Dx-carried log pole: ACCEPTED** (X127 REVIEW §3.1). One
   root-free weighted minimum over the value group, in the frozen chart's rows R₀, R₁, R₃, replaces X84's
   trace-difference layers, tame extension and raw-row dictionary. X129 formalized it (`NoLogPoleTX`); [91338fc7]."
8. **l. 121-122 (Sec. 2 item 3).** "whether and how it records the Lean proof is the orchestrator's call" → "the
   graph merge recorded the Lean proof as a note in its body, not as an evidence entry (no review grades it), and
   added Lean with Mathlib and `lean/check.sh` as an external tool [664491e9]".
9. **l. 123-125 (Sec. 2 item 4).** "the Lean routes of Sec. 3 item 1, whose texts (`result.md`) have no referee" →
   "the Lean routes of Sec. 3 item 1, whose texts (`result.md`) mostly have no referee". The exceptions:
   - X109's clause E and X127's weighted minimum were accepted (X109 REVIEW §4; X127 REVIEW §3.1).
   - The departures of X111, X113 and X117 were read as sound replacements (§4 of each review).
10. **l. 139-141 (Sec. 3 item 1).** "as written mathematics none has a referee" is false for X109. Its REVIEW §4
    says: "as a replacement for it I accept it"; the record's own §1.3 says the same. Replace with "as written
    mathematics only X109's clause E argument has a referee (X109 REVIEW §4); the others have none". If item 7 is
    adopted, also add X127 to the list ("X127 (X84's trace-difference layers and tame extension → one root-free
    weighted minimum, ACCEPTED, X127 REVIEW §3.1)") and change the sentence to "only X109's clause E and X127's
    weighted minimum have a referee".
11. **l. 152-153 (Sec. 3 item 3).** "X125: 156 GB per row on the cluster became local checks within 6 GB" → "X125:
    one row alone took 156 GB on the cluster (row 23; the parallel build exhausted 256 GB); sparse and Horner
    certificates replaced that route with local checks within 6 GB (`swarm/X125/result.md`)". Only one row was
    measured at 156 GB.
12. **l. 159-163 (Sec. 3 item 5).**
    - The list of lanes whose sync failed on a read-only Git index is incomplete. Their own `NOTES.md` or `result.md`
      say so for: X102, X104, X105, X108, X111, X115, X116, X120, X126, X127, X128, X129, X132.
    - The module-path clash was found at X130's merge (00e2bff renamed it before the merge 24ab139), not in the axioms
      step. Only the two name clashes came from the axioms step (f85639f, ed19bf9). Correct text: "Clashes between
      lanes surfaced only on swarm: a module path at X130's merge (X129/X130, 00e2bff) and declaration names in the
      axioms step (X130/X131, X130/X132)."
    - The scratch quota filled three times, not two: JOBS 12-11 04:25, 12:15 ("Disk quota exceeded" creating
      `lean_X139`) and 19:25. Only 19:25 names the file count; 04:25 names the 1 TB quota.
13. **l. 168-169 (Sec. 4).** "from 11 Dec 23:00 (01f6b0d)" → "from 11 Dec 23:00 (the user; 01f6b0d, 22:29)". The
    commit is at 22:29.
14. **l. 175-177 (Sec. 4, For the graph merge).** This list misses inputs the merge used and miscounts others.
    Replace with: "the reviews' graph proposals:
    - X116 REVIEW §4 ([29da3975](a), [b400eeac]) and open question 1 ([bdd41e7f]);
    - X128 REVIEW §3 ([58f63063]) and open question 2 ([9650e2df]);
    - X127 REVIEW §6 (0e11e0c0 (i), entered as the new fact [91338fc7]);
    - X109 REVIEW §4-5 ([b3997828], M152 §1);
    - the evidence lines of X103, X109, X111, X112 and X127 (notes in [a221f893], [4900edb6], [beca9ab9],
      [0d40f6e8], [b400eeac], [29da3975]).

    X105, X106, X114 and X118 propose no graph change. X106's and X118's 'For other lanes and the graph' sections are
    notes for the users of [fa81b4a3], [0e11e0c0] and [5d4db2d5]. Merged: the graph merge's table; checked and
    corrected in `rounds/R20/RESULTS_REVIEW.md`; snapshot `rounds/R20/STATUS.md`."

## 3. Checked and correct

Every other claim holds. Its source:

| Claim | Source |
|---|---|
| Dates | ccdc9cb 12-09 21:17, 17e5eca 12-11 22:29, 944201d 12-11 22:31; lanes from 10 Dec 14:01 |
| 39 Codex lanes, 13 reviews | LANES; `rules/ORCH.md` l. 101 |
| Check counts | 2,492 rows, 865 frozen; 105,992 declarations; `sorry` only in `GenuineRows`, `Multipoles`, `QuadrupoleIsC2` |
| 79 proof files with `sorry` at the start | 79 of 147 in `QS/Proofs`, 0 in `QS/Lib`; also `proof_plan.md` l. 8 |
| Rows frozen in the round | 189 → 865: 676 = 1 (X105) + 10 (X114) + 665 (X106/X118: 250 + 410 + 5) |
| Line counts | 6,681 → 212,699 in `QS/Proofs` + `QS/Lib`; 91,707 → 1,342,130 in `QS/Data` |
| Copied modules; local rebuild | the copied modules and the local rebuild at 17e5eca (JOBS 22:55) |
| Cluster check 32663958 | at 637b618; the merges of X135, X136, X137 and X139 are not its ancestors |
| Comparator | not run; no `comparator.json`; deferred by the user (8c4d9a7) |
| Weyl's lemma, Boozer form | `lean/statements/N.md` l. 46; 39a2ae9 |
| The table of layers | lanes and reviews |
| Kinds and the `QZero` witness | kinds 9 and 13, 15 and 16, 10's mixed mode; X119's helical witness |
| Formalization times | X122 48 min, X131 55 min |
| Reviews quoted in Secs. 1.2-1.3 | X116 verdicts 1, 6, 7 and §§4, 5, 7; X128 V1, V2, V8 and §§3, 5, 6; X109 §§4-5; X106 and X118 verdicts; X113 §0; X112 §4 |
| Lean-route replacements | each lane's `result.md` (Sec. 3 item 1, except its referee sentence) |
| Rows and hypotheses used | Sec. 3 item 2, including R₃ = `R3_H04`, which is not among (T*_3)'s rows 0-8 [bb93df15] |
| Memory figures | X134 (60.9 GB; over 256 GiB); cabecdd |
| Codex limit | 09:30-10:46 (a624568, 9bd0580) |
| Rules and decisions | 1a3c88e, 73c9a40, ea32b8d, 6ccd48a |
| 10.5 GB for `Hierarchy` | `swarm/X123/result.md` l. 16 (10,533,800 KiB) |

## 4. For the orchestrator

- `rounds/R20/check_17e5eca.txt` is cited above (and by item 1), but it is not yet in git.
- 58f63063's M158 entry needs "delta" in its `covers` (Sec. 1).
- Two draft definition files under `QS/Defs/` (`JetExpressions`, `CollisionHorner`) have draft rows in the register.
  Nothing frozen imports them. Whether `QS/Defs/` may hold unfrozen files is a rule question for the user.
