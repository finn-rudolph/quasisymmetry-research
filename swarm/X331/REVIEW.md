# X331 proof review · Assembly A

Reviewed `c9f26ed85517d3d164eda264514a97ac8541436d` against `3737a65`.
**The mathematical assembly and the cached subset pass. Lean verification of
29′ with the imported 23K and of the live 30 wrapper remains pending.**
I found no mathematical GAP, new named obligation, frozen change or new
certificate method. The pending job uses `376b3746c56842fb919b695f9e259c12ff7f949d`.
Its `lean-pressure/` tree and [driver](cluster/build.sh) match the reviewed revision.

## The representation must exist

I checked both direct applications and all four paths to them against
[NL1a §4](../X324/NL1a.md#4-consumers) and X325 review items 12–14.

- [Full speed](../../lean-pressure/QS/Proofs/PressureP5Early.lean#L139).
  Lines 144–147 obtain `t` from 19π on `d, J, 1, A, ω, l₀, U, V`.
  Π on `J ⊆ J` gives both zeros for that `t`. Either disjunct of 23F
  for the same conic, wave and `t` contradicts them. Both E and the
  type 1 zero wave from 22 use this helper.
- [Half speed](../../lean-pressure/QS/Proofs/PressureP5Assembly.lean#L25).
  Lines 30–35 restrict regularity, compatibility and P5 to `S`, keeping
  the data and the same selection rule, including the integers in the
  rational case. The call to 19π on `d, S, 2, A, ω, l₀, U, V` supplies
  the very `t` for Π on `S ⊆ J` and 23H, giving `t.B A = 0` and its
  negation. Line 47 uses the open nonempty preconnected subarc from 26′.
  Line 73 uses `S = J` with the type 2 zero wave from 22.

Discarding 19π's evaluation equalities is valid here. Only existence is
needed. In the other direction, [P6.pi](../../lean-pressure/QS/Proofs/PressureP6Pi.lean)
starts with an arbitrary triple. On each regular test subarc, the conic
orbit has infinite curvature-squared image even across turns.
`Orbit.independent` forces both polynomials of each zero row to vanish.
The rows used are exactly Q₅, C₅₂ and C₅₃. This proves Π without 19π.

## Remaining proof steps

- E uses constancy of pair amplitude, 24 at order two to rule out fixed
  curvature, and 28 and 25E at each center. Taking the constant Taylor
  coefficient at **each** center suffices for `pD = Yc = 0`. The patch
  and extension lemmas of 22 give the full conic. The signed frame supplies
  both wave coefficients. At type 1, 25F uses the actual C₄₃ row to exclude
  both cubics, so 25E's high cubic conclusion is unused.
- The frozen 26′ already gives the type 2 subarc under the first cubic
  hypotheses. Taking 26′ directly agrees with [NL2a §4](../M329/NL2a.md).
  The planned 25C and 26C steps belong inside its proof. The assembly deletes
  degree four only in the fixed case. This preserves P5 by `Quartic.lower_P5`
  and leaves `k, τ, σ` unchanged. The resulting `FixedK` supplies the input
  to [23K](../../lean-pressure/QS/Proofs/QuarticRigidityConstant.lean).
- [30](../../lean-pressure/QS/Proofs/DefiniteCircleAssembly.lean) uses
  `⟨h6.1, h6.pi⟩` on the same pair family from 19 over the whole real axis.
  The shared geometric argument preserves the gauge, physical scaling and
  tangent. The live `DefiniteCircle.proof` still supplies the old
  `PressureP6Rigidity.proof` on that axis. I found no remaining caller
  requiring the old type of `DefiniteCircle.of_companions`.

## Import check

I reconstructed [static.txt §1](../../rounds/R25/X313_ending/static.txt)
at `934f03f` from project import headers before and after removing the 11
edges in [price.txt](../X313/price.txt). The closure of 44 went from 3,994
to 3,893 modules and the joint closure with `Rigidity` from 4,359 to 4,258.
Both differences equal the same 101 names used by [the writer](check_imports.py).

At the review revision, counting transitive project imports excluding each
root, I found 163 for `PressureP5Assembly` and 41 for `DefiniteCircleAssembly`.
**Zero hits** in either closure, including all new helpers. Neither reaches
`ClockEndBalanceBounded`, `ClockCurveExclusionLocalSix`,
`ClockCurveExclusionFilters` or any of the nine unfinished proof modules below.
The separate live `DefiniteCircle` still reaches all 101 solely through
`PressureP6Rigidity`, as expected until retirement.

## Checks and outstanding work

I repeated the cached build with one Lean thread and the 4 GB cap.

~~~sh
swarm/sw lean-pressure X331 lake build QS.Proofs.PressureP5Early QS.Proofs.PressureP6Pi QS.Proofs.DefiniteCircleAssembly QS.Proofs.QuarticRigidityFixedK QS.Statements.PressureP6Rigidity
~~~

The build passed. I reproduced [the five axiom lists](local.txt) for
`QS.PressureP5Rigidity.exclude_full`, `QS.PressureP5Rigidity.particularThroughTwo`,
`QS.Pressure.P6.pi`, `QS.DefiniteCircle.of_physical_rows` and
`QS.DefiniteCircle.of_companions`. All five and the six `PressureSubarc`
helpers use only `propext`, `Classical.choice` and `Quot.sound`.
The helper file matches X332 at `0836bd2`. The six changed Lean files
passed the forbidden-construct scan. I verified the frozen hashes of the
16 statements in the two closures plus 25C, 26C, 29 and 30's witness.

Graph evidence for the P6 implication alone (targeted build and axioms)

`Lean: QS.Pressure.P6.pi, commit c9f26ed85517d3d164eda264514a97ac8541436d, check passed`

I compared [the parameterized checks](check_local.sh) with the sources
and ran them together with a composition of 29′ into 30. Both 29′ lemmas,
the adapter with five proof inputs and the composition had only the same
three axioms. The scratch version supplies 23K as a parameter and explicitly
instantiates `d.without 4`. The actual `hk.rigidity` application follows
the existing pattern in `QuarticRigidity.lean`.

**Pending cluster check.** Local `lake build --no-build` confirmed stale
dependencies including `QS.Data.QuarticRigidityJetQ2`. After login recovery,
[REQ X331/assembly](../../rounds/R25/JOBS.md) must build the five driver
targets together, including `QS.Proofs.PressureP5Assembly` with the real
23K import and `QS.Proofs.DefiniteCircle` with its real proofs. Inspect
all eight axiom lists for only the three standard axioms, covering the five
above plus `QS.PressureP5Rigidity.of_particularThroughTwo`,
`QS.PressureP5Rigidity.of_companions` and `QS.DefiniteCircle.proof`.
Check the final `X331 <full revision> passed` line too. The driver checks
names and rejects `sorryAx` but does not whitelist every printed axiom.

**Inherited obligations.** At this revision the direct companion inputs
`ConicFifthSlots`, `FullSpeedTest`, `HalfSpeedTest`, `EarlyPairConic`,
`ConicCubicFrequency` and `CubicFirstConic` still have `.proof` stubs.
So do `CubicPairConic` and `ThirdSpeedExclusion` on the planned 26′ route
and `PressureP5Rigidity` itself. These are separate from the conditional
assembly proofs. Wiring the new route waits for retirement. ORCH checks
the combined revision before merge. I ran no package audit or comparator.
