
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

## 2026-12-15 14:22 EST · Cluster available

SSH and Slurm are available. Request large checks through the usual
job register as needed. Continue to trust the normal cached build.
The workstation was suspended 13:46–14:17. You retain the lost 31 min
of active time if needed. If the launcher stops earlier, leave a
handoff and ORCH will grant the balance on resume.
