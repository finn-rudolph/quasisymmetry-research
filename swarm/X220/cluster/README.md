# X220 · Statement 21

## spin7

At a5d969aa8191b7309e9ed4d128826ca3cb6e6fd1 on X220, with the pressure cache, run from the repository root

```sh
cd lean-pressure && lake build QS.Proofs.PlaceSpinLiftSevenCheck QS.Proofs.PlaceSpinLiftDropVerify
```

Request 4 cores, 64 GB, 1 h. Return Lake log and cache for both, including their dependencies. Both direct tests are expected true. SevenCheck proves the first-order obstruction. DropVerify proves the exact reduction from the shared X257 polynomial. A false result needs examination of the combinatorial identity or its normalization. A Lean error needs the file, line and full diagnostic. An interrupted or timed-out result is inconclusive.

The smaller identities in PlaceSpinLiftSpinIdentity passed on the workstation. ORCH stopped SevenCheck before a result due to shared pressure and requested no repeat locally. DropVerify is the second large check, included here for its first test. The observational difference from 5aa5524 is that the shared scale-120 X257 input now replaces the particular raw literal, retaining the very same 986 terms of the scale-60 band and the multipliers.

## spin7b

After seeing spin7's two direct test results, use 858e27a23caf4d695118d0239d0d6f37f71ecdd5 on X220, with the pressure cache. The guard on the final derivative and an application of mul_eq_zero in SevenCheck have changed. The closed formulas seven_test and checked have not. If those two tests pass on spin7 and only admissible and Legal.seven_ok fail, please proceed from the repository root with

```sh
cd lean-pressure && lake build QS.Proofs.PlaceSpinLiftSeven
```

If X257/c42 has passed and its cache is available, please include QS.Proofs.ParticularPlaceFast on the same command line and report the axioms of QS.PressurePlace.Orbit.fast_coeff, spin_fine, fast_lift and spin_pole. Otherwise, I can check the final roots locally after receiving the caches. If seven_test or checked fails, please send the diagnostics before this second run.

Request 4 cores, 64 GB, 1 h. Return Lake log and cache for these targets. Expected both direct checks pass, since X257's input agrees to the required weights and the first projection matches the independent arithmetic. Any proof failure needs its diagnostics. An interrupted or timed-out result is inconclusive. The consumers through SevenData pass. The independent consumer test assuming exactly the heavy test results and c42_identity also passes.
