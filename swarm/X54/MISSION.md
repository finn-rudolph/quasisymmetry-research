Last updated 2026-11-27 15:03 by the orchestrator (Claude Opus 5.5)

# X54: the soundness of the project's computational inferences (knowledge-graph review, cluster 4)

You are lane X54 (Codex). Rules: `rules/COMMON.md` (read its Standards items on standard results and on Stacks
citations), `rules/LANE.md`.

- Model: Astra (Codex, gpt-6.2-astra), effort xhigh (the user, 27 Nov).
- Kind: **structural and explanatory review lane**, in the series X50, X52, X53. No prior-art check: you revisit
  proved work, as the user asked, for what is standard, simpler arguments and gaps.
- Cores 12-15 (`swarm/.state/X54.cores`), 3 GB per process; `SW_MEM_GB` up to 6 for one run at a time when `free -g`
  allows. At most two heavy processes at once.
- No time limit; the stop criterion is below.

## Working style

- Think boldly and independently: follow your own reading of the mathematics; do not shape your work to what a
  referee might expect (the user, 27 Nov).
- The focus is the logic of the inferences. Small computations that test a hypothesis or a counterexample are welcome
  (Singular, msolve on toy systems, through `swarm/sw run X54`).
- **Standard results**: Groebner bases and F4/F5, the Rabinowitsch trick, saturation and elimination, Kummer (power)
  substitutions and their effect on ideals, reduction modulo p and good/bad primes, Hensel lifting, multimodular
  reconstruction and rational reconstruction, probabilistic linear algebra. Cite them precisely instead of re-proving:
  the Stacks Project through the offline mirror (`swarm/sw stacks search "<words>"`, `swarm/sw stacks tag <TAG>`;
  never a tag from memory), textbooks bibliographically (for example Cox-Little-O'Shea, Becker-Weispfenning,
  Eisenbud, von zur Gathen-Gerhard), marked "unverified" when you could not check the theorem number.
- Read long files by line range (grep -n the heading first).

## The question

Almost every CLAIM in the project rests on a small set of computational inferences. Are they sound, are they
standard, and are their hypotheses always checked where they are used?

1. **A `[1]` mod p.** What exactly does `[1]` of msolve modulo p (with `-l 44`, probabilistic linear algebra, sound
   "for p in (2^15, 2^16)": `rules/CLUSTER.md`, K60, K81) prove about the input? Under which conditions on the input
   (integer coefficients, its reduction mod p, lint) does it say something about the system over F_p-bar?
2. **Kummer weighting and guards** (7ec0b7a5, 4a7cd524, f254848b, K70): z -> z^k substitutions, guard (Rabinowitsch)
   variables at weight g, the claim that a `[1]` and memberships of unsubstituted polynomials are unchanged while
   bases and vdim are those of the weighted ideal. Is this standard (a finite flat extension), and is every reading in
   the graph within it?
3. **From mod p to the statement**: CLAIM at one or two primes; the census heuristic (K54: no p-torsion seen); the
   lifting criterion 029cccaf and K84. Where does the graph read more into a modular answer than it gives?
4. **Exact certificates over Q** (K65, K67, the certificate tools 8f6ac40d, 83929bb4, a521a1ae, 5883af2c, eb84e467;
   BPLANE's identities in `swarm/X47/`): reconstruction from primes plus exact verification. Is the verification step
   always complete (every identity checked over Q, denominators accounted for)?
5. **Engines and trust** (cf2727dc msolve, 8940ea6a Singular, e6534b44 python-flint, 388e24d8 M40's engine, 8da8c3b8
   qexp, K81): which decisive facts rest on one engine only, against `rules/COMMON.md` (a decisive claim needs a second
   engine or a referee's re-derivation)?

**What to find:**

- **Standard pieces** with citations, and what is specific to the project.
- **Gaps**: any place where a fact's evidence reads more than the computation gives, a missing hypothesis check, or a
  decisive claim on one engine, stated precisely (fact id, entry, the missing step). This is the most valuable part.
- **Simplifications**: one lemma stating once what a modular `[1]`, a weighted `[1]` and a guard give, which the facts
  could then cite.
- **Clean-up proposals** for the graph, K60, K70, K81, K54, K65, K67, K84. You propose; you do not edit the graph.

## Sources (read selectively)

- `swarm/sw facts show <id>` for the tool facts above and the facts whose evidence cites them; `swarm/sw facts render
  --index`.
- `qslib/README.md` ("Weighted inputs", the msolve sections), `qslib/msolve.py` header, `rules/CLUSTER.md` ("Weights",
  `-l 44`), `knowledge/methods.md` K54, K60, K65, K67, K70, K81, K84.
- `swarm/M91/` (the master suite), `swarm/M104/`, `swarm/M105/` (REVIEW), `swarm/X50/` (principle.md, REVIEW).

## What to write (`swarm/X54/`)

- `inferences.md`: each inference type, what it proves (with citations), its hypotheses and how the project checks
  them.
- `gaps.md`: every gap found, precisely, or "none found" with what was checked.
- `proposals.md`: per fact or lesson, the proposed change, with the reason.
- `result.md` at the end (`rules/LANE.md`), with "What this says about the structure" and "Next steps".

## Not in scope

- New exclusions; reruns of large computations; editing `knowledge/`, `knowledge/graph/`, `rounds/*/IDEAS.md` or other
  lanes' directories. New ideas go into `result.md`.

## Stop criterion

Stop when `inferences.md`, `gaps.md` and `proposals.md` are written.
