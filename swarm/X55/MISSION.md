Last updated 2026-11-27 15:03 by the orchestrator (Claude Opus 5.5)

# X55: Theorem G, G* and the real-geometric steps (knowledge-graph review, cluster 5)

You are lane X55 (Codex). Rules: `rules/COMMON.md` (read its Standards items on standard results and on Stacks
citations), `rules/LANE.md`.

- Model: Astra (Codex, gpt-6.2-astra), effort xhigh (the user, 27 Nov).
- Kind: **structural and explanatory review lane**, in the series X50, X52, X53 (refereed: `swarm/X50/REVIEW.md`,
  `swarm/X52/REVIEW.md`, `swarm/X53/REVIEW.md`; read X53's to see what referees expect, it covers the neighbouring
  backbone). No prior-art check: you revisit proved work, as the user asked, for what is standard, simpler arguments,
  shortcuts and gaps.
- Cores 8-11 (`swarm/.state/X55.cores`). Lane X43 (paused; its runs are on the cluster) also owns these cores: run at
  most one heavy local process at a time, 3 GB, and stop it if X43 resumes local work.
- No time limit; the stop criterion is below.

## Working style

- The focus is the logic and the real geometry of the proofs. Small computations that test a hypothesis are welcome
  (through `swarm/sw run X55`).
- **Standard results**: semialgebraic and subanalytic geometry (the curve selection lemma, Tarski-Seidenberg,
  dimension and stratification), real-analytic sets and Lojasiewicz inequalities, Artin approximation and formal
  versus convergent solutions, implicit function theorems, interval arithmetic and certified root isolation, Killing
  fields. Cite them precisely instead of re-proving: the Stacks Project through the offline mirror (`swarm/sw stacks
  search`, `swarm/sw stacks tag`; never a tag from memory), books bibliographically (for example Bochnak-Coste-Roy,
  Milnor's "Singular points of complex hypersurfaces", Bierstone-Milman, Krantz-Parks), marked "unverified" when you
  could not check the theorem number.
- Read long files by line range (grep -n the heading first).

## The question

Theorem G (6493f896) would exclude a vacuum QS field with a normalized C^2 witness and W nonzero somewhere on a closed
axis, without assuming stellarator symmetry. Its weaker form, Theorem G for curves of jets (313adedb, M66 Prop. Z),
needs only the absence of a real-analytic curve on which the second jet moves. Theorem G* (d9e8e3c6) and its odd-weight
form (a9af98f1) treat a maximum along the axis. Their open inputs are (AXG'_L) 1da07e86, (A*_L) 2a32ce71 and the
odd-weight (A^a_L) 58ff8e19; M66 excluded two certified six-jets (cdb49a21). X53's referee found that W is constant on
the axis in G's setting, so "where W != 0" is void and a C^1 witness suffices (new facts e3a277c0, a3061058).

**What to find:**

- **Standard pieces** with citations: in particular whether Prop. Z is (or follows from) the curve selection lemma or
  a standard result on real-analytic or semialgebraic sets, and what is specific.
- **Shortcuts**: a reduction of the open inputs to a finite or lower-dimensional statement (for example via curve
  selection, a dimension count on the real stage-9 family Y', or a semialgebraic argument), and how the certified
  numerics of M36 and M66 (interval functionals) fit a standard certification framework.
- **Gaps**: any step a careful reader would not accept as written, stated precisely.
- **Clean-up proposals** for the graph and its lessons. You propose; you do not edit the graph.

## Sources (read selectively)

- `swarm/sw facts show <id>` for the facts above and those they assume.
- `swarm/M66/` (result.md, REVIEW.md), `swarm/M36/`, the lanes behind 6493f896 and d9e8e3c6 (their facts' evidence
  names them), `swarm/X53/` (backbone.md, REVIEW.md), `rounds/R11/STRATEGY.md` Sec. 3 (G and G*), `PROBLEM_STATEMENT.md`.

## What to write (`swarm/X55/`)

- `realgeom.md`: the chain from a QS field to G's and G*'s finite inputs, each step marked standard (with the citation)
  or specific, and the shortcuts found.
- `gaps.md`: any gap found, precisely, or "none found" with what was checked.
- `proposals.md`: per fact or lesson, the proposed change, with the reason.
- `result.md` at the end (`rules/LANE.md`), with "What this says about the structure" and "Next steps".

## Not in scope

- New finite-stage exclusions; editing `knowledge/`, `knowledge/graph/`, `rounds/*/IDEAS.md` or other lanes'
  directories. New ideas go into `result.md`.

## Stop criterion

Stop when `realgeom.md`, `gaps.md` and `proposals.md` are written.
