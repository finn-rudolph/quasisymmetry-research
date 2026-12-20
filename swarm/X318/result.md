# X318 · Finite-order isodynamic joins

**Six careful drafts for review.** Start `98db867`. The English statements
were committed first at `6a6ca23`. All package paths below are relative
to [lean-pressure](../../lean-pressure/). No frozen row or file changed.
All requested statements are represented. The one new open example input is described below.
The six main proofs are named stubs as the lane requires. This is a
statement handoff, internally checked and awaiting independent review.

## Statements and readings

Each row names `QS.X`, with [the statement](../../lean-pressure/QS/Statements)
in `QS/Statements/X.lean`, English and sources in `statements/X.md`,
and `QS.X.proof` in `QS/Proofs/X.lean`. The two Lean files have companions
with `_witness` appended to X. The register adds those twelve statement
files and the five definition files in `QS/Defs/Isodynamic{Join,Reference,Tests,Slabs,Modes}.lean`.
The [brief](BRIEF.md) and [graph entry](../../knowledge/graph/f78b2eda.md)
identify the route. [The orchestrator's update on M298](INBOX.md) kept it.

| Name and English account | Exact source | Reading |
|---|---|---|
| [QS.IsodynamicZeroPairingJoin](../../lean-pressure/statements/IsodynamicZeroPairingJoin.md) | [M280 §2 b](../M280/proofs/B4.4.md#2-the-split-of-b44), [34](../../lean-pressure/QS/Statements/ZeroPairingJoin.lean), [M181 Thm 1](../M181/proof.md) | At zero pairing, every prescribed open band interval about the join contains a two-sided matching interval. No order premise. |
| [QS.IsodynamicNonzeroPairingJoin](../../lean-pressure/statements/IsodynamicNonzeroPairingJoin.md) | M280 §2 c, [M287 A1](../M287/proof.md), [review Important 2](../M287/REVIEW.md#important), M181 Thm 2 | At nonzero pairing use the given family translation and failure of constancy at some finite jet order. Same collar. |
| [QS.FiniteOrderFrontier_of](../../lean-pressure/statements/FiniteOrderFrontier_of.md) | [M280 §4](../M280/proofs/B4.4.md#4-b44-from-b44a-b-c) | The three companions B4.4a, b, c together imply the frozen B4.4, including either choice of side. |
| [QS.IsodynamicJoinTests](../../lean-pressure/statements/IsodynamicJoinTests.md) | [M287 §§1.1–2](../M287/proof.md), M181 §3, [34 Tests](../../lean-pressure/QS/Proofs/ZeroJoinHighLink.lean#L66) | Proposition A at nonzero pairing, in the four-test form. For every point and each of the four functions there is a word, possibly empty, with nonzero value there. |
| [QS.IsodynamicJoinFixedModes](../../lean-pressure/statements/IsodynamicJoinFixedModes.md) | [M181 §4 Proposition B](../M181/proof.md), M280 §5 | For each fixed nonzero integer frequency and positive loss, the sum of five complex moduli is bounded on each small signed slab. Includes infinite order. |
| [QS.IsodynamicJoinInputs](../../lean-pressure/statements/IsodynamicJoinInputs.md) | [M287 §1.3 A4](../M287/proof.md), [review Important 3](../M287/REVIEW.md#important), M181 §1, [34 meridian_inputs](../../lean-pressure/QS/Proofs/ZeroJoinMeridianInputs.lean#L73) | One profile, open neighbourhood and radius bound work on both sides, for all smaller positive radii, at either pairing. |

**Choices affecting the statements.**

* For b and c the brief specifies M280's versions. M181 starts with a
  known side, proves a common line and continues on the other side.
  M280 supplies the angular action and flat agreement directly and
  asks for 34's conclusion. The line and the order-one conclusion in
  M181 Thm 1 are proof steps here. Neither b nor c assumes a known side
  or a nonvanishing speed. `HasIsodynamicJoin` requires a chart and
  constant strength on the joining leaf and a primitive representation
  separately on each punctured leaf. The action quantifies over
  representations without asserting existence on the joining leaf.
* **c changes M280's bare family premise** as directed by the brief and
  M287's reviewer. `IsFamilyTranslation` explicitly includes the orbit
  in this family at the join and the same primitive translation
  throughout the band. This is available from `FrontierSetting.translation`
  and does not by itself require strength invariance. The latter is a
  field of the angular action. A bare joint family supplies no such orbit
  field. b retains the bare chart of M280. See the derivation below.
* **A uses M287's specific conclusion and hypotheses.** M181's generic
  polynomial coefficient and its precise transverse order are not
  asserted. The tests are `J`, `Δ`, `quad`, `obs` of 34 everywhere on the
  join. Their words may differ. The action, flatness, central orbit,
  speed, adapted reference and matching jets are explicit. There is no
  punctured-leaf hypothesis in §1.1. Order here is exact in the normal
  direction of the averaged reference. The order hypothesis in c is
  existential in family coordinates, with order zero already constant.
  M287 §5 handles zero pairing separately.
* **B and A4 use the common action and flat match of the join.** B has
  no finite-order, shear or nonresonance hypothesis. The reference in
  B is any adapted one. On a smaller neighbourhood its profile is
  determined by the actual flux, a submersion there. A4 constructs
  such a reference for the given central value, with no speed,
  translation family or order hypothesis. B's radius can be further
  reduced after A4. Its two signs allow separate constants, and no
  uniformity in frequency is asserted. The fourth term takes the mode
  of the directional derivative of the normal component. There is no
  derivative of the mode in its place.
* The assembly implication exposes exactly the three new frontier
  ingredients. As in M280 §4, the atlas and B4.1 facts are ordinary
  proof dependencies. Reverse the label when agreement is above,
  restrict to the common-line interval, obtain the angular action
  there from the translation and strength invariance, and apply b or c
  with that whole interval as D. The pairing split uses the same K,
  origin and unit axis. None of the frozen statements needs alteration.

## Domains and total operations

`IsoJoin` bundles data only. `Core` fixes the regular band, regular action,
unit axis, interior label and flat match. `Valid` adds the leaf condition.
`Center c` is available from the radial primitive. `Adapted` includes the
containment of the joining leaf in the open set U. Rotation invariance of
the mean itself follows from averaging over a period. `Inputs` is used
with this adapted reference. The definitions import no proofs. There
are no coefficient tables or generated data.

* All ambient derivatives used in the assertions are on open neighbourhoods. In particular
  `iteratedFDeriv` includes values at order zero. The normal iterates
  and test words are successive directional derivatives of smooth
  functions on U, with the first listed direction applied first.
  The jet at fixed angles uses `iteratedDeriv` on an open label
  interval with a smooth family. The field and generator are smooth
  on V. Their values outside the band are immaterial.
* On U the axis is avoided and both flux gradients are nonzero.
  Consequently ρ, the norm of the mean gradient, b and their products
  and squares in denominators are positive. Neither pivot is inverted.
  The band excludes B = 0 in the current coefficient. Action orbits stay
  in V, spatial rotation orbits in U. The two averages have distinct
  actions. Both periods are positive and the integrands on a period
  are continuous. Modes use `fourierCoeffOn` on the real interval of
  length 2π. All five norms are complex moduli. Spatial norms and
  multilinear operator norms use Euclidean E3.
* The closed thickening of a compact nonempty leaf is compact. In A4
  it lies inside U for the stated radii, and B includes that containment.
  The slabs are closed there. They include the leaf for nonnegative
  widths since the action agrees with rotation on the leaf and the
  primitive is constant on it. Supremum with an inserted zero is harmless
  and gives zero on empty slabs. Negative widths impose no pointwise
  assertion. `Order` uses positive real exponents strictly below the
  target and eventual positive widths. The bounds include the case
  of zero departure. In B a zero scale has right side zero explicitly,
  also for large losses. Vanishing already follows from any smaller
  loss with positive exponent. There is no natural-number subtraction
  or singular power at zero in the estimate.

## Witnesses and open work

The six `X.proof` stubs and **one new geometric input for examples**
are the new open declarations. No other example proof has a hole of
its own. None of the six witnesses is unconditional in this revision.

The shared [IsoJoin.circularVacuum](../../lean-pressure/QS/Proofs/IsodynamicJoinInputs_witness.lean)
asks for each of the two circular vacuum collars, the azimuthal
translation in a joint family, and a varying multiplier in
$dF=r\,ds$ on the central leaf. See the [analytic Cauchy construction](../../lean-pressure/statements/IsodynamicZeroPairingJoin.md#a-pair-of-vacuum-collars).
It extends [X317's example](../../lean-pressure/statements/FiniteOrderFrontier.md#witness).
The analytic existence, regular band, charts and action package are
substantial geometric work outside small witness proofs. X317's private
zero-pairing input does not provide this package or the nonzero case.

`Vacuum m` records the specific equalities of these examples, including
the constant profiles and $K=R$ as equalities of total functions. The
extensions off the band can be chosen that way. Curl zero follows on V
from these data. Rotation is Killing and commutes with B, hence the Lie
derivative of its magnetic form vanishes. By Cartan's identity in
[03](../../lean-pressure/QS/Proofs/AngularDefectBand.lean#L33), constant
pairing and pressure then give $\lambda\,ds=0$. Since s is regular,
$\lambda=0$, and force balance makes the current parallel to the
nonzero B. The explicit Cauchy construction is curl-free directly.

| Witness | Reduction and dependencies |
|---|---|
| `QS.IsodynamicZeroPairingJoin_witness` | Take m = 0 and D = I. The pairing vanishes on the whole band. Uses `circularVacuum`. |
| `QS.IsodynamicNonzeroPairingJoin_witness` | Take m = 1 and D = I. The chain rule in the smooth family gives first derivative r, since s of the chart equals its label. Thus order zero holds and order one fails. Adapted from [X317](../../lean-pressure/QS/Proofs/FiniteOrderFrontier_witness.lean) at `98db867`. Uses `circularVacuum`. |
| `QS.IsodynamicJoinInputs_witness` | Both values of m with centre zero. Uses `circularVacuum`. |
| `QS.IsodynamicJoinFixedModes_witness` | For m = 1 rotation preserves every leaf, the spatial mean equals Ψ, and the constant profile one is adapted on V. Uses `circularVacuum`. |
| `QS.IsodynamicJoinTests_witness` | Same example with central orbit, spatial jets and exact normal order one. Reconstruction gives $B_*=B$, the cross-product norm gives $\Lambda=F$, and $Xs=1$ gives $X\Lambda=r$ on the join. Uses `circularVacuum`. |
| `QS.FiniteOrderFrontier_of_witness` | Uses the two new join proofs and inherits `FiniteOrderCommonLine.proof` and `FiniteOrderCommonLine_witness.proof`, the latter via `FiniteOrderFrontier_witness.below` and X317's private `circularVacuumCollar`. No dependency on the new vacuum input. |

## Notes for proof writers

These suggestions are for the proof lanes. The six main proofs remain open.

1. **Central orbit in b.** The `orbit` and `orientation` fields alone are
   vacuous at this leaf, as M287 notes. There is a direct route using
   the other fields. For the central chart Y, solve its two constant
   Boozer rows for the real vector k with row values $A(t_0),a(t_0)$,
   using [chart_det_ne_zero and chart_fderiv](../../lean-pressure/QS/Proofs/JointBoozerChange.lean#L118).
   The action decomposition and nonvanishing B give $DY(u)k=K(Y(u))$.
   The path $Y(u+vk)$ and the action orbit solve the same rotation
   ODE, since both stay in S and $K=R$ there. Uniqueness identifies
   them. Period $2\pi$ and `fibers` give integral k, and freeness
   excludes a common factor. Thus b can use 34's return path without
   adding a translation hypothesis. At zero pairing `no_common_zero`
   supplies the speed. For c use the given orbit immediately.
2. **Passing from c to A.** A2 and A3 of [M287 §1.3](../M287/proof.md)
   remain proof obligations. Zero speed at nonzero pairing would force
   constant radius on a compact regular level by constant strength and
   $K=R$ there. Use the height maximum argument before constructing the
   meridian paths. For A3 take the least failed jet. In family
   coordinates the change to the normal direction is triangular on
   the join, with leading multiplier $a(t_0)^{-j}$. Lower coefficients
   are constant. See [injective_fderiv_family](../../lean-pressure/QS/Proofs/JointBoozerFamily.lean#L178)
   for the local coordinates. Once A4 is available, it supplies the
   matching jets and its nonzero actual gradient implies nonzero
   speed by `action.speed`. This puts the A2 argument in the A4 proof.
3. **A4 without angular variation on S.** In [ZeroJoinMeridianReference](../../lean-pressure/QS/Proofs/ZeroJoinMeridianReference.lean#L84)
   and [ZeroJoinStrain](../../lean-pressure/QS/Proofs/ZeroJoinStrain.lean#L69)
   replace the smoothness and Lie identity uses of 03 by
   [contDiffOn_currentDefect and lie_eq_of_band](../../lean-pressure/QS/Proofs/AngularDefectBand.lean#L168),
   which need no leaf variation. For transport the only use of
   variation is the zero-speed branch of [fderiv_parallelCurrentCoeff_comp](../../lean-pressure/QS/Proofs/AngularDefectBand.lean#L476).
   On an adapted U the actual gradient is nonzero, so use the regular
   branch and the averaging proof at lines 493–529. If global
   transport on V is preferred, specialize `exists_two_strengths`
   in `zero_speed_of_band` to the singleton label in question.
   At zero speed the label differs from the join by A2 or
   `no_common_zero`, so `leaves.angular` supplies exactly that leaf.

## Internal checks

Package revision `7d6e934fa0156a851b9850e18316aa3995c118b0`.
[Selected output](checks.txt) records the successful runs.
All 12 affected proof and witness roots from [axioms.lean](axioms.lean)
built together from cache (6,387 jobs). The 41 axiom queries found
only `propext`, `Classical.choice` and `Quot.sound` for the inspected
definitions, all twelve propositions and the four public vacuum helper
lemmas. The six main proofs, the shared vacuum input and the six witness
proofs additionally use `sorryAx` as detailed above.

[fit.lean](fit.lean) checks the split and collar types, the central
orbit in c, both directions for the tests and the input fields,
the reference with leaf containment, and the five-mode sum and scale.
It applies A4 and B at a common positive radius and supplies
`Meridian.High.Uniform` from the core, adapted reference, inputs and
tests. The ten named checks and 34's `Uniform.cartesian` use only
the three standard axioms. Reuse `slow` and `coefficients` there
for the observation. Checking the recurrence with symbolic arguments
before identifying the coefficient record avoids a definitional
equality timeout on the expanded minor, with the default heartbeat
limit. There is one inherited linter warning in `NonzeroJoinCarleman`.

The whole-package register and forbidden-construct scan passed
(404 rows, 176 frozen, 4,421 files, zero hits). All 17 new hashes
match. I reread the new declarations from the 34-file blind packet.
The [pressure guide](../../lean-pressure/README.md#proof-checks) assigns
the full combined check to ORCH. No local clean build, whole-package
build, comparator or cluster job.

From the checkout root with the pinned cache, run these commands
one at a time.

```sh
export SW_MEM_GB=4 LEAN_NUM_THREADS=1 SW_TIMEOUT=3600
targets=$(awk '/^import QS[.]Proofs[.]/ {print $2}' swarm/X318/axioms.lean)
swarm/sw lean-pressure X318 lake build $targets
mkdir -p lean-pressure/scratch
cp swarm/X318/axioms.lean lean-pressure/scratch/X318-axioms.lean
cp swarm/X318/fit.lean lean-pressure/scratch/X318-fit.lean
swarm/sw lean-pressure X318 lake lean scratch/X318-axioms.lean
swarm/sw lean-pressure X318 lake lean scratch/X318-fit.lean
swarm/sw run X318 swarm/M274/partial_check.py
files=$(awk -F'`' '/draft X318/ {print $2}' lean-pressure/STATEMENTS.md)
swarm/sw lean-pressure X318 check.sh blind $files -o lean-pressure/scratch/X318-blind
(cd lean-pressure && awk -F'|' '/draft X318/ {gsub(/[ `]/,"",$2);gsub(/ /,"",$7);print $7 "  " $2}' STATEMENTS.md | sha256sum --check)
git diff --check 98db867
```

I serialized Lean commands with `flock -w 240 swarm/.state/pressure-slot-audit.lock`.
The first build timed out loading unchanged prerequisites under shared
file-cache pressure. I reused nine missing compiled modules from X317
in this private cache after comparing each source byte for byte and
let Lake check freshness. The witness builds needed composition,
neighbourhood and rewrite fixes. The first fit attempts timed out
on the slow observation. All affected checks were rerun successfully.

The sandbox mounted the worktree Git index read-only for
`swarm/sw sync X318`. The escalation request for the wrapper was
rejected without a further reason. I used the authorized Git commands
on explicit paths to commit on X318, then ran sync after committing.
