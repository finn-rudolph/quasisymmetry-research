Last updated 2026-12-05 22:03 by the orchestrator (swarm/ORCH/open_round.sh)

# Round 17: lanes

Last merge commit: `c468a647392c71dcb2e119a1a5d34111ba83518e` (2026-12-05 21:59, "[ORCH] round 16 closed: graph merge (N and N_sigma proved via (T) at h_F != 0 and M142's composition; X87, X85, X81, X80...").

Status: opened 5 Dec 22:03 after round 16's close. Agreed with the user: make the proof of (N) [2f15dd88]
understandable, simpler and ready to formalize; geometric routes and insight first.

## Open items carried over

- M141's late referee (C17b at p = 17: 944 survivors outside X31 and the helical family; C19 at p = 19: none),
  running on API credits since 5 Dec 21:2x; addendum to `swarm/M141/REVIEW.md`; its result goes to this round's merge.
  Until then C17b stays out of the graph. [`rounds/R16/JOBS.md`, OUT row 12-05 21:18]
- After it: remove the cluster worktree mhd_m141b (copy its untracked files first). [`swarm/ORCH/WORKING_MEM.md`]
- R16's Next lanes stay in `rounds/R16/LANES.md` (pressure candidates among them); not carried here.

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, each removed when launched or dropped; kept clean
(`rules/ORCH.md`, A lane's life). Source in brackets. Sorted with the user, 5 Dec.

1. **N = 0 uniformly.** The generic affine velocity fibre is empty at every profile. With X78 verdict 1 (every
   threefold dominates the positions, ACCEPTED) it excludes all threefolds at once, in place of the X84/X86
   generic-position case tree, and gives (T)'s threefold half at h_F = 0 too. Route: X78's corrected generators
   (`proj6_projective.md`), or an h-adic analysis at the embedded points on the two conics, where a mod-p exploration
   puts the excess. A few workstation hours. [`swarm/X88/REVIEW.md`, Next steps 2, open question 1; fact 866bc8b6]
2. **Proof map of (N).** One self-contained document of the whole chain: M142's nine steps [aaa52484] and (T) at
   h_F != 0 [a282cf5c] with its surface and threefold halves. For each step: what it uses, hand or computer, the size
   of each certificate. The base for every simplification and for formalizing; X86's two hand-or-computer tables are
   a start. A reading and writing lane. [`swarm/M142/`; `swarm/X86/REVIEW_1.md`, `REVIEW.md`]
3. **Readable proof of the intermediate node.** Write the top-degree "large-position" limit system (seven rows, three
   profile combinations o, eta, chi) in closed form and exclude the generic strata on it directly. The fallback if
   candidate 1 fails; insight into the threefold tree either way. [`swarm/X86/REVIEW_1.md`, hand-or-computer table;
   `swarm/X86/REVIEW.md`, Next steps 4]
4. **Geometric arguments carried over.** X88 proved (III) in a few lines: the tangent plane of a fourfold, pushed to
   infinity, would need infinitely many boundary directions where the equations allow two. Can such boundary-direction
   arguments replace computations elsewhere, for example in the surface exclusion (X84 verdict 1)? Exploratory; best
   after candidate 2 shows which nodes are heavy. [`swarm/X88/REVIEW.md`, verdict 3; `swarm/X88/proof.md`]
5. **Formalization scoping.** Which parts of the proof fit Lean/mathlib directly, and how a formal proof checks the
   algebraic certificates (polynomial identities via `linear_combination`; Groebner and Hilbert-polynomial certificates
   need a strategy). After candidate 2.
6. **Question A on flat tubes [d1f7594a].** Check whether real (R5) at h_F != 0 [38754102] with Killing from the axis
   on flat tubes [79ea58dd] settles the vacuum area condition on elliptic axes (the R16 record's own composition and
   the graph merge's remark, both unrefereed). Referee-sized, reading only. [`rounds/R16/RESULTS.md`]
7. **(N) near the circle without a tube bound [9ff16166].** Verify what (N) [2f15dd88] now gives: its field form
   (no QS vacuum field near the circle without the tube bound) should follow; its stated equivalent, the circle
   isolated among level-<=4 solutions without the frequency bound, does not follow from (N). Decide whether the stated
   equivalence holds; if not, split the fact. Referee-sized, reading only. [R16 record's referee,
   `rounds/R16/RESULTS_REVIEW.md`; M126 Theorems 12-13]

## Lanes

Next free IDs: M143 (Claude), X89 (Codex). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
