# X157 · Rank one forces a circular axis

**Yes (CLAIM)** under the smooth Euclidean hypotheses of
[the brief](BRIEF.md). If the transverse Hessian of the
action primitive $\Psi$ has rank one on the closed axis, then
the axis is a Euclidean circle. Both signs, both kernel directions
and a residual minimum flat to every order are included. This is
a written proof with exact internal checks, awaiting independent
review. I make no change to the knowledge graph.

Combined with [X154](../X154/REVIEW.md) and
[X155](../X155/REVIEW.md), the claim eliminates rank one from
the search for a nonrotational example in Question 1. The
[zero Hessian](../X156/REVIEW.md) has a separate accepted
argument. This lane does not decide the definite case or assert
nonexistence for Question 1 as a whole.

## Proof and evidence map

Use [Q5 §2](../../rounds/R22/strategy/REVIEW.md#L30) and
[§4d](../../rounds/R22/strategy/REVIEW.md#L97) as in the brief.
In particular we have the smooth free action,
positive curvature, smooth disk profiles in the primitive,
regularity off the center locally and invariant Taylor jets of the
magnetic covector. The strength hypothesis includes closed-line
leaves. No current profile, irrationality, finite order of the
minimum or analytic filling is assumed.

1. [Disk calculation](disk.md) (CLAIM, exact identities).
   Normalize axial strength to one and take $x=|B|-1$ and $y$
   with $|B|^2\,dV=dx\wedge dy\wedge dl$, where $l$ extends
   axial arclength. Put $H=(\Psi-\Psi_0)/A_0$. A shear gives
   $H_2=(h x^2+b y^2)/2$ with just one nonzero coefficient.
   Reflection and spatial dilation normalize it to one. Write
   $k,\tau$ for curvature and torsion, $D=d/dl$, and $I$ for
   half the disk curl of $B^\flat$ at the center. The moving
   area basis simplifies the leading velocity.
   [disk.py](disk.py) solves the triangular rows.
   [geometry.py](geometry.py) checks every output in a fixed area
   coordinate and the orthonormal Frenet frame. It checks the free
   residual polynomials through degree four, including the full
   profile dependence, plus the free cubic for step 3.
   [controls.py](controls.py) reconstructs both explicit cylindrical
   controls and their dilated reflections. The physical displacements
   and every required equation agree through degree four.
2. **Kernel transverse to strength levels**, $b=1$ (CLAIM).
   [transverse.md](transverse.md) is the proof and reading order.
   [vcheck.py](vcheck.py) produces free polynomial identities for
   four reduced rows. [algebraic.md](algebraic.md) derives
   algebraicity on the moving arcs and treats constant curvature.
   The transfer from [X153](../X153/REVIEW.md) works by a weighted
   deformation of the equations. [vcharts.py](vcharts.py) checks
   the full compact fields, both horizon conventions for the
   coefficient $h$ there, and both residuals used together on
   the signed section. [fast.md](fast.md) redoes the logarithmic
   resonance calculation. [poles.md](poles.md) verifies the
   finite-place and large-velocity uses of [X151](../X151/REVIEW.md).
   [bounded.md](bounded.md) and [linear.md](linear.md) treat
   the remaining poles. On any surviving arc with $Dk\ne0$,
   $(D(k^2))^2$ is affine in $k^2$ or cubic with a repeated root.
   Smooth gluing and the two turning values of a periodic
   nonconstant $k^2$ then give the contradiction. Only finite
   transverse jets are needed.
3. **Binormal kernel**, $h=1$, **$e=H_{xyy}(0)=0$** (CLAIM).
   [constant.md](constant.md) derives a constant-energy system
   with a drift in the shear. The two moment identities,
   checked by [momcheck.py](momcheck.py), let us adapt
   [X156 §§2–4](../X156/rigidity.md). A putative noncircular
   closed axis is a travelling wave of binormal flow. The actual
   action curves over $x=0$ approximate that flow with an error
   controlled by the value and first derivatives of $H$ on that
   slice. A recentered scalar row, three fixed tests along the
   axis and an energy estimate propagate the zero Cauchy data on
   the slice, contradicting a strict minimum. The nonaveraged
   covector is handled by smooth division and its transport
   equation. This is the step that deals with an arbitrarily
   flat remainder even when formal data alone do not exclude it.
4. **Binormal kernel**, $h=1$, **$e\ne0$** (CLAIM).
   [lproject.md](lproject.md) uses the mixed cubic to solve the
   first undetermined embedding coefficient algebraically.
   With $w=k^2$ and $G=(D\log k)^2+(\tau-I)^2$, the state on a
   moving arc is algebraic over $w,G$.
   [lsurface.md](lsurface.md) rules out independence of this
   pair by expansion at large $G$ with $L=w/G$ free.
   [lcurve.md](lcurve.md) excludes a pole of $w$ on the
   resulting compact algebraic curve. At the last possible
   regular-time pole, two raw rows give $-160c=0$ where the
   energy residue requires $c\ne0$. The constant-curvature
   argument uses the first integral of the shear system. These
   proofs again require only finite transverse jets.

Since the alternatives exhaust a rank-one Hessian, this gives
the claim. In all cases the final step from constant positive
curvature and constant torsion uses **closure in space**. The
constant vector $\tau\mathbf T+k\mathbf L$ pairs with the tangent
to give $\tau$, so closure forces $\tau=0$.

## Reproduction

All calculations below are **exact, internally checked**.
From the repository root run

~~~sh
bash swarm/X157/check_all.sh
~~~

[Driver](check_all.sh) · [replay log](recheck.txt).
The driver ran all 18 scripts sequentially through the lane
wrapper with a 2 GB cap and one thread. Every transcript matched
byte for byte. Each proof gives its individual commands. These
reproduce the checks for this lane. The accepted source arguments
linked above remain dependencies.

| Part | Exact transcript |
|---|---|
| Disk identities and physical tests | [disk](disk.txt), [geometry](geometry.txt), [controls](controls.txt) |
| Transverse free identities and deformation | [vcheck](vcheck.txt), [family](family.txt), [vpolar](vpolar.txt), [vcharts](vcharts.txt) |
| Initial forms and zeros | [vcompare](vcompare.txt), [vzero](vzero.txt) |
| New infinity tests | [vfast](vfast.txt), [vsmall](vsmall.txt), [vmatched](vmatched.txt), [linear check](linear_check.txt) |
| Binormal constant energy | [momcheck](momcheck.txt) |
| Binormal variable energy | [lproject](lproject.txt), [lregular](lregular.txt), [lhigh](lhigh.txt), [lpole](lpole.txt) |

The two rational ideal checks in each of [lproject](lproject.py) and
[lhigh](lhigh.py) use Singular through qslib. The remaining new
computations use rational polynomials or rational-function
identities, including checks in
$\mathbb Q(i)$. In the last diagonal test the three evaluations
of $L$ certify a contradiction to an identity in the free variable
$L$. They do not specialize the physical profiles.

For a source audit, each transcript above has a matching
`.py` entry point. The extra **local imports** in the transverse
calculation are [vrows](vrows.py), [vweight](vweight.py),
[vbound](vbound.py), [vtie](vtie.py), [vextra](vextra.py),
[vlinear](vlinear.py) and [vspecial](vspecial.py). It also uses
the older X87, X151 and X153 implementations. In particular,
the free row multipliers come from [row_lifts](../X151/row_lifts.txt)
and the reference section from [n_form](../X153/n_form.txt).
The binormal imports are [lmom](lmom.py), [lflow](lflow.py),
[lcomb](lcomb.py), [lrodlead](lrodlead.py),
[lisojets](lisojets.py) and [diagonal](diagonal.py).

## Structure, limitations and follow-up

**Structural interpretation (heuristic).** For the transverse
kernel the zero-frequency limit still retains the principal
polynomial obstructions, but bounded tilt can decay and the
logarithmic calculation changes. For the binormal kernel the
mixed cubic distinguishes a finite algebraic problem from one
where a travelling-wave solution can hide the residual potential
from the low rows. The slice estimate uses uniqueness from data
on the center to reach beyond the jets.

**Scope of failed approaches.** The earlier nonzero-frequency
theorems cannot be applied directly to a rank-one Hessian.
Dropping the constant in Riccati changes precisely some of the
infinity tests. The unmodified constant-energy moment theorem also
has a different shear derivative. Its last periodic exclusion is
not used. Low-order calculations on the travelling-wave curves
with pure-strength potential do not test strict nesting, the
period means at every order, or the existence of a filling.
They provide no counterexample. I did not use monotone longitude
advance, which would need a separate argument for a flat minimum.

Exploratory vbcases, lrod5, isys, lcomp, ldiag and an early version
of diagonal ran into local time limits. No partial output is used.
The direct matched-power calculation, moment reduction, projection
identities and two large-angle expansions replace those attempts.
The final diagonal check is called by lhigh. Superseded exploratory
files remain in the directory after cleanup was denied. Use only
the evidence map and imports above for verification.

**Runs.** All production runs finished. No live runs or pending cluster
requests. [NOTES.md](NOTES.md) records the checkpoints, including
the corrected chart convention and ratio.

**Next useful work.** Independent review is the priority. I would
split it at steps 2–4, first rederiving the physical curl and
recentered scalar equation without the moving basis, then checking
the two algebraicity arguments. Budget a few hours per branch,
one workstation process and 2 GB for the listed checks. A separate
possible project is to characterize formal pure-strength solutions
on the travelling-wave curves, including their period means. This
would clarify how much of the obstruction is invisible to finite
jets. It is unnecessary for the claim and I did not attempt an
all-orders construction.
