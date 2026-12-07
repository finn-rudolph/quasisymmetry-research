Last updated 2026-12-07 15:38 by the orchestrator (swarm/ORCH/open_round.sh)

# Round 18: lanes

Last merge commit: `032ceac76b07380b8cb5c481b48a0f269a3b3cb8` (2026-12-07 15:38, "[ORCH] round 17 closed: graph merge (N = 0, (T) at every complex profile, (D), closed axes with W h_F != 0 are Killing c...").

Status: opened 7 Dec 15:38 after round 17's close. The aim (the user): `rounds/R18/aim.md`.

Agents that are not lanes: **S3** (the user, 7 Dec): strategy agent, big-scope proof map for R18's aim (casework
inventory, conceptual routes, page estimate), Opus xhigh, cores 12-15, 2 GB, 3 h from 15:43, output
`rounds/R18/strategy/`. ENDED 16:09: `strategy.tex` (8 pages), no gap; proof about 64 pages as written (55-85 for a reader)
plus about 55 machine steps (about 20 pages), half of S2's estimate; about 45 case leaves, about 30 forced; follow-ups
S3-1 to S3-7 below. Usage: 355k tokens, 63 tools, 26 min.

## Open items carried over

- For R18's merge (S3-5, `rounds/R18/strategy/strategy.tex`): give [a282cf5c] an evidence entry for the X89 route
  (the graph still records the old prime tree), and mark the nodes off the route of (N) (S3's Fig. 1, dotted box):
  the shortest route uses about 23 facts; the h_F = 0 material serves (D), not (N).
- For R18's merge (M160 REVIEW, Important): [6bf976cc](b) proved (stronger form), (a) obsolete; Lemma H'' into M145's `hierarchy.md`; proof-text edits (X89 with rows 0-8, M148's Prop. 2 with E3); the lane's small errors (result.md §3 curve row out of date, NOTES.md sign of Xi5, `dom/wall9_normal.txt` needs argument 2).
- For M158 (M160 REVIEW): in M158's polarized basis a 9-row S kills every row except H40 = (8/3)H22, so the t = 0 closings that use H40 are where Xi5 does work: mark them in M158's table.
- For R18's merge (M162's brief writer): S3's `strategy.tex` §3.1 says "the g^2 coefficient" of C3; in raw variables it
  is the g0 gb0 coefficient (the two agree only at the large-velocity top).
- For R18's merge (M161 REVIEW, Relation to the graph): new fact "No level-4 first-power identity with nonvanishing
  weight (M161)" beside [43a6f663] and [4334e3e6]; correction to S3's `strategy.tex` l. 329-335 ("it cannot show that
  no identity exists" is wrong at level 4 for S3's form).

- Parked (the user, 6 Dec): M141's follow-ups (`swarm/M141/REVIEW.md`, addendum); pressure candidates
  (`rounds/R16/LANES.md`, `rounds/R17/LANES.md`, Open items). Lean (M153-b) was parked for R17 ("no Lean this round").
- Leftovers of R17's close (graph merge's final message and `rounds/R17/RESULTS_REVIEW.md`, Sec. 4):
  `swarm/X84/position_infinity.txt` is a timed-out run (M153 verdict 10); M152 `lemma.md` Secs. 6 and 8 miss 5(b) and
  C8 among the leaves using F (M153 item 5); `statements/KNOWN_THEOREMS.md` Sec. 6 item 3 still lists (AXG'_L),
  (A*_L) and Sec. 5 should say kappa(s0)^2; the frozen statements of [4033d044] and [c398917b] say "twelve
  constants" but list thirteen; Q9 [06d4c149] still lists smooth non-analytic fields (in vacuum (N) holds for C^1).

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, each removed when launched or dropped; kept clean
(`rules/ORCH.md`, A lane's life). Source in brackets.

- X89-a. **N = 0 as a readable text** (back from M159, the user's earlier list): three lemmas plus a certificate
  table, now with the radial readings: the single grading; at p_u, p_v the profile acts by an h-preserving coordinate
  change (CLAIM) with the h_F shift eta -> eta -+ h_F/2; depths >= 7 by degree alone; the slopes at q as depth(k)/4
  and depth(g)/2; X89's q-pair = M148's isolated directions. After M160, or inside M160's write-up (the user, 17:30: wait for M160). Opus, about 2 h.
  [`swarm/M159/REVIEW.md` with addendum, `swarm/M159/BRIEF_NOTES.md`, `swarm/X89/REVIEW.md`]
- M148-a (decide after M160: its 9-row dominance leaves the point (0:1:-1), one of the a = 0 types). **Dominance, conceptual part:** the parabola-bundle normal form that removes M148's theta and k_1
  subcases, and the field-only exclusion of the a = 0 types (`swarm/M148/REVIEW.md` open question 1); the radial
  frame does not reach the a = 0 types (M159). [`rounds/R18/strategy/strategy.tex`, Sec. 4; `swarm/M159/BRIEF_NOTES.md`]
- M160-a. **Is D Xi5 in the differential ideal of rows 0-8 on the chart?** A first test; if yes, every 8-row argument transfers and (T) becomes a 9-row statement (no h_FFFF). Opus, small. [`swarm/M160/REVIEW.md`, Next steps]
- M160-b. **The 9-row curve leaves:** E-form certificates in M155's format for the alt1 finite charts, alt1_R1 and alt3 over Q (cluster), M152's type-(ii) certificates redone; a second engine for the surface recomputations. Certificate work. [`swarm/M160/REVIEW.md`, Next steps]
- S3-6. **The census of [0e11e0c0]**: replace the 2198-fibre census by a basis over Q(r) or a Jacobian-rank
  argument. Opus, small. [S3-6]
- M151-a (parked, the user 7 Dec: useful for exposition later). **Level 4 against the literature:** repeat M151's Results A/B at level 4: is level 4 the same as QS through
  r³ in some flux label? About an hour. [`swarm/M151/REVIEW.md`, Next steps]
- M153-b. **Lean pilots** (parked: no Lean this round, the user, 7 Dec): M153's pilots P1-P3 and a calibration pilot (formalize F1, measure Lean lines per word);
  needs a Lean toolchain installed (the user's call). [`swarm/M153/scoping.tex` Sec. 3.4; `swarm/M153/REVIEW.md`]
- T-a. **Fail-closed Singular runner for independent lanes** (tooling; the user, 7 Dec; not for the R18 strategy agent): a minimal runner in the
  independent-lane package that stops on Singular's `?` error lines, like `qslib.singular.run`. [`swarm/M149/REVIEW.md`]
## Lanes

Next free IDs: M164 (Claude), X90 (Codex). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| M155 | M155-a, continuation of M155: close the checker's fail-open rules X1-X4, the referee's probes as controls, text corrections (M155 REVIEW, M157 REVIEW) | repository, Opus (M155's agent resumed), cores 0-3 shared, 1 GB | 2026-12-07 16:20, 45 min | ENDED 16:30 (commit 4534478): X1-X4 rejected in first-exponent charts, the referee's 9 probes as controls (67/67), 12 certificates PASS, M152's controls 83/83; texts corrected with M157's reading. REFEREE addendum (16:40, end of `swarm/M155/REVIEW.md`): X1-X4 fail closed, 7 new probes behave as required, no regression; the checker M155/1 is ACCEPTED at 4534478; texts right (cosmetic: `alt3_finite.json`'s case_split still says "all residues"); Important 2, open question 1 and the [58f63063] note marked WITHDRAWN per M157. Usage: lane 88k tokens, 40 tools, 11 min |
| M158 | S3-1: the curve and surface ends at t = 0 as one table of cones, one certificate per cone from raw rows; absorbs M155-c (the user's go 16:17) | repository, Opus xhigh, cores 0-3, 2 GB | 2026-12-07 16:32, 4 h | ENDED 17:48 (last commit b5a3095; `swarm/M158/result.md`): the curve fan at h_F != 0 from five raw rows (slope row, C3, W11, W30, W31): 161 cells, 140 excluded by finite algebra (two engines), 21 survive (14 leaf cells = M137's numbers; 7 cancellation cells closed in quadrupole charts); no cone missing from [58f63063]; cells mapped to the 13 existing certificates; fan is a checked program, a "fan" chart kind specified (§8), not written; surfaces: fallback to the hand proofs. REFEREE running since 17:50 (Opus xhigh, cores 0-3). Usage: lane 315k tokens, 219 tools, 77 min. Brief: (the fan from the raw rows, not the face file: the w-line reproduces M154's type-(i) curve entries; the lane's work is the pole cones and their certificates; curves first; M155-c's rows 6 and 8 not absorbed). Brief writer 226k tokens, 50 tools, 13 min |
| M159 | S3-2: the radial model; absorbs X89-a and M148-a's conceptual part (the user's go 16:17) | repository, Opus xhigh, cores 4-7, 2 GB (planned) | - | ENDED without a brief (16:41, again 17:03): S3's observations hold, but S3's first test fails: at p_u, p_v the profile terms move the jet ideal, only the colength survives (cancellation between radial depths 3 and 6), so no shrinking there; a dictionary (M148's Y = 4G/3 = X89's U; (d), (e) and q the same boundary pair); alternatives: X89-a as a writing lane after M160, M148-a's conceptual part separate (`swarm/M159/BRIEF_NOTES.md`). REFEREE of the first test (16:55, `swarm/M159/REVIEW.md`): S3's observations ACCEPTED (exact); the absorption test fails, ACCEPTED (generic); the brief writer's reading rejected: the profile acts on the four-jets at p_u, p_v by an h-preserving coordinate change (CLAIM, two primes), so only the absorption route is closed. Brief writer resumed 16:56: still no brief, fold the readings into X89-a (exact at three positions: depths 2, 3 are coordinate changes; h_F's field is a shift of eta by -+h_F/2; the omega_G, omega_F fields are long, position-dependent; at q the family is not flat, open question 2 undecided). Referee's addendum (17:10): (1) coordinate changes ACCEPTED at three rational positions, generic CLAIM by two routes; (2) the h_F shift CLAIM (independent); (3) downgraded to "no representative with <= 4 monomial fields in chart coordinates; no natural field found"; (4) at q the family is non-flat, open question 2 needs a comparison with a (g, k)-model. "Fold into X89-a, no S3-2 lane" stands. Usage: brief writer 262k tokens, 41 tools, 22 min, resumed 331k tokens, 13 tools, 7 min; referee 190k tokens, 33 tools, 14 min, addendum 230k tokens, 10 tools, 7 min |
| M160 | S3-3: fewest rows; absorbs M145-a (the user's go 16:17) | repository, Opus xhigh, cores 8-11, 2 GB | 2026-12-07 16:37, 2 h | ENDED 17:44 (last commit b085af7; `swarm/M160/result.md`): N = 0 with rows 0-8 (6H03, W12, W21, orders 0-2), exact certificate `n0/verify9.py`; the threefold half of (T) with rows 0-8, dominance included (no h_FFFF, H22, Xi_5); Lemma H'' exact (settles M145 REVIEW Errors 2, (T_4)); surface half with rows 0-8 except [b400eeac]; curve leaves: 5 of 6 alt1 finite charts over Q, alt1_R1 mod p, alt3 and M152 open; Q = 0 over C fails with rows 0-8 (needs H22). Memory incident: one Singular peak 2.96 GB over the 2 GB limit. REFEREE (18:21, `swarm/M160/REVIEW.md`): (1) N = 0 with rows 0-8 ACCEPTED (exact, second exporter); (2) Lemma H'' ACCEPTED (exact, two exporters; settles M145 Errors 2; H41-H44 bridge proved; "every certificate reruns" overstated: they stay valid by substitution, quotients not stored); (3) (K3) and dominance with rows 0-8 ACCEPTED (the point (0:1:-1:0) is embedded only; Prop. 2 excludes it with E3 alone); (4) (T_3) with rows 0-8 ACCEPTED, all complex profiles; (5) (T_4) ACCEPTED (corollary); (6) surface half accepted in outline except [b400eeac], one engine; (7) alt1 first-exponent ACCEPTED, alt1 finite charts CLAIM (five over Q, R1 mod p), open: alt1_R1 over Q, alternative 2, alternative 3 (H-row pivot, a real gap); (8) Q = 0 over C fails with rows 0-8 ACCEPTED (exact). Nothing in the graph wrong; [6bf976cc](b) closable. Referee 356k tokens, 118 tools, 38 min. Usage: lane 192k tokens, 223 tools, 68 min. Brief: (first test: X89's N = 0 holds with S3's 9 equations, every number unchanged; the 9 rows are exactly those free of h_FFFF, so (T) without Xi_5; asks for the 12 genuine equations and the 9; order: exact N = 0, threefold half, leaves). Brief writer 218k tokens, 66 tools, 17 min |
| M161 | S3-4: the M149-b screening for a global mechanism for (P), with a kill criterion (the user's go 16:17) | repository, Opus xhigh, cores 12-15, 2 GB (planned) | - | ENDED without a brief (16:42): close M149-b for R18 (`swarm/M161/BRIEF_NOTES.md`): at a real helix with a centre mode invisible to R_0, an identity Df + sum lambda_j D^j R_0 = w abs(a')^2 forces Lambda(P0) beta = w(P0) <abs(delta a')^2>; beta changes sign on a real family (numerical), so no level-4 identity at any degree; level 5: no local test, an identity would only be a high-degree certificate of (T) (its reading). Optional M161-a: certify a beta = 0 helix. REFEREE of the first test (17:00, `swarm/M161/REVIEW.md`): obstruction lemma ACCEPTED (weaker hypotheses: f in C^1, lambda_j continuous at P0, only w(P0) != 0); a real beta = 0 helix certified exactly (Krawczyk, h_F = -1.797...); so no level-4 identity of S3's form at any degree, ACCEPTED with exact scope. Not excluded: right sides vanishing to order >= 3 at the helix, coefficients singular on the stationary set, identities over the function field, level 5 (identities exist there only as Nullstellensatz consequences of (T); whether a short uniform one exists is open). No lane in R18 (referee); M161-a unnecessary. M149-b closed by the user (17:08). Usage: brief writer 257k tokens, 45 tools, 23 min; referee 208k tokens, 34 tools, 18 min |
| M162 | S3-7: the meaning of g = omega_F - 4 and k, and why X89's point q sees only (g, k) (the user's go 17:38) | repository, Opus xhigh, cores 4-7, 2 GB | 2026-12-07 18:09, 3 h | RUNNING. Brief (`swarm/M162/BRIEF.md`): first test (exact): g, k are the first two coefficients of h(1,G) - 2G^2; omega_F = 4 is the class h = 2G^2/F (log abs(B) affine in Boozer time along field lines), not a scaling class (S3's guess wrong); Boozer form of g, k; k = 0 for every stellarator-symmetric field; every omega_F = 4 traces to one C3 coefficient. Lane: write this for X89-a, then why q sees only (g, k) (main open question); p_u, p_v optional. Brief writer 348k tokens, 57 tools, 29 min |
| M163 | A conceptualization of (T) [a6f912ca]: "a similar or more general statement than (T) that is not ugly" (the user's words; it may go much more general, a theorem with (T) as one instance); "irreducibly computational, and why" is a valid answer (the user's go 17:56; no Lean in R18) | independent, Fable xhigh, cores 12-15, 3 GB, 6 h (planned; the user's choice) | - | BRIEF WRITER running since 17:58 (Opus, cores 12-15) |
