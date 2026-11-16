# X33: equilibria with pressure far from symmetry: decide X24's 29-parameter stage-10 core (with the cluster)

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X33. Your cores
are 0-5 (`swarm/sw run X33 ...` pins them; msolve / Singular / julia from the shell with `taskset -c 0-5` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X33/`, run code only through `swarm/sw run X33`, no git, no installs, no network);
only you sync. Other lanes' scripts write into their own `runs/` directories: copy a script into `swarm/X33/` and change
its output path before running it. msolve: expand all polynomials (no parentheses) and reduce every coefficient mod p
before writing a modular input (the reader misparses coefficients >= 2^63).

**Large computations go to the MIT cluster.** The orchestrator runs them for you: put a standalone job in
`swarm/X33/cluster/` (msolve input files, or a generator command that runs from a clean checkout of branch swarm with
python-flint/sympy/numpy and prints `EXPORTED <file>`), a README saying what each outcome means, and post an ASK line on
the bulletin. Nodes have 96-192 cores and up to 1.5 TB; turnaround minutes to hours. Keep working meanwhile; results
appear in `swarm/ORCH/cluster/JOBS.md` and on the bulletin.

## Why

Far from symmetry, on the rank-two stratum U, the whole question is whether a non-symmetric jet survives the first
overdetermined stages. Vacuum: stage 10 at X13's fixed second jet is running on the cluster (lane K1; F4 reached
degree 13 and blew past 380 GB). With pressure (the actual target), X24 reduced stage 10 at a generic rational second
jet to an explicit finite algebraic core and nobody has tried to decide it.

## Where things stand (read these)

`swarm/ORCH/referee_round3.md` sections M19, X24, X18, M21, X13; `swarm/X24/result.md`, `core_design.md`,
`theorem.md`, `strain_derivation.md`, `transfer_derivation.md`, `all_order_core.md`, `core_export.py`,
`chart29_export.py`; saved data `swarm/X24/runs/chart29_generic.json`, `core_stage10_generic.json`,
`core_stage11_generic.json` and their chunks. Accepted: the MHS strain form, finite type on an explicit open patch
(germs there determined by their 5-jet), a 29-parameter degree-2 chart of Z_5 at a generic rational second jet in which
stage 10 is 31 rational consistency conditions and stage 11 adds 36 equations affine in 26 tail variables. The right
non-symmetry guard is the strain of u/a(p) (X18, X24), not of u.

## Task

1. Export the stage-10 core as a polynomial system over F_p (clear denominators; keep every guard: the chart's minor,
   G0, W0, the normalised strain, as Rabinowitsch variables), validate it against X24's saved data at random points
   (and at any known solution, e.g. a symmetric one if the chart contains it), and record sizes and degrees.
2. Make it decidable: exploit structure (the conditions are linear in the normalised strain, X24; absorbed versus
   genuine conditions as in M21's Corollary E for vacuum; triangular / affine pieces; good variable orders). Probe the
   dimension cheaply mod p (random specialisations of chart parameters, random linear sections; a unit ideal after k
   generic hyperplanes bounds the dimension by k - 1). Decide small versions locally, send the rest to the cluster.
3. Decide stage 10 (unit ideal mod two primes = no MHS stage-10 jet on U over this second jet, CLAIM level), or
   describe the solution set (dimension, components, real points, whether they are symmetric germs) and go to stage 11.
4. If stage 10 is decided, the same at a second generic second jet and a Q certificate where feasible.
5. Write `swarm/X33/NOTES.md`, `swarm/X33/theorem.md` for proved statements, `swarm/X33/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
