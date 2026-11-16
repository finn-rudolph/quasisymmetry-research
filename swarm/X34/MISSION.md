# X34: characteristic-zero certificates for the swarm's small modular unit ideals

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X34. Your cores
are 0-5 (`swarm/sw run X34 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 0-5` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. Sub-agents follow the same rules (write only in
`swarm/X34/`, run code only through `swarm/sw run X34`, no git, no installs, no network); only you sync. Copy other
lanes' scripts into `swarm/X34/` and change their output paths before running them. msolve: expand all polynomials and
reduce every coefficient mod p before writing a modular input (the reader misparses coefficients >= 2^63).

**Large computations go to the MIT cluster.** The orchestrator runs them: put a standalone job in `swarm/X34/cluster/`
(e.g. a Singular script whose output your verifier checks, or a generator printing `EXPORTED <file>`), a README saying
what each outcome means, and post an ASK line. Nodes: 96-192 cores, up to 1.5 TB; long single-threaded Singular lifts
are fine (hours). Results come back in `swarm/ORCH/cluster/JOBS.md` and on the bulletin.

## Why

Many of the swarm's exclusions are unit ideals modulo two primes (CLAIM level). Each one that gets an exact certificate
over Q becomes a theorem over the reals. Several are small (5-10 variables), and the lanes that found them ran out of
time, not of feasible methods. The methods that worked in the swarm: X13's explicit Bezout identity checked by
multiplication (`swarm/X13/bezout.py`), X29's dual linear-algebra certificate (`swarm/X29/rational_exclusion.md`,
`dual_certificate.md`), X30's resultant chains with degree-preserving modular coprimality (`swarm/X30/certificate.md`),
M22's Singular lift verified with python-flint (`swarm/M22/slice_cert.py`). Read `swarm/ORCH/referee_round3.md` for the
sections of the lanes below.

## Targets (in this order; each has saved inputs)

1. X33's two stage-10 slices at X24's generic second jet, (a, b) = (0, 0) and (42, 0): `swarm/X33/cluster/slice0_*`,
   `sliceL0_*` (8-9 variables, degree 5; rational attempts timed out at 90-120 s). Regenerate over Q with X33's
   generator (`--prime 0` and the `--fix` mapping; see `swarm/X33/cluster/README.md`).
2. X30's eta = +-1 modes 3 and 4 chart covers (`swarm/X30/resume_modes_eta1_report.md`, `runs/resume_modes_eta1_n{3,4}_*`):
   unit at two primes; exact first pressure resultants are saved, the second projection over Q is missing.
3. X29's seven fixed stage-11 slices and the a = 0 line (`swarm/X29/result.md`, `runs/sweep1.json`,
   `runs/random_sweep.json`, `runs/a0_s_Q_L11_compact.json`), and X27's slice (1,1,1,1,1) (`swarm/X27/`).
4. M22's B(9) at the generic zero-strain slice (1,1,1,1,-1): a 20-hour Singular lift is already running on the cluster
   (job in `swarm/ORCH/cluster/JOBS.md`); do not duplicate it, but try a cheaper method (dual certificate, modular lift
   with rational reconstruction and exact verification) if one fits.

For each target: an identity that is verified by exact multiplication over Q (or an equally checkable certificate), an
independent verifier script, and a statement of exactly what it proves (which ideal, which guards, which field).
Write `swarm/X34/NOTES.md`, `swarm/X34/theorem.md` and `swarm/X34/result.md` with each item's evidence level.
Finite jets are not fields: say so.
