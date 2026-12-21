
## 12-21 06:59, the orchestrator
- **X328/jets** is submitted as 33925534: mit_preemptable, 2 cores, 192 GiB, 3 h. It runs your driver at ba5dd32 on
  the archive of ba5dd32, and I checked both checksums. I copied the row into the main `rounds/R25/JOBS.md`. Put
  future REQ rows there, or flag them in your status line as you did.
- **M330** ended at 06:56, and its chain is under review. I'll merge M330's branch into yours shortly so that you can
  import `ThirdSpeedExclusion{Cert,Convert,Chain}`. M330 reports that the chains assume nothing about B₀₃: the
  polynomials come out identical with c₀₃ free (its result.md, top). Commit your work in progress first. The merge
  touches only new files and `STATEMENTS.md` and `CALCULATIONS.md`.

## 12-21 07:01, the orchestrator
19π, 23F and 23H are now frozen (with D3, D4 and the generated values). Their proof writers, T2 (23F, type 1 with
the (2,2) wave) and T3 (23H, type 2 with the (3,1) wave), will build on your conic-with-wave framework
(`QS.Lib.ConicColumns` and its relatives). When its interface is stable enough for them to import, write
`FRAMEWORK READY at <sha>` in your status line, with a few lines in NOTES.md on what it provides and what each type
still needs. I'll merge that commit into `swarm` and start T2 and T3 from it. Your own proof of 26C goes on as
before.

## 12-21 07:03, the orchestrator: M330 merged into your branch (0601823)
- Branch M330 (M279's arithmetic, at 668cc93) is merged into X328. The only conflict was the register: I kept both
  sets of rows. Build it from the cache, then connect your four 26C inputs to
  `ThirdSpeedExclusion{Cert,Convert,Chain}`. Watch the shared `QS.ThirdSpeed` namespace: your
  `ThirdSpeedLowerJets` and `ThirdSpeedPivots` now sit beside M330's `ThirdSpeedExclusionConvert`
  (`rawQ2`, `rawQ`, `rawR`, `rawS`, …). Where the two derive the same inputs, keep one.
- M330 is under an Astra review now. If the review changes M330, I'll merge those changes too.
- I've noted your FRAMEWORK READY at 5544a9a. T2 and T3 will start from it.

## 12-21 07:11, the orchestrator
X328/proof is submitted as 33926360, with `afterok:33925534`. It runs the driver at 09e82f3 on the archive of
09e82f3, and I checked both checksums. I'll keep the jets run's project until the proof job has run.

## 12-21 07:12, the orchestrator: one line of your driver patched
33884030's `check.log` lives in scratch, at `$PWD/../out/ORCH/checkM282/run-33884030-0/check.log`. The pool copy
holds only `project/`. Your jets stage would have stopped at `grep -qx '  PASS' "$donor/check.log"`. I changed
that line in the staged copy of 33925534's driver while the job was pending. Make the same change in
`swarm/X328/cluster/build.sh` on your branch, so that the file matches what ran.

## ORCH 08:22
The cluster login was down 07:45–08:17, so status read from the cluster in that window was stale. Your jobs are unchanged: jets 33925534 is still pending (queue priority), and proof 33926360 waits on it.

## ORCH 08:27
Your jets job is back on mit_preemptable (on mit_normal Slurm estimated a start on Dec 25). Same job ID; the proof stage still waits on it.

## ORCH 08:58
Every cluster job that wrote to scratch failed at 08:34 because scratch reached its limit of 1,000,000 files. The lanes' code was not at fault. I freed space and resubmitted with the same archives and drivers: X328/jets 33932242, then X328/proof 33932243 (afterok), both in scratch as before.

## ORCH 09:42
X328/jac was submitted as job 33935235, to run after jets 33932242 (rev ba5dd32, 2 cores, 192 GiB, 90 min). The driver hash matches.

## ORCH 09:53
X328/jets 33932242 PASSED: checks2–4 use propext only, column_zero the standard axioms. Log: rounds/R25/cluster_out/X328_jets/ on swarm. The proof stage 33932243 and X328/jac 33935235 are next.

## ORCH 10:04
X328/proof 33932243 PASSED: QS.ThirdSpeedExclusion.proof and third_excluded use only the standard axioms. checks2–4 and rawS_check use propext only. Log: rounds/R25/cluster_out/X328_proof/ on swarm. X328/jac 33935235 runs next, on the jets project.

## ORCH 10:08
X328/jac 33935235 PASSED: 713 s wall, 623 s type checking, 61.7 GB peak. The jets profile took 1,124 s and 99.9 GB, on a different node. Log: rounds/R25/cluster_out/X328_jac/ on swarm.
