# Spatially closed pressure axes

**Theorem (CLAIM, pending independent review).** In the setting of
[the X151 brief](BRIEF.md), every real smooth solution of Riccati and
the ten identities on a connected interval has constant curvature,
torsion and tilt. In particular a closed regular immersed axis with
positive curvature is a circle, possibly multiply covered. For an
embedded axis the covering multiplicity is one.

The necessary hypotheses here include **one common choice** of
the real profile constants and $\nu\ne0$. The equation set is the
one for [X28's particular branch](../X28/theorem.md) with toroidally
independent zero-mean $\beta$, $B_0=\eta=1$, $I_0=0$ and arclength
parameter. There is no restriction on $p_\psi(0)$. This conclusion
concerns the stated finite test. Application to an equilibrium
requires the hypotheses that give these equations.

[Proposition R](quartic.md) extends the conclusion to arbitrary
homogeneous contributions to the fourth-degree coefficient of
$\beta$, assuming its first three degrees are particular.
[Proposition S](circles.md) constructs actual axisymmetric
controls realizing all the remaining leading data.
See the [proof and replay guide](verification.md) for the order
of the arguments and [applications](applications.md) for the
covered cases of Question 1.
For **periodic rigidity only**, the [turning-point
argument](periodic.md#a-shorter-finish-if-only-periodic-rigidity-is-needed)
replaces the last two local exclusions of Theorem L by a single
obstruction for cubics with a repeated root.

## Proof

Write $D=d/ds$, $n=\nu$, $K=k^2$ and
$$
 x=-n\sigma,\quad L=Dk/k,\quad p=L+x,\quad T=\tau-I_2+n/K,
 \quad G=p^2+T^2 .
$$
The letter $T$ in the pole calculations denotes the scalar shifted
torsion. We use boldface for the Frenet vectors. In this notation
$$
 Dk=k(p-x),\qquad Dx=x^2+n^2(1-K^{-2})+2nT/K.
$$
Suppose $k$ varies. Restrict to an open subinterval where $Dk\ne0$.
This restriction is possible by the mean value theorem. There are
two cases.

* If $G=0$ throughout the subinterval, reality gives $p=T=0$.
  Substituting $x=-L$ gives $D^2 k=-n^2 k+n^2/k^3$ and
  $(Dk)^2=n^2(2A-K-1/K)$ for a constant $A>1$. Hence
  $K=A+\sqrt{A^2-1}\cos(2n(s-s_0))$, $\tau=I_2-n/K$,
  $\sigma=L/n$. This is the moving zero-quadrupole class.
  [Proposition Q](ellipses.md), or [X31 Theorem F](../X31/fifth_theorem.md),
  rules it out even on this subinterval.
* Otherwise restrict further to $G>0$. Put
  $\alpha=(pDp+TDT)/G$, $\beta_*=(pDT-TDp)/G$. Then
  $Dp=\alpha p-\beta_*T$ and $DT=\beta_*p+\alpha T$.
  The equation $Q_2=0$ has coefficient $8G/3$ on $D\alpha$.
  After that substitution $C_{32}=0$ has coefficient $-G$ on
  $D^2\beta_*$. This gives a rational vector field on
  $(k,x,p,T,\alpha,\beta_*,D\beta_*)$ regular here, as derived in
  [Lemma E](pole_edges.md) and verified on free jets in
  [chart_check.py](chart_check.py). Solutions of this analytic
  ordinary differential equation are analytic. The angular rate
  $\beta_*$ is distinct from the physical $\beta$ in the branch
  hypothesis.

  Apply [X153's algebraicity theorem](../X153/theorem.md),
  [ACCEPTED in its review](../X153/REVIEW.md) for precisely this
  real analytic setting with fixed profiles.
  All these coordinates are algebraic over $\mathbb C(k)$.
  Equivalently, use its Propositions P and S to obtain algebraicity
  of $G$, then [Theorem M](norm_algebraicity.md). In either case
  $\tau$ is algebraic over $k$. [Theorem L](algebraic_rigidity.md)
  now gives a contradiction, with no need for the first reduction
  from a polynomial relation in that theorem, since the entire state
  is already algebraic.

It follows that $k$ is constant. No analytic continuation through
a zero of $G$ or a turning point was used. [X85's constant-curvature
theorem](../X85/constant_curvature.md) gives constant $\tau,\sigma$
already from the first six rows.

For a closed curve with length $\mathcal L$, the vector
$\mathbf u=\tau\mathbf T+k\mathbf B$ is constant since
$D\mathbf T=k\mathbf N$, $D\mathbf B=-\tau\mathbf N$. Thus
$$
 0=\mathbf u\cdot\int_0^{\mathcal L}\mathbf T\,ds
   =\tau\mathcal L .
$$
So $\tau=0$. The constant vector $\gamma+\mathbf N/k$ is the
center of a circle in the plane perpendicular to $\mathbf B$.
Closure gives $k\mathcal L\in2\pi\mathbb Z$. The same argument
applies to intrinsic inputs with frame return and zero displacement.
It uses the **whole closing length**, so no condition on a shorter
coefficient period has entered.

## Where the two parts meet

X153 uses my polar coordinates, free jets and differential
subtractions. Its geometric proof of algebraicity does not use
the classification or exclusion of algebraic orbits. Conversely
Theorem L starts with a given algebraic relation and does not depend
on X153. This separates the two review tasks.

The algebraic exclusion uses a connected compact complex
normalization. The four leading alternatives at poles of $k$ are
summarized below. The reality hypotheses concern the starting arc
and the common profiles. The poles themselves need not be real.

| Behavior as $k\to\infty$ | Exclusion on the ten rows |
|---|---|
| $x,L,T$ bounded | [X87](../X87/REVIEW.md#important) with [the earlier bounded analysis](../X87/bounded.md) |
| $x,L$ bounded, $T$ divergent | [Theorem J](spin.md), including a rational elimination on the final sinusoid |
| $x$ bounded, $L$ fast, $T$ bounded | [Theorems I](affine.md), [K](mixed.md), [L](algebraic_rigidity.md) |
| $x,L$ linear in $k$, $T$ bounded or linear | [Theorems K](mixed.md) and [L](algebraic_rigidity.md) |

For why this list suffices see [Theorem H](infinity.md) and its
references. The [endpoint estimates](endpoints.md) derive the
initial bounds at both ends directly from $Q,C,M$.
The mixture tests matter because regularity of a
meromorphic function at just one pole does not imply constancy.

[Theorem P](level5.md) and [Proposition Q](ellipses.md) give a
second route which avoids the general level-six pole exclusion.
With only the first six
rows the moving geometries belong to two explicit families.
The other family besides the zero-quadrupole class cannot close
in space by [the moment estimate](BRIEF_NOTES.md), even allowing
any number of periods. It already fails the ten rows locally by
[X87's half-speed identity](../X87/bounded.md).
