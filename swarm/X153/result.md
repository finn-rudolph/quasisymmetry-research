# X153 · Fixed pressure profiles force algebraicity

**CLAIM, internally checked.** The answer to the algebraicity question
in [the brief](BRIEF.md) is **yes**. Equivalently there is no
transcendental lower orbit of the stated kind. In fact the base and
just $Q_2,C_{32},Q_3,C_{43}$ as identities through level five suffice.
The [theorem and proof map](theorem.md) include all fixed real profiles
with $\nu\ne0$, also $p_\psi(0)=0$, on X28's particular toroidally
independent zero-mean branch. The germ is real analytic, $k>0$
varies, and neither reflection nor periodicity is required.

Thus the complex closure has dimension one. In particular $k,\tau$
satisfy a polynomial relation. If this claim and
[X151 Theorem L](../X151/algebraic_rigidity.md) are upheld, **no moving
real analytic germ survives the ten rows through level six on this
branch**. The algebraicity argument does not require Theorem L.
It does not establish that these branch restrictions cover all
equilibria, nor does it show rigidity at level five alone.

## Proof and evidence

All eight checks in [theorem.md](theorem.md#reproduction) finished
successfully. The arithmetic comparisons are exact. The mathematical
inferences, including the correspondence between each program and its
intended equations, await independent review.

| Result | Evidence and files |
|---|---|
| The Q5 and X87 recurrences give identical polynomials through level five on free arclength jets. The raw $Q_2,C_{32},Q_3$ pull back to $0,0,R$ under the polar field. | Exact internal [check](verify_rows.py) and [transcript](verify_rows.txt). |
| No generic-curvature pole of $G$ can be dominated solely by tilt. | CLAIM, [Lemma H](horizon.md), [Lemma L](lifts.md), [boundary classification](verify_horizon.txt) and [lift tests](verify_lifts.txt). |
| If $G$ is transcendental over $\mathbb C(k)$, the closure must be a surface with one pole direction up to sign. | CLAIM, [Proposition P](directions.md), [checks](verify_directions.txt). Two homogeneous Hilbert calculations give upper bounds by rank specialization. |
| An algebraic $G$ forces the entire lower state algebraic. | CLAIM, [Proposition G](G_algebraic.md), [checks](verify_G.txt). This includes the case of algebraic $p,T$. |
| The putative surface cannot exist. | CLAIM, [Proposition S](boundary.md), [section and polynomial identities](verify_P.txt), [positive branches](verify_unstable.txt), [Lemma F](fast.md) and [logarithmic jet comparison](verify_fast.txt). The two large identities were checked by multiplication over the rationals. |

**Attribution.** X151 provided the polar and raw row reductions, the
Laurent jet engine, the projective route and the principal families.
The chart and lift arguments, direction exclusions, algebraic-norm
proof, surface section and extension of the fast calculation to
logarithms are written here. [X151's angular lemmas](../X151/angular_lift.md)
overlap at $Y=0$, including the same determinant for the extra curve.
We use the common lower equations, without relying on those lemmas
or X151 Theorem A. See the [dependency list](theorem.md#dependencies-and-scope).

## Structure

**Heuristic interpretation.** The useful distinction is whether
$G=p^2+T^2$ itself moves independently of curvature. Its poles separate
most candidate directions without recovering any profile constants.
The surviving surface would have to carry a full curvature axis at
infinity. Cutting by inverse curvature zero turns this into an
invariant-curve problem. The signs of the eigenvalues at other points
of those curves force additional branches. At the fast point one
must allow logarithmic terms on a surface, even though a single
algebraic solution curve has Puiseux expansions. This may be useful
in other profile problems with rational lower flows.

## Failed approaches and scope

* Following the large-tilt limit toward $k=0$ left isotropic directions
  in the first tests. The section $k^{-2}=0$ gave smaller equations.
  The first rational nonisotropic basis [timed out at 45 s](testhor.txt).
  Replacing $Yd$ and reducing by a monic quadratic gave the smaller
  ring used in Lemma H. At $d=-3/4$ with $\Pi=0$ the local mixed
  correction could involve a free profile. Following the curve to
  $y=16$ settled this case.
* [An early trial](tgraded.txt) at isolated $T$ dominance requested
  a missing weighted term. Proposition P instead compares four sizes
  after the first elimination. [An early substitution](P_reduce.txt)
  incorrectly tried to use $d\mathsf X^2\mathsf Y$ in both mixed
  sectors. The second sector needs $d\mathsf X\mathsf Y$.
* Direct mixed-sector Gröbner attempts stopped at the limits in
  [end_ideal](end_ideal.txt) and [P_case1](P_case1.txt) (45 s),
  [P_power2](P_power2.txt) (210 s) and [P_slices2q](P_slices2q.txt)
  (150 s). These attempts give no exclusion. Homogeneous linear
  algebra in [P_matrix.py](P_matrix.py) supplied the exact identities
  instead. Other interrupted exploratory expansions are recorded in
  [NOTES.md](NOTES.md). The reproduction list omits superseded trials.

## Handoff

No runs remain active and there are no cluster requests. Everything
used for the claim ran on the workstation under the 2 GB cap. No
Singular saturation result is used.

First priority is independent review. I would budget several hours
for the geometry and a separate pass on the polynomial computations.
In particular check the isolated $T$ comparison in P, the two successive
places in G, the positive-branch argument in S and the completed
surface in F. A second implementation could start from Q5, reproduce
the signed $C_{43}$ lift and check the two mixed-sector products and
the two fast quadratic parts. No cluster is needed for a replay.

I did not seek a uniform complex theorem or a general bound on
noninvariant components of a finite residual ideal. The reality
steps in G and F would need replacement for complex data, as would
the reduction of $G\equiv0$ to $p=T=0$. A useful first trial would
be a few hours on the workstation retaining both complex signs at
the fast point and testing higher necessary rows there. Coverage
outside the specified physical branch is a separate question.
