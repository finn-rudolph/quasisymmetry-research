# Round 22 · Quasisymmetry throughout a solid torus forces axisymmetry

**Yes to [Question 1](../../OPEN_QUESTIONS.md#L25).** The magnetic axis is a circle.
All rotations about the line through its center perpendicular to its plane preserve
**the field and every given torus** throughout the solid. The primitive helicity is
$\pm(1,0)$ in the positively linking meridian and zero-linking longitude. This meets
the [pressure aim](aim.md) and excludes nonsymmetric equilibria under these hypotheses.

* A smooth nonvanishing divergence-free $\mathbf B$ on a Euclidean solid torus satisfies
  $(\nabla\times\mathbf B)\times\mathbf B=\nabla p$. Compact nested magnetic tori
  of a smooth first integral regularly foliate the complement of one embedded closed
  field line and shrink to it. The label may degenerate arbitrarily there.
* Smooth scalar pressure is constant on each torus. **No pressure variation is required.**
  In the force-free case $\nabla\times\mathbf B=\lambda\mathbf B$ the theorem implies
  that $\lambda$ is constant on each torus, even where all field lines close.
* On **every** regular torus $|\mathbf B|=b_s(M\vartheta_B-N\varphi_B)$ with
  $b_s$ nonconstant and $2\pi$-periodic in joint covariant and contravariant
  Boozer angles. One coprime pair works throughout. Even helicities supplied
  separately agree up to sign by persistence of a nonzero Fourier coefficient.

**ACCEPTED** · [X162 proof](../../swarm/X162/proof.md) and [review](../../swarm/X162/REVIEW.md#verdicts)
· [force-free extension](../../swarm/X162/force_free.md) and [X164 review](../../swarm/X164/REVIEW.md#verdicts).
The proof uses exact computer algebra for disk equations, pole expansions
and polynomial eliminations. Referees checked the [component results](LANES.md)
and their composition. For [X162's checks](../../swarm/X162/REVIEW.md#reproduction-and-evidence)
use the [source manifest](../../swarm/X162/sources.sha256) at `783b764`, before the
later S6 multiplier correction and updates to the questions and theorem summary.

## How the proof reaches the whole solid

[S6](strategy/strategy.tex#L732) and [Q5](strategy/REVIEW.md#L30) extend the
primitive angular translation $K$ to a smooth free circle action through the core.
Define $\Psi$ by $\nabla\Psi=\mathbf B\times K$. Averaging around $K$ retains the
freedom for current to vary between closed lines. Even at a flat $\Psi$ the
[fluctuation of the magnetic one-form](../../swarm/X162/geometry.md#L78) is a smooth
multiple of $d\Psi$.

The **transverse Hessian of $\Psi$** determines the proof of circularity.
A saddle contradicts equal values on rays meeting the same torus.
At rank zero [X156](../../swarm/X156/REVIEW.md) uses two axial moments with
both means subtracted and the [corrected quartic trace](strategy/REVIEW.md#L60).
At rank one [X157](../../swarm/X157/REVIEW.md) treats both kernel directions,
using nearby strength levels even when the residual minimum is flat.

A definite Hessian gives a [smooth Boozer disk](../../swarm/X162/geometry.md#L124).
The [radial coefficient](../../swarm/X162/disk.md#L21) of the magnetic one-form can contain extra modes transported
along field lines. A nonzero Taylor coefficient of such a mode forces $w=\iota-N$
to be a fixed nonzero rational on a whole interval reaching the core. On this disk the
mean force equation, Riccati equation and ten compatibility conditions through level
six (P6) suffice. P6 tests fifth physical order.

* With no extra term through degree three, [X153](../../swarm/X153/REVIEW.md)
  and [X151](../../swarm/X151/REVIEW.md) force constant curvature, torsion and
  tilt, allowing quartic terms or varying transform. Spatial closure forces zero torsion.
* [X152](../../swarm/X152/REVIEW.md) and [X159](../../swarm/X159/REVIEW.md)
  exclude first terms of degree three and two respectively, retaining higher modes.
* A linear term requires integer $w$. At P6 X152 and [X160](../../swarm/X160/REVIEW.md)
  make the axial data algebraic over two independent variables, curvature and
  $e^{i|w|\varphi_B}$. At a curvature pole with the phase free,
  [X161](../../swarm/X161/REVIEW.md#L430) tests four equations already present at P5. The last
  [compatibility coefficient](../../swarm/X162/projection.md#L174) must vanish
  but equals $31/30$ times the square of a nonzero amplitude.

Given a circle, [X154](../../swarm/X154/REVIEW.md#L515) proves agreement to all
orders with a rotation and separately rules out smooth flat departures on a tube.
[Q5](strategy/REVIEW.md#L122) and [X155](../../swarm/X155/REVIEW.md#L97) continue
that same rotation through the connected angular region, including arbitrary zeros
of $\mathbf B\cdot K$ and of the phase speed.

**One level earlier.** [X164](../../swarm/X164/REVIEW.md#L24) excludes linear
transport already at P5 for all real pressure jets on this disk. At $p_\psi(0)=0$
in toroidal flux exactly four geometries with varying curvature remain up to phase
and reflection, two with quadratic transport. All have $p_{\psi\psi}(0)\ne0$ and
[nonzero displacement](../../swarm/X164/controls.md) after every repeat. Thus two
vanishing derivatives force local constancy of the axis data. At nonzero slope
spatial closure remains open for some P5 families. Periodic data alone cannot
certify frame and position return ([M178](../../swarm/M178/REVIEW.md),
[X158](../../swarm/X158/REVIEW.md)).

## Vacuum and the open shell question

**No step uses [vacuum theorem (N)](../../lean/statements/N.md#L15).**
Conversely, [X164 gives two proofs of (N)](../../swarm/X164/vacuum.md).
Ellipticity at one point transports around the axis. Three pairings near a curved
point and transport make the $C^1$ witness smooth. The definite primitive supplies
the angular filling. Rotation and Neumann uniqueness give $\mathbf B=c\nabla\phi$.
Strength invariance forces the witness's radial component to vanish, so the primitive
Hessian has rank at most one on the axis, a contradiction. Alternatively, vacuum
makes the meridional circulation and centered radial coefficient vanish. The
particular P5 classification, closure and Riccati equation then contradict definiteness.
The R22 theorem has no Lean formalization. The [R20 Lean proof](../R20/RESULTS.md) of (N)
is separate, with [comparator job 32790516](JOBS.md) still running.

**[Question 2.a](../../OPEN_QUESTIONS.md#L37) remains open with current.**
For QS confined to an interior shell the axis argument supplies no starting
rotational band there. Even finding one would give continuation only within
the angular interval. Extending field symmetry beyond it needs another argument.
[R21](../R21/RESULTS.md) settles vacuum shells and gives one-torus examples.
Weak QS alone, singular off-axis foliations and skipped isodynamic tori fall outside
the [proof](../../swarm/X162/REVIEW.md#what-it-answers).
