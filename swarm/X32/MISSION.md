# X32: stellarator-symmetric equilibria WITH PRESSURE on symmetry lines: invariant stage 12 (the MHS analogue of X29)

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X32. Your cores
are 6-11 (`swarm/sw run X32 ...` pins them; msolve / Singular / julia from the shell with `taskset -c 6-11` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow
the same rules (write only in `swarm/X32/`, run code only through `swarm/sw run X32`, no git, no installs, no network);
only you sync. Other lanes' scripts write into their own `runs/` directories: copy a script into `swarm/X32/` and change
its output path before running it. msolve: expand all polynomials (no parentheses) and reduce every coefficient mod p
before writing a modular input (the reader misparses coefficients >= 2^63).

**Large computations go to the MIT cluster (new).** The orchestrator runs them for you: when a model is too big for
4 GB / 6 cores, put a standalone job in `swarm/X32/cluster/` (msolve input files, or a generator command that runs from
a clean checkout of branch swarm with python-flint/sympy/numpy and prints `EXPORTED <file>`), a README saying what each
outcome means, and post an ASK line on the bulletin. Nodes have 96-192 cores and up to 1.5 TB; turnaround is minutes
to hours. Keep working on other items meanwhile; results appear in `swarm/ORCH/cluster/JOBS.md` and on the bulletin.

## Why

The swarm's most advanced route to a nonexistence theorem is the stellarator-symmetric one (practically all designs
are stellarator-symmetric). In vacuum it has two halves: X29 (pointwise: no invariant stage-11 jet with non-zero strain
at a symmetry-line point; exact at one second jet over Q, mod p on slices and a line, parametric models now running on
the cluster) and M22 (zero strain along the whole line forces a Killing witness, which X27's Lemma C contradicts;
inductive step proved, base case mod p on many slices, parametric versions running on the cluster). The target problem
has pressure. This lane builds the pressure half of the pointwise step.

## Where things stand (read these)

- `swarm/ORCH/referee_round3.md` sections M19, X24, X27, X29, M22 (if present); `swarm/X27/pressure_analysis.md`
  (Propositions P1-P3: the complete invariant second-jet normal form with pressure at a symmetry-line point, six free
  level-two parameters (alpha, delta, d, c1, r, q) plus c = C(0), the normalized strain H = [[0,t,0],[t,0,0],[0,0,0]];
  rank two needs delta != 0; a total-pressure-critical stratum beta = 0 with a rank-two non-zero-strain invariant Z_6
  jet, exact over Q), `swarm/X27/pressure_audit.md`, `pressure_transfer_check.py`, `pressure_beta0_jet.py`.
- M19 (`swarm/M19/result.md`, `invsolve.py`, `inv12.py`): MHS genuine conditions in closed form (Phi); invariant counts
  dim Z_6^inv = 31, dim pi_6(Z_10)^inv = 12, stage 11 expected dimension +1, stage 12 -10; one homotopy reached stage
  10 and stalled at 11. X24 (`swarm/X24/result.md`, `transfer_derivation.md`): the MHS strain form, the normalisation
  a'/a = (C' - D)/C (raw sym Du is not the symmetry defect), finite type on an open patch.
- X29 (`swarm/X29/result.md`, `theorem.md`, `restart_compact.py`, `parametric_model.py`, `rational_exclusion.md`,
  `dual_certificate.md`): the vacuum pipeline you are generalising (invariant model, compaction, slices, parametric
  lines, exact-Q dual certificate). Reuse its architecture.

## Task

1. Build the invariant MHS jet model at a symmetry-line point (X27's normal form, M19's / X24's genuine conditions
   with the invariant symbol), validate it against M19's invariant counts and X27's exact beta = 0 Z_6 jet, and push it
   to invariant stage 12 (the first overdetermined stage by M19's count) with all higher coefficients free.
2. Fixed rational second jets with t != 0, delta != 0 (rank two) and generic profile data: decide invariant stage 12
   (msolve over two primes; send large ones to the cluster). Then the strata: beta = 0 (total-pressure-critical), the
   zero-strain stratum t = 0 (expect symmetric germs, as in vacuum: verify), and any stratum where your pivots vanish.
3. Parametric: free one second-jet parameter at a time (cluster), as X29 did; then characteristic zero (a dual / Bezout
   certificate) for at least one slice, X29's (0,1,1,2,1) method being the model.
4. Write `swarm/X32/NOTES.md`, `swarm/X32/theorem.md` for proved statements, `swarm/X32/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
