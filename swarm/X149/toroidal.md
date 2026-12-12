# Toroidal harmonics and circular loop corrections

**CLAIM, written proof for review.** Use the setting and nonzero
azimuth coefficient $c$ of [separated.md](separated.md). The
conclusion there survives any finite combination of the following
further ingredients in the correction $H$.

* Toroidal Laplace harmonics, with either radial branch, about
  arbitrary circles.
* Scalar potentials of fields of circular current loops of arbitrary
  position, orientation and strength outside the solid.
* The same order-zero Bessel systems as there, now evaluated also
  at distinct arguments, such as distances from different axes.

Only regularity on an open patch is needed for the formulas. All
field hypotheses on the solid remain in force. This result needs
the explicit nonzero $c\,d\phi$ term. A device with only circular
loops and no such background is not covered by this statement.
We also give a variant for general plane waves in §5.

## 1. Why multiple arguments can be used together

We use the proof on an analytic level arc in
[separated.md §§2–5](separated.md). The key improvement is that
the fundamental matrices need no joint algebraic independence.
For a system $M'=A(u)M$ at a single nonconstant analytic argument
$u$ on the arc, take the forms
$\Theta=M^{-1}(dM-A(u)M\,du)$ there, as before. Suppose the
matrix entries are independent subject only to the prescribed
determinant in $\mathbb C(u)$, and $M$ is two by two.
Then the projection of these forms on that single factor gives
all of $\mathfrak{sl}_2$ on derivations of the complexified
field of germs, by extending derivations with $\dot u=0$ as in
[separated.md §4](separated.md). Other matrix entries may change
in that extension. At constant argument the forms are zero.
The Bessel factors with separate arguments have exactly this
property by [finite.md §2](finite.md) and the individual system
argument of [separated.md §4](separated.md).

Here and below a constant linear relation means coefficients in
$\mathbb C$. Include any finite collection of matrix forms
satisfying $d\Theta=-\Theta\wedge\Theta$ and annihilating the
arc derivation $X$. Their joint values on all field derivations
span the scalar extension of a **constant Lie subalgebra**
$\mathfrak h$ of the product of matrix algebras. Indeed choose
an independent subset of their entries as differential forms.
Each remaining entry is a combination with constant coefficients,
by differentiating the relation and contracting with $X$ as in
[separated.md §3](separated.md). This proves the constant-space
statement by duality. If a constant functional kills that space,
differentiate its relation once more, now on arbitrary pairs of
derivations. The matrix equations show it kills every commutator
of joint values. This proves the Lie subalgebra statement.
More generally a constant combination of entries which is a
closed one-form must annihilate $[\mathfrak h,\mathfrak h]$.

For a product of the above $\mathfrak{sl}_2$ factors the joint
subalgebra is perfect, meaning it equals its commutator algebra.
In fact its projection to each nonconstant factor is surjective.
The simple Lie algebra argument in [finite.md §2](finite.md)
shows it is a product of copies of $\mathfrak{sl}_2$, possibly
with diagonal identifications (remove a correlated factor and
induct). Thus every closed constant combination of the forms
vanishes. This replaces §4 of [separated.md](separated.md).
The other steps there, including the chain rules and residue
argument, still apply. We next verify the factors needed here.

## 2. Toroidal Laplace harmonics

Take the cylindrical coordinates $(R,\phi,z)$ of the individual
circle, centered at its center with axis normal to its plane,
and let $a$ denote its radius. These local cylindrical coordinates
need not be those of the background term. Put
$$
 x=\frac{R^2+z^2+a^2}{2aR}>1,\qquad
 u=\frac{x}{\sqrt{x^2-1}}=\cosh\eta ,\qquad
 \cos\xi=\frac{R^2+z^2-a^2}{2aR\sqrt{x^2-1}},\qquad
 \sin\xi=\frac{z}{R\sqrt{x^2-1}} .
$$
Use a regular patch away from the axis and the circle.
For $D=\cosh\eta-\cos\xi$ one has
$R=a\sinh\eta/D$, $z=a\sin\xi/D$. The metric scale factors
are $a/D,a/D,a\sinh\eta/D$ in $\eta,\xi,\phi$.
Substitution of the separated potential
$\sqrt D\,p(u)e^{i l\xi+i j\phi}$ with integer $l,j$ into
the Laplacian gives, after removing the nonzero common factor,
$$
   (u^2-1)p''+2u p'-
            \left(l^2-\tfrac14+\frac{j^2}{u^2-1}\right)p=0 .   \tag{1}
$$
The exponential factors here are algebraic. With $j=0$ take the
fundamental matrix with rows $p,p'$, with two independent columns.
The determinant is a nonzero constant divided by $u^2-1$.
All integer orders are obtained by applying
$(u^2-1)^{|j|/2}\partial_u^{|j|}$ to the order-zero solutions,
as follows by differentiation of (1). No nonzero solution at
order zero is a polynomial, by comparing its leading degree to
$l^2-1/4$. Thus these two columns generate the full solution
space also at order $|j|$.

For this order-zero system the differential Galois group is
$SL_2$. To see it directly, at each of $u=1,-1$ there is
one analytic solution with value one. For example at $1$ its
coefficients $b_s$ in $u-1$ obey
$$
  2(s+1)^2 b_{s+1}=(l^2-1/4-s(s+1))b_s .
$$
The second solution by reduction of order contains a nonzero
logarithm since $1/((u^2-1)p^2)$ has a simple pole. Thus
monodromy at each end is nontrivial unipotent. The two fixed
lines are distinct when connected through $(-1,1)$. Otherwise
there would be a solution regular at both endpoints. Integrating
the equation $((u^2-1)p')'=(l^2-1/4)p$ against $u^s$ and
integrating by parts twice gives
$$
 (l^2-1/4-s(s+1))\int_{-1}^1 u^s p
            =-s(s-1)\int_{-1}^1 u^{s-2}p
$$
with right side zero at $s=0,1$. All the moments would vanish,
impossible by polynomial approximation. Two such unipotents
give $SL_2$ as in [finite.md §2](finite.md), and the matrix
entries are therefore independent subject to their determinant.
The proof applies at either argument $u$ or $x$.

## 3. Circular loop fields

In the individual coordinates of §2, consider the poloidal vacuum
field with flux $\Psi=\sqrt R\,p(x)$ and one-form
$$
        \beta_p=R^{-1}(-\Psi_z\,dR+\Psi_R\,dz),
        \qquad ((x^2-1)p')'=\tfrac34 p .                   \tag{2}
$$
It is divergence free, and closed since
$\Psi_{RR}-\Psi_R/R+\Psi_{zz}=0$ by
$|\nabla x|^2=(x^2-1)/R^2$, $\Delta_{R,z}x=2x/R^2$.
The scalar equation in (2) is the order-zero equation of §2 for
$l=1$.

This includes the field of a circular current loop. Indeed the
usual line-integral vector potential, up to a constant strength,
is $\oint dy/|\mathbf x-y|$ along the circle. Its components
are harmonic off the circle and its divergence vanishes by
integration along the closed source. By the elementary integral
in cylindrical coordinates it is azimuthal with component
$$
    A_\phi=a\int_0^{2\pi}
       \frac{\cos\theta\,d\theta}
       {\sqrt{R^2+z^2+a^2-2aR\cos\theta}} .
$$
Its curl has (2) with
$\Psi=R A_\phi=\sqrt R\sqrt{a/2}
   \int_0^{2\pi}\cos\theta\,(x-\cos\theta)^{-1/2}d\theta$.
The vacuum equation for the curl gives the displayed scalar
equation. This derivation is local off the circle.

Include local primitives of $\beta_p$ for both solution columns.
With $M$ the order-zero matrix at $x$ and $P$ the row of the two
primitives, write $\beta_p$ as a row $B$ of algebraic one-forms
times the column $(p,p')^T$. Then
$$
 \mathcal M=\begin{pmatrix}M&0\\ P&1\end{pmatrix},\qquad
 \mathcal A=\begin{pmatrix}A(x)\,dx&0\\ B&0\end{pmatrix},
 \qquad
 \Theta=\mathcal M^{-1}(d\mathcal M-\mathcal A\mathcal M).
$$
Here $A(x)$ is the order-zero companion matrix in (2).
The connection is flat, $d\mathcal A=\mathcal A\wedge\mathcal A$.
In the bottom row this follows from closedness in (2) for both
independent solutions, equivalently $dB=B\wedge A(x)dx$.
It is an identity in the algebraic variables $R,z$ and therefore
also holds after restriction to the germ field. The forms have
$d\Theta=-\Theta\wedge\Theta$ and annihilate $X$, since the
local primitives have precisely the indicated derivatives.
They implement the chain rules for $P$ in [separated.md §3](separated.md).
The matrix has top block $\Theta_0=M^{-1}(dM-A(x)M\,dx)$
and bottom row $dP-BM-P\Theta_0$ in its first two columns.

For all nonconstant $x$ factors, the joint Lie algebra of §1,
now including these augmented matrices, is still perfect.
Its image after dropping the bottom rows is semisimple, a product
of simple diagonal factors as above. Its kernel is a submodule
of a sum of the standard two-dimensional dual modules for those
factors, because the bracket acts on bottom rows by right
multiplication up to sign. Each summand is nontrivial and
irreducible under the image. Thus the kernel equals its brackets
with the joint Lie algebra. Explicitly the sum of the submodules
generated by acting on the kernel is a submodule of the kernel.
Its quotient in the kernel would be a trivial module, which cannot
be a composition factor of the direct sum of these nontrivial
irreducibles. Together with perfectness of the image this proves
the claim.

## 4. The constant-argument exception

If a particular loop has $x$ constant on the chosen arc, its
top matrix forms vanish. The remaining entries $dP-BM$ are closed
there as algebraic differential forms in the germ field. They
have zero residues. To check this write
$$
     R=a x+b\cos\theta,\qquad z=b\sin\theta,
                      \qquad b=a\sqrt{x^2-1}.
$$
This parametrizes the meridional circle at fixed $x$. If both
coordinates are constant the assertion is immediate. Otherwise
$\zeta=e^{i\theta}$ is algebraic in these coordinates, and
$$
      \beta_p=\frac{b}{R^{3/2}}
         \left(\tfrac12 p\cos\theta+\tfrac b a p'\right)
                         \frac{d\zeta}{i\zeta}.
$$
The values $p,p'$ are now constants. On the double cover
$\sqrt R$ of the $\zeta$ sphere, the simple zeros of $R$ give
at worst double poles with zero residue (use $\sqrt R$ as
parameter and the remaining factors are even in it after removing
the leading power). At $0,\infty$ the differential is regular
in the square-root coordinate. No other poles occur. Pullback
to the germ field therefore has zero divisorial residues. Indeed
near a general point of a divisor one may use a transverse
curve and substitute the local meromorphic expansion into the
differential, whose polar part on the source curve is exact.
The term $dP$ is also exact.

Now apply [separated.md §§3–5](separated.md). Put the
constant-argument rows of this section among the closed forms.
The nonconstant matrix terms disappear by perfectness. The
additional closed forms have zero residues, so the same residue
comparison gives the same helical obstruction. This finishes
the proof. It does not require the loops or toroidal harmonics
to share a center or to be algebraically independent of each other.

## 5. Additional plane waves when there is a reflection section

If there is a meridional half-plane about the background line
meeting $S$ in a closed curve along which $B$ is purely azimuthal,
one can further allow finitely many trigonometric factors of
arbitrary linear phases $v_j\cdot\mathbf x$. This includes
harmonic plane waves in the reflection search. The same residue
argument gives
$$
         d_S(\phi+v\cdot\mathbf x)=\lambda\,d_S\chi
$$
for one fixed vector $v$ in the countable rational span of the
$v_j$, using Baire and analytic continuation as before. Along
the specified curve $\chi$ is constant by tangency of the curve
to the half-plane, and $\lambda$ is constant by closedness.
The orthonormal azimuthal component $B_\phi$ is a nonzero
constant there by QP. Evaluation on $e_\phi$, which is tangent
to $S$ there, gives $1/R+v\cdot e_\phi=\lambda B_\phi$.
This would make $R$ constant on the closed planar curve,
impossible.
