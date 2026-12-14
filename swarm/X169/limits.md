# Closing the moving-radius gaps in the force-free spin chart

**CLAIM for review.** This strengthens [spin.md](spin.md) and
[double.md](double.md). The profile is force-free here, with no
pressure spacing assumed. The distinction between spatial and joint
analyticity is important.

## 1. Statement

Use the full-expansion hypotheses and periodic chart in spin §2,
with positive leading bending $\sigma/u\to b_*>0$, $\kappa=O(u)$,
and $u\downarrow0$ along physical parameters. Work in a fixed disk
about zero with the selected section curves in a compact subdisk of
its interior. Require no limit shape or size and no lower bound on
the separation. Use the one-turn product selection of
[93bf8dad](../../knowledge/graph/93bf8dad.md). The two circles of
labels of the selected tori are nested smooth Jordan curves bounding
disks in this chart.

* With **joint analyticity** in the parameter and the Cartesian
  chart variables through $u=0$, if either of the two selected levels
  is transverse along a sequence of pairs, the field is rotational
  for every sufficiently small member of the branch. In fact both
  tori in those pairs must be transverse QA for small parameters.
  This covers independent helicities. The field conclusion extends
  over a connected spatially analytic filling. The two selected
  tori inside the chart are preserved, without a claim for the
  other given labels at constant pressure.
* If both levels are resonant along a sequence, their section disks
  must collapse to the same **nonzero** point of the limiting disk
  after a subsequence. All leading oscillatory strength modes and
  their gradients vanish there. The leading first harmonic must
  have a real zero arc through that point. These are necessary
  conditions, not a pair construction. In particular if the
  enclosed disks are required to contain a label tending to zero,
  the pair theorem for jointly analytic branches has **no exception**.
* With full smooth expansions, for pairs of transverse levels all
  symmetry-breaking jets vanish in the gauge of spin §2, except
  possibly for one limiting radius positive and one going to zero
  faster than every power of $u$, with different helicities.
  No deduction from all jets to actual symmetry is made under just
  smooth dependence. Some leading-order arguments below need only
  the converging first variations of spin §1.

As in spin.md the analyticity assumption concerns the regular scaled
functions, not integer-valued $m$ as a function of a real variable.
The equations need only hold along the physical sequence. The
leading coefficient in a Taylor expansion is determined along such
a sequence. Write $F=(\log h)/(2\kappa)$ throughout this argument.

## 2. Fixed circles and the first signal

Impose the mean gauges in spin (4), taking a slightly smaller fixed
disk if necessary. The function $S=\Pi F$ tends to $|y|^2/2$ with
derivatives. By the Cartesian Hessian construction of pressure §4
use new labels $z$ near identity with
$$
                     S=S_{\min}+|z|^2/2 .
$$
This uses no angular change. Explicitly multiply the displacement
from the unique minimum by the positive square root of twice the
integrated Hessian with Taylor weight $1-t$ on the joining segment.
The change preserves smooth expansions and joint analyticity on
compact subdisks. All transverse curves are then exact circles,
since their time profiles are translates. The leading time harmonics
in these labels are the same as in spin §1 since the seed is
stationary. Write
$$
             g_u=F_1/u\longrightarrow f=P+\overline N ,
           \qquad N(0)=0,\quad P'(0)=b_*/2>0 .
$$
The limiting function is complex harmonic and nonconstant.
On each transverse circle $|g_u|$ is constant. For positive limiting
radius this constant is bounded away from zero by harmonic uniqueness.
The spacing inequality in spin (3) makes the limiting phase weakly
monotone in its winding sense, with nonzero winding by nonconstancy.
For two distinct positive limiting radii use double.md to conclude
$f=P'(0)z$ and both windings one.

### Merging positive radii

If both transverse radii tend to the same positive $R$, then
$|f|$ and $r\partial_r|f|$ are constant on $r=R$.
Indeed subtract the angular mean of $|g_u|^2$ at every radius.
The resulting function vanishes at both radii and converges in
$C^1$, so its limiting first radial derivative also vanishes there.
This needs no rate on the separation.

Here is a one-circle lemma. Scale to $R=1$ and $|f|=1$ there.
Conjugate if necessary so $f=e^{i\varphi}$ with $\omega=\varphi'\ge0$
on the circle. Put $\partial_r f=(c+i d)f$ there. The constant
$c$ is strictly positive by the positive Fourier energy
$\langle\Re(\bar f\partial_r f)\rangle=\sum |j||f_j|^2$.
The polar derivative identities give
$$
    2zP'=(c+\omega+i d)f,\qquad
    c^2-4z^2 P'N'=(\omega+i d)^2 .                                 \tag{1}
$$
The holomorphic left side of the second equation avoids
$(-\infty,0]$ in the open disk. If constant this is immediate
from its value at zero. Otherwise its boundary meets that ray at
only finitely many values, since $\omega$ is analytic and not
identically zero. For every other negative value the winding of
the boundary square around it is zero: add a small positive real
constant to $\omega$ before squaring, which avoids the ray and
leaves the winding unchanged. The argument principle, then openness
at any exceptional preimage, gives the assertion including zero.

The principal square root therefore exists inside and has boundary
value $\omega+i d$ where $\omega>0$. The quotient of $2zP'$ by
$c$ plus this root is bounded holomorphic, with radial boundary
values $f$ almost everywhere. Its negative Fourier coefficients
vanish by dominated convergence, so $N=0$ in this orientation.
Now (1) gives $\omega=c$ and $d=0$. Thus $f$ is a monomial.
The original nonzero holomorphic derivative at zero excludes
conjugation and forces $f=P'(0)z$ in the original scale.

### A transverse circle tending to zero

Let its radius be $r\to0$. On this circle $g_u$ has oscillation
at least $c_0 r$ since its first positive angular coefficient
divided by $r$ tends to $P'(0)$. Hence it is nowhere zero there.
Its phase winding cannot be zero. Indeed in that case spin (3)
bounds the phase oscillation by $O(\kappa r)$: the covector $b$
in the scaled disk is uniformly bounded, its evaluation on the
angular vector is $O(r)$, and the spacing angle is increasing by
$2\pi$. The modulus is bounded, a contradiction. It follows that
$f(0)=0$ and $g_u(0)=O(r)$, since the image is within $O(r)$ of
$g_u(0)$ and must wind. Take limits after division by $r$ on the
circle. The resulting trigonometric polynomial
$$
      c_*+P'(0)e^{is}+\overline{N'(0)}e^{-is}
$$
has constant modulus and nonzero positive first coefficient. Its
second and first squared-modulus coefficients show $N'(0)=c_*=0$.
Thus $g_u(0)=o(r)$, and the winding is one.

Put $v=r^2$. For $k\ge1$ use the Cartesian Taylor expansion at the
centre of the $k$-th angular coefficient of $|g_u|^2$ divided by
$r^k$. It is
$$
       0=c_k(u)+v b_k(u)+O_k(v^2),                                 \tag{2}
$$
where $c_k,b_k$ are the $z^k,z^{k+1}\bar z$ coefficients respectively.
The error is uniform by smooth convergence for each fixed $k$.
In the limit $c_k(0)=0$ for all $k$, so $PN=0$ by the purely
holomorphic terms in the product. Thus $f=P$ is holomorphic.
Write $P=\sum_{j\ge1}p_j z^j$. Then $b_k(0)=\bar p_1 p_{k+1}$.
For two shrinking circles the same divided expression vanishes
at both squared radii. Its derivative in $v$ converges continuously
down to zero by Cartesian Taylor expansion through $k+4$ derivatives,
so $b_k(0)=0$ and $P=p_1 z$.

## 3. A single shrinking circle with a positive outer radius

In this case the leading holomorphic $P$ has constant positive
modulus on the outer limiting circle. If its winding there is one,
the maximum principle applied to $P/z$ and its reciprocal gives
$P=p_1z$. This already covers common helicities since the line
period and the fundamental time harmonic on both tori are the
same as in spin §1.

Suppose instead $P$ is nonlinear. It must have a zero $z_*\ne0$
inside the outer circle: otherwise $P/z$ is again zero-free there
with constant modulus on the circle. Pick $k$ with $p_{k+1}\ne0$.
In the jointly analytic case (2) implies $c_k(u)$ has a finite
nonzero Taylor leading term, since it is analytic and its ratio
to $v$ has a nonzero limit. The same holds with smooth expansions
if $v$ is bounded below by a power of $u$ along a subsequence.
Thus
$$
                           v\sim C u^j,\qquad C>0,\quad j\ge1 .
$$
All $c_l$ for $l\ge1$ have zero coefficients through order $j-1$,
and coefficient $-C\bar p_1 p_{l+1}$ at order $j$. Also
$c_0(u)=|g_u(0)|^2=o(v)$, so its coefficients through $j$ vanish.

We explain the holomorphy domains needed to compare these Taylor
coefficients. Every coefficient of $g_u$ in $u$ complexifies from
$z,\bar z$ to the full bidisk of independent variables $z,w$ of
modulus less than the original common disk radius, up to any fixed
small loss of radius. This assertion **does not** require a uniform
complex extension of the actual perturbed fields all the way there.
Before centering, prove it inductively for the coefficients of
$Y=R(-t)U-y$, $Z$ in the mean gauge. At each order the unknown
terms satisfy the linearized bulk equations from spin §1,
$$
       \operatorname{div}Y_j=f_j,\qquad
       \nabla V_j+(T+2J)Y_j=g_j^*,\qquad V_j=Z_j+Jy\cdot Y_j .
$$
Here the right sides already extend by induction, and time means
of these unknowns are zero. Curl and $T^{-1}Q$ first give the
curl of $Y_j$, then the spatial Laplacians of $Y_j,V_j$ as in
double §4 with $2i$ replaced by $T$. Integrate each right side
of a Laplace equation once in each variable using
$\Delta=4\partial_z\partial_w$. The remainder is harmonic on the
real disk and hence a sum of holomorphic functions of the two
separate variables on the bidisk. This works smoothly in time on
each smaller bidisk by the ordinary circle series on an intermediate
radius. The analytic operations giving $F$ at fixed Taylor order
preserve the assertion. The centre and coordinate changes do too:
at fixed order use evaluation at zero, differentiation, integration
along radial segments and finite Taylor products at the identity,
also for the inverse change. This proves the assertion.

Restrict these bidisk coefficients to $w=0$. At order zero the two
factors in $|g_u|^2$ there are $P(z)$ and zero. The coefficients of
the product vanish through $j-1$, so the second factor itself has
zero coefficients through $j-1$ by cancellation of the nonzero
holomorphic function $P$. Denote its order-$j$ coefficient by $N_j$.
The order-$j$ product identity above becomes
$$
          P(z) N_j(z)=C\left(|p_1|^2-\bar p_1 P(z)/z\right).
$$
At $z=z_*$ this is impossible. Thus the leading signal is linear,
with only the stated flat-radius caveat in the smooth case.

## 4. Higher jets with arbitrary moving radii

In all the cases with $f=p_1 z$, every other first-order time mode
is equivariant. On a positive limiting circle this follows from the
translated profile as in spin §1. On a shrinking circle use the
following more uniform comparison. For each fixed $n\ge2$ write
$$
        F_n/u=\beta_{n,u}\,g_u^n
$$
on the selected circle, using a separate scalar for each radius.
These scalars are bounded, also when the radius tends to zero.
Indeed divide the angular coefficient of index $n$ by $r^n$.
The left side stays bounded by Taylor subtraction. The divided
coefficient of $g_u^n$ tends to $p_1^n$ by the same subtraction
and convergence in $C^n$. For any other angular index $j$, divide
by $r^{|j|}$ to see that the leading harmonic $f_n$ has no index
except $j=n$, since any one of its angular coefficients is a
constant times $r^{|j|}$. Thus the first variations are equivariant
by spin (2) and that gauge.

As in spin §2 suppose the first nonequivariant order is $l\ge2$.
In the original gauge the new nonequivariant strength modes $d_n$
are harmonic with no index $j=n$, and no nonequivariant mean arises
at this order. The centering by $S$ in §2 does not change these
first nonequivariant coefficients, because the coordinate change is
equivariant through this order. Write
$d_1=\sum_j A_j r^{|j|}e^{ijs}$. For $k\ge1$ the index $k$ of
$|g_u|^2$, divided by $u^{l-1}r^k$, converges to
$$
                     \bar p_1 A_{1+k} r^2+p_1\bar A_{1-k} .
$$
The convergence is $C^1$ in $v=r^2$ on the full radial interval,
by the Taylor subtraction used after (2). The divided coefficient
is zero at the two selected radii. Two distinct limit points or a
double zero at a common limit force this affine polynomial to vanish,
also when the limit is zero. Hence $d_1=0$. Finally on either
selected circle compare each $j\ne n$ in the preceding translated
profile identity, now divided by $u^{l-1}r^{|j|}$. Its right side
tends to zero by boundedness of the scalar and equivariance of
$g_u$ through this order. The left side tends to the coefficient
of $r^{|j|}$ in $d_n$. Thus all these modes vanish, contradicting
the first symmetry-breaking order by spin (2). The symmetry
conclusions now follow as in spin §2. The limiting winding is one
also at merging and shrinking radii, so the marked helicity is QA.

## 5. Resonant curves and possible mixtures

A resonant curve annihilates $g_u$ and all other nonzero time
harmonics. For any nonconstant real projection $H$ of the limit
$f$, the supremum of $|H|$ on the enclosed disk tends to zero by
uniform convergence on the boundary and the harmonic maximum
principle. No sequence of points of the resonant curves can tend
to a regular point of $H=0$. Indeed at such a point the corresponding
real projection of $g_u$ has a unique local graph of zeros across
a fixed rectangle, by $C^1$ convergence. A smooth closed curve of
its zeros entering the smaller rectangle must contain this graph
across it, by local openness in the graph and closedness. One
fixed side point of the graph is then inside the Jordan disk,
contradicting the preceding supremum bound since both side points
can be chosen with $H$ bounded away from zero.
The critical points of a nonconstant real harmonic function are
isolated. In a compact subdisk only finitely many occur, so by
connectedness and a subsequence the curves shrink to a single
point, as do their interiors. The same argument for every projection,
or the implicit function argument at the limiting point, shows
that all leading time harmonics and their gradients vanish there.
It cannot be zero since $P'(0)\ne0$. Thus a resonant outer curve
cannot contain a transverse inner one, since all transverse curves
enclose the centred origin.

For jointly analytic data a collapsing resonant curve also needs
a real zero arc of the complex harmonic $f$ through the collapse
point. Here are details. Take two real projections $H,J$ giving
$f$, with $H$ nonconstant. Near the point the zero set of $H$
is the union of finitely many real analytic arcs, since a local
holomorphic change in the real plane makes $H$ the real part of
a power. Its complexification has just the complexifications of
those arcs as its branches, by factorization of that homogeneous
polynomial in the two complexified Cartesian variables. If none
is a zero arc of $J$, the common complex zero is therefore isolated.

An isolated common complex zero cannot acquire such curves in this
jointly analytic perturbation. Choose real linear axes $x,y$ for
which $H(0,y)$ has finite zero order at the point now called zero.
In a small complex $y$ disk and for all $x$ in a sufficiently small
complex disk this gives a fixed number of roots, counted with
multiplicities, with none on the $y$ rim. This persists for the
perturbed first projection, using the common holomorphic extension
near this one point. The product of the second projection at those
roots is holomorphic in $x$ and converges to the unperturbed product.
Indeed its power sums are given by integrating powers of the
second projection times the logarithmic $y$ derivative of the first
around the rim, and the elementary symmetric functions follow by
Newton's identities. At a fixed small $x\ne0$ the unperturbed product
is nonzero by isolation. Thus for small perturbations it cannot
vanish on an interval, as required by any small real closed common
zero curve.

Finally if a transverse outer circle has positive limiting radius,
$|f|$ has a strictly positive constant there, and a real zero arc of
$f$ in its interior is impossible. Such an arc continues through
every interior zero of the chosen real harmonic $H$ along its
analytic branches on which the second projection vanishes identically.
Its closure cannot hit that boundary. In a compact interior subdisk
there are only finitely many critical points of $H$, with finitely
many arcs through each and no endpoints of a common arc by real
analyticity. A nonempty compact such zero graph would contain a
loop: at regular points it is locally an arc, at vertices its
valency is even, and compactness gives a finite graph by a finite
cover by these local descriptions. A simple loop would make $H$
zero on the interior by harmonicity. This contradiction excludes
a resonant inner circle. If the outer transverse radius shrinks,
§5 already excludes the mixture by the nonzero collapse point.
This proves all the assertions.
