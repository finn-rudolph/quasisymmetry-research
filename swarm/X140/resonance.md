# A finite normal derivative test at one resonant vacuum torus

X140, R21. CLAIM pending review. This is a consequence for Question 2
that does **not** require the long degenerate-axis argument. It also
applies to the resonant version of Question 2.b. In this file a torus
need have no prescribed filling, no surrounding invariant tori and no
choice of label.

The [stronger test with arbitrary shear](resonance4.md) gives order
four in condition 3 below, using the long mixed-quadratic exclusion.

Let $B$ be a smooth nonvanishing Euclidean vacuum field on a connected
open neighbourhood of a smooth compact embedded invariant torus $S$.
Put
$$
 F=|B|^2,\quad G=B(F),\quad H=B(G),\qquad
 \mathcal T=\det(\nabla F,\nabla G,\nabla H).
$$
Assume $F$ nonconstant on $S$ and $G=0$ there. This includes every
resonant selection of [continuation.md §1](continuation.md). Write
$O_S(j)$ for vanishing to order at least $j$ in a smooth local defining
coordinate of $S$, equivalently all normal Taylor coefficients of
degrees $0,\dots,j-1$ zero along it.

**Theorem.** Each of the following conditions forces $B=c\nabla\phi$
about a line, throughout the connected vacuum region.

1. $G=O_S(3)$.
2. $\mathcal T=O_S(4)$ and the linear magnetic return about the
   regular closed lines of $F|_S$ is identity. This includes finite
   return on a filled solid, or zero first shear in the coordinates
   of a supplied filling.
3. $\mathcal T=O_S(5)$, without a return hypothesis.

In particular on any nonsymmetric example the triple product must
have a nonzero normal derivative of some order from one to four
somewhere on $S$. A single resonant torus with $\mathcal T\equiv0$
on an open set is impossible in such a field. Condition 1 includes
two derivatives of $G$ beyond the resonant surface equation.
None of these tests excludes an arbitrary isolated resonant torus.

Conditions 1 and 2 use the binormal moment and circle argument. The
extra case for 3 uses the existing level-five theorem for real data
at $h_F=0$, with a formal profile. No assumption of an actual normalized
witness off the torus is made.

## 1. A regular band ending at a critical line

Let $Y=B/F$ and measure time in its parameter $t$. Thus
$\mathcal L_Y B^\flat=0$ since $B^\flat$ is closed and $B^\flat(Y)=1$.
Pick a regular value of $F|_S$ in its range by Sard and a component of
that level. It is a circle tangent to $B$. Flow this circle up the
gradient of $F|_S$ divided by its squared norm, until reaching the
supremum of the interval on which the whole circle flows regularly.
These circles sweep out an open annulus $A$ of regular points and
are magnetic trajectories because $G=0$ on $S$. Their positive
potential periods are all the same $L$, the integral of $B^\flat$
on homologous circles. The endpoint value is finite by compactness.
Some sequence from the band tends to a critical point of $F|_S$.
Indeed a uniform positive lower bound for the gradient near the
endpoint would extend the regular flow by compactness.

The time-$L$ map of $Y$ fixes $A$, hence also its closure. At the
limiting point we have a closed embedded magnetic line, possibly
traversed more than once in time $L$. It lies in the closure of $A$
and consists of critical points of $F|_S$ because this function is
preserved by the flow on $S$.

About a regular line take a small potential section through it,
$B^\flat=d\chi$, $\chi=0$ locally. The time-$L$ map $P$ returns this
section locally to itself because it preserves $B^\flat$ and fixes the
base point. It preserves $\omega=\iota_B dV|_{\chi=0}$ as in (1) of
continuation.md, and fixes the section arc in $A$ pointwise. The same
return is defined at the limiting line. One may equally use the
derivative of the time map modulo the tangent direction, canonically
identified with the section derivative. Changes of starting point
conjugate these derivatives. In particular continuity applies up to
the limiting line.

## 2. Third-order vanishing of $G$ on the band suffices

Suppose just that $G=O_S(3)$ along $A$. First the linear returns are
identity there. Indeed at a section point the differential of
$F\circ P-F$ vanishes by integrating $Y(F)=G/F$ to time $L$. The
area-preserving derivative fixes the tangent to the arc and preserves
a covector nonzero on the tangent, namely the section differential
of $F$. These two facts force identity. By continuity the return at
the limiting line also has identity derivative for time $L$.

Scale to unit strength on the limiting line. There $dG=0$ and
$G=O(\delta^3)$ in transverse distance $\delta$. Furthermore, at
every point of this line **every** Taylor term of $G$ in coordinates
adapted to $S$ has at least three factors of a local defining coordinate
of $S$. Indeed the first three normal coefficients vanish on the open
band, so all their tangential derivatives vanish on its closure.
In particular the first nonzero transverse homogeneous term, if any,
is divisible by the cube of the defining differential on the normal
plane. This last assertion concerns the Taylor series at a point and
allows a smooth nonanalytic $S$.

By [moment.md §§2–3](moment.md), $dG=0$ gives nowhere zero curvature,
$dF=2k e_1^\flat$ in the Frenet frame and (15). At a critical point of
$F|_S$ the normal to $S$ is therefore $e_1$ up to sign. The only
possible cubic of $G$ in the physical normal coordinates $a,b$ is a
multiple of $a^3$. Thus $D_{k e_2}\Delta G=0$, since all tangential
slots of $D^3G$ vanish by $D^2G=0$ along the orbit. The moment (14)
and the trace in that proof imply constant $S_{\rm mom}$ and $E$,
where $S_{\rm mom}$ denotes the quantity called $S$ in moment.md.
The linear return of (15) is a shear, and even if only a positive
power is identity it must be identity. We obtain (16), so this line
is a round circle.

If the potential differed from its azimuthal reference, (17) would
give a nonzero homogeneous planar harmonic leading term of $G$ at
some point of the circle. Such a polynomial has only simple real
nodal lines, contradicting divisibility by the cube of a real linear
form. This proves condition 1, with global continuation as in
moment.md §5.

## 3. Periodic coordinates to finite order

Work about a regular line in $A$. Use coordinates $r,\theta$ on
the section with $r=0$ on the arc and $\omega=dr\wedge d\theta$.
They exist by integrating a positive density. A supplied filling
would give exact coordinates with
$Y=\partial_t+\delta(r)\partial_\theta$ on the cover of period $L$,
where $\delta=\iota(r)-\iota(0)$ in the units of continuation.md.
Here we need only a finite-order substitute.

There is an autonomous area-preserving section field
$$
 Z=\sum_{m=1}^4
    \left(r^m a_m(\theta)\partial_\theta-
       \frac{r^{m+1}a_m'(\theta)}{m+1}\partial_r\right)            \tag{70}
$$
whose time-$L$ map agrees with $P$ through degree four in $r$
(in the radial component even through degree five).
To prove this, $P$ fixes $r=0$ pointwise, with radial derivative
one in its first component by area. Inductively compose $P$ on the
right by the inverse time-$L$ map of the previously chosen terms.
The residual map is
$$
 (r+r^{m+1}b(\theta)+O(r^{m+2}),
              \theta+r^m a(\theta)+O(r^{m+1})) .
$$
The determinant condition at order $m$ gives $(m+1)b+a'=0$.
Adding $a_m=a/L$ to (70) therefore matches the next two coefficients.
Indeed each summand of index $j$ acting as a derivation raises
radial order by at least $j$. In the time-map expansion on $\theta$
or $r$ every term containing both the new summand and at least one
other field has order beyond the indicated coefficients. This
expansion is just Taylor's formula on finite jets, since the derivation
is nilpotent modulo higher radial orders.

With $\varphi_t$ the flow of $Z$, parametrize physical points by
flowing $\varphi_{-t}(r,\theta)$ under $Y$ for time $t$. Then exactly
$$
 Y=\partial_t+Z,\quad FdV=dt\wedge dr\wedge d\theta,\quad
 W=F(F_rG_\theta-F_\theta G_r).
$$
The coefficients through order four of $F$ in $r$ are $L$-periodic
in $t$. The seam replaces $\varphi_{-t}$ by
$P\varphi_{-L}\varphi_{-t}$, which has those same jets. All these
statements are local along the line, using bounded time intervals
as needed. The coefficients have periodic derivatives too, by the
same seam on an overlap.

## 4. Detecting time dependence by the triple product

Write $F_0=F|_{r=0}$, $b=F_0'(\theta)\ne0$ on the regular arc. At
fixed $(r,\theta)$ use subscript $t$ for the partial derivative.
Suppose $Z^\theta$ starts at order $m$ or higher, $Z^r=O(r^{m+1})$
and $F$ is time independent through order $m-1$. With $F_m$ its
coefficient of $r^m$, put $u=(F_m)_t+a_m b$. Then
$$
 G=r^m F_0 u+O(r^{m+1}),\qquad
 H=r^m F_0^2 u_t+O(r^{m+1}).
$$
In coordinates $(r,\theta,t)$ the coefficient of $r^{2m-1}$ in
the Jacobian of $(F,G,H)$ is
$$
                  -m b F_0^3(u u_{tt}-u_t^2).                    \tag{71}
$$
The physical triple product differs from this Jacobian by the
nonzero factor $F$. If (71) vanishes, $u$ is constant in $t$.
Indeed on a nonzero interval $u_t/u$ is constant. The resulting
real exponential cannot end at a finite zero and must be constant
by periodicity. Thus $(F_m)_t=0$ by its zero mean.

For condition 2 use $m=1$ with $a_1=0$ by the linear return. This
gives $(F_1)_t=0$. Then $m=2$ gives $(F_2)_t=0$ and
$G_2=F_0 a_2 b$ independent of $t$. In fact $a_2=0$ on the arc.
Otherwise on the corresponding closed line $dG=0$ and
$\Delta G=2 F_0 a_2 b|\nabla r|^2$ has strict sign throughout one
period. After unit-strength normalization this contradicts
$\Delta G=8 E'$ along the orbit from moment.md §2, which requires
only $dG=0$. Hence $G=O_S(3)$ on the band, and §2 applies.

## 5. A nonzero shear would give forbidden formal data

Assume condition 3. By §4 it suffices to exclude a point with
$a_1\ne0$. Work on an arc where $a_1b\ne0$. Formula (71) with
$m=1$ again gives $(F_1)_t=0$. If $2\le j\le4$ and the coefficients
of lower degree are time independent, the coefficient of $r^j$ in
the Jacobian is
$$
                   -F_0^3 a_1 b^2\, (F_j)_{ttt}.                 \tag{72}
$$
Indeed the time-dependent terms first enter $G,H$ in degree $j$
as $F_0(F_j)_t,F_0^2(F_j)_{tt}$. The lower degree terms of $G,H$
start in orders one and two respectively. Thus in the time column
only $H_t$ contributes at degree $j$, with cofactor $-b F_0a_1 b$.
Condition 3 and periodicity now give time independence through degree
four by induction.

Let $f_*$ be this Taylor polynomial in $r$ and form
$$
 g_*=f_* Z f_*,\qquad h_*=f_* Zg_*,\qquad
 w_*=f_*\frac{\partial(f_*,g_*)}{\partial(r,\theta)} .
$$
The map $(f_*,g_*)$ is invertible locally, since
$w_*(0,\theta)=-F_0^2 a_1 b^2\ne0$. Express $h_*,w_*$ as
$h(f_*,g_*),w(f_*,g_*)$. The profile relation
$$
           h_G=G(\log |w|)_F+h(\log |w|)_G
$$
holds exactly, since $f_*(\partial_t+Z)$ has zero divergence in
$dt\wedge dr\wedge d\theta/f_*$, which in $(t,f_*,g_*)$ has density
$1/w_*$ with its sign. Also $h_*=O(r^2)$, so $h_F=0$ on the line.
For the physical field the errors are
$$
         H-h(F,G)=O(r^5),\qquad W-w(F,G)=O(r^4).                   \tag{73}
$$
Indeed $\partial_t+Z$ preserves radial orders and the Jacobian loses
at most one. These errors give the corresponding orders in transverse
distance along the entire closed line. Rescaling $B$ by a positive
constant to unit strength there preserves these orders and the
profile relation, by scaling $F,G,H,W$ in degrees $2,3,4,6$.

For precision, here is the use of the **exact ACCEPTED** level-five
results, the algebraic part of the composition for [568b700f].
One needs only the Taylor series of the smooth $h,w$ just obtained.

* [M145 Theorem (H)](../M145/hierarchy.md), [review](../M145/REVIEW.md)
  applies to a harmonic potential with formal profiles. Its level-five
  hypotheses are precisely (73) through degrees four and three,
  $w_0\ne0$, the profile relation and nonzero curvature. The last
  follows from $W\ne0$ and constant strength on the line. Thus one
  has (L2) and all rows, with no actual symmetry assumed.
* Use the chart and composition of
  [M147 §§4–7](../M147/composition.tex), [review verdict 8](../M147/REVIEW.md).
  If the quadrupole is identically zero use [8af2d63b]. Otherwise
  on a nonzero arc the quotient coordinates satisfy the Laurent
  field and fixed-profile rows [d25aee00]. The Zariski closure of
  the analytic orbit is irreducible and invariant, since restriction
  to the arc has prime kernel stable under differentiation. Dimension
  at least two is excluded by [30ee138c] at $h_F=0$, dimension one
  gives constant Frenet data by [c398917b] including this sign,
  and dimension zero gives the same data directly. The curvature,
  torsion and Frenet quadrupole thus extend as constants along the
  whole orbit by analyticity.
* As at the end of [flat.md §2](flat.md), closure then gives zero
  torsion, and (L2) yields $h_F=|g/K|^2>0$ since
  $4\operatorname{Im}(\bar K g)=w_0\ne0$. This contradicts $h_F=0$.

This proves condition 3. In particular the only step using the
existing large level-five theorem is the nonzero-shear case. In
the periodic setting the full ambient identity also has the short
proof in [single.md](single.md).
