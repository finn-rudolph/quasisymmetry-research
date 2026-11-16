# X29: stellarator-symmetric vacuum stage 11 over ALL second jets: slice sweep, then parametric elimination

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X29. Your cores
are 0-5 (`swarm/sw run X29 ...` pins them; msolve / Singular from the shell with `taskset -c 0-5` and a `timeout`).
Memory: SW_MEM_GB at most 4, one heavy job at a time (msolve with `-t 4` counts as one). If you delegate subtasks to
sub-agents, they follow the same rules (write only in `swarm/X29/`, run code only through `swarm/sw run X29`, no git, no
installs, no network); only you sync. Other lanes' scripts write into their own `runs/` directories: copy a script into
`swarm/X29/` and change its output path before running it.

## Where things stand

Read `swarm/ORCH/referee_round3.md` sections M18 and X27, then X27 completely (`result.md`, `theorem.md`,
`invariant_algebra.md`, `reproduce.md`, `inv_model.py`, `inv_all_a.py`, `solve_slice.py`, `degenerate_geometry.md`).
Other lanes running: M20, M21 (Claude, vacuum stage 10 on U), X28 (Codex, near-axis). Read their bulletin lines
(`swarm/sw read X29`) now and then.

At a point of a symmetry line of a stellarator-symmetric vacuum field, X27's invariant normal form has five second-jet
parameters (a, h, k, r, t) (B0 = e_z, u0 = (0, a, 1), strain s = (r+t)/2, rank two iff k g != 0). For the slice
(1,1,1,1,1) the invariant stage-11 model (all higher coefficients free, W != 0 localised) has 8 active variables and 33
equations, and msolve returns the unit ideal at two primes in about 90 s: no invariant stage-11 jet over that second
jet. The general model (second jet free) blew up after stage 7. Sampling alone cannot exclude a special subvariety of
second jets; parametric elimination can.

## Task

1. Sweep: build the invariant stage-11 model for many random rational second jets (a, h, k, r, t) with a k h s W != 0 (and
   separately on the strata X27 lists: a = 0, h = 0 umbilic, s = 0), at two primes each, and record unit ideal or not.
   Any non-unit slice is important: compute its dimension and points, check whether they are real, and report at once.
2. Parametric: free ONE second-jet parameter at a time (a line through a generic slice), then two, eliminating the
   higher coefficients; compute the set of second jets over which stage 11 is solvable (the elimination ideal in the
   second-jet parameters) as far as msolve / Singular allow. The goal is the exact locus of second jets that extend,
   ideally empty with W != 0 (then: no invariant vacuum stage-11 jet on a symmetry line with rank two, at the generic
   strata; state it with the exact hypotheses and the evidence level, exact mod p at several primes unless a
   characteristic-zero argument is found).
3. If a characteristic-zero statement is within reach (a Bezout certificate as X13 did, or msolve's rational
   reconstruction where it gives guarantees), produce it for the slices and, if possible, the parametric result.
4. Write `swarm/X29/NOTES.md`, `swarm/X29/theorem.md` for proved statements, `swarm/X29/result.md` with each claim's
   evidence level. Finite jets are not fields: say so.

## Restart (15 Nov evening, after the Codex usage-limit stop)

Your previous session was cut off at 16:32 by the Codex usage limit; the orchestrator committed its work (f143f25) and
refereed it (`swarm/ORCH/referee_round3.md`, section X29: the exact-Q exclusion at (0,1,1,2,1) and the s = 0 Killing
continuations accepted; the mod-p slices are CLAIMs). This is a fresh session with no memory of the old one: read
`swarm/X29/NOTES.md` completely and that referee section, check `swarm/X29/runs/` for runs that were killed mid-way,
and continue from the recorded next steps. Do not redo finished work.

Priorities: (1) the non-zero-strain locus: the parametric elimination (one parameter freed at a time) ran out of
memory at stage 11 under the 4 GB cap, so reduce the model first (eliminate the linear variables, use the compact
model, smaller charts, or a dual linear-algebra certificate per line as for (0,1,1,2,1)); (2) the h = 0 slice and the
other strata; (3) Q certificates for the mod-p slices. The memory rule is unchanged (at most 4 GB, one heavy job).

New lane alongside you: M22 (Claude) works on what your sweep leaves, zero strain along the whole symmetry line. Post
each result on the bulletin promptly so M22 can use it, and read its lines (`swarm/sw read X29`).
