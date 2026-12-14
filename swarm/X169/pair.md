# A pair theorem for pressure charts, with no size relation for common helicity

**CLAIM for review.** This is the main pressure conclusion. It combines
a uniform a priori argument with the second-order obstruction of
[wide.md](wide.md) and the separate stress argument of
[stress.md](stress.md). In particular a nonempty linear kernel at
several radii does not describe the true local behavior.

## Statement

Use the hypotheses, geometric parameters, gauge and pressure spacing of
[pressure.md](pressure.md), replacing its profile bound by
$$
 0\le\lambda=r\partial_r\log a_0(r^2/2)^2\le 63/100,\qquad
 \lambda\text{ nondecreasing}.
$$
Take a sufficiently small smooth neighborhood of the cylinder in the
scaled variables, as specified below. Take the outer selected level at
the unit boundary of this chart and the other at any positive smaller
normalized radius. The section boundary can be inside a larger filling.
Neither the separation nor the inner radius has a lower bound.

* **Version C.** Two nonconstant angular QS levels with the same
  helicity imply actual vertical rotation symmetry.
* **Version I.** The same holds with independent helicities if the
  inner helicity is outside the three lines of $D_p=(-p,1)$, that is,
  outside the primitive reductions of $(p,m(p+1))$, $p=1,2,3$.
  It also holds for **all** independent helicities under the size
  bound $\|U-R(t)y,Z\|_{C^{20}}\le C_0\sqrt\sigma$ for any fixed
  $C_0$, with sufficiently small neighborhood depending on $C_0$.
* If the limiting regular solution of (1) of [wide.md](wide.md)
  has $W(1)\ne0$ for some $p$, delete that $p$ from the exceptional
  list in the first part of version I. If all three are deleted,
  one outer QS torus alone forces rotation in the neighborhood.

Here $m$ can vary. The primitive pairs are given in the linking marking,
up to sign. The field and the supplied pressure levels inside the
chart are preserved. The analytic continuation statement of
pressure.md applies without change to a connected analytic extension.
The proof does not require that the field be analytic, or belong to a
branch. The theorem is local in the geometry and profile, with the
scalings and periodicity of the pressure chart. The profile and size
ranges include both single-torus pressure mechanisms of X148. They do
not include every closed-line equilibrium.

It suffices to exclude sequences converging smoothly to the seed and
violating these conclusions, by metrizability. Only finitely many
derivatives will be used. For a more economical bound for the smaller
profile range without monotonicity see pressure.md. The high orders in
the proof here are convenient for a finite induction, with no claim of
optimal regularity.

## 1. What changes in the one-circle estimate

Apply [estimate.md](estimate.md) at any fixed order $K\ge10$,
replacing the two anchors with those of the translation $B_+=(1,1)$
and all $D_p$, $1\le p\le3$, and their conjugates. The proof works
unchanged with the following two numerical changes.

* Outside the enlarged exceptional set, $C/j^2\le3/2$ whenever
  $j\ne0$ and $C=j(j-2n)/n^2\ge0$. Thus the same Robin coercivity
  holds since $3\Gamma/2<1$, $\Gamma=63/100$. For the three
  additional or retained negative modes the endpoint anchor removes
  the regular kernel. All the fixed mode arguments there apply
  without a simplicity or transversality condition on the profile.
* In recovery of derivatives the time $L^2$ norm of the curl
  perturbation is $\le\Gamma+o(1)$ instead of $1/2+o(1)$, still
  absorbable because $\sqrt2\,\Gamma<1$.

The proof with $l=2K+8$ in estimate.md imposes no upper bound on $K$
given sufficiently smooth convergence. Henceforth take
$K_{10}=16$, $K_{i-1}=2K_i+14$ for $2\le i\le10$.
For example all the induction uses fewer than $100000$ input
derivatives. The boundary functional and true-angle maps used here
are those of pressure §§1,4. For Taylor expansions through any of
the ten finite orders simply take the boundary target and profiles
smoothly close, taking the reflection extension of §4 through the
needed order. Into $C^6$ the true-angle map requires at most four
basic derivatives and one further derivative for each variation
of inversions and compositions, on top of the six. For the first
and second variations $K_{10}=16$ thus suffices. Higher variations
below are on the whole deviation controlled at $K_1$ or are
multilinear on factors of strictly lower index in the induction,
so the same count suffices.

Use the outer target line $\mathcal L$ and projection $\mathcal P$
as in pressure §2. Its primitive generator has nonzero time
component, since a time-independent target is constant by $S=\Pi F$
on the given circle. Write $E_*=(1-\mathcal P)X_*$ for the off-line
part of the unknown triple, set
$$
 \delta_p=|[y\cdot E_Y]_{-p,1}|_{r=1},\qquad
 \delta=\max_p\delta_p,\qquad
 b=\begin{cases}0&\text{QA outer},\\ \sigma&\text{otherwise}.\end{cases}
$$
The differential $L$ is taken at $\mathcal P X_*$ with bending
retained for QA, zero for the other lines. It preserves the cosets.
In the latter case a term of order $i$ in explicit bending, with
variation inputs of given cosets, lies in their sum shifted by
$m'[B_+]$, $|m'|\le i$. Indeed each bending factor uses a fixed
planar vector in the rotating frame, or a constant as in pressure
§2. The assertion for all orders follows by expanding the products,
smooth compositions and quotients there. In particular the factors
from $A$ and its angle derivatives have zero coset on the projected
background. The same rule holds for the map to true-angle signals
in pressure §4. To see it also for the centering and inverse maps,
differentiate their defining equations. Equivalently allow the bending
direction to rotate under the shifts, apply equivariance with this
extra vector input and evaluate derivatives at zero bending.
The constant shift $d$ of pressure (3) only occurs via its scalar
first component in $\sigma U_1$, so its generator has weight zero.

By projection, Taylor expansion and interpolation just as in pressure
(5), at every needed fixed order $K$ we have
$$
          \|E_*\|_{C^K}=O(\delta+b).                              \tag{1}
$$
Here interpolate the quadratic $C^{2K+13}$ remainder between $K$
and a fixed order $>3K+26$. As in pressure §2 the translation test
gives $b=o(\delta)$ for a non-QA outer torus, with $\delta>0$
eventually. For QA and $\delta=0$ the desired conclusion already
holds. With no active exceptional kernel the limit in (1) divided
by $\delta$ is impossible, proving the single-level assertion.
For the rest take $\delta>0$.

## 2. Lines with no doubled collision

Write square brackets for cosets. First suppose no
$2[D_p]\ne0$ equals $\pm[D_q]$ for $p\ne q$. Normalize (1) by
$\delta$ and take a subsequence. The limit is a nonzero sum of
$D_p$ modes and conjugates only, by the estimate, the anchor gauge
and the seed spectrum, as in pressure §2. Select any $p$ with
nonzero limiting coefficient. By the argument of pressure §3 the
projection to $\pm2[D_p]$ is $O(\delta^2)$ in $C^{16}$. Indeed
its anchors vanish. If bending is in those cosets first use the
bound $O(\delta^2+\sigma)$ there. In the limit divided by that
size all quadratic sources have time frequencies $0,\pm2$. Thus
the translation test gives $\sigma=o(\delta^2)$, as before.

The limiting coefficient in the **actual** index $2D_p$ is forced
by positive-time products $D_q+D_s$ with $q+s=2p$. If more than
one mode survives in the limit, select the least or greatest
surviving $p$. Then the only such product is $D_p+D_p$. At both
extremes the argument applies. At the level of the inner torus
all true-angle comparisons in pressure §4 apply, using $C^6$
in place of $C^1$. In particular the first and second signals
in the two chosen indices, divided by $\delta,\delta^2$, have
the limits computed by the pure rotating-frame problem in wide §1.
This uses that time means of the two pure terms are zero, and that
the actual prescribed outer target in the selected modes is zero.
We need not choose a limiting outer line here. Projection and
all Taylor bounds are uniform, the limit of the differential at
the reference point preserves each index separately, and composition
with the derivative of the small oscillatory target disappears.

## 3. All doubled collisions, including simultaneous Robin kernels

The collision slopes form a finite list. Use an outer generator
$(-a,b_0)$ with $b_0>0$ and $\gcd(a,b_0)=1$. The integer weight
of $(j,n)$ is $-b_0j-an$, so $w_p=b_0p-a$. The weights $w_p$
are distinct. A collision with $2w_p=\pm w_q\ne0$ requires
$$
  a/b_0\in\{-1,0,1,4/3,5/3,7/3,8/3,3,4,5\},
$$
by $a/b_0=(2p\mp q)/(2\mp1)$. Pass to a fixed one of these.
Put $M=\max |w_p|\le5$, $w_B=-b_0-a$ and, if $b>0$,
$k_B=\min(|w_B|,2M)$. Use the small parameter
$$
      u=\max\big(\{\delta_p^{1/|w_p|}:w_p\ne0\}
                       \cup\{b^{1/k_B}:b>0\}\big).
$$
Omit the bending entry for QA. Denote by $E_{\ge k}$ the sum of
projections of $E_*$ to weights of absolute value at least $k$.
These are bounded projections, being the identity minus finitely
many bounded projections. We claim
$$
          \|E_{\ge k}\|_{C^{K_k}}=O(u^k),\qquad 1\le k\le 2M .      \tag{2}
$$

For $k=1$ this is (1). For $k\ge2$ apply the estimate at $K_k$
to $L E_{\ge k}$. Each remaining anchor is $O(u^k)$. Expand the
projected residual jointly in $E_*$ and explicit bending through
degree $k-1$. The remainder is $O(u^k)$ in $C^{2K_k+10}$ by (1)
and $K_1\ge2K_k+13$. The linear bending term contributes only if
$|w_B|\ge k$, in which case $b\le u^k$. In terms of degree at least
two split $E_*$ into its exact signed weights below $k-1$ in absolute
value and the tail from $k-1$. A tail factor costs $O(u^{k-1})$
by induction and there is at least one other factor of order $u$.
For remaining products assign each factor the cost $|w|$ of its
weight, and each bending factor the cost $k_B$. To survive projection
the sum of costs must be at least $k$ by the shift rule of §1
(the cap $2M$ never hurts). By induction their norm is $O(u^k)$,
since $K_{k-1}\ge2K_k+13$. This proves (2).

Pass to limits of the normalized anchor magnitudes
$\delta_p/u^{|w_p|}$ for nonzero weights, and of $b/u^{k_B}$
when present. At least one limit is positive. Let $k_0$ be the
least cost with a positive limit. For each $k<k_0$ the left side
of (2) is $o(u^k)$ in one less derivative. To see this, use
induction in the same Taylor expansion through degree $k$.
All nonlinear terms of cost $k$ use lower-cost inputs, which
now vanish after division. One can separate exact weights below
$k$ and the tail at $k$ by (2), rather than cutting at $k-1$.
The linear bending term is zero or negligible and all anchors
of that tail are negligible. Compactness and the seed estimate
give the assertion. The same limit at $k_0$ consequently obeys
just the linear equations, with the possible direct bending forcing
if $k_B=k_0$. The translation test in pressure §2 excludes a
positive normalized bending limit there. This argument works even
if $|w_B|>2M$ since we used the whole tail. Thus $k_0\le M$ and
at least one anchor survives there. The limit at this order consists
only of the corresponding modes $D_p$ of absolute weight $k_0$
and conjugates. Larger weights disappear by (2).

Choose any surviving $p$. Project to $2w_p$ and divide by $u^{2k_0}$.
By (2) the variation in this weight remains bounded in $C^{16}$
or better. In the Taylor expansion through degree $2k_0$ all products
of cost less than $2k_0$ have the wrong weight, and all products of
greater cost vanish in the limit. A product of exactly that cost
involving a lower cost than $k_0$ has zero limit by the previous
paragraph. Therefore the only nonlinear contributions come from
two leading modes. A possible linear bending term at this order
has actual index $\pm B_+$ at the seed, not $2D_p$.
A linear anchor of weight $2w_p$ likewise has a different actual
index. Of the two leading modes the actual index $2D_p$ needs two
positive time frequencies and both weights equal to $w_p$. Since the
$w_q$ are distinct the only product is $D_p+D_p$.

This proves the same pure double limit as in §2, with scale
$u^{k_0}$ in place of $\delta$. The argument applies to the
true-angle map as well, using the shift rule and (2). More explicitly,
for an output weight of absolute value $k$ the linear term uses
just its projected input and has a limit after division by $u^k$.
For multilinear terms with inputs of cost at most $k-1$, use
$K_{k-1}\ge46$ when $k\le10$, enough for ten variations into $C^6$.
An input in the tail from $k$ in a nonlinear term gives $o(u^k)$
by a quadratic remainder with one factor in $C^{16}$, the other
tending to zero in all needed norms. One can first remove that
tail by the first differential and this remainder, then take the
higher Taylor expansion of the remaining inputs. For both pure
coefficients the unbent limiting signal in the labels equals
that in true angles by pressure §4.

## 4. Using the second torus

The first coefficient obtained in either §2 or §3 is a nonzero
multiple of $W$ in (1) of wide.md and vanishes at the outer
circle. This justifies deletion of all $p$ without such a kernel.
Suppose the inner line differs from the chosen $D_p$ along the
sequence. Then the actual coefficients of $D_p$ and $2D_p$
vanish there. The $C^6$ convergence of the divided first coefficient
excludes a limiting radius zero, since the regular first signal
starts with a nonzero coefficient of $r^p$ and the error is
$o(r^p)$ by Cartesian Taylor subtraction in angular index $-p$.
It also excludes a limiting radius one by $W'=-Ah\ne0$ at a
zero and a difference quotient. At two distinct positive limiting
radii we have both zero traces in (1) of wide.md. This contradicts
the exact signed obstruction there. The regularity of the double
correction at zero used in that obstruction follows from the
$C^6$ Cartesian bounds and angular index $-2p$.

Thus an asymmetric pair must use an inner line of a surviving
$D_p$ different from the outer line. In §2 both extreme surviving
$p$ must coincide and in §3 every surviving $p$ of least cost
must coincide. This proves version C and the first part of version I.
Under the stated size bound [stress.md](stress.md) forces both
lines to be QA, proving the remaining case of version I.
