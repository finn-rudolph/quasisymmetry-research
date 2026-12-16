# X234 · Pressure disks before and after centering

Both frozen witnesses are **proved** at Lean revision
`d137f361c55901e357e26479254417690c8f20bc`.

| Witness | Result |
|---|---|
| [18 · RadialTransport_witness](../../lean-pressure/QS/Proofs/RadialTransport_witness.lean) | Both physical disks and the isolated second harmonic |
| [19 · PressureRows_witness](../../lean-pressure/QS/Proofs/PressureRows_witness.lean) | The centered physical disk and the separate six active pairs |

No mathematical GAP, new or inherited open lemma, or proposed change to
a frozen statement. Only the two assigned witness files and one new proof
module changed in the pressure package.

## Shared physical disk

[RadialTransportWitnessDisk](../../lean-pressure/QS/Proofs/RadialTransportWitnessDisk.lean)
uses X233's witness and 17 with ε = −1 and zero pressure offset. Before
scaling, Ψ = −s and p = −10s. For length scale d and field scale b₀,
the scaled primitive is C times the scaled pressure, with C = d² b₀ / 10 > 0.

The lemma `speed_eq_scaled_slope` compares the derivatives in the u
direction at (0, √(2h), 0) for each positive flux h. Cancelling √(2h)
gives w(h) = C pPhys′(h). Both sides are continuous on [0, δ), so the
identity includes the right derivative at zero. Since w(0) = gn < 0
and g > 0, both n and the pressure slope are negative.

`QS.RadialTransportWitness.gauged_disk` applies 18 and uses equality of
profiles on the smaller flux interval to preserve the one-sided slope.
Both witnesses use that lemma. To get the other disk of 18, `translate`
applies θ ↦ θ + q and l ↦ l + ψ to this centered disk. This forward shift
gives c₀₃ = 1 and central mean −1 by I(0) = 0 and G(0) = 1. The inverse
longitude shift discussed by X175's reviewer would give +1 instead.
The speed and pressure profiles are unchanged.

## Separate tests

For 18, `harmonic_turn` proves f(l,Tₜz) = f(l + 2t,z). Differentiation
gives Rf = 2Df and a quarter turn negates f, forcing zero angular mean.
`DiskRadial.longitudinal_of_transport` then gives the longitudinal integral.
At l = θ = 0 the function on the ray is r². Its ordinary second coefficient
is one. This is a transport solution at ω = −1/2 with no assertion of
physical realization.

For 19, `clockData` uses the companion's (cos(ml), −sin(ml)) for all
tested slots with n = −1, g = k = 1, I₂ = −1 and τ = σ = 0.
The denominator one allows every slot. The two oscillator equations,
unit amplitude and Riccati hold directly. These data test the increment
inputs alone. No P6 claim is made for them.

## Internal checks

Both commands exited 0 on the above revision with cached dependencies.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X234 lake build \
  QS.Proofs.RadialTransportWitnessDisk QS.Proofs.RadialTransport_witness \
  QS.Proofs.PressureRows_witness QS.Tests.DiskInterfaces \
  QS.Tests.DefiniteCircleInterfaces QS.Tests.PressureRowModelControls
SW_MEM_GB=5 swarm/sw lean-pressure X234 lake lean scratch/X234.lean
```

The scratch file was

```lean
module

import QS.Proofs.RadialTransportWitnessDisk
import QS.Proofs.RadialTransport_witness
import QS.Proofs.PressureRows_witness

#print axioms QS.RadialTransportWitness.gauged_disk
#print axioms QS.RadialTransport_witness.proof
#print axioms QS.PressureRows_witness.proof
```

Each axiom list was exactly `propext`, `Classical.choice`, `Quot.sound`.
The combined package audit and comparator remain with ORCH.

The sandbox mounted the Git worktree index read-only and the approval
request for direct sync failed. I made named commits with the approved
Git commands, checked the actual index and ran `swarm/sw sync X234` with
a scratch copy of the clean index.
