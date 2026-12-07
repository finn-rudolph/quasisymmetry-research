Last updated 2026-12-07 15:35 by the record's referee of round 17 (Claude Opus 5.5)

# Review of the close of round 17: the graph merge and `rounds/R17/RESULTS.md`

Read: `rules/COMMON.md`, `rules/close/RECORD_REFEREE.md`, `rules/close/GRAPH_MERGE.md`, `rules/close/RECORD.md`,
`knowledge/graph/README.md`. The record is the file of 7 Dec (187 lines, header 15:25). The merge's changes: no commit
touches `knowledge/graph/` since c468a64; the working tree had 24 new facts, 52 edited facts, `layout.toml` and
`statements/KNOWN_THEOREMS.md`.

Every changed fact was checked against the verdicts it quotes, read in the reviews themselves: X89, M154, M146, M148;
M147, M156, M144, M143; M145, M149, M151, M153; M152 (with its addenda), M155, M157, M141 (late addendum of 5 Dec
23:40). For the record I also read `LANES.md`, `N_proof_map/proof_map.tex` Sec. 0, `FOLLOWUPS.md`, `M150/BRIEF_NOTES.md`
and the git log of the round. The reading was split over four sub-agents by review group. I decided the five points the
merge and the record left open myself, and checked every reported discrepancy against the review text before changing
anything. No computation was rerun.

Mechanical checks (after my corrections): every file cited by a new or changed evidence entry is tracked in git;
`swarm/sw facts check` passes: 540 facts, 0 errors, 0 warnings.

## Verdict

**The merge is sound in substance.** Every status change is carried by an entry without `covers` at exact | ACCEPTED:
[30ee138c] open -> proved (M154 v3, X89 v6); [a6f912ca] partial -> proved; [866bc8b6] open -> proved (X89 v1-v5);
[d1f7594a] open -> proved (M143 v1, v3); [9ff16166] -> superseded, split into [f27f23fa] (F), [e1b4e0f8] (L, open)
and [568b700f] (D) (M144 REVIEW, Relation to the graph, proposed change 1). New
facts state the reviews' results at the reviews' grades. Nothing withdrawn by M157 entered the graph, the record or
`KNOWN_THEOREMS.md`.

**I made about 35 graph corrections (Sec. 2).** Of substance:
- two new statements overstated their verdicts and have new ids: the place lemma 01f7fc1a -> b3997828, M155's checker
  2902171b -> b5a0c4ca;
- [bf6c8cd9]: a numerical part sat inside an exact entry; it is now its own numerical entry;
- [d5aef20e]: an unrefereed note of M150's brief writer removed;
- several notes claimed more than their source: [30ee138c], [59382f99] (germs at h_F = 0), [5dc10038], [2f15dd88],
  [0e11e0c0], [5ffc5ac5], [c398917b] (the S = 4 branch), [700884f7], [3fc450df].

**The record is accurate in its main line**; its three readings of its own are flagged as unrefereed. About 30
corrections follow in Sec. 3, most of them pointers and quotes. Of substance: l. 32-33 (an unsupported link to R16's
excess length), l. 74-76 and l. 142 (germs at h_F = 0: at most in outline, and outside Question A), l. 87-88 (Result A
is in outline in the graph), l. 106 (bookkeeping was not done by the merge), l. 168-169 (the three open questions ask
different things).

## 1. The five points left by the merge and the record

**1. (D) [568b700f]: ACCEPTED, as merged.**
- The implication "(T) at h_F = 0 => (D)" is ACCEPTED by M147 REVIEW verdict 8 (by hand). Its hypothesis [30ee138c] is
  ACCEPTED by M154 REVIEW verdict 3.
- M154 REVIEW grades (D) in outline, and its Important says "do not record (D) as proved", only because its one
  source is M144 REVIEW verdict 5 ("traced at the level of the fact statements, not node by node"). M154's referee did
  not read M147 REVIEW (its source list names M144 v5 only).
- M154's open question 1 names what ACCEPTED needs: the implication traced node by node at h_F = 0 for real data (the
  steps without definiteness, [c398917b] at h_F = 0, the non-elliptic endgame). M147 v8 is exactly that trace: Props. 3
  and 5 use no sign, (C6) holds at every h_F, [c398917b]'s h_F = 0 faces are ACCEPTED (M137), [30ee138c] replaces (C4),
  Prop. 9 (ACCEPTED, v6) replaces [9a2c8571]. It "upgrades M144 REVIEW verdict 5 ... to ACCEPTED".
- M156 REVIEW verdict 11 confirms: "M147 REVIEW's ACCEPTED implication for C^2 pairs (analytic by harmonicity) is
  unaffected". For C^6 pairs (D) is in outline (same verdict); the fact's note says so.
- Footing: [c398917b] (whole statement, ACCEPTED) and [30ee138c] (ACCEPTED, exact). No input is in outline.
- Correction: the note now names M147 v8 as the trace M154's open question 1 asks for, and quotes M156 v11.

**2. Theorems G and G* without (AXG'_L), (A*_L): graded, ACCEPTED (by hand), kept.**
- The hypotheses of Theorem G (M32 `theorem.md` Sec. 3) and Theorem G* (M37 `theorem.md` Sec. 4) are items 1-3 of (N):
  a vacuum field near an embedded closed curve, B != 0 tangent, a normalised C^2 witness with u x B = 0 on Gamma, W
  not identically 0 on Gamma. These are the hypotheses of [f27f23fa] and [568b700f].
- [f27f23fa] with [568b700f]: W is a nonzero constant on Gamma; h_F < 0 is impossible, h_F = 0 is impossible, so
  h_F > 0; Gamma is a circle; u is Killing near Gamma, so S_u = 0.
- The transverse Hessian of psi is diag(h_F, -1)/w_0 in (F, G) (M144 REVIEW verdict 3, step 2, ACCEPTED). It is
  indefinite iff h_F > 0, at every point of Gamma.
- That is the conclusion of both theorems. The notes on [6493f896] and [d9e8e3c6] now give this argument and the grade.
  `KNOWN_THEOREMS.md` Sec. 4's line ("true without them [f27f23fa, 568b700f]") stands.

**3. The record's three readings: flagged, and kept as readings.** Corrections to their wording in Sec. 3.
- M143's open question 1 (germs with h_F = 0; l. 74-76): Links 0-1 and 3-4 of M143 use no condition on h_F; Link 2
  needs the real h_F = 0 part of (R5), which M144 v5 gives only in outline. M147 v8 states only (D). So the reading
  holds at most in outline. The graph had stated it as a consequence in [30ee138c] and [59382f99]; both now say it is
  open, with the in-outline route.
- X89's closed fibre and M146's Prop. D (l. 151-152): no review mentions both. X89's closed fibre is computed at two
  directions with all 24 rows; Prop. D concerns 16 forms at every direction off Tcd = 0. "May settle" is optimistic.
- omega_F = 4 and B20 + 3 B2c = etabar^2 (l. 158-160): the formula omega_F = 3 + (B_20 + 3B_2c)/etab^2 is in M151
  `result.md` l. 326 (Result A, ACCEPTED, exact) and in the statement of [4c382de0]; the substitution omega_F = 4 is
  immediate. It needs no further mark.

**4. [d5aef20e]'s R_0 = 0 remark: removed.** It quotes no review (M150 had none); its source is a rank check at random
h_FFF (`brief/consistency_check.txt`), and the brief writer adds "Not an error (in the 9-dimensional setting level 4
gives Xi_4 = h_FFF)", which is the fact's setting. So it is at most a wording suggestion, unrefereed. It stays in
`swarm/M150/BRIEF_NOTES.md` l. 17-21.

**5. M157's withdrawals: respected.** [58f63063]'s new note is M157 REVIEW's proposed note (Relation to the graph),
faithfully. M155's open question 1 and its proposed note on [58f63063] are not in the graph; its open question 2 (a
certificate for the pole table) is, as M157 allows. [c398917b]'s M155 entry said "The leading equations of type (iii)
also admit W_0 = +-2X_0"; with the raw W11 they do not (M157 v1, v3). Corrected (Sec. 2, item 3). The record's l. 110
misattributes a quote (Sec. 3). Outside the record and the graph: `rounds/R17/LANES.md` l. 102 (M155's row) still states
M155's Important 2 without a withdrawal mark.

## 2. Graph corrections made

Every corrected file has `updated` set to the record's referee of round 17.

**New ids (new facts of this merge; every edge and reference updated in `knowledge/graph/` and `layout.toml`)**
1. **01f7fc1a -> b3997828** (the place lemma). Clause F was stated "for the one leaf that uses log terms". M152 REVIEW
   verdict 3 grades "Only [0d12eb98] 5(a) needs F" as the author's opinion (CLAIM); M153 REVIEW adds 5(b) and C8;
   `lemma.md` Sec. 6 now says three leaves. New: "F (the Taylor flow, for leaves with log terms)". Body: a PASS of
   M155/1 is sound only outside its two fail-open rules.
2. **2902171b -> b5a0c4ca** (M155's checker). The statement said a PASS proves the conclusion "at every place of the
   given chart form". M155 REVIEW verdict 3 (accepted in outline): X1 and X2 PASS without a derived conclusion. New:
   "... except in first-exponent charts that use normalize or the dilation split with an exponent symbol of nonzero
   weight, or end a branch with identity (fail-open)". `engines`: python-flint only (`check.py` imports no Singular).

**Grades, levels, scope**
3. **c398917b**, M155 entry: the type-(iii) branch is now "M155's own leading equations (W11 only through the solved
   residual D_e) also admit W_0 = +-2X_0 ...; the certificates close it at the next order, and the raw W11 excludes it
   at the lowest" (M157 Errors 4, v2-v3). Added the footing sentence (its checker b5a0c4ca is in outline; X1, X2 are
   used by no certificate, M155 v3, and the referee re-derived every closing), M155 v6 ("no r = 3/2; only W^2 = 1 keeps
   3/5"), and `swarm/M155/REVIEW.md` to `verdict_refs` (the quote includes the Summary). M152 entry: `depends_on`
   b3997828 (type (ii) uses clause C, M152 v3).
4. **bf6c8cd9** (M149 Prop. 9): the exact | ACCEPTED entry covered "R_3, R_4, R_6, R_7 on the modes numerical to
   1e-47". M149 v6: "exact for the rows of (S'), and numerical to 10^-47 for R_3, R_4, R_6, R_7". The exact entry now
   covers the base relations and the (S') rows; a new numerical | none entry (v6) covers the four rows. The numerical
   entry for verdict 9 covered "an addition" outside the statement; it is now a body line. Status partial unchanged.
5. **aaa52484**, M147 entry: `covers` added, "the C^2 form with definiteness on all of Gamma; the one-point, C^1
   extension rests on M142's entry and M156 v6" (M147 Errors 3, Relation item A: keep M142's item for the extension).
6. **59382f99**, M144 entry: `covers` excludes the clause "tau != 0 when h_F < 0" (it comes from M143 v3, not M144 v3).
7. **3fc450df**: `covers` of the p = 7, 11, 13 entry said the p = 7 leftovers "fail the p-adic lift". Late addendum,
   open question 4 and Errors: p = 7 is untested, and the lift is inconclusive there. Now: p = 11 and the 96 off the
   quartic at p = 13 fail the lift; p = 7 stays artefacts in outline (v5). Addendum added to `verdict_refs`.
8. **700884f7**: "they lift p-adically ... and keep tangent dimension 2 at p = 13 and 17" read as all 944 + 608 points.
   Now the counts of the addendum's Important 1: at p = 17, 16 sampled points and 268 of the first 276 lift (8
   inconclusive at rank 9); at p = 13, 8 of 8 and 248 of 296 lift, 32 fail at step 1, 16 at step 2; tangent dimension 2
   at 536 + 376 points (3 at 32).

**Notes and pointers**
9. **6493f896, d9e8e3c6** (Theorems G, G*): the corollary graded (Sec. 1, point 2).
10. **568b700f**: note (Sec. 1, point 1).
11. **d5aef20e**: R_0 = 0 remark removed (Sec. 1, point 4).
12. **30ee138c**: "every ... germ ... with h_F = 0 should be Killing (M143 REVIEW, open question 1)" credited a review
    with an answer it does not give. Now the open question, with "no review states the answer".
13. **59382f99**: "the germ form there follows from (T) at h_F = 0" -> open; with [30ee138c] and M144 v5 (in outline)
    it should hold at most in outline; no review states it.
14. **28d6e278, 5e09f856, 669e3fa2, 935284c5**: "X89 REVIEW, verdict 6 and Relation 2" -> "Relation 3" (Relation 3
    names these four facts; Relation 2 is about [30ee138c]).
15. **29f45d4d**: the exact recomputation of length 42 is "with X89's five lifts" (X89 v2, Relation 5).
16. **0e11e0c0**: "(i)-(iii) hold at every h_F" -> "(i) except its log-regular branch, (ii) and (iii)" (X84 REVIEW l.
    71-72 as quoted in M154 v3; the fact's own note: X83 is the only use of h_F != 0).
17. **5ffc5ac5**: "this lemma says no other places at infinity exist" -> it puts every place at infinity of a curve over
    the boundary of the position torus (t, c or d zero or infinite), which [58f63063] does not state (M146 R2).
18. **e7997b82**: `swarm/M154/lane/parity_raw.txt` removed from `files`: committed after the review (d156db0), not
    refereed (LANES, M154's row); verdict 1 proves (F1) by the invariance. Noted in the entry.
19. **2f15dd88**: "closedness only as tau = 0" -> twice for (N) (kappa > 0 in Prop. 3(c), tau = 0 in Prop. 9), once
    for Theorem 1 (M147 Errors 6). "[c0286807] the lowest-graded" -> as M147 REVIEW called it, now ACCEPTED (exact) by
    M145 v2 (merged in this round).
20. **5dc10038**: "In M147's composition of (N) the stationary case needs it only in the form ..." -> that is M142's
    step 6 (M144 v5); M147's composition does not use the one-slope theorem directly (`composition.tex` §7, "What it
    does not use"; M147 v9).
21. **b43e3abd**: "M144 REVIEW, Important 3" -> "Next steps 5" (Important 3 is the pointer on [30ee138c]). The same
    wrong pointer is in `rounds/R17/LANES.md` l. 24.
22. **46fd0f2d**: (c) is a special case of M143's open question 2, not the question itself.
23. **38754102**: the quote of M147 `result.md` l. 229 made verbatim.
24. **f27f23fa**, M144 entry: `depends_on` aaa52484 added (M144 Relation item 2: steps 1-3).
25. **fa5003f0**: Lemma 9a is ACCEPTED (M149 v10), not "not separately graded".
26. **db986b4a**: M149's re-derivation is Prop. 6b (iv) (v4, not new); the C3 equation for |q|^2 is the new 6b (iii)
    (exact, (I6)).
27. **c0286807**: "the round-16 entry" -> "the X73 entry (round 14)" (created in 79a77b6).
28. **eb941ee0**: M153 v4 (modular guards) sat in the note of the M152 second-addendum entry, unquoted and placed as if
    it measured the checker. Now a body line on M152's closing in `cert/curve_ii_alt2.json`, with its verdict.
29. **df5cb0e8**: "the decisive prime" -> "the prime bound p > 2(d - m) + 1, a necessary condition" (late addendum,
    Important 3).
30. **3fc450df**: grid "6 x 18^3 19^6" -> "18^3 19^6 (six jobs of 45,728,596,332 points)"; the body line "Decisive
    evidence ... p >= 19" -> necessary, not sufficient (Important 3: "copied into ... [3fc450df]").
31. **58f63063**: M152 open question 1 (type (ii) normal form from minimal hypotheses) added to the open line; the
    round-17 note rewrapped (a line began with "- 64)" and rendered as a bullet).
32. **1acb4528**: M152 open question 3 added (chart-form rows at D-regular places; read this leaf, 5(b) and C8 with
    true-jet rows).
33. **a5f03b8f** and **28d6e278** (S2's soft spot 5, which the record says the merge handled): "X78 verdict 5(a)
    (CLAIM)" -> ACCEPTED (X78 REVIEW addendum 2026-12-04 (second), as [0d12eb98] quotes it); `critical_axis_first.md`
    added to [28d6e278]'s files (X78 REVIEW l. 1051, C7).

**Not changed, on purpose**
- [38754102]'s M147 entry has its scope (analytic data on the arc) in the note only; moot, since solutions of P' = D(P)
  are analytic and M156's note covers C^6 data.
- [fb08a2be]'s statement includes the converse ("near a solution the two families coincide"); the fact is partial and
  its CLAIM entry covers the converse as conditional on the forward inclusion (M151 REVIEW, D4, "CLAIM,
  conditional").
- [d1f7594a]: M143 v3 (nontrivial holonomy) lives in the evidence note; the statement is frozen.
- "Twelve constants" in the frozen statements of [c398917b] and [4033d044]: both carry the correcting note.
- Open questions not merged, all optional: M146 open questions 1 and 4, M148 open question 2 (judged not promising,
  M146 Next steps 5), M152 open questions 2 and 4, M153 open questions 2-4.

## 3. Corrections the record needs (`rounds/R17/RESULTS.md`)

Current text first, then the correct text. Line numbers are those of the file as it stands.

**Header and summary**
- **l. 9-10**: "Fact ids are those before this round's graph merge ...; new facts are named by their proposed titles."
  The merge is done: give the new facts their ids. Those the record names: (D) [568b700f]; Killing circles [f27f23fa];
  W = 0 on closed axes [b43e3abd]; germs [59382f99]; genuine rows [9229f3d5]; one-slope [5dc10038]; the Laurent field
  [d25aee00]; M154's nodes [e7997b82], [8deda986]; M146 [6f1ca3a6], [5ffc5ac5], [6ef2d3ad], Prop. D [090c104e];
  place lemma [b3997828]; checkers [eb941ee0] (M152/1), [b5a0c4ca] (M155/1); M151 [4c382de0], [fb08a2be], level 4
  [1728231a]; M149 [ad3f9f88], [bf6c8cd9]; pressure families [700884f7]; (T) with four rows [6bf976cc].
- **l. 17**: "a place lemma, a certificate format, a checker and 23 certificates" -> "a place lemma, two certificate
  formats with checkers (M152/1 ACCEPTED, M155/1 in outline) and 23 certificates".

**Sec. 1.1**
- **l. 25**: "(X89 v1-v6, ACCEPTED, exact)" -> "(X89 v1-v5, ACCEPTED, exact; v6, ACCEPTED, composition)".
- **l. 32-33**: "R16's unexplained 'excess length ...' is what the lifted syzygies remove ('The proof removes the two
  boundary conics by five polynomial identities', X89 `proof.md`)." No source links the two; the quote is about the
  conics. Replace by: "R16's unexplained 'excess length at embedded points of the conics' (R16 RESULTS Sec. 3 item 6)
  is now located: I : h has length 14 at each conic branch point p_u, p_v (2 more at q iff g = k = 0), none of it
  affine (X89 v3, v5); the five lifted syzygies remove the conics themselves from the closed fibre."
- **l. 35-36**: 'Not "one direction, no cases"' -> 'Not a "one boundary direction, no cases" proof' (M148 REVIEW l.
  168-169).
- **l. 48-50**: after "a reorganization, not one argument" add "(M154 REVIEW, What it answers)"; keep "M154 v4,
  accepted in outline" for the reason.

**Sec. 1.2**
- **l. 62**: "(M156 v1-v3, v9, ACCEPTED)" -> "(M156 v1-v9, ACCEPTED)": the count k = 6 is v4, the subarc ideal and ODE
  uniqueness are v5 and v7.
- **l. 68-70**: after "the orchestrator's correction in M154's LANES row sets it ACCEPTED through M147 v8" add: "M147 v8
  is the node-by-node trace M154's open question 1 asks for, and M156 v11 confirms the grade for C^2 pairs; for C^6
  pairs (D) is in outline (M156 v11). Fact [568b700f]."
- **l. 74-76**: "My reading, unrefereed: ... so M143's open question 1 (germs with h_F = 0) looks settled; no review
  states it." -> "My reading, unrefereed: M143's Links 0-1 and 3-4 use no condition on h_F; Link 2 needs the real
  h_F = 0 part of (R5), which M144 v5 gives only in outline (M147 v8 states only (D)). So with (T) at h_F = 0 proved,
  M143's open question 1 (germs with h_F = 0) is settled at most in outline; no review grades it."

**Sec. 1.3**
- **l. 84**: "on any D-invariant S" -> "on any irreducible D-invariant S of X88's chart" (M145 v8).
- **l. 87-88**: "(A, C, ACCEPTED, exact)" -> "(A: ACCEPTED (exact), with the level-2 relabeling step in outline, so
  accepted in outline in the graph [4c382de0]; C: ACCEPTED (exact))".
- **l. 91-92**: "a PASS proves the conclusion at every place of the given chart form" -> "... of the given chart form,
  under the assumptions printed on the PASS line (the new code checked by behaviour, not line by line)" (M152 second
  addendum).
- **l. 102-106**, S2's soft spots:
  - (2): "still in the census of [0e11e0c0]" -> "still in the census of [0e11e0c0] and in X75's `alt1_jets`
    complement inside [0d12eb98]" (proof_map Sec. 0 item 2; M155 v4 covers curves, not [0d12eb98]).
  - (5): "bookkeeping: in the merge texts" -> "bookkeeping: [a5f03b8f]'s note and [28d6e278]'s files fixed by the
    record's referee; 'twelve constants' noted on [c398917b], [4033d044] (frozen statements); X84's K_0 = 0 files and
    lane headers unchanged".

**Sec. 1.4**
- **l. 110**: 'M155 REVIEW\'s "[58f63063] misses S = 4"' quotes commit 3ae86eb's message, not M155 REVIEW. -> "M155
  REVIEW's S = 4 branch ('[58f63063]'s type-(iii) derivation omits the branch S = 4': Important 2, the Summary's
  attribution, open question 1, the proposed note) is withdrawn".
- **l. 115**: '"an a priori degree bound plus R_i mod p suffices"' is M153 REVIEW's paraphrase. -> M153's brief notes
  (l. 41-42: "The same argument with an a priori degree bound needs only R_i mod p") are wrong for M152's hardest
  closing (M153 v4, Important).

**Sec. 1.5**
- **l. 123-124**: "local rigidity of bounded solutions near helices with q != 0" -> "... near helices with q != 0 that
  pass a test at the centre eigenvalues (no i nu eigenvector in ker dR_{0,1,2,5}, Prop. 8, v5; a second-order version,
  Prop. 10, v8); the first test fails on curves of helices (v7, numerical at three points)".
- **l. 128-129**: "the 944 C17b survivors ... nothing new for real germs" -> "the 944 C17b leftovers (the survivors
  besides X31's and the helical family's) ... nothing real is new at p = 17 and 19 (CLAIM per prime)" [700884f7].

**Sec. 2 (table)**
- **l. 140**: "M153 `scoping.tex` Sec. 3.4" -> "Sec. 3.3" (Sec. 0 is unnumbered; the pilots are the third subsection
  of "The trust base of the computer steps"; M153's own `result.md` and LANES copy the wrong number).
- **l. 142**, row A [d1f7594a], "Open input": "germs with h_F = 0 (Sec. 1.2)" -> "none (M143 v5: nothing inside A stays
  open); outside A: germs with h_F = 0 (Sec. 1.2; [30ee138c]'s and [59382f99]'s notes)".
- **l. 143**: "M141 add., open questions" -> "M141 late addendum, open questions ([3fc450df], [700884f7])".

**Sec. 3**
- **l. 151-152**: "X89's exact closed fibre may settle Prop. D" -> "X89's exact closed fibre (two directions, all 24
  rows) may give Prop. D at generic directions" (Prop. D asks about 16 forms at every direction off Tcd = 0, M146 v6).
- **l. 155**: "open question 2 asks why" -> "open questions 1-2 ask why" (1: profile independence at p_u, p_v; 2: the
  faces at q).
- **l. 156**: "omega_F - 4 is X88's G" -> "omega_F - 4 is the numerator of X88's G = (omega_F - 4)/(16 tcd)" (X88
  `proof.md` l. 70).
- **l. 168-169**: "How much of (T) follows from the level-<=4 field, R0 and the boundaries is asked in three places" ->
  "How few rows (T) needs is asked in three places: M148 open question 1 (the field and (K3) alone, the level-5 rows
  only through their velocity-leading parts), X89 open question 3 and M145 open question 1 (the four genuine rows
  instead of the eight)".
- **l. 170-171** (optional): "M149's brief omitted M145, ACCEPTED that evening" -> "M149's brief gave (K5) without
  X73's compatibility lemma and did not mention M145, ACCEPTED two minutes before the brief's commit (7e21abb 22:42,
  0d47809 22:45)".
- **l. 172-173**: "stood for about an hour (M157)" -> "stood for 53 minutes (3ae86eb 13:31 to 3068177 14:24)". The
  cause was a misreading (M157: "reading the solved residual D_e as if it were the row W_11"), not a missed result;
  it fits item 3 better than item 5.

**Sec. 4**
- **l. 187**: the list of next lanes omits M149-a (LANES, Next lanes).

## 4. For the merge (optional)

- `KNOWN_THEOREMS.md` Sec. 6 item 3 lists (AXG'_L), (A*_L) as main open questions; their only payoff, Theorems G and
  G*, now holds without them (Sec. 4's own line). Drop them from item 3, or say they no longer serve a theorem.
- `KNOWN_THEOREMS.md` Sec. 5: "on 4 nu^2 kappa^2 = -1" -> "on 4 nu^2 kappa(s0)^2 = -1 (stellarator-symmetric germs,
  kappa at the symmetry point)".
- `rounds/R17/LANES.md` (the orchestrator's file): l. 24 cites "M144 REVIEW, Important 3" for the W = 0 question (it
  is Next steps 5); l. 102 (M155's row) still states M155's Important 2 without M157's withdrawal.

Snapshot: `swarm/sw facts render --out rounds/R17/STATUS.md`.
