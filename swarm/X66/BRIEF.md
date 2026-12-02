# X66: what a foliation of tori allows: field and pressure on a family of flux surfaces

Brief by the orchestrator. The user chose this lane from the R14 strategy panel on 2 Dec. The idea is yours, from
your proposal as panelist: `rounds/R14/strategy/astra.md`, proposal 1. Read that section first; this brief does not
repeat its formulas.

## The question

The original problem (`PROBLEM_STATEMENT.md`) allows pressure. The vacuum finite-type arguments did not transfer to
MHD because the current and pressure profiles are free [b43c8219] (`swarm/X24/result.md`). This lane asks how much a
prescribed family of flux tori already fixes.

**Step 1: the dichotomy on one regular pressure torus.** Take t a label of the tori, m = |grad t|^{-1}, and the
weighted harmonic forms beta_c and gamma_c = m * beta_c, one pair for each period vector c. Claim: either
- at most six period ratios c are compatible with Boozer symmetry, via the degree-6 determinant of
  beta_c ∧ dF_c and gamma_c ∧ dF_c at two points; or
- one circle action preserves both the surface metric and m.

Check every step of the proposed proof of the exceptional case in astra.md: the cycle e, L_e(c), the quartic, G = G(y),
the transport equation for q - q_*, and the conclusion that the x-translation preserves g^{ij} and m. Repair it or
find the gap. **This step is the gate.** If the dichotomy is false, give the counterexample torus and stop.

**Step 2: across the surfaces.** On a differentiable branch of period directions, the remaining force balance is
j = -p'/a^2 - (a'/a) F_0. So j must lie in the span of 1 and F_0 on the whole torus, and where F_0 varies this fixes
a(t) and p(t). Check:
- the converse with one symmetry winding fixed across the shell;
- the axisymmetric control, where every period direction passes;
- the Solov'ev example (`reports/guide.tex`; astra.md reports p' = -(8 + 2c) there).

## The critic's test (`rounds/R14/critic.md`)

State in `result.md` where a counterexample to the original problem could still live after your result. astra.md
names the place:
- a nonsymmetric embedding with one surviving ratio per torus, fitting one winding and the normal equation, and
  extending to the axis;
- an all-closed-line interval.

Say what your result proves about that place. Also say whether the all-ratios case reduces, under C6's hypotheses
(`swarm/C6/lemma2_branchA.md`), to a Euclidean rotation, and which hypotheses that needs.

## Known results and sources

- Perrella, Pfefferlé and Stoyanov, Theorem 7 (weighted Hodge theory; astra.md gives the link).
- Boozer coordinate formulas: `reports/guide.tex`.
- The pressure facts: `swarm/sw facts show b43c8219`; the index is `swarm/sw facts render --index`. Do not read
  `knowledge/graph/` in bulk.
- `swarm/X24/result.md`; `swarm/C6/lemma2_branchA.md`; `swarm/P1/NOTES.md` (referee R18).

## How to work

Geometry first: harmonic forms, period lattices, isometries, force balance. Use sympy only for exact checks a reader
can rerun in seconds (the transport coefficients, the Solov'ev control). No Taylor expansions and no long case
analyses.

## Setup

- Agent: astra (gpt-6.2-astra), effort xhigh, in the repository.
- Rules: `rules/LANE.md` (status line, inbox, `swarm/sw`).
- Cores 0-3: run with `SW_CORES=0-3 swarm/sw run X66 ...`.
- Memory: 1 GB.
- Time limit: 4 hours from the start.
- No cluster.
- `result.md`: statements, complete proofs, what failed with its exact scope, and the critic's test.
