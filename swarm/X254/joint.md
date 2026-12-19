# Applying X254 and X264 together

Use [QuarticExampleLower.patch](QuarticExampleLower.patch) on a joint
revision containing the 23 production candidate `af7e725` and X264's
QuarticExampleLower. The patch changes that one proof module. It is absent
on the production lane and present at `9e8329a` on the integration branch.
Keep the verified versions available until their replacements pass.

In the joint checkout, from the repository root with this lane's patch
present, run the following before committing the joint revision.

```sh
set -eu
file=lean-pressure/QS/Proofs/QuarticExampleLower.lean
patch=swarm/X254/QuarticExampleLower.patch
printf '%s  %s\n' bce493f0c720bf587c93547e5d32c51f738844a64371be43dc1809e99ba49eec "$file" | sha256sum -c -
git apply --check "$patch"
git apply "$patch"
printf '%s  %s\n' fc2954968c44006b79c5cc2a4e5bbe6139e5bd8373102345bf4fa1fd237771ac "$file" | sha256sum -c -
git diff --check -- "$file"
```

Include that named path in the integration commit. On the cluster, use a
private cache with the checked 23 targets and the joint sources. Include
`swarm/X264/audit.lean`. From `lean-pressure/` run

```sh
set -euo pipefail
export LEAN_NUM_THREADS=2
mkdir -p scratch
cp ../swarm/X264/audit.lean scratch/X264.lean
/usr/bin/time -v lake build QS.Proofs.QuarticExampleLower
/usr/bin/time -v lake build QS.Proofs.QuarticRigidity_witness QS.Proofs.QuarticRigidity \
  QS.Tests.ParticularInterfaces QS.Tests.ClockInterfaces QS.Tests.IndependentClockInterfaces \
  QS.Tests.PressureP6Interfaces QS.Tests.PressureInterfaces QS.Tests.PressureInputControls \
  QS.Tests.PressureQuarticControls QS.Tests.PressureQuarticKeyControls QS.Tests.PressureRowModelControls
/usr/bin/time -v lake lean scratch/X264.lean | tee scratch/X264.log
grep -F "'QS.QuarticExample.Lower.lower' depends on axioms:" scratch/X264.log
grep -F "'QS.QuarticRigidity_witness.proof' depends on axioms:" scratch/X264.log
if grep -Fq sorryAx scratch/X264.log; then exit 1; fi
```

The existing X264 witness audit checks the projections to 22, 26 and 29.
Allow for recompilation of QuarticExampleRows downstream of FullLower.
It previously took about 3,852 seconds. For the new 23 proof's dependency
comparison against its own launch tree, use [cluster.sh](cluster.sh) at
`af7e725`. Independent changes in 22 on the integration tree can change
the list inherited by 23.

## What was checked in this lane

X264 needs the six row identities *before* P5 is established. The new
private `advance_given` uses X264's `input_ok` and `rep_pivot` up to
degree four, with regularity, particularity through three and the conic.
The new private row lemmas allow a common scale for the jet and transfer.
The public small-row lemmas specialize them to one. The fourth-degree
columns use five, as in the direct recurrence.

[example_use.py](example_use.py) checked that the patch applies to the
integration source, checked both hashes and compared `Given` and every
public theorem signature. A scratch build on the X254 tree with the
launch Raw cache supplied the three terminal comparisons and six basis
transfers as hypotheses. It passed and printed
`'QS.QuarticExample.Lower.lower' depends on axioms: [propext, Classical.choice, Quot.sound]`.
The exact joint build above is still required. To reproduce the local
application test, prepare the cache as in [result.md](result.md) and run

```sh
SW_MEM_GB=5 swarm/sw run X254 swarm/X254/ready.py
SW_MEM_GB=5 swarm/sw run X254 swarm/X254/example_use.py
SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X254 lake env lean \
  -DautoImplicit=false -DrelaxedAutoImplicit=false scratch/ExampleTest.lean
```
