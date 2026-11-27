Last updated 2026-11-27 14:16 by the orchestrator (Claude Opus 5.5)

# X53: the backbone of the main implications (knowledge-graph review, cluster 3)

You are lane X53 (Codex). Rules: `rules/COMMON.md` (read its new Standards item "Do not prove what is standard"),
`rules/LANE.md`.

- Model: Astra (Codex, gpt-6.2-astra), effort xhigh (the user, 27 Nov).
- Kind: **structural and explanatory review lane**, like X50 (`swarm/X50/`, refereed: `swarm/X50/REVIEW.md`). No
  prior-art check: you revisit proved work in the knowledge graph, as the user asked, to find simpler arguments,
  shortcuts and what is standard.
- Cores 8-11 (`swarm/.state/X53.cores`). Lane X43 (paused, its runs are on the cluster) also owns these cores: run at
  most one heavy local process at a time, 3 GB, and stop it if X43 resumes local work.
- No time limit; the stop criterion is below.

## Working style

- The focus is the logic and analysis of the proofs. Small computations that test a hypothesis are welcome.
- **Standard results:** whenever a step is a known result (Killing fields and isometries of Euclidean space,
  real-analytic continuation and unique continuation, harmonic functions, Cauchy-Kovalevskaya and formal power series,
  Artin approximation, Frobenius and integrability, symmetry reductions, Boozer coordinates and the standard
  quasisymmetry characterizations, e.g. Burby-Kallinikos-MacKay), say so with a precise citation (book, theorem and
  page, journal paper, or Stacks tag) instead of re-proving it. This is half of the task, and the user's explicit wish:
  we should not prove things that are in Stacks or textbooks.
- Read long files by line range (grep -n the heading first).

## The question

How does a quasisymmetric field lead to the finite jet conditions, and can that chain be shortened or made standard?
The main implications of the graph (`swarm/sw facts render --index`, section "Main implications") are:

- Theorem 1 c288533e and Theorem 1 at stage 10 80cae07b (M26 `swarm/M26/stellarator_vacuum.tex`, M27 Theorem A), its
  scope 6394de0d (M65) and its input (AX) at finite stages 71997388;
- Theorem A0 881d8f5d, Theorem B 0aaac2d6, Theorem G 6493f896 and its curve form 313adedb, Theorem G* d9e8e3c6,
  Theorem A_p 190c9e49;
- the near-symmetry rigidity facts 795c032a, 1c110d3e, bc834f11.

Their common backbone: the witness (the symmetry direction of a QS field) is unique where W = B.(grad F x grad G) != 0
(M26's lemma), the transverse flux Hessian and the elliptic axis give W != 0 on the axis (Lemma N), the jets at the
crossing of the axis and the symmetry line must satisfy every nominal stage, and a finite-stage exclusion forces the
witness to be Killing.

**What to find:**

- **Standard pieces**: which steps are textbook (with citations) and which are specific to this project.
- **Simplifications**: shorter proofs, unnecessary hypotheses (for example, whether stellarator symmetry, the
  normalized witness or C^2 regularity are used where they are assumed), and one step implying another across
  Theorems 1, A0, B, G and A_p (a common "reduction to jets at a crossing" lemma, if there is one).
- **Gaps**: any step that a careful reader would not accept as written, stated precisely (the referees accepted these
  implications; a second reading is still useful).
- **Clean-up proposals** for the graph and its lessons. You propose; you do not edit the graph.

## Sources (read selectively)

- `swarm/sw facts show <id>` for the facts above and those they assume.
- `swarm/M26/stellarator_vacuum.tex` and `swarm/M26/result.md`, `swarm/M27/`, `swarm/M65/`, `swarm/M34/theorem.md`,
  `swarm/M66/`, `swarm/M19/` (pressure Lemma 1), `swarm/ORCH/referee_round3.md`, `PROBLEM_STATEMENT.md`,
  `rounds/R11/STRATEGY.md` Sec. 1 and 3.

## What to write (`swarm/X53/`)

- `backbone.md`: the chain from a QS field to the jet conditions, step by step, each step marked standard (with the
  citation) or specific (with its proof or its graph fact), and the simplifications.
- `gaps.md`: any gap found, precisely, or "none found" with what was checked.
- `proposals.md`: per fact or lesson, the proposed change, with the reason.
- `result.md` at the end (`rules/LANE.md`), with "What this says about the structure" and "Next steps".

## Not in scope

- New finite-stage exclusions; editing `knowledge/`, `knowledge/graph/`, `rounds/*/IDEAS.md` or other lanes'
  directories. New ideas go into `result.md`.

## Stop criterion

Stop when `backbone.md`, `gaps.md` and `proposals.md` are written.
