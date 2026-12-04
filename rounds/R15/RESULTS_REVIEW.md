Last updated 2026-12-03 21:25 by the record's referee of round 15 (Claude Opus 5.5)

# Review of the close of round 15: the graph merge and `rounds/R15/RESULTS.md`

Read: `rules/COMMON.md`, `rules/REFEREE.md`, `rules/close/RECORD_REFEREE.md`, `knowledge/graph/README.md`;
`RESULTS.md` (file of 3 Dec 20:47, 187 lines); the merge's changes (no commit touches `knowledge/graph/` since
79a77b6; working tree: 32 new facts, 30 edited facts, `layout.toml`). Each changed fact was checked against the
verdicts it quotes, read in the reviews themselves: X75, M137, X78 (first review and Addendum 2026-12-03), X76, X77,
X79, M136, M132 (Addendum 2026-12-03 08:55, with verdict 7 of the first referee), M120 (Addendum 2026-12-03), and
`swarm/ORCH/referee_round3.md#X25` for the restated X25 fact. For the record also `LANES.md`, `JOBS.md`, the git log
(131e2f4, b7b0bb6, 4f41b8b), `swarm/M138/result.md`, X75's and M136's `result.md`, X79's `modes/continuation.md`.
The reading was split over four sub-agents by review (X75/M137/X78; X79; X76/X77; M136/M132/M120); I checked each
proposed correction against the review text before applying it. No computation was rerun. Mechanical checks: every
file cited by a new or changed evidence entry is tracked in git; every quoted verdict fragment occurs in the cited
review (markdown stripped), apart from the paraphrase inherited from fc7022a9 and a few dropped line references.

## Verdict

**The merge is sound in substance.** Every new fact quotes a verdict that exists and states the review's result;
every proposal in the reviews' "Relation to the graph", "Open questions" and "Important" sections is in the graph;
nothing was added without a verdict. The status changes are right: 7be14893 and 97361f4f proved (CERT21F, M120 add.,
grade 1, entries without `covers`), fc7022a9 superseded by 95164b5b (only its last sentence was out of date, X79
Important; the old grade "in outline" kept), 58f63063 ACCEPTED (M137 v1, v3, v4), c398917b proved ACCEPTED (X75 v1
with M137 Important 1 and v2).

I made 25 corrections, none of which changes a status. Four are footing errors, where a grade or level was stronger
than what the result rests on (G1-G4). One is a wrong statement in a new open question, which now has a new id (G17,
60f03aed -> 7e390078). One is a scope overstatement (G9: "none is non-Killing" for the level-5 census). The rest are
missing hypotheses, stale sentences or wording. `swarm/sw facts check` passes: 454 facts, 0 errors. Its one warning
is older than the merge (0e3b3ff8 assumes the refuted accd84a5).

**The record is accurate in its grades and verdict numbers, with about 35 corrections below.** Those of substance:
- l. 14: the algebraic (R5) theorem is for real data, or complex data with k not identically 0.
- l. 19-20: the strata. The stratum where the slope is stationary to order exactly 1 (S2) is finite, not Killing,
  and l. 61 counts the order of stationarity off by one.
- l. 21, 101-102, 129: the equivalence "Killing iff K(|K|^2) = 0" needs F != 0 and |B| nonconstant on a dense set of
  tori.
- l. 106: "No curvature-only subsystem short of flatness forces the fibre loop" states a theorem. The review only
  says that none was found.
- l. 158-159: X79's Next steps 5 asks for a smaller system for SHU, not for more equations.
- l. 171-172: "signing" the excess. The excess is always >= 0; the open point is whether flatness forces it to vanish.

The rest are scopes, pointers, the missing fact ids, and one count (l. 81: 24500 steps, of which the last 23500 ran
in CERT21F's 14 h 17).

## 1. Graph corrections made

All corrected files have `updated = "2026-12-03 21:15 by the record's referee of round 15's close"`.

**Footing (README, "An entry's grade is no stronger than its footing")**
- **G1, 936d52e4** (finite type of V(B)). The last clause of the statement, dim ker J_L = 5L + 13 + (d - 6), combines
  the finite-type count with the strain form 96de3ac4, which is in outline (X79 v1). The ACCEPTED entry now has
  `covers` = all but that clause. A second whole-statement entry, proved | accepted in outline, depends on 96de3ac4.
  Status stays proved.
- **G2, deae1a77** (off-round axis drops), exact | ACCEPTED entry for (1, 2). Its exact grade rests on X18's ranks at
  two primes and the exact rank over Q. The strain-form engine is the referee's independent cross-check (X79 v5), so
  96de3ac4 moved from `depends_on` to `checked_by`.
- **G3, 8e514852** (axis germs). Part (b), "every exceptional member has a germ at its axis", goes through
  exceptional => a germ at an ordinary centre (54ffed61) and the first prolongation of 936d52e4
  (`modes/continuation.md`, Claim). Added `depends_on` 54ffed61 and 936d52e4. The level is now exact, because
  54ffed61 is exact; the grade stays in outline, and the note says why.
- **G4, 6d396765** (angular sectors):
  - First entry: grade ACCEPTED -> accepted in outline. The statement decomposes a germ by its angular exponent
    (8e514852 (a), in outline; X79 v14 frames the sector results in item 10(a)). The note keeps the verdict: the
    sector computations themselves are ACCEPTED (exact, computer-assisted).
  - Second entry: level proved -> exact (footing on 8e514852).
  - Third entry (two-prime CLAIM): `covers` now names the Rabinowitsch guards of TSC, JTR (ell V0 t g (ell - t)) and
    ROR (mu a b (1 - b)(-a - 2 mu (1 - a)^2)) (X79 v15). A result with free parameters holds off its guards only.
  - `missing`: "(v) unrefereed beyond CLAIM" -> "(v) CLAIM (verdict 13: an independent engine for the lambda = i
    Jordan system and a check that the case split is exhaustive are missing)".

**Statement and scope**
- **G17, 60f03aed -> 7e390078** (S_2 open question). "where D a is real and S_2 means that the slope has a double
  zero at the symmetry point" is false: at a symmetry point a = i gam/k is never zero. M136 REVIEW open question 5:
  "D a = KC1 is real; S2 means the real part of the slope has a double zero there". The statement is corrected, so
  the fact has a new id, 7e390078. The old fact was new in this merge and uncommitted, so it was renamed, not
  superseded.
  - References updated in e4580e3d, 4033d044, `layout.toml` and `statements/KNOWN_THEOREMS.md` l. 179.
  - `missing`: "ST2 ... decides it at CLAIM level if it finishes" -> ST2 at 65521 out of memory at 398 GB (JOBS
    12-03 18:37), 65537 running.
- **G9, 4033d044**:
  - New CLAIM census entry. `covers` ended "none is non-Killing". The quoted verdict says only that a level-5 census
    at these primes would repeat M132's, whose non-Killing points are the reductions of P*. P* fails level 5 over C,
    but mod p that the reductions fail level 5 was tested only at 13, 41 and 53, by the brief writer
    (`swarm/M136/brief/test1_controls.txt`, unrefereed).
    - New covers: "every non-Killing one is a reduction of P*, which fails level 5 over C (mod p the reductions at
      13, 41 and 53 fail the level-5 W-filter: the brief writer's test, unrefereed)".
    - p = 13, 17, 29 are M132 verdict 7, so `#7` and its text were added to the refs and the quote. The control
      file was added to `files`.
  - `missing` (c): "the complex strata K Kb = 0 or one-sided Q = 0" -> "the complex stratum K Kb = 0, or one-sided
    Q = 0 for transcendental orbits" (X75 REVIEW, open question 3). Algebraic orbits with one-sided Q = 0 are covered
    by c398917b.
- **c398917b**, body: the same precision ("Not covered: the complex stratum K Kb = 0, and one-sided Q = 0 on
  transcendental orbits").
  - Also: `checked_by` msolve instead of `depends_on`; X75's certificates use Singular only, msolve ran only in the
    referee's cross-checks.
  - Also: "..." added where the verdict-1 quote drops a clause, and "z = 0" -> "z identically 0" (M137).
- **G18, e4580e3d**, body:
  - Bullet 1 gains the scope "k gam bet != 0 at its symmetry point".
  - Bullet 2 read "an input built from the W_n cannot give [1]" next to "Every [1] obtained with them stands". It now
    says, as M136 v1: "a rung or top input built from the W_n cannot give [1] once N_2, N_4, N_6 meet {D a = E_1 = 0}
    with T != 0, as they do at the top (L2's read-out (A))".
- **190c9e49**, body: "K is Killing iff K(|K|^2) = 0" gains its hypotheses (Euclidean full-profile equilibrium,
  F != 0, |B| nonconstant on a dense set of tori; X77 v2).
- **4b61b244**, body: the same hypotheses. Also, 2f603818 is not "the one scalar condition", which is 5c4e1065; it
  is now listed as "the other half of the strain".
- **a5f03b8f**, body: "At h_F != 0 a logarithmically regular polar prime therefore has unbounded quadrupoles"
  credited the ACCEPTED result alone. It needs X78 v5(a) (CLAIM), and the h_F = 0 clause is v5's, not 29f45d4d (c).
  Rewritten with both CLAIM sources.
- **cb872ec6**, body: "What is excluded: ... the angular sectors of [6d396765]" -> "parts of the angular sectors
  (exact at generic Hessians and on slices, two-prime CLAIM for the full TSC, JTR, ROR sectors; the invariant-shear
  sector undecided)".
- **26a5016c**, body: "E_all has unbounded codimension in the data if nonempty" now points to its source, 8e514852
  (c) (X79 v11(b), in outline; for round axes conditional on the continuation), not to 54ffed61.
- **85a384b9**:
  - Entry 1: "..." where the verdict-7 quote drops a clause.
  - Entry 2: `covers` gains "(generic-plane and random-target caveats)" (M132 add. 3, Errors 3).

**Dependencies (`depends_on` vs `checked_by`)**
- **58f63063**, M137 entry: Singular -> `checked_by`. M137 decides with sympy; Singular was the referee's
  re-decision.

**Stale or garbled text**
- **G19, 7be14893**:
  - Note: "`PROOF_B.md` still reads CONDITIONAL" -> marked proved on 3 Dec (4f41b8b, after the merge).
  - Note: "(keep it: the only copy)" -> kept, with a durable pool copy of the same sha256 (ORCH/CERTCOPY, JOBS
    12-03 13:44).
  - CLAIM entry: its `verdict_refs` cite the Addendum 2026-12-03, but the quote had none of its text. Added the
    UNIVPURE7 grade-3 text, and "and UNIVPURE7" to `engines`.
- **30948700**: "the only open input left is the (ii-a) first target" -> "was ... (proved in round 15, bullet
  above)".
- **4fdfb117**: "The Missing below" -> "above" (the render prints Missing first). The old bullet "The s0 = 0 piece
  shrinks ..." is now prefixed "Before round 15:".
- **71997388**: "(stage 17, one prime)" -> "(stage 17, one prime; exact since CERT21F ...) ... this was Theorem 1's
  hypothesis at CLAIM".
- **f55883cb** (missed by the merge): "At finite stages (exact at stage 15 on h0 = 0 ..., at stage 17 on two lines)"
  -> "proved at stage 17 on the whole plane g0 != 0 ... by [7be14893] (CERT21F); this does not decide stage 10 (M120
  add., What it means 2)".
- **c0905ea4**: "the mod-p probes of [7be14893]" -> "the exact certificate (CERT21F) and mod-p probes of [7be14893]".
- **796115d9**: the merge's insertion split a sentence from its citation. It now reads "... tested in the Boozer form
  only (reports/...); in (W) they are excluded only near the axis (no (W) generator C^1 up to the axis; X76 REVIEW,
  verdict 5)".
- **2e5d241d**, body: "near the axis ... fail (W)" -> "have no (W) generator C^1 up to the axis" (X76 v5's scope).
- **3ce08a68**: X77 Relation (v9) asked that the old open question "can a second curvature equation (Ric(B,u) = 0 or
  Ric(u,u) = 0) still be solved ...?" now read "the pair {Ric(B, B), Ric(B, K)} is still open". The merge appended
  the new sentence and kept the old one; the old one is removed.
- **29f45d4d**, C7 note: the curve Ec = (c+g)/(8d), ... is the residue curve of X78 v6. The "g-family" is its
  diagonal g = d - c, c' = d' = 1/8, not the curve itself.

**Not changed (optional, for the orchestrator):**
- 29f45d4d entries (b), (c), C7 and 051b4d93's C1 entry could list the row exporters c0286807, 64f35a61 (and
  6ef55225) in `depends_on`. No level changes.
- Frozen statements whose wording could be clearer: 29f45d4d (b), "the pole order of k" means p = 1; e4580e3d
  (iii), "the five symmetric constants free" means state and constants jointly.
- 95164b5b keeps fc7022a9's paraphrase as its verdict string. The source (referee_round3 X25) says "ACCEPTED in
  outline"; the grade words match.
- d062b43e and cd3e43ce drop the line references "(Section 2, l. 38-45)" and "(Section 1; result.md l. 13-34)"
  from their quotes without "...".

## 2. Corrections the record needs (`rounds/R15/RESULTS.md`)

Current text first, then the correct text.

**The one-paragraph summary**
- **l. 14**:
  - Current: "No algebraic non-Killing level-5 orbit with w_0 != 0 exists, at any constants (X75 v1 with M137,
    ACCEPTED)."
  - Correct: "No algebraic non-Killing level-5 orbit with w_0 != 0 exists, at any constants, for real data (over C
    where k = K Kb is not identically 0) (X75 v1 with M137, ACCEPTED; [c398917b])."
- **l. 19-20**:
  - Current: "the stationary strata are Killing, the generic one is open above rung 2 (M136, CLAIM; Sec. 1.2)".
  - Correct: "where the slope is stationary to order >= 2 it is Killing, where it is stationary to order exactly 1
    the level-5 set is finite, and the generic stratum is open above rung 2 (M136, CLAIM; Sec. 1.2; [e4580e3d])".
  - S2 has D a = 0 and is not shown Killing (M136 v4-7).
- **l. 21**:
  - Current: "For flat full-profile equilibria, Killing reduces to one scalar".
  - Correct: "For flat full-profile equilibria with F != 0 and |B| nonconstant on a dense set of tori, Killing
    reduces to one scalar" (X77 v2).

**Sec. 1.1**
- **l. 34**: "(new fact; item (b) of [4033d044] settled)" -> "([c398917b]; item (b) of [4033d044] settled)".
- **l. 35**: "What remains on the guarded chart is (T) (`swarm/X78/BRIEF.md`)." -> "What remains on the guarded
  chart is (T) [a6f912ca] (`swarm/X78/BRIEF.md`)."
- **l. 37**: "(X75 v9, CLAIM)" -> "(X75 v9, CLAIM; [29f45d4d] (a))".
- **l. 39**: "(constant centre residue at regular polar primes, v3, ACCEPTED)" -> "(constant centre residue at
  logarithmically regular polar primes with bounded quadrupoles, v3, ACCEPTED; [a5f03b8f])".
- **l. 41-42**:
  - Current: "Bounded centre at p = 1 and a stationary square-root wall at h_F != 0 are excluded (C7, C8, CLAIM;
    computations reproduced in the referee's engines)."
  - Correct: "At a generic position prime of a dominant threefold a bounded centre at p = 1 is excluded (C7); at a
    logarithmically regular polar prime with h_F != 0 a stationary centre is excluded (C8) (both CLAIM; computations
    reproduced in the referee's engines; [29f45d4d] (b), (c))."
  - Source: the statements of C7 and C8.
- **l. 44-45**:
  - Current: "also at omega_G = l_FG = 0, the symmetric constants of P*".
  - Correct: "also at the profile with omega_G = l_FG = 0 (as at P*), the other five constants unchanged".
  - These are P*'s symmetry conditions, not its values (X78 add., Relation, proposed text).
- **l. 48**: "(X78 add., a new trust-base fact)" -> "(X78 add., The level-six rows; [195cd454])".
- **l. 49**: "(C1, CLAIM)" -> "(C1, CLAIM; [051b4d93])".

**Sec. 1.2**
- **l. 61**:
  - Current: "Four strata S_j, j the order of stationarity of the slope a = g/K at the symmetry point".
  - Correct: "Four strata S_j: D a = ... = D^(j-1) a = 0 != D^j a for the slope a = g/K at the symmetry point
    (stationary to order exactly j - 1; [e4580e3d])".
  - The record's own l. 64 ("stationary to order >= 2 (S3, S4)") uses the correct count.
- **l. 65**: "S2: V5 meets it in a finite set (v6)" -> "S2: V5 meets it in a finite set (v6; [e4580e3d] (iii);
  emptiness open, [7e390078])".
- **l. 67-68**: "its top died at 380 GB (ST1)" -> "its top ran out of memory on a 380G job, peak 398 GB (ST1)" (JOBS
  12-03 14:19).
- **l. 69**:
  - Current: "Census p = 13-61: every survivor is a reduction of P* (CLAIM per prime)".
  - Correct: "Census at p = 13, 17, 29, 37, 41 (both charts) and 53, 61 (k = 1 chart): every non-Killing survivor is
    a reduction of P* (v7, v12, CLAIM per prime)".
  - M132 add. 3, Errors 2: the chart restriction must be kept.

**Sec. 1.3**
- **l. 81**: "24500 lifting steps in 14 h 17" -> "24500 lifting steps (the last 23500 in CERT21F's 14 h 17)". CERT21D
  did steps 1-1000 (M120 add., Reading).

**Sec. 1.4**
- **l. 93-95**:
  - Give the ids of X76's new results: axis dichotomy (v3-4) [d062b43e]; identity (5) (v7) [cd3e43ce]; the two
    families (v5) a new entry on [2e5d241d]; the bundle form (v8-9) [bfb4fc4c].
  - "Landreman's sheared and Issan's complex-phase families" -> "Landreman's sheared family and the complex-phase
    family of Issan et al.".
- **l. 96**: "The rest is known in substance (X76 Next steps)." -> "The rest is known in substance (X76 REVIEW,
  Summary; Relation to the graph)."
- **l. 100-102**:
  - Current: "... force K Killing (v1, ACCEPTED, new). For a Euclidean equilibrium: K Killing iff K(|K|^2) = 0 iff
    |J| is constant along K-orbits (v2, ACCEPTED)."
  - Correct: "... force K Killing (v1, ACCEPTED, new; [6628b8e7]). For a Euclidean full-profile equilibrium with
    F != 0 and |B| nonconstant on a dense set of tori: K Killing iff K(|K|^2) = 0 iff (P' != 0) |J| is constant
    along K-orbits (v2, ACCEPTED)."
- **l. 104**:
  - Current: "One meridional component suffices on an analytic tube with a nongeodesic elliptic core (v5, in
    outline)".
  - Correct: "With area preservation, one meridional component suffices on an analytic filled tube with a
    nongeodesic elliptic core and F != 0 on it (v5, in outline; [6bac4c5a])".
- **l. 106**:
  - Current: "No curvature-only subsystem short of flatness forces the fibre loop."
  - Correct: "No curvature-only forcing subsystem was found: {Ric(B, B), R}, C and D alone have curved non-Killing
    models (v9-11; [3533ee53]), and five suitable components already give full flatness (v12-14; [8c538d6a])."
  - Source: X77, What it answers.

**Sec. 1.5**
- **l. 111-114**: give the ids: v1 [96de3ac4], v2 [936d52e4], v3 [aa8cff2d], v4 [54ffed61]; the open question is
  [cb872ec6].
- **l. 116-117**:
  - v5 [deae1a77].
  - "A family defeats any finite sampling (v12, ACCEPTED, exact for its rational example)" -> "A family defeats any
    finite sampling (v12: the rational example ACCEPTED, exact; the construction in outline; [464b3852])".
- **l. 117**:
  - Current: "Overstated: `result_1.md` l. 10 and l. 30 (X79 Errors)."
  - Correct: "Overstated: `result_1.md` l. 10 and l. 30, `result.md` l. 3, and the 'written proof' of
    `axis/reduction.md` l. 3 and `axis/design.md` l. 3 (X79 Errors)."
- **l. 118-119**:
  - "(v9, ACCEPTED, exact)" -> "(v9, ACCEPTED, exact; [b7775a90])".
  - "[fc7022a9] is out of date" -> "[fc7022a9] is out of date (superseded by [95164b5b])".
  - "Angular sectors cut (v14; ...)" -> "Angular sectors cut (v14; ...; [6d396765])".

**Sec. 2 (table)**
- **l. 128, (N) row**:
  - "(b) settled, ACCEPTED (new fact); (a) = (T)" -> "(b) settled, ACCEPTED [c398917b]; (a) = (T) [a6f912ca]".
  - "exceptional constants: X78 add., open questions 2-6, Next steps 1-4" -> "(T): X78 add., open questions 1-6,
    Next steps 1-4 (exceptional constants: open question 3, Next steps 2)". Open question 2 (level 6 without towers)
    and Next steps 1 (one profile) are not about exceptional constants.
- **l. 129, A_p row**:
  - Current: "on regular Euclidean shells A_p's conclusion is the area condition (X77 v2)".
  - Correct: "on regular Euclidean shells with F != 0 and |B| nonconstant on a dense set of tori, A_p's conclusion
    is equivalent to the area condition K(|K|^2) = 0 (X77 v2; [6628b8e7]; open: [5c4e1065])".
- **l. 130, Q6 row**:
  - Open input: "exceptional members of T [cb872ec6]".
  - State: "(X79 v4; [54ffed61]); Solov'ev regular (v9; [b7775a90])".
  - Where: "straight-isotropic subfamily CLAIM (v8, v10; [5362666b])".
- **l. 131, neighbourhoods row**:
  - Open input: "[fc7022a9] out of date; [0b1d2410]" -> "[0b1d2410]".
  - State: "every positive Solov'ev tokamak covered (X79 v9; [b7775a90])".
  - Where: "the merge updates [fc7022a9]" -> "[95164b5b] supersedes [fc7022a9]".

**Sec. 3**
- **l. 136**:
  - Current: "Each route reduced Killing to one scalar, and closed only the case where it is stationary."
  - Correct: "Each route reduced Killing to one scalar, and closed the case where it is stationary (for k also every
    algebraic orbit, X75)."
  - X75 with M137 closed varying k on algebraic orbits; l. 139 already says "varying k on transcendental orbits".
- **l. 138**: "X78 excludes stationary centres at polar primes (C8, CLAIM)" -> "X78 excludes stationary centres at
  logarithmically regular polar primes with h_F != 0 (C8, CLAIM)".
- **l. 144**: "ST1, ST2 (380-398 GB)" -> "ST1, ST2 (out of memory on 380G jobs, peak 398 GB each)" (JOBS 12-03 14:19,
  18:37).
- **l. 145**: "about 20 TB (v14)" -> "about 20 TB (v14, heuristic)".
- **l. 148-149**: "X79's random-line scans could not see a drop locus fixed at degrees 5-8" -> "the random-line scans
  of X79's brief writer could not see a drop family fixed by data of degrees 5-8" (X79 v5, Errors 1).
- **l. 150**: "M136's input was degenerate on one stratum (v1)" -> "M136's input was degenerate on D a = 0 (KC1 = 0;
  v1)". This covers S2-S4.
- **l. 156**:
  - Current: "a longer row list made S1R2 2.9 times faster (EQX, JOBS 10:13)".
  - Correct: "a longer row list made S1R2 2.9 times faster at 65537 (its two inputs built by different code paths),
    ST3 not (326 s against 358 s, the same memory) (EQX, JOBS 10:08, 10:13)".
- **l. 158-159**:
  - Current: "So the dead tops (ST1, ST2, SHU) may want more equations, not memory: level-6 rows for S1 (M136 Next
    steps 2), a reformulation for SHU (X79 Next steps 5)."
  - Correct: "So the dead tops ST1 and ST2 may want more equations, not memory (level-6 rows for S1, M136 Next steps
    2); for SHU X79's referee asks for a reformulation that changes the size (the lane's ell = 1, S2 = g c; X79 Next
    steps 5)."
- **l. 160-161**: "Item (c) of [4033d044] (K Kb = 0, one-sided Q = 0)" -> "Item (c) of [4033d044] (K Kb = 0;
  one-sided Q = 0 on transcendental orbits)" (X75 open question 3).
- **l. 171-172**:
  - Current: "Signing the excess by flatness is (N) in vacuum and X77's open question 1 with pressure."
  - Correct: "Showing that flatness forces zero excess is (N) in vacuum and X77's open question 1 with pressure."
  - The excess is always >= 0 (X77 v6).

**Sec. 4**
- **l. 177-178**: the lane endings omit X79. After "M136 ran its 4 h;" insert "X79 ended at 18:22 (2 h 13 active,
  across the suspend);" (LANES).
- **l. 184-185**:
  - Current: "CERT21F's 34.1 GB certificate is the only copy of the evidence, kept with a pool copy (M120 add.,
    Important 3; JOBS 13:44)".
  - Correct: "CERT21F's 34.1 GB certificate, the only copy of the evidence when reviewed (M120 add., Important 3), is
    kept on the cluster scratch and in the pool (JOBS 13:44)".

**Checked and correct:**
- The header and its pointers.
- Every grade and verdict number in Sec. 1.1-1.5 not listed above.
- The cluster facts:
  - ST2 at 65521 out of memory at 398 GB (JOBS 18:37) and at 65537 running;
  - SHU1/2 killed at 348 GB;
  - C53t's two predicted survivors (JOBS 15:01);
  - HPROBESEQ and PLANESEQ resubmitted after node faults (JOBS 18:08);
  - the cluster file-count limit (JOBS 15:29).
- The M138 statements against `swarm/M138/result.md`: D_P >= 38, D_W = 37, line degree 30 on two lines, the h0 = 0
  core exact over Q, 2.5 TB at 37.
- The restated goal (131e2f4) and `statements/KNOWN_THEOREMS.md` (b7b0bb6).
- Rows Theorem 1 and (N_sigma) of the table.
- Sec. 3 items 2-6 apart from the lines above.

## 3. Ids of the record's "new fact" mentions and unnamed new results

| Record | Fact |
|---|---|
| l. 34, l. 128 "new fact" (algebraic (R5)) | c398917b |
| l. 35, l. 128 (T) | a6f912ca |
| l. 36-38 closure bounds; l. 40-42 X78 v1, v2, v4, C7, C8 | 29f45d4d |
| l. 39 X78 v3 | a5f03b8f |
| l. 48 "a new trust-base fact" (level-6 rows) | 195cd454 |
| l. 49, l. 53-54 level-6 count | 051b4d93 |
| l. 61-68 strata | e4580e3d; S2 open question 7e390078 |
| l. 93-95 X76 | d062b43e, cd3e43ce, bfb4fc4c; v5 an entry on 2e5d241d |
| l. 100-106 X77 | 6628b8e7, 6bac4c5a, 3533ee53, 8c538d6a; open 5c4e1065, 2f603818 |
| l. 111-119 X79 | 96de3ac4, 936d52e4, aa8cff2d, 54ffed61, deae1a77, 464b3852, b7775a90, 6d396765; open cb872ec6, 5362666b, c3599c9c; 95164b5b supersedes fc7022a9 |
| not named: two-row test, round excess nullity, axis germs | 0f918f54, d458f1f4, 8e514852 |

## 4. Outside the task

- The merge also rewrote `statements/KNOWN_THEOREMS.md` ("after round 15"). I did not review it beyond its ids:
  - every id exists;
  - I changed 60f03aed to 7e390078 (l. 179);
  - l. 137, "the complex strata k = 0 or one-sided Q = 0", has the imprecision corrected in G9: one-sided Q = 0 only
    on transcendental orbits.
- `swarm/sw facts render --out rounds/R15/STATUS.md` written after the corrections.
