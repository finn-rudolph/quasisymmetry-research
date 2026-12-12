# X147 · Brief writer's notes

**Closest work.** Graph 796115d9 and 2e5d241d, [X72 §8](../X72/lane/result.md),
use axial strength in the vacuum webs. X146 studies their individual tori.
X144 seeks a different force-free construction. [X141 §8](../X141/proof.md)
settles resonant angular §2 in vacuum. X142, X143 and X145 concern other
families. [S5 lines 409–460](../../rounds/R21/strategy/strategy.tex#L409)
propose a single-level obstruction for a reconstructed Beltrami field.

**New.** Identify the actual field of [the Letter](https://arxiv.org/pdf/2611.31603#page=2)
and check the exclusion, including E1. Extend to other choices of flux tori.

## First test by hand · CLAIM conditional on (4)

Here is a way to rule out **all constant intervals of $q$**. Write
$k=|\lambda|$, $K=K(m_g)$, $K_c=K(1-m_g)$, $c=\bar\mu$,
$Z'(\tau)=\mu(\tau)-c$, $Z(0)=0$. Use the S5 phases
$F'=\ell-c$, $G'=c-\nu$ of the Letter, with $F(K)=G(K)=0$.
Write $r=(F^{-1})'$, $p=(G^{-1})'$ on the real branches through $K$,
$d=-F(R_0)$, $e=-G(S_0)$ and

$$
W(x)=\tfrac12\sum_{\pm}\big[r(x\pm d)+p(x\pm e)\big].
$$

Then $r,p$ are even by reflection about $K$. On the real line $p$ is
periodic and $r>0$ decays as $O(x^{-2})$ since $F$ maps $(0,2K)$ onto
$\mathbb R$ with simple poles at both ends. The extension beyond focal
values here concerns scalar functions alone.

Put $M/(2\sqrt{ab})=\cosh L$, $L=k(Z-h)$, absorbing constants and signs
into real $h$ and the even cosh. Put $t=\psi/(4ab)$. Up to fixed factors
(4) has numerator the circle average of
$W(k^{-1}\arcsin u)/\sqrt{1-u^2}$, $u=\sqrt t\sin\sigma$, and denominator
$\int_0^{4K_c}(\cosh^2 L-t)^{-1/2}\,d\tau$.
Constancy on any interval extends to zero by analyticity. The coefficient
of $t^n$ on each side contains the same $\binom{2n}{n}/4^n$
from averaging or binomial expansion. Cancel it, sum and set $u=\sin(kx)$.
For $|kx|<\pi/2$ this gives, with a positive constant $C$,

$$
W(x)=C\int_0^{4K_c}\tfrac12\sum_{\pm}\operatorname{sech}(L\pm ikx)\,d\tau.
$$

Take $x\to x_0+iy$ from the left, $x_0=\pi/(2k)$, $y$ small.
The real part of $\operatorname{sech}(v+i(\pi/2-\epsilon))$ is
$\cosh v\sin\epsilon/(\sinh^2v+\sin^2\epsilon)$, tending to $\pi\delta_0(v)$.
At $y=0$, positivity and finiteness force $|h|<Z_*=\max Z$ since an
endpoint gives a quadratic extremum and divergence. Near any such inner
value $w$, the density of $Z$ is proportional to $r(iw)+p(iw)$.
Indeed $F(K+it)=iZ(t)$ and $G(K+it)=iZ(K_c-t)$ by the Jacobi shifts,
which invert the two branches, with reflection for negative $w$.
Taking real parts at small $y$, then setting $z=iy$, gives a germ

$$
W(x_0+z)+W(x_0-z)
=C'\sum_{\pm}[r(z\pm ih)+p(z\pm ih)].
$$

For the continuation to all real $z$, the inverse derivatives should be
holomorphic on $|\Im z|<Z_*$. Both primitives have real periods
(the vertical period vanishes by the shifts), zero residues and critical
values of imaginary part $\pm Z_*$ by the same shifts and degree two
of $\ell,\nu$ on their period tori. Continue the inverse ODE on each compact
torus. The imaginary part of the primitive excludes critical points and
its poles are equilibria of the inverse ODE. Near real infinity the
simple-pole inverses retain the $O(z^{-2})$ derivative bound on shifted lines.

Thus the periodic part of the identity tends to zero at real infinity and
vanishes separately. Fourier transform the $r$ part, shifting contours
by $\pm ih$. Normalize at frequency zero where $\widehat r(0)=2K$.
Near zero one obtains
$\cos(x_0\xi)\cos(d\xi)=\cosh(h\xi)$, impossible for small nonzero $\xi$.

**Likely failure point.** Verify the periods from the field. The Letter
defers the derivation. In the hand argument check the strip continuation
and the boundary density independently. An isolated $q=1$ level alone
cannot justify changing the foliation on a neighborhood.

**Recommendation.** Launch S5-8, adding the test for other fillings.
Nonconstant analytic $q$ would supply dense irrational levels throughout
the regular tube, making a single-level exclusion useful for the physical
field in §2, 2.a and 2.b. The result would leave other fields and any
extension beyond the controlled tube open.
