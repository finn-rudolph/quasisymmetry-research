# X221 · PAUSED at ORCH's request, 13:31 EST

No GAP found. No frozen statement changes proposed. No new named
`sorry` obligations. The proof sources are at `2e23db4` on X221.

* **Orbit.linear_coeff** proved. The cached build of
  `QS.Proofs.ParticularPlaceOptions` and `#print axioms` passed at
  `de4aa30` with only propext, Classical.choice and Quot.sound. Its
  proof has stayed unchanged. Repeat the audit with the final imports.
* **Orbit.tilt_both** proof written, verification pending. The local
  cached builds passed through `PlaceTiltLiftBothInput`,
  `PlaceTiltLiftBothOrder` and `PlaceTiltLiftBothHigh` at `3a1bc1c`.
  Building `QS.Proofs.ParticularPlaceOptions` at `70e643a` stopped after
  88 s in `PlaceTiltLiftBothThird` with Lean exit 137 under 5 GB.
  The four pending direct kernel checks are `third_m`, `third_n`,
  `fourth_m`, `fifth_m` in `BothThird` and `BothLast`. ORCH owns
  cluster job 33291442 at `70e643a` for the two modules. Their sources
  and dependencies are unchanged at `2e23db4`. A local scratch copy of
  the final argument with those four checks as explicit hypotheses
  passed with only the three standard axioms. The original unconditional
  target still needs its build and axiom audit. A scratch `#eval` probe
  could not execute the noncomputable checker. No result relies on it.

The other lanes' inherited obligations including `Orbit.fast_coeff` and
`Orbit.spin_fine` remain untouched. `Orbit.local_list` uses both in
this checkout. The witnesses and generators are unchanged.

## Argument

All new proof modules have prefix `lean-pressure/QS/Proofs/PlaceTiltLift`.
`Base` gets Q, C, M and N on the same extended jet. The last row is
`rowN ++ negP Lift.remainder`, including X218's four extra slots. We use
X220's lift modules shared by ORCH in `fc88b08` from `7f75351`.

In both cases set z = 1/k and (X,V,U) = z(x,p−x,Y). Choose the largest of
the three errors and the next power of z. A leading error larger than that
power has rational relative order strictly between consecutive integers.
The linearized Riccati equation fixes the speed error from the tilt error.
The homogeneous Q and C equations then rule out a nonzero error.

* **Bounded spin, X151 I.** `Chart`, `Steps` and `Pencil` handle all
  intervening orders up to three. `First` and `Compat` combine M₁ and N₁
  to force X₁ = V₁ = b₁₁ = 0. `Next` and `Compare` determine U₁ = t,
  U₂ = 0 and A X₂. Both t and (X₂ − V₂)/A depend only on the profiles
  and y = A². Thus the same pair works at every place for that y.
  `Bounded` takes one more step for the required error bounds. The
  actual values of the third coefficients are unnecessary.
* **Simultaneous poles, X151 K.** `BothInput` recovers the leading speed.
  Write U₀ = A S with 3711 S² = −119795. `BothRoot` and `BothPencil`
  exclude every positive rational indicial root via reduction of the
  remaining cubic modulo 31. `BothLeading` through `BothStart` use the
  real profiles to separate coefficients of 1 and S. M₁ and N₁ together
  with Q₁ and C₁ force b₁₁ = 0 and determine the first correction.
* **Departure from K.** The proof uses the available calibrated M and N
  through higher orders, dispensing with the raw Q₄ and C₄₂ identities.
  `Taylor`, `Track`, `TrackRow`, `TrackFit`, `BothAdvance` and `BothTest`
  compare a proposed series with the actual germ. At the first
  discrepancy only the homogeneous pencil remains, including at a
  possible fractional order. This also certifies the proposed integer
  coefficients without assuming a power series expansion.
* **Final compatibility.** Write W = n I₂ and χ = W²/n⁴. `BothSeries`,
  `BothParams`, `BothSecond` and `BothOrder` determine I₄ and
  b₀₂ − b₂₀ from M₂ and N₂. `BothHigh` verifies Riccati, Q and C for
  orders three through five. `BothThird` and `BothLast` remove W b₁₂
  using M₃. The imaginary part of N₃ gives W L(χ) = −c for affine L.
  M₄ and M₅ give W P₄(χ) + Q₄(χ) = 0 and
  W² P₅(χ) + W Q₅(χ) + c₅ = 0. Here the P's are quadratic and the Q's
  are affine. `BothConflict` eliminates W without division and proves
  the two resulting quadratics incompatible over ℂ.

The optional exact search `swarm/sw run X221 swarm/X221/derive.py` reproduces
the higher-order calculation from X151 and returned gcd 1. Its chart
uses z/A. Multiply its coefficient j by A^(1−j) for X, V or U.
Lean checks the identities directly using the calibrated rows.

## Resume

Follow the repository restart instructions for the applicable role,
including `AGENTS.md`, the full Lean and pressure guides, and the current
user decisions in `swarm/ORCH/WORKING_MEM.md`. Read the X221 brief,
proof-lane rules, notes and inbox. Check the deadline with ORCH.

When ORCH has provided the successful caches from 33291442, run from
the X221 checkout, one command at a time, with logs under
`lean-pressure/scratch/`.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X221 lake build QS.Proofs.ParticularPlaceOptions
SW_MEM_GB=5 swarm/sw lean-pressure X221 lake lean scratch/X221.lean
```

The existing scratch file imports the target in a module, opens
`QS.PressurePlace` and prints axioms of `Orbit.linear_coeff`,
`Orbit.tilt_both`, `Orbit.tilt_profile`, `Orbit.linear_pole`,
`Orbit.tilt_pole` and `Orbit.local_list`. Record the unconditional
results on the final revision. If the cluster check fails, inspect the
actual failure with ORCH first. Preserve the direct identities.
Do not start a package-wide audit. Update this report and NOTES, commit
named files, then run `swarm/sw sync X221`. The sandbox allowed explicit
Git commits with approved Git access. The sync wrapper's own staging
attempt reports a read-only index lock, so verify a clean worktree.
