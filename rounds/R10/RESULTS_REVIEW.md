Last updated 2026-11-24 17:21 by the referee of round 10's record (Claude Opus 5.5)

# Review of `rounds/R10/RESULTS.md` (draft of commit 2865b46)

Read: RESULTS.md as of 9091f1b (the cleanup commits 2d3f12f and 9091f1b did not touch it; the drafter read the sources
at c666417); `rules/COMMON.md`, `REFEREE.md`, `ORCH.md` ("A round's life", "Keeping the files clean");
`knowledge/graph/README.md`, `knowledge/INDEX.md`, the full `swarm/sw facts render`; the REVIEWs of all twelve lanes
(M70, M71, X41, M75, M76, S1, M79, M80, M81, M84, M83, M85, with the addenda of X41, M75, M81, M83, M85), of the
checks M67, M68, M69, M73 and `rounds/R10/CHECKS_REVIEW.md` (M74, M77, M78, the panel filter);
`swarm/M72/PRIOR_ART.md`, `swarm/M82/PRIOR_ART.md` (unrefereed); `rounds/R10/container_theorem.md`, `STRATEGY_i.md`
Sec. 2, `panel/SHORTLIST.md`; `rounds/R10/LANES.md`, `JOBS.md` (all rows cited, and the rows after c666417: M85/CERTP
Z2P, M83/T1HIGH nr2wt), `rounds/R10/IDEAS.md` (closed), `rounds/R11/IDEAS.md`; `rounds/R9/RESULTS.md` and its review;
`git diff 436aac3..HEAD -- knowledge/graph` (76 facts, README, layout), with a script that lists every evidence entry
added or changed since 436aac3 and one that lists ACCEPTED entries resting on a fact without an ACCEPTED
whole-statement entry. No computation of the lanes was rerun: every claim was checked against the verdict it cites.

## Verdict

RESULTS.md is fit to be round 10's record after the corrections below. Its architecture is right, its pointers
resolve (every fact id exists; every verdict cited says what is quoted, up to the gaps listed), and I found no wrong
mathematical claim. Theorem 1's new footing (M71 v11-v14), the container lemma and the exact cores of M40's model
(M70 v1-v5), the family form (M85 v1, v4, v7), the edge results (X41, M75, M76, M80) and the physical dictionary (S1)
are stated as their verdicts grade them.

What needs fixing (30 corrections): the (ii-a) plane chart AN reads as a result ("is now UNIT") although every answer
is an unchecked cluster outcome and M61 is unrefereed; the container form's ACCEPTED is the grade its own author gave
(corrected in the graph: grade none); the one-paragraph summary overstates items (3) and (4) and hides the footing of
item (2); "no sign pattern" says the opposite of M81 v4; the g = 0 reading of M81 v7 is garbled and "strong evidence"
is the drafter's judgment; about ten grades are missing or lumped (M83 v8-9, M85 v5-6, M73 v2, M70 v6, M79 v1/v3,
M81 v3/C1/C3, X41 v4-v10, M75 v8, M84 v2-v4, M85 v9); one census (bb4140b9) and one failure set (Z_D) read wider than
their sources; the g0 = 6 pointers go to 80ed3538 instead of the new part fact 3bf648c8; Sec. 4 lists 55 IDEAS
entries as open that round 10's file closed or merged; the "Review" line is missing.

## Verdicts per section

- **Header.** Conventions right. "its plane run is CLAIM, unrefereed" should say unchecked cluster outcome (corr. 1).
- **Summary.** "Decided no finite statement for all parameters" and item (5) are exactly what the sources support.
  (1): the container form is graded by its own author (corr. 2; graph below), and "explicit" needs CT Sec. 3's
  qualification (no equation of pi(E_T) is known). (2): "no sign pattern" inverts M81 v4 (all 32 patterns occur), and
  the exclusions are exact only relative to M40's engine and the CORE10 identification (corr. 3). (3): "first order
  decides near the symmetric family" omits the non-constructed part of Gamma11 and the escape to infinite backgrounds
  (X41 v1, M75 v8-v9, K78) (corr. 4). (4): "worked on the line g0 = 6" overstates M83 v11 ("CLAIM, incomplete") and
  3bf648c8 (corr. 5).
- **Sec. 1.** Implication and scope: right (M71 v11-v14; 6394de0d is ACCEPTED again now that the footing is: round 9's
  review had lowered it for the footing). Container form: corr. 6-7. The parts of (AX): (ii-b), second target, (i)
  right; the plane chart AN: corr. 8 (I checked "every piece CLAIM at 65521 and 65519 if they hold": ae723db4 and
  621bd608 at both primes, dc3541db at 65521, 32003, 65519, c4655d1a at 65521, 65519 (X37's chart), b9112a7a only by
  the plane: right). Over Q: right (M72, M82 sizes match their PRIOR_ART files). M83/M85: the lemmas as graded; g0 =
  6: corr. 9-12. "Still open": right; "the certified E_T points ... rest on M40's engine ... and on the
  identification" is the right caveat.
- **Sec. 2.** Items 1, 5 right up to one grade (corr. 13). Item 2: corr. 14-15 (K79 still exists after the cleanup:
  the pointer is right). Item 3: grades lumped (C3 has no grade word; v3 and C1 are not relative to CORE10) and the
  closing reading (corr. 16-17). Item 4: grades of X41 v9-v10 and v4-v7 missing, a census and Z_D read wide, M75 v8
  ungraded (corr. 18-21). Item 6: two different "Lemma E" in one item, v9's grade, v16 is the referee's own
  observation (corr. 22). Item 7: right (t = 3, 6, 27/5, 2/3 give g0/h0 = 2, 1, 10/9, 9; only 2/3 has 6 (6 - 4t) > 0).
  Item 8: M84 v1 is on two lines, v2-v4 ungraded (corr. 23).
- **Sec. 3.** Surprises: the panel sentence attributes one panelist's numbers to the panel (corr. 24); M85 v9's grade
  and Open ends 3's status (corr. 25); the plane timings are job facts of unchecked runs (corr. 26). "What did not
  work": right; ET_PLANES P31 was cancelled, not timed out (corr. 27).
- **Sec. 4.** Of the entries it names, only I27, I39, I56, I65-I68 and U2, U5, U28, U31 are open in
  `rounds/R11/IDEAS.md`; the other 55 (I3, I12-I14, I17, I18, I21-I23, I26, I28, I29, I31-I38, I40, I43, I45, I47,
  I48, I51, I58-I64; U3, U8, U10-U27, U29, U30) are tested, set aside or merged into a carried entry in round 10's
  file. Rewritten to the round-11 entries and the open facts (corr. 28), with the g0 = 6 pointer to 3bf648c8.
- **Missing.** The "Review" line (corr. 29); the header's source commit should name the cleanups (corr. 30).

## Corrections to RESULTS.md (old -> new; line breaks of the file shown as spaces)

1. **l. 10-11 (unchecked outcome read as CLAIM).** "M61 (round 9) is paused and unrefereed, so its plane run is CLAIM,
   unrefereed, and nothing below rests on it." -> "M61 (round 9) is paused and unrefereed; its plane run and M84's are
   unchecked cluster outcomes (`JOBS.md`), and nothing below rests on them."
2. **l. 14-16 (container form: grade by its author; "explicit").** "(1) Theorem 1 stands on an ACCEPTED footing with
   nothing left in outline, and in container form: a field whose data at one crossing have s0 != 0 and avoid the
   explicit real set pi(E_T(R)) is excluded with no open input;" -> "(1) Theorem 1 stands on an ACCEPTED footing with
   nothing left in outline, and has a container form (stated, proved by pointers and graded by one referee; no second
   reading yet): a field whose data at one crossing have s0 != 0 and avoid the real set pi(E_T(R)) (Q-definable, with
   a membership test; no equation known) is excluded with no open input;"
3. **l. 17-18 (footing; "no sign pattern" inverted).** "at each of its 1464 certified real points over h = 1 stage 10
   excludes the jet, all five rows non-zero, no sign pattern: a sample." -> "at each of its 1464 certified real points
   over h = 1 stage 10 excludes the jet, all five rows non-zero (exact relative to M40's engine and the identification
   with CORE10), with no sign mechanism (all 32 sign patterns occur): a sample."
4. **l. 18-19 (overstated).** "(3) At the edge s0 = 0 first order decides near the symmetric family from stage 11 on:
   local, it decides no point of D_ell." -> "(3) At the edge s0 = 0, near finite points of the symmetric family, stage
   11 excludes non-symmetric jets at first order, except over the finite, unlocated non-constructed part of Gamma11;
   escape to infinite backgrounds is not decided; local, it decides no point of D_ell."
5. **l. 20-21 (overstated).** "(4) For the (ii-a) first target a route from a mod-p UNIT to characteristic 0 was built
   (two proved lemmas) and worked on the line g0 = 6 at 65521;" -> "(4) For the (ii-a) first target a route from a
   mod-p UNIT to characteristic 0 was built (two proved lemma facts, cec55bc5 and 2e47fe33) and closed most units of
   one stratum on the line g0 = 6 at 65521 (CLAIM at one prime, incomplete);"
6. **l. 34 (grade by its author).** "**Container form** [30948700] (ACCEPTED as an implication from the first target,
   CT v1; M40 Sec. 5 restated, not new mathematics, CT Sec. 4)." -> "**Container form** [30948700] (CT v1: ACCEPTED
   (proved) as an implication from the first target, by the referee who also wrote the statement and the proof by
   pointers, so the graph gives it grade none until a second referee reads it; M40 Sec. 5 restated, not new
   mathematics, CT Sec. 4)."
7. **l. 37 (same).** "of dimension <= 2 (CT v2, ACCEPTED (exact))." -> "of dimension <= 2 (CT v2: exact,
   computer-assisted, through fc3ae9bc; the same referee's own remark)."
8. **l. 46-51 (unchecked cluster outcomes stated as results).** "Its plane chart AN is now UNIT at 65521 with msolve
   0.11.0 (M61/IIA10W, 22 h 59; again with no pair cap, M84/PCAPCK) and with msolve master (M84/MPLANE), and at 65519
   with master only, in 6 h 09, where 0.11.0 had hit its 84000 s cap (`JOBS.md` 11-23 02:54, 11-24 06:58). A master
   `[1]` is a CLAIM from an unreleased engine and changes no fact before the 0.11.0 cross-check at 65519, which is
   pending, and a cluster-result check (`rules/CLUSTER.md`). If they hold, every piece of the first target is a CLAIM
   at 65521 and 65519. Not in the graph yet." -> "Its plane chart AN has unchecked cluster outcomes only (`JOBS.md`
   11-22 13:49, 11-23 02:54, 11-24 06:58): UNIT at 65521 with msolve 0.11.0 (M61/IIA10W, 22 h 59; again with no pair
   cap, M84/PCAPCK) and with msolve master (M84/MPLANE), and at 65519 with master only (6 h 09), where 0.11.0 had hit
   its 84000 s cap; the 0.11.0 rerun at 65519 (M61/IIA10W) is running. None has had a cluster-result check
   (`rules/REFEREE.md`), M61 is unrefereed, and a master `[1]` changes a fact only after a 0.11.0 run agrees
   (`rules/CLUSTER.md`). If they hold, every piece of the first target is a CLAIM at 65521 and 65519. Not in the
   graph (b9112a7a names the requests as missing)."
9. **l. 60 (pointer).** "On g0 = 6 (t = h0) at 65521 (all CLAIM, [80ed3538]):" -> "On g0 = 6 (t = h0) at 65521 (all
   CLAIM, [3bf648c8], a part of 80ed3538):"
10. **l. 61-62 (grades missing).** "arc form closed six units off residue classes t mod v, each holding infinitely
    many t (M83 v8-9, Errors 1);" -> "arc form closed six units off residue classes t mod v, each holding infinitely
    many t (a3vwt, crt ACCEPTED, M83 v8; nr2wt, nr3wt, a2vwt, cvt accepted in outline, v9; the stratum CLAIM,
    incomplete, v11; Errors 1);"
11. **l. 63 (grade missing).** "Bs is closed and Bn void at t ≡ 3 (v5-6)." -> "Bs is closed and Bn void at t ≡ 3
    (v5-6, ACCEPTED)."
12. **l. 64-65 (pointer).** "Non-integral t and guard residues are not started, and the strata on the plane are open
    (80ed3538, `missing`)." -> "Non-integral t and guard residues are not started (3bf648c8, `missing`), and on the
    plane every stratum is open (80ed3538)."
13. **l. 86-87 (grade missing).** "At both known E_T points mod 43, 53 all of F1..F5 are non-zero (M73 v2; I41);" ->
    "At both known E_T points mod 43, 53 all of F1..F5 are non-zero (M73 v2, ACCEPTED (exact mod 43 and mod 53,
    relative to M40's engine); I41);"
14. **l. 90-91 (grade missing).** "[29d8475f] (M70 v6; over C a CLAIM);" -> "[29d8475f] (M70 v6, ACCEPTED (exact mod
    43 and mod 53, relative to M40's engine); over C a CLAIM);"
15. **l. 92 (grades).** "at least 183889 on the component through M65's jet [edc3b52d] (v1, v3, numerical)," -> "at
    least 183889 [edc3b52d] (v1: ACCEPTED (numerical) as a lower bound over h = 1; on the component through M65's jet
    accepted in outline (numerical), v3),"
16. **l. 94-97 (grades lumped).** "E_T(R) meets h = 1 in at least 1464 certified points, 572 in D_ell [9afce359];
    stage 10 excludes all of them and 23 arc points, all five informative rows certified non-zero [b439afee] (M81 v1,
    v3, v5, C1-C3: ACCEPTED (exact, computer-assisted), relative to M40's engine through M56's Q-model, CORE10 and the
    identification (nr2, ni2) = (q/2, -r/2))." -> "E_T(R) meets h = 1 in at least 1464 certified points, 572 in D_ell
    [9afce359] (M81 v3, C1: ACCEPTED (exact, computer-assisted, on M56's Q-model)); stage 10 excludes all of them, all
    five informative rows certified non-zero [b439afee] (M81 v1, C2: ACCEPTED (exact, computer-assisted), relative to
    M40's engine through M56's Q-model, CORE10 and the identification (nr2, ni2) = (q/2, -r/2)), and 23 arc points the
    same way (v5, ACCEPTED; C3, exact at the points)."
17. **l. 99 (v7 garbled; the drafter's judgment).** "rows are small near g = 0, by no g^2 law on the whole cover (v7;
    U28). Strong evidence for (i) on D_ell; a sample." -> "rows are small near g = 0 (about |g|^2 on the sample,
    numerical), but on the stage-9 cover the five rows do not vanish together at g = 0, so that reading is not
    supported (v7; U28). Evidence for (i) at points of D_ell, not on D_ell (a sample, no completeness argument)."
18. **l. 101-102 (grades missing).** "[90646929] (X41 v9-10)." -> "[90646929] (X41 v9, accepted in outline (exact);
    genus one ACCEPTED (proved), S9 in outline, v10)."
19. **l. 103-104 (grades missing).** "[3806c377] (v4-v7)," -> "[3806c377] (the orbit ACCEPTED (exact) since v4's
    addendum; "exactly 1612" accepted in outline, v5; the real count ACCEPTED (exact), v7),"
20. **l. 111-112 (a census read as general).** "At stage 10 the second-order class has no zero on the nine resonances
    [bb4140b9] (census p = 101-127, CLAIM)." -> "At stage 10 the second-order class has no zero at any F_p-rational
    resonance over the guarded (h0, g0) in F_p^2, p = 101-127 [bb4140b9] (census, CLAIM, CR v4)."
21. **l. 112-114 (Z_D also has points; grade missing).** "off the 2964 curves of Z_D generator-level leading systems
    are the face systems [edcba67e] (CR v7-9, ACCEPTED), so they only exclude (K78); bounded backgrounds end over
    Gamma11 (M75 v8)." -> "off Z_D (2964 curves and finitely many unlisted points) generator-level leading systems are
    the face systems [edcba67e] (CR v7-9, ACCEPTED), so they only exclude (K78); bounded backgrounds end over Gamma11
    (M75 v8, ACCEPTED (argument))."
22. **l. 124-129 (two Lemmas E; grades).** "The wt-top forms are jointly homogeneous with (h0, g0) (v16, exact)," ->
    "The wt-top forms are jointly homogeneous with (h0, g0) (v16, exact; the referee's own observation),"; and "The
    e-divisor's bases are out of reach in Q[x, t] and take seconds over Q(t) (M85 v9, in outline); Lemmas E, R replace
    them." -> "The e-divisor's bases are out of reach in Q[x, t] and take seconds over Q(t) (M85 v9, accepted in
    outline (heuristic)); M85's Lemmas E, R (2e47fe33) replace them."
23. **l. 136-138 (scope; grades).** "msolve master 0ae16f24 gives the same answers 4.2-6.1x faster (M84 v1, ACCEPTED
    (numerical); K81); DMTCP checkpoints restore msolve exactly on the same CPU type (v2; K82); Groebner.jl traces
    give no gain (v3; U30); no fork (v4)." -> "msolve master 0ae16f24 gives the same answers 4.2-6.1x faster on two
    known-`[1]` lines (M84 v1, ACCEPTED (numerical); K81); DMTCP checkpoints restore msolve exactly on the same CPU
    type (v2, ACCEPTED (numerical) for its scope; K82); Groebner.jl traces give no gain (v3, ACCEPTED (numerical) on
    the h0 = 1 line; U30); no fork (v4, accepted in outline)."
24. **l. 146 (who said what).** "the panel worked with 126-500 points per plane against one panelist's Porteous count
    of 1e5-1e6" -> "one panelist worked with 126-500 points per plane (126 is M70's lower bound), another predicted
    1e5-1e6 by a Porteous count (heuristic)"
25. **l. 149-150 (status of the sources).** "the unstarted strata are (M85 Open ends 3). M83's failed reconstructions
    were a matter of form (block-order elements), not of size over Q(t) (M85 v9)." -> "the unstarted strata are (M85
    Open ends 3, judgment). M83's failed reconstructions were a matter of form (block-order elements), not of size
    over Q(t) (M85 v9, accepted in outline (heuristic))."
26. **l. 152-153 (unchecked runs).** "(one run each, different nodes: numerical; `JOBS.md` 11-24 06:58)." -> "(one run
    each, different nodes: numerical; `JOBS.md` 11-24 06:58; the answers are unchecked, Sec. 1)."
27. **l. 159 (one run was cancelled).** "(timeouts at F4 degree 10-13, one OOM at 398 GB;" -> "(timeouts at F4 degree
    10-13, one OOM at 398 GB, one run cancelled;"
28. **l. 171-182 (Sec. 4 lists closed entries as open).** Replace the section body by:
    ```
    Ideas are named by their numbers in `rounds/R11/IDEAS.md`; the other round-10 entries are closed there or in
    `rounds/R10/IDEAS.md`, each with its verdict.
    - (ii-a) first target: [f55883cb, 80ed3538, b9112a7a, 3bf648c8]; the plane chart AN needs the 0.11.0 run at
      65519, the cluster-result check of its outcomes and M61's referee (`JOBS.md`); on g0 = 6 the pieces of
      3bf648c8's `missing` (M85 Open ends 1-3); I65 (the family form on the plane), I66, I68, I70 (the container E_A,
      never computed), I71 (a) (q = 2 nr2 by hand); U31.
    - (i): [73f54d5f, f785685f, 344bb284, 09dced9c, 049269e1]; the container's open ends (CT, Open ends); I56 (E_T(R)
      in D_ell), I39 (ET0), I27, I67, I71 (b); U5, U28.
    - The edge s0 = 0: [a2ecf21b, b1f6d4ba, bb4140b9]; no idea carried to round 11.
    - Structure of the obstruction: U2.
    - Trust base: [388e24d8 (M40's engine, with its identification with CORE10), e3024e53 (in outline)].
    - Theorem G [1da07e86], (AX0) [ea4faafd], (AX_p) [5120c321], Q3-Q9: unchanged, outside the goals set at the close.
    - Governance: G1 (`rounds/R10/IDEAS.md`, for the process check).
    - Cluster jobs still pending, among them the 0.11.0 run of the (ii-a) plane at 65519 and the nine answers that
      decide the class t = 3: `rounds/R10/JOBS.md`.
    ```
29. **End (missing).** Append, as in rounds 8 and 9: "## Review" / "Refereed 24 Nov 2026
    (`rounds/R10/RESULTS_REVIEW.md`); its corrections are applied."
30. **l. 10 (source commit).** "Sources read at commit c666417 (24 Nov 16:43)." -> "Sources read at commit c666417
    (24 Nov 16:43); pointers updated after the cleanups 2d3f12f and 9091f1b."

## Graph changes (made; `swarm/sw facts check`: 194 facts, 0 errors, 1 known warning on 0e3b3ff8)

- **30948700** "Theorem 1, container form: (AX)(i) replaced by pi(E_T(R))": grade ACCEPTED -> none; verdict (CT v1)
  kept; the note says why (the referee's own statement and proof; README) and what would give an independent grade.
  Status stays proved (README: grade none with a reason).
- **2126543d** "Jet dictionary at an axis-type crossing ... (S1, M32)": level proved -> exact (S1 v1-4, v7 (a), (c),
  v10 grade every item of the statement "ACCEPTED (exact)"; the "proved" items of v7 are not in the statement); note.
- **5cedd853** "Near-axis reading of D_ell ... (S1, M32)": level proved -> exact (level propagation from 2126543d: the
  hand derivation uses det Q = g v/4); note. Grade unchanged (accepted in outline).
- **b9112a7a** "(AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L != 0": `missing` names M61/IIA10W,
  M84/MPLANE, M84/PCAPCK as outcomes in `JOBS.md` with no cluster-result check yet (it named M61/IIA10W only).
- Knowledge base: `knowledge/attempts.md`, (AX)(i), the list of open IDEAS entries (lines 287-292): it now names the
  entries carried to `rounds/R11/IDEAS.md` (I27, I39, I56, I67, I71 (b); U2, U5, U28, with what was merged) and lists
  I17, I18, I25, I26, I28, I29, I40, I58, U3, U10, U11, U17-U20, U23, U24, U26 as closed in round 10's file.

## Grade check: facts round 10 added or changed (`git diff --name-status 436aac3..HEAD -- knowledge/graph`)

76 facts: 41 new, 35 changed; 49 with new or changed evidence entries, 2 new without evidence, 25 with notes, edges
or status only.

### The doubts, decided

- **30948700, the container form (the graph cleanup's doubt): not consistent; corrected to grade none.** The README
  ("Evidence, levels, grades, status") gives grade `none` to "a referee's own finding" and allows status proved with
  it when the note says why. `container_theorem.md` says in its header: "the statement below, its proof by pointers
  and the grades are the referee's". STRATEGY_i.md Route A gave a sketch and the mechanism ("Nothing new has to be
  proved for the statement"; "one referee hour for the implication") and no proof; part (b) and the corollary's form
  are the referee's. So no second agent has read the proof, and verdict 1's ACCEPTED is the author's own word. I read
  CT Sec. 2 for this decision and found no gap, but I did not check each pointer against its file: not an independent
  grade. The difference from the cases below: there a lane claimed the result and produced it independently.
- **902f1626, 9afce359 (227 new points), b439afee (227 new points): the certificates are the referee's or checker's
  (the graph cleanup's doubt): consistent; ACCEPTED stands.** Each verdict grades a result a lane claimed and produced
  by its own means (M79's numerical monodromy points; M81/ARCS's float64 crossings; M81's exclusions), and the
  referee's or checker's certificate is the re-derivation `rules/REFEREE.md` step 2 asks for, with the lane's
  independent formulation as cross-check: M79 v2 "cross-checked point by point by the second formulation (M79's kernel
  form on M70's cores found every one of these points, within 2.5e-7)"; C1: certified (g, s) within 6.4e-8 of the
  cluster's crossings, and the checker ran the M81 referee's code unchanged (not its own); C2: "Second engine: the
  lane's `refine.py` ... signs equal to mine at all 225" of 227. The README's "a referee's own finding" covers results
  no lane claimed (as 388e24d8's M65 entry and 73a41666's (c) entry, both grade none). Precedent: 13aaadad (M65 v5,
  "with the referee's parametric certificate"), checked in round 9's record review.
- **902f1626, 9afce359, b439afee relative to M40's engine, b439afee also to the identification (the drafter's doubt):
  consistent with the README; the record must name the footing (corr. 3, 16).** README, "Level propagation": "Tools
  (`kind = "tool"`) are the trust base and cap no level: an exact result is exact relative to the exporters and
  checkers it names"; 388e24d8's status open is the README's "open = only cross-checked at samples". Round 9's
  review decided the same for 45dd7b17 and 13aaadad. The identification (nr2, ni2) = (q/2, -r/2) is filed as part of
  that tool's validation (388e24d8's entries: M40 v4 "ACCEPTED as identifications" on slices, level CLAIM; M63 v9,
  M70 v3 CLAIM; M65's 361-digit match), and M81 v1 grades "relative to ... the identification", backed at each point
  by a match of at least 106 digits and one keeper among the candidates (v2, C2). CT v3 grades Remark C2 in outline
  for a different use: there q = 2 nr2 links the two jet formalisms of one field for every jet of E_A, a step of a
  proof about fields, where no tool convention applies, and the referee names the missing step (derive it by hand).
  Two caveats for the orchestrator (Open ends 2): the README does not say that a dictionary between two engines'
  coordinates counts as part of a tool; and b439afee rests on more than C2 does (also ni2 = -r/2, CLAIM by M63 v9),
  so R11 I71 (a) would raise C2 but not b439afee. 902f1626 and 9afce359 use no CORE10 and no identification.
- **812095de ACCEPTED on 3806c377, which is in outline as a whole (the graph cleanup's doubt): consistent; stands.**
  README: "when a result's proof applies a fact that is accepted only in outline ..., the entry is 'accepted in
  outline'". 812095de applies only the construction of the orbit, which 3806c377 carries as an entry exact |
  ACCEPTED with `covers` (X41 Addendum 2026-11-23: "Verdict 4 is now ACCEPTED"); X41 v8 says its grade stayed in
  outline "only because it rests on Verdict 4 (the orbit itself)", and the addendum (b) draws the consequence: "With
  Verdict 4 ACCEPTED, 812095de's evidence is ACCEPTED (exact); it uses the construction, not the completeness". Its
  statement ("at each of the 1612 constructed backgrounds") needs neither "exactly 1612" (v5) nor uniqueness (v6).
  The edge points to the whole fact because the schema has no edge to an entry; 812095de's note says which footing.

### Table (49 facts with new or changed evidence; ids only, titles in the graph)

| Fact | Entry (level/grade) | Verdict quoted | Result |
|---|---|---|---|
| 049269e1 | CLAIM/CLAIM | CR v1-3 "CLAIM (exact mod p, one engine; reproduced)" | ok |
| 09dced9c | CLAIM/CLAIM (covers) | M67 v5 "CLAIM (census)" | ok |
| 0daabb1d | proved/ACCEPTED | M71 v11 "ACCEPTED (proved; ...)", v6, v12 "re-derived, correct" | ok |
| 13abce5a | exact/in outline | M68 v1 "Accepted in outline (exact mod p, two engines ...)" | ok |
| 141d5b89 | exact/ACCEPTED (2) | M81 v3, M79 v6 "ACCEPTED (exact, ..., on M56's Q-model)" | ok (superseded) |
| 176699ef | exact/ACCEPTED | M70 v3 "ACCEPTED (exact, computer-assisted, on M56's Q-model)" | ok |
| 2126543d | proved/ACCEPTED | S1 v1-4, v10 "ACCEPTED (exact)"; v7 | corrected: exact |
| 29d8475f | exact/ACCEPTED | M70 v6 "ACCEPTED (exact mod 43 and mod 53, relative to ...)" | ok (mod p) |
| 2b24f666 | exact/ACCEPTED | M80 v6 "ACCEPTED (exact, relative to qexp, ...)", v1-5 | ok |
| 2e47fe33 | proved/ACCEPTED | M85 v1, v4, v7 "ACCEPTED (proved)" | ok |
| 30948700 | proved/ACCEPTED | CT v1 "ACCEPTED (proved; a composition of ACCEPTED ...)" | corrected: none |
| 313adedb | proved/ACCEPTED | M66 v13 "ACCEPTED (proved)" | ok |
| 3806c377 | exact/in outline; exact/ACCEPTED (covers) | X41 v4-v7; Addendum "Verdict 4 is now ACCEPTED" | ok |
| 388e24d8 | 2 new CLAIM/CLAIM (covers) | M70 v2 "CLAIM (mod p, sample jets)", v3 "CLAIM (mod p, slices)" | ok |
| 3bf648c8 | CLAIM/CLAIM (2, covers) | M83 v8-11 "CLAIM, incomplete"; M85 v3, v5-6, v10 | ok (moved) |
| 5cedd853 | proved/in outline | S1 v5 "Accepted in outline (hand derivation; ...)" | corrected: exact |
| 5dcb6653 | exact/ACCEPTED, 5 more (covers) | M80 v7 "ACCEPTED: ... proved (exact, ...)"; X41, M75 | ok |
| 6394de0d | proved/ACCEPTED | M65 v1 "ACCEPTED (proved; ...)"; M71 v12 | ok |
| 73f54d5f | new CLAIM/CLAIM (covers) | M67 v7 "CLAIM (census)" | ok |
| 812095de | exact/ACCEPTED | X41 v8 + Addendum (b), v11, v12 | ok (above) |
| 841e645a | exact/ACCEPTED | M70 v5 "ACCEPTED (exact, computer-assisted, on M56's Q-model)" | ok |
| 881d8f5d | proved/ACCEPTED | M71 v13 "ACCEPTED as implications" | ok |
| 8da8c3b8 | proved/ACCEPTED | M71 v14 "ACCEPTED (proved)", v8, v9 | ok |
| 902f1626 | exact/ACCEPTED | M79 v2 "ACCEPTED (exact, computer-assisted, on M56's Q-model)" | ok (above) |
| 90646929 | exact/in outline | X41 v9 "Accepted in outline (exact)", v10 | ok |
| 9afce359 | exact/ACCEPTED, 2 (covers) | C1 "ACCEPTED (exact, ..., on M56's Q-model)"; M81 v3; M79 v6 | ok (above) |
| 9ce2c912 | exact/ACCEPTED | M81 v1 "ACCEPTED (exact, computer-assisted), relative to ..." | ok (superseded) |
| a2ecf21b | CLAIM/CLAIM | M75 v5 (f) "CLAIM (two primes, two lines)" | ok |
| a43ac028 | exact/in outline | X41 v3 "accepted in outline (exact, computer-assisted, ...)" | ok |
| a9af98f1 | proved/ACCEPTED | M66 v12 "ACCEPTED (proved)" | ok |
| b10530d6 | exact/ACCEPTED | M76 v4, v5 "ACCEPTED (exact, relative to qexp and ...)" | ok |
| b1f6d4ba | exact/ACCEPTED (covers); CLAIM | M75 v4 "ACCEPTED (exact, ...)"; Addendum, v5 "CLAIM" | ok (partial) |
| b439afee | exact/ACCEPTED, 1 (covers) | C2 "ACCEPTED (exact, computer-assisted), relative to ..."; v1 | ok (above) |
| b7c9bea6 | new exact/ACCEPTED | M70 v1 "now ACCEPTED (exact, computer-assisted, on M56's Q-model)" | ok |
| b86eef18 | exact/ACCEPTED | M79 v6 "ACCEPTED (exact, ...) for 1127 real points" | ok (superseded) |
| bb4140b9 | CLAIM/CLAIM (2, covers) | CR v4 "CLAIM (census, one engine ...)", v5 "CLAIM (mod p, ...)" | ok |
| bcdabf6c | exact/ACCEPTED | M70 v1 "ACCEPTED (exact, computer-assisted, on M56's Q-model ...)" | ok |
| c288533e | proved/ACCEPTED | M71 v12 "ACCEPTED as an implication ... no 'in outline' left" | ok |
| c9108d5f | 2 new CLAIM/CLAIM (covers) | M70 v8 "CLAIM (one prime)"; M73 v2-3 | ok |
| cec55bc5 | proved/ACCEPTED | M83 v1-4 "ACCEPTED (proved)" | ok |
| da8faea6 | proved/ACCEPTED | M71 v13 "ACCEPTED as implications" | ok |
| dd5bb762 | proved/ACCEPTED | M70 v4 "ACCEPTED (proved)" | ok |
| e3024e53 | proved/in outline; 2 (covers) | round3 M25 "in outline"; M71 v9 "ACCEPTED (proved)"; v15 | ok |
| e5f61417 | exact/ACCEPTED | M70 v2 "ACCEPTED (exact, computer-assisted, on M56's Q-model)" | ok |
| eae5508f | exact/ACCEPTED | M76 v3 "ACCEPTED (exact, relative to qexp)", v1, v2 | ok |
| edc3b52d | numerical/in outline | M79 v1 "... accepted in outline (numerical)", v3 | ok (open) |
| edcba67e | proved/ACCEPTED | CR v7 "ACCEPTED (proved; ...)", v8 "exact, ACCEPTED (...)" | ok |
| f24e9594 | proved/ACCEPTED | M71 v13 "ACCEPTED as implications" | ok |
| f835a25f | exact/ACCEPTED | M75 v3 "ACCEPTED (exact, relative to qexp and ...)" | ok (superseded) |

Without evidence: 58ff8e19, af717400 (the open hypotheses of a9af98f1, 313adedb): ok. Notes, edges or status only
(25): 11bdaf28, 13aaadad, 1af6196b, 1da07e86, 2a32ce71, 344bb284, 4031ca90, 45dd7b17, 73a41666, 7a77245e (superseded
by 0daabb1d and e3024e53), 80cae07b, 80ed3538 (its two entries moved to 3bf648c8, identical up to "on the line g0 = 6"
in `covers` and one phrase of a note, checked against c666417), 8906f171, 8fed9423, 97c10cc1, 992e4afc, c4a63570,
c708dfbd, d3459ac5, d9e8e3c6, dc3f3ff7, e6dbe69f, ec334c80, f785685f, fc3ae9bc: ok (edges retargeted from 7a77245e to
0daabb1d, and to e3024e53 where the proof uses the rest; e6dbe69f: Open ends 3).

## Counts for the process check

- **Grade drifts found by the record's review: 2 in the graph (3 facts)** (round 9: 1 in the graph plus 1 scope
  omission; round 8: 4 status drifts):
  1. 30948700: ACCEPTED for a statement and proof written and graded by the same referee; fixed to grade none
     (README: a referee's own finding).
  2. 2126543d: level proved where every verdict it quotes for its statement says "exact"; fixed to exact, and
     5cedd853 follows by level propagation.
  In the record itself: 30 corrections, of which 23 concern grades, footing or scope (1-8, 10, 11, 13-23, 25, 26) and
  7 pointers or wording (9, 12, 24, 27-30).
- **Cluster results that changed the graph in round 10 without a referee or cluster-result check: 0** (round 9: 0;
  round 8: 5). Every cluster result in an evidence entry was checked first: X41/rur_exact_source_rerun (X41 Addendum
  2026-11-23) -> 3806c377, 812095de; M75/LEAVES (M75 Addendum 2026-11-23) -> 5dcb6653, b1f6d4ba; M79/ORBIT (read by
  M79's referee after it ended) -> edc3b52d; M81/ARCS (M81's cluster-result check, 24 Nov) -> 9afce359, b439afee;
  M83/T1HIGH, BSU, QTT, RECON72 (M83 Addendum 2026-11-24 11:20) and Z2U, RECON400 (M85 Addendum) -> 3bf648c8;
  M85/CERTP rtP, FRECON rtP (M85 Addendum 2026-11-24 16:36) -> a note of 3bf648c8. Not in the graph: M61/IIA10W,
  M84/MPLANE, M84/PCAPCK (b9112a7a names them as missing, now labelled unchecked), M85/CERTP Z2P, M83/T1HIGH nr2wt
  t1fam. Borderline: the notes of 29d8475f and 344bb284 (written by the graph cleanup, 2d3f12f) cite the no-answer
  outcomes of M70/ET_LINES, ET_PLANES, ET_H0, which no check has read (M70's outcomes are "pending a check",
  `LANES.md`); a no answer decides nothing, and nothing rests on them. Outside the graph, two files state the plane
  chart AN as a result: the drafted record (corr. 8) and `rounds/R10/IDEAS.md` I12 ("is UNIT at 65521 ... and 65519"),
  I13, I17, I59 (Open ends 4).

## Open ends

1. **30948700**: one reading of `container_theorem.md` Sec. 2 by a second referee, each pointer against its file
   (about an hour), would give it an independent grade.
2. **For the orchestrator or the user: the identification as trust base.** b439afee, 9ce2c912 and 13aaadad are exact |
   ACCEPTED relative to (nr2, ni2) = (q/2, -r/2), filed inside the tool 388e24d8; ni2 = -r/2 is CLAIM (M63 v9). Either
   one sentence in `knowledge/graph/README.md` ("an identification between two engines' coordinates is part of the
   tools' validation; results are exact relative to it") or a fact for the identification (then level propagation caps
   these three at CLAIM). R11 I71 (a) (q = 2 nr2 by hand) would raise CT's Remark C2 but not these.
3. **e6dbe69f's footing** (X40 v1, "relative to M25's line system"): M71's referee pointed it to 0daabb1d and e3024e53
   ("X40's continuation uses Prop. 2's elimination at all stages"). If it applies Prop. 2 (i) only, that part is
   ACCEPTED (M71 v9) and the grade stands; if it applies Prop. 2 (ii) or Props. 4-5 (in outline), the README's footing
   rule gives "accepted in outline" unless the tool convention exempts M25's line system. Whether the footing rule
   applies to tools is not written in the README; Theorem 1's grade did follow M25's (X40 v13).
4. `rounds/R10/IDEAS.md` (closed) I12, I13, I17, I59 and U3's reason state the plane chart AN as UNIT (I12: "is UNIT
   at 65521 (M61/IIA10W) and, with msolve master, at 65521 and 65519"); they should say "unchecked cluster outcomes
   (`JOBS.md`)". I3's state repeats the summary's "first order decides near L from stage 11 on" (corr. 4).
5. Pending (`JOBS.md`): the 0.11.0 run of the plane at 65519 (M61/IIA10W); the cluster-result check of M61/IIA10W,
   M84/MPLANE, M84/PCAPCK and M61's referee; then b9112a7a. M70's cluster outcomes (no answers) have had no check.
6. After the corrections: `swarm/sw facts render --out rounds/R10/STATUS.md` (the round's snapshot).
