# X254 cached pressure builds

Use a private pressure checkout per job with the pinned source revision from NOTES.
Include `lean-pressure/`, `lean/check.py`, `lean/check.sh`, `swarm/X254/`.
The usual integrated pressure cache suffices. Run the commands inside `lean-pressure/`.

## Direct trials

Use 6e5a610 for these trials, including the cubic tests below. The full
and half checks submitted on 96d32c2 generate the same Lean inputs.
Inspect the printed axioms and Lean exit separately on that revision
because the old log filter can miss Lean's private module prefix.
Subsequent consolidation removed the special zero branch, so those
trial scripts intentionally use their original pins.

The trial producer extracts only the final jet from the release data and
reconstructs the shape from the defining tables in Lean. In the zero branch
it uses `shapeO`. For bounded torsion it retains degree three for the Xl
input of the final Jacobian and uses the enlarged jet rules, including the
seventh and eighth derivatives. For conics it uses `pivot` at each degree
with denominator containing the speed multiplier. Half C52 uses the
shape before the free displacement. All compare the terminal coefficient,
so the multiplier is the old curl multiplier times the degree plus one.
No reduced guards. Each trial prints the input and trial hashes, Lean
result, axioms, wall and CPU time and peak process RSS.

* Four, zero and bounded, 2 cores, 320 GiB, 4h. `bash ../swarm/X254/trial.sh zero four bound`
* Full quintic Q5, 2 cores, 320 GiB, 4h. `bash ../swarm/X254/trial.sh full`
* Half quintic C52, 2 cores, 320 GiB, 4h. `bash ../swarm/X254/trial.sh half`

The three jobs can run independently. Keep the individual logs even if a later
trial stops. No production builds above these inputs for the trials.

## Cubic

The direct constant-curvature checks use the same terminal for C32 and
the bounded Q3 on jetIns, and the zero branch Q3 on zeroIns. Run on a
private cached copy, 2 cores, 128 GiB, 2h, inside `lean-pressure/`.

```sh
(cd .. && python3 swarm/X254/gen/cubic.py)
export LEAN_NUM_THREADS=2
/usr/bin/time -v lake lean scratch/Cubic.lean
```

Look for exit zero and printed axioms for `QS.Quartic.Trial.{jc32,bq3,zq3}_direct`.
The 5 GB local run reached the memory cap on the same input.

## Production

Use the production revision in NOTES, with both X225 endpoint applications
and all 30 data modules. Allow 4 cores, 384 GiB and 12 h for the cached
production check. From `lean-pressure/` run `bash ../swarm/X254/cluster.sh`.

1. Build the two long independent targets, the full fifth-degree reduction
   and the whole half-speed chain through both endpoint applications.
2. Build the full-speed application and the bounded constant-curvature checks.
3. Build 23 and its four interface tests, print the axioms including those of
   the new reductions, then compare the exact lists of reachable open
   declarations against the pre-change baseline.

Keep the private build tree available for a targeted retry if needed. No
historical scripts, generated files from older pins, or package checks are
used in this run.
