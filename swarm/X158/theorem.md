# The first transport cannot be cubic

**Theorem T (CLAIM, internal checks).** In the smooth real disk
test of [the brief](BRIEF.md), suppose $k>0$, $n\ne0$ is constant
and the first two degrees of $\beta$ are particular. Keep one fixed
choice of real profiles, with the mean of $\beta$ removed. Use the
ten necessary rows through level six and the Riccati equation, with
the actual transported reconstruction. Then **both** cubic harmonics
vanish. The quartic harmonics vanish too, and $k,\tau,\sigma$ are
constant. This holds on an arbitrary real open arc, with no symmetry
or closure assumption. Neither phase of any of the four harmonics is
prescribed, and $p_\psi(0)$ may have any value.

In fact the index-three cubic is excluded through level five alone,
even when the other cubic is allowed. Index one has exactly one
moving P5 geometry up to phase and reflection. This [sharpness
example](sharpness.md) fails every spatial closure test by a nonzero
projected displacement. Thus **level five excludes active cubic
transport on a closed axis**, while the full local conclusion uses
level six.

## Review guide

This theorem and its P5 refinement are self-contained within the
following five notes and their stated prior results. They do not
depend on the work on first or second degree in this lane.

|Question|Argument|Exact checks|
|---|---|---|
|Which equations change at P5?|§1 below|[transport](brief/transport.txt)|
|Can the lower data be transcendental?|[A](algebraicity.md)|[mixed](check_mixed.txt), [secondary](secondary.txt), [replay](audit.txt)|
|Which algebraic data require a test?|[L](places.md)|[pole identities](logarithmic.txt)|
|Which of the two candidates reach P6?|[C](conics.md)|[elimination](conic_cert.txt), [disk curl](curl_check.txt)|
|Is P5 enough for a closed axis?|[S](sharpness.md)|[Sturm and real intervals](survivor.txt), [all 70 coefficients](point_check.txt), [frame](closure.txt)|

For all ten checks and a comparison with the archived output,
run `bash swarm/X158/replay.sh cubic` from the repository root.
The [replay record](replay_cubic.txt) gives SHA-256 digests
after removing elapsed times and peak memory. To run the
checks individually use the following commands.

~~~sh
export SW_MEM_GB=2 SW_THREADS=1 PYTHONDONTWRITEBYTECODE=1
swarm/sw run X158 swarm/X158/brief/transport.py --compare || exit 3
for f in check_mixed secondary audit logarithmic conic_cert curl_check survivor point_check closure
do
    swarm/sw run X158 swarm/X158/$f.py || exit 3
done
~~~

Use the conventions and recurrence of
[the disk equations](../X152/axis.md#1-necessary-rows-directly-from-the-embedding)
specified in the brief. Equivalently these are the
[X28 recurrence](../X28/higher_order_reduction.md) with zero
transform derivatives and the homogeneous solutions retained.
Throughout use
$$
 L=D\log k,\qquad X=-n\sigma,\qquad p=L+X,\qquad
 T=\tau-I_2+n/k^2,\qquad G=p^2+T^2 .
$$
Thus $T$ is the **shifted** variable of X151. The residuals
$(N,A,B)=(C_{43},C_{42},Q_4)$ in this proof are the *particular*
ones. They equal the reduced rows of X151 on a solution of
$Q_2=C_{32}=Q_3=0$.

## 1. The change to level five

Let $x,y$ denote disk variables here. Write the cubic difference as
$$
 (x^2+y^2)(a_1 x+b_1 y)+a_3(x^3-3xy^2)+b_3(3x^2y-y^3).
$$
The two vectors satisfy $D(a_m+ib_m)=imn(a_m+ib_m)$.
No earlier row or shape through the provisional degree-four shape
changes. The new contribution to the degree-three compatibility
polynomial before fixing its $x^2y$ coefficient is
$\partial_\theta\Delta\beta_3/5$. Indeed in the radial pairing
the change is $-(x^2+y^2)\Delta\beta_3$, and the operation
$E_\theta-\partial_\theta E_r/5$ cancels the still undetermined
tangent term. In increasing powers of $y$ the changes are
$$
 5(\delta c_0,\delta c_1,\delta c_2,\delta c_3)=
 (b_1+3b_3,-a_1-9a_3,b_1-9b_3,3a_3-a_1).
$$
The free $x^4$ binormal component changes by
$5\delta c_1/(12nk)$ to cancel the second coefficient. Its
contribution to $Q_4$ is $D\delta c_1-2p\delta c_1$. Therefore
$$
 5(\delta N,\delta A,\delta B)=
 (3a_3-a_1, b_1-9b_3, 2p(a_1+9a_3)+4n(b_1+9b_3)).
 \tag{1}
$$
See also the [exact free jet check](brief/transport.py) and
[output](brief/transport.txt). For the solution in question
$$
 N=(a_1-3a_3)/5,\qquad DN=nA,\qquad
 nB+p(3nN+DA)-5n^2A-D^2A=0.
 \tag{2}
$$
Consequently $N$ is a real finite Fourier polynomial. If any cubic
pair is active then $N$ is nonconstant by independence of the four
exponentials. Let $u=e^{ins}$. Every oscillator is a Laurent
polynomial in $u$. Possible quartic terms have no effect on (1).
We do **not** use the particular degree-four or degree-five shape
in the forced level-six rows.

## 2. A constant-curvature arc

Suppose $k$ is constant and $X$ moves. Restrict to $DX\ne0$ and
apply the [X85 constant-curvature proof](../X85/constant_curvature.md)
through its subsection on poles of $T$. This gives $T$ algebraic over
$\mathbb C(X)$ from the unchanged $Q_2,C_{32}$ only, including
the case $T\equiv0$. At every pole of $X$ it proves $DX\sim X^2$.
If a pair is active, $N$ in (2) makes $u$ algebraic over this field
and we take a common finite cover. At any such pole $D\log u=in$
excludes a zero or pole of $u$, since a nonzero Puiseux exponent in
$X$ would give a nonzero leading multiple of $DX/X\sim X$.
Thus (1) changes $Q_4$ by $O(X)$ there. This leaves intact the only
P5 use in X85, its weight-ten $Q_4$ limit for bounded $T$. The conic
argument and its contradiction use only unchanged lower rows.
Finally, constant $X$ forces constant $T$ by Riccati. Then $N$ is
constant, excluding any pair.

## 3. A moving-curvature arc

Assume a cubic pair active and restrict to $Dk\ne0$. If $G=0$
identically there then $p=T=0$ by reality. Riccati gives
$k''=-n^2 k+n^2/k^3$ and
$k^2=a+\sqrt{a^2-1}\cos(2n(s-s_0))$ for $a>1$.
Hence the particular $N$ is analytic and $\pi/|n|$-periodic by
continuing the positive root and the axis data in this formula.
But the right hand side of (2) changes sign over that shift.

Otherwise restrict to $G>0$. The lower polar vector field of
[X153](../X153/theorem.md) is unchanged. This gives analyticity
on the selected subarc from the ordinary differential equation.
By [Theorem A](algebraicity.md), the lower state is algebraic over
$\mathbb C(k)$. By (2) the same is true of $u$ and all the
oscillators. In particular $k$ is algebraic over $\mathbb C(u)$
by transcendence degree one.

Now [Lemma L](places.md) gives only two explicit geometries, with
just one cubic pair on either. [Lemma C](conics.md) excludes the
index-three geometry already through P5. The index-one geometry is
excluded by adding $C_{52}$ with the fully forced reconstruction.
This contradicts activation on the original smooth arc because
each nonzero transported pair has constant positive magnitude.

**Dependencies.** The proof uses the recurrence in the brief and
the reviewed results of X85, X151 and X153. The pilot with X152's
meridian exporter checks (1) but is optional. The algebraic argument
uses ideas also found in X152, with a new reduction of $C_{42}$, the
direct comparison (5) of L and a separate Cartesian elimination on
the conics. It requires none of X152's theorems. Alternatively, in
the rational setting of the brief, $u$ and $e^{is/g}$ are algebraic
over one another. Thus [X152 Theorem J](../X152/global.md) also
finishes the P6 argument immediately after Theorem A. The
[review of X152](../X152/REVIEW.md) accepted the parallel
denominator reduction and the Laurent-residual result in that
setting. The level-five classification and the pole comparison
in [Theorem A, §4](algebraicity.md#4-the-fast-point-and-the-two-fourier-extremes)
are separate contributions here.

## 4. From the local test to a Euclidean axis

With the cubic absent, [X151 Proposition R](../X151/quartic.md)
applies to the **actual** ten rows, with both degree-four
oscillators allowed. It gives their vanishing and constancy of
$k,\tau,\sigma$. This use of R is after the exclusion of the cubic.

For the smooth angular filling of Question 1, take a definite
transverse Hessian as in the brief, one fixed primitive phase, varying
strength on every regular torus and nonconstant pressure somewhere.
[X151's mode argument](../X151/applications.md) supplies the disk and
the admissible harmonics. At denominator three the first two degrees
are necessarily particular, and Theorem T applies. At denominator
one it applies if the first two degrees are particular. More generally
it applies whenever those two degrees are particular on a constant
nonzero rational plateau. Combined with X151 this leaves only
denominators one and two with a lower activation on this definite
nonzero-speed branch. [X159's separate accepted
result](../X159/REVIEW.md) rules out first activation at degree
two as well. Thus only the degree-one pair at denominator one
requires any further obstruction in this branch.

For constant $k,\tau$ the vector $\tau\mathbf t+k\mathbf b$,
with unit tangent $\mathbf t$ and Frenet binormal $\mathbf b$,
is constant. Its pairing with the total displacement is $\tau$
times the full length, so closure gives $\tau=0$. The resulting
positive constant curvature plane curve is a circle, traversed once
by embeddedness. Thus [X154](../X154/circle.md) and
[X155](../X155/continuation.md#5-consequence-for-question-1)
give actual local and global rotation of the field and the given
leaves in the stated angular problem. This conclusion uses no
analyticity of the physical field.
