# X333 · 19π

**Proved.** [QS.ConicFifthSlots.proof](../../lean-pressure/QS/Proofs/ConicFifthSlots.lean)
at `3c65b533c4714e5596af023eab28f9e9f6d94111` has just `propext`,
`Classical.choice`, `Quot.sound`. No named obligations, inherited or new.
No GAP and no proposed frozen change. The pressure package on this branch
is unchanged since that revision. The orchestrator's integrated check and
review remain separate, including the 23F/H wrappers that take 19π.

## Proof

I used route (b) of X324 [NL1b §§8–9](../X324/NL1b.md). The
[calculation guide](../../lean-pressure/CALCULATIONS.md#fifth-slots-on-the-two-lower-waves-19π)
links the main identities, generators and applications. The last step is
[Fifth.from_shapes](../../lean-pressure/QS/Proofs/FifthApply.lean).

- I reviewed and adapted the fifth linear response, free solve, grading
  and transposed tests from X324 at 26601f8 to the frozen expansions and
  X328's Conic.Orbit. The odd C₅₃ coefficient changes sign between
  b = −η and the statement. FifthTransfer handles it before contraction.
- Both speeds use the same Conic.four, source and lower waves as 23F/H.
  The two cumulative fourth shapes retain the free correction and both
  poles. FifthSources raises the scalar truncations by one where needed,
  and FifthOscillators uses the existing real-pair phase decomposition.
  This construction bypasses X324's unfinished FifthSourceJet and
  FifthStage14/24. It imports none of that scratch Lean.
- FifthRecode checks the 12 displacement parts and five scalar parts
  per speed by change of variables, exact denominator clearing and a sum
  of products, modulo the two unit pairs, the conic equation and b₀₃.
  Lean computes the quotient witnesses and checks the original columns.
  The velocity and disk identities reduce 93 forcing entries per speed
  to those 17 parts. The integer product checker computes filters and
  clears denominators directly without storing the lists of witnesses.
- All three sums H, L, B in the 35-variable chart give the frozen
  22-variable results before any pivots. M330's CertProducts and CertStep
  are used. M330's separate regular L and B evaluators are unnecessary
  for this proof. All three expansion witnesses are constructed.
- P5 is unused. Of CompatibleOn only `d.profiles.b 0 3 = 0` is used.
  The argument works with P5 removed and that equality alone in place
  of compatibility. P5 and CompatibleOn stay as decided in the brief.
  No condition on the upper modes or shear selection is needed here.

## Checks and timings

The orchestrator recorded both successful runs on swarm in R25/JOBS.md.
Their logs contain the timings of each serial Lake invocation including
CPU and peak memory. See [the commands](cluster/README.md). The first
attempts failed from the scratch file quota and the dependent job was
cancelled. The successful retries used the same archives with the private
builds in pool. The optional thin cache helper was not used.

| Cached run | Revision | Batch wall | Reserved | Batch peak, Slurm K |
|---|---|---:|---:|---:|
| [33932251 shape](../../rounds/R25/cluster_out/X333_shape/shape_33932251.txt) | de4a00a | 20m26s | 192G | 118752788 |
| [33932252 proof](../../rounds/R25/cluster_out/X333_proof/proof_33932252.txt) | 3c65b53 | 40m24s | 96G | 49639472 |

Selected heavy steps below. Module time comes from Lake, wall and CPU
seconds and peak KiB from the timed command including Lake and imports.

| QS.Data module | Module s | Wall s | User s | System s | Peak KiB |
|---|---:|---:|---:|---:|---:|
| FifthShapeFull | 176 | 205.72 | 169.91 | 4.57 | 20546316 |
| FifthShapeHalf | 707 | 738.50 | 675.41 | 31.79 | 73103240 |
| FifthInputs1 | 43 | 68.67 | 58.41 | 2.71 | 2815612 |
| FifthInputs2 | 61 | 91.95 | 85.12 | 3.49 | 3488072 |
| FifthKinematics1 | 77 | 101.58 | 72.15 | 3.30 | 2577224 |
| FifthKinematics2 | 91 | 121.32 | 86.16 | 3.92 | 2743720 |
| FifthStencil | 139 | 169.05 | 164.02 | 2.84 | 2103488 |
| FifthSlots1 | 359 | 388.57 | 354.46 | 13.63 | 3342788 |
| FifthSlots2 | 278 | 308.48 | 272.10 | 10.01 | 3466572 |
| FifthBridgeFull | 54 | 75.00 | 49.34 | 2.56 | 3604288 |
| FifthBridgeHalf | 100 | 130.79 | 93.64 | 4.44 | 5054892 |

Both shape checks and both lower_shape checks use only propext. The
root built in 8.0 s, 40.74 s including Lake. Each individual module
finished within 15 min. The two jobs include startup and separate
profiling invocations. The two cumulative shapes can also supply
the fourth row checks in 23F/H via repT_eqv, as noted in NOTES.md.

Local [evidence](local.txt) includes the conditional proof and exact
[preflight](preflight.py). A direct local comparison reached the 4 GiB
cap and an earlier ambiguous use of four caused a second capped run.
Qualifying Conic.four solved the latter. Only the cluster was used to
finish the large kernel checks. All 18 generated files replayed byte for
byte with the register commands. [audit.py](audit.py) passed again after
the cluster build, checking the register, hashes and forbidden constructs.
The root imports 117 other project modules, none of the retiring 101.
The combined package check belongs to ORCH under the pressure guide.

For integration, keep X329's ConicChart zero-term fix and shared
ConicSlots, and export Conic.mono_remap in ConicFifth. This is the only
change from X329's copy of that module. M330's subsequent CertLayout
update on swarm awaits the ordinary integrated build.
