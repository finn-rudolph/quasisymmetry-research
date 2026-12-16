# X221 · Linear tilt at poles

Both assigned theorems of companion 21 are proved in
[`ParticularPlaceOptions.lean`](../../lean-pressure/QS/Proofs/ParticularPlaceOptions.lean).

* **`Orbit.linear_coeff`** gives a single pair of correction coefficients
  for every place with the specified squared leading tilt.
* **`Orbit.tilt_both`** excludes the simultaneous linear pole from the
  original hypotheses. The final theorem uses the four checked identities
  directly and has no additional hypotheses.

No GAP found, no proposed changes to frozen statements and no new open
lemmas. This report supersedes the provisional [result_1.md](result_1.md).

## Verification

The cached application build and axiom audit passed on X221 at
`48d2d8cca2d92bc6a77878525013e1fd75ffcc66`. The proof sources are
unchanged since `2e23db4`. From the checkout root I ran

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X221 lake build QS.Proofs.ParticularPlaceOptions
SW_MEM_GB=5 swarm/sw lean-pressure X221 lake lean scratch/X221.lean
```

Lake built `PlaceTiltLiftBothConflict` and `ParticularPlaceOptions` with
the cluster certificates cached. The scratch module imports
`QS.Proofs.ParticularPlaceOptions` and runs `#print axioms` on these
declarations in `QS.PressurePlace.Orbit`.

| Declarations | Axioms |
| --- | --- |
| `linear_coeff`, `tilt_both` | `propext`, `Classical.choice`, `Quot.sound` |
| `tilt_profile`, `linear_pole`, `tilt_pole` | same three |
| `bounded_shift`, `speed_test` | same three |
| `local_list`, `speed_pole`, `spin_pole`, `fast_coeff`, `spin_fine` | same three plus inherited `sorryAx` |

In this checkout `local_list` still uses the separate speed and spin
branches. `speed_pole` uses `fast_coeff` in `ParticularPlaceFast` and
`spin_pole` uses `spin_fine` in `ParticularPlaceSpin`. Those two existing
obligations belong to other lanes.

The first workstation run stopped in `PlaceTiltLiftBothThird` with exit
137 under the 5 GB allocation. ORCH's cluster job 33291442 built
`QS.Proofs.PlaceTiltLiftBothLast`, including `PlaceTiltLiftBothThird`, at
`70e643a`. All four direct checks `third_m`, `third_n`, `fourth_m` and
`fifth_m` passed with `propext` alone. These modules and their dependencies
are unchanged. Each check evaluates the defining expression in Lean.
There are no large generated files, intermediate tables, size guards
or splits for file size or local memory. Frozen files, witnesses, shared
generators and the integration JOBS register are untouched.

## Argument

The new proof modules have prefix `lean-pressure/QS/Proofs/PlaceTiltLift`.
`Base` places Q, C, M and N on one extended jet. N uses
`rowN ++ negP Lift.remainder` and X218's four extra slots. ORCH shared
X220's lift modules in `fc88b08` from `7f75351`.

Set z = 1/k and (X,V,U) = z(x,p−x,Y). Compare the largest of the three
errors with the next power of z. A larger error has rational relative
order strictly between consecutive integers. The linearized Riccati
equation fixes its speed component from the tilt component. The
homogeneous Q and C equations then rule out a nonzero error.

### Bounded spin, X151 I

`Chart`, `Steps` and `Pencil` handle all intervening orders up to three.
`First` and `Compat` combine M₁ and N₁ to force X₁ = V₁ = b₁₁ = 0.
`Next` and `Compare` determine U₁ = t, U₂ = 0 and A X₂. Both t and
(X₂ − V₂)/A depend only on the profiles and y = A². Thus the same pair
works at every place for that y. `Bounded` takes one more step for the
error bounds without needing the third coefficients' values.

### Simultaneous poles, X151 K

`BothInput` recovers the leading speed. Write U₀ = A S with
3711 S² = −119795. `BothRoot` and `BothPencil` exclude every positive
rational indicial root by reducing the remaining cubic modulo 31.
`BothLeading` through `BothStart` separate the coefficients of 1 and S
using the reality of the profiles. M₁ and N₁ together with Q₁ and C₁
force b₁₁ = 0 and determine the first correction.

The departure from K is to use the calibrated M and N through higher
orders, avoiding the raw Q₄ and C₄₂ identities. The reusable comparison
in [`BothAdvance.advance`](../../lean-pressure/QS/Proofs/PlaceTiltLiftBothAdvance.lean)
certifies each proposed Taylor coefficient from Riccati, Q and C. At
the first discrepancy only the homogeneous pencil remains, including
at a possible fractional order. `Taylor`, `Track`, `TrackRow` and
`TrackFit` prove the transfer rules. `BothTest.Close.vanish` reads any
calibrated compatibility row on the resulting finite expansion.

Write W = n I₂ and χ = W²/n⁴. `BothSeries`, `BothParams`, `BothSecond`
and `BothOrder` determine I₄ and b₀₂ − b₂₀ from M₂ and N₂. `BothHigh`
verifies Riccati, Q and C at orders three through five. `BothThird` and
`BothLast` eliminate W b₁₂ using M₃. The imaginary part of N₃ gives
W L(χ) = −c for affine L. The fourth and fifth M equations take the form
W P₄(χ) + R₄(χ) = 0 and W² P₅(χ) + W R₅(χ) + c₅ = 0, with quadratic P
and affine R. `BothConflict` eliminates W without division and proves
the two resulting quadratics incompatible over ℂ.

The optional exact search `swarm/sw run X221 swarm/X221/derive.py`
reproduces the higher-order calculation from X151 and returned gcd 1.
Its chart uses z/A. Multiply its coefficient j by A^(1−j) for X, V or U.
Lean checks the identities independently of the Python output.
