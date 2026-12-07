Last updated 2026-12-06 23:39 by the orchestrator

# Round 17: lanes

Last merge commit: `c468a647392c71dcb2e119a1a5d34111ba83518e` (2026-12-05 21:59, "[ORCH] round 16 closed: graph merge (N and N_sigma proved via (T) at h_F != 0 and M142's composition; X87, X85, X81, X80...").

Status: opened 5 Dec 22:03 after round 16's close. Agreed with the user: make the proof of (N) [2f15dd88]
understandable, simpler and ready to formalize; geometric routes and insight first.

Agents that are not lanes: **S2** (the user, 6 Dec): strategy agent, Opus xhigh, cores 14-15, 6 Dec 21:07-21:24, ENDED
(no gap found; 302k tokens, 83 tool uses, 17 min); a short LaTeX proof map of (N) (statements, implication diagram, hand vs. computer, length estimate, simplification
potential, ranked follow-ups) in `rounds/R17/N_proof_map/`. **Q1** and **Q2** (the user, 6 Dec): checking agents
(candidates 6 and 7), Opus xhigh, cores 14-15 shared, started 6 Dec 21:14; each becomes a lane before its referee
(the user): Q1 is M143 (Question A on flat tubes [d1f7594a]), Q2 is M144 ([9ff16166]).

## Open items carried over

- M141's late referee DONE (5 Dec 23:28; addendum in `swarm/M141/REVIEW.md`): the 944 C17b survivors are points of
  two further 2-dimensional complex families without real points; nothing new for real germs. Corrections for this
  round's merge: [df5cb0e8]'s note and [3fc450df] ("p = 19 decides" is wrong as stated), old verdict 5 wrong at
  p = 13; R16's RESULTS.md Sec. 1.3 and Sec. 3 item 6 are outdated on this. Its follow-ups (addendum, Next steps)
  are **parked** (the user, 6 Dec): off this round's aim.
- For this round's merge (the user, 6 Dec): a tracked open fact for closed axes with W = 0, the other half of the
  degenerate-axis gap beside (D) (M144 REVIEW, Important 3).
- For this round's merge (M153 REVIEW): correct the note of [0e11e0c0]: x = k ± iβt is excluded by the transverse
  determinant, not the one-slope theorem (proposed text in `swarm/M153/REVIEW.md`); grade unaffected.
- For this round's merge, outside the reviews: [d5aef20e]'s consistency remark needs R0 = 0 on the 7-dimensional chart
  (M150's brief writer; with a random h_FFF the augmented rank is 6).
- Parked (off aim, pressure): M143's referee proposes the pressure analogue of Question A on flat analytic tubes
  ([5c4e1065] via X82 [256043c4] and real germ rigidity with pressure, (R6_p) [c94dfb8a], (T_p) [0b7ac780]).
- R16's Next lanes stay in `rounds/R16/LANES.md` (pressure candidates among them); not carried here.

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, each removed when launched or dropped; kept clean
(`rules/ORCH.md`, A lane's life). Source in brackets. Who does which of S2's follow-ups: `rounds/R17/N_proof_map/FOLLOWUPS.md`. Sorted with the user, 5 Dec; 6 Dec: S2-4 became lane M147, S2-2 lane M145, S2-1 lane M146, S2-3 lane M148, S2-9 lane M149, S2-8 lane M150, then M151; candidate 1 became lane X89, 2 (proof map)
became S2, 6 and 7 became Q1 and Q2 (the user); 3-5 absorbed into S2's list.

S2's ranked follow-ups (`rounds/R17/N_proof_map/proof_map.pdf`, Sec. "Follow-ups"; details there), 6 Dec; they
absorb the old candidates 3-5:

- X89-a. **N = 0 as a readable text:** three lemmas plus a certificate table; try to shrink the two universal
  symbolic steps (face polynomials at q, four-jet ranks at the branch points). Opus, small. [`swarm/X89/REVIEW.md`]
- X89-b. **Surfaces at h_F = 0:** the last open piece of (T) at h_F = 0 [30ee138c], hence of (D). After M146's
  Theorem 1 (any h_F) only surfaces generically finite over a position surface remain; M146's proved parts use
  h_F != 0 nowhere. Overlaps M146-a. [`swarm/X89/REVIEW.md`; M144, M147; `swarm/M146/REVIEW.md`]
- M146-a. **One argument for curves and surfaces at t = 0** (→ M154, brief writer since 7 Dec 08:20; with the h_F = 0
  option, which would settle X89-b; the user): a development lane that builds the single argument at
  the poles of k (zeros of t), from M146's lemmas (Lemma A, Prop. C, Prop. E) with X73's and X84's pole tables at
  t = 0; at most an hour on the (t, a) fibration (X84's (t, x) projection) with M148's Prop. 1. M146 started at the
  inflection stratum (t = ∞), the wrong end. [`swarm/M146/REVIEW.md`]
- M148-a. **Dominance proof for the graph:** a short development lane that turns M148's main line (Props. 1-4,
  Lemmas 5-6, Prop. 6) into the project's dominance proof with certificate files; optionally exclude the three a = 0
  types with the field and (K3) alone (the lane's "parabola bundle" lead, §9). [`swarm/M148/REVIEW.md`]
- M151-a. **Level 4 against the literature:** repeat M151's Results A/B at level 4: is level 4 the same as QS through
  r³ in some flux label? About an hour. [`swarm/M151/REVIEW.md`, Next steps]
- M151-b. **Result D exact:** a symbolic proof that JSL's corrected condition is the elimination of the three
  constants from C3. [`swarm/M151/result.md`, Not done; `swarm/M151/REVIEW.md`]
- M149-a. **Periodic orbits, local (low priority; the referee recommends no lane on (P) without a global
  mechanism):** certify helices A, B, C by Krawczyk; make Prop. 9 exact for R3, R4, R6, R7; the q = 0 blow-up.
  [`swarm/M149/REVIEW.md`]
- M153-a. **Analyticity-free top layer** (→ M156, brief writer since 7 Dec 08:20): write M153's analyticity-free, ψ-free top layer and the C^k interface of
  the inputs (C1)-(C3), (C5), (C6) into M147's composition text; about 1-2 h. [`swarm/M153/REVIEW.md`, Next steps]
- M153-b. **Lean pilots** (parked: no Lean this round, the user, 7 Dec): M153's pilots P1-P3 and a calibration pilot (formalize F1, measure Lean lines per word);
  needs a Lean toolchain installed (the user's call). [`swarm/M153/scoping.tex` Sec. 3.4; `swarm/M153/REVIEW.md`]
- T-a. **Fail-closed Singular runner for independent lanes** (tooling; the user, 7 Dec): a minimal runner in the
  independent-lane package that stops on Singular's `?` error lines, like `qslib.singular.run`. [`swarm/M149/REVIEW.md`]
- M152-a. **The remaining certificates** (→ M155, brief writer since 7 Dec 08:20): regenerate the leaves M152 did not reach (types (i) and (iii), alt. 1, alt. 3,
  [90f798f4], [0e11e0c0], [1acb4528], [0d12eb98] 5(a), 5(b), [866bc8b6]) in M152's format; D-regular leaves in the
  congruence chart with true-jet rows; the alt. 2 pattern for the other mod-p closings; X75's cubic for [a5f03b8f];
  type (ii) from the minimal hypothesis; checker: a chart genericity check, the Laurent precision limit as a check,
  aliases in definitions. The checker is ACCEPTED (7 Dec 07:55).
  [`swarm/M152/result.md`; `swarm/M152/REVIEW.md`]
- S2-6. **Formalization scoping** (old candidate 5). After S2-2, S2-4, S2-5.
- M145-a. **Rerun (T)'s generators with the four genuine rows** (also X89's open question: its analysis at q uses
  only 6H03, W12, W21) instead of the eight (X88's `top.py`, derivative
  order 3): do the fibre-length bounds and the degree bound (V) still hold? [`swarm/M145/result.md`, next steps;
  `swarm/M145/REVIEW.md`, Next steps 2]
- M145-b. **Level 6:** extend the hierarchy and certify the level-6 rows [195cd454] (no referee grade) symbolically:
  the lane's checker to level 6 against a regenerated `res_L6.json`, the referee's engine as second derivation (about
  4 GB or the cluster). [`swarm/M145/result.md`; `swarm/M145/REVIEW.md`, Next steps 1]

## Lanes

Next free IDs: M152 (Claude), X90 (Codex), S3 (strategy agents), Q3 (checking agents). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| X89 | N = 0 uniformly: the generic affine velocity fibre is empty at every profile; a uniform, readable replacement for (T)'s threefold case tree ([866bc8b6]) | in the repository, Astra max, cores 0-13, 6 GB, cluster | 2026-12-06 21:21, 5 h | ENDED: N = 0 at every complex profile, h_F = 0 included, no exceptional set: ACCEPTED (exact; referee's second implementations of both symbolic steps); replaces X78 v4, [28d6e278], [669e3fa2], [935284c5], [5e09f856] and the degree bounds; readable only partly (`swarm/X89/REVIEW.md`). Usage: lane 1 turn, 44 min, 16.3M input (16.1M cached), 90k output tokens; referee 115k tokens, 135 tools, 83 min |
| M143 | Question A on flat tubes [d1f7594a]: does real (R5) at h_F != 0 with X80's Killing from the axis settle it? (reading check) | in the repository, started as checking agent Q1 (no brief writer), Opus xhigh, cores 14-15, 1 GB | 2026-12-06 21:14, none (ended 21:24) | ENDED: Question A answered yes, composition ACCEPTED (referee; exact through [a282cf5c]); merge: [d1f7594a] proved, a new local-form fact, [79ea58dd]'s citation (M126 Thm 3, not 4) (`swarm/M143/REVIEW.md`). Usage: Q1 194k tokens, 34 tools, 10 min; referee 230k tokens, 47 tools, 12 min |
| M144 | The status of [9ff16166], (N) near the circle without a tube bound: does (N) give it; is the stated equivalence right? (reading check) | in the repository, started as checking agent Q2 (no brief writer), Opus xhigh, cores 14-15, 1 GB | 2026-12-06 21:14, none (ended 21:28) | ENDED: field form follows from (N), ACCEPTED; new: closed axis, W h_F != 0 => Killing circle, ACCEPTED; "equivalently" rejected; supersede [9ff16166] by the split (F) proved, (L) open, (D) open, amended; (T) at h_F = 0 => (D) in outline (`swarm/M144/REVIEW.md`). Usage: Q2 206k tokens, 44 tools, 13 min; referee 188k tokens, 34 tools, 10 min |
| M147 | The composition (N) <= (T) at h_F != 0 as a self-contained text of about 5 pages; decide S2's prunings (S2-4) | in the repository, Opus xhigh (the user), cores 14-15 shared, 1 GB | 2026-12-06 21:48, 2 h | ENDED: composition text `swarm/M147/composition.tex` (7 pages): (N) <= (T) ACCEPTED, stronger form ACCEPTED, (T) at h_F = 0 => (D) ACCEPTED as an implication; prunings decided; merge items A-F in `swarm/M147/REVIEW.md`. Usage: lane 283k tokens, 76 tools, 22 min; referee 246k tokens, 70 tools, 15 min |
| M145 | The rows of levels 3-5 certified and written down: a text from the QS germ to the rows in X60's tube form, with a matching checker (S2-2) | in the repository, Opus xhigh, cores 14-15 shared, 1 GB | 2026-12-06 21:51, 3 h | ENDED: `swarm/M145/hierarchy.md` ACCEPTED (exact) with a second engine of the referee's own: [c0286807] (the level-4/5 rows) can be graded ACCEPTED (exact); genuine rows and the four-row corollary ACCEPTED (`swarm/M145/REVIEW.md`). Usage: lane 290k tokens, 57 tools, 29 min; referee 255k tokens, 39 tools, 21 min |
| M146 | One argument for invariant curves and surfaces at w_0 h_F != 0 (`statements/invariant_curves_surfaces.md`), replacing the algebraic orbits and the surface chain (S2-1) | independent (`~/Code/lanes/M146/`), Fable xhigh, cores 14-15 shared, 2 GB | 2026-12-06 21:57, 4 h | ENDED 7 Dec 01:32 (268 turns, 12087 s, 50.63 USD): statement NOT proved; proved parts in `swarm/M146/lane/result.md` (Theorem 1: no surface over a position curve, all constants; Lemma A, Props. C, E; Prop. F on two numeric slices, exact; Prop. D modulo 32003 only); h_F != 0 used nowhere; collected 7af7bf5. REFEREE (7 Dec 02:36): S2-1 not answered. ACCEPTED: Theorem 1 (no surface over a position curve; all 14 constants incl. δ = 0, h_F = 0; re-derived independently: new progress on (T) at h_F = 0 [30ee138c]), Lemma A / Cor. A1, Lemma 4.1 and Prop. C (δ != 0), Prop. E, Prop. F on the two slices only; Prop. D CLAIM (unit ideal modulo two primes). No error in a proof; wording fixes listed. M148's technique on surfaces judged not promising. Recommends a development lane for the single argument at t = 0. Merge texts in `swarm/M146/REVIEW.md`. Usage: lane 268 turns, 12087 s, 50.63 USD; referee 359k tokens, 100 tools, 63 min |
| M148 | Geometric dominance: every invariant threefold dominates the positions (`statements/threefold_dominance.md`), replacing X78 verdict 1's computed cases (S2-3) | independent (`~/Code/lanes/M148/`), Fable xhigh, cores 10-13, 1.5 GB | 2026-12-06 22:36, 3 h | ENDED 7 Dec 00:57 (207 turns, 7686 s, 52.74 USD): result `swarm/M148/lane/result.md` claims the statement for δ≠0 (δ=0 open); collected c5bd5f1. REFEREE (7 Dec 01:15): Theorem ACCEPTED for δ≠0, all other constants arbitrary (h_F = 0 and ω_F = 4 included); a second proof of the first sentence of [5d4db2d5], independent of X78's computed cases; Appendix A in outline, Appendix B and §9 CLAIM; evidence entry for [5d4db2d5] ready in `swarm/M148/REVIEW.md`. The lane's `work/out/*.out` are not in git (`.gitignore`); `review/rerun_outputs.txt` stands in. Usage: lane 207 turns, 7686 s, 52.74 USD; referee 265k tokens, 42 tools, 18 min |
| M149 | Closed axis at level 5: every real-analytic periodic solution at h_F < 0 is constant (`statements/N_periodic.md`), bypassing (T) (S2-9; low probability) | independent (`~/Code/lanes/M149/`), Fable xhigh, cores 14-15 shared, 1.5 GB | 2026-12-06 22:45, 4 h | ENDED 7 Dec 02:02 (290 turns, 11074 s, 58.49 USD): (P) NOT proved; proved parts in `swarm/M149/lane/result.md` (reduction to four constraints, reversal symmetry, local rigidity near constant solutions with q != 0 at first and second order); the linearisation is not rigid at six q = 0 helices (part floating point); collected 740e7af. REFEREE (7 Dec 02:33): (P) not proved, as the lane says. ACCEPTED: Theorem 1 (exact; a second derivation of M145's genuine-row reduction), Props. 1b, 4-7, Lemma 9a (known in substance), Props. 8 and 10 (new: local rigidity of bounded solutions near a helix with q != 0; application at helices A, B, C numerical, reproduced), Prop. 9 (new: the linearised level-5 system has a periodic mode at six quadrupole-free helices; exact for the rows of (S'), numerical to 1e-47 for R3, R4, R6, R7); second order inconsistent there (40 digits). Errors: `work/q0/lin6.sing` prints two wrong checks (the stated relations hold); about 236 kB of cited `.out`/`.log` evidence not in git. Referee recommends no new lane on (P) without a concrete global mechanism. Merge texts in `swarm/M149/REVIEW.md`. Usage: lane 290 turns, 11074 s, 58.49 USD; referee 317k tokens, 67 tools, 37 min |
| M150 | Literature: which nodes of (N)'s proof (`statements/N_proof_nodes.md`) are known or replaceable by a general theorem (S2-8; reading, web) | independent (`~/Code/lanes/M150/`), Fable xhigh, cores 14-15 shared, 1 GB | 2026-12-06 22:45, 3 h | STOPPED by the user at 22:52 (literature lanes run in the repository); final turn wrote a partial `swarm/M150/lane/result.md` (groups 1, 2, 4 in part; web pages only as fetch summaries, no PDFs); replaced by M151; no referee. Usage: 2 turns, about 1 h |
| M151 | Literature for the nodes of (N)'s proof (`statements/N_proof_nodes.md`): cite, replace or related, hypotheses checked against our proofs; open points where no source was accessible (S2-8, replaces M150) | in the repository, Opus xhigh (the user), web, cores 0-1, 1 GB | 2026-12-06 23:39, 3 h | ENDED 7 Dec 01:00 (277 tool uses, 4868 s, 234k tokens): result `swarm/M151/result.md` (no published statement implies (N); level 3 = published QS2 up to the flux label; two typos in JSL20 eqs. (30), (36); open points at its end), last commit 4d6747a. REFEREE (7 Dec 01:28): group 4 Results A-C ACCEPTED (exact; level 2-3 = first- and second-order QS in vacuum Boozer coordinates up to the flux label; C3 = (3/2)κ²·Q2 identically), the two JSL typos ACCEPTED, the instance comparison CLAIM and its converse CLAIM (conditional); group 0 NONE accepted; (F1)(a) CITE accepted; (F3)(a) classical, pointer is Garren-Boozer IV A.3; ADH Lemma 4.4.2 = D-regular ACCEPTED; merge texts in `swarm/M151/REVIEW.md`. Five small fixes done by the lane 01:30-01:32, f2da400 (19 tools, 2.5 min). Usage: lane 234k tokens, 277 tools, 81 min; referee 342k tokens, 91 tools, 28 min |
| M152 | One valuation lemma and one certificate format for the leaves of (N)'s algebraic core, a small independent checker, pilot certificates and a coverage table (S2-5) | in the repository, Opus xhigh, cores 0-7, 4 GB | 2026-12-07 02:50, 4 h | ENDED 7 Dec 04:50 (early): lemma (clauses E, S, G, C, R, F) `swarm/M152/lemma.md`, format `FORMAT.md`, checker `check.py`, 11 certificates PASS with negative controls, coverage table in `result.md` §2. [c398917b] alt. 2 now exact over Q (was mod p); [58f63063] type (ii) for all h_F (δ != 0). Not done: types (i), rest of (iii), alt. 1, alt. 3, [90f798f4], [0e11e0c0], [1acb4528], 5(a), 5(b), [866bc8b6]; several leaves use rows outside the eight canonical files. Rule slips (lane's own report): one `pkill -f` (own script only), one `git status`. Last commit 9ce86c2. REFEREE (7 Dec 06:20): type (ii) certificate (all constants, δ != 0) ACCEPTED exact, with [58f63063](ii) and X75's arclength lemma as hand inputs; lemma ACCEPTED clause by clause (only S, C, R exercised); static certificates and the D-regular first step ACCEPTED; checker accepted in outline: five fail-open holes (`review/exploits.txt`), unused by the 11 certificates; the lane's "cubic not found" and "rows outside the canonical files" REJECTED (true-jet rows give X75's cubic; W30, W31, C3, W11, H03 reduce to canonical rows); X75's alt. 2 was already exact. Merge texts in `swarm/M152/REVIEW.md`. CONTINUATION 06:25-06:50: checker's five holes closed, 18 exploit controls FAIL, 11 certificates PASS, text corrected (ae8a770). Referee addendum (07:05): five holes closed, step semantics ACCEPTED, checker still accepted in outline (six new probes PASS: field coverage by a zero multiplier or below the valuation, demoted field checks, unchecked coefficient derivation, zero hypotheses, silent fix_constants). SECOND CONTINUATION 07:07-07:40 (97b20ed): those fixes, 34 exploit certificates FAIL, 11 certificates PASS; coverage rule = lowest nonzero coefficient declared (deviation from the referee's wording, recorded); two limits listed; clause F usage and the modular-guard rule added from M153's referee. Referee's second addendum (07:55): checker ACCEPTED (a PASS proves the conclusion at every place whose chart has the given form, under the printed assumptions; case split, normal form and conclusion stay hand steps); the coverage deviation and the two listed limits accepted; leftovers (chart genericity check, precision limit, aliases, X75's cubic, type (ii) from the minimal hypothesis) go to M152-a. Usage: brief writer 265k tokens, 58 tools, 13 min; lane 227k tokens, 353 tools, 119 min, continuation 130k tokens, 58 tools, 25 min, second continuation 171k tokens, 81 tools, 33 min; referee 287k tokens, 266 tools, 94 min, addendum 88k tokens, 50 tools, 17 min, second addendum 153k tokens, 25 tools, 15 min |
| M153 | Scoping a formalization of the proof of (N) (Lean 4/mathlib by default): dependency graph, library coverage and size per node, trust base of the computer steps with routes, order, changes to the proof (S2-6) | in the repository, Opus xhigh, web, cores 8-11, 2 GB | 2026-12-07 06:50, 3 h | ENDED 7 Dec 07:15 (early): `swarm/M153/scoping.tex` (13 pages), `graph.json` (63 nodes); about 70k-167k Lean lines after two restatements (93k-233k as written); first milestone M1 = (N) from (C1)-(C6) as axioms; proposes an analyticity-free top layer; the guarded modular route for M152's hardest closing is unsound (bounds not attained), routes A/B; four corrections for the graph and lanes. Last commit f104c0c. REFEREE (7 Dec 07:32): finding 1 ACCEPTED (exact eliminants of degree 413/516, order 5/7 against Sylvester bounds 445/554, 2/3; the drop depends on the coefficients, so no support-only guard works; routes A and B sound, timings estimates); library map ACCEPTED as a survey (30 declarations checked against mathlib d22dddb; places of function fields partly present); analyticity-free, ψ-free top layer accepted in outline (Weyl's lemma still needed for C² fields; inputs (C1)-(C3), (C5), (C6) need C^k restatements); sizes heuristic (Weyl's lemma missing from the totals); four corrections confirmed, incl. clause F in C8. Usage: brief writer 291k tokens, 79 tools, 22 min; lane 120k tokens, 89 tools, 29 min; referee 269k tokens, 81 tools, 17 min |
