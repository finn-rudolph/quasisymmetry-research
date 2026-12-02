Last updated 2026-12-01 22:28 by the referee of round 13's record (Claude Opus 5.5)

# Review of the close of rounds 12 and 13: the graph merge and `rounds/R13/RESULTS.md`

Read: `rules/COMMON.md`, `REFEREE.md`, `rules/close/*.md`, `knowledge/graph/README.md`; `RESULTS.md` (file of 1 Dec
21:39; its header says 22:30); the merge's changes (`git diff -- knowledge/graph/`, 142 new and 38 edited facts, base 7f3423a), with a
snapshot of the graph as the merge left it. Six forks of this referee checked every changed fact against the verdict
it quotes, read in the reviews themselves, split by source:
- the geometric route at W != 0: M126, X60, X63 and the (N) questions;
- the degenerate-axis system: X59 (both reviews), X61, X62;
- the jet route: M112 (with its AXREPRO addendum), M115, M119, M120, M122, M123, M124, M93;
- M117's list `swarm/M117/RESULTS_NOT_IN_GRAPH.md`, items A1-A13, A17-A23 (`swarm/ORCH/referee_round2.md`,
  `referee_round3.md`, `reports/*.tex`, P1's referee log);
- M117's items A14-A16, A24 (round-3 near-axis results, Q6 exceptional data);
- M117's items B1-B20, A25 (rounds 8-11).

Each fork also checked the record's lines on its sources and the completeness of the reviews' proposed facts. I
checked every graph edit they made against the snapshot (one more correction followed) and made the edits they could
not (new facts, other files). M123's CONES addendum, appended to `swarm/M123/REVIEW.md` during this check, belongs to
the next merge. No computation was rerun.

## Verdict

The merge is sound in its architecture: every quote resolves, the statuses follow the README's rules, and the new
homes (N) [2f15dd88], (N_sigma) [7f470209], (ii-a) at finite stages [97361f4f] are right. It needed about 80
corrections, most of them small (quotes made verbatim, `covers`, edges, notes).

These go beyond wording:
- **Two wrong statements, restated.**
  - 5423d701 (L4) said T vanishes for every field with a flux label; T vanishes wherever a weak quasisymmetry
    exists. The garble came from M117's list (item A22).
  - 232385f4 (X61) gave case A's search region for cases A and B.
- **One wrong supersession, undone.** 2e5d241d does not restate 796115d9: two families were tested in the Boozer form
  only.
- **Grades.**
  - Two lowered by the footing rule: 573bc8d2 (in outline -> CLAIM) and e58c2c58.
  - Three lowered where the verdict itself reads a needed step in outline: 05e4f39e's X22 entry, 08c1c707, and
    c3b390af's X23 entry.
  - Round-1 results now carry P1's grades (`swarm/P1/NOTES.md`), instead of "none" from `reports/quasisymmetry.tex`.
- **Broken references.** Square brackets in a title break every `[[id|title]]` reference silently. Two such titles
  are fixed: 0ef8be38, and fa116202, which the check itself had used. The check does not catch this.
- **One misread result.** M37's Prop. T test moved from af717400 to 1da07e86. It is a pointwise test for extension to
  stage 10, not a statement about curves.

The record is a good account of the two rounds. It needs:
- the new fact ids;
- one wrong claim fixed: "an open subset of D_ell, which no exact method reaches" (fc3ae9bc is exact off Z);
- CERT21D's state (running at 21:45);
- a few verdict and section pointers;
- some scope qualifiers: case A versus the non-symmetric sector of the limit system; X59 R2's conditional stop;
  the X60 open question 5 reading.

`swarm/sw facts check`: 392 facts, 0 errors, 1 warning (0e3b3ff8 assumes the refuted accd84a5; there before this
round).

## The orchestrator's judgement calls

1. **344bb284 and 1de2d8ff are partial, though M119 and M123 wrote "stays open".** Kept.
   - Each has an exact | ACCEPTED entry with `covers`: (0, 1, 1) over Q, complex jets included (M119 v6), and the
     line (3, -7, t) (M123 v2). By the README, `open` must have no such entry.
   - In the reviews "stays open" means "not proved as a whole", which "partial" says.
   - Optional: a part fact "(AX)(i) at stage 10 on the line (3, -7, t) (M123)", with 1de2d8ff's M123 v2 entry.
     README: a line with its own verdict is a part fact.
2. **Footing grades.**
   - **b353ee87, in outline: right.** M23 Lemma 4 uses the flow of M23 Thm 3, which is accepted in outline.
   - **1c5c866f, in outline: right, but the note gave the wrong reason.** It named X28, which conflicted with
     e9ddaa30. The statement contains M23 Thm 7 and X31's H = 0 characterisation, both in outline in their own
     verdicts. The note is rewritten.
   - **60a25b24 (CLAIM level, grade ACCEPTED).**
     - Right for the validated zeros: X1's and X14's verdicts say "ACCEPTED as computer-assisted proofs (CLAIM level
       by the protocol)".
     - The X14 entry also covered the prolongation-singularity lemma, which X14 grades in outline. That part is now
       its own entry (proved | accepted in outline, with covers), so the status is partial.
   - **Round-1 results graded "none": wrong source.**
     - P1, the round-1 referee lane, kept a graded log (`swarm/P1/NOTES.md`, R14-R32). c8f41894, edee85c6, fc1ac294
       (C2 and C1), 88a3983a and 2e5d241d's López entry now cite it as ACCEPTED.
     - bde114cd and 20072a76 keep "none": P1's word there is "correct", and the notes quote it.
   - **c1cb1dc8 matches S1 v13** (CLAIM, 6 random points per image plane, 65521).
     - The note now quotes the referee's objection ("Enough for its purpose ...; no graph fact").
     - It also records the user's decision. That decision covers M117's whole list; it is written in
       `rounds/R13/LANES.md` ("Open items carried over") and `swarm/ORCH/WORKING_MEM.md` (28 Nov).
3. **The hierarchy 71997388 > 97361f4f > 7be14893 > {dfb7c033, 1656a3b7, c7ef351f}: right.**
   - The stage-15 parts imply stage 17 by truncation (X40 v13).
   - 97361f4f is partial through its parts only.
   - 7be14893 has only a CLAIM entry, and CERT21D is in its `missing`. M120's two sub-family results (v4, v6) are
     notes, not parts.
   - Corrected: 30948700 (container form) assumed f55883cb, the stage-10 statement. Its hypothesis is "the first
     target at some finite stage", so it now assumes 97361f4f (M120 addendum, "What it means" 2; as c288533e
     assumes 71997388).
4. **X59 REVIEW_2's fact 13 on 379126e2: the right place.**
   - Fact 13 is a sample of this fact's first clause, which is X62's fact 16.
   - No `supersedes`: fact 13 never was a fact.
   - Corrected `covers`: the C_4 / no-solution test ran at 3 sampled constants. The 7 points of v11 are the
     fibre-dimension test.
   - The note now says that fact 13 is superseded by this fact and 409e2084 (X62, Important).
   - X62's referee's own mod-p runs: grade CLAIM -> none, since the review gives them no grade.
5. **db986b4a carries "level 2, no QS input"**: in the title, the statement ("with level-2 data") and the body (X63
   v6, Errors 1). No change.
6. **The degenerate-axis constants under stellarator symmetry: the reading holds, checked from M126's text.**
   - Scaling (T), `swarm/M126/lane/result.md` l. 1469: a_F = eps^2 omega_F, a_G = eps^4 omega_G, b_FG = eps^6 l_FG.
   - Prop. 7.10, l. 1572: delta_1 = 2 a_F a_G + b_FG. Prop. 7.12, l. 1680: delta_1 = eps^2 d_FG.
   - So d_FG is the rescaled limit of 2 omega_F omega_G + l_FG, not of l_FG alone; the X59 referee's wording is
     imprecise.
   - M126 Lemma 7.1 (ACCEPTED, v11) shows that sigma reverses omega_G and l_FG, and that a symmetric germ has
     omega_G = l_FG = 0. Hence a_G = d_FG = 0, exactly.
   - a385a5cf and every "stellarator-symmetric limit" stand. a385a5cf's note now says this, with the line numbers.

## Graph corrections made

Every file below has `updated = "... by the record's referee of round 13's close"`. Old -> new; verdict in brackets.

### New facts (restatements)

- **3d5d4760** "Weak QS forces T = 0; on the rank-two stratum it is the scalar equation T = 0 (L4 Lemma 1)".
  - Supersedes 5423d701, now `superseded` with a pointer.
  - The old statement said "T vanishes for fields with a flux label". L4 Lemma 1 (b), "if": T = 0 wherever a weak
    quasisymmetry u != 0 exists, so it is a necessary test needing no flux label (old K30).
  - Evidence: as before (referee_round2 L4, ACCEPTED).
- **e113248d** "... no closed non-circular solution in bounded searches of cases A and B (X61)".
  - Supersedes 232385f4.
  - The old statement gave verdict 5's "Region (A)" as the region of both cases. Case B's records are different:
    periods 0.289-6.119, d_GG roughly in (-1924, 485) (X61 `lane/result.md` l. 104).
  - Smallest ranges per v5: 0.135 (A), 0.038 (B). CLAIM. a385a5cf points to it.

### Status

- **796115d9**: superseded -> open.
- **2e5d241d**: `supersedes` removed; open -> partial (López's part, P1 R32). Landreman's sheared family and the second
  family of Issan et al. were tested in the Boozer form only. The two facts point to each other.
- **60a25b24**: open -> partial (judgement call 2).
- **21721278**: open -> partial. The exact entry with `covers` (the two families solve the first equation) has grade
  none with a note.

### Grades and levels

- **573bc8d2**: grade accepted in outline -> CLAIM, by footing: M101 v10's reading rests on the rank-28 count
  00532e3d, which is CLAIM (M92 v4). Retitled ("Real" dropped: M101 v10 does not restrict to real arcs); the layout
  comment and 00532e3d's reference are updated.
- **e58c2c58**: ACCEPTED -> in outline. X23's spatial propagation lemma is graded "ACCEPTED in outline" in the same
  verdict.
- **05e4f39e** (X22 entry) and **08c1c707**: ACCEPTED -> in outline. The verdicts read "ACCEPTED (geometry read in
  outline; ranks reproduced)" and "ACCEPTED (certificate reproduced; the 26-dim tail upper bound read in outline)".
  The step read in outline is needed for the statement as entered (X24's minors are rank certificates only with the
  tail bound, X24 result item 4).
- **c3b390af** (X23 entry): ACCEPTED -> in outline. The gcd (d^2 + 1)^2 is over Q only by the degree-preservation
  argument, read in outline.
- **c8f41894, edee85c6, fc1ac294** (two entries), **88a3983a**, and **2e5d241d**'s López entry: none -> ACCEPTED
  (P1 R17, R31, R26 and R28, R30, R32).
- **0028700e** ((S0)):
  - the 20-slice entry: none -> CLAIM (M26's verdict);
  - the duplicate entry from `reports/guide.tex` removed;
  - note: jobs 29337732-35 ended without an answer.
- **e9425eaf**: the referee_round3 M31 and M54 v5 entries: CLAIM -> none. They are the referee's own computation and
  a control, with no grade word. The M41 v5 entry stays CLAIM. Body: "M54 verdict 3" -> "verdict 2".
- **30c53de1, 920606a2** (tools): ACCEPTED -> none. README Tools rule: a tool rerun inside an ACCEPTED result is
  graded none. M123 v10 calls them "tools, not results".
- **379126e2**: the X62 referee's mod-p entry, CLAIM -> none.
- **4bdb6ed3**: level proved -> exact. The a_G = 0 conic part uses X59's flux (5) [7ea4274c], which is exact.
- **0b48df7e**: the separate exact | ACCEPTED entry for Props 7.12(b), 7.14, 7.15 is removed. Those propositions are
  inputs, not a part of the statement, and v21 grades Thm 12 in outline as a whole. They are now in the in-outline
  entry, quoting v21 and v18.
- **2e5d241d**: Issan et al.'s N-period entry, level numerical -> CLAIM (an exact but unrefereed hand argument).

### Scope, `covers`, misplaced evidence

- **af717400**: the referee_round3 M37 entry is removed.
  - Prop. T is a pointwise test for extending a stage-L jet to stage L + 1 (M37 `theorem.md` Sec. 3), not a
    statement about curves.
  - It now sits on **1da07e86** as stage-10 evidence: 44 jets, none extends, float, CLAIM.
- **1da07e86**: the M66 v7 entry covers 21 Y' jets with (P, u11) != 0, not 25.
- **c471f228**: both `covers` corrected.
  - First entry: M69's six lines, 8 (line, prime) pairs.
  - Second entry: fresh sections, regular at 20 of 60 pairs (M102 v1-2, Errors 1-2).
- **58720bc9**: `covers` added (one random point per prime).
- **73f54d5f** (M31 entry): `covers` -> 150 random rational points (h0, g0, s0).
- **3e52eddd**: `covers` restricted to mode 2; the quote no longer joins two bullets.
- **a385a5cf**: the second entry covers the covariance only.
- **10050c5f, cdcb867a**: their scope (M87 v3; M75 `result.md` Sec. 2.5) is now in the notes.
- **999338b7**: the note gives X31 V2's further hypotheses (b2 = u^2/2, the gauge, stellarator parity).
- **232385f4**: superseded (above).

### Edges and retitles

- **30948700**: `assumes` f55883cb -> 97361f4f (judgement call 3).
- **`depends_on` added:**
  - 355c98bb, 4bdb6ed3: + 7ea4274c.
  - 642cf922: + bc616f4f, 909e4afc, 18c10092. REVIEW_2 v8's proof uses turn 1 and analyticity at stops.
  - 71150cf1: + bbc9d5c5 (M115 v7).
  - 344bb284 (M119 entry): + 3ba63c5c.
  - f8db61a8: + fc3ae9bc.
  - 5adf6cb4: + qexp, Singular.
  - cd4226b7: + M41's census engines.
  - 2e5d241d: + 91e264cc, fc1ac294.
- **Retitled:**
  - **0ef8be38**: "... are [Phi]_(L-4) = 0 ..." -> "... are the Taylor coefficients of Phi (M19 Lemma 1)". The stale
    link in b4e9106f, which `check` did not catch, is fixed.
  - **fa116202**: "core[14] = (2h0 - g0) core[2]" -> "row 14 = (2h0 - g0) times row 2". A fork's new reference in
    d3987f71 rendered raw.
  - **c8f41894**: "B.grad|B| = 0", which is C3's hypothesis.

### Quotes made verbatim or re-pointed

64f35a61, bb2e13e1, 2a6a2474 (M124's quote was a paraphrase; it is now R2-R6, R8 verbatim, with R1's holes, Errors 2
and R7 CLAIM in the notes), c0905ea4, f8db61a8, 84837dc3, 7be14893, 920606a2, 3e52eddd. Re-pointed:
- 73b13114: the source file is `quasisymmetry.tex`, "Classes excluded numerically";
- dbf359bd: the P2 item is I4, not I3;
- 7ea4274c: + X59 v6;
- b950f2bd: + X60 v5;
- 379126e2: #2-5 -> #2-6.

### Notes and bodies (no grade change)

- **6493f896**: near circles, (N) is proved under the hypotheses of bebcf961 and 58c23834, both in outline. The merge's
  text implied 58c23834 was fully proved.
- **2f15dd88** `missing`: noncircular spherical curves, not "spheres, planes". The planar case needs a sextupole bound
  and is in outline. The limit route is now worded as in X63.
- **545314ce, ec46046f, 7fe43306, bb2e13e1, 9379e94a**: level exact where the reviews propose "proved". The README's
  level propagation forces it; the notes say so.
- **4b1dee36** (Q8) `missing` and body: near the circle only for bounded frequency content and multipoles, in outline;
  thin tubes 9ff16166.
- **7e947c5b** `missing`: case A is the only stellarator-symmetric case without a proof. The non-symmetric sector
  (a_F, a_G) != 0 is open apart from special classes (X62, "What it answers").
- **15799ba1**: "mirror-symmetric curves" -> "... with E constant" (X59 item 4).
- **Other notes:**
  - 1c5c866f (footing reason; M23's closed examples already fail fourth order);
  - e9ddaa30 (the direct E2 check is exact at one rational point, symbolic in nu and A);
  - cfe5763e (`files`: `vacuum_reduction.md`, not `circular_theorem.md`);
  - 05e4f39e (`missing`: only the zero-base-strain direction);
  - f67de93b (X25/X26 pointers; X23's open classes);
  - 7a162f01 ("C != 0" means on the axis; X10 Thm 3 covers c(0) = 0);
  - f362d280 (non-isodynamic hypothesis);
  - b3921fdc, bde114cd, 20072a76;
  - 71150cf1 (the 1554 points are mod 32003);
  - 3ba63c5c (h0 = 0: the raw equations are valid, the numerators are not);
  - fc3ae9bc (the membership test);
  - dfb7c033 (two engines, three runs);
  - ee476e90 (CONES 65519 is a job log; its check is next round's);
  - d3987f71 (core[13], [14], [18] exact by fa116202);
  - 0028700e.

## Graph corrections proposed, not made

- **9ff16166** (optional restatement): "equivalently Thm 12 without its frequency hypothesis" follows M126 open
  question 3. But Thm 12 without the frequency bound keeps the multipole bound M; X59 open question 5 is that
  separate question. Proposed:
  - restate 9ff16166 as "[bebcf961] without the tube bound, i.e. [0b48df7e] without both its frequency hypothesis and
    its multipole bound M";
  - open X59 open question 5 as its own fact.
- **999338b7, cdcb867a, fa116202** (optional restatements):
  - 999338b7 with X31 V2's hypotheses;
  - cdcb867a with "normal coordinates -> 0, (h0, g0) in a compact part of X41's chart";
  - fa116202: "a curve" only on a line of parameters.
  - Each statement follows its verdict's wording, and the notes now carry the scope.
- **New open questions (optional; precise in their reviews, none needed for the main line):**
  - M126 open question 4: near a stellarator-symmetric Killing jet, is every QS germ Killing? The second-order cone is
    exactly T K_12 (Remark 7.4), so only curves tangent to the Killing family remain; a third-order computation
    decides them.
  - M126 open question 5: a C^k or analytic neighbourhood of c grad(phi), or of chi0 = phi + f, f = O(dist^3), free
    of (N)-pairs, without an analytic family.
  - M126 open question 6: Thm 8' at every axisymmetric field with a nondegenerate X-point circle (three samples,
    v16 remark (vi), CLAIM).
  - X60 open question 2 (its referee's resume question): at closed references whose limiting curve of metrics lies
    on a hyperbolic geodesic, do (11) or h_F > 0 hold for H^4-nearby level-3/4 solutions with W -> 0 and no
    sextupole bound?
  - The case-A finite-type test (X61 open question 1 = X62 open question 1): at a_G = d_FG = 0, a_F != 0, I = 0, do
    the even Taylor coefficients of Re(Phat) + 4 a_FFF at a symmetry section (x = m = b' = 0) have a common zero with
    r w != 0 at generic constants?
- **Round-2 results never in the graph (outside M117's list), each ACCEPTED in `swarm/ORCH/referee_round2.md`:**
  - L1: in Clebsch-time coordinates (psi, alpha, t), a weak quasisymmetry exists iff |B| = f(psi, t + K(psi,
    alpha)), u = -d_alpha + K_alpha d_t (91e264cc could depend on it);
  - L4 Lemma 3: no vacuum field with a Euclidean symmetry has nested tori with dense lines around a closed curve;
  - L4 V2/V3: a weakly QS vacuum field with nested tori around a regular closed axis has C = c(psi), not
    identically 0 near the axis, and every adapted 8-jet lies in Z (a transfer resting on P1's Theorem A).
- **Optional single facts from referee_round3, now only in bodies:** X16 Theorem 5 (ACCEPTED), X10 Theorem 6 /
  Corollary 7 (in outline), M18 Proposition 4 (ACCEPTED, computer-assisted), M75 v8 (bounded backgrounds end over
  Gamma11; ACCEPTED as an argument, relative to route 1).
- **383be15b** (before this round): its title "D[1,1,0] ..." has brackets, so the reference to it in d3987f71 renders
  raw.

## Corrections to RESULTS.md

Line numbers of the file of 21:39; old -> new.

1. **l. 15-16.**
   - Old: "its exact certificate (CERT21D) is on the cluster, state unknown."
   - New: "its exact certificate (CERT21D, 31130767) was running at 1 Dec 21:45 (25 h 52 of 48 h;
     `swarm/ORCH/WORKING_MEM.md`, ba53b1a)."
   - Also in the table, l. 79: "cluster unread since" is out of date.
2. **l. 16-17 (wrong).**
   - Old: "If it passes, Theorem 1 needs only (i), on an open subset of D_ell, which no exact method reaches."
   - New: "If it passes, Theorem 1 needs only (i) (over pi(E_T(R)) [30948700]), and (i) is exact off an implicit closed
     set Z [fc3ae9bc]. What remains are the real points of Z in D_ell, which exact methods reach only on lines and at
     points."
   - Source: 73f54d5f's `missing`; M119, "What it answers"; M120 addendum, "What it means" 2.
3. **l. 19.** "the limit's mechanics does not exist at W != 0" -> "the limit's mechanics does not lift to W != 0 (X63
   v1-3)".
4. **l. 20.**
   - Old: "the referees of X59, X62 and X63 recommend stopping"
   - New: "the referees of X62 and X63 recommend stopping, as does X59's second referee once a_F = a_G = 0 is closed
     (which X62 did)"
   - Source: X59 R2, "Progress or patchwork?" and Next steps; X62, Important.
5. **l. 27-28.** "re-derived in about 90 minutes" -> "re-derived in two hours or less". The 90 minutes are M119's
   experiment; M112's was cut off by its memory cap.
6. **l. 29-31.** Cite the facts: [dfb7c033] (M112 addendum v4-5); "(M115 v6-7 [71150cf1, bbc9d5c5, 074c2da5],
   ACCEPTED)"; "(M119 v2-6 [f8db61a8, 344bb284, fc3ae9bc], ACCEPTED)".
7. **l. 34-37.** Cite the facts:
   - (ii-a): h0 = 0 [1656a3b7]; the two lines [c7ef351f]; the two sub-families in [7be14893]'s notes;
   - (i): eight rays [5be0037f], the affine lines [7773d0ac, 0ffe66e9, 1de2d8ff], stage 17 [84837dc3];
   - grading: [dde531f1]; tools: [30c53de1, 920606a2].
8. **l. 38-40.**
   - Old: "Two parameters are out of reach in this form: an exact plane would need ... and the universal (ii-a)
     identity exists mod one prime first at degree 21, three above the lines (M120 addendum, CLAIM)."
   - New: "Two parameters: for (i) an exact plane would need Macaulay matrices of about 200k x 200k (M123, 'Short
     answer'; an estimate), out of reach in this form; for (ii-a) the universal identity exists mod one prime first at
     degree 21, three above the lines (M120 addendum, CLAIM [7be14893]), and CERT21D is its exact certificate."
9. **l. 41.**
   - Old: "Wrong: M121's premise of no grading (dropped before launch; M123, 'Premise check')"
   - New: "Wrong: M123's brief premise 'no grading', taken from M121's first test. It holds only for the raw system
     without a homogenising variable, and M121's own premise remains true (M123, 'What it answers', premise check;
     Errors 5)."
   - "Premise check" is a bold item inside "What it answers", not a section.
10. **l. 42.** "the expectation that the universal identity sits at the line degree 18 (M120 v11)" -> "the universal
    identity at the line degree 18: mod p there is none at 18-20 (M120 v11, CLAIM), and it first exists at 21
    (addendum, CLAIM)".
11. **l. 47-48.** "The target is (N)" -> "The target is (N) [2f15dd88]"; "(N_sigma) is that of" -> "(N_sigma)
    [7f470209] is that of".
12. **l. 50-54.**
    - "(N) on open classes" -> "(N) and (N_sigma) on open classes", since Thm 7 is (N_sigma).
    - Add the ids: Thm 5 [07a01a20], Thm 6 [5c076437], Thm 7 [fca6d7dc], Thm 8' [eb26a91d], Thm 13 [bebcf961], X60
      [545314ce].
13. **l. 55-57.** "(v6)" -> "(v6; section 'The loop identity', (1))". Add [1120cdc4] after "v2", [4e61c220] after
    (S4.1), [7f4c1a9f] after "v9", [da2ce361] after "(R4)".
14. **l. 59-61.**
    - After "is a circle (X62 v7, ACCEPTED" add "[409e2084]". After "(X59 v6" add "[bc616f4f]". After "(X59 R2 v8; X62
      v2" add "[642cf922, 379126e2]".
    - "(X59 fact 8, numerical)" -> "(X59 fact 8 [21721278]: the referee's families solve it exactly; their closure is
      numerical)".
15. **l. 61-63.**
    - Old: "Open: the stellarator-symmetric limit a_G = d_FG = 0, a_F != 0, where ..."
    - New: "Open: (a_F, a_G) != 0 apart from special classes [7e947c5b] (X62, 'What it answers'; ellipse images and
      spheres are circles for all seven constants, X62 v15, v12 [4bdb6ed3, 59fe5345]), in particular the
      stellarator-symmetric limit a_G = d_FG = 0, a_F != 0 [a385a5cf], where ..."
    - Add [15ea52c8] after "(X61 v3" and [e113248d] after "(v5".
16. **l. 64-66.**
    - Old: "level 3 carries a term c u^2 times the hyperbolic area form, c = W_0/4, and has no finite-order local first
      integral (X63 v1-3, ACCEPTED)"
    - New: "level 3 carries a work term whose curvature is c u^2 times the hyperbolic area form, c = W_0/4 [bfab2817],
      and, where M != 0, no finite-order local first integral [7fe43306] (X63 v1-3, ACCEPTED; the deformation and
      energy-rate parts of v3 in outline)"
17. **l. 67-68.**
    - After "(X60 open question 3" add "[15799ba1]".
    - "Stop: X59 R2 ('Progress or patchwork?')" -> "Stop: X59 R2 ('Progress or patchwork?', after one elimination
      lane that X62 made unnecessary)".
18. **l. 70-71.**
    - After "(X63 v6, Errors 1" add "[db986b4a]".
    - "X59's first target, soft under its C^11 hypothesis (X59 v2)" -> "X59's first target, accepted in outline [6fe77f98]
      but soft under its C^11 hypothesis (X59 Summary, 'What it answers')". "Soft" is not in v2.
19. **l. 72-73.** This is no longer an error, so move it out of "Wrong:" into its own bullet.
    - Old: "M126 re-derived round-3 near-axis results (M23, X28) that are in the graph only through Q8 (M126, 'Relation
      to the graph')."
    - New: "M126 re-derived round-3 near-axis results that were in the graph only through Q8 (M126, 'Relation to the
      graph'); this close entered them, with edges both ways: M23 Thms 2-3 [5b666e97] (M126 Thm 4, Prop. 7.1
      [64f35a61, 7f4c1a9f]), Lemma 4 [b353ee87] (Thm 5 [07a01a20]), Lemma 5 [999338b7] (Thm 6 [5c076437]), X28's
      near-circle transform [cfe5763e] (Prop. 7.8(d), Thm 9(i) [58c23834])."
20. **l. 79** (Theorem 1, (ii-a)).
    - Open input: "(ii-a) first target at finite stages [97361f4f]" in place of "[f55883cb]" (that fact is stage 10
      and stays open as stated, M120 addendum).
    - "everywhere with g0 != 0 at stage 17 mod p (CLAIM)" -> "... (CLAIM [7be14893])".
    - CERT21D's state as in correction 1. The rest is right.
21. **l. 80** (Theorem 1, (i)).
    - "exact on lines, points, generically [fc3ae9bc]; no open set" -> "exact off an implicit Z inside an explicit
      hypersurface [fc3ae9bc], on lines [5be0037f, 7773d0ac, 0ffe66e9, 1de2d8ff, 84837dc3] and points [f8db61a8,
      344bb284]; the real points of Z in D_ell undecided; two planes mod 65521 [ee476e90]".
    - The FAMILIES state is right (JOBS 11-30 19:38).
22. **l. 81** (A0).
    - "(AX0)(i) on D(h, s) = 0 [6957894c]" -> "(AX0)(i) on D(h, s) = 0 ([ea4faafd]'s `missing`; the part off the
      curve is [6957894c])".
    - Add "M115's stage-9 facts [71150cf1, bbc9d5c5, 074c2da5] leave it unchanged (M115, Short answer)".
23. **l. 83** (row (N), (N_sigma)). New row:

    | (N) [2f15dd88], (N_sigma) [7f470209] | themselves (the conclusions of G/G* and 1 without (AXG'_L), (A*_L) and (AX)); partial | proved on classes: the parts of [2f15dd88] and [fca6d7dc] (Sec. 1.2); (R4) [da2ce361] and thin tubes [9ff16166] open | (R4): M126 open question 1, X64; positivity: M126 v2 [1120cdc4], X60 Next steps 4, X65; Thms 12-13 to ACCEPTED [0b48df7e, bebcf961]: M126 Next steps 2; level-4 regularised limit [15799ba1]: X60 open question 3; the near-axis form: Q8 [4b1dee36]; degenerate axis [7e947c5b], stellarator-symmetric limit: X62 open question 1 (stopped) |
24. **l. 87-88.**
    - "decides what full stage-10 systems could not (M112, 'Ideas' 6)" -> "decides in minutes what full stage-10
      systems decide only at great cost (M112, 'Ideas and unexplained observations' 6: 'are hard')". (i) is decided
      generically at stage 10 [fc3ae9bc].
    - l. 90: "and in the real system" -> "and in the real system, mod p".
25. **l. 92-94.** Add: "M127 (launched 1 Dec 21:53, 7dd095c) checks it."
26. **l. 95-96.** "No exceptional set on any family tested" -> add "(exact on lines and rays; on planes and cones mod p,
    M123 Errors 1)".
27. **l. 100-101.**
    - Old: "In round 11 the s = 0 graph entered every (AX0) Cramer determinant [c1729b41]; here the stellarator-symmetric
      limit is the one degenerate-axis case left (X61, X62)."
    - New: "In round 11 s entered every Cramer determinant over Q[h, s] of (AX0)(i)'s model J at stage 10 [c1729b41]
      (X56 v3; guard-divided columns not covered); here the stellarator-symmetric limit with a_F != 0 is the one
      stellarator-symmetric degenerate-axis case left (X61; X62, Important), next to the non-symmetric sector
      (a_F, a_G) != 0 ([7e947c5b])."
    - That the s = 0 graph is "the symmetric jets" is the record's reading (M115 v8), not X56's.
28. **l. 103.** "(X60, 'Tools')" -> "(X60, 'Tools and techniques')".
29. **l. 104.** "where level-2 sign criteria could meet levels >= 3" -> "where X63's criterion (10)-(13) could meet
    levels >= 3".
30. **l. 105.** "(X59 R2 v11; X61 v1; X62 summary)" -> "(X59 R2, Summary and Important, with v11's mod-p evidence,
    CLAIM; X61 v1, heuristic; X62 Summary)".
31. **l. 106-107.** "(X63 summary)" -> "(M126 v9 [7f4c1a9f]; X63 Summary)".
32. **l. 109.**
    - "(X59 fact 8)" -> "(X59 fact 8 [21721278], closure numerical)".
    - Add "though level 3 decides near noncircular spherical curves (X60 v6 [545314ce])".
33. **l. 112-114.**
    - "X59's first target is open in weak norms (X59 open question 4)" -> "... (X59 open question 4; for (a_F, a_G) !=
      0: at a_F = a_G = 0 the circle is isolated in C^0 [9b6d2132] and the sector is settled [409e2084])".
    - "no result covers a neighbourhood of the circle without bounds (X60 open question 5; M126 open question 3)" ->
      "no result covers a neighbourhood of the circle without bounds (M126 open question 3 [9ff16166]; with bounded
      multipoles but no frequency bound, X59 open question 5); whether X60's neighbourhoods and Thm 13 combine
      uniformly is X60 open question 5".
34. **l. 118.** After "the knowledge base replaced (M117)" add "; this close entered M117's list of results outside the
    graph (`swarm/M117/RESULTS_NOT_IN_GRAPH.md`; groups Q5 class (b), Q6 exceptional data, Near-axis (round 3),
    Degenerate branches, Early constructions, (W))".
35. **l. 123.** Add: "this merge added M93's CLAIM measurements as [5adf6cb4]".

Checked and right as written: l. 5-11 (the span 7f3423a 27 Nov 17:03 to 9f60088 1 Dec 21:29, the result files, the
unrefereed list), l. 32-33, l. 47-49 apart from the ids, l. 96-99 (M126 v11, "Relation to the graph", fact 5 =
jet order 12), l. 118-122 (M93 v6; R12 JOBS 11-27 17:39, 22:23; R13 JOBS 11-30
19:40).

## Beyond this close

- **`swarm/facts.py`.**
  - A title containing `[` or `]` breaks every `[[id|title]]` reference silently: the reference renders raw, and
    `check` passes. `check` should reject such titles. 383be15b is the one left.
  - `check` accepts `open` when an exact or proved entry with `covers` has grade none. The README forbids it. Two
    facts were left open that way here (21721278, 60a25b24), both now partial.
- **README, levels.** Level propagation turns a referee's "proved | ACCEPTED" into "exact" wherever the proof uses an
  exact identity (bc616f4f, 18c10092, 642cf922, 9b6d2132, 379126e2, 409e2084, 59fe5345, 62437be3, a385a5cf, 9379e94a,
  4bdb6ed3, 545314ce, 7fe43306). This is consistent, but a sentence in the README would stop the next merge from
  "correcting" it.
- **README, footing.** The rule names facts accepted in outline. It is silent on a verdict of the form "ACCEPTED (X
  read in outline)", and the merge graded such cases both ways.
  - What I applied: in outline when the step read in outline is needed for the statement as entered (05e4f39e,
    5d807133, e58c2c58, 08c1c707, c3b390af); ACCEPTED when it is not (93d5fe31's X7 classification; 60a25b24's zero
    entries, CLAIM level anyway).
  - The user should confirm or change this.
- **Reviews.** Referees write "stays open" where the graph's rules give partial (344bb284, 1de2d8ff, Q8, (N)).
  `REFEREE.md` could ask for "partial (with what is exact)" whenever a review proposes an entry with `covers`.
- **`rounds/R13/LANES.md`, lane rows (the orchestrator's):**
  - M126's "ACCEPTED Thms 1-8" overstates Thm 3 (c)-(e), which v3 grades in outline;
  - "Thm 4, Prop 7.1, Thms 5-6 repeat round-3 M23" undersells Thm 6, which upgrades M23 Lemma 5 from in outline to
    ACCEPTED;
  - X59 turn 2's "convex potential ACCEPTED" should read "accepted in outline" (REVIEW_2 v9).
- The record's header says "Last updated 2026-12-01 22:30"; the file was written at 21:39. Correct the time when the
  corrections are applied.
