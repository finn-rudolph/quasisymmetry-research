# How the pressure theorem fits together

[45, Rigidity](statements/Rigidity.md) allows constant strength on a flux
surface. The [assembly](QS/Proofs/RigidityAssembly.lean) first finds an
inner solid where strength varies on every regular surface. There
[41, Angular rigidity](statements/AngularRigidity.md) supplies a circle
and a rotation. Continuation extends the same rotation to the entire
filling. The arrows below show mathematical inputs.

```mermaid
flowchart TD
  charts["01–02 · Joint Boozer angles and a circle action"]
  defect["03 · Transport and the symmetry defect"]
  core["04–07 · Extend the action and split by Hessian rank"]
  circle["08 · Closed curve with constant Frenet data"]
  zero["09–11 · Rank zero<br/>Periodic moments"]
  one["12–16 · Rank one<br/>Transverse and binormal kernels"]
  disk["17–19 · Rank two<br/>Disk coordinates and pressure equations"]
  particular["20–22 · Particular solutions"]
  clock["24, 25E, 25C, 25F, 26C, 26′<br/>Clock curves and cubic waves"]
  independent["27–28 · Independent curvature and phase"]
  speed["19π, 23F, 23H · Fifth-row tests on conics"]
  interval["29′ · Interval rigidity from P5 and Π"]
  definite["30 · Rank two gives a circle"]
  time["31 · Analyticity in magnetic time"]
  join["32–35 · Propagation on regular tori"]
  formal["36 · Rotation to all Taylor orders"]
  actual["37–40 · Rotation on an open tube"]
  angular["41 · Rotation of an angular filling"]
  hel["42 · Preferred helicity"]
  inner["B1–B3 · Varying strength on an inner solid"]
  extend["B4 · Continue across constant-strength surfaces"]
  marking["B5 · Preferred marking and phase"]
  profile["B6 · Force-free profile"]
  result["45 · Rigidity"]

  charts --> defect & core
  defect --> core & join & formal
  core --> zero & one & disk
  circle --> zero & one & definite
  particular --> clock
  particular & clock & independent & speed --> interval
  disk & interval --> definite
  time --> join
  formal --> actual
  join --> actual
  zero & one & definite --> angular
  actual & join & inner --> angular
  angular --> extend
  extend --> marking & profile
  hel --> marking
  inner & angular & extend & marking & profile --> result
```

## From pressure rows to a circle

[19](statements/PressureRows.md) supplies P6 for one family of transported
pairs on the gauged disk. [30](statements/DefiniteCircle.md) uses the P5
part and [derives Π](QS/Proofs/PressureP6Pi.lean) from the vanishing of
Q₅, C₅₂ and C₅₃. Uniqueness of each conic expansion makes every relevant
test zero. This step requires no C₅₄ equation.

[29′](statements/PressureP5Rigidity.md) works on a connected interval
before spatial closure. Its [proof](QS/Proofs/PressureP5Rigidity.lean)
combines three arguments.

1. For a first or second degree pair, [28](statements/IndependentClockExclusion.md)
   forces dependence on the clock. [24](statements/ActiveClockField.md),
   [25E](statements/EarlyPairConic.md) and [25F](statements/ConicCubicFrequency.md)
   reduce the case to full speed.
2. With those pairs absent, [26′](statements/CubicFirstConic.md) puts any
   first cubic on a half-speed subarc, using [25C](statements/CubicPairConic.md)
   and [26C](statements/ThirdSpeedExclusion.md).
3. For particular data through degree three, moving curvature gives one
   of the two conics by [22](statements/ParticularConics.md). At fixed
   curvature [23K](QS/Proofs/QuarticRigidityConstant.lean) fixes torsion
   and tilt.

In all conic cases [19π](statements/ConicFifthSlots.md) supplies the
representation. Applying Π to that representation contradicts
[23F](statements/FullSpeedTest.md) or [23H](statements/HalfSpeedTest.md).
[08](statements/ClosedFrenetCircle.md) then uses spatial closure in 30.

## From the circle to the full filling

Any Hessian rank gives the circular axis used in the proof of local
rotation. [35](statements/PropagateRotation.md) propagates the rotation
on the angular filling. [B4](statements/IsodynamicContinuation.md)
extends it from the inner solid on the full regular band.
[B5](statements/QuasisymmetricMarking.md) uses that rotation for the
marking and helicity conclusions. [B6](QS/Proofs/ProfileForceFreeAssembly.lean)
uses the rotation and joint charts to obtain the force-free profile.

## Checking that certificates can be replaced

Run `python3 lean-pressure/interfaces.py --files` from the checkout root.
Add the path to another worktree's `lean-pressure` directory to inspect a
pending review. The script follows project imports of the numbered
[R24 companions](../rounds/R24/formalization/companions.md) still on disk.
It fingerprints their sources and flags imports of generated data, proofs
or tests. A replacement certificate for the same statement should preserve
its fingerprint. Even a comment in an imported definition changes it.

For the full theorem compare the [statement](QS/Statements/Rigidity.lean)
with its [registered digest](STATEMENTS.md) and follow the constants from
`QS.Rigidity.proof`. The [proof checks](README.md#proof-checks) cover all
declarations, including the statements added in R25.
