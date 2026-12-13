# X154 referee review · 13 December 2026

**ACCEPTED for all transverse Hessian ranks.** In the smooth angular
filling of [the brief](BRIEF.md), a circular magnetic axis suffices for
actual rotation near the core. This preserves the field **and the given
tori**. The same rotation continues on the adjoining connected interval
of regular tori with $B\cdot K\ne0$. The result applies to an arbitrary
leading ellipse, closed field lines and pressure plateaus. No hypothesis
on a current profile is needed.

**Important.** The reduction to a circle removes the need to prove
constant tilt or exclude a resonant defect separately **once the axis
is known to be circular**. Combining this with Q5 removes the need for
a circle hypothesis when the primitive vanishes through order
four after subtraction of its core value. For Question 1 with pressure,
circularity outside the covered classes and continuation across
$B\cdot K=0$ remain separate issues. I found no accepted graph fact
requiring reversal.

I reviewed X154 at `30e9dba`, including the [notes](NOTES.md), [result](result.md),
[brief notes](BRIEF_NOTES.md), pilot, proofs and program. This is a
repository lane using the actual angular formulation of [Question 1](../../OPEN_QUESTIONS.md).
The [flat case audit](review/flat_audit.md) is part of this verdict.

## Verdicts

Throughout, the data are real and smooth. Assume a nonvanishing
solenoidal Euclidean field satisfying $(\operatorname{curl} B)\times
B=\nabla p$ on a filled solid torus, one closed magnetic axis, nested
compact regular tori of a smooth first integral off the axis, pressure
constant on the given tori, and nonconstant angular Boozer strength
on **every** regular torus in a fixed marking and primitive helicity.
The round requires globally nonconstant pressure.
No step needs variation on the smaller tube used in the proof.
Write $F=B\cdot B$, $K$ for the primitive angular generator,
$A=B\cdot K$, $\nabla\Psi=B\times K$, $T=B/|B|$, $N$ for the
field-line normal and $L=T\times N$. Use the rotation $R$ of period
$2\pi$ agreeing with $K$ on a circular axis. Except where stated
otherwise the continuation results take $K-R$ flat on that circle as
input. All accepted items have complete evidence in the scopes given.

| Result | Grade and evidence |
|---|---|
| A circle implies formal rotation in every rank, even at nonzero resonance. The scalar defect on the dense nonzero-speed branch is flat. | **ACCEPTED** · [circle.md, 18–137](circle.md#L18), §1 below |
| The two variations and the fifth derivative trace estimate give local rotation if $\operatorname{Hess}\Psi(L,L)\ne0$ at one core point. This includes every definite core. The frozen trace test alone loses rank at zero binormal entry. | **ACCEPTED** · [continuation.md, 11–236](continuation.md#L11), §2 |
| Local rotation for rank one with kernel $L$, even with infinite order in the remaining direction. | **ACCEPTED** · [rank_one.md, 10–190](rank_one.md#L10), §3 |
| At zero Hessian a finite first term $Q$ with $Q_{yy}\not\equiv0$ in physical height gives local rotation. The same method works if vertical dependence starts later but at a finite order. | **ACCEPTED** · [angular_jet.md, 20–410](angular_jet.md#L20), §4 |
| At zero Hessian a leading power of the radial variable alone is impossible, regardless of later jets. This includes the moving-scale twist bound (30)–(32). | **ACCEPTED** · [cylindrical.md, 17–286](cylindrical.md#L17), §5 |
| For a flat primitive, the fitted orbit estimate (39), support selection (42), (46), (47a), transverse equations (49)–(59), finite elimination (60), frequency estimate (64) and stationary contradiction (78) give local rotation. | **ACCEPTED** individually and together · [flat.md](flat.md), [orbit](flat_orbit.md), [record](flat_record.md), [frame](flat_frame.md), [elimination](flat_dispersion.md), [modes](flat_modes.md), [independent audit](review/flat_audit.md) |
| The same proof covers **every** zero Hessian with formal rotation, including a nonzero quartic. | **ACCEPTED** · [zero_hessian.md, 15–235](zero_hessian.md#L15), [audit §6](review/flat_audit.md#6-finite-order-changes) |
| For a circle, zero Hessian and finite order $2k$, the primitive has a smooth definite root with round quadratic part. The relative transform is strictly monotone near zero and vanishes to order $k-1$ in flux. The stated profile orders hold. | **ACCEPTED** · [finite_label.md, 25–181](finite_label.md#L25), §5 |
| Analytic rotational controls at each integer $k\ge2$, including the general analytic profiles of (88), and uniqueness among smooth rotational solutions at fixed smooth profiles, root and normalization as specified. | **ACCEPTED** · [finite_control.md, 8–120](finite_control.md#L8), §6 |
| Shell continuation with $A\ne0$, the quartic specialization and the definite contact corollary. | **ACCEPTED** as consequences of the above and [Q5](../../rounds/R22/strategy/REVIEW.md) §§3–6, with the guards in §1 |
| The 73 equalities, four rank tests and finite order controls. | **ACCEPTED, exact** for those checks · [program](check_coefficients.py), [output](check_coefficients.txt), reproduction below |
| The brief's projected gradient and relative estimates, for the flat variables with an outer cutoff and nonzero speed of the pilot. | **ACCEPTED** · [pilot](brief/pilot.md), §7. A scalar elliptic bound in that weight remains unproved. |

### 1. Angular input and the first possible departure

I checked [S6](../../rounds/R22/strategy/strategy.tex) lines 47–83,
553–647, 732–817 and 895–924 against Q5 §§1–5. I use Q5's accepted
free action, disk, squeeze, zero-speed interval theorem, magnetic-time
analyticity and propagation from an open shell. In particular
$A\ne0$ on a tube, $|M|=1$, $dp=0$ on the core and core strength
is constant. Orient the unit rotation using the constant core pairing
and the least period of $K$. On a zero-speed interval the azimuthal
solution gives the primitive rotation up to sign. Q5 §5c propagates
it inward, where agreement in value at three noncollinear points
identifies it. Otherwise one can work near the core with $d\Psi\ne0$
dense. Writing $\operatorname{curl}B=-p'K-D_0 B$ there, divergence
gives $BD_0=0$ and the period integral of $\mathcal L_K B^\flat$
gives $\langle D_0\rangle_K=A'$. Thus
$n=\langle(\operatorname{curl}B)\cdot B/F\rangle_K-
(\operatorname{curl}B)\cdot B/F=D_0-A'$ is smooth by its first
definition, with $Bn=0$ and $\mathcal L_K B^\flat=-n\,d\Psi$
by density. Even at a rational plateau it has mean zero. At the
center transport along the core forces its value to be zero.

I used cylindrical coordinate components $(u,b/\rho,Z)$ for $K-R$
and differentiated $\operatorname{diag}(1,\rho^2,1)$ by this field.
Contracting with $(s,1/\rho,-q)$ gives (81). The azimuthal equation
contains $u+b_\phi$ and only terms of higher order after the two mixed
rows are used. At degree $m$ the mixed rows first kill both derivatives
of $b_m$, then $u_m=0$ and divergence gives $Z_m=f x^m$. The return
map has this shear integrated once, even at $m=1$ because the linear
radial variation is constant. Thus $\int f=0$. Taking the exterior
derivative of the two equations for $d_{\rho,y}(b/\rho)$ gives (82),
with the $-2Z/\rho$ from differentiating $\rho^{-2}$. At $m=1$
this gives $f'+2a f=0$. A nonzero real solution has a strict sign,
contradicting its zero mean.
Commutation now fixes the linear ratios independently of longitude.

At $m\ge2$ the defect term of the curl is
$-\partial_x(s_1 n_{m-1})+\partial_y(q_1 n_{m-1})=\partial_\phi n_{m-1}$
since $s_{1,x}=q_{1,y}$. The strain term is
$-m f x^{m-2}(2a x+(m-1)s_1)$, which recovers (83). In mode
$l=i j\ne0$ the polynomial must be an eigenvector for
$s_1\partial_x-q_1\partial_y$ with eigenvalue $-l$. A triangular
real diagonal excludes this for $\beta=0$. Otherwise at $m>2$
the polynomial vanishes on $x=0$ and hence on the open set swept
out by the flow. At $m=2$ applying $l+s_1\partial_x-q_1\partial_y$
to $(l+3a)x+\beta y$ gives $y$ coefficient $2\beta(l+a)$.
The zero mode is excluded by the two means, since the action has the
rotational first jet. This checks the induction without using any of
X151–153.

For the extra corollaries, Q5 §3c uses the conserved coordinates
of S6 lines 895–911. If $c_4=d_4=e_4=0$, periodicity gives a circle.
Semidefiniteness then forces $b_4=0$, and §5 below rules out even
$a_4\ne0$. In the definite disk Q5 §6c gives formal rotation when
$\kappa',\sigma'=O(l^6)$ at one point in centered arclength with
$w_0\ne0$. The trace result below upgrades that conclusion. Neither
condition is being inferred for general axes.

### 2. Independent derivation of the trace test

Use $D=B\cdot\nabla$, $M=\nabla B$, $H=p+F/2$, $c=\nabla H=DB$.
Differentiate the equilibrium under the rotation flow. The variations
of $(B,H)$ are $(V,-u)=([R,B],RH)$. They satisfy
$\operatorname{div} V=0$, $DV=-MV-\nabla u$. For
$a=B\cdot R/A$, $U=aK-R$ we have $Da=-u/A$ by skewness of $\nabla R$.
This gives $DU=MU+V-uK/A$. Pair with $B$ to get the algebraic
relations in (2), using $RF=2B\cdot V$. Differentiating $A$ by $R$
and using $B\cdot[K,U]=-(\mathcal L_K B^\flat)(U)$ gives exactly
the stated zero-order expression for $A\operatorname{div}U$.
Commuting $D$ past $U$ twice on $H$ gives
$$
D^2u=\nabla(D^2H)\cdot U+2(Dc)\cdot V-c\cdot\nabla u .
$$

Here is a separate way of computing the highest derivatives. Pull back
$V$ by the magnetic flow $\chi_t$ to $W=J_t^{-1}V\circ\chi_t$, with
$J_t=d\chi_t$. Then $\det J_t=1$,
$\operatorname{div}W=0$ and
$$
 W'=-2L_t W-G_t\nabla(u\circ\chi_t),\quad
 L_t=J_t^{-1}(M\circ\chi_t)J_t,\quad G_t=J_t^{-1}J_t^{-\top}.
$$
Thus $\operatorname{div}(G_t\nabla(u\circ\chi_t)+2L_tW)=0$.
At zero $G'_0=-M-M^\top$, $L_0=M$. Write
$S=M:\nabla^2$, $d=Du$. The first row is
$\Delta u=-2\operatorname{tr}(M\nabla V)$. In the next row $G'_0$
and $2L_0W'$ each contribute $-2Su$, so $\Delta d=4Su+O_1$.
The next derivative gives $\Delta D^2u-6Sd$ plus second derivatives
of $u$ and $O_1$. Substitution of $D^2u$ and the first row gives
(6), in particular the **positive** $2c\cdot\nabla\operatorname{tr}
(M\nabla V)$.

One more derivative of the pulled-back equation has third-order
part $\Delta D^3u-8 S D^2u$ modulo order two. In $D^3u$ the first
derivatives are $-c\cdot\nabla d$ and a linear combination of
first derivatives of $u$. The latter cost only order two under
$\Delta$ by the first row. The former contribute $-4c\cdot\nabla Su$.
This leaves $(8-4)c\cdot\nabla Su$, as in (7). The computation uses
the exact differential rows before taking orders. My [independent
program](review/independent.py) also transports a general covector by
$-M^\top$ to check these symbols.

In the quotient by bounded fourth jets, $Su_5$ is harmonic and
constant in the two independent directions $B,c$. A homogeneous
cubic in the remaining real direction cannot be harmonic. Hence
$\Delta d_5=0$. Taking traces gives (10). At a core point write
$B=bT$, $c=c_0N$, $\beta=N\cdot ML$. I obtain
$\Psi_{LL}=-(A/b)\beta$ and $L(DH)=c_0\beta$ using $\nabla_L R=0$.
The two divergence rows then leave only
$W_L=e x^3$, $Z_N=-\beta e x^3$,
$Z_L=f x^3+3\beta e x^2y$ and the prescribed $Z_T$.
Tracing (6) once more gives $12 c_0\beta^2 e$ on $y$ and, after
$e=0$, $12c_0\beta f$ on $x$. For $\beta=0$ the pure $f$ column
indeed survives. For $\beta\ne0$ the two finite-dimensional maps
have locally bounded left inverses. This proves (8) even at zero
transverse shear. The rotational first jet of $B$ transports the test
around the core.

For $j^3(U,V)$ the remaining inequality is diagonal with Laplacian
on the left and at most first derivatives on the right. After
conjugation in $\log r$ the factors in (12) have product bounded
below by $(t+l+1+|\xi|)/(2\sqrt 2)$ for half-integer $t$.
This controls both derivatives in polar variables. Flatness justifies
removing the inner cutoff at each fixed $t$. A small fixed outer ball
absorbs the first derivatives, then $t\to\infty$ kills the interior.
On a saturated tube $R=aK$ and $Ka=0$. The least periods and the
orientation force $a=1$.

### 3. The remaining rank-one case

The core matrix on $(N,L)$ is $\delta L\otimes N^\flat$, $\delta\ne0$,
since differentiation of $B\times K$ interchanges the two transverse
rows with the sign in (13). The ray in the nondegenerate direction
meets every small leaf with nonzero derivative. This proves strict
ordering by the signed primitive and regularity everywhere off the
center. Completing the square by smooth division with a parameter gives
$v^2+g(w)$. Since $g'$ has no other zeros and $g$ has a minimum,
the two coordinate contractions stay in the sublevel. Their lifts
have uniformly vanishing length. This justifies all lower-jet losses
in the supremum normalization, including a flat $g$.

For homogeneous degrees five and six the symbols in §2 acting on $u$
have trivial common kernel. On transverse harmonics the last test
is a nonzero multiple of $\partial_x^2\partial_y$, injective on
the two powers of $x\pm i y$. The divergence of $U$ therefore
controls $L\nabla^5 U$ after commutation. In a normalized limiting
fifth jet, $U$ has only an $L x^5$ term. Then $V_T=0$, $V_N$ is
harmonic by (5), and (6) equates a multiple of $x^3$ to
$4c_n\delta\partial_x\partial_y V_N$. Taking a trace kills the
harmonic side, so both sides vanish. Divergence leaves $V$ in the
same one-dimensional space as $U$.

I checked (16) by tracing two derivative slots of $V$ **before**
transport. The top pressure gradient now contains
$\nabla^4\operatorname{tr}(M\nabla V)$, zero in the limit by
$N\cdot ML=0$. The slot and output terms involve $M_{NN},M_{LL}$,
also zero there. Hence $Df_*=o(1)$ and $De=f_*+o(1)$. Integrating
for each fixed time on the compact invariant set and then taking
arbitrarily long times gives $f_*=o(1)$ uniformly. This avoids a
derivative of an uncontrolled small error.

On $H=\mathrm{const}$ each interval has equal endpoint values of
the signed primitive. At a singleton its derivative along the slice
must also vanish. Thus a short $L$ segment reaches a fiber with
$DH=0$, where $K=(A/F)B+o(1)L$. Now $Ke=o(1)$ there. For the mean,
(17) reconstructs the parallel part from a period integral with
denominator exactly one. Differentiating five times costs at most
five jets by (2). The vertical return differentiated in the starting
normal direction thus gives $\langle e\rangle_K=o(1)$, since the
parallel part is multiplied at top order by the vanishing axial
component of $K$. Returning along $L$ uses the uniform bound on
$Le$. This contradicts the normalized supremum.

### 4. The independent finite-order route

I checked the finite prolongation in [X79](../X79/type/two_step.md)
against S6 lines 505–551 and Q5 §5a. Only the polynomial identities
and a bounded projection through degree five are needed from the
analytic calculation. The first prolongation imposes
$\kappa\Delta W_1=2M:\nabla^2H$ on the solenoidal transverse field.
The stream $\lambda\bar\zeta\zeta^4/(2i\kappa)$ lifts $H=\zeta^4$
with cost $O(|\lambda|)$. The $s^3$ obstruction is
$-16\kappa\lambda\zeta$. For zero $H$, the $s^2$ obstruction on
the three remaining columns is $-6\gamma X_1^2$ and
$24\kappa\lambda\zeta^2$ with its conjugate. These three quadratic
directions are independent. This gives (21)–(22), including the
losses as the two pivots shrink, with no analytic regularity assumption
on the actual solution.

A finite leading form has fixed sign by comparing rays on one leaf.
One ray with nonzero leading coefficient meets every small leaf
transversely, so the primitive is a regular label away from the core.
Its zero Hessian forces the relative transform to tend to zero by
Q5 §2b. The transform is smooth and nonzero on the punctured interval,
so open subintervals with nonvanishing derivative approach zero.
Irrational leaves are dense on each such subinterval. This is where
(19) is available. For (18), choose a ray avoiding the zero sets of
$Q,Q_{yy}$ and the trace-free Hessian. Its existence follows because
an everywhere scalar homogeneous Hessian of degree $d-2>0$ would
vanish. The field formula in §1 of angular_jet gives the claimed
orders (20).

In (23), regard the rows as a differential module over
$\mathbb R((r))$. The span of the curvature rows and all their
covariant derivatives is stable under both row operators. The sign
of their commutator depends on order, but the row space of the
commutator is exactly the one killed in the quotient. All coefficients
have angularly constant Laurent series because the background is
formally rotational and the pivots have finite order. In a quotient
basis, commutation says that the radial derivative of the angular
matrix is a commutator, so its characteristic polynomial has
constant coefficients. Each row in its Cayley–Hamilton relation
is a finite linear combination over the Laurent field of rows
annihilating the actual solution on the open shells. Truncating those
combinations beyond the largest pole needed gives (24) at **all**
solution radii. This reasoning needs no uniform shell thickness.
The periodic multiplier then gives the asserted derivative bound,
including degree zero and one treated separately.

Contracting (21) with $K$ now bounds $H$ after absorbing a factor
$O(r)$, proving (25). I also checked the later-height variant.
Opposite-ray subtraction in (28) gives the order $d-2$ for the
pressure derivative as an upper bound. Differentiating the leading
source with respect to $h$ gives $(d-1)(d-2)/x^2$. Thus if $w_j$
is the first height derivative, $j\ge d$, it cannot depend on $x$
alone. The identity $L(DH)=[L,B]H$ gives $\gamma$ of order $j-1$
on a suitable ray. The exceptional stream contracts against
$K\cdot N=O(r^j)$, and every term in the twist multiplied by the
larger ratio $q$ has a height slot, costing $N\cdot e_y=O(r^j)$
on that stream. These factors suffice even though (25) for the
whole tensor has to be replaced by the split estimate at lines 394–401.

The angular limit can be taken distributionally in the highest
derivative. For $l=i n\ne0$ I recover $2(1+l^2)a/\rho^2=C_y/l$
from the two mixed derivatives of the axial component. The derivative
in height gives $2l^3 w=C_{yy}(0)$, a real multiple of $w$ on the
right. Thus $w=0$. At $|n|=1$ horizontal translations and tilts
match both transverse values, and the recurrences kill the rest
through order three after subtraction. The mean of strain and its
first two derivatives vanishes by differentiating the period integral
of the pulled-back metric. With the initial value and skew gradient
fixed, the Killing identity therefore kills the entire normalized
limit. The finite system yields equality in a neighborhood of a whole
circle. Transversality on each nearby torus and Q5 §5d propagate it
to a shell. Q5 §5c propagates it back to the core.

### 5. One-direction powers, roundness and smoothness of the root

I checked the separate estimates in cylindrical.md as well as the
stronger (39). For (30) invariance bounds the first three derivatives
on the orbit. Integrating $Kn=(\nabla\Psi\times B/F)n$ with zero
mean gives the stated bounds after zero, one and two spatial
derivatives. The four parameters of the fitted line are nonsingular
by the two translations and two tilts. In (33) the second derivative
bound uses $(d-3)/(d-2)\ge1/2$. A third derivative with a height slot
has zero limit in the radial case. Through two differentiations the
products in $T_i$ cost powers strictly above one in $M$.
At third order the only borderline term with a coefficient of order one is
a third derivative of a direction ratio times a first derivative of
the solution. It improves to $o(M)$ for a height slot. Differentiating
the exact return gives the mean estimates because all nonlinear
terms have at least two small factors, with the worst two second
derivatives costing $M^{8/5}$. Replacing the angular derivative at
third order costs $M\,o(1)$ without any subsequent time derivative
of that error. In the mixed derivative test of §4 and its height
derivative the last error in (35) enters with one and two height
slots respectively. The inverse multiplier off the fitted modes
is summable. This proves the first estimate of (32), then periodic
interpolation and the two more recurrences give the others. Therefore
$M=a_i^{d-2}$ eventually, proving (31).

For the general root argument take a nonvertical ray with $Q>0$.
Opposite intersections at the same signed-root magnitude are on
the same leaf. Thus the profiles are even smooth functions of
$t=h^{1/d}$. The squeeze bounds their $\Psi$ derivatives, so the
Taylor coefficients below the divisor order in the differentiated
profiles vanish. On cones where $Q>0$ the polynomial gradient lower
bound permits division in the force equation modulo flat terms.
Subtracting opposite-ray values of $\Delta^* h$ gains one power of
$t$ from parity before dividing by the difference of the squared
radii. Hence $p'=O(t^{d-2})$ and the leading planar equation is
$\Delta Q=C_0 Q^{1-1/k}$, $d=2k$. Integration on the unit circle
gives $C_0>0$. Polynomial factorization makes $Q=P^k$ with $P$
quadratic. The positive branch fixes the sign of $P$ even for even
$k$, since the polynomial identity for $\Delta Q$ would change sign
at a negative value. The differentiated equation makes all nonzero
eigenvalues of $P$ equal.

For the one-direction alternative take the minimum on parallel
lines off center as in finite_label.md. The normalization by all
jets below $d$ guarantees a nonzero lower coefficient and bounded
rescalings on every fixed ball, with convergence in $C^d$ by Taylor's
formula. Use (31) for radial powers, or (39) with the quartic
modification for arbitrary tilt. In (37) this removes the curl of
the fitted rotation since its pairing with itself after curl is
zero. The limits solve (38) even at zeros. Factorization there
gives $c((X_1+b)^2+e)^k$ with $e\ge0$, since a nonnegative quadratic
with top $X_1^2$ has no linear part orthogonal to $X_1$. Substitution
forces $e=0$ and stationarity forces $b=0$, contradicting the lower
coefficient.

For the surviving $Q=\alpha^k r^{2k}$, $C_0=4k^2\alpha$. I checked
(86) in the polar series ring. With $S=\mathbb C[[x,y]]$ the factor
$\widehat{\mathcal A}(x,V)$ belongs to the finite algebra $S[V]$
by grouping the powers modulo $k$. Its $k$th power lies in
$\operatorname{Frac}(S)$ and is integral, hence belongs to $S$.
Its constant term is nonzero. The preparation argument at lines
146–157 proves the factoriality used here. Comparing prime
multiplicities in $W^k=H^{k-1}\widehat{\mathcal A}^k$ forces $H$
to be a $k$th power. Its root with leading term $\alpha r^2$ agrees
with the polar series, since the latter ring is a domain. The polar
remainder loses at most one radial power per Cartesian derivative,
which proves smoothness with longitude as a parameter. Q5 §4a now
gives a regular flux coordinate with $\psi_v(0)>0$. Differentiating
$w=\sigma k v^{k-1}/\psi_v$ proves strict monotonicity, so open
rational plateaus are absent here. Multiplying the profile equation
by $\sigma k v^{k-1}$ gives the coefficient $-4k^3\alpha$ claimed
at line 176.

### 6. Convergent controls and uniqueness

For $\Psi=v^k$, $B=(\Psi_y e_\rho+A e_\phi-\Psi_x e_y)/\rho$,
the current is $-A'B+(\Delta^*\Psi+AA')K/\rho^2$ with primes in
$\Psi$. Thus the original force row after clearing $\rho$ is
$$
 \rho\Delta(v^k)-\partial_x(v^k)-k\rho G(x,v)v^{k-1}=0 .
$$
This gives (88). For (87), $A=1$, $G=4k\rho^2$, so
$\operatorname{curl}B=4k^2 v^{k-1}K$ and the pressure derivative
has the required sign. The poloidal divergence cancels identically.
The positive quadratic part gives embedded nested ovals in a small
meridian, with nonzero azimuthal field. Since $F_x(0)=-2 A(0)^2$,
strength varies on every small torus. Rotation preserves the leaf
coframe and is primitive longitude in the rotational marking. This
verifies the angular condition, including closed lines.

Linearizing the planar equation at $\alpha r^2$ gives the diagonal
$4\alpha[ab+(k-1)(a+b-1)]$ on $z^a\bar z^b$, $z=x+i y$.
It controls both first derivative costs and the mixed second
derivative cost $4ab$. With the lane's weighted absolute coefficient
series, division of the nonlinear residual by $t^2$ gives exactly
the majorant in finite_control.md lines 66–73. The right side has
no constant or linear term in the unknown at $t=0$, so the analytic
implicit function theorem and induction prove convergence for any
of the specified analytic profiles. These profiles need not all
have varying pressure. The family (87) does.

For smooth profiles the same positive diagonal forces identical
Taylor expansions of two smooth normalized solutions. In the
primitive variable the derivative of $k v^{k-1}G$ is bounded by
$C/v$ between the two positive roots. This gives the claimed
inverse-square potential for the difference. In dimension two the
two conjugated factors have shifts $t\pm |n|$, and the half-integer
gap controls $t$ on the left even for the zeroth-order potential.
The cutoff proof of §2 gives local equality. This proves uniqueness
conditional on existence for smooth profiles.

**Additional referee observation.** With these rotational data
$v=r^2 W$ for a smooth positive $W$. Indeed (89) preserves divisibility
by $r^2$ degree by degree. The gradient square of a multiple of $r^2$
is divisible by $r^2$, and the diagonal inverse preserves the ideal
$(z\bar z)$. Taylor remainder estimates after division by $r^2$
then give smoothness, including for a flat remainder. My finite
checks used this form directly in the original force row. With
$\alpha=1$, the degree-$n$ solve for $W$ after division by
$(r^2)^{k-1}$ has diagonal $4k[k(n+1)+ab]$, $a+b=n$, from
$\Delta((r^2)^k z^a\bar z^b)$ and the variation of $v^{k-1}$.
This also tests a nonconstant $A$ with
$AA_v=2k^2v^{2k-2}$ and $p_v=-(4k+2)k^2v^{2k-2}$ at $k=4$.
This observation is optional for the lane verdict.

### 7. Pilot and failed routes

For the [pilot](brief/pilot.md) the signed difference of squares is
$-2m\int r^{-2t}(|v_m|^2)'dr$. Integration by parts gives the
stated $-4mt$ term. For the missing zero angular output the Hardy
bound gives ratio at most $(t+1)/(t-1)\le3$. The shifted output
lies in the retained set on the support of the smooth cutoff by
$4\delta<\inf|w|$. Differentiating that cutoff gives the stated
$4m\chi\chi'$ integral, absorbed using $|mk|\le2m^2$ and
$\sup|rw'|\to0$. In the disk the leading contravariant and covariant
pairs of $U$ follow by inverting and transposing the first displacement
matrix in Q5 §4a. Taking the disk curl of $\mathcal L_D U^\flat$
gives $DG$, while $-dh_\psi\wedge d\psi$ gives $+\partial_\theta
h_\psi$ in these coordinates. The leading pair from differentiating
$DX$ has curl $-w\sigma z_x$ modulo the listed errors, doubled
in the transport equation. This verifies (2) of the pilot.
Pairing with the invariant defect derivative and then projecting
controls the indicated disk gradient. The final radial absorption
uses the flat, outer-cutoff setting of lines 14–16 and (2) of the
main continuation proof to bound $D^2 U$ after the smooth change
of speed. It gives no elliptic estimate for $u$ in an arbitrary
elliptical logarithmic weight. The pilot is unused by the theorem.
Likewise lack of a nonflat Laurent pivot for flat primitives limits
that proof alone. No general impossibility of these other methods
is established.

## Errors and overstatements

I found no material mathematical error. The following details should
be kept explicit when extracting the results.

* [flat_frame.md, 109–110 and 206–210](flat_frame.md#L206) uses (53)
  at index $j-1$, including index five if (57) is read at $j=6$.
  The third-order differential identity (7) can be prolonged twice
  directly at that index. Alternatively use $j\ge7$ throughout the
  subsequent estimates, as [flat_modes.md, 73–74](flat_modes.md#L73)
  already does.
* [flat.md, 60–69](flat.md#L60) uses zero jets on the **whole**
  selected orbit. Apply the local estimate there at every point
  and shrink by compactness to an invariant neighborhood before
  propagating on a transverse torus. A patch meeting only part of
  one fiber would not justify coverage by closed magnetic lines.
* [result.md, 33–43](result.md#L33) uses vanishing of the primitive
  **after subtracting its core value**. The quartic condition is in
  the conserved coordinates. The finite-order root result requires
  zero primitive Hessian and a circle, possibly supplied by Q5.
  It makes no assertion about a flat primitive having a smooth
  finite root.

## Reproduction and evidence

From the repository root, on cores 8–11 with the 2 GB cap, I ran

```sh
export SW_MEM_GB=2 SW_CORES=8-11 SW_THREADS=1
cp swarm/X154/check_coefficients.py swarm/X154/review/replay.py
swarm/sw run X154 swarm/X154/review/replay.py > swarm/X154/review/replay.txt
cmp swarm/X154/check_coefficients.txt swarm/X154/review/replay.txt
swarm/sw run X154 swarm/X154/review/independent.py > swarm/X154/review/independent.txt
```

* The timed replay took **6.13 s**, peak RSS 74,428 KiB. The
  [replay](review/replay.txt) agrees byte for byte. I removed the
  identical temporary program copy. The rank controls use widths
  zero through three. The degree-ten roots at $k=2,3,5$ check the
  original force row through degrees 10, 12, 16 respectively.
* [My independent script](review/independent.py) took **4.65 s**,
  peak RSS 72,092 KiB. [Output](review/independent.txt) covers the
  material divergence symbols, the two circular coefficients, the
  cylindrical metric calculation, and degree-twelve disks at
  $k=2,3,5,4$ through primitive force degrees 12, 14, 18, 16.
  My initial symbol test omitted $-c\cdot\nabla d$ in $D^3u$,
  giving 8 in place of 4. Restoring this term and reducing the
  trace of $d$ by (5) fixes the test as derived in §2. The analytic
  estimates and the large finite band were checked by proof.
* I checked `git ls-files` for all lane sources and output, the S6
  strategy, the Q5 review, X79's calculation and the graph files
  cited here. The referee files are new and uncommitted as required.
  Include them with this review when merging. No cluster work is
  required.

## Relation to the graph

Use the angular filling and notation in **Verdicts**. In the graph's
full-profile convention the pairing is sometimes called $F$. Here
$A$ always denotes the pairing. The following text is proposed for
the merge.

1. **Formal symmetry of a circular axis · new, proved, ACCEPTED.**
   In any such angular filling with a Euclidean circular magnetic
   axis, the free primitive $K$ agrees to every order with the
   unit angular speed rotation about the normal through its center,
   oriented by $K$. On the dense nonzero-speed branch the smooth
   scalar defect $\langle(\operatorname{curl}B)\cdot B/F\rangle_K-
   (\operatorname{curl}B)\cdot B/F$ is flat there. No pressure,
   transform or arithmetic guard beyond the filling hypotheses.
   Evidence X154 circle.md (80)–(83), review §1 and Q5 §§1–3.
   This extends Q5 §4c beyond zero Hessian. The action and constant
   strength inputs are already Q5 §2, related to [950a3d5f],
   [d062b43e], [cd3e43ce] and [caa0259d].
2. **Smooth rotation from agreement to all orders · new, proved,
   ACCEPTED.** In that setting, agreement of $K$ with the rotation
   to infinite order on the circle implies equality in a neighborhood,
   in every rank of the transverse Hessian of the primitive.
   Thus a circular axis suffices. Both the magnetic field and each
   given torus are invariant under that rotation throughout the
   adjoining connected interval of regular tori with $A\ne0$.
   Pressure plateaus, arbitrarily slow phase and transported
   closed-line defects are allowed initially. Evidence X154
   continuation.md (1)–(12), rank_one.md (13)–(17), flat.md and
   its five supporting proofs (39)–(78), zero_hessian.md (79),
   this review §§1–3 and review/flat_audit.md, Q5 §§3b,5c–d.
   Separate finite-order evidence is angular_jet.md and
   cylindrical.md (18)–(38), review §§4–5, using the guarded
   polynomial calculation of [936d52e4] and Q5 §5a.
   This strengthens the local circular conclusion relative to
   [256043c4] and Q5 §5b. In the full-profile setting it implies
   the area criterion [6628b8e7] on the corresponding shells.
3. **Consequences for axis tests · new consequences, proved,
   ACCEPTED.** Item 2 holds without assuming a circle if the
   primitive Hessian vanishes and $c_4=d_4=e_4=0$ in the conserved
   coordinates of S6 lines 895–911. Then the quartic is zero.
   This includes order greater than four and a flat primitive.
   In the definite disk with $w_0\ne0$, the contact test
   $\kappa',\sigma'=O(l^6)$ at one point in centered arclength
   also suffices for actual rotation on this component. Evidence
   Q5 §§3c,4c,6c, items 1–2 and 4 here. The latter is the smooth
   angular application of the contact strategy related to [f169f79b].
4. **Finite slow order · new, proved, ACCEPTED.** At a circular
   axis of radius one with zero primitive Hessian and finite first
   degree $2k$, $k\ge2$, write
   $\sigma(\Psi-\Psi_0)=v^k$, $\sigma=\pm1$. The positive root
   is smooth and $v=\alpha((\rho-1)^2+y^2)+O_3$, $\alpha>0$.
   It labels the given tori. The signed relative transform in
   toroidal flux is strictly monotone close to zero and vanishes
   there to order $k-1$, excluding rational plateaus there. In
   this label $p_v,A_v=O(v^{2k-2})$ and
   $AA_v+p_v=-4k^3\alpha v^{2k-2}+O(v^{2k-1})$.
   Evidence X154 finite_label.md (84)–(86), review §5, the orbit
   estimate (39) with zero_hessian.md §1 and Q5 §§2,4a.
   This supplies a definite label and shape absent from the
   weighted sufficient condition in Q5 §13h.
5. **Analytic rotational controls · new, proved, ACCEPTED.**
   For every such integer $k$ and analytic profiles with $A(0)>0$
   and the orders and leading relation in item 4, there is a local
   real analytic rotational solution with $\Psi=v^k$, the stated
   root normalization and nonconstant angular strength on every
   sufficiently small torus. Taking $\alpha=A=1$ and
   $p=p_0-4k^3v^{2k-1}/(2k-1)$ gives varying pressure throughout
   the punctured interval. At fixed smooth profiles and this
   normalization such a smooth rotational germ is unique if it
   exists. Evidence X154 finite_control.md (87)–(89), review §6,
   check_coefficients.py and review/independent.py with respective
   outputs for finite checks. Complements the rank-one controls
   of Q5 §4e.

The other estimates in the verdict table are supporting evidence
for these entries. The periodic Laurent argument is new relative
to [936d52e4]. The coefficient checks are finite evidence, and the
pilot does not add an equilibrium theorem. No contradiction with
[121e6f10] or [c94dfb8a] arises. These concern particular-branch
finite germs with different hypotheses. X154 uses an actual filled
tube and supplies no finite-stage exclusion of moving axes.

## What it answers

The brief targets exactly the gap between formal rotation at the
core and the open shell required by Q5 §5c. It is fully answered
and the formal premise can be reduced to circularity. With $A$
nowhere zero on the regular interval this gives the whole conclusion
of Question 1 for that branch. For analytic $B$ and globally
nonconstant pressure, once local rotation is known the analytic
continuation argument of Q5 §1b also applies across zeros of $A$.
For smooth data the zero transition is outside this review.

Keep [5c4e1065] open in general. This result covers a Euclidean
circular subclass on the indicated component. It proves neither
the finite assertion [5120c321] used in [190c9e49] nor the general
hierarchy coverage in [00ab7b15]. The angular assumption all the
way to the core is essential to the argument, so the interior-shell
question [3899a3d5] also stays open. The analytic controls are
rotational and do not answer the nonsymmetric construction problem.

## Open questions

* In an angular filling, can a noncircular closed core have a
  rank-one primitive Hessian, including a flat residual minimum in
  the null direction? Can it have a zero Hessian and a quartic
  with $(c_4,d_4,e_4)\ne0$ in S6's conserved coordinates?
* For a definite primitive with a rational transform constant on
  an initial interval, do the forced equations compel circularity
  even when the transported term contributes to the low degrees?
* Can equality on an inner rotational shell fail to extend through
  the first regular torus with $A=0$, allowing a flat zero or a
  whole zero interval?
* Within the rotational class, can the primitive be flat at the
  axis yet have nonzero differential on every sufficiently small
  regular torus with pressure varying arbitrarily close to the core?

## Tools and techniques

The extra solenoidal variation $[R,B]$ makes the differentiated
divergence a usable pressure equation, leading to a trace estimate
without division by shear. The Laurent quotient bounds angular
derivatives on disjoint thin solution intervals. In the flat case,
fitting the rotation on one orbit gives errors relative to the
primitive derivatives at the selected point. Together with the
integrated support estimate and the finite separation of the three
polynomial directions this permits differentiation at a fixed
integer frequency. These methods have different guards and can
be used independently.

## Next steps

Prioritize circularity in the outstanding slow classes. In the
quartic case compare the trace of the transported quartic on
opposite transverse rays with the affine averaged current after
retaining the frame and twist terms of the moving core. Test
whether this adds a constraint independent of Q5's mean-subtracted
moment. The circular proof does not bound those terms on a moving
axis. For nonzero phase, target the residual resonant axis equations
directly. Any route proving a circle now feeds item 2 immediately.
For the regular transition use the separate X155 problem, since the
normalization $B\cdot R/A$ used here is singular there.
