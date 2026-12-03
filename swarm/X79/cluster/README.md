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

## JTR1, JTR2. Tilted zero-eigenvalue Jordan translation

Run these commands separately from the repository root in the cluster Python environment.

~~~sh
python swarm/X79/round/cluster_jordan.py 40009 --n 9 --threads 32 --memory 348 --timeout 43200
python swarm/X79/round/cluster_jordan.py 40031 --n 9 --threads 32 --memory 348 --timeout 43200
~~~

Request 32 cores, 380 GB and 13 hours per job. Through flux degree nine there are ten
necessary equations in six variables for this Jordan branch, described in
`round/tilted_jordan.md`. The normalized axis derivative is the pure axial
translation and the magnetic axis Hessian is tilted. The guard is
`ell V0 t g (ell-t)` with weight 16. Every elliptic real candidate with nonzero
pressure gradient obeys `ell>t>0, g>0, V0!=0`. The driver regenerates the input,
strictly lints it and computes its SHA-256. For 40009 and 40031 the input hashes are
`7e4ed6fcfbbdd137d7d7a590b904ba249a55781229772adddd0e8b712e3a460d` and
`48140cf0efee2018a5c54ee41fa638489ca421883086b5c6dbac869213cfae10`.

The three-Hessian-parameter line calibration at 40009 compared guard weights 1, 4, 16.
All lines gave unit ideals, taking respectively 0.8, 1.6, 0.6 CPU seconds and
0.07, 0.09, 0.05 GB. Peak matrix dimensions were 11894 by 15659, 10433 by
13774 and 5644 by 8439. Both jobs use weight 16. The full 40009 weight-16
two-thread workstation smoke reached 15 seconds and 1.03 GB without a basis.
See `round/jordan_cal.txt` and `round/jordan_smoke.txt`.

The expected answer is the unit ideal with msolve -g 1 -l 44. A unit at both primes
gives a two-prime CLAIM concerning every guarded datum in this branch. Extending
this elimination to characteristic zero requires a certificate. An apparent nonunit
has no evidentiary value until the command is rerun with `--exact` for -l 2.
A cutoff gives no result. Over characteristic zero the branch is already excluded
for all lower mode and profile data on a nonempty Zariski-open set of Hessians.

## ROR1, ROR2. Round rotational angular Jordan, remaining nonzero off-diagonal strain

Run each from the repository root on 24 cores, 128 GB, 8 hours.

```
python swarm/X79/inverse/rotation_parity.py --compact --solve --p 40009 --n 9 --weight 4 --threads 24 --memory 116 --seconds 25200
python swarm/X79/inverse/rotation_parity.py --compact --solve --p 40031 --n 9 --weight 4 --threads 24 --memory 116 --seconds 25200
```

The driver writes the input via qslib and calls msolve `-g 1 -l 44` for unit detection. SHA-256 is e216cde81c9a15c6f3272beda4dceb0ffc2b668470622cbf791168ee95746262 (40009), bdef5bd5772c8a745366d8ddefb0d3d11fef65662eb6af78f0b4e38401e489fa (40031). The ten equations in five parameters cover the entire h≠0 round rotational Jordan chart, including unknown Hessian strength, both free profiles and all admissible Cauchy data. The guard is μ a b(1−b)(−a−2μ(1−a)²). See `inverse/rotation_round.md` for equivalence, proof of the complementary h=0 branch over Q, and the exact proper (h,g) locus already known in this chart.

Calibration via `swarm/sw run X79 -m qslib.calibrate swarm/X79/scratch/round_compact_40009.in --par a,mu,b --guards 1,4,16 --threads 2 --mode g1 --linalg 44 --timeout 8 --cap 1.6` gave unit at all weights in under a tenth of a second, with no clear time winner; keep its selected weight 4. The full 2-thread 10-second smoke reached 0.49 GB at degree 17 and timed out without a basis (`inverse/compact_cal.txt`, `inverse/compact_smoke.txt`). A dual-prime unit is a CLAIM for this branch, requiring a rational certificate. A reported nonunit must be rerun with `--exact` for `-g 1 -l 2` before it is interpreted; retain any finite nonunit factors for exact and real lifting. A cutoff is no result.

## STOPSHU1 — withdraw the duplicate universal invariant-shear attempt

If SHU1 job 31506593 is still queued or running, cancel only that job (`scancel 31506593`, orchestrator side). If it has already finished, retain and report its outcome. SHU2 exhausted the 348-GB solver cap after 47 minutes; the other input differs only by prime, with effectively the same support. Further fair share is better reserved for a redesigned calculation. No replacement submission is requested. A future ℓ=1 line would keep every strength, set S₂=g c and divide each residual by its known common factor g before calibration.
