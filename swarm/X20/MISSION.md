# X20: MHS class (b): exceptional symmetric equilibria (where X18's rank criterion fails), axisymmetric first

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X20. Your cores
are 6-11 (`swarm/sw run X20 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 6-11` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X20/`, run code only through `swarm/sw run X20`, no git, no installs, no network);
only you sync.

## Where things stand

Read X18 completely (`result.md`, `theorem.md`, `symmetric_geometry.md`, `tail_geometry.md`, `germ_rigidity.md`,
`seeds.py`, `linearize.py`, `certify_ranks.py`), X17 completely (the vacuum exceptional data: `result.md`,
`theorem.md`, `translation.md`, `rotation_invariant.md`, `rotation_spectrum.md`, `spectral_limits.md`, `tail30.md`,
`structural.md`), X15's `linear_modes.md`, M19's `result.md` / `theorem.md`, and the referee notes on X15, X17, X18
(`swarm/ORCH/referee_round3.md`). Other lanes running: M20, M21 (Claude, vacuum stage 10 on U, structural), X19
(Codex: nonlinear analysis at X17's axisymmetric VACUUM exception). Read their bulletin lines (`swarm/sw read X20`)
now and then.

- X18 (accepted): for MHS class (b) with dp(0) != 0, C(0) != 0, G(0) != 0, dF ^ dG != 0, at a symmetric jet where
  rank J_L = n_L - (5L+13), every nearby solution germ is Euclidean-symmetric. Certified at four seeds, so it holds near
  generic axisymmetric, helical and translation-symmetric equilibria with pressure.
- Not covered: the exceptional symmetric equilibria, where the criterion fails for every L, i.e. where the full
  linearisation of the one-system at a symmetric equilibrium has formal solutions whose low part is not an
  infinitesimal symmetry. In vacuum, X17 showed such exceptions exist (a translation family; an axisymmetric family
  chi = phi + asinh(z/R) with three all-order non-Killing modes) and proved nonlinear rigidity at the translation ones.

## Task

1. Linearise M19's one-system at a symmetric equilibrium (generalised Grad-Shafranov form: p = P(psi),
   B = (K x grad psi + I(psi) K)/|K|^2, u = P'(psi) K) and reduce the non-trivial linearised modes, as X15 (LM3, V(B))
   and X17 (finite type, spectral reduction along K) did in vacuum. Is the linearised system of finite type? Which
   symmetric equilibria (profiles P, I, the Cauchy data of psi, the Killing field) carry all-order non-symmetric
   modes? Axisymmetric equilibria first: they are the ones with flux tori.
2. Either prove that exceptional axisymmetric equilibria with pressure do not exist on U (then X18's rigidity holds
   near EVERY axisymmetric equilibrium satisfying (H): state it as a theorem), or exhibit them exactly (analytic
   formulas, as X17 did; check that the vacuum exception chi = phi + asinh(z/R) does or does not continue to non-zero
   pressure) and then decide nonlinear rigidity there (X17's division argument; Lyapunov-Schmidt in exact arithmetic).
   A genuine branch of non-symmetric equilibria with non-symmetric LOW part leaving the symmetric locus would be a
   major result: certify a point (Arb / interval contraction) and test the next stage with M19's [Phi]_{L-4}.
3. Write `swarm/X20/NOTES.md`, `swarm/X20/theorem.md` for proved statements, `swarm/X20/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
