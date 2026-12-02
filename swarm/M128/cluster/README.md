Last updated 2026-12-02 08:20 by M128 (Claude Opus 5.5)

# M128 cluster requests

All commands run from the repository root of a checkout of branch `swarm` at a commit that contains this file
(conda env `qs`: python-flint, sympy; msolve master through the drivers). Outputs go to `../out/M128/JOBS/`
(`~/orcd/scratch/orch/out/M128/JOBS`).

## JOBS

**Job S: the stellarator-symmetric form of (R4) [da2ce361] at two random symmetric constant points, W free, mod two
primes.** Designed by X64's referee (`swarm/X64/REVIEW.md`, "Job design", Next steps 1); prepared and smoke-tested
here (`swarm/M128/result.md`). It is the one form of (R4) in reach, and it bears directly on (N_sigma) [7f470209].

**What is computed.** At a symmetry point of a stellarator-symmetric germ the state lies in the 4-dimensional set
Fix = (k, gam, bet, rho) (M126 Lemma 7.1: K = Kb = k, g = i gam, Q = i bet, Q' = Qb' = rho, J = 0,
omega_G = l_FG = 0), W = 4 k gam is free, and the odd X^k Xi_4 vanish on Fix (the generator asserts it). So
V_sigma = Fix /\ {N_2 = N_4 = ... = N_12 = 0} /\ {k gam bet != 0}, with N_k = X^k Xi_4 on Fix, holds the symmetry points
of all symmetric level-<=4 germs at these constants, for every W, with no slicing. The question: is every point of
V_sigma a symmetric Killing point (KC1 = ... = KC4 = 0, the referee's equilibrium conditions on Fix)?

**Two charts of the same question.** (1) The referee's variables k, gam, bet, rho (`TAG = s<seed>_p<p>_K12_g4`).
(2) New here: every N_k, and every KC_i, has monomials k^e gam^a bet^b rho^r with (e, a, b) mod 2 in one coset of
{000, 111}, so V_sigma is invariant under the sign group {(e_k, e_g, e_b): e_k = e_g e_b} of order 4. On the torus
k gam bet != 0 the map (k, gam, bet) -> (X, B, Z) = (k^2, bet^2, k gam bet) is onto the torus X B Z != 0 with the group
orbits as fibres (char != 2), and each polynomial is a unit times a polynomial in (X, B, Z, rho). So the same
Rabinowitsch question in the variables X, B, Z, rho (`TAG = s<seed>_p<p>_K12_xbz_g4`) has the same answer, with
degrees 14-39 instead of 17-47 and a quarter of the points (5 Killing orbits instead of 20 points). Which chart F4
finishes first is not known (workstation, below); the chart (2) runs are the primary request, two chart (1) runs the
cross-check of the reduction.

**Inputs** (`swarm/M128/gen_jobS.py`, from the referee's `swarm/X64/review/sym_fix.py`; written by
`qslib.msolve.write_input`, linted; guard k*gam*bet (X*B*Z) and the Rabinowitsch variable at weight 4). Four
configurations: seeds 7 and 13 (random nonzero integer symmetric constants, h_F < 0, the SAME integers at both
primes), primes 65537 and 65521:
- seed 7: h_F = -320874, h_FF = 987817, omega_F = -683647, l_FF = -171996, l_GG = 365108;
- seed 13: h_F = -456820, h_FF = -390237, omega_F = 437090, l_FF = 907443, l_GG = 434623.
Per TAG: `_rab.ms` (decisive: N_2..N_12, guard, target T = c1 KC1 + ... + c4 KC4 with random integer c_i),
`_main.ms` (N_2..N_12, guard), `_ctl.ms` (main + KC1..KC4), `_kill.ms` (KC1..KC4, guard). Expected sha256 of all 32:
`swarm/M128/cluster/SHA256SUMS.txt` (about 300 KB each).

### Stage 1: inputs and positive control (about 3 min, < 2 GB)

```bash
mkdir -p ../out/M128/JOBS/ans && sbatch -p mit_preemptable -c 4 --mem=8G -t 01:00:00 -J M128prep -o ../out/M128/JOBS/prep.slurm.out swarm/ORCH/cluster/shell_job.sbatch M128 'bash swarm/M128/cluster/jobS_prep.sh ../out/M128/JOBS'
```

`jobS_prep.sh` generates the 32 inputs into `../out/M128/JOBS/in/` (about 20 s per configuration and chart), checks
them against `SHA256SUMS.txt` (exit 4 on any difference), runs the controls `kill` and `ctl` exactly
(`gen_solve.sh -G g2 -l 2`, seconds), and prints their read-out. Exit 0 only if all eight controls are OK. Expected
(as on the workstation, `swarm/M128/ws/prep_test.txt`): four lines `control: OK: the 20 symmetric Killing points ...
(vdim 80 / weight 4)`, four lines `control: OK: the 5 symmetric Killing points ... (vdim 20 / weight 4)`,
`jobS_prep: controls OK: 8 of 8`.

### Stage 2: the decisive runs (6 jobs, after stage 1 exits 0; PREP = stage 1's job ID)

For each TAG in `s7_p65537_K12_xbz_g4 s7_p65521_K12_xbz_g4 s13_p65537_K12_xbz_g4 s13_p65521_K12_xbz_g4` (primary) and
`s7_p65537_K12_g4 s7_p65521_K12_g4` (cross-check in the referee's chart):

```bash
sbatch -p mit_preemptable -c 32 --mem=256G -t 2-00:00:00 -J M128_TAG --dependency=afterok:PREP -o ../out/M128/JOBS/ans/TAG_rab.slurm.out swarm/M84/cluster/msolve_ckpt.sbatch ../out/M128/JOBS/in/TAG_rab.ms ../out/M128/JOBS/ans TAG_rab 10800 -g 1 -l 44
```

- `-l 44`: the expected answer is `[1]` at primes in (2^15, 2^16). `-g 1`: only `[1]` is read from these runs.
- Checkpointing driver because a run may exceed 12 h (images every 3 h). The images are as large as msolve's memory:
  six runs with two images each could approach the 1 TB scratch quota if the runs grow past about 80 GB, so I suggest
  `CKPT_ONE=1`. Delete `ans/TAG_rab.ckpt/` after each run.
- Resources: 32 cores, 256 GB, 48 h, `mit_preemptable`, one node each (the referee's estimate: 64-256 GB, at most a
  day; the workstation runs do not narrow it: both charts were still in F4 at 5 GB).
- Both primes at once (the answer gates a statement). If the share is tight: the four chart-(2) runs first.
- Optional, same command: chart (1) at the two seed-13 TAGs (`s13_p65537_K12_g4 s13_p65521_K12_g4`), only if chart (2)
  does not finish.

Guard weight: g = 4 by the rule (expected above 32 GB). The calibrator's line check does not apply (the inputs have no
symbolic parameter, so there is no line). Instead, `s7_p65537_K12_xbz_rab` at g = 1, 4, 16 on the workstation (7
threads, `-l 44`, 5 GB cap; `swarm/M128/ws/cal/`): g = 1 passed 5 GB after 5.5 s of F4 (degree 21), twice; g = 4 after
374 s; g = 16 was at 3.8 GB after 150 s with as many new basis elements (11,800) as g = 4 had after 374 s. So g = 1 is
out; g = 16 may beat g = 4 by a factor up to about 2.5, but new-element counts of different weightings are not
comparable, so I keep g = 4. If you want a hedge: one extra job at g = 16 (`gen_jobS.py --seed 7 --p 65537 --chart xbz
--gw 16 --kinds rab`, input sha256 in `swarm/M128/result.md`), same command.

### Stage 3 (optional): the exact run of V_sigma at one configuration

Only if a `rab` answer is not `[1]` (then at that TAG), or if you want the multiplicity structure (M126 T4 and
Theorem 7 suggest each Killing point is a double point of V_sigma; then vdim(main) = 2 vdim(kill)):

```bash
sbatch -p mit_preemptable -c 32 --mem=380G -t 2-00:00:00 -J M128_main --dependency=afterok:PREP -o ../out/M128/JOBS/ans/TAG_main.slurm.out swarm/M84/cluster/msolve_ckpt.sbatch ../out/M128/JOBS/in/TAG_main.ms ../out/M128/JOBS/ans TAG_main 10800 -g 2 -l 2 -m 2000
```

Exact Groebner run; weighted guard, so its leading ideal and vdim are the weighted ideal's (vdim = 4 x the number of
points with multiplicity; the read-out divides).

### Reading

```bash
python swarm/M128/readout.py ../out/M128/JOBS/ans s7_p65537_K12_xbz_g4 s7_p65521_K12_xbz_g4 s13_p65537_K12_xbz_g4 s13_p65521_K12_xbz_g4 s7_p65537_K12_g4 s7_p65521_K12_g4
```

Per TAG it prints the control, the `rab` answer, the `main` cross-check if present, a verdict, and an overall verdict
(exit 0: a verdict; 1: a control failed or the answers contradict each other; 3: an answer is missing, or msolve gave
none). Leave out a TAG whose run was not submitted. Please send its output, and per run the time, peak memory and F4
profile (`python -m qslib.msolve profile ../out/M128/JOBS/ans/TAG_rab.log | tail -3`).

| answer | meaning |
|---|---|
| all controls OK, `rab` = `[1]` at the four chart-(2) TAGs (and at the chart-(1) TAGs that ran) | **ALL KILLING.** At each of the two constant points, mod both primes, every point of V_sigma is a symmetric Killing point. So at these symmetric constants (R4) has no non-Killing stellarator-symmetric solution through level 4 with K, Q != 0 at a symmetry point and W != 0, complex ones included, and (N_sigma) holds at these constants for such axes (Killing germs: helices, excluded by M126 Corollary 3.1). CLAIM (mod p, two primes; the random combination T misses a non-Killing component with probability at most (number of components)/p per prime). At two random points this is evidence that the exceptional symmetric constants lie in a proper algebraic subset (heuristic), not a statement for all symmetric constants. |
| `rab` not `[1]` at both primes of a point | **NON-KILLING CANDIDATE** (under `-l 44` not sound). Run stage 3 at that TAG: if the exact basis has points or a component off the Killing set, extract them (solve mode, `-P 1`; chart (1), unweighted guard for solve mode) and test them against N_14, N_16, ... (`gen_jobS.py --K 20`). If they survive: a non-Killing symmetric germ through level 4, so (R4) has a symmetric non-Killing solution and (N_sigma) needs level 5 or closedness. If not: spurious points of the truncation K = 12. |
| the two charts or the two primes disagree | an msolve or prime accident, an unlucky T, or an error in the reduction: rerun that TAG with `-l 2`, tell me. |
| a control not OK (stage 1 exit 1) | the construction is wrong: no conclusion, do not submit stage 2, tell me. |
| killed for memory or time | no answer, not a result: send the peak memory, the last F4 degree and the log tail. To continue, resubmit the same command (the driver restores the newest image). |

**Scope** (any outcome): symmetric germs with K != 0 and Q != 0 at a symmetry point and W != 0 (Proposition 7.1's
chart). A symmetric closed axis has two symmetry points; **the case Q = 0 at both symmetry points stays outside**, as
do W = 0, the exceptional symmetric constants and non-symmetric germs (the general (R4)). The truncation K = 12 (six
even conditions) can only add points to V_sigma, never remove one, so `[1]` at K = 12 is the full statement; a
non-`[1]` may come from the truncation.

### Workstation measurements (2 Dec; files in `swarm/M128/ws/`)

- Positive control at all eight TAGs: kill and ctl equal (vdim 80 = 20 x 4 in chart (1), 20 = 5 x 4 in chart (2)),
  0.1 s each; stage 1 end to end in 50 s (`prep_test.txt`).
- Read-out known-answer tests: `ctlrab` -> ALL KILLING, `kill3rab` (dimension 1) -> NON-KILLING CANDIDATE, an empty
  answer -> exit 3, a wrong control -> exit 1; with `-g 2 -l 2` and `-g 1 -l 44`.
- `s7_p65537_K12_g4_rab.ms`, `-g 1 -l 44`, 7 threads: stopped at the 600 s timeout, peak 5.1 GB, F4 max degree 32
  (largest matrix 93,683 x 185,430), then at degrees 23-30 with mostly zero reductions.
- `s7_p65537_K12_xbz_g4_rab.ms`, same options: killed at 5 GB after 374 s of F4, max degree 29 (84,450 x 137,869),
  then at degrees 18-27 with mostly zero reductions.
- `s7_p65537_K12_g4_main.ms`, `-g 2 -l 2 -m 2000`: past parsing, F4 degree 35 after 90 s at 1.6 GB (stopped).
