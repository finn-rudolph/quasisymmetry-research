Last updated 2026-12-06 21:25 by the orchestrator

# Round 17: lanes

Last merge commit: `c468a647392c71dcb2e119a1a5d34111ba83518e` (2026-12-05 21:59, "[ORCH] round 16 closed: graph merge (N and N_sigma proved via (T) at h_F != 0 and M142's composition; X87, X85, X81, X80...").

Status: opened 5 Dec 22:03 after round 16's close. Agreed with the user: make the proof of (N) [2f15dd88]
understandable, simpler and ready to formalize; geometric routes and insight first.

Agents that are not lanes: **S2** (the user, 6 Dec): strategy agent, Opus xhigh, cores 14-15, started 6 Dec 21:07; a
short LaTeX proof map of (N) (statements, implication diagram, hand vs. computer, length estimate, simplification
potential, ranked follow-ups) in `rounds/R17/N_proof_map/`. **Q1** and **Q2** (the user, 6 Dec): checking agents
(candidates 6 and 7), Opus xhigh, cores 14-15 shared, started 6 Dec 21:2x; prompts and reviews in
`rounds/R17/check_question_A/` (Question A on flat tubes [d1f7594a]) and `rounds/R17/check_9ff16166/`.

## Open items carried over

- M141's late referee DONE (5 Dec 23:28; addendum in `swarm/M141/REVIEW.md`): the 944 C17b survivors are points of
  two further 2-dimensional complex families without real points; nothing new for real germs. Corrections for this
  round's merge: [df5cb0e8]'s note and [3fc450df] ("p = 19 decides" is wrong as stated), old verdict 5 wrong at
  p = 13; R16's RESULTS.md Sec. 1.3 and Sec. 3 item 6 are outdated on this. Its follow-ups (addendum, Next steps)
  are **parked** (the user, 6 Dec): off this round's aim.
- R16's Next lanes stay in `rounds/R16/LANES.md` (pressure candidates among them); not carried here.

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, each removed when launched or dropped; kept clean
(`rules/ORCH.md`, A lane's life). Source in brackets. Sorted with the user, 5 Dec; 6 Dec: candidate 2 (proof map) became S2,
6 and 7 became Q1 and Q2 (the user).

1. **N = 0 uniformly.** Brief writer for X89 (Astra max) running since 6 Dec 21:07. The generic affine velocity
   fibre is empty at every profile. With X78 verdict 1 (every threefold dominates the positions, ACCEPTED) it excludes all threefolds at once, in place of the X84/X86
   generic-position case tree, and gives (T)'s threefold half at h_F = 0 too. Route: X78's corrected generators
   (`proj6_projective.md`), or an h-adic analysis at the embedded points on the two conics, where a mod-p exploration
   puts the excess. A few workstation hours. [`swarm/X88/REVIEW.md`, Next steps 2, open question 1; fact 866bc8b6]
3. **Readable proof of the intermediate node.** Write the top-degree "large-position" limit system (seven rows, three
   profile combinations o, eta, chi) in closed form and exclude the generic strata on it directly. The fallback if
   candidate 1 fails; insight into the threefold tree either way. [`swarm/X86/REVIEW_1.md`, hand-or-computer table;
   `swarm/X86/REVIEW.md`, Next steps 4]
4. **Geometric arguments carried over.** X88 proved (III) in a few lines: the tangent plane of a fourfold, pushed to
   infinity, would need infinitely many boundary directions where the equations allow two. Can such boundary-direction
   arguments replace computations elsewhere, for example in the surface exclusion (X84 verdict 1)? Exploratory; best
   after S2's proof map shows which nodes are heavy. [`swarm/X88/REVIEW.md`, verdict 3; `swarm/X88/proof.md`]
5. **Formalization scoping.** Which parts of the proof fit Lean/mathlib directly, and how a formal proof checks the
   algebraic certificates (polynomial identities via `linear_combination`; Groebner and Hilbert-polynomial certificates
   need a strategy). After S2's proof map.

## Lanes

Next free IDs: M145 (Claude; M143, M144 for Q1, Q2), X90 (Codex), S3 (strategy agents), Q3 (checking agents). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
