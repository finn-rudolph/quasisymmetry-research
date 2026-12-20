# X316 · Bridges to the frozen QS.Rigidity

## Split chosen before encoding

I adopt [P1 §1](../../rounds/R25/rigidity_formalization/plan.md) for the public
interfaces. The plan is in the main checkout at `6086734`. In the application
use the same $U,\Gamma,B,p,s$ throughout, $V=U\setminus\Gamma$ and
$J=s(V)$. The sources are [45](../../lean-pressure/statements/Rigidity.md),
[X186 §1](../X186/proof.md), [its review](../X186/REVIEW.md),
[M274's review](../M274/REVIEW.md) and [M273's review, item 9](../M273/REVIEW.md).
The five new statements and their witnesses are all careful.

1. **B1, QS.FillingBand.** From the given quasisymmetric filling obtain the
   equilibrium on $U$, smoothness of every joint chart, tangency of curl on
   $V$, $J=(0,c)$ for some $c>0$, the regular band on $V$ (including leafwise
   pressure) and joint charts. Use M274 review items 4, 6 and 7.
2. **B2, QS.InnerVariation.** Use P1's two-ray version of
   [df0ad718](../../knowledge/graph/df0ad718.md) with a nonvanishing
   equilibrium, a magnetic axis, the flux label of 45 and leafwise pressure.
   No phase hypothesis. Get an attained cutoff with variation up to and
   including it.
3. **B3, QS.InnerFilling.** At any attained cutoff with variation strictly
   below it, the strict sublevel with the core is an angular filling for
   $J\cap(-\infty,t_1)$. Supply the missing solid-torus argument in the
   English statement using normal flow, which avoids choosing a global atlas.
   Apply frozen [41](../../lean-pressure/statements/AngularRigidity.md) here.
4. **B4, QS.IsodynamicContinuation.** Use the regular-band version of
   [cb833b77](../../knowledge/graph/cb833b77.md) with 45's leafwise
   hypothesis. Continue the given rotation of field and leaves from any
   nonempty open subinterval. Join the full band with the inner solid from 41.
5. **B5, QS.QuasisymmetricMarking.** Under the circle and full symmetry
   just obtained, take conclusions 4 and 5 of 45 for that same circle.
   Use [fc0f10e6](../../knowledge/graph/fc0f10e6.md) and M274 review items 5 and 8.

Keep B6, the union and assembly internal as proposed. For B6 the proof of
`QS.ProfileForceFree.of_rotation` reads equilibrium and regular-label fields,
and uses `hF.angular` just once to obtain a chart. B1 supplies those fields
and charts. Neither 42 nor 43 can be applied directly on the whole filling.
The proof of 44 is unnecessary. No changes to frozen rows or files.

## Statements and witnesses

The split above was committed in `f3ab0e4`, the English in `e400756`, all ten
draft statements in `b233dbc` and the witness proofs in `54e4984`.
The files are in `lean-pressure/`. Each main `QS.X.proof` in `QS/Proofs/X.lean`
is a whole-proof `sorry` for the proof lane. Each `QS.X_witness.proof` in
`QS/Proofs/X_witness.lean` is **proved**. There are ten `draft X316` rows,
no new definitions, no generated data and no change to 41–45 or any frozen row.

| Main statement and file | English and source | Witness statement and file | Tested hypotheses |
|---|---|---|---|
| [QS.FillingBand](../../lean-pressure/QS/Statements/FillingBand.lean) | [B1](../../lean-pressure/statements/FillingBand.md), M274 review 4, 6, 7 | [QS.FillingBand_witness](../../lean-pressure/QS/Statements/FillingBand_witness.lean) | 41's varying-pressure example satisfies 45 for every pressure offset, with pressure gradient nowhere zero on $V$. |
| [QS.InnerVariation](../../lean-pressure/QS/Statements/InnerVariation.lean) | [B2](../../lean-pressure/statements/InnerVariation.md), P1 B2, X186 two rays, df0ad718 | [QS.InnerVariation_witness](../../lean-pressure/QS/Statements/InnerVariation_witness.lean) | Same example with leafwise pressure and the actual equilibrium, axis and flux-label hypotheses. |
| [QS.InnerFilling](../../lean-pressure/QS/Statements/InnerFilling.lean) | [B3](../../lean-pressure/statements/InnerFilling.md), X186 §1 and 41 | [QS.InnerFilling_witness](../../lean-pressure/QS/Statements/InnerFilling_witness.lean) | Same example, all labels in $(0,1/4)$ attained and varying. Every attained cutoff works. |
| [QS.IsodynamicContinuation](../../lean-pressure/QS/Statements/IsodynamicContinuation.lean) | [B4](../../lean-pressure/statements/IsodynamicContinuation.md), cb833b77 and X186 review, collar scope | [QS.IsodynamicContinuation_witness](../../lean-pressure/QS/Statements/IsodynamicContinuation_witness.lean) | The resonant example of 41 on its punctured solid, with symmetry on the proper interior interval $(1/16,3/16)$ and a chart with $X_\phi=qB(X)$ on each leaf. |
| [QS.QuasisymmetricMarking](../../lean-pressure/QS/Statements/QuasisymmetricMarking.lean) | [B5](../../lean-pressure/statements/QuasisymmetricMarking.md), 45 clauses 4 and 5, fc0f10e6, M274 review 5 and 8 | [QS.QuasisymmetricMarking_witness](../../lean-pressure/QS/Statements/QuasisymmetricMarking_witness.lean) | The resonant example has the specified circle, symmetry, preferred helicity and preferred phase. The second test is a rotational filling with a nowhere-zero, nonconstant force-free multiplier. |

The B5 proof uses 42 on the resonant example only. For the second test it
checks the rotations directly on M199's realization of the second example
of 43 (field scaled by $1/4$, same multiplier). The examples of 41 and 43
give only periodic profiles in their angular statements. The common helper
[`IsAngularFilling.quasisymmetric_of_Ioo`](../../lean-pressure/QS/Proofs/FillingBandExamples.lean)
uses the two chart conclusions of 01 to obtain smoothness on these examples.
Compose a smooth family at a fixed label with the affine change of angles.
Then evaluate the norm of the nonzero field along a linear right inverse of
the primitive phase, obtained by Bézout. This use of 01 is legitimate
because leafwise pressure is already proved in the examples. B1 itself
must establish pressure before using 01.

**Scope of the tests.** None of the fillings has a constant-strength leaf.
The B4 test has closed field lines with strength constant along each line
and varying between lines. The B5 test of the preferred phase checks the
existential chart condition on a varying leaf. Neither test establishes a
constant-strength leaf in a filling, whose existence 45 leaves open.

## Readings and use by the proof lanes

* **B1.** The smoothness quantifier ranges over every joint chart, including
  charts other than those supplying a phase. Current tangency is the scalar
  equation $(\operatorname{curl}B)\cdot\nabla s=0$ on $V$, equivalent to the
  chart equation since the independent partials span the regular tangent
  plane. Leafwise pressure occurs once, inside `IsRegularBand.label`.
  **Changes the assertion** if moved into the hypotheses. See the frame
  formula and bootstrap in [M274 review, 4 and 6](../M274/REVIEW.md#comparison-with-the-proved-results).
* **B2.** I use the hypotheses of P1 B2 literally. **Scope difference**
  from the graph's filling formulation. P1 B2 requires no parametrization of
  $U$ or of any torus. The two-ray proof only uses the compact
  enclosing neighbourhoods in `IsFluxLabel`, the regular embedded orbit,
  leafwise pressure and the equilibrium. In particular neither an open
  interval of labels nor a Boozer chart needs to be assumed here.
  The conclusion has $t\le t_0$, including an attained $t_0$, as in 45.

  For the proof writer, a useful single scalar is $H=p+|B|^2/2$. If the
  conclusion fails, for every small positive threshold there is a still
  smaller attained isodynamic label, by `small` and failure at that cutoff.
  On those levels $H$ is constant. If $dH_x\ne0$ at any core point $x$,
  pick a direction transverse to the orbit outside the kernel of $dH_x$.
  Short opposite segments from $x$ then have opposite strict signs of
  $H-H(x)$ and endpoints in $V$ by embeddedness. Choose such an isodynamic
  label below both endpoint labels. The segments start inside $D_t$ and end
  outside it, so each meets its boundary. The boundary lies in $S_t$
  by compactness, enclosure of the axis and continuity on $V$. This is
  impossible. Thus $dH=0$ on the core, so force balance gives
  $\gamma''=DB(\gamma)B(\gamma)=\nabla H(\gamma)=0$, contradicting a
  nonstationary periodic orbit. This version of P1's simplification uses
  no curvature or additional topology.
* **B3.** A **strict** cut is essential. The compact $D_{t_1}$ from 45
  includes the boundary surface and is unsuitable for 41. The hypothesis
  requires variation only below $t_1$. The label interval is the literal
  intersection with $(-\infty,t_1)$. The [written proof](../../lean-pressure/statements/InnerFilling.md#proof-of-the-restriction-including-the-topology-of-the-inner-solid)
  is new, internally checked and needs review. My only departure from P1's
  suggested method is to use the flow of $\nabla s/|\nabla s|^2$ on compact
  bands. No smooth global gluing of joint charts is needed. The map is a
  diffeomorphism used only to exhibit a solid parametrization. The new
  filling uses the original fields, axis and label, without transporting
  them by this map. The library already includes
  [`QS.SmoothFlow.flow_smooth`](../../lean-pressure/QS/Lib/SmoothFlowGlobal.lean).
* **B4.** **Changes the assertion** to assume a common phase, a starting
  interval of varying levels, an isolated join, or only field preservation.
  Use the separate-phase theorem, with field and leaf preservation on an
  arbitrary nonempty open subinterval, possibly all of $I$. Constant profiles
  are allowed there and anywhere else. I use 45's single surface hypothesis,
  a specialization of the graph version which can take the isodynamic
  alternative without supplied charts. As in P1 the conclusion here is the
  same spatial symmetry, with helicity for the filling treated in B5.
  `IsRotationSymmetry` uses empty core on both band domains. For $t\in D$
  its initial level is exactly the original full $S_t$ since the domain is
  $\{x\in V:s(x)\in D\}$.
* **B5.** The circle and rotation are universally quantified, with one
  common $o,e,r$ for both clauses. **Changes the assertion** to prescribe a
  unique helicity on a constant leaf, or to restrict the varying case to
  the particular charts of the filling. The frozen `HasPreferredHelicity`
  quantifies over all primitive representations, without assuming smoothness
  of their periodic functions. It uses $W_e$ with one overall sign for
  $(M,-N)$. The marking uses the field-oriented $f=\pm e$.
  `HasPreferredPhase` needs only a periodic first-angle function. It must
  be constant in clause 5 by evaluation at $(\theta,0)$.

### Application check

[fit.lean](fit.lean) is a stand-alone type check importing **only** the
statement modules. It assumes 41 and B1–B5, plus the internal B6 implication
from equilibrium, regular label, charts and rotation. It checks all six
conclusions of the exact frozen type. In particular, B3 provides
`IsBandInterval` for B4 through the restricted label. Each point of the
punctured inner solid lies on an attained leaf, so 41's preservation of
each such leaf gives preservation of that entire punctured solid. For
the final union use $U=U_1\cup V$ and symmetry on each member to avoid
a separate axis argument. The example is outside the package and proves
none of the assumptions. I found no missing interface or library in the
assigned statements. B4's internal analytic estimates remain the subject
of P1's separate L1 task.

## Domains, conventions and totalized operations

* The fields, labels and angles are real. The phase pair and windings
  are integers. All vector norms are the Euclidean norm of `E3`. Curl and
  cross use the orientation in `QS.Defs.Space`. `ContDiff ℝ ∞` is smooth.
* Fields and functions are total in Lean. In B1–B3 and B5 the equilibrium
  and field derivatives are on open $U$. The core is compact by periodicity
  of the closed $C^1$ orbit, hence $V$ is open. The label is used only on
  $V$ and never differentiated on the core. B3 restricts to open subsets,
  preserving these derivatives. In B4 the regular-band hypothesis includes
  openness of $V$ and all the requisite smoothness there. A rotation only
  queries field values on its domain once the image equality holds.
* The inverse charts are globally $C^1$, and their ranges are the full
  prescribed levels. The denominator in the second Boozer row is
  $|\nabla s|^2>0$ on each such image. The solid map has derivatives on
  the open lifted disk domain. Winding tests require nonzero projected
  loops by positive polar radii. Markings query $B$ at points of the
  actual axis. Each rotation uses a unit direction.
* In the examples $q>1/2$ on the solids. The force-free example has
  $1-2s>1/2$ for its own label, so both the square root and its reciprocal
  are genuine. Its multiplier is asserted nowhere zero only in $U$.
  The explicit fractions in the witnesses have positive denominators.
  The coprimality test uses integer absolute values. No new logarithm,
  natural subtraction or potentially invalid derivative enters the types.

## Checks at `54e4984`

On the assigned cores and 4 GB scope with `LEAN_NUM_THREADS=1`, the affected
build passed (6,289 jobs including the cache). Only the five requested stubs
warned. The [axiom check](axioms.lean) found precisely `propext`,
`Classical.choice` and `Quot.sound` for every new statement, all five
witness proofs and the helper above. Each main proof adds `sorryAx` from
its own stub. The existing proof of 45 remains open, unchanged and unused.
The [application check](fit.lean) passed. Reproduction from the checkout root
uses the following commands.

```sh
export LEAN_NUM_THREADS=1 SW_MEM_GB=4
swarm/sw lean-pressure X316 lake build \
  QS.Proofs.FillingBand QS.Proofs.InnerVariation QS.Proofs.InnerFilling \
  QS.Proofs.IsodynamicContinuation QS.Proofs.QuasisymmetricMarking \
  QS.Proofs.FillingBand_witness QS.Proofs.InnerVariation_witness QS.Proofs.InnerFilling_witness \
  QS.Proofs.IsodynamicContinuation_witness QS.Proofs.QuasisymmetricMarking_witness \
  QS.Statements.Rigidity QS.Statements.AngularRigidity
mkdir -p lean-pressure/scratch
cp swarm/X316/axioms.lean lean-pressure/scratch/X316-axioms.lean
cp swarm/X316/fit.lean lean-pressure/scratch/X316-fit.lean
swarm/sw lean-pressure X316 lake lean scratch/X316-axioms.lean
swarm/sw lean-pressure X316 lake lean scratch/X316-fit.lean
swarm/sw run X316 swarm/M274/partial_check.py
```

The package-wide register, frozen hashes and forbidden-construct scan passed
with 360 rows, 139 frozen, 4,339 project files and zero hits. I also compared
the SHA-256 digests of the ten X316 drafts with the register. All matched.
`git diff --check` passed. I ran `check.sh blind` on all ten draft files
and reread the resulting 20-file packet in `lean-pressure/scratch/X316-blind`.
All ten dependencies are definitions. This is an internal check.

**No full local `check.sh` pass.** The generic statement-lane end requirement
conflicts with the workstation constraints of the pressure project here.
`swarm/sw lean-pressure X316 lake build --no-build` exited 3 listing 52
out-of-date targets, including the two quartic certificates, pressure
tables, and 45's old proof files. A full local run would start the heavy
builds. Under [the pressure guide](../../lean-pressure/README.md#proof-checks)
the combined cached package audit belongs to the orchestrator. No comparator,
cluster run or independent review by this lane.

The sandbox made the worktree Git index read-only for `swarm/sw sync X316`.
An escalated sync request failed approval. I used the authorized Git commands
to commit the changes on branch `X316` and ran sync after each status commit.
The wrapper's redundant staging step still reports the read-only index.
