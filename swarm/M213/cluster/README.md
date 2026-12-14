# M213 cluster requests

## stages

**What.** Four kernel replays of degree 4 for the input row `C₄₃` (`QS.PressureInput.c43_input`). Each proves, by
`decide +kernel`, exactly the statement of one named `sorry` lemma of `lean-pressure/QS/Lib/PressureQuarticChecks.lean`
(the replay's `example` has the type `type_of% @<lemma>`):

| replay file (in `lean-pressure/`) | lemma | statement |
|---|---|---|
| `cert/M213/StageA.lean` | `a4_check` | `eqvO aStage a4L = true` |
| `cert/M213/StageB.lean` | `b4_check` | `eqvO (bStage a4L) b4L = true` |
| `cert/M213/StagePu.lean` | `pu_check` | `eqvO (puStage a4L b4L) pu04L = true` |
| `cert/M213/StagePv.lean` | `pv_check` | `eqvO (pvStage a4L b4L) pv13L = true` |

With all four, `c43_input` has no `sorry` left (the links and the final comparison `c43_final` are proved and build
on the workstation).

**Revision.** Branch `M213`, the commit named in the `REQ` row of `JOBS.md` (`swarm/sw jobs M213`).

**Command.** In a checkout of that commit with the project's Mathlib cache, from `lean-pressure/`, first

    LEAN_NUM_THREADS=1 lake build QS.Lib.PressureQuarticChecks

(about 1 min beyond M205's modules: the five data modules and the links), then the four replays, independent, in
parallel if possible (one core each):

    for s in StageA StageB StagePu StagePv; do
      ( /usr/bin/time -v lake env lean cert/M213/$s.lean > M213_$s.log 2>&1; echo "exit $?" >> M213_$s.log ) &
    done; wait

**Resources.** One core and 96 GiB per replay (4 cores, 384 GiB on one node, or four jobs of 96 GiB), 4 h. On the
workstation `StageA` was killed at the 4 GB cap after 57 s of kernel evaluation (memory grows during the single
`decide`); the Python mirror counts about 150k monomial products for `a4` and for `b4`, about 30 times M205's
degree-3 stages (12-16 s each locally), so tens of GB and minutes to an hour are expected. `StagePu`, `StagePv`
(the entries modulo `u²`, `u³`) are smaller; their local measurements are in `swarm/M213/NOTES.md`.

**Answer.** For each replay: exit 0 and no `error:` line means the lemma holds (kernel-checked). An `error:` line
with `(kernel) deep recursion` means `maxRecDepth` is still too small (raise it in the file and rerun); a kill for
memory means more memory. Any other `error:` (a `decide` that evaluates to `false`) would mean the literal table
disagrees with the Lean recomputation; the mirror (`gen/pressure_quartic_tables.py --check`) says it agrees.

**Return.** The four logs `M213_Stage*.log` (the `time -v` block: elapsed time and maximum resident set size) under
`../out/M213/stages/`.
