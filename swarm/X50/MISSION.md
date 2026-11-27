Last updated 2026-11-27 12:19 by the orchestrator (Claude Opus 5.5)

# X50: one principle behind the lift to characteristic 0 (knowledge-graph cluster 1)

You are lane X50 (Codex). Rules: `rules/COMMON.md`, `rules/LANE.md`.

- Model: Astra (Codex, gpt-6.2-astra), effort xhigh (the user, 27 Nov).
- Kind: **structural and explanatory lane.** No prior-art check: this lane revisits work already in the graph, as the
  user asked: find simpler arguments, shortcuts and the unifying principle behind proved facts, to gain structural
  insight and to clean up the theory.
- Cores 12-15 (`swarm/.state/X50.cores`), 3 GB per process; `SW_MEM_GB` up to 6 for one run at a time when `free -g`
  allows. At most two heavy processes at once: the workstation is shared.
- No time limit. The stop criterion is below.

## Working style

- Think as long as the problem needs. The focus is structure: statements, proofs, mechanisms.
- Small computations that test a hypothesis are welcome: worked examples, counterexample searches, re-derivations on
  a small system. Small cluster jobs are allowed too when a hypothesis needs one (`rules/LANE.md`, "Cluster requests";
  weights per `rules/CLUSTER.md`, "Weights"), but they serve the argument, not the other way round.
- Read long files by line range (grep -n the heading first).

## The question

Every route to Theorem 1 and to Theorem A0 now stops at the same step: a polynomial system that is a UNIT modulo a
prime p (65521) must be shown to have no point in characteristic 0. A K-point (K a number field, v a place above p)
can escape the mod-p statement by reducing to infinity or onto a guard. In the last days the project has closed such
boundary strata with several different tools:

1. **The thick-boundary Nakayama step** (M83, cec55bc5): (T1) membership of theta^k modulo the uniformizer, (T2)
   injectivity of the uniformizer on the thick boundary quotient by I + (theta^k); family form (M85, 2e47fe33) with
   etale and reduced-fibre criteria; Lemma R with lengths, p-torsion at the associated primes of the special fibre
   (M86 Theorem L, 0ccb5a02); Propositions K and V for corners and thick units (M86, 0a191581); Lemma G'' and
   Proposition F as used by X47 and X48. Method lesson K84 (`knowledge/methods.md` line 1149).
2. **A pointwise valuation argument** (X45, fact 00066630, `swarm/X45/theorem.md`): at a place above p, write the
   escaping jet as t times a chain direction plus an integral remainder; integral left inverses from unit pivots; the
   ultrametric inequality splits into "reduces to an excluded mod-p jet" or "one equation gets negative valuation".
   It needed no Groebner basis over Q and no nondegeneracy condition (N).
3. **Integral ratios, adapted charts and a graph-Jacobian argument** (X47, d4dedf66, `swarm/X47/theorem.md`): two
   ratios a = (s g1 + 16 z^2 - 2z)/h and r = P/h forced integral by valuations; complete-intersection coefficient
   ideals giving T2 without a basis over Q; relative T1 at the walls; a unit Jacobian pinning nearby zeros to h = 0;
   rank-two normal sheets.
4. **Proposition F at order k with theta = g** (X48, running; `swarm/X48/`), where a first-order system has solutions
   and the obstruction comes at second order.
5. **Exact certificates over Q** where they are small: BPLANE's two identities (23824c47), the Cramer circuit
   D(h,s) g1^2 in the ideal (6957894c), and M108's analysis of why such circuits stop (`swarm/M108/PRIOR_ART.md`).

**What to find:**

- **One principle** (a valuative criterion) of which tools 1-4 are special cases, stated so that a referee can check
  it, with its proof. For example: a K-point with some coordinates of positive or negative valuation, the residue of
  a suitably normalized system at that valuation, and the mod-p statement that excludes it; what "normalized" means
  (charts, integral ratios, blow-ups), and when finitely many normalizations suffice.
- **Simpler proofs** of the proved lifting lemmas (cec55bc5, 2e47fe33, 0ccb5a02, 0a191581, Lemma G'', Proposition
  F), or a proof that one implies another; hypotheses that turn out unnecessary (as (N) did for X45).
- **A decision procedure**: for a given boundary stratum, which tool applies, what must be checked mod p and what
  exactly over Q. Apply it to the strata still open in X48 (the pivot walls and the rank divisor of I105; I104) and
  X49 (the corners and parameter poles of (AX0)(i)'s lift; `swarm/X49/PRIOR_ART.md`): say for each what the principle
  predicts, without doing their work.
- **Clean-up proposals for the graph**: facts that are special cases of one statement, facts to merge or retire,
  statements to sharpen, and a rewrite of K84. You do not edit the graph; you propose.

## Sources (read selectively)

- Facts: `swarm/sw facts show <id>` for cec55bc5, 2e47fe33, 0ccb5a02, 0a191581, 00066630, 1adf35ab, 20033f92,
  d4dedf66, 6957894c, 23824c47, 7ec0b7a5 (Kummer weighting) and the ones they cite.
- `swarm/M83/theorem.md`, `swarm/M85/theorem.md`, `swarm/M86/theorem.md` and their REVIEW.md.
- `swarm/X45/theorem.md`, `strata.md`, `REVIEW.md`; `swarm/X47/theorem.md`, `result.md`, `REVIEW.md`;
  `swarm/X48/theorem.md`, `strata.md` (running: read only).
- `swarm/M93/PRIOR_ART.md` (the lift programme for (AX)(i)), `swarm/M107/PRIOR_ART.md`, `swarm/M108/PRIOR_ART.md`,
  `swarm/X49/PRIOR_ART.md`.
- `rounds/R11/STRATEGY.md` Sec. 2; K84, K67, K65 in `knowledge/methods.md`.

## What to write (`swarm/X50/`)

- `principle.md`: the unifying statement(s) with proofs, written for a referee; each special case derived from it,
  with the place where the original proof was longer or needed more.
- `proposals.md`: per fact or lesson, the proposed change (simpler proof, merge, retire, sharpen), with the reason.
- `procedure.md`: the decision procedure and its predictions for X48's and X49's open strata.
- `result.md` at the end (`rules/LANE.md`), with "What this says about the structure" and "Next steps".

## Not in scope

- Doing X48's or X49's strata yourself; editing `knowledge/`, `knowledge/graph/`, `rounds/*/IDEAS.md`, or other lanes'
  directories (X48 and X49 are running: read only). New ideas go into `result.md`.

## Stop criterion

Stop when `principle.md`, `proposals.md` and `procedure.md` are written. If no single principle covers the tools, say
so with the reason (which feature of which tool resists), and still deliver the simplifications and the procedure you
found.
