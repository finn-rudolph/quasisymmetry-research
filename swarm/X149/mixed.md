# Circular loops with an algebraic background

**CLAIM, written proof for review.** This is a second route to
the loop-only conclusion of [loops.md](loops.md), using the
primitive rows in all dimensions. It adds an arbitrary regular
algebraic background **field**, which need not have an algebraic
potential.

Suppose the nonvanishing tangent vacuum field on the filled
solid has the form $B=B_0+B_1$ near its boundary, with

* $B_0$ vacuum, given on an open patch by regular real algebraic
  formulas in Cartesian coordinates, and
* $B_1$ a nonzero field from finitely many exterior circular
  filament loops, optionally plus finitely many toroidal Laplace
  harmonics about exterior circles as in [loops.md §9](loops.md).

Here regular algebraic formulas may use analytic implicit algebraic
systems with nonsingular Jacobian. For example $B_0$ can include
point multipoles or a straight-line azimuthal vacuum. Assume at
least one actual loop has nonzero coefficient after combining
duplicates. We allow different axes and locations. Then the same
nonconstant QP trace is impossible.

For pure current loops, nonzero coefficients give a nonzero
$B_1$ irrespective of the positions. For instance continue the
field away from the circles to a point of one loop not on another.
The local azimuthal vector potential integral in
[toroidal.md §3](toroidal.md) diverges logarithmically there by
comparison with $\int_0^1 (\rho^2+t^2)^{-1/2}dt$ at meridian
distance $\rho$ from the circle. A bounded curl of this
axisymmetric azimuthal potential would bound both meridional
derivatives of $R A_\phi$, impossible. The other loops have bounded
fields there. For the optional harmonic additions we simply require
$B_1$ nonzero as a field.

## 1. A primitive algebraic on the arc

Use §§1–2 of [loops.md](loops.md), including the notation
$K,E,E^+,p,\mathfrak h,\mathfrak h^+$ and its dimension
identity (1). Work on an open patch with $B_1\ne0$. If it
vanished on an open surface patch, its local harmonic potential
would have constant Cauchy data there with zero normal derivative.
Uniqueness by continuation would make the field identically zero.
All formulas for $B_0$ and its derivatives use only a finite
algebraic extension of the Cartesian coordinates and the regular
chain rules. Adjoin those quantities to $K$. In particular the
one-form $\beta_0=B_0\cdot d\mathbf x$ is closed as an algebraic
differential in this field, by the ambient curl equation, since
its differentiated regular formulas obey the same chain rules.

Let $H_1\in E^+$ be the sum of the physical loop primitive entries
plus the additional toroidal harmonic potentials. On the arc we
have the **identity of algebraic differentials**
$$
                       dH_1+\beta_0=0 .                      \tag{1}
$$
Indeed the left side annihilates $X=d/ds$ by constancy of
$\chi$. Modulo the augmented matrix forms the differential space
has dimension one. Thus it is a combination of those forms,
with constant coefficients since it is closed, by contracting
the differentiated relation with $X$ as in
[separated.md §3](separated.md). The joint Lie algebra
$\mathfrak h^+$ is perfect by [toroidal.md §§1–3](toroidal.md),
since all circle arguments vary on the arc and the additional
top blocks are also surjective. Every such closed combination
vanishes, proving (1).

It follows already that $H_1$ is algebraic over $K$, since
its relative differential vanishes over $K$. If $p=3$, the
argument of [loops.md §3 and §9](loops.md) gives full freedom
of all primitive rows over $E$. More precisely the distinct
current loops have independent simple projections and the bottom
kernel has dimension twice their number, by the meridian integral
in that proof. The dimension identity then gives this same
transcendence degree of $E^+$ over $E$. Thus the primitive entries
are algebraically independent over $E$, whereas $H_1$ includes at
least one with a nonzero constant coefficient. This excludes $p=3$.

## 2. Form of the primitive when factors can be correlated

We show that along the arc
$$
                 H_1=\lambda(M)+c                           \tag{2}
$$
with a homogeneous linear form $\lambda$ in the free representative
entries, algebraic coefficients over $K$, and real constant $c$.
We also need that this representation differentiates correctly
on an algebraic coordinate surface. The following construction
gives both properties.

Use (2) of [loops.md](loops.md) to express
$M_i=T_i M_j C_i^{-1}$ for top group representative $j$.
Within each group put $S_i=P_i C_i$ for every primitive row.
After right multiplication by $C_i$ the corresponding bottom
matrix form is
$$
          dS_i-b_i T_i M_j-S_i\Theta_j .
$$
The kernel of $\mathfrak h^+\to\mathfrak h$ is invariant under
independent right actions of the simple factors on their row
copies. It splits over the groups, and in each group is a
sum of copies of the standard row placed in some constant
subspace of the row indices. Explicitly, acting by the diagonal
generator twice isolates the group; acting by it once separates
the two columns by its eigenvalues $1,-1$, and the two root
matrices identify the two column subspaces. Thus a constant
invertible mixing of the row indices within each group puts
the kernel in a subset of whole rows, called free rows here.

For every remaining row $S$, with corresponding coefficient row
$b$ the same combination of the $b_i T_i$, we have
$$
                  dS-bM_j-S\Theta_j=r\Theta_j
$$
with a constant row $r$. Indeed its Lie algebra coordinate is a
linear function of the independent top factors, vanishing on
the kernel. The bracket argument with the diagonal generator
in [loops.md §3](loops.md) proves exactly this form.
Consequently
$$
      S=Y M_j-r,\qquad dY=b-Y A_j\,dx_j,                    \tag{3}
$$
so $Y$ is algebraic over $K$. By dimension identity (1) of
[loops.md](loops.md), the transcendence degree of $E^+$ over
$E$ equals the number of free row entries. Since (3) accounts
for all other rows up to algebraic extension, those free entries
are algebraically independent over $E$ and its algebraic extensions.
They cannot occur in $H_1$ by §1. This proves (2), adding the
algebraic coordinate quantities to $K$ when needed.

When $p=2$, let $Q=0$ be the irreducible algebraic surface of
the arc. On a regular patch read all these algebraic coefficients
on their chosen local branches, as justified in
[loops.md §5](loops.md). There the actual matrices have
$dM_j=A_jM_j dx_j$ as analytic functions on the patch.
Identities (3) and the intertwiner equations hold on the
coordinate surface as algebraic differential identities. Thus
differentiation of $\lambda(M)+c$ on that patch gives the
restriction of $B_1\cdot d\mathbf x$. To see this directly,
terms $Y M_j-r$ differentiate to $bM_j$ by (3). The free rows
have cancelled with constant coefficients already, and the
terms from the extra harmonics are the ordinary derivatives
of their scalar potentials. In particular if $\lambda$ is
identically the zero linear form, $B_1$ is normal to $Q=0$.
In this case (1) gives $\beta_0=0$ on the coordinate surface
as well, since $H_1=c$ in the germ field and differentials of
$K$ inject into those of $E^+$.

## 3. A linear constraint on the response

Use the product of determinant hypersurfaces of
[loops.md §4](loops.md). Its representatives have transcendence
degree $3N+1-p$ over $K$ by the dimension identity. Let
$B_1=L(M)$ be the corresponding homogeneous linear map. The
constraint
$$
                    |B_0+L(M)|^2=F_0                        \tag{4}
$$
is nontrivial, since $L$ is nonzero and the leading squared
norm cannot be a sum of determinants by positivity, as in
[loops.md §4](loops.md). This excludes $p=1$.

For $p=2$ only a single irreducible equation holds among the
representatives, in the height-one-prime sense of that proof.
By §2 the case $\lambda=0$ as a form already gives normality
of $B$ to the coordinate surface. Otherwise, adjoining
$H_1$ to $K$ is algebraic, and
$$
                     \lambda(M)=h,\qquad h=H_1-c,
$$
is the unique equation of degree one up to scale.
Indeed the determinant product ring is factorial with
multiplicative degrees by [loops.md §4](loops.md). A nonconstant
linear element is irreducible, hence generates the prime in
question. In particular (4) modulo the determinant equations
is divisible by $\lambda-h$. Comparing the quadratic terms in
the free entries gives
$$
                 |L(M)|^2=\lambda(M)\,l(M)+
                                      \sum d_j\det M_j      \tag{5}
$$
with a linear form $l$. The identity can be taken over the real
coordinate field with $h$ adjoined, since it is a consistent
linear system for the unknown coefficients.

All $d_j$ vanish. Indeed on the entries of any one block, a
nonzero $d_j\det M_j$ is negative definite on a two-dimensional
subspace. Intersecting it with $\ker\lambda$ leaves a nonzero
vector, contradicting nonnegativity of the left side of (5).
Thus $L$ vanishes on $\ker\lambda$ and $L(M)=v\lambda(M)$
for an algebraic coordinate vector $v$. As $B_1\ne0$ on the
arc, $h\ne0$. It follows in particular that the **observed**
$B=B_0+vh$ is algebraic over the Cartesian coordinate germs.

## 4. Normality and conclusion

If the observed $B$ is not normal to the coordinate surface,
shrink the arc near a generic point of nonnormality. Its tangent
is determined by
$$
   \nabla Q\cdot X\mathbf x=0,\qquad
   B\cdot X\mathbf x=0,\qquad Xs=1 ,
$$
where $s$ is a Cartesian coordinate serving as parameter.
Thus $X\mathbf x$ belongs to the algebraic coordinate field.
The derivation $X$ preserves this field by algebraic
differentiation. Along the arc the derivative of the expression
$\lambda(M)$ is a homogeneous linear form $l_1(M)$ over that
field, using $X M_j=A_j M_j Xx_j$. Since $l_1(M)=Xh$,
uniqueness of the degree-one relation gives the identity
of linear forms
$$
                       l_1=(Xh/h)\lambda .
$$
Consequently for every independent constant right change $U_j$
of the representative matrices,
$X(\lambda(M U)/h)=0$, since the same derivative formula holds
for the changed matrices. Thus $\lambda(M U)/h$ is a real
constant on the arc. Once more the unique linear relation
forces $\lambda(M U)$ proportional to $\lambda(M)$ as forms in
the free entries, impossible under arbitrary independent
$SL_2$ right changes by [loops.md §5](loops.md).
This proves normality.

We have shown $p=2$ and normality on every arc of the chosen
patch. The analytic polynomial family and eikonal argument of
[loops.md §§6–7](loops.md) now forces straight field lines,
the desired contradiction.

The proof leaves arbitrary analytic backgrounds open. In
particular algebraicity here is required of the additional field
in the ambient variables, an assumption different from specifying
its values just on a selected surface.

## 5. Variant with no current-loop primitives

If $B_1$ instead consists of a nonzero sum of the differentiated
toroidal harmonics alone, the same conclusion holds provided
$B_0$ is smooth vacuum on the solid and the toroidal potentials
are single valued along a representative of its generator.
For example one can choose this curve off the finitely many
coordinate axes and exterior source circles, and use the
ordinary integer angular harmonics in [toroidal.md §2](toroidal.md).

Indeed the top matrix analysis alone applies. In (2) the
potential already has the linear form with $c=0$, and §§2–4
are unchanged with no bottom rows. In §1, $p=3$ would imply
$B_0$ has an algebraic potential germ in the free spatial
variables. To see this, $H_1$ on the arc is algebraic over
$K$ and satisfies (1). When the three coordinates are independent,
(1) is the ordinary ambient differential identity for a local
algebraic branch, by injectivity of differentials and the
regular-branch argument in [loops.md §5](loops.md). Thus
$-H_1$ on this branch is the required potential germ for
$B_0$. The nonzero polynomial equation on the germ continues
along any path in the solid by analyticity of $B_0$. Repeating
a loop based at a generic point can therefore give only finitely
many values of the potential at that point, forcing zero
additive period. But the total field has nonzero period and
the toroidal potentials give none, impossible. This variant
also explains why an assumption of some nonzero matrix-dependent
part is important. With only a general algebraic field and no
such part, the positive quadratic response in §3 is unavailable.
