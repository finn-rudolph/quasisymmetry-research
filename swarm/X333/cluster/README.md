# Cached Lean checks for 19π

Use the lane's own checkout and an archive of the exact Lean tree.
From the repository root on the workstation, for each rev below, prepare
`git archive "$rev" lean-pressure` in `../in/ORCH-X333-$rev.tar` and stage
`swarm/X333/cluster/build.sh` from that revision. Run with the repository
root as the working directory. Return the job log and all *.log files under
`../out/X333/$stage/run-$rev/`. Keep the shape project until proof ends.

## shape

2 cores, 192 GiB, 3 h, preemptible. A private copy of the verified
33884030 build supplies the dependencies. Use this command.

~~~sh
bash swarm/X333/cluster/build.sh de4a00aaaa6611915270560f4f8eeb2d5f844288 shape
~~~

Both cumulative displacements should agree with Conic.four up to the
two unit pairs. A negative decision means to inspect conic_shapes.py
and the recurrence, including the zero coefficient at full speed.
The local test is conic_shapes.py --small and then lake lean
scratch/X333two.lean through the lane wrappers. It checks both speeds
through degree two.

## proof

2 cores, 96 GiB, 2 h 30 min, preemptible. Run after the successful
shape build, using its untouched project as the cache donor.

~~~sh
bash swarm/X333/cluster/build.sh 3c65b533c4714e5596af023eab28f9e9f6d94111 proof de4a00aaaa6611915270560f4f8eeb2d5f844288
~~~

Expected output includes the serial build timings and the axioms of
QS.ConicFifthSlots.proof, just propext, Classical.choice, Quot.sound.
The two FifthBridge modules check twelve parts each against the original
tables via Recode.partCheck. On a negative decision, inspect the failing
part's common denominator, digit map and quotient. All other steps of
Fifth.from_shapes passed locally. The method is described in the fifth
slots section of lean-pressure/CALCULATIONS.md.

A memory, timeout or infrastructure failure in either stage is inconclusive.
Keep the individual log files and private cache to identify the failing target
and retry from the same donor.

## Local application check

Run `bash swarm/X333/cluster/rehearse.sh` after the cached build of
QS.Proofs.FifthApply. It uses both actual displacement tables and
passes the two eqvT identities and 24 partCheck decisions as explicit
hypotheses. This test typechecks the interface. Only the two cluster
stages discharge those hypotheses.

## Optional thin donor if scratch is short of files

The local shape closure is just 40 QS modules and the entire 19π closure
118. Stage thin_cache.py with the archive to save roughly 75,000 scratch
files per run. In a **fresh** output project only, in place of the cp
line in build.sh, use this from the extracted lean-pressure directory.

~~~sh
if [[ $stage == shape ]]; then
    python3 "$thin" . "$cache" QS.Data.FifthShapeFull QS.Data.FifthShapeHalf
else
    python3 "$thin" . "$cache" QS.Proofs.ConicFifthSlots
fi
~~~

Set thin to the path to the staged Python file before changing directory.
Same archives, same targets, same private copy and standard cached Lake
checks. The script copies existing output files only for modules reachable
by imports and Lake builds missing dependencies. No changes to the donor.
On an interrupted build, keep the existing private cache, let Lake check
it and skip this copy. The local dry runs were as follows.

~~~sh
swarm/sw run X333 swarm/X333/cluster/thin_cache.py --dry lean-pressure lean-pressure QS.Data.FifthShapeFull QS.Data.FifthShapeHalf
swarm/sw run X333 swarm/X333/cluster/thin_cache.py --dry lean-pressure lean-pressure QS.Proofs.ConicFifthSlots
~~~
