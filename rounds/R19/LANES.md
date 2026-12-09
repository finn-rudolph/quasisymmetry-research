Last updated 2026-12-09 09:37 by the orchestrator

# Round 19: lanes

Last merge commit: `272597c916781bfd925e2e1d046bc491f8bf272e` (2026-12-08 09:58, "[ORCH] S4 ended: strategy between R18 and R19 (no major simplification in sight; start the formalization with a blueprin...").

Status: opened 8 Dec 10:26 after round 18's close. Agreed with the user: the aim in `aim.md` (the user, 8 Dec:
Lean definitions and statements of the proof of (N), no proofs yet); the Lean lanes start 9 Dec (the user), after the
Lean rules are agreed. 8 Dec: the (T0) probe M166 ended and was reviewed, (T0) stays open and is parked (M166-a); the
formalization uses the existing proof of (T).

Agents that are not lanes: **S4** (the user, 8 Dec): strategy agent between R18 and R19: given R18 and M163, major
simplifications of (N)'s proof or start the Lean formalization? M163 for (N), other routes, Lean scale and order,
follow-ups. Opus xhigh, cores 0-3, 2 GB, 3 h from 08:52, output `rounds/R19/strategy/`. ENDED 09:57 (its wait loops
hung on a killed run and on `pgrep -f`; stopped by PID 09:48): `strategy.tex` (9 pages), no gap; no major
simplification in sight, formalize now (blueprint, Lean pilots, (N) from axioms (T*_4), the hierarchy bridge, Q = 0,
C^6); Lean 65-156k lines, 3-16 person-years; names (T*_4) (proved on U) and (T*_3) [bb93df15] (open); follow-ups
S4-1 to S4-6 below. Usage: 167k tokens, 123 tools, 65 min.
**Lean rule writer** (the user, 8 Dec 19:33): assesses the user's proposed Lean rules (statement and proof lanes and
referees) per `rounds/R19/lean_rules/PROMPT.md`, output `rounds/R19/lean_rules/ASSESSMENT.md`. Opus xhigh, cores 0-7,
no `import Mathlib` (memory). ENDED 19:44: `ASSESSMENT.md`: the four roles are right; review in two tiers (full blind
back-translation, a cross-model referee and the user's reading only for the trust base: (N), its definitions, the
assumptions that stay, the data; one light pass for nodes that will be proved); the proof referee mostly a script
(`lake build`, `#print axioms`, `lake comparator`); witnesses against a vacuous (N); `Defs` first in one lane; the
composition statement in R19; a memory-capped `sw lean`. Decisions for the user: which (N) (suggests M156's C^6
one-point form), eight-row (T*) or (T*_4), witness proofs in R19. Usage: 188k tokens, 52 tools, 10 min.
The user (20:21): (N) and its definitions get very careful reviews; for every other statement the user says whether
it wants one (e.g. the loop identity, (T)); Lean agents may run in 12 h cluster jobs on mit_normal. **Lean rules
author** (the user, 20:21): drafts of the Lean rule files and the Lean project's README in
`rounds/R19/lean_rules/drafts/`. Opus xhigh, cores 0-7. ENDED 20:36: drafts of `rules/lean/` (STATEMENT_LANE,
STATEMENT_REFEREE with both tiers, PROOF_LANE, PROOF_REFEREE shrunk to the check), `lean/README.md` (layout under
`QS/`, conventions, forbidden constructs, data, running Lean, the register `lean/STATEMENTS.md`, `lean/check.sh` in
words), a Lean brief template, text for the existing rules (`EXISTING_RULES.md`) and the orchestrator's setup
(`SETUP.md`). Not reviewed; for the user. Usage: 214k tokens, 59 tools, 15 min.
The user (20:45): the core is (T*_4); the cluster setup is the user's. **Lean setup agent** (the user's go 20:45): SETUP
items 1-6 (`lean/` settings and layout, `swarm/sw lean`, memory measurement, worktrees, `lean/check.sh`,
`lean/STATEMENTS.md`). Opus xhigh, cores 0-7, 2.5 h. ENDED 21:33 (reviewed and committed by the orchestrator; the
check's selftest 14/14). Usage: 264k tokens, 127 tools, 43 min.
The user (21:17): (N) is formalized for B in C^inf, u in C^1, Hessian definite at one point; the C^6, C^2 and C^1
forms follow through Weyl's lemma (a C^1 field with curl B = div B = 0 is C^inf), an explicit assumption until proved.

## Open items carried over

- From R18 (`rounds/R18/LANES.md`, status line): mark in M158's table the t = 0 closings that use H40 (M160 REVIEW);
  `swarm/M164/G_proof.md` l. 3-5 still says "not yet refereed".
- `statements/N_proof_nodes.md` l. 184 ("At h_F = 0, (T*) is open") is stale since R17 (M163 REVIEW; S4 Sec. 0).
- For R19's merge: record (T*_4) as a fact by composition (M163 REVIEW, Relation 1; S4 Sec. 0, names (T*_4), (T*_3));
  M163's Theorem B and Theorem G as proposed in M163 REVIEW, "Relation to the graph"; evidence lines for [07a01a20]
  (Theorem F) and [79b92cce] (the fat point, CLAIM).
- For R19's merge: M166's results with the referee's corrections and the updated cluster statuses (M166 REVIEW,
  "Overstatements" and "Cluster results"); the off-theta rank-5 claim is the referee's, not S4's.

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, each removed when launched or dropped; kept clean
(`rules/ORCH.md`, A lane's life). Source in brackets.

- M151-a (parked, the user 7 Dec: useful for exposition later). **Level 4 against the literature:** repeat M151's Results A/B at level 4: is level 4 the same as QS through
  r³ in some flux label? About an hour. [`swarm/M151/REVIEW.md`, Next steps]
- S4-1. **Blueprint of (N)** (S4 FU1): one LaTeX text of the minimal route with dependencies (leanblueprint style), the
  "ends" story as introduction; the user and the orchestrator (8 Dec): start as statements and dependencies, proof texts
  per node when it is formalized. [`rounds/R19/strategy/strategy.tex` Sec. 5]
- S4-2 = M153-b. **Lean pilots** (S4 FU2): P1 (Theorem A's identities, kernel against native_decide), P2, P3, the
  calibration pilot (F1). [`swarm/M153/scoping.tex` Sec. 3.4 and "Pilot measurements"; S4 Sec. 4-5]
  **P1 scheduled** (the user, 8 Dec 22:45): as the next lane once X91 has ended, launched without asking (the user's go
  given). Opus xhigh, about 6 GB, 4 h; reuse X91's generator and data format; 10^2-10^4 terms on the workstation,
  10^5 later on the cluster. native_decide only in the pilot's own files outside `lean/QS/` (the comparison is the
  pilot's purpose). P1 DONE (M167, reviewed 9 Dec); P2, P3 only after P1's result; the calibration pilot not now.
- M167-a. **L-CERT core** (Lean lane): M167's `core_rec2` normalizer into `QS/Lib/` with range checks in the kernel for
  every polynomial entering a product (closes the carry gap; `ctl_carry` as a test), a decoder into X91's chart ring
  `QS.TStar`, the soundness theorem (`pilot/sound_merge.lean` has three parts; rest 600-1200 lines, heuristic).
  Design point first: X91's `QS/Data/TStar4.lean` (draft) encodes the same rows differently (base-24 factor lists):
  move `QS/Data` to the packed format while draft, or prove the two decoders agree. [`swarm/M167/REVIEW.md`]
- M167-b. **P2/P3 pilot**: integer determinants and resultants in the kernel (M153's Rel steps), now the binding
  unknown of the certificate layer. [`swarm/M167/REVIEW.md`; `swarm/M153/scoping.tex`]
- M167-c. **The row layer as chunked theorems**, built in one go (after M167-a). [`swarm/M167/REVIEW.md`]
- S4-4. **The trust base in four rows** (S4 FU4): which rows each certificate of the minimal route uses; re-close
  those using H13, H22, H31, H40 with R_0..R_3, DR_1, DR_2; the hierarchy around (DI). Opus, 3 h. [S4 Sec. 5]
- S4-5. **(T*_3)** [bb93df15] (S4 FU5): the curve leaves with rows 0-8 (alt. 3's first exponent, alt1_R1 over Q,
  E-form certificates); surface reruns in a second engine. Opus, 4 h. [S4 Sec. 5; M160 REVIEW]
- S4-6. **Level-5 first-power filter** (S4 FU6, low priority): certify M149's level-5 helices with M163's Krawczyk
  code, M161's harmonic-0 bracket vector; M163 REVIEW next step 4. Opus, 2 h. [S4 Sec. 5]
- M166-a (parked, the user 8 Dec 14:03: no larger rerun of M166/w2; formalize the existing proof of (T)). **(T0) by a uniform
  argument:** prove E_0 empty for all kappa (then (T) follows from M163's Theorems A and B, and the threefold and surface
  nodes need no formalization). Random-point checks cannot give this; revive only with an idea for a uniform argument (S4:
  a grading with positive weights at every end of the fibres) or a proof of emptiness of M166's jet strata. Untested:
  off-theta q = 0 (w2 hit 60 GB), Sigma_4^theta, the ends. [`swarm/M166/result.md` Sec. 7; `rounds/R19/strategy/strategy.tex` Sec. 1.3]
- T-a. **Fail-closed Singular runner for independent lanes** (tooling; the user, 7 Dec; not for the R18 strategy agent): a minimal runner in the
  independent-lane package that stops on Singular's `?` error lines, like `qslib.singular.run`. [`swarm/M149/REVIEW.md`]

## Lanes

Next free IDs: M168 (Claude), X93 (Codex). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| M163 | A conceptualization of (T) [a6f912ca]: "a similar or more general statement than (T) that is not ugly" (the user's words; it may go much more general, a theorem with (T) as one instance); "irreducibly computational, and why" is a valid answer (the user's go 17:56; no Lean in R18) | independent, Fable xhigh, cores 12-15, 3 GB, 6 h (the user's choice) | 2026-12-07 19:23, 6 h | ENDED 8 Dec 00:59 (result.md complete, 335 min), collected 00:59; REVIEWED 01:34 (`swarm/M163/REVIEW.md`): Theorems A-F, G.1-G.5 and G.6 (general) ACCEPTED, G.6's examples CLAIM, continuation runs unfinished. Theorem B: Z(kappa) is a fibre of a rank-6 profile map, a curve off a closed set E_0 of codimension >= 2 (not computed); Theorem G: certified resonant Killing data (h_F > 0 circle), tangent space 2, rigid only at second order. The referee: the readable form is (T*_4), proved by composition, withheld from the lane. Usage: lane 335 min (one turn), referee 187k tokens, 109 tools, 34 min |
| M166 | The (T0) probe (S4 FU3; M163 REVIEW next step 1): is E_0 of M163's Theorem B empty, i.e. Z(kappa) = V(R_0..R_3, DR_1, DR_2) empty or a curve for every kappa, delta != 0? Look where a component of dimension >= 2 is most likely: radial profile (delta = 1, others 0), free fall (g = k = 0), the second-order test's next strata, the polar locus Da Db = 0; kill criterion: one such component ends the route (the user's go 8 Dec) | repository, Opus xhigh, cores 0-3 and the cluster (the user, 10:29: memory and kill criterion not strict, since the cluster is available; but the cluster has limits and must not replace thinking by giant jobs), 3 h | 2026-12-08 10:58, 3 h; extended by 45 min to 14:43 (the user: the workstation was suspended) | ENDED 13:54 (`swarm/M166/result.md`), before its limit; REVIEWED 14:28 (`swarm/M166/REVIEW.md`): (T0) stays open, no component of dimension >= 2 found and E_0 not reduced to a computed locus; no accepted fact affected. Local criterion and reduction of E_0 to rank 5 with q = 0, rank <= 4 and the polar locus ACCEPTED (expected dimensions counted, not justified); pair cuts CLAIM at two primes (they show only that no stratum lies wholly over E_0; random kappa and the B_3 plantings add nothing beyond Theorem B); local dimension 1 at all 18 planted points confirmed by an independent Singular tangent-cone certificate (`review/sing_local.py`, CONE=K), also at rank 3; all Galois orbits CLAIM; controls accepted with a correction (the lane's control is trivial, the referee's non-trivial one detects surfaces); polar structure CLAIM. New in the review: random off-theta rank-5 points have q nondegenerate, local dimension 1 (CLAIM, two primes; not S4's, as result.md l. 282-283 says). Corrections to result.md l. 69, 87-88, 254, 282-283, Sec. 6. Lane's report before the review: No jumped fibre found: all 15 pair cuts unit mod p at every kappa tested (polar, theta-fixed and Killing strata of rank <= 4 and q = 0, M163's resonant data; most at two primes; positive control not unit); local dimension 1 at every point of random theta-fixed fibres (Lyapunov-Schmidt to order 4, all Galois orbits); E_0 reduced to jet strata (ARGUMENT; expected dims: q = 0: 10, cubic: 6, quartic: 1, quintic: empty). Open: off-theta strata, Sigma_4^theta, the ends. Cluster (JOBS.md): w1 all unit at the second prime; w2 (off-theta q = 0) no answer at both primes (60 GB); w3 (off-theta rank <= 4) no answer at both primes (60 GB). Usage: lane 294k tokens, 244 tools, 177 min; referee 301k tokens, 67 tools, 33 min |
| X90 | Lean statement lane: (N) and its definitions (`QS/Defs/` space, curves, pairs, ellipticity at a point; `QS.N`; the witnesses), all careful; small proofs: the witnesses (the user's go 8 Dec: first statement lane, Astra xhigh) | repository, worktree `~/Code/mhd_wt/X90` (branch X90), Astra xhigh, cores 0-3, 5 GB (Codex in a capped scope), no cluster | 2026-12-08 21:56, 5 h | SUPERSEDED by X92 (the user, 9 Dec 09:10: its `N.md` reads like the Lean translated back, not like a paper; redo (N) in full, English first, rather than patch it). Branch X90 and its worktree stay, unmerged, as an independent check: X92's referee proves the two `QS.N` equivalent in Lean; the module conversion moot. REVIEWED 09:06 (`swarm/X90/REVIEW.md`, d733799 in the worktree): `N.md` FAITHFUL, no edit required; its two optional edits applied verbatim. Still unmerged: the user reads the module diff and `QS.N`. ENDED 09:00 (catch-up, 3 min, e58eb02: `lean/statements/N.md` written from the source; the lane's comparison with the Lean finds only differences of presentation; no Lean touched). Careful re-check (Opus xhigh) running since 09:02. Earlier: ENDED 22:08 (`swarm/X90/result.md` in the worktree; one turn, 10 min): `QS.N`, `QS/Defs/` Space, Curves, Pairs (ellipticity through beta_p), both witnesses proved on the unit circle (the elliptic one drops curl B = 0); check PASS. REVIEWED 22:15 (careful, Opus; `swarm/X90/REVIEW.md` in the worktree, 295c4be): all three statements FAITHFUL, no edits; the user (22:17): yes to a regularity parameter k in PairAlong and a second elliptic witness dropping only [u, B] = 0. RESUMED 22:18 (same Codex thread, `swarm/X90/RESUME_1.md`, 1.5 h, max 2 turns); first result and review renamed `result_1.md`, `REVIEW_1.md`. Usage: lane 10 min (one turn); referee 100k tokens, 29 tools, 5 min ENDED again 22:24 (one 6-min turn; `swarm/X90/result.md`, 1d9f03c): PairAlong k with `1 <= k` required, new `QS.N_witness_elliptic_vacuum` proved, the three reviewed statements shown equivalent to their reviewed forms in Lean; check PASS (lane). Re-check started 22:24 REVIEWED again 22:26 (`swarm/X90/REVIEW_2.md`, ebe2958 in the worktree): all four statements FAITHFUL, no edits; the compatibility script tested with a planted error; `¬ PairAlong 0` and the Weyl step `PairAlong 1` + smooth B -> `PairAlong ∞` checked in Lean. Awaiting the user's go to freeze and merge. Usage of the re-check: 130k tokens, 12 tools, 2 min |
| X91 | Lean statement lane: (T*_4), the four-row core, in ideal form at δ h_F ≠ 0 (Dt, ..., Dη ∈ √(D^k R_j, j ≤ 3)), with the chart ring, D and the four rows as generated data; careful (the user's go 8 Dec: "(T*_4) written with a careful review"); witnesses: J proper, rows alone do not force D = 0 | repository, worktree `~/Code/mhd_wt/X91` (branch X91), Astra xhigh, cores 4-7, 6 GB (Codex in a capped scope), no cluster | 2026-12-08 22:34, 5 h | REVIEWED 09:05 (`swarm/X91/REVIEW.md`): `TStar4.md` without errors, statements FAITHFUL; one recommended and one optional edit, applied verbatim (2fc045d). MERGED again 09:07 (91eeb9a). ENDED 09:00 (catch-up, 3 min, dc45341: `lean/statements/TStar4.md` written from the source; the lane's comparison with the Lean finds only differences of presentation; no Lean touched). Careful re-check (Opus xhigh) running since 09:02. Earlier: ENDED 23:02 (one 28-min turn; `swarm/X91/result.md` in the worktree, b202873): `QS.TStar4` on the quotient presentation (polynomials in t, c, d, a, u, v, η, ti, ci, di modulo the inverse relations; the derivation descended, proved), data `QS/Data/TStar4.lean` from `lean/gen/tstar4.py` (R2 has 2895 terms, not 2894 as the brief said), witnesses `QS.TStar4Proper`, `QS.TStar4RowsOnly` proved (kernel reduction in blocks of 96 terms); uses Lean's module system. Check PASS (rerun by the orchestrator, 749 declarations). Careful referee started 23:11 REVIEWED 23:22 (`swarm/X91/REVIEW.md`, 66d3bf8): all three statements FAITHFUL, no edits; the data equal to the source term by term (own decoder), both generators reproduce byte for byte; module system: no change of meaning, but a module cannot import X90's non-module files (the user decides the convention; referee: modules, convert X90 before its freeze). MERGED 23:23 (3b2301e), not frozen. Usage: referee 147k tokens, 62 tools, 12 min |
| X92 | Lean statement lane: (N) redone in full (the user, 9 Dec, after X90's `N.md`): `lean/statements/N.md` first and committed before any Lean (the new STATEMENT_LANE rule, 693e76a), then `QS/Defs/` space, curves, pairs (B C^k, u C^1), ellipticity at a point, `QS.N`, the three witnesses; all careful; small proofs: the witnesses; must not read branch X90 (independent check); brief `swarm/X92/BRIEF.md` | repository, worktree `~/Code/mhd_wt/X92` (branch X92), Astra xhigh, cores 0-3, 5 GB (Codex in a capped scope), no cluster | 2026-12-09 09:19, 5 h | ENDED 09:35 (one 15-min turn; `swarm/X92/result.md` in the worktree, 486b4a2): `lean/statements/N.md` committed first (0410132, before any Lean file was written, per the Codex log), then `QS.N`, `QS/Defs/` Space, Curves (periodic C^1 parametrization injective on a period), Pairs (`IsPair` with k ≥ 1), `EllipticAt` through β_p; all three witnesses proved on the unit circle (`Proofs/NCircle.lean`, B = K/s + a w, u = K + b w; the elliptic one drops curl B = 0); check PASS (lane, 888 declarations). It read nothing of X90 (Codex log). `N.md` still defines divergence and curl in one sentence and keeps a few Lean-flavoured remarks (told the user). Careful referee (Opus xhigh) started 09:37, with the Lean equivalence to X90's `QS.N` in the scratch worktree `~/Code/mhd_wt/X92eq`. Usage: lane 15 min (one turn) |
| M167 | Lean pilot P1 (S4-2; M153's P1): kernel cost of polynomial identities of 10^2-10^5 terms by reflection, against native_decide and ring; inputs M152's static_M148_prop2, Theorem A's four identities, R_7 chart against jet, (16) optional; brief `swarm/M167/BRIEF.md` (the user: precise references) | repository, Opus xhigh, cores 8-11, up to 6 GB per run, the cluster through requests (the user, 8 Dec) | 2026-12-08 23:11, 4 h | ENDED 01:08 (by itself, d5b557d, a046cfd before the squash; `swarm/M167/result.md`): the kernel checks the project's polynomial identities by reflection with only [propext], 0.2-0.45 ms and 35-45 KB per term product, about linear from 10^2 to 3.5·10^5; one theorem of 1.08·10^6 products passed on the cluster (403 s, 51 GB, maxHeartbeats 10^8); chunking bounds memory at 1.5-2x the time; native_decide under 1 s (own axiom per theorem, not ofReduceBool); ring only with prefix-form statements (22k terms: 11 min, 19 GB); CompPoly hundreds of times slower; recommendation: kernel for rows, certificates and chunked recomputations, native_decide only to develop; soundness lemma part proved (`pilot/sound_merge.lean`), rest 600-1200 lines. Cluster: kernel_big, kernel_big2, kernel_big3, ring_big (`JOBS.md`). Referee started 01:09.  REVIEWED 01:33 (`swarm/M167/REVIEW.md`): answer holds; generator reproduced byte for byte, data and ten identities checked by an own parser, workstation reruns within 1 % memory; IMPORTANT: soundness gap, a kernel `true` implies the identity only if no product of monomial codes carries between 8-bit fields; cofactors are never range-checked in the kernel, and the referee's `ctl_carry` (a false identity) passes; the pilot's own results unaffected; a library must range-check in the kernel. The lane's 53 workstation logs were gitignored (`*.log`): force-added. Corrections: §4 range about 3 min to 2.5 h; 47 KiB per product at 10^6; infix ring 'did not finish in 10 min'. Usage: lane 76k tokens, 219 tools, 1 h 57; referee 267k tokens, 104 tools, 24 min |
