Last updated 2026-12-02 09:50 by the referee of the M128 cluster result (Claude Opus 5.5)

# M128 Job S: check of the cluster result (jobs 31335058, 31335059, 31335060)

This is the cluster-result check of `rules/REFEREE.md`. It goes with `swarm/M128/REVIEW.md`, the review of the lane.

I checked:
- the `M128/JOBS` rows of `rounds/R14/JOBS.md` (REQ, SUB, the OUT rows of 09:19 and 09:30, the NOTE);
- the logs `rounds/R14/cluster_out/M128_JOBS/` (`JOBS_31335058.txt`, `ans_31335059.txt`, `ans_31335060.txt`);
- the request `swarm/M128/cluster/README.md` (JOBS), `gen_jobS.py`, `readout.py`, `cluster/jobS_prep.sh` and
  `cluster/SHA256SUMS.txt`;
- the drivers `swarm/M84/cluster/msolve_ckpt.sbatch` and `swarm/ORCH/cluster/shell_job.sbatch`;
- `qslib/msolve_passes.jsonl` and the admission suite's manifest;
- msolve's source (`~/opt/msolve-master-src-ws`, `src/neogb/io.c`);
- the facts da2ce361 and 7f470209 (`swarm/sw facts show`).

Scope as decided by the user: one constant point (seed 7), both primes, the quotient chart (X, B, Z, rho). Seed 13 and
the chart-(1) runs were not submitted. That is a decision, not a gap in this check.

## Verdict

**The result stands as read: `rab` = `[1]` at seed 7 in the quotient chart, mod 65537 and mod 65521. ALL KILLING,
CLAIM.** All four checks pass (hash, code, reading, meaning). I found nothing that changes the OUT rows' reading. Three
wording issues are listed under "Errors and overstatements", and one point on the prime 65537 under "Reading".

My checks:
- **Command:** `bash swarm/M128/review/jobs/check_jobS.sh WORKDIR 16-19` (repository root, cores 16-19, at most 2 GB).
- **Time:** 23 s.
- **Output:** `swarm/M128/review/jobs/check_jobS.txt`.
- **Exit status:** 0 only if every comparison holds.

## The four checks

**1. The input solved is the one the generator writes.**
- The stage-2 driver logs the sha256 of the input it launched:
  - `b1f34bb5...327b` for `s7_p65537_K12_xbz_g4_rab.ms`;
  - `662d357a...aa61` for `s7_p65521_K12_xbz_g4_rab.ms`.
- Both equal `cluster/SHA256SUMS.txt`. They also equal my regeneration from `git archive 41d2b5a`: python-flint 0.9.0
  on the workstation and on the cluster (stage-1 log, line 13). The main, ctl and kill files of seed 7 match too.
- Stage 1 checked all 32 inputs with `sha256sum -c` (log lines 242-273: 32 of 32 OK) before stage 2 started.
- The local `swarm/M128/cluster/in/` matches `SHA256SUMS.txt` 32 of 32. These are the files that the lane referee's
  exact checks read (`review/chart_check.txt`: pull-back identities, guard rows, and rab = main + guard +
  (sum c_i KC_i) zt^4 - 1; `review/series_fix_check.txt`: N_2..N_12 against Taylor series). So the bytes that msolve
  solved are bytes whose meaning was refereed.
- The driver printed the first two input lines: `X,B,Z,rho,zg0,zt` and `65537` / `65521`. Lint OK at generation
  (cluster and workstation).

**2. The code that ran is the submitted code.**
- **Stage 1.** Both `shell_job.sbatch` and `jobS_prep.sh` log `checkout 41d2b5a0` / `commit 41d2b5a0`, the SUB row's
  pinned commit.
- **Stage 2 driver.**
  - Stage 2 ran `msolve_ckpt.sbatch` from the pinned worktree (sacct WorkDir `mhd_m128_jobs`). This driver logs no
    commit.
  - The driver has not changed since 861a181, which is before 41d2b5a. Its log matches the file line by line: the
    `Terminated ... ckpt_one.sh` notice is reported at script line 143, just after the kill on line 141.
  - The worktree has since been deleted (NOTE row), so the commit can no longer be read on the cluster.
- **What decides the answer is pinned in the log:**
  - the input sha256 (item 1);
  - the binary sha256: `128034541113...` (`msolve-master-spr`, Intel 8562Y+, job 31335059) and `079957cf7dd9...`
    (`msolve-master-znver4`, AMD 9474F, job 31335060). Both are PASS records of master commit 0ae16f24 in
    `qslib/msolve_passes.jsonl`;
  - the options `-t 32 -v 2 -g 1 -l 44`, as requested.
- **Run history.**
  - Segment 0, fresh start, no restore; sacct Restarts 0. `CKPT_ONE=1` was set.
  - No image was written: the 3 h interval exceeds the run.
  - Stage 2 started at 09:20:21, after stage 1 ended with exit 0 at 09:18:17 (`afterok`).

**3. The answer is read correctly.**
- **What was printed.** The driver prints the answer's non-comment content only when msolve exits 0 and the answer
  file is non-empty (`msolve_ckpt.sbatch` lines 145-147). Both logs end with `[1]:`. That is the whole answer, and it is
  msolve's form of the unit ideal (as in the lane's known-answer file `ws/xbz/s7_p65537_K12_xbz_g4_ctlrab.answer`).
  sacct: COMPLETED 0:0.
- **Mode.** `-g 1 -l 44`: a `[1]` is sound. Every row F4 keeps is an ideal element under correct arithmetic (accepted in
  `swarm/X54/REVIEW.md`, verdict 3). The guard `X*B*Z*zg0^4 - 1` and the target `T*zt^4 - 1` carry Kummer weights, and
  `[1]` is unchanged by them (fact 7ec0b7a5).
- **The prime 65537 = 2^16 + 1.** It lies outside the interval (2^15, 2^16) that `rules/CLUSTER.md` line 50 and the
  request (README line 64) name for `-l 44`.
  - msolve stores coefficients in 16 bits only below 2^16 (`src/neogb/io.c`, `set_ff_bits`). At 65537 it runs its
    32-bit path.
  - This does not touch the soundness of `[1]`: the interval is the most-tested 16-bit path, not a mathematical
    restriction (X54 REVIEW, verdict 3).
  - The 32-bit path with `-l 44` is in the admission suite: two cases at 2147483629 with profile `g2-l44`, small inputs
    only. The exact controls at 65537 (item below) exercised the 32-bit path on these very equations.
  - So the two primes ran on two arithmetic paths, two CPU types and two builds. That is more independent than two
    runs on one path. The peaks (12.9 GB at 65537, 11.8 GB at 65521) fit 4-byte against 2-byte coefficients.
- **Controls.**
  - Stage-1 log: both seed-7 quotient-chart TAGs are OK (kill = ctl, zero-dimensional, vdim 20 = 5 orbits x weight 4).
  - My rerun: exact kill and ctl (`-g 2 -l 2`) at both primes with the workstation's admitted build. Each gives
    11 elements and vdim 20, and the bases equal the heads printed by the cluster's v3 build (590 characters each,
    whitespace ignored).
- **Read-out.**
  - The OUT rows quote the output of `readout.py` as run on the cluster. That output is not among the copied logs.
  - I reproduced it: `readout.py` on my controls plus the two rab answers rebuilt from the logs (msolve's `-g 1`
    header plus the logged `[1]:`) prints ALL KILLING at both TAGs and exits 0.
  - The same script fails closed: by mistake I first wrote the files without the `[1]:` line, and it gave NO ANSWER
    and exit 3.

**4. What it means.** See the next section.

## What the result says, and its scope

**Statement (CLAIM).**
- *Constants (c7):* h_F = -320874, h_FF = 987817, omega_F = -683647, l_FF = -171996, l_GG = 365108, with
  omega_G = l_FG = 0.
- *Claim:* over C, every point of Fix with k gam bet != 0 at which X^(2m) Xi_4 = 0 for m = 1, ..., 6 satisfies
  KC1 = ... = KC4 = 0.
- *Equivalent form:* by `REVIEW.md` verdict 3, these are exactly the symmetric Killing points. So the state at a
  symmetry point of a stellarator-symmetric solution of levels <= 4 is a Killing point, and the solution is Killing,
  provided that:
  - the solution has the constants c7;
  - W != 0 and Q != 0 at that symmetry point (K != 0 follows from W = 4 k gam).
- *The set:* with the positive control, V_sigma(12) at c7 equals the 20 symmetric Killing points (with multiplicity),
  which form 5 orbits of the sign group. It is zero-dimensional, in line with the hyperplane probe of `REVIEW.md`
  verdict 6. The multiplicity structure is not known, because stage 3 was not run.
- *Truncation:* this is the full statement for all even orders. The truncation K = 12 can only add points.

**False-answer probability.**
- The random target gives at most n/10^6 + (n/p)^2, where n is the number of Galois orbits of non-Killing points
  (`REVIEW.md` verdict 3; the same integers c are used at both primes).
- Add the usual mod-p caveat: a non-Killing point in characteristic 0 that reduction loses at both primes (to the guard
  locus or to infinity).

**What it excludes.** With probability at least 1 - deg/10^6 over the choice of c7 (deg unknown), no non-Killing
component of {X^(2m) Xi_4 = 0} over Fix ∩ {k gam bet != 0} dominates the five symmetric constants. This is the
detector reading of the OUT rows, the R14 panel and `REVIEW.md`.

**What it does not touch.**
- non-Killing solutions over a proper subset E_sigma of the constants (by the dimension count, any genuine one lies
  there);
- Q = 0 at both symmetry points;
- W = 0;
- non-symmetric germs.

**What it means for (N_sigma).** The result is not evidence for (N_sigma). (N_sigma) [7f470209] is already at CLAIM
through Theorem 1's route (`swarm/ORCH/review_R14_composed_claim.md`), and a Killing-only outcome adds nothing to it
(`rounds/R14/strategy/opus.md` P4).

**The informative outcome did not occur.** That outcome was a non-Killing candidate. So the level-4 jet route is not
refuted at generic symmetric constants.

**For the lane's results.**
- M128's request worked as designed: stage-1 gate, decisive answer in minutes, no restart.
- `REVIEW.md` verdicts 1-6 are unchanged. The `[1]` is consistent with verdict 6 (zero-dimensional): a non-Killing
  curve would have prevented `[1]`.

## Errors and overstatements

1. **The `-l 44` prime interval.** `cluster/README.md` line 64 says "`-l 44`: the expected answer is `[1]` at primes in
   (2^15, 2^16)", but one of the two primes is 65537. Correct statement: a `[1]` under `-l 44` is sound at any prime
   above 2^15. 65521 runs msolve's 16-bit path, and 65537 its 32-bit path.
2. **The read-out's "(N_sigma)" wording.** Three places say that ALL KILLING gives (N_sigma) at these constants:
   - `readout.py` line 139: "(N_sigma) at these symmetric constants, CLAIM";
   - `cluster/README.md` line 107 and `result.md` line 77: "(N_sigma) holds at these constants for such axes".

   As a consequence this is literally true: a field with exactly these constants, and W != 0 and Q != 0 at a symmetry
   point, would be Killing, hence a helix. But its scope is one random point of constant space, which no known field
   has. It must not enter the graph as evidence for (N_sigma) (R14 panel; `REVIEW.md`, Important). The text below puts
   it under (R4).
3. **The OUT rows for 31335059 and 31335060.**
   - "shell_job rc=0": these jobs ran `msolve_ckpt.sbatch`, and the `rc=0` is msolve's exit status.
   - "readout.py (run on the cluster ...)": its output is not in git, because `cluster_out` holds sacct and the Slurm
     log only. It is reproduced here.
   - The F4 profile that the README asks for (Reading) was not sent.

   None of this affects the result.
4. **Resources** (not an error of the result). The request asked for 256 GB and 48 h per run; the X64 referee's estimate
   was 64-256 GB and at most a day. The runs took 3.7 and 5.5 min and 11.8 and 12.9 GB on 32 cores. The workstation's
   5 GB kills came at under half the final peak.

## Relation to the graph

- (R4) [da2ce361, open]: new evidence, CLAIM. No fact is contradicted. Proposed text (it replaces the draft
  "after Job S" in `REVIEW.md`, now for one point):

  > **(R4_sigma) at one random symmetric constant point (Job S; M128, seed 7).** At the symmetric constants
  > h_F = -320874, h_FF = 987817, omega_F = -683647, l_FF = -171996, l_GG = 365108 (omega_G = l_FG = 0), every point
  > of Fix ∩ {k gam bet != 0} with X^(2m) Xi_4 = 0 (m = 1..6) is a symmetric Killing point (20 with multiplicity,
  > 5 orbits of the sign group), over C. Hence at these constants every stellarator-symmetric solution of levels <= 4
  > with W != 0 and Q != 0 at a symmetry point is Killing. CLAIM: msolve `-g 1 -l 44` gives the unit ideal for the
  > Rabinowitsch system in the quotient chart (X, B, Z, rho) mod 65537 and mod 65521 (jobs 31335059, 31335060;
  > admitted master builds; 32-bit and 16-bit arithmetic); positive controls OK at both primes; inputs regenerated
  > from `swarm/M128/gen_jobS.py` at 41d2b5a with matching sha256. Random target: false-answer probability at most
  > n/10^6 + (n/p)^2 (n = number of Galois orbits of non-Killing points). A detector result. With probability at least
  > 1 - deg/10^6 over the constant point, no non-Killing component dominates the symmetric constants. It says nothing
  > about non-Killing solutions over a proper subset of constants (where any genuine one must lie, by the dimension
  > count), about Q = 0 at both symmetry points, about W = 0, or about non-symmetric germs. Not evidence for (N_sigma).
  > Evidence: `rounds/R14/JOBS.md` (OUT rows 12-02 09:19 and 09:30), `rounds/R14/cluster_out/M128_JOBS/`,
  > `swarm/M128/REVIEW_JOBS.md`, `swarm/M128/review/jobs/check_jobS.txt`.

- (N_sigma) [7f470209, partial]: no change. If anything, a one-line pointer: "Job S at one random symmetric constant
  point found only Killing points (a detector; see da2ce361)".
- The two `REVIEW.md` proposals that can enter independently of this result still stand: the tool-level note under
  (R4), ACCEPTED, and the zero-dimensionality note, CLAIM.

## Open questions

1. (Still open, from `REVIEW.md`.) The exceptional set E_sigma: for which symmetric constants does V_sigma have
   non-Killing points? This result shows at most that E_sigma is not dense.
2. Are the Killing points double points of V_sigma at c7, as M126 Theorem 7 suggests? That would mean
   vdim(main) = 2 vdim(kill) = 40, weighted, in the quotient chart. Stage 3 (the exact `main` run) would answer it. Its
   cost is no longer 380 GB-scale by the evidence above, but it was not measured.

## Tools and techniques

- **Cost.** A Job S-type Rabinowitsch run: 4 unknowns plus 2 auxiliary variables, six equations of degree up to 39 and
  up to 5,732 terms, `-g 1 -l 44`, 32 cores: about 5 min and 13 GB. Variants of this size need a 32-64 GB, 1-2 h
  request, not 256 GB for 48 h.
- **A ladder in constant space** (the general form of `REVIEW.md` Next step 2; only if anyone continues on
  (R4_sigma)).
  - *Set-up:* put the constants on a random d-plane (d extra variables) and truncate at K >= 2d + 10.
  - *Why that K:* a non-excess component then has expected dimension 4 + d - K/2 < 0. `[1]` then says that no
    non-Killing component has an image of codimension <= d in constant space.
  - *Rungs:* d = 0 is Job S (K = 12 is enough). d = 1 works at the same K = 12. d = 5 with K >= 20 would be the
    symmetric (R4) at all constants (W != 0, Q != 0 at a symmetry point), mod p.
  - *Feasibility:* not known beyond d = 0. Each rung adds a variable and the higher N_k.
  - *Priority:* low. Given the panel's advice and (N_sigma) already at CLAIM by another route, it would only be an
    independent second route.

## Important

- **The cluster result stands.** Hash, code and reading all check. ALL KILLING at seed 7 at both primes (CLAIM). It is a
  detector result: enter it under (R4) [da2ce361] with the text above, not as evidence for (N_sigma). No accepted fact
  is shown wrong.
- **The prime 65537** lies outside the `-l 44` interval named in `rules/CLUSTER.md`. That is harmless here (sound
  `[1]`, a tested 32-bit path, two paths in all). The rule's wording could say "a prime above 2^15 (65521 and 65519
  stay on the 16-bit path the suite tests most)". Only the user edits `rules/`.

## Next steps

1. Graph merge: the proposed text under (R4); at most a pointer under (N_sigma).
2. Optional, no new runs: a `NOTE` row copying the cluster's read-out output and the F4 profile tails of
   `out/M128/JOBS/ans/s7_p655{37,21}_K12_xbz_g4_rab.log` into `cluster_out`, as a cost record. The result does not
   need it.
3. No further Job S points (the user's decision; R14 panel). For the record, the cost that decision weighed (256 GB, up
   to 48 h per run) turned out to be about 5 min and 13 GB per run.
4. My files (`review/jobs/check_jobS.sh`, `check_jobS.txt`, this file) are not committed. The orchestrator or the graph
   merge commits them.
