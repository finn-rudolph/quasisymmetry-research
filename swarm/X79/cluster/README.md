## SHU1, SHU2. Two-Hessian-parameter invariant-shear obstruction

Use the cluster Python environment and msolve on PATH. Run each command separately from the repository root.

~~~sh
python swarm/X79/axis/cluster_shear.py universal 40009 --n 13 --threads 32 --memory 348 --timeout 43200
python swarm/X79/axis/cluster_shear.py universal 40031 --n 13 --threads 32 --memory 348 --timeout 43200
~~~

Request 32 cores, 380 GB and 13 hours for each job. Both leave all eight parameters free, including
ell = a/d and g = d². All normalized invariant strain modes extending the elliptic axis satisfy
the nine compatibility equations used here, as shown in axis/design.md and axis/inverse.md.
Each generated input is strict-linted by qslib.msolve and includes one weight-four Rabinowitsch
guard ell g V0 ≠ 0. The generator uses Laurent coefficients solely in ell; multiplying any row
by an ell unit preserves the guarded ideal. Each job prints the input SHA-256 and regenerates
into the lane's ignored scratch directory.

The primary run is msolve -g 1 -l 44 (expected [1]). A unit at both primes would give a CLAIM
of elimination over all guarded Hessian/profile data modulo both primes. It would concern
invariant strain germs extending to the axis and still require a characteristic-zero certificate.
A nonunit requires the identical command with --exact (msolve -g 1 -l 2). That follow-up can
resolve the algebraic dimension and whether higher-order compatibility should be imposed. In
the nonunit case the driver exits 3 with that instruction. A resource cutoff gives no result.

The fixed-Hessian calibration at a = 1 and d = 2 runs locally with all six lower data free;
its 40009 input digest and completed answer are in axis/higher_smoke.txt.

## TSC1, TSC2. Centred angular strain on every tilted Hessian

Run each command separately from the repository root in the cluster Python environment.

~~~sh
python swarm/X79/modes/tilted_shear.py --n 9 --prime 40009 --guard-weight 16 --solve --threads 32 --seconds 39600 --rss 180
python swarm/X79/modes/tilted_shear.py --n 9 --prime 40031 --guard-weight 16 --solve --threads 32 --seconds 39600 --rss 180
~~~

Request 32 cores, 190 GB and 12 hours for each job. The ten necessary equations at flux
degrees 6–9 retain all six initial parameters in this nonperiodic angular sector. The
mathematics, normalization and scope are in `modes/tilted_shear.md`. The inverse guard
is `ell V0 t g (ell-t)`, where `t=beta²`, `g=d²`, `ell=a/d`, and `beta=b/d` for
the normalized flux. All retained real data have `ell>t>0`, `g>0`, `V0!=0`.
Each generator strictly verifies the input via `qslib.msolve.write_input`, checks all
computed residuals against the original equations at a rational input and emits the
SHA-256. At 40009 the calibrated weight-16 input SHA-256 is
`aa3ff4b34347fcafb51e047194e591d06faeae30cd46a8faa19bea91b8dfc341`.

The `qslib.calibrate` line in the three Hessian parameters (`modes/tilted_cal_hessian.txt`)
finished at all weights: CPU 0.9, 0.7, 0.3 seconds for weights 1, 4, 16, largest matrices
10328x14453, 3729x5916, 2343x2448. This chooses 16. The full local weight-16 smoke
reached degree 16 and timed out after 15 seconds, peak 1.06 GB, without an answer.

The expected answer is `[1]`, `msolve -g 1 -l 44`. Two completed modular units give
a CLAIM for the guarded tilted, zero-axis-value, nonzero-angular-exponent sector;
characteristic zero would still need a certificate. A nonunit at `-l 44` is unread;
rerun that command with `--exact` for exact `-l 2` and analyze the surviving ideal or
higher flux degrees. A limit or missing output gives no mathematical answer.
