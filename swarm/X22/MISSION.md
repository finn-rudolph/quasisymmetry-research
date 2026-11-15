# X22: the remaining axisymmetric exceptions: higher-contact branches (vacuum k^2 = 1 directions; pressure seeds)

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X22. Your cores
are 6-11 (`swarm/sw run X22 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 6-11` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X22/`, run code only through `swarm/sw run X22`, no git, no installs, no network);
only you sync. Other lanes' scripts write into their own `runs/` directories: copy a script into `swarm/X22/` and change
its output path before running it.

## Where things stand

Read `swarm/ORCH/referee_round3.md` sections X15, X17, X18, X19, X20, then X19 and X20 completely (`result.md`,
`theorem.md`, X19's `blowup_geometry.md`, `axis_profiles.md`, `finite_curvature.md`, `screw_log.md`,
`secular_rigidity.md`, `pencil_*`; X20's `nonlinear_status.md`, `high_tail_family.md`, `q_obstruction.md`,
`pressure_exception.md`, `translation_pressure.md`), and X17's division argument (`theorem.md` Theorem 3, `tail30.md`).
Another lane, X21, is auditing the round-4 proofs at the same time; read its bulletin lines (`swarm/sw read X22`).

Near regular symmetric solutions rigidity is proved (vacuum X15, pressure X18). At exceptional symmetric solutions
the linearisation has extra non-symmetric modes to all orders. Decided so far: rigid at X17's translation exceptions
and at X19's axisymmetric k^2 = 1/11 seed (division argument). Open:
- vacuum, X17's axisymmetric seed chi = phi + arsinh(z/R) (k^2 = 1): higher-contact branches are excluded in every
  normal direction except the pure log direction (helical pitch) and the pure P2 direction (axisymmetric profile
  drift) (X19);
- pressure, X20's two seeds (axisymmetric t = sqrt(4z^2 - 2R^2) and the Gaussian translation family): every first
  variation is obstructed at second order, but the persistent singular families are one (translation) or three
  (rotation) dimensions short of what the division argument needs (X20 `nonlinear_status.md`).

## Task

1. Decide the nonlinear question at each of these: rigidity (no solution branch of any contact order leaves the
   symmetric locus near the seed; then nearby germs are symmetric) or a genuine branch of non-symmetric solutions
   with non-symmetric LOW part. Routes: find the missing persistent families (a mode-preserving deformation of the
   symmetric background, e.g. along the log / P2 directions, which would restore the division count), a reduced
   higher-order ideal in the one-mode directions keeping the full reduced equations (not quotienting by all mixed
   images), weighted blow-ups / Newton polygons, or an exact higher-order Lyapunov-Schmidt computation.
2. A branch, if found, must be certified (Arb / interval contraction, as X3 / X12 / M18 did) and tested one stage
   further; it would be a non-symmetric quasisymmetric germ next to an axisymmetric field, which is a major result.
3. Write `swarm/X22/NOTES.md`, `swarm/X22/theorem.md` for proved statements, `swarm/X22/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
