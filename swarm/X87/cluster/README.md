# X87 full-speed curvature poles

Use the repository root and the qs environment for both requests. The generators rebuild and hash-check the rational raw jet table, the upper-constant reduction and the normalized scalar equations in each job's private output directory. Inputs to msolve are written and linted by qslib. For each request the same driver was run on the workstation with `--small` and a short timeout. The complex smoke test and the rational smoke test both returned the unit ideal.

## fullspeed_complex

Launch the following two independent jobs, 16 cores, 96 GB and 10 hours each. Set a suitable threaded BLAS limit per the cluster convention. File arguments are relative to the repository root.

```sh
PYTHONPATH="$PWD" python -u swarm/X87/pole_job.py ../out/X87/fullspeed_complex/65521 --mode complex --prime 65521 --threads 16 --seconds 7200
PYTHONPATH="$PWD" python -u swarm/X87/pole_job.py ../out/X87/fullspeed_complex/49157 --mode complex --prime 49157 --threads 16 --seconds 7200
```

The reduction keeps all complex lower profiles with nonzero initial slope X and X squared different from 1. It uses seven scalar variables and an explicit weight-4 inverse of v A (A-1). The driver tests the equations through the curvature power -2 first. The msolve basis commands use `-l 44 -g 2 -m 2000` for a unit, then `-l 2 -g 2 -m 2000` before reading a nonunit, and advance to the curvature power -4 if needed. Completed solver stages are resumable. Two units give modular evidence that all full-speed poles in this chart fail. A nonunit at depth 7 identifies a finite-window candidate locus. It does not establish existence of a pole. A timeout, crashed process or output mismatch is inconclusive.

Return the short `write_*.txt`, `solve_*.txt`, and the final exact basis or leading terms and dimension if they fit comfortably. Keep large bases in the job output directory. Report the first depth giving a unit at each prime. The two full systems do not use the small-size test's parameter assignments.

## fullspeed_real_q

Launch one job, 2 cores, 48 GB, 2 hours. Singular is single-threaded for this calculation.

```sh
PYTHONPATH="$PWD" python -u swarm/X87/pole_job.py ../out/X87/fullspeed_real_q --mode rational --seconds 6600
```

This is a characteristic-zero Singular `slimgb` of the six unreduced-in-parameters compatibility equations through the curvature power zero, on the real-profile necessary locus b=c=0. The five free variables and the ordinary inverse of v A (A-1) remain symbolic. The same ideal had basis [1] at both primes locally. An exact rational unit excludes this entire chart for real profiles, including complex values of the initial jet. A proper rational basis leaves its candidate locus open. A limit or Singular error is inconclusive. Return `write_rational.txt`, `rational_basis.txt` and `physical_Q.ms`.

## fullspeed_exceptional_q

Launch two independent characteristic-zero jobs. Give each 2 cores, 48 GB and 2 hours. They cover every complex profile on the corresponding exceptional initial-slope stratum.

```sh
PYTHONPATH="$PWD" python -u swarm/X87/exceptional_jobs.py ../out/X87/fullspeed_exceptional_q/zero 0 --seconds 6600
PYTHONPATH="$PWD" python -u swarm/X87/exceptional_jobs.py ../out/X87/fullspeed_exceptional_q/unit 1 --seconds 6600
```

The zero-slope job uses the power-zero window. The second uses the power \(-2\) window at \(X=1\). An exact scalar-polynomial comparison identifies the \(X=-1\) system under \(N\mapsto-N\), where \(N=\nu^2\) in these inputs. The driver rebuilds and hash-checks both the raw jets and the appropriate pre-specialized reduction. It uses the ordinary inverse of \(N\), since this is a rational Singular standard basis. Both systems have basis [1] at two primes. A rational basis [1] gives a characteristic-zero exclusion. A proper basis defines a candidate stratum, and a failed or timed-out job is inconclusive. Return each job's small `write_rational.txt`, `rational_basis.txt` and `exceptional_Q.ms` if smaller than 2 MB. Small-size tests specialize \(N,i,p\) in the same driver.
