# X336 cluster check

## witness

Build the new 29′ witness first in the targets list, together with the
affected 27 and 28 witnesses and the old proof interfaces that use the
extracted code. The local cache lacks ClockQuadraticExampleChecks,
ClockLinearExampleChecks and the full-speed inputs. The workstation run
`bash swarm/X336/cluster/build.sh --small` checks the lighter modules,
prints their axioms and checks the new proof with four results as arguments.

Stage `git archive <rev> lean-pressure` as
`~/orcd/pool/orch/in/ORCH-X336-<rev>.tar` and this revision's `build.sh` as
`~/orcd/pool/orch/in/ORCH-X336-build-<rev>.sh`. Use the 40-digit commit from
the REQ row for `<rev>`. From the cluster checkout root run

```sh
bash ~/orcd/pool/orch/in/ORCH-X336-build-<rev>.sh <rev>
```

One node, 4 cores, 128 GiB, 90 minutes on mit_preemptable. Three Lean
workers allow the two clock reductions and the old full-speed lower
checks to overlap (M273 records of about 16, 41 and 22 GB). Use pool
throughout. The driver copies the build of ORCH/int-end/project privately,
checks the toolchain files and lets Lake verify freshness. A restart can
reuse the private build.

Return the job log with the build and axiom lines, including any errors.
The full logs in `~/orcd/pool/orch/out/X336/witness/run-<rev>-<job>-<restart>/`
are X336-build.log and X336-axioms.log. Expect `X336 <rev> passed` and
only propext, Classical.choice and Quot.sound at the six roots. On a
failure keep the private project for diagnosis or a cached rerun.
