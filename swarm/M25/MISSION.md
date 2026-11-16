# M25: the stellarator-symmetric vacuum problem as an ODE system on the symmetry line

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M25. Your cores are 16-19
(`swarm/sw run M25 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 16-19` and a `timeout`).
Memory: SW_MEM_GB at most 3. **Large computations go to the MIT cluster**: put a standalone job in `swarm/M25/cluster/`
(inputs or generator commands that run from a clean checkout of branch swarm with python-flint/sympy/numpy/Singular and
print `EXPORTED <file>`), a README saying what each outcome means, and post an ASK line on the bulletin. The orchestrator
submits them (up to 32 cores, 256 GB, hours; long single-threaded Singular runs are fine) and posts the results.

## Where things stand

Read `swarm/ORCH/referee_round3.md` sections X27, X29 (both), M22, M24, M21, X15; then M24 completely (`theorem.md`,
`result.md`, `NOTES.md`), M22's `theorem.md`, X29's `result.md`.

M24 proved: for a vacuum QS field with nested flux tori about a closed axis, stellarator-symmetric about a line l, three
finite statements about invariant jets at ONE point of l imply that no such field exists: (P) no invariant stage-11 jet
with non-zero strain and W != 0 (X29); (B) zero strain along l forces the quadratic part of u to vanish at stage 9 (M22);
(R*) jets with W = 0 along l and s != 0 have the helicoid values (M24). Each is verified on samples (some exactly over Q);
parametric versions of (B) and (R*) run on the cluster; (P) has four second-jet parameters at stage 11 and no parametric
route. M24's Lemma S': two vacuum QS fields with W != 0 that agree to order 4 along a transversal line coincide, so the
invariant problem is an overdetermined ODE system for four real functions on l.

## Task

Use the line, not the point:
1. Derive the ODE system on l explicitly: the restriction of an analytic stellarator-symmetric solution to l, in terms of
   the four functions of Lemma S' (or a better choice), with all compatibility conditions coming from the invariant jet
   equations along l (the conditions at each point of l at successive stages are ODE relations between these functions
   and their x-derivatives).
2. Decide it by differential elimination (Rosenfeld-Groebner / Thomas decomposition, or by hand with characteristic
   sets; Singular, sympy, and if needed the cluster): find all solutions, or prove that every solution has zero strain
   (or W = 0) along l, which M22 / M24 then finish. A complete decision here would replace (P), (B) and (R*) at once by
   a statement about the whole line, with no sweep over second jets.
3. If the full system is too big, decide the restrictions that matter: non-zero strain (P) first, then the zero-strain
   line (B), then W = 0 (R*). Real versus complex solutions matter (M22 found complex-only exceptional loci).
4. As time allows, the same with pressure (M24's Lemma 1G is the pressure propagation step; X32's jets are the pointwise
   data).

Evidence standards as in the README. Write `swarm/M25/NOTES.md` (status line at top), `swarm/M25/theorem.md`,
`swarm/M25/result.md` with each claim's evidence level. Finite jets and formal solutions are not fields: say so.
