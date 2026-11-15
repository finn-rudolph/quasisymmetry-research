# X19: vacuum class (b): nonlinear rigidity (or a branch) at the AXISYMMETRIC exceptional family found by X17

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X19. Your cores
are 0-5 (`swarm/sw run X19 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 0-5` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X19/`, run code only through `swarm/sw run X19`, no git, no installs, no network);
only you sync.

## Where things stand

Read `swarm/ORCH/vacuum_U_background.md`, then X15 and X17 completely (`result.md`, `theorem.md` and the files they
cite: for X17 especially `rotation_invariant.md`, `rotation_spectrum.md`, `rotation_nonlinear.md`, `spectral_limits.md`,
`tail30.md`, `structural.md`, `rotation_seed.py`, `rotation_quadratic.py`), and the referee notes on both
(`swarm/ORCH/referee_round3.md`, sections X15 and X17). Other lanes running: M20, M21 (Claude: vacuum stage 10 on U,
structural), X18 (Codex: the MHS analogue of X15). Read their bulletin lines (`swarm/sw read X19`) now and then.

- X15: near a symmetric jet s on U where the rank criterion (R_L) holds, every nearby solution germ is symmetric.
- X17: (R_L) fails at every L on explicit symmetric backgrounds on U that carry linearised non-symmetric modes to all
  orders. On the translation component (inverse-Gaussian seed and 31 certified seeds of a 10-parameter family) a
  division argument still proves nonlinear rigidity. At the axisymmetric seed chi = phi + asinh(z/R), K = d_phi
  (a six-parameter exceptional family), ker J_10 = T N_10 + three non-Killing modes, and every non-zero transverse
  FIRST variation is obstructed at SECOND order (all six quadratic monomials independent modulo im J and the mixed
  Hessians; exact over Q at stages 10 and 11). Branches with higher contact to N_10 are not excluded.

Axisymmetric backgrounds are the symmetric fields that come with flux tori, so this is the exceptional case that matters
most: a branch here would be a non-symmetric vacuum QS germ next to an axisymmetric field.

## Task

1. Decide nonlinear rigidity at the rotational exceptional seed (and on as much of its six-parameter family as you
   can): either Z_L = N_L near it (every nearby stage-L solution has symmetric (L-2)-projection, hence nearby germs
   are symmetric), or a genuine branch of solutions with non-symmetric LOW part leaving the family. Routes: X17's
   division argument in codimension three (the locus D of points of N_L carrying extra kernel, its dimension and the
   rank of the divided equations; a blow-up along N_L in the three normal variables; the stratification by the number
   of surviving modes), a Newton-polygon / weighted-homogeneous analysis of the reduced bifurcation equations with
   tangential and normal scalings, or a higher-order Lyapunov-Schmidt computation in exact arithmetic. Any branch you
   find must be certified (Arb / interval contraction, as X3 / X12 / M18 did) and tested at the next stage.
2. Classify the exceptional AXISYMMETRIC data on U: for chi = phi + f(R, z) (and C phi + f in general normalisation),
   for which harmonic profiles f does V(B) contain non-Killing modes? X17's finite-type theorem (V(B) of order 9,
   dim <= 36) turns this into a finite differential-algebraic problem; X17 found two Legendre-l=2 modes and a log R
   mode at f = asinh(z/R). Is the six-parameter family all of it?
3. Write `swarm/X19/NOTES.md`, `swarm/X19/theorem.md` for proved statements, `swarm/X19/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
