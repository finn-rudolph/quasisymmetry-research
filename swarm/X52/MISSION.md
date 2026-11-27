Last updated 2026-11-27 14:16 by the orchestrator (Claude Opus 5.5)

# X52: why stage 10 works (knowledge-graph review, cluster 2)

You are lane X52 (Codex). Rules: `rules/COMMON.md` (read its new Standards item "Do not prove what is standard"),
`rules/LANE.md`.

- Model: Astra (Codex, gpt-6.2-astra), effort xhigh (the user, 27 Nov).
- Kind: **structural and explanatory review lane**, like X50 (`swarm/X50/`, refereed: `swarm/X50/REVIEW.md`). No
  prior-art check: you revisit proved work in the knowledge graph, as the user asked, to find simpler arguments, the
  mechanism behind several facts, and what is standard.
- Cores 12-15 (`swarm/.state/X52.cores`), 3 GB per process; `SW_MEM_GB` up to 6 for one run at a time when `free -g`
  allows. At most two heavy processes at once.
- No time limit; the stop criterion is below.

## Working style

- The focus is structure: statements, proofs, mechanisms. Small computations that test a hypothesis are welcome, and
  small cluster jobs when a hypothesis needs one (`rules/LANE.md`, "Cluster requests").
- **Standard results:** whenever a fact or step is a known result (linear algebra, Cramer's rule and adjugates, Schur
  complements, elimination theory, the Jacobian criterion, Hensel, Artin approximation, jets and Cauchy-Kovalevskaya,
  harmonic and real-analytic function theory), say so with a precise citation (Stacks tag, or book, theorem and page)
  instead of re-proving it. This is half of the task, and the user's explicit wish: we should not prove things that are
  in Stacks or textbooks. X50's referee found X50's "new" criterion was Stacks 00IA.
- Read long files by line range (grep -n the heading first).

## The question

Why does (AX)(i) fail first at stage 10, and why do the stage-10 obstructions localize as they do? The graph explains
this by several facts that grew separately:

- the stratified Cramer rules: 6cde18ab (M96, at invariant stage-9 jets), 75e0c575 (the odd system's level-8 block,
  the free family through Z), 2755f7f2 (common zeros of F1..F4 on the stage-9 cover lie in E_T), 634ee970 (the face
  s = 0, M101), 53994033 (the wall g = 0, M103);
- the container forms of Theorem 1: 30948700 and 4fdfb117 (`rounds/R10/container_theorem.md`);
- the five stage-10 functionals f306189d (M63) and the shear chain at g = 0: 68342c39, 0d44ccda, b5b9aa4b (M94) and
  the U35 identities 13108f34 (M97, exact over Q);
- M40's Lemma 1 (the velocity of the odd second jet) and its pressure form 6770bf8b; the odd sector with pressure
  67e22ac9 and the count criterion of K10 (X46's referee: a container localizes only if f < k < f + d);
- the expected-dimension counts f04ab334 (vacuum) and 028c727c (pressure).

**What to find:**

- **The mechanism**: one statement (for example a structure theorem for the invariant jet system at the crossing:
  graded, triangular, with the odd/even split, the level-8 block and the displacement v) from which the Cramer rules,
  the container forms and the count criterion follow, with the shear chain as its degeneration at g = 0. State it so
  that a referee can check it.
- **What is standard** in these facts (Cramer's rule, adjugate, Schur complement, Jacobian criterion, dimension counts,
  Hensel and approximation), with citations, and what is specific (the particular ranks, identities and strata).
- **Simpler proofs** where they exist, or a proof that one fact implies another.
- **Clean-up proposals** for the graph (merges, retirements, sharper statements, citations) and for the lessons K45,
  K71, K91, K10 (`knowledge/methods.md`, `knowledge/mathematics.md`). You propose; you do not edit the graph.

## Sources (read selectively)

- `swarm/sw facts show <id>` for the facts above and those they cite.
- `swarm/M96/` (theorem.md, result.md, REVIEW.md), `swarm/M101/PRIOR_ART.md`, `swarm/M103/` (PRIOR_ART, REVIEW),
  `swarm/M94/theorem.md`, `swarm/M97/` (U35), `swarm/M63/result.md`, `swarm/M100/` (the counts), `swarm/X46/`
  (PRIOR_ART, REVIEW), `rounds/R10/container_theorem.md`, `rounds/R11/STRATEGY.md` Sec. 4-5.

## What to write (`swarm/X52/`)

- `mechanism.md`: the unifying statement(s) with proofs (citing standard results), each fact above derived from it or
  placed relative to it.
- `standard.md`: per fact or step, what is standard (with the citation) and what is specific.
- `proposals.md`: per fact or lesson, the proposed change, with the reason.
- `result.md` at the end (`rules/LANE.md`), with "What this says about the structure" and "Next steps".

## Not in scope

- New exclusions of (AX)(i) or (AX0) strata (lanes X49, and a check for I108, work on those); editing `knowledge/`,
  `knowledge/graph/`, `rounds/*/IDEAS.md` or other lanes' directories. New ideas go into `result.md`.

## Stop criterion

Stop when `mechanism.md`, `standard.md` and `proposals.md` are written. If no single mechanism covers the facts, say so
with the reason, and still deliver the standard-results map and the simplifications you found.
