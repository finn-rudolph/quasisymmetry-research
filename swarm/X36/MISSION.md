# X36: stellarator symmetry WITH PRESSURE along the symmetry line: the analogues of (B) and (R*)

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X36. Your cores
are 0-5 (`swarm/sw run X36 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 0-5` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. Sub-agents follow the same rules (write only in
`swarm/X36/`, run code only through `swarm/sw run X36`, no git, no installs, no network); only you sync. Copy other
lanes' scripts into `swarm/X36/` and change their output paths before running them. msolve: expand all polynomials and
reduce every coefficient mod p before writing a modular input (`swarm/ORCH/cluster/reduce_ms.py`).

**Large computations go to the MIT cluster** (the orchestrator runs them): put a standalone job in `swarm/X36/cluster/`
(msolve inputs or a generator that runs from a clean checkout of branch swarm with python-flint/sympy/numpy and prints
`EXPORTED <file>`; see `swarm/M22/cluster/README.md` for a format that works), a README saying what each outcome means,
and post an ASK line. Jobs under 3 h are best (preemption restarts longer ones). Results: `swarm/ORCH/cluster/JOBS.md`.

## Where things stand

Read `swarm/ORCH/referee_round3.md` sections X27, X29, M22, M24, X32, M19, X24; then M24's `theorem.md` (Theorems 0-2,
Lemma 1G, Corollary 1P, Proposition 2P, Corollary 3P), M22's `theorem.md` and `cluster/README.md`, X32's `result.md`,
`theorem.md`, `syzygy_reduction.md`, `zero_strain_theorem.md`.

In vacuum the stellarator-symmetric case is reduced (M24, Theorems 1-2) to three finite statements at one point of a
symmetry line: (P) no invariant stage-11 jet with non-zero strain and W != 0; (B) zero strain along the line forces the
quadratic part of the witness to vanish at stage 9; (R*) jets with W = 0 along the line and non-zero strain have the
helicoid values. With pressure: M24's Lemma 1G / Corollary 3P is the propagation step (zero strain of u/a(p) to second
order on the line, P = p + B^2/2 not constant on it, gives u = a(p) K with K Killing, analytic case); X32 built the
invariant MHS jet model (normal form (c, alpha, delta, d, c1, r, q), normalised strain t, exact syzygy reduction) and
its stage-12 pointwise models (the pressure (P)) run on the cluster.

## Task

1. (B_p): with X32's invariant MHS model, impose zero normalised strain ALONG the line (the conditions d_x^j of the
   strain of u/a(p) on the line, as M22 did in vacuum) and decide whether the quadratic part of u/a(p) must vanish at
   some stage; find the first stage where it does (vacuum: 9; stage 7 fails). Fixed slices at two primes, then
   parameters free (cluster), then Q certificates on slices.
2. (R*_p): the dG = 0 alternative with pressure (W = 0 along the line, strain non-zero): which second jets carry such
   jets (vacuum: only the helical hypersurface, with the helicoid values), and the pressure analogue of the helicoid
   family (exact solutions with G = 0).
3. Assemble the pressure version of M24's Theorems 1-2 (state precisely which finite statements it needs, including
   X32's pointwise stage-12 one), with every hypothesis.
4. Write `swarm/X36/NOTES.md`, `swarm/X36/theorem.md`, `swarm/X36/result.md` with each item's evidence level. Finite
   jets are not fields: say so.
