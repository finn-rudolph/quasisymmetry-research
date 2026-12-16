# X220 · Statement 21

## spin7

At a5d969aa8191b7309e9ed4d128826ca3cb6e6fd1 on X220, with the pressure cache, run from the repository root

```sh
cd lean-pressure && lake build QS.Proofs.PlaceSpinLiftSevenCheck QS.Proofs.PlaceSpinLiftDropVerify
```

Request 4 cores, 64 GB, 1 h. Return Lake log and cache for both, including their dependencies. Both direct tests are expected true. SevenCheck proves the first-order obstruction. DropVerify proves the exact reduction from the shared X257 polynomial. A false result needs examination of the combinatorial identity or its normalization. A Lean error needs the file, line and full diagnostic. An interrupted or timed-out result is inconclusive.

The smaller identities in PlaceSpinLiftSpinIdentity passed on the workstation. ORCH stopped SevenCheck before a result due to shared pressure and requested no repeat locally. DropVerify is the second large check, included here for its first test. The observational difference from 5aa5524 is that the shared scale-120 X257 input now replaces the particular raw literal, retaining the very same 986 terms of the scale-60 band and the multipliers.

## spin7b

Please run the registered X220/spin7b request now on **2f3a7d5b4a2888caadf92b0a6467c8d621494882**. This supersedes 858e27a. Use the private pressure cache, including available dependencies of spin7. This target covers SevenCheck, DropVerify and their joint consumer. It needs only the shared data from X257, so it can proceed while c42 runs.

```sh
cd lean-pressure && lake build QS.Proofs.PlaceSpinLiftSeven
```

Use these targets and `#print axioms` roots with the standard targeted runner.

```bash
targets=(QS.Proofs.PlaceSpinLiftSeven)
roots=(QS.PressurePlace.LiftJet.Spin.{clearX_ok,Legal.seven_ok,band_degree,seven_test}
       QS.PressurePlace.LiftJet.Spin.Drop.{admissible,checked}
       QS.PressurePlace.LiftJet.Spin.{Data.exclude,no_seven})
```

Request 4 cores, 128 GiB, 90 minutes. Return Lake and axiom logs, accounting and successful cache for the target and dependencies. Spin7 (33284822) used about 32 GiB in 16m43s. Its residual hit the kernel heartbeat limit at DropVerify:24. This revision gives that direct check 24 million heartbeats and the full derivative guards 2 million. Both tests retain their exact statements. The changed guard and final multiplication in 858e27a address the other two diagnostics.

Expected success with standard axioms only. A false residual calls for checking normalization, support and weights against the computed band. A timeout is inconclusive. Please return any full diagnostics. Once both caches arrive I can run the final cached `lake build QS.Proofs.ParticularPlaceFast` (includes ParticularPlaceSpin) and check `QS.PressurePlace.Orbit.{fast_coeff,spin_fine,speed_pole,fast_lift,spin_pole}` locally.
