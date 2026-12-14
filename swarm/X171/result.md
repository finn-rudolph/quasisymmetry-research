# X171 · Smooth pressure rigidity, public statements 41–44

**Draft for careful review.** English first at `1185b97`. Definitions, closed
propositions, proof stubs, register entries and minor editorial corrections at
`6fcb4ab`. All four public proofs and all three witness proofs remain whole
named `sorry` stubs for Opus. No statement or definition depends on a proof stub.

## Reading and scope

[Companions 41–44](../../rounds/R24/formalization/companions.md#public-results)
use the [public contract](../../rounds/R24/formalization/README.md#contract-for-english-and-lean)
and [overview pp. 1–2](../../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex).
All four share `QS.IsAngularFilling U Γ B p s I`. I found no missing mathematical
notion or extra premise needed for composition.

### [QS.AngularRigidity](../../lean-pressure/QS/Statements/AngularRigidity.lean) · [English](../../lean-pressure/statements/AngularRigidity.md)

Source [9bf982ee](../../knowledge/graph/9bf982ee.md),
[X162/proof](../X162/proof.md), [X162/REVIEW 1–13](../X162/REVIEW.md#verdicts),
[X164/audit](../X164/audit.md), [X164/REVIEW](../X164/REVIEW.md#verdicts).
The following choices **change scope** compared with some earlier formulations.

* [X162](../X162/proof.md#statement-and-status) initially takes one fixed pair
  and some pressure variation. X162 review item 1 allows separate choices.
  Its force-free supplement and X164 remove global pressure nonconstancy.
  Here each regular level has its own existential chart, integers and waveform.
  Pressure need only agree on every pair of points on the same level.
* Both coefficient rows are constant in the **same** chart that carries the
  strength formula. Straight field lines alone would leave nonlinear freedom
  on closed lines. In `HasBoozerCoefficients` the second coefficient is
  $\nabla s\cdot(B\times X_i)/|\nabla s|^2$ with the indicated order and density.
  There is no phase-speed, shear, current-profile, minimal waveform period or
  marking hypothesis. Coprimality of the absolute integer indices excludes
  $(0,0)$, so the phase reaches all real arguments. The nonconstant waveform
  forces actual variation on every full torus.
* The solid is open. The independent embedding, the orbit, and the torus
  coordinates have no imposed agreement. On the **whole** punctured solid
  $V=U\setminus\Gamma$ there is a regular outward label with the stated open
  interval as image. No endpoint, core value or radial order is specified.
  A singular parameter only suffices if the foliation has such a regular
  label. Isodynamic levels, shells and skipped tori fall outside this target.
* One $(o,e,r)$ works for the whole filling. The conclusion uses equality of
  images of $U$ and every full $S_t$ under affine rotations and equivariance
  of $B$ by the linear rotation everywhere on $U$, including $\Gamma$.

The lifted solid chart has trivial disk identifications and exactly the
longitude lattice $2\pi\mathbb Z$. Its bijective differential gives local
smooth inverses. These give the embedding after taking the quotient. The
orbit uses magnetic time, positive period, and injectivity on one half-open
period. A smooth nonzero field makes this regular $C^1$ solution smooth and
permits reparametrization from any regular tangent traversal. The nested
sublevels are compact and enclose the axis. Shrinking is expressed directly
by cofinality in its open neighborhoods as in X162/geometry §1. The exact
angular lattice, surjectivity and injective differential give a parametrization
of each full regular level by the compact torus. Explicit compactness and
connectedness agree with this description.

Witnesses are the resonant and varying-pressure tests below.

### [QS.PreferredHelicity](../../lean-pressure/QS/Statements/PreferredHelicity.lean) · [English](../../lean-pressure/statements/PreferredHelicity.md)

Sources [9bf982ee](../../knowledge/graph/9bf982ee.md),
[5a3f3149](../../knowledge/graph/5a3f3149.md), [X162/geometry sections 1 and 5](../X162/geometry.md)
and [REVIEW 13](../X162/REVIEW.md#verdicts). This is universal in **every**
circle and symmetry witness from 41. On **each** level there is a preferred
primitive representation. Every representation, including any newly chosen
one, has winding pair $\pm(M,-N)$ with one common sign. The explicit
$(M,N)=\pm(1,0)$ conclusion applies in every preferred chart. Imposing that
pair on arbitrary input coordinates would change the assertion and fail
under integral shears.

I used continuous arguments on the two coordinate loops based at $(0,0)$.
The linking projection is the contract's $W_e$. If $f=\pm e$ orients the
circle along $B$, the positive normal basis at $o+rd$ is $(d,-f)$, since
$d\times(-f)=f\times d$. Consequently a positive meridian has $W_f$ winding
**minus one**. I also record azimuthal turns $(0,1)$ to select the actual
meridian and the forward longitude. Linking alone would leave the freedom
to add a longitude to the meridian.

This convention needs no extra assumption. The proof of preferred
re-marking should establish the following points after 41.

1. The rotation line misses $V$. At a fixed point both $B$ and $\nabla s$
   would be parallel to it by invariance, contradicting nonzero orthogonal
   vectors. Thus the azimuthal projection never vanishes there.
2. Push a small positive normal circle to the desired level by the regular
   transverse flow, as in contract 8. The starting circle lies inside that
   level. Its compact image has a minimum regular label, so a compact regular
   band suffices. This preserves both winding numbers $(-1,0)$ for linking
   projection and azimuth. A positive rotation orbit gives $(0,1)$.
3. Thus the two winding homomorphisms together map the chart lattice onto
   $\mathbb Z^2$ and form a unimodular matrix. An integral change of basis
   gives the preferred marking. Spatial rotations preserve both coframe
   rows, so act by translations, and their nonzero direction kills the
   primitive phase by nonconstancy of strength. The primitive row annihilating
   this direction is the linking row up to sign.

The resonant witness below tests the antecedent and a preferred chart on
every level.

### [QS.ForceFreeProfile](../../lean-pressure/QS/Statements/ForceFreeProfile.lean) · [English](../../lean-pressure/statements/ForceFreeProfile.md)

Sources [9bf982ee](../../knowledge/graph/9bf982ee.md),
[X162/force_free](../X162/force_free.md), [X164/audit §4](../X164/audit.md#4-equality-with-the-actual-rotation)
and [REVIEW](../X164/REVIEW.md#verdicts). For **any** real multiplier $\mu$
satisfying $\operatorname{curl}B=\mu B$ on $U$, one smooth $L$ on $I$ gives
$\mu=L\circ s$ throughout $V$. The multiplier needs no assumed regularity
or transverse constancy. Nonvanishing determines it uniquely on $U$.
The whole-solid premise matters. A conclusion on only the nonresonant
subset, a smooth profile through a collapsed endpoint or global vanishing
of the current would all differ from the source. The zero-current and
variable-multiplier witnesses test this implication.

### [QS.PressureRigidity](../../lean-pressure/QS/Statements/PressureRigidity.lean) · [English](../../lean-pressure/statements/PressureRigidity.md)

Source [9bf982ee](../../knowledge/graph/9bf982ee.md) and the three preceding
source groups. At fixed $U,\Gamma,B,p,s,I$ one existential binds the same
circle and symmetry for all levels and their markings. The profile implication
applies to the same field and label. All three witnesses apply.
The [interface test](../../lean-pressure/QS/Tests/PressureInterfaces.lean)
assumes precisely the propositions 41–43 and assembles 44. It imports only
statements. The actual proof of 44 remains assigned to Opus.

## Representation and audit of exceptional values

* Spatial points and vectors use `EuclideanSpace ℝ (Fin 3)`. All ambient
  derivatives are real. Angle and lifted solid variables use products of
  reals. The disk condition is a sum of two squares, so no product norm
  sets the disk shape. The full-rank conditions on the lifted maps are
  derivative injectivity for the leaf and bijectivity for the solid.
* All spatial functions are total with arbitrary values off their specified
  open domains. $B,p$ are smooth on $U$, $s$ on $V$, the profile on $I$.
  Differentiating the ambient function at those points is legitimate.
  The special curve derivative is taken on $\mathbb R$ with $C^1$ regularity,
  the angular derivative on all of $\mathbb R^2$ with $C^1$ regularity, and
  the solid derivative on its open cover with smoothness.
* The only geometric division in the main statements uses $|\nabla s|^2$
  at chart images on $V$, strictly positive by regularity. The winding
  test requires positive radii and a continuous lift, avoiding any branch
  of argument. Every norm in the public definitions is Euclidean. In the
  prescribed examples $s<1/4$ implies $1/2<q<3/2$, so all Cartesian divisions
  are valid on $U$. There is no division by a possibly vanishing phase
  speed or current, no natural subtraction, logarithm or root in the Lean
  statements. The extra example's square root appears only in its proposed
  realization and has $1-2s>1/2$.

The [pre-port audit](NOTES.md) records the recursive local imports at
`20b5c1e`. I retained the definitions of `E3`, `cross`, `partialDeriv`,
`curl`, `divergence` and `IsClosedCurve` with new documentation. Curl
uses derivative index first, with the right-handed cyclic differences.
The only assumption on the curve in the copied predicate is a regular
embedded periodic $C^1$ parametrization. The orbit equation is new. There
are no vacuum hypotheses, generated data, project proof imports or
intermediate physical claims in the top statement's dependency closure.


## Witness obligations and elementary checks

* [QS.AngularRigidity_witness_resonant](../../lean-pressure/QS/Statements/AngularRigidity_witness_resonant.lean)
  and [QS.AngularRigidity_witness_varying](../../lean-pressure/QS/Statements/AngularRigidity_witness_varying.lean)
  use the [prescribed fields](../../rounds/R24/formalization/README.md#scope-and-test-cases)
  in [Cartesian coordinates](../../lean-pressure/QS/Defs/FillingExamples.lean).
  Both quantify over every additive pressure constant. The first includes a
  preferred representation with $X_\phi=R^2B(X)$ on each torus, testing
  resonance directly. The second requires nonzero pressure gradient off the
  core and the full current vector on $U$.
* [QS.ForceFreeProfile_witness](../../lean-pressure/QS/Statements/ForceFreeProfile_witness.lean)
  is an additional existential test for 43 and 44. It asks for a nowhere-zero
  multiplier that varies off the core to exercise more than vacuum. The formula
  in the [English](../../lean-pressure/statements/ForceFreeProfile.md#witnesses)
  is my proposed realization. With $q=R^2<2$ its disk coordinates are
  $(q-1,2\sqrt{2-q}\,z)$. The label $s$ is their squared norm and satisfies
  $s_{RR}-s_R/R+s_{zz}=16$. Taking $H^2=16-32s$ gives $H'=-16/H$.
  At $z=0$ the strengths squared at $q=1\pm\sqrt t$ are
  $16t+H(t)^2/(1\pm\sqrt t)$, distinct on the entire regular interval.
  For the two prescribed fields and this third candidate, $B\cdot K$ and
  the coefficient of $\nabla s$ in $B\times K$ are respectively
  $(1,0),(1,-1),(H,-1)$, where $K=(-y,x,0)$. Thus the meridian integral
  and periodic longitudinal shift in the plan also apply to the third
  candidate, dividing the shift derivative by $H$ there.

[Exact symbolic checks](check_fields.py) of the Cartesian identities
[passed](fields.txt), internally. These checks leave the Lean proofs,
including the global coordinate and covering arguments, open.
To reproduce from a checkout with the repository virtual environment run

~~~sh
SW_MEM_GB=2 SW_CORES=12-15 SW_THREADS=1 swarm/sw run X171 swarm/X171/check_fields.py
~~~

In this worktree without a virtual environment I used the same command with
the main checkout's `swarm/sw` and the absolute path of the script here.

## Package verification

On the clean tree at `0457f4e` (last pressure commit `bddc5ed`), the command

~~~sh
LEAN_NUM_THREADS=1 SW_MEM_GB=2 swarm/sw lean-pressure X171 check.sh
~~~

[passed](check.txt) with 15 draft rows, 24 project files, zero forbidden
constructs and 127 audited declarations. Only the seven expected proof
stubs use `sorryAx`. The sandbox wrapper initially reported a 2048 MB
scope and later 4096 MB, overriding the requested cap. I did not change
the scope. The four-statement [composition test](../../lean-pressure/QS/Tests/PressureInterfaces.lean)
compiled. I reread the comment-free packet from `check.sh blind` for all
seven statements. Its 15 files consist of the statements and eight definition
files. The top statement omits even the example definitions. Review,
freezing, mathematical proofs and comparator replay remain separate.

The sandbox made the worktree index read-only and declined escalation for
the sync helper. I committed named paths with the approved Git commands
on branch `X171`. I then ran `swarm/sw sync X171` using a scratch copy of
the clean index and checked the real worktree separately.
