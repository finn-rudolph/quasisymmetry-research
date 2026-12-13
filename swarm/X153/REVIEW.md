# X153 referee review · 13 December 2026

**ACCEPTED.** There is no real analytic transcendental lower orbit in
[the brief](BRIEF.md). The base and just $Q_2,C_{32},Q_3,C_{43}$ as
identities suffice. This closes the real analytic part of
[$(T_p)$](../../knowledge/graph/0b7ac780.md) one level earlier than asked.
It leaves the exclusion of **algebraic** moving orbits to a separate argument.

Reviewed X153 at `99d9ad4`. I read [the proof map](theorem.md), the six
proofs, the programs used in them, the brief, pilot, notes and result.
This is a repository lane. The definitions in the brief and X28 apply
directly. [Reproduction and evidence](#reproduction-and-evidence) below
distinguishes replays from my calculations.

## Verdicts

Use arclength $s$, $D=d/ds$, X28 Theorem B on the toroidally independent,
zero-mean particular $\beta$ branch, $B_0=\eta=1$, $I_0=0$, $n=\nu\ne0$,
fixed profiles, $X=-n\sigma$, $p=P=Dk/k+X$, $T=\tau-I_2+n/k^2$,
$G=p^2+T^2$. Here $p$ is a jet coordinate. The pressure derivative
$\mathrm{pp}=p_\psi(0)$ can vanish. The polar angular rate below is a
different variable from the physical $\beta$. No reflection, period or
closure of the axis is used. In each ACCEPTED verdict the evidence is
complete for the scope stated.

### 1. Equations, reductions and the zero norm · ACCEPTED

[Theorem, lines 26–59 and 87–110](theorem.md#proof-and-reading-order),
[verify_rows](verify_rows.txt), [my comparison](review/rows_check.txt).
Over characteristic zero with $kn\ne0$, all six raw rows through level
five agree on **free** $P,T$ jets under the base equations. In particular
the agreement includes offsets and all profile coefficients. My exporter
uses [M23](../M23/engine_p.py) with $k,k'$ and its equation for $k''$.
I inverted angular differentiation on cubics using
$-(\partial_\theta^3+10\partial_\theta)/9$ and checked the force source.
In the degree-three determinant only degrees $i+j+l=5$ of the original
shape, shape and longitudinal factors contribute. I took that convolution
before multiplying. Only after forming the rows did I put $k'=k(p-X)$.
In order $Q_2,C_{32},Q_3,C_{42},C_{43},Q_4$ I get
46, 384, 1232, 7118, 3396, 15791 terms in exact agreement with X87.
The lane's Q5 disk comparison also passed.

For $G\ne0$ I solved first for $D\alpha$ and then $D^2\beta$ from the
unreduced rows on free angular jets. The pivots are $8G/3,-G$.
The pullbacks are $0,0,R$ for the first three rows, with $R$ unscaled
here. I independently rebuilt the differential subtractions for $C,M$
and applied the [recorded multipliers](../X151/drop43.txt) to $C_{43}$,
getting the identical 2241-term $N$. Each jet replacement changes the
row by a multiple of a derivative of $3Q_2/(2k^2)$. Only necessity is
used. No $C_{42}$ or $Q_4$ enters. The seven polar functions and the
eight state functions generate the same field since the first and
second jets follow by differentiation and the change of velocities
is invertible. Restriction of identities to the analytic germ gives a
prime ideal stable under the regular flow.

If $G\equiv0$ on a real germ then $p=T=0$. Substituting
$Dk=-kX$ and $DX=X^2+n^2(1-k^{-4})$ gives the first integral
$k^2(X^2+n^2)+n^2/k^2$. This proves algebraicity directly. For other
real analytic moving germs one may restrict to $Gk'\ne0$ and extend
the resulting polynomial identities by analyticity.

### 2. Large tilt, Lemmas H and L · ACCEPTED

[H](horizon.md), [L](lifts.md), [horizon checks](verify_horizon.txt),
[lift checks](verify_lifts.txt), [my chart check](review/chart_check.txt)
and [series check](review/sections.txt). Complex constants are allowed.
On $kG\ne0$ the base and just the three rows through level four exclude
a place with transcendental curvature residue, $1/G\to0$, and
$(p,T,\alpha,\beta,D\beta/X,1)/X\to0$. H supplies the conditional
dimension bound two and the complete list H1 and H2 with either sign
(coincident H2 signs for $d=0$). L excludes both lifts.

* I checked the polynomial field back on the open chart, including the
  auxiliary coordinate. The inverse-curvature axis lies in the image
  closure by transcendence of its coordinate. Its endpoint belongs
  to the proper section $\ell=k^{-2}=0$. Invariance extends because
  the multiplied field is regular and differentiates every identity
  of the dense open set. The nontrivial valuation and the transcendental
  residue require dimension at least two.
* At this endpoint the homogeneous series works even in higher
  dimension. The projection onto $u,v,b,s,y,w$ is invertible on the
  six-mode graph. In a quotient satisfying the residual, its $a$
  derivative $-45/2$ eliminates $a$ at first order. Products of the six
  remaining linear modes have strictly larger absolute weights than
  $1/2$. The first nonzero graded term of the displacement from the graph
  would have weight $1/2$. Thus the graph contains the completion.
  Projection in the finite quotients imposes the individual homogeneous
  equations. The coefficient checks through half-index 24 include all
  resonances. The product $CY(A^2+B^2)=0$ follows also by taking the
  first respective coefficients of the three factors. The divisions
  in the $h$ removal are polynomial, with the lost row retained where
  needed. In the nonisotropic chart multiplying the monic relation by
  $B^2$ can only weaken the test. Even this gives $(B^2+1)^2=0$ in
  the original $A=1$ variables. The surviving slots match H1 and H2.
  The formal containment descends since the explicit curves are
  algebraic and completion is faithfully flat.
* At a moving point fixing the base variable by a short flow is valid
  since the base velocity is nonzero and the open factors evolve
  multiplicatively. For H1, both $y$ and $u^2+v^2$ are of first or
  higher normal order. For H2 the latter is at least quadratic. Thus
  $c^2=\ell y(u^2+v^2)$ gives $c=o(\epsilon)$ in both cases. The
  fixed projection annihilates the full linearization for every
  $\ell$, including its $c$ column. This justifies the quadratic
  comparison for arbitrary relative rates. At $u=1$ the H1 gcd is
  one. This exclusion needs only the point in the closure.
* The two H2 sections leave $d=0,-21/11,-3/8,-3/4$. At $-21/11$
  the two affine equations in $h$ are incompatible, and at $-3/8$
  the first projected quadratic is nonzero. At zero the norm test
  forces $\Pi=0$. The second projection leaves the two alternatives
  $V=0$ or $S=0$ with $U=1$. The degree-nine filter kills the entire
  quadratic at $y=1$ for all $\ell$ and the cubic is nonzero in both.
  For $-3/4$ and $\Pi\ne0$ the auxiliary graph solves the equations
  modulo $V^4$ uniformly. The relation $c=n\ell w/\Pi$ at $y=1$
  gives $c=o(V^3)$, so the sixth residual's $867195V^4/244$ survives.
* At $-3/4,\Pi=0$ the eigenvalue and recurrence checks at $y=16$
  leave only H2. In particular $L_1=0$ forces $L_2=L_3=0$ by
  $r_6,r_9$, and $L_1=1$ gives incompatible $r_8,r_{10}$.
  On the finite normalization no divisor above the boundary can
  collapse to this point. Minimizing $\operatorname{ord}(c)/
  \operatorname{ord}(\ell)=e/f$ over those through its fibre makes
  $c^f/\ell^e$ regular there by normality, with nonzero restriction
  on a minimizing divisor. Its logarithmic rate $-f-2e$ contradicts
  $2q/r\ge0$ on that curve. The formal-flow argument at
  [L, lines 239–250](lifts.md#L239) correctly extends the derivation
  to the normalization and preserves the relevant primes.

### 3. Proposition P · ACCEPTED

[Directions](directions.md), [driver output](verify_directions.txt),
[my limit tests](review/faces.txt). Allow complex profiles on $kG\ne0$,
using the base and the four stated rows. If $G$ is transcendental over
$\mathbb C(k)$, the closure has dimension two. At every discrete pole of
$G$ over generic $k$, $p$ has a pole and
$(X/p,T/p,\alpha/p,\beta/p,D\beta/p^2)\to(0,-j,0,2j,-4j)$,
$j=\pm i$. In particular $k,p,T$ are dependent. The sign can vary
with the place.

1. Keeping the scale fixed until after differentiation makes the leading
   equations valid even at a transverse place. The principal ideal
   $(m,c,z)$ is invariant and the restricted equations have no curvature
   parameter. The two modular computations give an exact upper bound.
   In each degree the rank over $\mathbb Q$ is at least the modular
   rank of the generator multiples. After $s=q^2$ and the linear cut
   the eventual Hilbert function is 16. Before the cut,
   $H(r)-H(r-1)\le H_{\rm cut}(r)$ even with a kernel of multiplication.
   The four planes and three pairs of quadric equations give
   $4+3\cdot4=16$ degrees of distinct surface components. The conics
   are smooth projectively and the quadratic cover is generically
   reduced. A moving direction downstairs would trace a curve and its
   finite preimage would consume further degree. The field need not lift
   regularly through $q=0$ for this argument. The remaining isolated
   directions are stationary. The rational stationary bases and the
   two evaluations of the weight-seven $N$ exclude the additional
   $p=1$ candidates. The largest jet cannot be $D\beta$ alone.
2. On the angular conic the $c$ column only adds a combination of the
   other columns after $c=yz/n$. The normal determinant is nonzero
   generically even if $y$ depends on the conic point. This forces the
   nearby open chart to be empty. At $t=\pm1$ the entire curvature
   axis gives the section $y=0$. In dimension two the four independent
   equations already give a smooth surface germ, so a subgerm of the
   same dimension contains the conic. In dimension one a nonzero $z$
   would have rate $-2$, yet the tangent kernel has zero $z$ projection
   and only rates $0,-2$. The order comparison excludes it.
3. For isolated $T$ dominance the implicit pivots are both 8. After
   eliminating $b,s$ the reduced field raises weight, so the initial
   derivatives are valid. I recomputed the unit ideal at $x=1$ and
   the quartic at $x=z=0$. For the second comparison write
   $I=(X^2,XA,Z,r^2)$ and $J=(X,Z,r)$ in the rescaled notation
   of [P, lines 223–260](directions.md#L223). In particular
   $\widehat\delta X=X^2-XA+2Z+r^2((y^2-1)Z^2-XU b/r^2)$.
   The correction belongs to $r^2J$ since $b/r^2$ is regular.
   There is no missing order-$r^2$ term in $\widehat\delta(XA)$.
   Direct differentiation of monomials modulo $IJ$ reproduces the
   determinant $-880588800$ at $A=0,U=1$ and gcd 104 on the three
   remaining columns at $A=1$. Both comparisons are exhaustive.
4. In the isotropic chart $x=1$, differentiating
   $\ell u^2/(1+2u)^3$ gives zero along H1. The orbit reaches
   $u=-1/2,\ell=0$ in the algebraic closure. The two multiplicative
   cuts there suffice to extract a curve, since their joint tangent
   kernel has dimension at most one. The negative modes at $d=-9/4$
   give obstructions $-3843145/3455336448$ and $183940/30149$
   after the two normalizations. Other $d$ allow only $y=0$ for
   negative modes, already included. The unique positive branch gives
   H1 and its excluded $u=1$ point.
5. In the vertical family the moving $b$ case reaches the full-rank
   normal test at $b=0$. At $b=-j$ the divisor argument is legitimate
   after the other nearby directions have been excluded. The residue
   derivation kills the finite extension of $\mathbb C(y)$, and
   the orders of $u\pm jv$ cannot give the positive rates 2 and 4.
   When $b=1,a=0$ the successive pure terms gain order in $(x,a,s)$,
   whereas the linear $u,v$ terms alternate. Discreteness makes some
   sufficiently high finite derivative decisive. At the final point
   (P), $m=0$ locally leaves just the curvature axis. The principal
   ideal dimension theorem gives dimension two. Extending the
   $1/G$-adic place from a transcendence basis ensures existence.
   Independence of $k,p,T$ would similarly allow a freely varying
   residue of $T/p$ at $p=\infty$.

### 4. Proposition G · ACCEPTED

[Algebraic norm](G_algebraic.md), [driver output](verify_G.txt),
[boundary field](Gboundary.txt), [independent weights](review/chart_check.txt)
and [second limits](review/faces.txt). Real analytic moving germ, real
profiles, $kG\ne0$, same four rows. If $G$ is algebraic over
$\mathbb C(k)$, all state components are. This includes both algebraic
$p,T$ and the exclusion of transcendental $p$. There is no reliance
on Theorem A or M of X151.

* Suppose $p$ transcendental. A pole of $G$ at finite nonzero curvature
  would give a positive-dimensional $m=0$ section. The curvature has
  finitely many values there, so its derivative forces $u=x$.
  The principal list leaves only finitely many points after exclusion
  of the moving vertical family. This part of P works at fixed nonzero
  curvature. In the angular elimination the denominator
  $(4EG+2k^2)T+4nG/k^2$ cannot vanish identically. If the first
  coefficient vanishes the second is a unit in the field.
  Differentiation therefore stays in $\mathbb C(k,G,p,T,X)$.
* At a $p$ pole the Puiseux argument is over an algebraic closure of
  the base, with $D=(p-X)E+Dp\,\partial_p$, $E=k\partial_k$.
  This extension agrees on the finite algebraic field by separability.
  If $X$ is free, use it as a bounded independent variable here and
  include $DX\,\partial_X$. Then $X-jn/k^2$ is constant for the residue
  derivation. This one choice suffices to disprove independence.
  For $X\gg p$, the leading derivative of $c_0p^\mu$ would contradict
  Riccati if $Dp/p\gg X$. For $X=O(p)$ the coefficient
  $2gr^2\lambda^3$ in $C$ excludes $Dp/p\sim\lambda p^r$, $r>1$.
  Consequently the normalized derivations in the two cases preserve
  the valuation filtration, including strict orders. This is where
  using leading derivatives becomes justified.
* I checked both signed weight bounds on the raw reductions, restored
  the profiles in the four stored top polynomials, and recomputed
  the rational ideals in the second limit. For finite $x=X/p$ in
  the first residue field, $(1-x)Ex=x(x-w)$, $w=\operatorname{res}
  (Dp/p^2)$. When $x$ subsequently has a pole, extracting $x^i$
  from each normalized jet contributes $i(x-w)$ before division by
  $x$. This gives the type III multipliers $W+i,-h-W+i$.
  When $g\to0$ in III, $d=0$ and every top term has the small
  signed factor. The next terms must be kept for finite $gx$, including
  zero. I obtained the unit ideal in this case. For $g\to\infty$
  at infinity all three types give an exponent incompatible with
  $h>2$. In II a nonzero decaying $x$ would have $w$ tending to its
  positive decay exponent, outside $0,-1,-2$. The identically zero
  case permits the separate large-$w$ test, since all $Z$ terms then
  disappear. This distinction is needed again at $k=0$.
* In the earlier $X\gg p$ case, if $4EG+2k^2\ne0$, the $X^2$ coefficient
  forces $4E^2G-2EG+dk^2=0$ identically. Substitution gives the two
  limits $3,3/2$ for $W$ in the text. For $4EG+2k^2=0$, bounded
  $\beta/X$ requires $d=3$, $K=H$, so reality gives $b_{11}=0$
  and $W\to-1$. The stated $M/g$ or $C/g$ contradictions apply.
* Thus $x=0$ in the residue field and $g=G/k^2\to-1/4$ at infinity.
  By reality $g$ is nonconstant, so it has a pole above zero.
  There II gives $h\to0,w\to-2$. The restricted field loses its
  $\ell$ dependence. The order-ten test, followed by uniqueness past
  the last resonance, gives precisely (5). In particular $Y=k^2/G$
  has the form $t/(1-t/4)$ with $t$ a constant times $k^2$, proving
  $G=H-k^2/4$, $H>0$ as an identity. Every $p$ pole now permits
  the same zero-place analysis.
* For bounded $X$ I get
  $\beta/p\to j(2+(d-1/4)Y)+(K-H)LY/n$, giving (6).
  A free $L$ forces $K=H$ and $d\in\{0,1/4,1/2\}$. In the $X^6$
  equation only the square of the linear part of the cubic coefficient
  of $D\beta$ can have degree two in $p,T$. Its rank is at most one,
  so it cannot be a nonzero multiple of $p^2+T^2$. The remaining
  $T$ coefficient is nonzero. For unbounded $X=o(p)$, equation (2)
  first forces $K=H$. The alternative $d=3$ fails the match.
  A nonzero limit of $X^2/p$ would have Euler rate $-2$ instead of
  the required limit $2$ at zero. If the limit is zero, both $X/p$
  and $1/p$ are strictly smaller than $\epsilon=\beta_2 X^2/p$.
  In $s=\delta b+(a-bv)b$ the first variation is
  $(4-h+jb_*)\epsilon$. Its required rate 6 is outside the restricted
  angular block's spectrum $2,4$.
* At a remaining $X$ pole the units $p\pm jT$ bound $\beta/X$,
  hence $d=3$. The residue system near zero is exactly the H2
  calculation. For $F=p_0+jT_0$ the $k^2$ equation gives
  $I^2-H+3jB=12nBF$. If $B=0$ the constant equation is impossible.
  Otherwise its left side is real, whereas $jn/4$ is imaginary
  and nonzero. Thus $X$ has no pole on the complete generic fibre
  curve and is algebraic over the base. Riccati would put the
  transcendental pair on a line in its nonsingular conic.
* Finally, for algebraic $p,T$ and free $X$ the same Euler equation
  for $G$ gives the three cases of
  [lines 337–370](G_algebraic.md#L337). The two negative spectra
  at zero force positive orders or zero for $b,s$. With $H\ne0$
  reality on H2 makes $p,T$ constant, leaving $8n^2G/k^4$ uncancelled
  in $3Q_2$. The two $H=0$ cases respectively give a nonzero residual
  and the impossible real constant term $3+3B_0^2$. This closes the
  last independence alternative.

### 5. Last surface, Proposition S · ACCEPTED

[Boundary](boundary.md), [section](verify_P.txt),
[positive branches](verify_unstable.txt), [my products](review/sections.txt).
Under the real regular hypotheses of G, no surface with transcendental
$G$ survives the four rows. The section and positive-mode calculations
up to the application of F work over complex constants.

* $W=x^3\Pi cY/(n\ell)$ has the stated polynomial derivative, including
  the correction from differentiating $x^3$. Its coefficient $-3/4$
  in the residual makes it a regular function of the other coordinates.
  Thus there is no free $W$-axis. The whole $\ell$ axis through the
  signed direction belongs to the closure, giving a proper curve section
  at its endpoint.
* For $N/(Gp^5)$ I verified the three exponent inequalities, which
  allow simultaneous clearance of negative $Y,\ell$ exponents with
  pairs of $c$. There is a distinct check of the resulting polynomial.
  Where $1+v^2\ne0$ use $k^2=Y(1+v^2)p^2$ and the **ordinary** jets
  generated successively by $\delta+(i+1)\lambda$ from $1,v$.
  Exactly 305 raw terms contribute. With $h$ restored the result
  equals $(1+v^2)$ times the 242-term [stored row](n_form.txt) before
  dividing by $1+v^2$. Equality on this dense chart identifies the
  regular signed polynomial also at the cancelling directions. The
  signed extension itself is only needed near $1+t\ne0$.
* The normalized branch has integral exponents in $\delta z=2z$
  since the only resonances are $1,2,6$. The free slots fix the
  solutions at those orders. I checked the unshifted equations and
  both rows by direct convolution, including the substitutions for
  $C,\mathsf W$. I used the lane's column selection and solved again
  over $\mathbb Q$. Undoing the $d$ substitutions and multiplying in
  the original slot ring gives $\mathsf X^7\mathsf Y^7$ at $V=0$
  and $\mathsf X^{13}\mathsf Y^2$ modulo $W_0$ in the second case.
  The second use of $W_0=0$ is justified by $\mathsf X\mathsf YV\ne0$
  and the squared relation for $W$. No claim of lifting a modular
  basis or use of Singular saturation is involved.
* The smaller bases give the five alternatives in
  [lines 181–225](boundary.md#L181). For the H1 alternative the
  transition to tilt coordinates is regular where $x\ne0$. For the
  extra $W$ branch the formulas for $c,\ell$ have zero normal
  differential at $t=2$. The nonzero six-row determinant therefore
  excludes a surface also in the full chart. The other nonconstant
  possibilities are (I) and the angular graph. Substitution proves
  tangency, and uniqueness for the prescribed slots puts the branch
  on the corresponding graph. Identities on this formal branch hold
  on the algebraic component by injection into its completed
  normalization.
* For $Y,t$ both varying, $\delta\log(Y+4)\to-2$ makes the logarithmic
  rate of every nonzero rational function finite at that place.
  A pole of $t$ contradicts its cubic growth, while a limit $\pm1$
  gives the wrong sign for the rate of $t\mp1$. At $t=0$ the angular
  block has eigenvalues $-1,-3$. Its nonlinear terms belong to
  $(t,b)$ times the maximal ideal. In particular a slower approach in
  $Y+4$ cannot supply an independent forcing. F applies here and on
  both lines (A0).
* I checked the positive-branch step [lines 289–327](boundary.md#L289)
  also for a singular surface. In every finite local quotient products
  of generalized eigenvectors have the summed eigenvalue by Leibniz.
  Generalized eigenspaces map onto the corresponding spaces downstairs
  by primary decomposition. Compatible lifts of the cotangent basis
  generate topologically. The ideal $J$ of the lifts with nonpositive
  real part is stable by projection in those quotients and closedness.
  If the quotient by $J$ had finite length, take finitely many monomials
  spanning it. Modulo any power of the maximal ideal, arbitrary products
  of generators of $J$ times this **same** list span by iterating the
  reduction. The real parts would have a common upper bound. Every
  $f^k$ from the local fact is nonzero by injectivity of the original
  domain into its completion, even if that completion splits. Its
  initial term has eigenvalue $kg(P_0)$, a contradiction. The quotient
  has only positive cotangent rates so $\ell$ dies in it. Since the
  proper section has dimension one, a minimal prime of maximal dimension
  supplies a formal invariant curve branch of that section. This proof
  does not require the whole surface to have an integral grading here.
* For the conic at $Y=0$ take $f=Y$. For (I) take $f=t-1$.
  The spectra and joint kernels give just the rates in
  [lines 338–343](boundary.md#L338), including the exclusion of the
  positive irrational rate at $b=2$. The augmented recurrence tests both
  rows at each resonance. The conic gives a varying angular curve, and
  $b=1$ gives (A0). At $b=2$ the two incompatible cubics exhaust the
  nonzero leading direction. At $b=3$ the unit ideal with $X_1=1$
  and $51Y_1^3$ with $X_1=0$ leave only the rate-six line (A0).
  Thus the required branch in the section is impossible.

### 6. Fast equilibrium, Lemma F · ACCEPTED

[Fast point](fast.md), [lane check](verify_fast.txt),
[my calculation](review/fast_check.txt). For a surface as in F with
real fixed profiles and the same four rows, the stated invariant branch
in $c=0$ through (F) with nonconstant $v$ and limiting $-\delta v/v$
equal to 1 or 3 is impossible. This is a local obstruction at that point.

The field $\Delta$ has strictly positive integral spectrum, with 1
semisimple. The surface is irreducible of finite type over $\mathbb C$.
At a closed point its completed local ring is equidimensional of
dimension two. One way to see the point about branches is to use finite
Noether normalization over a plane. At the image point completion of
the finite algebra splits into the completed local rings over that
point. It stays torsion free over the completed plane, by flatness
and embedding the finite torsion-free module into a finite free one.
Every minimal prime thus lies over zero. Since $\ell=0$ cuts properly,
no such branch is contained there. A prime of the completed curve
contains a minimal prime, which is invariant by the differential
radical argument in L. The chosen square root is a unit times $c$,
so $z$ is a nonzero eigenfunction on this surface branch.

The eigenvalues on the $m$-th maximal-ideal graded piece are at least
$m$. Hence each fixed generalized degree stabilizes. After lifting
generators, each homogeneous part of a relation is a finite polynomial
relation, by projection and separatedness. This proves the asserted
algebraization of the grading. Its dimension is two by completion at
the vertex. Dividing homogeneous elements by powers of $z$ gives the
degree-zero field of transcendence degree one, since $z$ is
transcendental over it. The nilpotent part is locally nilpotent on
the graded ring and on its localization by $z$. No such assertion on
arbitrary quotients of field elements is needed. The polynomial-log
substitution therefore works for every coefficient used. A nonzero
derivation on this field has constant field $\mathbb C$ by separability.

I independently inverted the scalar factors of the indicial matrix as
operators $\partial_w+c$ on polynomials. For $c\ne0$ the inverse is a
finite geometric series on any polynomial. For $c=0$ integrate and
supply a free constant. No log-degree bound is used. This recovers
$N_1=-32V_1$, the slope equation at order two and the $32AP/3$
log coefficient in $N_3$. If $P\ne0$, $A=0$ and $P=n^2$.
Then $\mathcal N Z=P$ and $\mathcal N^2 R=0$ make $R$ affine in
$Z$ over the constants. If $P=0$, $A=nS$, $S^2=-1/2$, and reality
gives the two stated profile conditions and $c_{03}=c_{21}$.
The $M_3$ pivot in $c_{30}$ is $-30n^2$.
The coefficient of $t$ in $\mathcal N R$ is $n^2/4$, fixing $t$
if $\mathcal N=0$. Otherwise $t$ is already constant. The $N_3$
pivot in $Z$ is $32Sn/3$. Even leaving $Z$ free, I get exactly
$$
 (N_7)_{\ge2}=\tfrac{544}{5}SnR^2-\tfrac{192}{5}RH,
 \qquad (M_8)_{\ge2}=36SnR^2-12RH
$$
at $w=0$ in $R,H$. Eliminating $H$ has a nonzero cubic coefficient
because $17/6\ne3$ and $Sn\ne0$. In both cases $zt$ and $z^3R$
restrict to zero on the putative curve. In the first case use
$z^3Z=z(z^2Z)$. Reduction to the first nonzero uniformizer term
of $U=(z/c)v$ is equivariant. A term of rate 1 or 3 requires a
nonzero projection of this very degree, a contradiction.

### 7. Theorem and implications · ACCEPTED

[Theorem](theorem.md#L3), [result](result.md#L3). For **all** real
profiles and real analytic moving germs with $k>0$ in the opening
scope, S excludes transcendental $G$ and G handles algebraic nonzero
$G$. Verdict 1 covers the remaining case. The complex Zariski closure
has dimension exactly one since $k$ varies. In particular there is a
nonzero polynomial relation between $k$ and $\tau$. No nonvanishing
of an upper constant minor was assumed.

The combination with [X151 Theorem L](../X151/algebraic_rigidity.md)
is **ACCEPTED as a conditional implication**. X151's exclusion of
algebraic moving germs is outside this verdict. Its stated hypotheses
match at level six. Even for smooth data, if $k'$ is somewhere nonzero,
one can choose an interval there with $G>0$ or $G$ identically zero.
In the former case the seven-coordinate rational ODE makes the solution
analytic. In the latter the two base equations with $p=T=0$ do the
same. Thus a smooth moving solution would supply an analytic moving
subarc to which the combination applies. This argument needs no
analytic continuation through an arbitrary smooth zero of $G$.

### 8. Pilot and exploratory observations

[Brief notes](BRIEF_NOTES.md), [replay](review/brief.txt).
**ACCEPTED as local rank tests.** The $A=\omega=2,J=0,n=1$ calculation
gives ranks 1 through 7 at $k=1,p=\sqrt2$ for $Q_2,Q_3,\dots,D^5Q_3$
at fixed profiles. This is a level-four control. The level-five
minor at the X31 box omitting $k$ lies in
$[0.29830693267431830738\pm8.02\cdot10^{-21}]$.
Existence of that orbit uses [X31](../X31/fourth_complete_theorem.md).
The interval residual test alone would not establish it.
The linearization differentiates unrestricted rows first. The row
recurrence $Du+u\,\partial V$ also proves generic rank stabilization
on an invariant closure by differentiating any rational linear
dependence. Neither point test gives a uniform dimension bound.

**CLAIM only** for the abandoned $k\to0$ tilt experiments and the
proposed two-variable reexpansion at [NOTES lines 105–120](NOTES.md#L105).
They lack a completed proof controlling the two expansions together.
The old auxiliary-coordinate series and one-prime mixed tests at
lines 122–135 are superseded by verdict 5. I draw no mathematical
conclusion from the interrupted runs listed in [result](result.md#failed-approaches-and-scope).
The angular graph, determinant and branch exclusions rediscovered in the
work log are covered above.

## Errors and overstatements

No correction to the final theorem or its proof is needed.

* [NOTES.md lines 145–160](NOTES.md#L145) describe an exploratory route.
  At the fast point the seven-coordinate ambient spectrum of $\delta$
  has **four** copies of $-1$, then $-2,-3,-4$. The old finite auxiliary
  $w$ at $Y=-4$ would force $\Pi=0$. In the final $W=x^3w$ chart
  the squared relation alone has no such implication at $x=0$.
  Also the varying-$Y$ half-order argument cannot cover the constant
  $Y=-4$ line of rate 3. Use [fast.md lines 28–82](fast.md#L28)
  and the log calculation in verdict 6.
* [NOTES.md lines 170–182](NOTES.md#L170) give an interim dependency
  and bound. Read “without higher rows” as through $C_{43}$, which is
  already level five. [G lines 337–370](G_algebraic.md#L337) replace
  the interim appeal to Theorem A.
* [result.md line 4](result.md#L4) correctly answers the brief's
  “must it be algebraic?” with yes. The graph asks “is there a
  transcendental germ?” and the answer in this scope is **no**.

## Reproduction and evidence

From the repository root, sequentially on cores 4–7 with the 2 GB cap.

~~~sh
export SW_CORES=4-7 SW_MEM_GB=2 SW_THREADS=1 PYTHONDONTWRITEBYTECODE=1
bash swarm/X153/review/replay.sh
for name in rows_check chart_check faces sections fast_check evidence
do
    swarm/sw run X153 "swarm/X153/review/$name.py" || exit 3
done
for name in tangent level5
do
    swarm/sw run X153 "swarm/X153/brief/$name.py" || exit 3
done
~~~

[Replay script](review/replay.sh) and [diff log](review/replay.txt).
I ran the verification drivers sequentially on a temporary copy, including
the two polynomial caches, with X151 imports from the worktree. The
eight successful outputs agree apart from time and memory statistics.
The regenerated $G$ cache compares byte for byte. The $N$ cache is
checked as a polynomial. The two pilot scripts were also replayed on
copies, in 0.32 and 13.43 seconds.

| Driver | Seconds | Driver | Seconds |
|---|---:|---|---:|
| [verify_rows](verify_rows.py) | 9.32 | [verify_G](verify_G.py) | 10.69 |
| [verify_horizon](verify_horizon.py) | 29.03 | [verify_P](verify_P.py) | 36.70 |
| [verify_lifts](verify_lifts.py) | 18.73 | [verify_unstable](verify_unstable.py) | 2.44 |
| [verify_directions](verify_directions.py) | 35.33 | [verify_fast](verify_fast.py) | 9.11 |

| Referee calculation | Seconds | Scope |
|---|---:|---|
| [rows_check.py](review/rows_check.py) · [log](review/rows_check.txt) | 16.76 | M23 unrestricted exporter, polar solve, differential reductions |
| [chart_check.py](review/chart_check.py) · [log](review/chart_check.txt) | 13.49 | Open pullbacks, independent ordinary-jet $N$ lift, signed bounds, all four G polynomials |
| [faces.py](review/faces.py) · [log](review/faces.txt) | 6.67 | Second-place ideals, growth coefficient, isolated $T$ in the monomial quotient |
| [sections.py](review/sections.py) · [log](review/sections.txt) | 29.01 | Direct substitution of the lane series and multiplication back in the original slot ring |
| [fast_check.py](review/fast_check.py) · [log](review/fast_check.txt) | 6.56 | Separate log solver and both high quadratic parts |
| [evidence.py](review/evidence.py) · [log](review/evidence.txt) | 1.15 | Git and local evidence audit |

The independent equation source is M23. After exact comparison I used the
common reduced polynomials as inputs to the later checks. I read and
replayed the lane's other rational basis, normal projection and eigenvalue
calculations. The two finite-field Hilbert computations are used only
via the specialization inequality in verdict 3. The large linear systems
use modular pivots only to find rational identities. No saturation call
is involved. The initial unstreamed M23 determinant exceeded memory.
My first log check at order eight omitted final reduction by $n\,n^{-1}=1$
on the Riccati source. Restoring that reduction gives the passing run
above. Neither failure supplies evidence. No cluster request is needed.

I checked `git ls-files` and the tree at `99d9ad4`. The 238 lane files,
99 distinct local file targets in the brief, notes, result and proofs,
the imported repository code and the cited data are tracked. X151's
level-five discussion was changing during review. It is context only.
The proof inputs were unchanged. This review and its new files in
`review/` are left uncommitted under the referee rules. Include them
when recording the evidence.

## Relation to the graph

* **1** adds evidence to [a6ca8763](../../knowledge/graph/a6ca8763.md)
  and the [X28 setting](../../knowledge/graph/5b666e97.md). The new
  comparison covers all free jets through level five. It extends the
  lower-row agreement in [Q5 §6a](../../rounds/R22/strategy/REVIEW.md#L133).
  The zero-norm class is already represented in
  [1c5c866f](../../knowledge/graph/1c5c866f.md).
* **2–6** give new intermediate results towards
  [0b7ac780](../../knowledge/graph/0b7ac780.md). They can be kept as
  proof steps of a single record. X151's [projective families](../X151/projective.md),
  [algebraic norm claim](../X151/norm_algebraicity.md),
  [angular lemmas](../X151/angular_lift.md) and [fast expansion](../X151/affine.md)
  overlap with parts of the argument. The reductions and the list of
  principal families were checked here. No pending rigidity theorem
  is a premise. F addresses a surface, distinct from the individual
  algebraic-curve pole tests in [e8042d77](../../knowledge/graph/e8042d77.md).
* **7** settles the real analytic question in 0b7ac780 and narrows
  [c94dfb8a](../../knowledge/graph/c94dfb8a.md) to e8042d77 for real
  moving data. [121e6f10](../../knowledge/graph/121e6f10.md) already
  treats constant curvature. The known real moving level-five control
  in 1c5c866f is consistent. There is no extension here of the
  complex stationary-slope results [Q5 §8](../../rounds/R22/strategy/REVIEW.md#L161)
  for [ebb25eb6](../../knowledge/graph/ebb25eb6.md).
* **8** is optional new local evidence for the dimension approach.
  It concerns state derivatives at fixed profiles. The orbit ranks of
  the **profile** columns in [f485e47f](../../knowledge/graph/f485e47f.md)
  and [384b89d8](../../knowledge/graph/384b89d8.md) are separate.
  No accepted graph statement needs reversal.

### Proposed text for the merge

**0b7ac780 · real analytic answer, proved, ACCEPTED.**
On X28 Theorem B's toroidally independent particular zero-mean $\beta$
branch with arclength, $B_0=\eta=1$, $I_0=0$, $k=\kappa>0$ varying,
all profile constants fixed and real, $\nu\ne0$, including $p_\psi(0)=0$,
any real analytic germ satisfying the base and $Q_2=C_{32}=Q_3=C_{43}=0$
identically has
$(k,\sigma,P,T,DP,DT,D^2P,D^2T)$ algebraic over $\mathbb C(k)$,
where $P=k'/k-\nu\sigma$, $T=\tau-I_2+\nu/k^2$.
Its complex Zariski closure has dimension one. Thus no such
transcendental orbit survives level five or six. Neither reflection
nor periodicity is assumed. No assertion for arbitrary complex
profiles, or for every component of a finite undifferentiated ideal.
Evidence in `swarm/X153/theorem.md`, `horizon.md`, `lifts.md`,
`directions.md`, `G_algebraic.md`, `boundary.md`, `fast.md`,
the eight verification drivers and transcripts, and
`swarm/X153/REVIEW.md` verdicts 1–7 with the checks in `review/`.
The exact checks include an independent M23 derivation, the signed
boundary row, two rational ideal identities and the log resonances.

**a6ca8763 · additional exact evidence, ACCEPTED.**
At $k\nu\ne0$ on this branch with free $P,T$ jets, the M23
reconstruction, Q5 disk curl and X87 direct pairing exporter agree
on all six rows through level five after the base substitution.
On $G\ne0$, $Q_2,C_{32}$ give polar pivots $8G/3,-G$.
Evidence in X153 verdict 1, `verify_rows.py`, `verify_rows.txt`,
`review/rows_check.py` and `review/rows_check.txt`.

**Optional note on 0b7ac780, ACCEPTED as local tests.**
At fixed profiles the X31 level-four control and certified level-five
box give state rank seven at the sections specified in verdict 8.
Evidence in `swarm/X153/BRIEF_NOTES.md`, its two linked scripts and
`swarm/X153/review/brief.txt`. No generic or exceptional-profile
inference from these tests.

## What it answers

The premise is sound. The round seeks axisymmetry in the pressure
case of [Question 1](../../OPEN_QUESTIONS.md#L25). The project needs
control on actual orbits at **compatible** constants, including
exceptional ones. Proving algebraicity directly avoids any inference
from nonreduced rank loss or an empty generic fibre. The result does
not classify the finite ideal or prove rigidity at level five.

If the algebraic exclusion in X151 holds, this and X85 give constant
$k,\tau,\sigma$ on the stated real level-six branch. On a closed
Euclidean axis constant curvature and torsion give a circle, since
the constant vector $\tau T_{\rm Frenet}+kB_{\rm Frenet}$ paired
with the integrated tangent forces $\tau=0$.
[Q5 §§4, 5, 13a](../../rounds/R22/strategy/REVIEW.md#L241)
supply the guarded curved-core coverage and propagation results.
In particular the combination would give the Killing conclusion of
[256043c4](../../knowledge/graph/256043c4.md) on the covered analytic
full-profile elliptic tubes, addressing [5c4e1065](../../knowledge/graph/5c4e1065.md)
there. Keep the curved-core guards of
[00ab7b15](../../knowledge/graph/00ab7b15.md). General angular data
can have homogeneous modes on rational plateaus. Slow or degenerate
cores, flat departures from formal symmetry and propagation across
zeros of the pairing still require the appropriate separate results.
X153 alone supplies neither a field nor an unrestricted nonexistence proof.

## Open questions

1. Is there a moving **complex** solution of the four identities with
   $kG\ne0$ and a transcendental orbit? P forces the indicated surface
   when $G$ is transcendental. For algebraic $G$, reality was used
   even to force a pole of $G/k^2$ at zero. For $G\equiv0$ over
   $\mathbb C$ the two isotropic lines require separate analysis.
2. On an initial rational plateau where additional angular modes
   actually enter these rows, does a fixed choice of their amplitudes
   still force algebraic lower data over curvature, or can the
   additional phases support a transcendental orbit?
3. Do the three level-four rows already exclude transcendental real
   orbits? The present proof uses $C_{43}$ at stationary directions,
   in G, and on the final surface.

## Tools and techniques

The useful reusable steps are the invariant section obtained by
following a whole axis of boundary points, the positive-branch
argument for a singular surface, and the generalized grading with
polynomial logs on a contracting branch. For large homogeneous ideals
the verification in [sections.py](review/sections.py) checks products
even after undoing the auxiliary-variable replacements. These tools
avoid assigning a derivation to an arbitrary residue field.

## Important

Record **no real analytic transcendental lower orbit** for the stated
branch. The X151 algebraic exclusion remains a separate review dependency
for level-six rigidity. No accepted graph fact needs correction.

## Next steps

Prioritize the independent check of the algebraic part of
[X151](../X151/algebraic_rigidity.md), keeping its stronger
[level-five classification](../X151/level5.md) separate. For the
round's pressure goal, test which forced rows still give a regular
polar flow at the first low-denominator plateau. Check its determinant
and top weights with the oscillator variables included before reusing
any projective calculation. For a complex extension start at F with
$P=0$ and $S^2=-1/2$, retaining $b_{11}$ and $c_{03}-c_{21}$ in the
order-three equations. This locates the first changes to the real
log obstruction without starting another global dimension search.
