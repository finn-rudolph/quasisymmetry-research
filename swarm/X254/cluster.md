# X254 cached pressure builds

Use a private pressure checkout per job with the pinned source revision from NOTES.
Include `lean-pressure/`, `lean/check.py`, `lean/check.sh`, `swarm/X254/`.
The usual integrated pressure cache suffices. Run the commands inside `lean-pressure/`.

## Direct trials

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

## Production

Await a separate pin after the trial decisions. From the same directory run
`bash ../swarm/X254/cluster.sh`. This builds 23 and four tests, prints the axioms,
and compares the reachable open declarations against the pre-change baseline.
