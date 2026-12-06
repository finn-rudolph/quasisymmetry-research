Last updated 2026-12-05 21:57 by the record's referee of round 16 (Claude Opus 5.5)

# Review of the close of round 16: the graph merge and `rounds/R16/RESULTS.md`

Read: `rules/COMMON.md`, `rules/REFEREE.md`, `rules/close/RECORD_REFEREE.md`, `rules/close/GRAPH_MERGE.md`,
`knowledge/graph/README.md`. The record is the file of 5 Dec (204 lines, header 21:40). The merge's changes: no commit
touches `knowledge/graph/` since 39d6525 except two README edits. The working tree has 62 new facts, 35 edited facts
and `layout.toml`.

Each changed fact was checked against the verdicts it quotes, read in the reviews themselves:
- M142;
- X84 (`REVIEW.md`, `REVIEW_2.md`, `REVIEW_3.md` with addenda 1-4);
- X86 (`REVIEW_1.md` with its addendum, `REVIEW.md`);
- X78 (first review and addenda of 3, 4 (two) and 5 Dec), X75 and X73 (addenda of 5 Dec), X88, X83;
- M139, X80, X82, X76;
- X85, X87 (`REVIEW_1.md`, `REVIEW_2.md`, `REVIEW.md`), M141;
- X81 with X79's verdicts 8, 10, 11 and 14;
- M140, M136, M132, M138.

For the record I also read `LANES.md`, `JOBS.md`, `STRATEGY.md`, `rounds/R15/RESULTS.md`, `rounds/R15/JOBS.md` and the
git log of the round. The reading was split over six sub-agents by topic: the (T) leaves; M142 with X84 and X86; the
area condition; pressure; Q6; the jet route and censuses. I checked every status change and every statement change
against the review text myself. No computation was rerun.

Mechanical checks:
- every file cited by a new or changed evidence entry is tracked in git;
- `swarm/sw facts check` passes: 516 facts, 0 errors, 0 warnings.

The merge fixed the one warning older than it: 0e3b3ff8 assumed the refuted accd84a5. That lemma is now pointwise,
with no `assumes`. Its statement and grade are unchanged, so it is a tidy-up with no verdict to quote. The merge left
one status to the orchestrator, [9ff16166] (Sec. 4).

## Verdict

**The merge is sound in substance.**
- Every new fact quotes a verdict that exists, and states the review's result at the review's grade.
- The decisive status changes are right, each on an entry without `covers` at exact | ACCEPTED (M142 "The hypotheses
  and the nine steps", Link 6; X84 `REVIEW_3` addendum 4):
  - (N) [2f15dd88] partial -> proved;
  - (N_sigma) [7f470209] partial -> proved;
  - [b8ef555f] open -> proved;
  - (T) [a6f912ca] open -> partial, through its new part "(T) at h_F != 0" [a282cf5c].
- The other status changes are also right: [5362666b] open -> proved (X81 v1); [0f918f54] partial -> proved (X79 v8
  with X81 v2); [8e514852] superseded by [638b32fe]; [2f603818] open -> partial (X82 v1).
- No tracked fact's statement was changed.
- Nothing from M141's C17b or C19 entered the graph.

**I made 21 graph corrections, plus line rewraps; Sec. 1 lists them.** Those of substance:
- **Two frozen statements overstated their verdicts.** Both now have new ids:
  - the (T) fact: 36e10d47 -> a282cf5c, and with it the composition 24e9376e -> aaa52484;
  - the N = 0 question: b88d6c6e -> 866bc8b6.
- **One status was too strong.** [c1e7083a] proved -> partial: the isolation clause is numerical (M140 v2, v5; the
  review proposed the fact as "partial").
- **One level was too weak.** [29f45d4d] (b) CLAIM -> exact (X88 Relation 2, Important 2).
- **One leaf lacked the verdict that grades it.** [5e09f856]: K_0 != 0 at m >= 2/3 on r = 1 is closed only in M142
  Link 6.
- **Two out-of-date grades in the body:**
  - M141's helical family is cited as "CLAIM" in [256043c4], but it is ACCEPTED [1685d63f];
  - C17b is called "pending" in [3fc450df].
- **Scope:**
  - [4033d044]: K Kb = 0 is open for algebraic orbits too;
  - [d1f7594a]: "outside the degenerate branches";
  - [e8042d77]: the pole table is CLAIM;
  - [a282cf5c], [aaa52484]: complex h_F suffices; it is not needed.

**The record is accurate in its main line.** (N) is proved on the 5 Dec grades through M142. The grades of the (T)
leaves, the area condition, the pressure pole table and X81 match the reviews. The two items of its own are labelled
unrefereed: the composition on A (row 137, "my reading (unrefereed)") and the heuristic on the deficient stratum
(observation 3, "(heuristic, mine)"). The second label covers only part of what is the record's own (l. 164-165
below). About 30 corrections follow in Sec. 2. Those of substance:
- l. 11-12, 197-199: out of date since the merge finished and C17b ended (5 Dec 21:18).
- l. 49: the X78 v4 leaf is p < 1, not p = 0; as written, 0 < p < 1 is missing from the case list.
- l. 121-122: the memory failures were on two different systems, X79's SHU and X81's HSH/HXL.
- l. 146-147, 152: "every all-constants result is a valuation argument" and "both turn two-prime CLAIMs into
  certificates" overstate.
- l. 166-171: the K_0 = 0 stipulation was caught by the X86 lane, not by a referee. "rank <= p" was M141's own claim,
  not a brief premise.
- l. 180: two counts are mixed.

## 1. Graph corrections made

Every corrected file has `updated` set to the record's referee of round 16.

**Statements (new ids; every edge and reference updated in `knowledge/graph/`, `layout.toml` and
`statements/KNOWN_THEOREMS.md`)**
- **G1, 36e10d47 -> a282cf5c** ((T) at h_F != 0).
  - Old: "Conversely, the Zariski closure of a moving level-5 orbit on the recovery guard is such an S". This is false
    for a moving algebraic orbit, whose closure has dimension 1.
  - M142's "Proposed statement for the merge" says only: "an orbit on the recovery guard with Phi constant satisfies
    the eight rows at those values and passes them to its closure by step 7".
  - New: "a level-5 orbit on the recovery guard passes the eight rows to its Zariski closure, so the closure of a
    transcendental level-5 orbit there is such an S."
- **G2, 24e9376e -> aaa52484** ((T) at h_F != 0 gives (N)). Its statement embeds the reference to G1, so only the id
  changed.
- **G3, b88d6c6e -> 866bc8b6** (N = 0, open question). The gloss "its affine part is the generic position fibre of a
  dominant S" became "contains the generic position fibre of every dominant S". The affine part of X_P is the covered
  fibre of the rows, which contains the fibre of any dominant S (X88 v4, v5). The question itself is X88 open
  question 1 unchanged.

**Status, level and grade**
- **G4, c1e7083a** (symmetric stratum excess component): status proved -> partial.
  - The isolation of the six real Z_4^sigma points in Z_4 and Z'_4 is numerical: M140 v5, "Real dim-0 components at
    J = 4 exist (numerical, regular)"; float rank-14 Jacobians, v2. The Krawczyk certificates cover only the square
    8 x 8 symmetric system.
  - The exact | in-outline entry now `covers` all but the isolation, which is a numerical | none entry.
  - `depends_on` 7f4c1a9f was added.
  - The review proposed the fact as "(new, partial)". Its conclusion "Z'_4 is not empty" stands on the two certified
    points.
- **G5, 29f45d4d** (b), degree <= 17: level CLAIM -> exact; the grade stays accepted in outline.
  - Source: X88 Relation 2 and Important 2, "[29f45d4d] (b) should drop 'Level CLAIM'". Its CLAIM input, the
    velocity-boundary classification, is now X88 v6, ACCEPTED.
  - The missing own recomputation limits the grade, not the level.
  - `depends_on` beca9ab9 was added.
- **G6, 5e09f856** (p = 1, 0 < m < 1). The leaf K_0 != 0 at m >= 2/3 on r = 1 has no review of its own: X86
  `REVIEW_1` v1-3 stop at m < 2/3. M142 Link 6 closes it, under "Every leaf below is ACCEPTED".
  - Added the M142 quote and `swarm/M142/REVIEW.md#Link 6`.
  - Corrected the note, which credited this leaf to X86.

**Scope and wording**
- **G7, a282cf5c** (note) and **G8, aaa52484** (body): "complex h_F != 0 is needed" became "suffices". M142 Link 4:
  it "suffices for every choice of root", which is "stronger than the minimal set of profiles needed".
- **G9, 935284c5** (p > 1). The statement says "every complex profile". X84 R3 v4 uses Dx = h_F != 0 to rule out x
  identically 0, so a body line now points to M142 Link 6's last paragraph, which handles h_F = 0.
- **G10, 4033d044** ((R5)):
  - `missing` reads "the stratum K Kb = 0, and one-sided Q = 0 for transcendental orbits". [c398917b] covers complex
    data only off K Kb = 0 (M142 Errors 4).
  - The body says M140's finite forms matter "at h_F = 0 only" (they live on the guarded chart).
  - The census entry quotes M132 addendum 4, verdict 16, which its widened `covers` rests on.
- **G11, d1f7594a** (Question A): "outside its degenerate branches" restored, with a pointer to [46fd0f2d]. Source:
  M139 Relation, "Theorem C, outside its degenerate branches"; v9 and v11 need sigma_t, G, t, S not identically 0.
- **G12, 256043c4**: "M141's helical level-4 family, CLAIM" (X82's word of 4 Dec) replaced by a pointer to
  [1685d63f]. The family is ACCEPTED (M141 v1, v8).
- **G13, 3fc450df** `missing`: "Pending, not refereed: C17b (job 31661490)" became "Not refereed (state in
  `rounds/R16/JOBS.md`): C17b and C19". C17b ended 5 Dec 21:18 (continuation C17b2), C19 at 14:56, and 31661490 was
  only C17b's first job.
- **G14, df5cb0e8** (p-curvature lemma) note: "expected 0 at 17, empty from p = 19 on" became "expected empty from
  p = 19 on". The lemma gives a lower bound only (M141 Important 1), and the old wording read like a C19 result.
- **G15, e8042d77** `missing`: the three-type pole table is now marked "(CLAIM: the entry below)". X87 R1 v6; R2
  Relation, "The rest of that table stays CLAIM".
- **G16, eff94faa** body: "should apply to the fast-speed and divergent-spin poles" became a question, as X87 open
  questions 1-2 ask it.
- **G17, 28d6e278** note: "h_F = 1818 d^2/25 on the reflected branch" is wrong. It is 1818 d^2/25 on the stationary
  branch and 1818 c^2/25 on the reflected one (X78 add. 4 Dec, the reflected-branch step).

**`depends_on` (no level changes)**
- **G18, bd5c8b3e**: beca9ab9 added. X88 v3 and v5 use the velocity boundary, P = 4n + 26 / 4n + 30.
- **G19, 0e11e0c0**: bd5c8b3e added. "Every S at h_F != 0 is a threefold" rests on dim S <= 3.
- **G20, 2492410d**: 54fb1e1b added, to both entries. Sector (b) and "only strict invariant shear remains" rest on
  54fb1e1b (b), (d) (`reflected_jordan.md`).
- **G21, 73fb89f3**: d5aef20e added. (E'_J) and its converse use "level-5 solution = X-orbit with constant Phi".

**Line lengths:** 28d6e278, e8042d77 and c1e7083a rewrapped to 120 characters (no content change).

## 2. Corrections the record needs (`rounds/R16/RESULTS.md`)

Current text first, then the correct text. Line numbers are those of the file as it stands.

**Header and summary**
- **l. 6-7**:
  - Current: "X84 `REVIEW_3` addenda 1-4."
  - Correct: "X84 `REVIEW_3` addenda 1-4, and the X86 `REVIEW_1` addendum of 5 Dec (verdicts 11, 12; c4e3d6f)."
- **l. 11-12**:
  - Current: "Fact ids are those before this round's graph merge, which runs beside this record. The graph still lists (T)
    as open and (N) as partial."
  - Correct: "Fact ids are those before this round's graph merge unless marked new; the ids of new facts are in
    `RESULTS_REVIEW.md` Sec. 3. After the merge, (N) [2f15dd88], (N_sigma) [7f470209] and [b8ef555f] are proved, and
    (T) [a6f912ca] is partial, with its part (T) at h_F != 0 [a282cf5c] proved."
- **l. 27**:
  - Current: "and for real data every bounded curvature pole excluded at level 6 (X87)."
  - Correct: "and for real profiles every bounded curvature pole on an algebraic lower orbit excluded at level 6 (X87),
    all on X28's branch (eta nu != 0)."
- **l. 29**:
  - Current: "The dense jet route to (AX)(i) is a NO-GO (M138)."
  - Correct: "The dense jet route to an exact (AX)(i) at stage 11 is a NO-GO (M138, accepted; the degrees are CLAIM)."

**Sec. 1.1**
- **l. 49**:
  - Current: "p = 0, and m = p > 0: X78 v4."
  - Correct: "p < 1, and m = p > 0: X78 v4 (add. 5 Dec)."
  - Why: v4 excludes all of p < 1 (p = 0; x bounded with 0 < p < 1; 0 < m < p < 1): X78 add. 5 Dec table, row "p < 1 |
    verdict 4"; M142 L6, "Generic position prime, p < 1 or maximal centre".
- **l. 51**:
  - Current: "X84 R3 v3, then X86 for every rate branch and every K_0 (`REVIEW_1.md`; `REVIEW.md` v1-4)."
  - Correct: "X84 R3 v3; the rate branches F_0 = 0, r != 1 by X84 R3 v6 (V1-V5), the rest by X86 (`REVIEW_1.md` with its
    addendum, using V6, V7 of R3 add. 2; `REVIEW.md` v1-4), every K_0; the boundary K_0 != 0 at m >= 2/3 on r = 1 only
    in M142 L6." (M142 L6, rate branches.)
- **l. 52-53**:
  - Current: "the unforced conics (X84 R3 v1, v2, v4, v5, add. 1-4); the case p - m_+ < 1/2 with omega_F != 4 is
    elementary."
  - Correct: "the unforced conics (X84 R3 v1, v2, v4, v5, add. 1, 3, 4); the case m < p, p - m_+ < 1/2 with omega_F != 4
    is elementary (X78 v4, add. 5 Dec; M142 L6)."
  - Why: addendum 2 is V6 and V7 at p = 1.

**Sec. 1.2**
- **l. 80**:
  - Current: "(X80 v2, v5, ACCEPTED)".
  - Correct: "(X80 v2-v3, v5, ACCEPTED)".
  - Why: "iff kappa and sigma are constant" rests on v3's axial strain formulas; X80 Relation merges v2 and v3.

**Sec. 1.3**
- **l. 103-104**:
  - Current: "(X87 v1, ACCEPTED, an exact rational Macaulay certificate)".
  - Correct: "(X87 v1, ACCEPTED, exact: a rational Macaulay certificate at X != 0, a standard basis [1] over Q at
    X = 0)".
- **l. 104**:
  - Current: "This closes the bounded type for physical data."
  - Correct: "This closes the bounded type on algebraic lower orbits for real profiles; for complex profiles X = 0,
    +-1 and the paired case are excluded in outline (X87 v2-4), the generic case is CLAIM (v6)."
- **l. 110-112**:
  - Current: "After the review, C19 found no survivor outside X31's and the helical family at p = 19 (JOBS, 5 Dec
    02:12-14:56; unrefereed). C17b2 is still running."
  - Correct: "After the review, C19 found no non-Killing survivor (orders <= 40) outside X31's and the helical family at
    p = 19 (JOBS, 5 Dec 02:12-14:56). C17b finished at 5 Dec 21:18 (continuation C17b2): 944 non-Killing survivors
    outside the two families at p = 17. Neither is refereed; their late referee is running (87baa3e)."

**Sec. 1.4**
- **l. 117-118**:
  - Current: "Its members are regular (v3, in outline by footing)."
  - Correct: "Its members are regular (v2, v3: accepted in outline, by the footing [54ffed61], [8e514852] (a) and v2's
    Sec. 4)."
- **l. 119**:
  - Current: "The spherical family at k^2 = 1/11 (v4(a), ACCEPTED) is force-free and has no elliptic axis."
  - Correct: "The spherical family through X19's field at k^2 = 1/11 (v4(a), ACCEPTED) is force-free, carries a
    non-Killing mode at every member, and has no elliptic axis."
  - Why: k varies along the family.
- **l. 121-122**:
  - Current: "That system failed at 348 GB, at 344 GB twice and at 1.28 TB."
  - Correct: "That sector defeated msolve at 348 GB (X79's SHU1/2 on X79's universal system, R15), at 344 GB twice
    (HSH1/2) and at 1.28 TB (HXL1), the last three on X81's hodograph rows."
  - Sources: `rounds/R15/JOBS.md` l. 108-113; R16 JOBS rows 50, 52 and HXL1. Whether the two systems have the same
    candidates is X81 open question 4. The review's own Important 3 conflates them.
- **l. 124**:
  - Current: "(SI_w) gives nothing below order 5 (ACCEPTED)."
  - Correct: "(SI_w) gives nothing below order 5 (ACCEPTED at order 3; order 4 through the reversal parity, accepted in
    outline; [43a6f663])."
- **l. 128-129**:
  - Current: "M132's twisted census found exactly P*'s predicted conjugates at 53 and none at 61".
  - Correct: "M132's twisted census found exactly the two predicted reductions of P*'s conjugate (gam^2 = 3) at 53 and
    none at 61 (CLAIM per prime; M132 add. 5 Dec, verdict 16)".

**Sec. 2, the table**
- **Row 136, last column**:
  - Current: "X83 v2 (parabolic fan)".
  - Correct: drop it. X83 v2 is the flat data at X = 0, which "no longer arises for (T)" (X84 Summary). The open h_F = 0
    surface nodes are in X84 open question 2 and X83 `tree.md` (R nodes 0 < w < 1, w = 1).
  - Also, for "threefolds at h_F = 0": M142 says the threefold leaves "are stated uniformly, including h_F = 0" (L6,
    last paragraph). It grades only h_F != 0 and names only the surface question as open (Important for the merge).
    Better: "threefolds at h_F = 0 (the leaves are uniform there by M142 L6; not graded)".
- **Row 137**:
  - Current: "and X80 v2".
  - Correct: "and X80 v2-v3".
  - The "my reading (unrefereed)" label is present, and the pointers say what the row attributes to them: X80 open
    question 1; M142 Important, "The real nonzero-h_F part of (R5) also follows locally". The graph has the same
    composition as an unrefereed body note in [d1f7594a].
- **Row 139**:
  - Current: "the complex deficient stratum".
  - Correct: "the complex deficient stratum (complex germs only)".
  - Why: real varying-curvature orbits always have rank 7 (X87 R1 v3); X85 Next steps 4: "It only changes the rank
    count on complex germs".
- **Row 141**:
  - Current, Open input: "the dense route is a NO-GO (M138)"; Where it lives: "M138 v12; M136 add."
  - Correct, Open input: "(AX)(i) exact at stage 11: only by M93's characteristic-0 lift or a new idea (the dense route
    is a NO-GO); (R5_sigma): the finite set of S_2 and codim >= 3 in S_1, beyond plain F4 at 380 GiB".
  - Correct, Where it lives: "M138 Verdict on the lane, What it answers; M136 add. 5 Dec; [7e390078], [a728cf66]".
  - Why: v12 is the D_H verdict, not the NO-GO.

**Sec. 3, observations**
- **l. 146-147**:
  - Current: "Every all-constants result of the round is a valuation or leading-face argument with the constants
    symbolic".
  - Correct: "The decisive all-constants exclusions of the round are valuation or leading-face arguments with the
    constants symbolic".
  - Why: X85 v2-4 and X87 R1 v1-4 are symbolic linear algebra, M141 v1 an exact solve, and X87 v1 at X = 0 a standard
    basis over Q. Some (T) leaves also eliminate over the rates and (o, eta, chi), over number fields of degree 8-30
    (X86 `REVIEW_1`, What it answers).
- **l. 148**:
  - Current: "M136's ST2 and S1R3 at 380 GiB".
  - Correct: "M136's ST2 at 380 GiB and its rung-3 system S1R3 at 380 GiB or msolve's 44 h timeout (332 GiB at 65537)
    (M136 add. 5 Dec)".
- **l. 151-152**:
  - Current: "X81's valuation-at-p device is a second tool of this kind. Both turn two-prime CLAIMs into certificates."
  - Correct: "X81's valuation-at-p device turns modular minors into characteristic-0 statements for every value of one
    free parameter (X81 Tools; used in v11(a), proposed for the two-prime screens in Next steps 2). X87's certificate
    turned a two-prime CLAIM into a certificate."
- **l. 156-157**:
  - Current: "on analytic tubes on X28's branch, [5c4e1065] reduces to kappa constant on an arc (X85 v5, conditional on
    X82 open question 5)".
  - Correct: "on analytic Euclidean tubes with a closed elliptic axis whose germ lies on X28's branch with eta nu != 0,
    [5c4e1065] reduces to kappa constant on an arc (X85 v5, ACCEPTED as a conditional statement; for every tube it
    needs X82 open question 5)".
- **l. 161-162**:
  - Current: "The complex ranks drop only where -sigma +- i/kappa^2 is constant".
  - Correct: "On varying-curvature orbits the ranks drop (5 of 6 at level 5, 6 of 7 at level 6) only where -sigma +-
    i/kappa^2 is constant, a stratum not known to be nonempty" (X85 v3, X87 R1 v3).
- **l. 164-165**:
  - Current: "Whether `swarm/X73/one_slope.md` transfers is untested (heuristic, mine)."
  - Correct: "The analogy and the possibility that `swarm/X73/one_slope.md` transfers are my own unrefereed heuristic,
    untested."
  - Why: the label must cover the analogy and the "If it does" sentence too.
- **l. 166-167**:
  - Current: "Stops and stipulations were reversed within hours, by the next referee. Examples: X83's stop, X84's conic
    stop, REVIEW_3's K_0 = 0 (Sec. 1.1)."
  - Correct: "Stops and stipulations were reversed within hours: X83's stop and X84's conic stop by those sessions'
    own referees (X83 review, Stop criterion; X84 R2), and REVIEW_3's K_0 = 0 by the X86 lane ('which the lane
    caught', X86 `REVIEW_1`, What it answers)."
- **l. 169**:
  - Current: "M140: the symmetric stratum was missed, so (E_5) became (E'_4);"
  - Correct: "M140: the brief's count missed the symmetric stratum, so its 'Z_J empty for J >= 4' ((E_4)) is false, and
    the referee replaced the lane's target (E_5) by the weaker (E'_4) (M140 v5, Important);"
- **l. 171**:
  - Current: "M141: 'rank <= p'."
  - Correct: "M141: that the census at p = 7, 11, 13 could decide (M141 Premise check). 'rank <= p' was the lane's own
    mechanism (l. 109), not the brief's."
- **l. 174-175**:
  - Current: "M142 uses reality in s3, s4 and s9".
  - Correct: "M142 uses reality in s2-s4, s6 and s9, in the original physical units in s4 and s9 (M142 Link 4)".
  - Why: s2 gets h_F < 0 from the real definite Hessian; s6 works on the real arc, b_s = conj(a).
- **l. 180**:
  - Current: "M141's T-constant leftovers at p = 13 on nu^2 k0^2 = 3 (608 of 704 leftovers)."
  - Correct: "M141's leftovers at p = 13 on nu^2 k0^2 = 3 mod 13: all 312 T-constant ones (T0 = -nu k0^2) and 296 of the
    392 T-varying ones, 608 of 704 (M141 Important 3)."

**Sec. 4**
- **l. 196**:
  - Current: "cluster node exclusions, pinning, `run_slices.sh` (7e6a1a4)."
  - Correct: "cluster node exclusions and pinning (9b2adef, 89aa2a8), `run_slices.sh` (7e6a1a4), how to write a cluster
    job (7af8e7d)."
- **l. 197-199**:
  - Current: "The graph merge." and "Cluster: C17b2 still running, and C19 unrefereed."
  - Correct: drop "The graph merge." (done in this close; it waits for the orchestrator's commit). Then: "Cluster: C17b
    (finished 5 Dec 21:18) and C19, unrefereed; their late referee is running (87baa3e)."

**Optional precision** (correct as written, but a reader may misread):
- l. 17: add "in the guarded form (M142)" after "complex profile".
- l. 21: "not on eliminations over the parameter space" is loose. See the l. 146-147 entry for the leaves that
  eliminate over the rates.
- l. 28: "(two-prime)" after "reflected members" (X81 v14).
- l. 91-92: X76 add. v12 holds for C != 0 on regular shells with |B| nonconstant on dense tori.

Checked and correct, beyond the above:
- the round's span and the commits in l. 5 and l. 28;
- the 20 h from 5d3fc28 (4 Dec 22:25) to 3b06f70 (5 Dec 18:12);
- "20-25 %" (STRATEGY l. 357);
- the frontier sequence 5 -> 3 -> 1 -> 0;
- M142 Links 1 and 4, Errors;
- the "twelve vs thirteen" count;
- Sec. 1.2 apart from l. 80;
- X85 Important and v1;
- X87 R1 v1-4 and R2 v1;
- the 1-200 s vs 6600 s comparison;
- M138's 1.2 TiB;
- M140's (E'_J) grades;
- the process paragraph: lane times, sessions, the suspension and the outage, API credits from 13:45;
- the X81 repair item: `diagonal_exact.py` still calls undefined names at HEAD.

## 3. Ids of the record's results (new facts of this merge)

| Record | Fact |
|---|---|
| l. 14-18, 35-43 the composition; (N), (N_sigma), Theorem 1 | aaa52484; 2f15dd88, 7f470209, c288533e; b8ef555f |
| l. 15, 44 (T) at h_F != 0; (T) at h_F = 0 | a282cf5c (part of a6f912ca); open 30ee138c |
| l. 35-36 W != 0; M142's real (R5) at h_F != 0 (rows 136-137) | 9307579c; 38754102 |
| l. 45 dim S <= 3; velocity boundary | bd5c8b3e; beca9ab9 |
| l. 46 surfaces (X84 v1; X83 v1; X75 add.) | 0e11e0c0; 1acb4528, 0d12eb98; b400eeac |
| l. 47 dominance, X78 v4 | 5d4db2d5 |
| l. 49-53 m = p = 1; C7; p = 1, 0 < m < 1; p > 1 | 669e3fa2; 28d6e278; 5e09f856; 935284c5 |
| row 136 N = 0 (X88 open question 1) | 866bc8b6 |
| l. 76-79 B (M139, X80); shells; Theorems C, D | 2b5e496e; 2f12e9fa; 958cc407 |
| l. 80-83 axis reduction; single-point test; algebraic axes; Prop. 7 | 79ea58dd; 065f135c; 44cf2841; f1cc4d3d |
| l. 77 A open; its degenerate branches | d1f7594a; 46fd0f2d |
| l. 84-90 X82 (a); (b)-(c); single-point test with pressure; the branch question | c4785b0e; 256043c4; f169f79b; 00ab7b15 |
| l. 98-100 (CC_p); level-5 ranks; level-6 ranks; level-6 exporter | 121e6f10; f485e47f; 384b89d8; a6ca8763 |
| l. 101-106 pole table: r = -1/2; real r = -1; complex; open complex; algebraic (R6_p) | 7beb21a4; eff94faa; aa7fb221; 316f73f3; e8042d77 |
| (R6_p), (T_p), the deficient stratum (row 139, observation 3) | c94dfb8a; 0b7ac780; ebb25eb6 |
| l. 107-112 helical family; p-curvature lemma; census | 1685d63f; df5cb0e8; open 3fc450df |
| l. 116-122 X81 v1-v3; v4(a); v8(a); reflected members; open sector | 5362666b, 638b32fe; bebf5a9c; 176e14b0; 2492410d, 54fb1e1b; beabaee1 |
| row 140 exceptional loci; X81 open questions 5, 6 | 5b51296f; 2361a749, 5057053f |
| l. 124-126 (SI_w); (E'_J); symmetric stratum; (E'_4); Z_5^sigma | 43a6f663; 73fb89f3; c1e7083a; 2c0a7c6b; fe3b2be2 |
| row 141 (R5_sigma) on D a != 0 | a728cf66 |

## 4. Outside the task

- **[9ff16166]** (N near the circle without a tube bound) stays open. Its statement names the level-<=4 form (M126
  Theorem 12 without its frequency hypothesis) as "equivalent" to the field form, and (N) gives the field form only.
  [2f15dd88]'s note says the old missing item "thin tubes" is settled. Both are true as written, but the status of
  9ff16166 needs the orchestrator's decision: either the equivalence holds and it is proved, or the statement should
  be split.
- **[df5cb0e8]**, the M141 referee's own p-curvature lemma, carries the grade ACCEPTED that the same referee gave it
  (M141 v3). The README lists "a referee's own finding" under grade `none`, and COMMON.md calls one's own checks
  internally checked. I left the grade because the verdict names it. The rule question is for the user; the status is
  proved either way.
- **The P2 mode at k^2 = 1** is attributed to X17's translation seed [906451f7] (X81 Relation, followed by the
  merge in [906451f7] and [bebf5a9c]). The mode lives at the rotational seed chi = phi + arsinh(z/R), which is
  [05e4f39e]'s. The X81 referee should confirm before the next merge moves it.
- **Missing edges:**
  - [54fb1e1b] (c) uses X79's nine necessary equations from [6d396765] without a `depends_on` edge. The edge would
    cap the entry at CLAIM, because [6d396765] is partial although the part used is in outline. This is a structural
    gap: the part used should become its own fact.
  - [0d12eb98] uses X75's bounded-spin proposition (in [c398917b]) without the edge. No level changes.
- **C17b's 944 survivors at p = 17** include 408 T-constant points. Nothing from them may enter KNOWN_THEOREMS or the
  graph before the late referee's p-curvature test.
- **X82 open question 5** still calls M141's family "CLAIM, not refereed". The family is now [1685d63f], ACCEPTED. Its
  wording "a pressure analogue of (R5)" should read (R6) (X85 review, Premise). [00ab7b15] states it as X82 did; a body
  note pointing to X85 would help the next reader.
- **X78 REVIEW l. 1174** (the C7 scope) gives h_F = 1818 d^2/25 without naming the branch. The reflected branch has
  c^2.
