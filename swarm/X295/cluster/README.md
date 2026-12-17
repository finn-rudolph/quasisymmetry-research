# Companion 13 moving angular conic

## rows

At X295 pin `1a8f0bc`, use the pressure cache matching the launch base
`93dae5b`. One thread, 8 GB, 15 minutes. From the repository root

```sh
cd lean-pressure && LEAN_NUM_THREADS=1 lake build QS.Proofs.TransverseSmallConicRank
```

This checks the direct normal degree tests of C and M after Q and the
chart change to the angular rank theorem. Return the build log, especially
any diagnostics for TransverseSmallConicRows and TransverseSmallConicRank.
A successful check warrants reuse for the application. On failure I
will correct the Lean or the formulas according to the diagnostics.
No large outputs or special artifacts needed. This is a small job due
to the local build hold at launch. If the hold has ended before
submission, please tell me instead and I will run this locally.
