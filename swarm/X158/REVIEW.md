# X158 referee report · 13 December 2026

Reviewed the lane at `6178d50` including the repair at `2110b4d`.
This is a repository lane in the notation of [the brief](BRIEF.md).

## Important

**ACCEPTED.** The answer to the brief is **no**. At denominator three
there is already no active cubic on a real P5 arc. With degrees one
and two particular, even allowing the two cubic pairs together, P5
leaves just one active geometry up to phase and reflection. It has
index one and nonzero axial pressure derivative. Its
spatial displacement has an invariant component of magnitude greater
than $1.3275$ per period. The actual $C_{52}$ eliminates it locally.

**Lift the hold on Z** in [the inbox](INBOX.md) and
[result.md](result.md#additional-work-on-earlier-transport). I get the
corrected value $st\to-15$ and an independent full-rank test directly
from the Cartesian disk equations. The entire bounded-tilt surface
theorem is **ACCEPTED**. With a first pair, a surface must have a pole
of $X$ at *every* place above generic $k$ over either clock end.
This leaves the all-poles alternative. I have used no first-pair
exclusion from X161 or synthesis from X162. No accepted graph fact
needs withdrawal.

## Verdicts

### Scope and conventions

Use the [forced disk equations](../X152/axis.md) in Euclidean space,
$s=g\varphi_B$, $D=d/ds$, one fixed primitive phase, $B_0=\eta=1$,
$I_0=0$, $k>0$, constant $n=w/g\ne0$, zero transform derivatives,
one common collection of real profiles including arbitrary $p_\psi(0)$,
flux mean fixed. Use both phases with
$D(a_{jm}+i b_{jm})=imn(a_{jm}+i b_{jm})$. On a rational plateau
$w=p_*/q$ in lowest terms the positive disk indices are
$m\le j$, $j-m$ even, $q\mid m$. A particular degree has zero
homogeneous addition after this gauge. No reflection ansatz.

Write $K=k^2$, $X=-n\sigma$, $L=D\log k$, $p=L+X$,
$T=\tau-I_2+n/K$, $G=p^2+T^2$. Thus $p$ is a velocity variable.
P4 uses Riccati and $Q_2,C_{32},Q_3$. P5 adds $C_{42},C_{43},Q_4$.
P6 adds $C_{52},C_{53},C_{54},Q_5$. Each row is an identity with
the reconstructed shapes. The local cubic result admits all the listed
oscillators even without imposing a rational period. A below concerns
the more general particular lower system of X153.

For I and the surface theorem I use [X152 R](../X152/theorem.md)
with level at least six, definite smooth disk and nonzero linear
variation, a constant nonzero rational plateau and a **real Taylor
germ**. Dimension means transcendence degree over $\mathbb C$ of
the differential field of $k,\sigma,\tau,u=\exp(is/g)$ at that germ.
Finite clock covers do not change it. Places, image closures, curves
and sections in those arguments are complex algebraic. There is no
assumption of complex analyticity of the original smooth field.

### Transport, pilot and T · ACCEPTED

I checked [the pilot](BRIEF_NOTES.md), [transport](brief/transport.txt)
and [T](theorem.md). If degrees one and two are particular, write
$(N,A,B)$ for the particular $(C_{43},C_{42},Q_4)$. In the radial
pairing the cubic change is $-(x^2+y^2)\Delta\beta_3$, so cancellation
of the tangent in the compatibility equation leaves
$\partial_\theta\Delta\beta_3/5$. Its four coefficients times five
are $(b_1+3b_3,-a_1-9a_3,b_1-9b_3,3a_3-a_1)$ in ascending $y$.
The $x^4$ pivot is $-12nk/5$. Including the response of that component
gives $3n\delta c_0+(D-2p)\delta c_1$ for the change in $Q_4$.
Consequently
$$
5\Delta(N,A,B)=(3a_3-a_1,b_1-9b_3,2p(a_1+9a_3)+4n(b_1+9b_3)).
$$
The first three rows survive unchanged. The forced last three are
equivalent to
$$
 DN=nA,\quad (D^2+n^2)(D^2+9n^2)N=0,\quad
 nB+p(3nN+DA)-5n^2A-D^2A=0 .
$$
Indeed $a_1=5(9N+DA/n)/8$, $a_3=5(N+DA/n)/24$ and
$b_m=-Da_m/(mn)$ give the converse. For index three alone require
$DA=-9nN$, $B=6pN-4nA$ with $DN=nA$. Any activation makes $N$
nonconstant. The controls in the pilot are valid with the stated lower
constants fixed. In particular at $n=2\omega$ the two $C$ rows of
[X85](../X85/level5_structure.md) give $b=d=U=0$ and
$a=-5V/(48n)$ in the pilot's difference variables. The inverse-$K$
term of $5\Delta Q_4$ is $48n^2a+nV=-4nV$. The real tangent-pole
control uses only the growth of the particular $C_{42}$ against a
bounded oscillation. These controls alone do not classify changed
lower constants.

On a constant-$k$ arc with $X$ moving, [X85](../X85/constant_curvature.md)
gets algebraic $T$ and $DX\sim X^2$ at an $X$ pole using unchanged
equations. The active exponential is algebraic there by the formula
for $N$. At any nonzero order its logarithmic derivative would diverge.
It is therefore a unit, changing $Q_4$ by only $O(X)$ against the
weight-ten test. The remaining conic tests use lower equations. If $X$
is constant, Riccati fixes $T$ and constant $N$ rules out activation.

On a moving subarc with $G=0$, reality gives $p=T=0$ and
$k''=-n^2 k+n^2/k^3$. The positive solution and the particular
residual continue with period $\pi/|n|$, while both cubic frequencies
change sign. Otherwise take a subarc with $G>0$, $Dk\ne0$. The
unchanged polar equations have pivots $8G/3,-G$ and yield an analytic
orbit. A, L and C below apply. A nonzero pair has constant magnitude,
so a local contradiction suffices. Once both pairs vanish,
[X151 R](../X151/quartic.md) applies with both quartic harmonics free.
It removes them and fixes $k,\tau,\sigma$. This proves T on arbitrary
real smooth arcs, including the simultaneous case. The overlap with
[X152 J](../X152/global.md) in its rational setting is genuine.

### A · ACCEPTED

[Algebraicity](algebraicity.md) holds for a real analytic moving germ
of the particular X153 lower system with fixed real profiles,
$Q_2=C_{32}=Q_3=0$ and particular $C_{43}$ any real finite
trigonometric polynomial on **one** frequency lattice. All lower
coordinates are algebraic over $\mathbb C(k)$. No commensurability
with $n$, closure or nonzero pressure derivative is needed.

I checked the transfer against [X153](../X153/REVIEW.md) and the
parallel [X152 proof](../X152/REVIEW.md). In the nonconstant case
choose the frequency unit so the indices have gcd one. Lagrange
projection in $D$ followed by integer Bézout recovers the clock in the
orbit field. At either end a single extreme leads, hence
$\operatorname{ord}DN\ge\min(0,\operatorname{ord}N)$. At a constant
residual use $DN=0$ directly. On a regular chart with $\delta=cD$,
$N/L_0,1/L_0,\delta\log L_0$ regular, this implies the boundary
equation $(\delta+\delta\log L_0)(N/L_0)=0$ at $c=0$. The uniform
bound by a constant times $1+|N|$ works also after projection.

* The two stationary directions in X153 P retain the nonzero
  multiplier $7\lambda$. The eight signed leading comparisons and
  the additional finite-$gx$ case in X153 G use the factors
  $5x+t(1-x),5w+t,5-t,w+2$ in the pilot's notation. The recomputed
  rational ideals in [transport.txt](brief/transport.txt) suffice.
  The $G=0$ case has the elementary first integral in A.
* At $P_*$ the multiplier on slot $i$ of $N/(Gp^5)$ is $2i-10$.
  Slot five is free in this equation. I checked that the two mixed
  products $\mathsf X^8\mathsf Y^7,\mathsf X^{14}\mathsf Y^2$ come
  from the weakened equations. The 503 and 2165 pivots only choose
  systems. Integer back multiplication, rational reduction by the
  quadratic with leading coefficient 240 and [the unshifted series
  check](audit.txt) verify membership. In the second sector the
  squared relation first forces $\Pi=0$. Only then is the profile
  eliminated by $W_0$. The old cube can fail as a membership, but
  the [fourth power](check_mixed.txt) has the required radical
  consequence. I checked the remaining normalized patches, the
  [secondary kernels and obstructions](secondary.txt) and the use
  of uniqueness with the same free slots.
* At the fast point write $D=-V\Delta/z$ and $\mathcal L$ for the
  degree-zero nilpotent part on each finite graded piece. If the
  first exponent of $N$ is $r<0$, $r+\mathcal L$ is invertible on
  its coefficient, contradicting the order bound for $DN$. Thus
  $[z^i](z^7 N)=0$ for $i<7$ and $\mathcal L N_7=0$. This justifies
  the low comparisons from [X153 F](../X153/fast.md), including the
  logarithmic alternative $P\ne0$. There $t$ is constant and $R$
  affine in $Z$ with $\mathcal L Z=n^2$, killing the required rate
  1 or 3 on the curve. For $P=0$, $S^2=-1/2$, the $M_8$ equation
  gives $H=3SnR+O(1)$ with at most one finite simple pole if $R$
  varies. The quadratic part of $N_7$ then gives the coefficient
  $(544-3\cdot192)Sn/5=-32Sn/5$ at infinity. Separability kills
  $\mathcal L$ on the coefficient field of dimension one. The
  nonresonant recursion above four puts all needed jets in
  $\mathbb C(R)((z))$, so projection gives the clock residue in
  $\mathbb C(R)^*$. Its opposite extreme must supply at least two
  finite pole orders, impossible. A constant residual is immediate,
  and constant $R$ again loses the required curve direction.

This last argument is useful independently of the cubic restriction.
The two opposite extremes are essential to this proof.

### L · ACCEPTED

[Places](places.md) assumes a moving real algebraic lower state on
the P5 branch of T with a cubic active. Passing to a common finite
curve with the exponential is justified by the residual identity.
I checked the following transfers against [X151](../X151/REVIEW.md).

1. At a unit clock the changes in $N,A,B$ are bounded, bounded and
   $O(1+p)$ respectively. They miss the weight-nine $C_{42}$ test
   at zero, the weight-ten $Q_4$ test over finite curvature and
   the leading divergent tests. At the fast pole only the low
   slots of $z^7N$ and the unchanged $M$ are needed. In particular
   the bounded-spin P6 exclusion of X87 is unnecessary here.
2. At clock ends $D$ preserves orders and $N$ must have a pole.
   Finite nonzero curvature fails by Riccati and $Q_2$. At $k=0$
   the changed normal basis $((\mathbf n-J\mathbf b)/k,k\mathbf b)$
   has determinant one relative to the old basis and regular Gram
   matrix and connection. The free component has $Kn\sigma\to-Jn$
   while $K Df$ is of higher order than a putative pole of $f$.
   This gives regularity in degrees two and three. The provisional
   $y^3$ coefficient is independent of the free fourth component.
3. At infinity write $r=\lim L/(Jn)$, $t=\lim T/k$. The combination
   $A'=A+2n^3 k^4 Q-n^2K(16C/5+77TQ/10)$ has weight at most four
   and $\widehat A'+3J\widehat N=0$ on the lower rows. Hence
   $e=m/|r|\le4$ for the greatest active index $m$. Equality forces
   $4r=-3$ by $DN=nA'$. Below equality the roots are $-1,-1/2$
   for $t=0$ and $-1,-2/3,-7/16$ otherwise. The intermediate
   equation in L has no root $0<c<1$ in any of the three $t=0$
   cases.
4. For divergent spin and $r=-3/4$, $t^2=-11/8$. The indicial
   determinant has no intervening root and the order-one
   coefficient of the combination is $93n^3/320$ by
   [direct differentiation](logarithmic.txt). The exact leading
   exponential cancels, leaving at most $k^{4/3}$ instead of the
   required $k^3$. For $-2/3,-7/16$ the required $5/2,12/7$
   precede the first possible fractional resonances. At $-1$ the
   $3/5$ variation still fails at $6/5$ by $M$ using $Q,C,M$
   alone. With index three, Riccati at two gives equal first
   corrections and $N_1=12Jnt C_1/5=0$ contradicts activation.
   With index one the first affected order is three. The local
   tests in [X151 J](../X151/spin.md) use $N$ only through $5/2$
   and in the gap below three. Its compact comparison and final
   sinusoid rejection survive. In particular the three bounded
   profile pairs $(-1/2,1/6),(0,1/12),(-1/4,1/16)$ exclude
   coexistence with the divergent case and with the ordinary poles.
5. Now $G$ and $K(1+X^2/n^2)+1/K=2a$ are everywhere regular on
   the compact curve. For $b=KX/n$, $v=KL/b$, differentiation
   gives $G=(a^2-1)(v+n)^2$, $DK=2vb$, $Db=2v(a-K)$.
   Motion gives $a>1$, $v=rn$ constant. The particular rows are
   periodic in the positive root of this sinusoid, so every active
   $mn/(2\omega)$ is integral with $\omega=-rn$. Together with
   the pole bound this leaves exactly
   $(n/\omega,m)=(4/3,3),(2,1)$ as candidates. Thus simultaneous
   activation has already failed at P5.

### C and S · ACCEPTED

[The conic test](conics.md) uses $K=A+\sqrt{A^2-1}\cos(2Ws)$,
$A>1$, $W=\omega\ne0$. The quartic defining $(Dk)^2$ has simple
roots after clearing the square denominator, so the Laurent and
first-derivative coefficients separate. The [Cartesian](conic_cert.txt)
and [disk curl](curl_check.txt) calculations agree before pivots,
including 12 and 15 shape components respectively for the two
geometries and the level-six rows in the second. I independently
substituted the conic jets into the [complex disk](../X160/review/disk.py)
after restoring the free $c_{03}$. This changes the strength factors,
the centered primitive and the spin. For $\eta=-kDk/W$ I used
$D\eta=2W(K-A)$, $p=(n-W)\eta/K$, $T=(n-W)(1/K-A)$ and recovered
each sine by differentiating its cosine. [All twelve comparisons](review/cubic.txt)
of the six unpivoted P5 rows in the two families agree as polynomials.

All linear pivots invert monomials in $A,W$ times constants.
$Q_2[-2,0]$ forces $H\ne0$. At $4/3$ the two fixed-size resultants
have gcd $A^7(A^2-1)^2$, sufficient also at drops in polynomial degree.
At 2 the top two $C_{52}$ coefficients remove the index-four quartic
pair. The index-two pair stays free in this test. The additional
$C_{52}[4,0]$ condition $A(v^2-3)+22v=0$ permits neither $v=0$
nor $v^2=3$. The substituted $F,G$ have a checked Bézout unit.
Reconstruction includes the cubic in $S\beta$ and in the degree-four
binormal solve before building the next shape.

For [S](sharpness.md) omit every sixth-level condition. The eight
remaining constraints reduce to $F,G$. The resultant after removing
$A^7(A^2-1)^4(4A^2+9)$ and a constant is squarefree of degree 28,
with Sturm variations 13 and 12 at 1 and infinity. The linear
subresultant has unit leading coefficient in the quotient and yields
the common real $v$. I checked the [root identification](survivor.txt)
and [all 70 raw coefficients](point_check.txt) including the nonzero
pressure and amplitude tests. In particular existence does not follow
just from the resultant. With positive $W$ I find
$$
 (A,v,W)\simeq(2.05146900195213,1.17003901755534,0.223127463970882).
$$
Here $W^{-2}=A(v^2+5)+6v$, $n=2W$, $\sigma=L/W$,
$\tau=W(v-1/K)$, $I_2=W(A+v)$ and
$a_1+i b_1=i b_C(K-A+i\eta)$. The intervals in S give
$0.1794<p_\psi(0)<0.1795$ and $0.9005<b_C<0.9006$.
Uniqueness is of the active geometry modulo translation in arclength
and reflection. For example $c_{03}$ is still free. This is existence
in the finite local test only.

The explicit data have $G=(A^2-1)(n-W)^2>0$, so polar uniqueness
continues agreement across turns and excludes smooth splicing.
The length of a closed axis must be an integral multiple of $\pi/|W|$.
The rotating frame in S has normal angle derivative $-1/K$ relative
to its reference pair in time $Ws$. The derivative bound 16 gives
the stated Taylor remainder, and [the triple product](closure.txt)
is strictly between 0.0855 and 0.0856. Reflection about each extremum
by reversing arclength agrees with the half turn by Frenet uniqueness.
The product preserves the cross product of the normals, so their
separation gives the claimed $>0.766m$ after $m$ periods.

**Independent spatial check.** [My calculation](review/cubic.py)
re-isolates $A$ to width at most $10^{-80}$ and propagates the
ordinary Frenet frame and position through $0\le Ws\le\pi$ by
300-bit balls, 256 steps of degree 64. At complex radius $1/32$
about any real time, $|K-K_0|\le1.8(e^{1/16}-1)<0.12$, so
$0.14<|K|<4.12$. The analytic positive-root continuation has
Frenet matrix column sums below
$\sqrt{4.12}/0.223+1.18+1/0.14<19$. Each frame entry is bounded
by $e^{19/32}<2$, as are position increments by integration.
The Cauchy tail per component is at most $4(0.4)^{65}$ since the
step/radius ratio is below 0.4. For the return matrix $R$ the axial
vector of $R-R^\top$ is fixed by $R\in SO(3)$. Its norm exceeds
1.88. The absolute projection of the full displacement on its unit
direction is [enclosed](review/cubic.txt) in
$1.327533962094887\pm 7\cdot10^{-16}$. Subsequent increments are
rotated by powers of $R$, so the same component adds exactly.
Changing the starting point conjugates the period motion by a rigid
motion and leaves this absolute translation unchanged.

### W+ and the H1 comparison · ACCEPTED in their stated charts

[W+](quadratic.md) is a conditional P5 result with degree one
particular, degree two active, arbitrary cubic pairs, the regular
[X152 W](../X152/quadratic.md) chart and its specified point $P_*$.
On the reduced section germ the projected residuals $U,S$ vanish in
any dimension. The nonconstant projections with $J$ generically
nonzero and H1 fail, and a dimension-three closure cannot contain
this point. There is no universal reachability assertion.

* Squaring the cubic Laurent sum gives only even indices through six.
  Since the quadratic has both extremes, multiplication by $(Yr^3)^3$
  expresses this square as a cubic in $C,J,Yr^3$. Thus $YS^2$
  is $\ell^2 r$ times that polynomial, sufficient generically at
  $Y\ne0$ with W. At $Y=0$ I checked all four
  [rational patches](both_core.txt) through order eleven with $S_5$
  free in the differentiated equation, including the last patch
  where the ideal gives $U_4^2$. The positive series and homogeneous
  equations give vanishing on the reduction.
* For $J\ne0$, $X=-nC/J=\pm in$ on the section. The
  [normal calculation](vertical.txt) uses $Z=j\ell J$ and the
  quartic changes, including $-2tZ$ in $\delta U$. The gcd of
  the squarefree norm and the norm of its derivative is
  $Y(Y+4)(t^2-1)$. The component through $P_*$ cannot lie in
  $Y=-4$. At $Y=0$ the last five columns have a unit minor at
  generic conic point and $D_6/Y^2$ is a unit. The normal ideal
  reduces to $(x)$ by Nakayama, $Y^2x\in(x^2)$ by adjugation and
  $Z\in(x^2)$ by the other minor. Thus $\ell\in(r^2)$ contradicts
  $r^2=\ell Y(1-t^2)$ in the local domain. At $t=1$ the separate
  [projection](projection.md) and [positive series](positive_r.txt)
  at $-4$ give only the two lines reaching the fast point, where
  this $X$ violates $X=0$ or $X^2=-n^2/2$.
* In dimension three a section component has dimension two, excluding
  a point projection with just $J$ free. With $J=0$ it dominates the
  irreducible angular graph. Fix $Y,t$ at $(4,3/2)$ near $b=-1/2$.
  The cut has an isolated section point and hence a branch off the
  section. The [six-column determinant](second.txt) is
  $-344728731198206250$. First the normal variables are $o(r)$,
  then the norm relation gives $C,J=o(r)$ and $W=o(r^2)$.
  The errors in the eight-row combination are consequently
  $o(r^2)$, leaving $n^2r^2$. The fixed cut and $P_b\ne0$ justify
  evaluating the variable coefficients to this accuracy.
* [H1](tilt.md) is stronger in stage. Through P4 with first degree
  particular, even allowing a zero quadratic, the specified
  large-tilt point with $p/X=1$, $\ell=0$ and zero projected
  quadratic is impossible in any dimension. Here $c=o(\epsilon)$
  and $C,J=o(\epsilon^2)$ follow from the two norm equations.
  The [annihilator](tilt.txt) kills the linear term identically
  in $\ell$. After normalizing the remaining $y$ direction, the
  four projected quadratics have gcd one. This does not eliminate H2.

### I and the ordinary bounded shift · ACCEPTED

[Proposition I](early.md) excludes dimension three when the first
pair is active, allowing the second and both cubic pairs. The
[surface extension](first_surface.md) excludes a bounded $X$ in
dimension two at either clock end over generic curvature when its
residue is $s_0+jn/K$ with $s_0\ne-In$. Here $D\log\xi=In$,
$h=1/\xi$ for the growing clock, $I^2=j^2=-1$ and the sign of
$j$ gives $jT/p\to1$. The two signs need not agree. I checked the
hypotheses of [X152 S](../X152/transcendental.md),
[T](../X152/vertical.md) and [U](../X152/signed.md). In dimension
three the generic unscaled tilt and the critical alternative of U
are essential. On a surface the ordinary shift is a scalar.
I retain R's level hypothesis in both verdicts.

**Common section argument.** I checked [the five steps](bounded.md)
also for the exceptional shift below. Put $\delta=D/p$, $r=1/p$,
$\ell=1/K$, $t=jrT$, $Y=K/G$, $\lambda=a-bt$ in the notation there.
Keep $X,h$ and both products of each growing amplitude, as in
[the joint chart](zero_chart.md). Using $\Lambda=X/n+I$, they are
$(F,B)=(j\Lambda,\ell)rYa_+$ and
$(U,V)=(\Lambda,j\ell)r^3Yd_+$. Directly,
$$
 BU+FV=0,\qquad rV=j(D_+/A_+^2)(1-t^2)B^2.
$$
The regularity check near $t=1$ is important. In [the Laurent
calculation](shift_audit.txt), after separating the decaying terms,
a monomial $r^i v^k z^d$ satisfies
$i\ge2\max(0,-k,q+g-1-k,d-g)$ for the counts in the chart proof.
Trading that many pairs by $r^2=\ell v$, $v=Y(1-t^2)$, clears
the negative powers and pairs $z$ with $B,V,\ell$. This works even
at $Y=\Lambda=0$. The generic parametrization $F=-zB,U=zV$ is
dense on the irreducible relation, so [the four row checks](shift_full.txt)
extend. The boundary equations are $R=0$ and
$H=(\delta+2a+5\lambda)N=0$ with the direct cubic omitted from $N$.
Using $N=0$ itself requires the extra amplitude argument.

At each relevant fixed point there is a vanishing function of positive
logarithmic rate, typically $Y$ or $t-1$. Its powers give unbounded
positive weights on jets. If killing lifts of the nonpositive weights
gave finite length, a finite set of module generators over the lifted
variables would bound all real parts above. Thus the reduced positive
quotient has positive dimension. Negative rate removes $\ell$,
then $r=0$ and $h,X$ are fixed. The image is taken from the original
open set, with $\ell$ nonzero in its field. Cutting by $\ell$ leaves
dimension one on a surface, and at most one over generic $X$ in
dimension three. This justifies using a dense formal branch of an
invariant algebraic curve. On its normalization the nonzero linear
rate allows an Euler parameter. This also justifies the series
comparisons at points in families of equilibria.

**Departures and reciprocal coordinates.** In I and at the ordinary
shift, $\Lambda$ is a unit on the section, giving $B=V=0$. The
critical alternative goes to $E_*$ with no positive direction. The
other starting points are $P,B_\nu$. I checked the spectra and
free slots in [first_cert.txt](first_cert.txt), the invariant
[graphs](first_graph.txt), and the weakened tests [through order
twelve](shift_p0.txt) with $H$ alone besides $R$ for Z. When
$B=0,V\ne0$, the relations with $BU+FV$ and $BN$ force $F=N=0$.
The [additional tests](shift_v.txt), including the weight-fifteen
membership, leave only the graph reaching $Q_*$ with no positive
direction. At $B=V=0$ the $E,L$ graphs and the secondary points
reduce to the forbidden departures or the fast point.
On [graph G](first_curves.md) the two defects $a+Y/4,s-s_0$
have vanishing resonant slots. Its equations give
$\delta Y=Y(Y+4)/2$. Following a varying $Y$ to $-4$ leaves the
fast point or the excluded lines. At $Y=0$ one gets $t=1$ or
$(b-2t)^2=\kappa^2(t^2-1)$. The case $\kappa^2=2$ has the
additional point at $t=i$. Otherwise follow a pole of $F$, at
infinite angle for $\kappa^2=4$.

I checked the transformations in [first_reciprocal](first_reciprocal.md),
[first_horizon](first_horizon.md) and [zero_reciprocal](zero_reciprocal.md).
The last keeps $B$ and uses $1/F,U/F$ without dividing by the shift.
The [finite comparison](first_chart.txt) includes $t_0=\pm1$.
At zero angle the nonzero residue in the equation for $Y$ as a
function of $a/Y$ rules out the varying ratio. On the remaining
line $r\sim r_0 h^\rho$, $\Lambda\sim\Lambda_0 h^\alpha$ give
$3\rho-1,1-\rho-\alpha>0$, so $\alpha<2\rho$ and the leading
coefficients are scalars. The equation for $a$ has the impossible
Euler forcing if $\nu>\rho$. Otherwise the forcing of $(E-2)b$
has a nonzero $Y$ term, or $Et=-b$ has nonzero constant forcing.
At infinity the [order-six and order-eight tests](first_infinity.txt)
apply to the rescaled products. The change to $1/\Phi$ at the
second end allows the unique positive $\zeta$ line, which has
$Y=4\zeta^2/(1-\zeta^2)$ and reaches the fast point. The projected
clock and amplitude products needed there remain defined.

**Fast point.** In I the unchanged logarithmic comparisons imply
$P=n^2+2A^2$ and $AP=0$, incompatible with generic tilt. On a
surface one cannot exclude the special values by genericity.
Retain an approaching arc with $h=0$ at its end. Both signs of
the first and second products have weights 3 and 5 respectively.
If the leading clock were scalar the weight-three relation modulo
$(z^3)$ would make the first product divisible by $z^3$, extending
the clock as a unit on the chosen completed branch. Thus its initial
coefficient is transcendental. It kills the nilpotent derivation
on the degree-zero field by separability and the dimension bound.
The changes of highest weight contain a derivative of $T$, so the
necessary low comparisons persist. I checked [the simultaneous
combination](first_clock.txt) and the independent [complex Taylor
calculation](fast_audit.txt). They require $E=89/36$ for
$E=b_{02}-b_{20}$ and $1536E^2+1988E+456=0$, whose left side
there is $398483/27$. The first amplitude is nonzero by reality.
This finishes the ordinary case without any special-value exception.

### Z and the combined surface theorem · ACCEPTED

[Z](zero_shift.md) completes the same assertion at $s_0=-In$.
At the original clock place use U's coefficient equations with
$Z=0$ and $EL=W+A/4$. I checked the table including $g=0$.
With surviving first source the $W\ne0$ tie at $m=-1$ gives
$-112$, and $m=-2$ gives $-576$. For $W=0$ the remaining negative
exponents are $-1,-2$. At $-2$ and $H\ne0$ the first multiplier
forces $A/H=2+4/h$ for a difference at exponent $-h$. The second
then gives $4(h+4)(h+8)/h$, nonzero for $h>0$. At $H=0$ the first
already suffices. The [rates](shift_rate.txt) yield the additional
points $D_4,D_8(y)$ or the direct singular entry with $A=2K$.
In particular the latter entry is available even if $G$ tends to zero.

For $B$ generically nonzero on a section curve, taking a divisor of
the normalized image gives the extra Euler variable of
[zero_angle](zero_angle.md). Indeed $\delta\log\ell$ tends to $-2$
and $\delta\log h$ to zero. If $\alpha$ is their order ratio
$\operatorname{ord}(h)/\operatorname{ord}(\ell)>0$, the residue of
$h/\ell^\alpha$ has rate $2\alpha$. Taking a rational power gives
$K$ of rate two, and the analogous construction from $r$ recovers
$P$ of rate $\lambda$. This $K$ is a coordinate on the divisor.
For varying angle the two common-clock identities remove the
quadratic and index-three cubic, so $U=V=N=0$ there. The angle
equation gives $g=\mathrm{const}\,P^2(1-t^2)$ and
$(E-2)D_0=-2t$ forbids a leading degree two. I checked the cases
[without cancellation](shift_limits.txt), the [tie](shift_angle.txt)
and the [large-$Y$ comparison](shift_cancel.txt). In particular for
$g=o(K),M=-2$ the quadratic term forces $\Gamma=7/4$ because
$Y(x-1)$ has degree six. The next two comparisons force $a_0<-2$
and leave $2a_0(a_0+1)(a_0+2)/5\ne0$.

**Independent test of the repaired pole.** At $M=-2$ and $g$ of
order $K$ the pole has degree three. With $q=bt$, $x=t^{-2}$,
$v=a-q$, $r_t=E\log t=q(1-x)$, one has
$$
 st=Eq+(v-r_t)q\ \longrightarrow\ (-2-3)3=-15.
$$
The term $-r_t q$ comes from differentiating $b=q/t$. The leading
two rows agree at $Y=-8,\Gamma=1/4$. I checked the [two minors](shift_pole.txt)
of the repaired matrix in [zero_angle.md](zero_angle.md#a-pole-of-degree-three),
including the values $112,-3600,-36288$ at $h=1,3,6$ after the
specified scaling, and the [direct audit](angle_audit.txt).

I also obtained a smaller test in [exception.py](review/exception.py)
from [the Cartesian disk derivation](../X152/review/disk.py) and
its verified row subtractions. It does not use the solved angular
rows, their linearization, or the X160 complex exporter.
Use $u=1/p$, $V_0=Ku^2=Y(1-t^2)$, $A=B/Y$, $Z=-F/B$ in the
leading scale of the four normalized rows. In this calculation
$A$ denotes the scaled first source. Substitute
$X=jn(Zu^2/V_0-e)$, $I=je$, $a_+=AV_0/u^3$ and the signed
velocity jets $u^{i+1}D^i(p,jT)=(P_i,tL_i)$. Start $P_0=L_0=1$
and iterate $E+(i+1)v$ and $E+(i+1)v+r_t$ respectively. Only the
growing first term contributes here. Reality gives $b_{11}=0$,
$b_{02}=b_{20}-3$. This calculation uses both $e=\pm1$.

Write $y,c,x$ for first differences of $Y,Z/t,t^{-2}$ of common
order $k^{-h}$, allowing zeros. Then
$$
 da=-hy/16,\qquad dB=2y+8da,\qquad dq=3da+h\,dB/8 .
$$
These follow from $E\log Y=2-2a$, $B=2Y+8a$ and
$E\log B=q-3a$. They also determine the changes of $v,r_t,st$,
so the three differences cannot all vanish. The two elementary
equations are $(h-1)c+2(dq-3x)=0$ and $(h-6)x=0$. Taking the
first variations of the Cartesian rows divided respectively by
$1,t,t^2,t^2$, including $x$ times the preceding $t^{-2}$ coefficient
of each normalized base row, gives the following additional rows
up to constant factors and multiples of $(h-6)x$.
$$
\begin{aligned}
0&=-(h-1)(h-3)y+180x,\\
0&=48c+(5h^2+16h-66)y+216x,\\
0&=240c+(3h^3+8h^2+122h-330)y+13752x.
\end{aligned}
$$
The [gcd of maximal minors](review/exception.txt) is one. One can
also see it by hand. For $h\ne6$ one has $x=0$ and needs $h=1,3$
for a nonzero vector. Subtracting five times the middle row from
the last gives a nonzero $y$ coefficient at both. For $h=6$
the first gives $y=12x$, and the same subtraction forces $x=0$.
This excludes the required first difference.

**Constant angle and matching.** On [the constant-angle curve](zero_stationary.md)
$Z=1+F/B$, $F_2=-Vg$ give $EZ=2Z$ and constant $F_2P^3,gP^5N$.
I checked [the Euler substitution](shift_euler.txt) and the extra
tie $m=-2/3$ leading to $Q_*$. For $D_4,D_8(y)$ the new positive
departure must start at a zero of its own $K$. At $m=-2$ this
forces the integration constant to vanish. At $m=-1$ the rate
of $B-4$ at $D_4$ is negative. Both force constancy. This already
excludes $g=o(K)$ at zero, before using the final scale. Thus
there is no circular appeal to [zero_scale](zero_scale.md) when
that scale encounters another projected curve.

The two entries there are $g=C_0$ at the original clock pole,
including $C_0=0$, and the remaining $B=2Y,F=-B$ curve.
Use the original $K$, $u=2Kh/A_+$ and $K=h^{-\beta}R$.
The starting weights are zero and $1/(1+\rho)$ respectively.
At entry two $2\rho>1$ and if a second or index-three cubic pair
is present $Ku$ tends to zero by the direct source formulas.
This puts the starting weight strictly below the appropriate stop,
$1/2$ with these pairs, $2/3$ otherwise. I checked the application
of [X160's matching lemma](../X160/continuation.md). A common place
at $R=\infty$ supplies the outgoing leading tuple toward larger
$\beta$. At the next break the matching place is over $R=0$.
The functions $P-1,Q,Z-1$ must be matched **jointly**. Each time
the equations for the actual derivation are applied afresh. The
power sums of products through twice the finite extension degree
suffice to separate two finite lists of tuples by interpolation.

At a first loss of positive order, $Q\ne0$ would give a varying
angle or the already excluded $g=o(R)$ at zero. With $Q=0$ the
first equation and field give $P=1+cR,Z=1+c'R$ in this notation.
The $R^3$ term in the second row forces $c=0$ and $f=0$,
then the linear term in the third forces $c'=0$. The $1/2$ stop
also forces $w=0$, a contradiction. The [all-phase check](shift_scale.txt)
accounts for the opposite signs and the index-one cubic, including
when they cease to enter the first correction.

At $2/3$ the profile conditions are $b_{11}=0$,
$b_{02}=b_{20}-3/2$. I rederived [the linear comparison](shift_linear.txt)
from the Cartesian rows in the same independent test, now with
$A=2$ and variable $V_0=4R^3/A_+^2$. Taking an arbitrary Euler
symbol $\mu$ for $p,q$ and weight two for the correction $U$ of
$u$ gives
$$
 L_1=(\mu-2)p+4(\mu^2-4)q,\quad
 (\mu-10)L_1-4L_2=8\mu(\mu-2)(\mu+2)q+(\mu+6)(\mu+4)V_0 q.
$$
The shift by six is the weight of $V_0$. Thus for $E=2R\partial_R$
one gets $8(E+2)q+V_0q=c_0+c_1R$. The normalized trace solves
the same equation and a nonzero homogeneous difference has impossible
logarithmic growth at infinity. A rational solution has no poles off
zero and infinity. Its least Laurent exponent must be at least $-1$
and its greatest at most $-2$. Hence $q=0$. The remaining variations
$p,d,U$ are multiples of $R$. The two $V_0$ coefficients are
$p-InU$ and $-4p/5+2InU/3$, forcing $p=U=0$ and then $-24d=0$.
This verifies the final contradiction including the case where the
first perturbation occurs before $u$. Inversion of the clock and
reality give both ends. This completes Z and the surface theorem.

### Other statements and limits

* **ACCEPTED as finite calculations.** The old cubic power at the
  normalized main patch in A has the reported nonzero normal form.
  The angular determinant alone leaves $t=1$. At the repaired pole
  the two leading limits alone permit $\Gamma=1/4$. The optional
  $X=0,Y=1$ calculation in [both.txt](both.txt) also gives
  $U_4^2,S_5^2$ without using the common clock. I verified the two
  memberships with [a rational Singular calculation](review/optional.txt).
* **ACCEPTED only as coefficient extraction.** [fiber.py](fiber.py)
  groups the generic-clock rows at curvature infinity at its five
  stated weights for $T$ with bounded $D\log k$. The [output](fiber.txt)
  reproduces. These weights give no classification of all places.
* **CLAIM · modular pilot.** The [two-prime search](pilot.txt)
  reproduces its candidate products. Characteristic-zero membership
  requires a rational certificate for each target. The products needed
  for A have those certificates above. I assign no exclusion to
  stopped runs, to the structural heuristics in [result.md](result.md),
  or to a proposed treatment of the remaining pole case. The latter
  needs its own complete argument. None is needed for the accepted
  statements.

## Errors and overstatements

* [theorem.md, lines 14–19](theorem.md#L14) says the point fails
  every spatial closure test. The precise result is failure of
  position return at **every** possible repeat. No assertion that
  the rotation angle is an irrational multiple of $\pi$ follows.
  [result.md, lines 56–58](result.md#L56) gives the correct inference.
* [quadratic.md, lines 189–192](quadratic.md#L189) calls (3)
  independent of any cubic or quartic row. It does use $Q_3$,
  called the scaled quartic in the same note. Read this as using
  no direct degree-three or degree-four transport and no P5 row
  **in (3)**. W+ as a whole uses P5.
* [zero_scale.md, lines 82–83](zero_scale.md#L82) uses $1/Y$ in
  the field. For $C_0=0$ take the residue of $G/K$ directly.
  There is no finite nonzero residue of $Y$ to invert. This gives
  the stated zero limit of $Q$.
* The earlier erroneous value flagged in [NOTES.md, lines 237–256](NOTES.md#L237)
  has already been fixed in [zero_angle.md, lines 69–72 and 128–165](zero_angle.md#L69).
  The reservation at [result.md, lines 116–122](result.md#L116)
  is superseded by this review. I found no remaining mathematical
  error affecting a verdict.

## Relation to the graph

The graph's [5b666e97](../../knowledge/graph/5b666e97.md) supplies
the hierarchy. [c94dfb8a](../../knowledge/graph/c94dfb8a.md),
[0b7ac780](../../knowledge/graph/0b7ac780.md) and
[e8042d77](../../knowledge/graph/e8042d77.md) concern the particular
branch. A includes the real analytic lower-orbit obstruction with
zero residual. The resonant applications enlarge the branch under
specific hypotheses. They do not settle arbitrary complex stationary
slopes. [121e6f10](../../knowledge/graph/121e6f10.md) supplies the
constant-curvature comparison, [f485e47f](../../knowledge/graph/f485e47f.md)
the pilot's difference matrix, and [a6ca8763](../../knowledge/graph/a6ca8763.md)
and [384b89d8](../../knowledge/graph/384b89d8.md) the prior
sixth-level context. The changed degree-four shape matters.
[7beb21a4](../../knowledge/graph/7beb21a4.md),
[eff94faa](../../knowledge/graph/eff94faa.md) and
[c2950829](../../knowledge/graph/c2950829.md) are consistent with
L. Its changed logarithmic test is new. S is an additional P5
family with active transport, distinct from the particular examples
in [1c5c866f](../../knowledge/graph/1c5c866f.md).

The following is proposed merge text. The R22 results cited by
lane name are parallel results with reviews. Merge overlapping
evidence under a single conclusion.

1. **ACCEPTED · finite Fourier residual.** In the X153 real
   analytic particular lower system with $k>0$ moving, $n\ne0$,
   fixed real profiles, base equations and $Q_2=C_{32}=Q_3=0$,
   if the particular $C_{43}$ is a real trigonometric polynomial
   on one frequency lattice, all lower state variables are
   algebraic over $\mathbb C(k)$. The lattice unit is arbitrary.
   This extends X152 V and gives another proof in its scope.
   Evidence in [A](algebraicity.md), [the mixed check](check_mixed.txt),
   [audit](audit.txt), [secondary](secondary.txt) and this review.
2. **ACCEPTED · first transport in degree three.** On a smooth real
   normalized Boozer disk arc, $k>0$, constant $n\ne0$, zero
   transform jets, common real profiles, earlier two degrees
   particular and all cubic and quartic phases allowed, Riccati
   and the actual P6 equations force both cubic and both quartic
   pairs to vanish and $k,\tau,\sigma$ to be constant. In the
   rational setting this corroborates X152 J. Evidence in
   [T](theorem.md), [L](places.md), [C](conics.md),
   [the two reconstructions](curl_check.txt) and [X151 R](../X151/quartic.md).
3. **ACCEPTED · sharp P5 result.** In the same disk test through
   P5 the index-three cubic is impossible. With a cubic active
   there is one real geometry up to arclength phase and reflection,
   of index one, $n=2W$, with parameters and forcing as in
   [S](sharpness.md). It has $p_\psi(0)\in(0.1794,0.1795)$
   and intrinsic period $\pi/|W|$. After $m\ge1$ periods the
   displacement exceeds $0.766m$ in normalized length. Thus P5
   alone excludes active cubic transport on a closed axis.
   New evidence in [L](places.md), [the resultant test](conic_cert.txt),
   [root isolation](survivor.txt), [substitution](point_check.txt)
   and [closure](closure.txt). The independent [full period](review/cubic.txt)
   sharpens the bound to $1.3275m$.
4. **ACCEPTED · conditional quadratic section.** In the regular
   X152 W chart through P5 with degree one particular and degree
   two active, allowing both cubic harmonics, $U=S=0$ on the reduced
   section germ at $P_*$. A dimension-three closure cannot contain
   this point. Already P4 with degree one particular and degree two
   arbitrary excludes the specified H1 point at $\ell=0$ with
   $p/X=1$ and zero projected quadratic. Evidence in
   [W+](quadratic.md), [projection](projection.md), [H1](tilt.md).
   Record as local tests alongside the stronger quadratic-first
   exclusion of [X159](../X159/REVIEW.md).
5. **ACCEPTED · first-pair dimension.** Under X152 R at a real
   Taylor germ of a smooth definite disk with nonzero linear
   strength variation, fixed primitive phase, constant nonzero
   rational transform difference, zero transform jets, real
   profiles and at least P6, a nonzero first pair excludes
   transcendence degree three of the axial differential field
   including the clock. Later pairs are unrestricted. Alternate
   evidence for [X160](../X160/REVIEW.md) in [I](early.md),
   [the curves](first_curves.md) and its two reciprocal charts.
6. **ACCEPTED · bounded tilt on a surface.** Under the same
   first-pair hypotheses, in transcendence degree two, at every
   place of the complex function field over generic curvature
   at either endpoint of the clock, $X=-n\sigma$ has a pole.
   Both earlier pairs and both cubic phases may contribute.
   This is a new necessary condition. Evidence in [the joint proof](bounded.md),
   [ordinary shift](first_surface.md), [Z](zero_shift.md),
   [the repaired pole](zero_angle.md#a-pole-of-degree-three),
   [matching](zero_scale.md), [the complex check](shift_audit.txt)
   and [the independent Cartesian test](review/exception.txt).

7. **ACCEPTED · angular application.** In the smooth Euclidean
   solid-torus problem of [Question 1](../../OPEN_QUESTIONS.md#L25)
   with nonconstant pressure somewhere, strength varying on each
   regular torus, one fixed primitive phase, a definite transverse
   flux Hessian and nonzero leading phase speed, an initial rational
   plateau of denominator three forces a circle and global rotation
   of the field and the given tori. The same holds on any such
   plateau with the first two transported degrees absent. Evidence
   in [T `4](theorem.md#4-from-the-local-test-to-a-euclidean-axis),
   [X151's mode argument](../X151/applications.md),
   [X154](../X154/REVIEW.md) and [X155](../X155/REVIEW.md).
   This corroborates the corresponding consequence of X152.

## What it answers

The [round aim](../../rounds/R22/aim.md) concerns the smooth filling.
The brief identifies a real gap in applying particular-branch
rigidity. A nonflat homogeneous harmonic requires an initial rational
plateau, since its coefficient is nonzero throughout a small punctured
interval and must be periodic on each leaf. The disk polynomial rule
then removes degrees one and two at denominator three. The implication
to a physical axis uses [Q5](../../rounds/R22/strategy/REVIEW.md)
and X151 to obtain the normalized disk and the admissible modes.
After T, the constant vector $\tau\mathbf t+k\mathbf b$ has pairing
$\tau$ with the tangent. Zero total displacement forces $\tau=0$.
Positive constant curvature then gives a circle traversed once by
embeddedness. The smooth rotation and continuation results of X154
and X155 give the conclusion on the entire filling, even if pressure
is flat near the axis.

Thus the requested obstruction, its denominator-one extension with
degrees one and two particular, and the spatial implication are
settled. X159 removes quadratic-first activation at P6. With X152 R,
S and X160 the unresolved possibility **in this chain of results**
on the definite nonzero-speed branch is a first pair at denominator
one in dimension two, now with poles at both ends over generic
curvature. X160 excludes dimension three already at P5. The P6
dimension-two conclusion also needs the lower dimension and upper
bound exclusions. No result here makes P5 locally rigid when all
cubic and lower terms are particular. There is no general implication
for shells, a changing primitive phase, zero speed or a degenerate
label without a regular replacement. In particular I would keep
[00ab7b15](../../knowledge/graph/00ab7b15.md),
[256043c4](../../knowledge/graph/256043c4.md) and
[5c4e1065](../../knowledge/graph/5c4e1065.md) separate from this
finite test of a specified disk. The physical conclusion uses the
circle theorem, without inferring equality of smooth functions from
Taylor series.

## Open questions

1. Can the first-pair dimension-two field under R have $X$ polar at
   **all** places over generic $k$ at both clock ends? Can the other
   projection over generic clock rule out all such fields, including every characteristic
   and resonance? This is the overlap to check against X161.
2. In the constant-transform real disk with first pair active, can
   one exclude dimensions one and two already through P5 without
   spatial closure? Keep this order question separate from R at P6.
3. Does the Fourier algebraicity argument extend to two rationally
   independent frequencies under an additional algebraic relation
   among the leading coefficients at the fast point? The automatic
   one-variable bound for $DN$ and the divisor count both need
   replacement. This is a methods question outside the brief.

## Tools and techniques

* The pole count for the two Fourier extremes after solving the
  quadratic fast equation saves a higher jet comparison. It applies
  to an arbitrary single real frequency lattice.
* Keeping the two products with $\Lambda$ and $\ell$ lets one
  specialize the field even when an unprojected amplitude diverges.
  The monomial inequality and the use of a second Euler variable
  on a divisor give a reusable test for this regularity and for
  possible changes of scale.
* The small Cartesian indicial system above offers a check on pole
  limits obtained by differentiating angular equations. It keeps
  the velocity jets separate until after variation. The full-period
  skew-vector test is useful for spatial closure without reversal
  symmetry whenever the return rotation has nonzero skew part.

## Next steps

Prioritize independent review of the generic-clock argument in X161,
especially the free coefficient at its $R=1$ characteristic. If it
covers the remaining surfaces, use that direct result for the round
and keep the bounded result as a separate obstruction. If it leaves
a class, impose the all-places pole conclusion before selecting
weights and use the [X160 differential test](../X160/REVIEW.md#next-steps)
only in its applicable balances. Check exactness on the coefficient
curve, including positive genus. There is no need for further cubic
elimination for Question 1.

## Reproduction and evidence audit

I used cores 4–7, one job at a time, one thread, 2 GB. From the
repository root the following commands reproduce the checks.
The [copy script](review/rerun.sh) extracts the tracked X158 tree
at `6178d50`, preserving imports of the sibling lanes, and redirects
the two invocations of [replay.sh](replay.sh) to it.

~~~sh
set -eu
export SW_CORES=4-7 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
r=swarm/X158/review
bash "$r/rerun.sh" >"$r/replay.txt" 2>&1
bash "$r/more.sh" >"$r/more.txt" 2>&1
copy=$(awk '/^Working copy / {print $3}' "$r/replay.txt")
if [[ $copy =~ ^swarm/X158/review/copy\.[a-zA-Z0-9]{8}/swarm/X158$ ]]
then
    rm -r -- "${copy%/swarm/X158}"
fi
bash "$r/pilot.sh" >"$r/pilot.txt" 2>&1
for name in cubic exception optional evidence
do
    /usr/bin/time -f '%e s %M kB' swarm/sw run X158 -u "$r/$name.py" >"$r/$name.txt" 2>&1 || exit 3
done
~~~

| Check | Wall time | Outcome |
|---|---:|---|
| [Archived replay](review/replay.txt) | 125 s cubic, 190 s bounded | 10 and 24 matches. Only the prescribed runtime and peak memory fields normalized. |
| [Other scripts](review/more.txt) | 9.22, 1.65, 1.58, 1.84, 4.06, 6.03 s | `both` core, `vertical`, `second`, `positive_r`, `tilt`, `fiber` match byte for byte. |
| [Modular pilot](review/pilot.txt) | 25.51 s | `boundary.py 11 0 20` reproduced both prime searches' basis sizes and minimal products. Only those fields compared. |
| [Complex P5 and direct closure](review/cubic.txt) | 18.40 s | All comparisons and interval assertions passed. |
| [Cartesian first variations](review/exception.txt) | 14.86 s | Both Euler identities, incompatible multipliers and unit indicial gcd passed. |
| [Optional extra sector](review/optional.txt) | 3.67 s | Both rational remainders zero. |

An initial additional shell limit produced a warning in the transcripts.
I removed the redundant limit and reran the replay under the repository
cap. My first complex check missed the $I_2$ spin change associated
with restoring $c_{03}$. My first Euler-symbol check gave $u$ the
trial weight instead of two, and the polar check initially compared
profile terms before quotienting by $(h-6)x$. I corrected these
referee-script issues before the reported runs. The original lane
files are unchanged. No cluster run was needed.

[The tracking check](review/evidence.py) compares the 114 original
paths against `git ls-files`, checks their contents against the
reviewed tree, checks the local evidence links and additional source
dependencies, and verifies the review's own files locally. The
[log](review/evidence.txt) distinguishes the concurrently edited X161
reports, which are tracked background only. The review and its new
checks are left uncommitted under X158 per the referee rules. No graph
or other lane was edited.
