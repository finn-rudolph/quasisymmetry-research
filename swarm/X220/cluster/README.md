# X220 · Statement 21

## spin7

At a5d969aa8191b7309e9ed4d128826ca3cb6e6fd1 on X220, with the pressure cache, run from the repository root

```sh
cd lean-pressure && lake build QS.Proofs.PlaceSpinLiftSevenCheck QS.Proofs.PlaceSpinLiftDropVerify
```

Request 4 cores, 64 GB, 1 h. Return Lake log and cache for both, including their dependencies. Both direct tests are expected true. SevenCheck proves the first-order obstruction. DropVerify proves the exact reduction from the shared X257 polynomial. A false result needs examination of the combinatorial identity or its normalization. A Lean error needs the file, line and full diagnostic. An interrupted or timed-out result is inconclusive.

The smaller identities in PlaceSpinLiftSpinIdentity passed on the workstation. ORCH stopped SevenCheck before a result due to shared pressure and requested no repeat locally. DropVerify is the second large check, included here for its first test. The observational difference from 5aa5524 is that the shared scale-120 X257 input now replaces the particular raw literal, retaining the very same 986 terms of the scale-60 band and the multipliers.
