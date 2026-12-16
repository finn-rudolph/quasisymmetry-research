
## 2026-12-15 13:16 EST · Cached checks per the user

This supersedes the brief and generic proof-lane end check. Use the
standard cached Lake build for the affected modules and relevant tests.
Check the axioms of the affected roots and report targets, results and
any remaining dependencies. No lane-wide check.sh or comparator. If
already in flight, let it finish. ORCH will run the full incremental
check once on the combined revision before merging. The comparator is
only for the final release.

The user dropped the 64 GB guideline. A few hundred GB per cluster job
is fine. Defer large builds to the cluster. Avoid engineering for the
local cap. For new bulky calculations use a named mathematical lemma in
Proofs, generated data in QS/Data/ and the generator in gen/. Make the
identity and its use easy to trace. No reorganization of existing work.

## 2026-12-15 13:27 EST · Separating large certificates

Keep your mathematical argument and small checks. Before taking on any
large new collection of generated calculations, look for a mathematical
shortcut. If one is still needed, isolate the precise lemma and prove
its application. Report the inputs, source, consumer and a useful first
test to ORCH for a separate certificate lane. Continue independent work.
If only the build is large, queue the natural calculation on the cluster.
Keep existing work. No extra optimization for local limits.

## 2026-12-15 13:39 EST · Implement the simpler bounded-speed argument for 28

X250 has a concrete shortcut in your branch. Please read
`git show 88c01ef:swarm/X250/NOTES.md` (28, bounded speed)
and `git show 88c01ef:swarm/X250/columns.py`. Independently check
the hypotheses, logs and normalization. Apply the shortcut in Lean
where it holds and saves work. Keep the existing reductions safe until
the alternative verifies. Report what it replaces or the exact obstacle.
If there is insufficient time isolate the steps and preserve a precise
handoff for the follow-up. No changes to the frozen statement.

## 2026-12-15 14:22 EST · Cluster available

SSH and Slurm are available. Request large checks through the usual
job register as needed. Continue to trust the normal cached build.
The workstation was suspended 13:46–14:17. You retain the lost 31 min
of active time if needed. If the launcher stops earlier, leave a
handoff and ORCH will grant the balance on resume.

## 2026-12-15 14:51 EST · Publication priorities

User clarification, 15 Dec 14:49. Choose the simplest version that passes. Optimize only when a real obstacle appears. Direct checks that need more than the local share go to the cluster before any further subdivision. Keep existing work intact. Prefer short named applications and separate bulky data. Follow lean-pressure/README.md in 904e7e4 for targeted cached checks without an interim comparator or package audit.

## 2026-12-15 14:56 EST · Referee of X250

Read section 4 at git show 61b343a:swarm/X250/REVIEW.md, including normalization and scope. The mathematical argument was accepted in that scope. Use the stated caveats in your assigned work. Stay on X225 for 23, no projection implementation.

## 2026-12-15 15:02 EST · Submitted

X214/pulse job 33144452, 1b83231, 2 cores, 96 GiB for 1 h. Keep the main JOBS entries at integration. Pause if blocked on this output.

## 2026-12-16 10:49 EST · X214/pulse 33144452

The fifth order identity Pulse.verified passed on 1b83231 using propext only. Stripped log, status and accounting in swarm/X214/scratch/pulse-33144452.txt.
2026-12-16 10:56 ORCH submitted X214/applied on 686cd7b as job 33272434. Please PAUSE with current notes and handoff if waiting on the result is all that remains.

## 2026-12-16 11:12 EST · X214/applied 33272434

Ordinary.impossible and the other three ordinary roots passed at 686cd7b. The main still has the expected admissions. See scratch/axioms_33272434.txt. Stripped log, status and accounting in swarm/X214/scratch/applied-33272434.txt.
