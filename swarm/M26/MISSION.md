# M26: the stellarator-symmetric vacuum theorem, written out in full and audited

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M26. Your cores are 0-3
(`swarm/sw run M26 ...` pins them; Singular / msolve from the shell with `taskset -c 0-3` and a `timeout`). Memory:
SW_MEM_GB at most 2 (other lanes share the machine). Large computations go to the MIT cluster: a standalone job in
`swarm/M26/cluster/` with a README (commands from a clean checkout of branch swarm, expected answers, what each outcome
means) and an ASK line on the bulletin; the orchestrator submits it and posts the result.

## Why this lane

The strongest result in reach is: **no stellarator-symmetric vacuum quasisymmetric field with nested flux tori about a
closed magnetic axis**, proved conditionally on finite algebraic statements about invariant jets at one point of a
symmetry line. The chain is spread over five lanes (X27, X29, M22, M24, M25), several steps are "accepted in outline"
only, and it has been refereed only by the orchestrator (also an AI). Before anyone calls it a result, a human expert has
to be able to read it in one place and check it. Your job is to produce that document and, while doing so, to be its
hardest referee.

## Read

`SEARCH_INSTRUCTIONS.md`; `swarm/ORCH/HANDOFF.md`; in `swarm/ORCH/referee_round3.md` the sections X27, X29 (both), M18,
M22, M24, M25, X34, X36 and the cluster addenda; then in full: `swarm/M22/theorem.md`, `swarm/M24/theorem.md` and
`result.md`, `swarm/M25/theorem.md` and `result.md`, `swarm/X27/theorem.md`, `swarm/X29/result.md`, the parts of
`swarm/M18/theorem.md` and `swarm/X10` that the chain uses (rank-one stratum, witness, normal forms), and the report's
sections on definitions (`reports/quasisymmetry.tex`, first sections) for the conventions.

## Task

1. **Dependency graph first.** List every statement the final theorem uses (definitions, normal forms, Lemma N, Lemma K,
   M22's Lemma 1 / Corollary 3 / Propositions 2, 6, M24's Theorems 0-2, Lemma S, S', Phi, Propositions R1, R2, M25's
   Lemma 1, Proposition 2, Lemma 3, Theorem L, X10's rank-one exclusion, whatever else), with its exact hypotheses
   (regularity: analytic vs C^k; closed axis; definite transverse Hessian vs strict extremum; W != 0 where; real vs
   complex), and the finite statements it is conditional on: (P_G), (U), (S) = M24's (B) on W != 0, (R*). Put it at
   the top of `swarm/M26/NOTES.md` and keep it current.
2. **Write the document**: `swarm/M26/stellarator_vacuum.tex` (self-contained LaTeX, amsart or article, compiles with
   `latexmk -pdf`; build products not committed). Contents: the problem and the definitions (quasisymmetry in the
   witness form and its equivalence to the usual definitions, nested flux tori, closed axis, stellarator symmetry);
   main theorem(s) with all hypotheses; complete proofs of every lemma in the graph, written so that a mathematician
   can check them without the lane files; the finite statements stated precisely, each with its evidence table (exact
   over Q on which sets, mod p on which sets and at which primes, which cluster runs, what is not covered); a section
   "What is not proved" (gaps, conditional steps, hypotheses that might be removable); an appendix on the computations
   (models, how to reproduce, scripts and hashes).
3. **Audit while writing.** For each step marked "in outline" anywhere in the chain: either write the full proof or
   mark it as a gap with a precise statement of what is missing. Re-derive every identity the proofs rely on with your
   own small independent code (sympy / python-flint), not by rerunning the lanes' scripts. Check that the theorem's
   hypotheses really match the question (solid torus, nested toroidal surfaces about a closed axis) and that no step
   silently assumes more (e.g. W != 0 on all of the axis, density of field lines, a Morse condition, analyticity of the
   flux function). Errors found go on the bulletin at once (tag DEAD or CLAIM with the correction) and into a section
   of the document.
4. If time remains: the pressure analogue (X36's conditional theorem: conclusion axisymmetry) as a second, shorter part
   with the same standard; and a list of the smallest finite computations that would turn the conditional theorem into
   an unconditional one, with honest feasibility estimates.

New cluster results arrive while you work (U3, Z3, AX, A1-A3, B parametric runs; X34's parameter certificate for B(9)
at the slice (1,1,1,1,-1), valid away from the roots of a degree-1342 polynomial): read the bulletin (`swarm/sw read
M26`) and `swarm/ORCH/cluster/JOBS.md` now and then, and update the evidence tables.

Evidence standards as in the README. Final: `swarm/M26/result.md` (what the document proves, what it does not, the list
of gaps), `swarm/M26/NOTES.md` (status line at top), the .tex file. Finite jets and formal solutions are not fields: say
so where it matters.
