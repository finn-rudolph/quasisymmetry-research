# M28: a new route for the general case (no symmetry assumed, far from symmetric equilibria)

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M28. Your cores are 12-15
(`swarm/sw run M28 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 12-15` and a `timeout`).
Memory: SW_MEM_GB at most 2 (other lanes share the machine). Large computations go to the MIT cluster: a standalone job
in `swarm/M28/cluster/` with a README and an ASK line on the bulletin; the orchestrator submits it and posts the result.

This is a long shot, and the lane is judged by the quality of what it learns, not by whether it closes the problem.

## The problem as it stands

The question (`SEARCH_INSTRUCTIONS.md`): an exact MHS equilibrium on a solid torus, quasisymmetric, nested flux tori,
|B| not constant on them, no continuous Euclidean symmetry; or a proof that none exists.

What is settled (read `reports/quasisymmetry.tex` sections round 2 to round 4, `swarm/ORCH/HANDOFF.md` section 5, and
the referee notes in `swarm/ORCH/referee_round2.md`, `referee_round3.md`):
- **Near symmetry**: QS equilibria jet-close to regular axisymmetric or helical ones are symmetric (X15, X18), globally
  for Solov'ev and generic tokamak-like equilibria (X25, X26); the exceptional symmetric data are a thin algebraic set.
- **Strata**: the rank-one stratum is excluded on nested QS tori (X10); class (b) is the whole non-symmetric problem
  (M8); magnetically symmetric class (b) has all-order germs with translation-invariant B (X5).
- **Stellarator symmetry**: reduced to finite statements on one symmetry line (M22, M24, M25: lanes M26, M27 work on it).
- **Near-axis**: obstructions at orders 2-5 for nearly circular and closed 3D axes (X28, X30, M23, X31).
- **Far from symmetry, no symmetry assumed: OPEN.** Formal jet counts suggest rigidity (vacuum stage 10 and MHS stage 11
  on U are overdetermined), but every exact decision explodes: K1's vacuum stage-10 models ran out of memory at 380 GB in
  one F4 round of degree 13; X33's MHS core at 256 GB in degree 9; X32's stellarator-symmetric pressure stage 12 too.
  Structure known: M20 (intrinsic frame (F, G, chi), compatibility 2 kappa - Lap N / N = c, formal integrability),
  M21 (the 28 stage-10 conditions are -lin Ric(B, B) in strain form; finite type off umbilics; Lemma F), X24 / X33 (MHS
  strain form, rank stratification by L, identity 4L = G0^2 - B0 . (grad(p + F/2)_0 x grad G0)), M18 / M19 (closed forms
  Delta(u.grad F) and Phi of the genuine conditions), X12 (local non-extension certificates), X16 (invariant solutions
  under non-isometric groups cannot carry compact flux tori).

## Task

Find a route that does not depend on brute-force elimination at a generic point. First spend real effort on choosing:
read the structural results above and write in `swarm/M28/NOTES.md` a short assessment of 3-5 candidate routes (what
each would prove, what it needs, why earlier lanes did not take it, a first test that would kill it quickly). Candidates
to consider (not a list to work through):
- **Restrict to a curve, as M25 did for stellarator symmetry.** M25's success came from turning a pointwise problem with
  many parameters into an overdetermined ODE system along a line. Without symmetry, is there a distinguished curve (the
  magnetic axis, a closed field line on a rational surface, a u-orbit, an umbilic curve, the zero set of some invariant)
  along which the QS system restricts to a closed ODE system with hidden conditions that can be decided?
- **Global arguments on a flux torus**: integral identities from the strain form (-lin Ric(B, B)), a maximum principle,
  a Bochner-type formula for the witness u on the torus (u is tangent to the tori, divergence-free, commutes with B);
  an index / degree argument for the closed orbits of u (on rational surfaces) against the field-line structure.
- **Geometric reformulation**: M20's intrinsic frame turns the problem into flat metrics with three fixed entries; a
  Cartan-Kaehler / exterior differential system analysis of involutivity with the torus topology; whether the
  characteristic variety forces symmetry.
- **Construction**: if the obstructions are all local-generic, a non-symmetric solution would have to live on a special
  stratum; identify the strata where the counts are NOT overdetermined and try to construct there (exact ansatz, formal
  series plus convergence).
Then pursue the best one or two as far as possible. Prove what can be proved, with exact checks; mark everything else as
conjecture with the evidence. If after a serious attempt no route gives traction, a result.md that explains precisely
why each candidate fails (with the decisive computation or counterexample) is a good outcome.

Evidence standards as in the README. Final: `swarm/M28/result.md`, `swarm/M28/theorem.md` (if anything is proved),
`swarm/M28/NOTES.md` (status line at top). Finite jets and formal solutions are not fields: say so.
