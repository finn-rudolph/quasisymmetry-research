# X330 cluster checks

## jets

Measure the lower jets of 23H in the same setup as X328/jets. On
the X330 branch use
`git archive 5f15a65e5211dc6430936917f55671ed630a6fcf lean-pressure`
as `../in/ORCH-X330-5f15a65e5211dc6430936917f55671ed630a6fcf.tar`.
Stage the driver from current X330 (donor log fix as in 649ca1a). Run from the repository root

```bash
bash swarm/X330/cluster/build.sh 5f15a65e5211dc6430936917f55671ed630a6fcf
```

One node, 2 cores, 192 GiB, 3 h, preemptible. A retry reuses its own
private project. The job copies the build of 33884030, runs cached Lake,
profiles the data module separately and audits the three checks and
general implication. The workstation rehearsal
`bash swarm/X330/cluster/build.sh --small` passed on the first column.

Expect `X330 <rev> passed` with the standard three axioms. Please return
the Slurm log and `X330-*.log` under `../out/X330/jets/run-<rev>/`,
and keep this project to supply the cache for the proof stage.

## proof

After X330/jets succeeds (Slurm `afterok:33926466`), use
`git archive 3fb3df743aaa34aeab40c74276cbb524cd4dc738 lean-pressure`
on branch X330 as `../in/ORCH-X330-3fb3df743aaa34aeab40c74276cbb524cd4dc738.tar`.
Stage the driver from that same revision. From the repository root run

```bash
bash swarm/X330/cluster/build.sh 3fb3df743aaa34aeab40c74276cbb524cd4dc738 proof
```

One node, 2 cores, 16 GiB, 30 min, preemptible. A private copy of
the jets cache supplies the lower-jet module. The new stage builds
the remaining modules with Lake, profiles the pivot checks, and
audits the arithmetic, general implications and 23H from 19π.

Expect `X330 <rev> passed`. Only the three standard axioms are
expected on `QS.HalfSpeedTest_of`. A separate report on
`QS.HalfSpeedTest.proof` shows the inherited `sorryAx` from
`QS.ConicFifthSlots.proof`. Please return the Slurm log and
`X330-*.log` under `../out/X330/proof/run-<rev>/`.

## Local conditional check

From the repository root run `bash swarm/X330/cluster/conditional.sh`.
This places the generated tables and application in a scratch module,
checks Q₂ and every pivot identity in the kernel, and takes the exact
degree-three and degree-four checks as hypotheses. It prints the
signature and axioms. The [transcript](conditional.txt) records this
test on the sources of 3fb3df7. A successful local test still leaves
both large reductions to the jets job and a build with normal module
boundaries to the proof job.

## shared

Compare the direct profile in X330/jets to the same six column checks
using X333's checked fourth shape for the last three. The original job
has run over 40 minutes including two checks, dependencies and setup.
The benchmark uses the original jets imports and coefficients. It
includes the literal displacement table in the profile. Its relation to
the recurrence was checked by X333/shape (33932251, 707 s for half).

Run after X330/jets, 2 cores, 192 GiB, 90 minutes, preemptible.
Stage only `shared.sh`. Keep X330/jets and the staged X333 archive
`../in/ORCH-X333-de4a00aaaa6611915270560f4f8eeb2d5f844288.tar` available.
From the repository root run

```bash
bash swarm/X330/cluster/shared.sh 5f15a65e5211dc6430936917f55671ed630a6fcf
```

Read-only use of both inputs. Output in `../out/X330/shared/`.
Expect `X330 shared <rev> passed`, the times, peak and the three axiom
lines. `bash swarm/X330/cluster/shared.sh --small` locally checks
the literal table and the Q₂ column only. The comparison leaves the
original proof unchanged. A future switch to the new table would
require supplying `repT_eqv (env h).guards (four_ok h) HalfShape.check`
to a version of `p5Rows` accepting any certified fourth shape.
