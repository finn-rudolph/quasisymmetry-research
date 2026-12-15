# Continuation notes for 39

**CLAIM, internally checked only.** These are suggestions for the two open inputs in
[CoreZeroOpen](../../lean-pressure/QS/Proofs/CoreZeroOpen.lean).
The Lean proof does not rely on any results claimed in this file beyond the
precise statements of those two inputs. Use the notation of [X168/orbit](../X168/orbit.md).
Take the angle interval to be $[0,2\pi]$. A constant normalization of that
measure cancels from every orbit comparison.

## A weaker intermediate estimate suffices for HighModes

There are two uses of the first descent in X168. Before selection the needed
absolute quadratic bound on the fitted error is proved by `square_fit`.
After selection one only needs
$$
                 M_{j-1}=o(M_j),\qquad j=14,15,16.
$$
Here and below, zero denominator cases mean undivided estimates.
In (O7) this absorbs the lower terms. It also makes the smooth lower
rows negligible in the identification of the two leading harmonics,
in (53), and in the comparison with the measured $\Pi_{16}$.
The argument estimating $k E_{j+1}$ uses the explicit algebraic bounds
(57)–(59) and the stronger mean estimate for that particular stream.
It does not need a rate for $M_{j-1}/M_j$.

One way to get this weaker statement avoids weak limits of $u_j$, and uses
no (51)–(59) in this step. Use full Cartesian jets as in
[CoreZeroOrbit](../../lean-pressure/QS/Proofs/CoreZeroOrbit.lean).
Write $\mu=M_j>0$ along a sequence approaching one core point. If $M_j=0$,
then the lower jets vanish as well. Write $W=K-R_*$ with $R_*$ fixed by the
initial point as in [CoreZeroFit](../../lean-pressure/QS/Proofs/CoreZeroFit.lean).
All comparisons below are along the moving sequence of orbits, over one period.

### Relative bound on the angular strain error

1. The kernel in [CoreZeroKernel](../../lean-pressure/QS/Proofs/CoreZeroKernel.lean)
   gives the full $W$ jet through $j-1$ in supremum with bound $C\mu$.
   For the next slot one only needs an $L^2$ bound. Indeed write
   $W=U-(a-1)K$, $a=B\cdot R_*/A$. The integral of the row
   $L\cdot U+2\pi G\operatorname{div}U$ is $(a-1)G(1)$
   in that file's time on $[0,1]$. This row has order **zero** by M247
   (2), `pairing_mul_divergence_varU`, on the positive pairing tube.
   Differentiate this identity $j$ times before estimating, with $z$ frozen.
   All derivatives of $G$ and of the flow used here are uniformly bounded
   and $G(1)$ is bounded away from zero. This gives $\|j^j(a-1)\|_\infty
   \lesssim\mu$ and $\|j^jW\|_2\lesssim\mu$. The existing
   `Ready.div_row` uses one slot, so use M247 to improve it for this purpose.

2. Put $f=(\operatorname{curl}B)\cdot B/F$ and $n=\langle f\rangle-f$.
   Then $Kf=R_* f+Wf$. Rigid variation of $f$ is an order-one row on
   $V$ since rigid rotations commute with curl and preserve inner products.
   The action mean of $f-f(x)$ is the integral of $Kf$ against an affine
   weight along the orbit. Spatial differentiation, with the same frozen
   parameters and bounded derivatives of the flow, gives
   $\|j^{j-1}n\|_\infty\lesssim\mu$. The highest $V$ slot is used
   under the integral only.

3. In fact $\|j^{j-2}n\|_\infty=o(\mu)$. To see this use
   $Bn=0$, $\langle n\rangle=0$ from 07, and $K n=(K-qB)n$ in
   directional derivative notation. The drift $K-qB$ vanishes to first
   order inclusive on the core since $D\nabla\Psi=0$ there.
   Induct on $r\le j-2$. In $D^r(K n)$, the terms with at most one
   derivative on the drift have small coefficients, and all other terms
   use strictly lower jets of $n$. Thus these derivatives are $o(\mu)$.
   Recover $n$ by the same weighted integral now applied to $K n$, using
   the zero mean. The estimate is uniform in the starting phase.

4. Consequently $j^{j-1}(n\,d\Psi)=o(\mu)$ uniformly. Only the last
   derivative of $n$ may lack the little-oh bound, and there the factor
   $d\Psi$ tends to zero. This gives relative strain errors by
   `HasAngularIdentities.lie_eq`. Bounds purely in powers of the primitive
   size would not justify division by $\mu$.

### Using the existing cylindrical rows

Use $X=\rho\partial_\rho$, $Y=\rho\partial_y$, $D=\partial_\phi$
of the fit, and $(u,h,w)$ for the radial, angular and vertical components
of $W$ divided by $\rho$, just in this subsection. Here $D$ denotes
angular differentiation. The fields and all their fixed spatial derivatives
go uniformly to zero before scaling. After division by $\mu$, all derivatives
through order $j-1$ are uniformly bounded and equicontinuous in action time,
by the $L^2$ bound for one additional derivative. The latter conclusion also
holds for $U,V$. In a subsequence proof take uniform limits simultaneously
for these finitely many slots.

* To start, use [CoreZeroStrain](../../lean-pressure/QS/Proofs/CoreZeroStrain.lean)
  at **weight five** with divisor $\mu$. All the required raw velocity and
  strain derivatives through weight eight are bounded after scaling by
  step 1, since $j\ge14$. The three angular strain errors through weight
  seven tend uniformly to zero after scaling by step 4. The two inclination
  ratios and their first two meridional jets vanish at the core, with
  all angular prolongations. Their third meridional jets are constant in
  rotating slots there. These are the core jet facts in `CoreZeroFitTilt`.
  For the budget in `Table.Rows.Strain`, one may take a scale bounding
  the finitely many ratio jets of weight at most two and tending to zero.
  The normalized strain jets are already bounded at all required levels.
  The height primitive, the clock mean, periodicity and the fit conditions
  are as in `CoreZeroFitMeans`. In particular the values of $u,w,h$
  are $o(\mu)$. This reuses the low periodic system. The hypothesis
  `Challenge.fail` for the absolute bound is not available here.

* For the induction, on normalized jets $D$ acts as the distributional
  time derivative. In fact on any fixed spatial derivative of a field
  flat on the core pairs the error is bounded by $\|W\|_\infty/\mu$
  times one more **unscaled** derivative, hence goes to zero. This also
  works with several angular derivatives by integrating by parts repeatedly
  on the circle. No bound on the highest scaled angular slot is needed
  for that operation. One can test only against smooth periodic functions.

* Suppose orders below $r$, $1\le r\le j-1$, are already negligible in
  supremum. Any slot of order $r$ containing $D$ vanishes in the limit by
  the preceding observation, since $D$ commutes with $X,Y$. For the rest
  write $E=u+Dh$, $F=Xh+Du$, $G=Yh+Dw$. The jets of $F,G,E$ through order
  $r$ are $o(\mu)$ in $L^2$. Indeed the strain relations express $F,G$ as
  sums of a ratio times a first-order velocity row plus the strain errors.
  If zero or one derivative hits the ratio, its coefficient goes to zero
  and the remaining order is at most $r+1\le j$. With more derivatives on
  the ratio apply the induction hypothesis. Use the angular strain relation
  again for $E$. In particular the definitions of $F,G$ kill the remaining
  order-$r$ slots of $h$.

* Write $Q=XE-DF$, $P=YE-DG$. The exact identities underlying
  [CoreZeroRows](../../lean-pressure/QS/Proofs/CoreZeroRows.lean) are
  $$
  Xu=D^2u+Q,\qquad Yu=D^2w+P,\qquad
  Yw=-(1+D^2)u-Q-E,
  $$
  $$
  DXw=D(1+D^2)w+DP+(X-1)G-YF.
  $$
  Apply $r-1$ meridional derivatives to the first three rows. Modulo
  lower terms from $[X,Y]=Y$, these kill every remaining slot of $u$
  and all but $X^r w$ of $w$. For the last row apply $X^{r-1}$.
  The $DP$ term is interpreted by distributional differentiation of
  $X^{r-1}P/\mu$ tending to zero. Thus the limiting $X^r w/\mu$ is
  constant. Its mean vanishes using the height $Z$ of `Patch.vertical`.
  In $w=DZ+(XZ+Z)u+YZ\,w+DZ\,h$, apply $X^r$. Every product has one
  unscaled factor tending to zero by flatness of $Z$, and the first
  term has vanishing normalized integral by periodicity as above.
  This finishes the induction.

* Now $U$ through order $j-1$ is small by projection of $W$ along $K$.
  To recover $V$ at order $j-1$, use $V=[B,W]$. In its differentiated
  leading term write $B=q^{-1}(K-(K-qB))$. The drift term is small in
  $L^2$ by the order-$j$ bound, and the $K$ term is a time derivative
  of a vanishing normalized jet. Every other term is lower. Hence the
  uniform limits of the normalized $V$ jets vanish as well. This proves
  the claimed qualitative comparison by subsequences.

The estimate just discussed still leaves the top real streams in
[X168/orbit (O7)](../X168/orbit.md#a-second-descent-at-critical-circles).
In particular it gives no control of $|k|M_{j+1}/M_j$ at a zero of shear.
Use both real streams and the undivided alternatives there.

### Mean needed for the real streams

For $l=j,j+1$, the particular bound on the trace representative $E_l$
in X168 can be used in place of the general (O4). Namely,
$$
      |\langle E_l\rangle|\lesssim M_{l-1}+s^2 M_l .
$$
Here $s$ is the derivative size on the orbit. Let $Q_t$ be the linear part
of the fitted rotation at time $t$. Differentiate
$\int Q_{-t}W(\Phi_t x)\,dt=0$ through order $l$ at the initial point.
Every term below the top order is bounded by $C M_{l-1}$ by the order-tight
version of step 1 above. In the top term, replace $d\Phi_t$ by $Q_t$
at cost $C s^2 M_l$, by the first variational equation and `SmallFit`.
In the same rotating slots $B,K,N,L$ vary by $O(s^2)$. For $B,K$ use
commutation and for $N,L$ also use the derivative of commutation as in
`Frame.JetCost`. Thus the order-zero coefficients of the top term in
$E_l$ may be frozen in these slots. This includes the projection
$W\mapsto U=W-(B\cdot W)K/A$, as well as $L$ in $z=U\cdot L$.
When a derivative hits a coefficient the term is already lower.
This argument uses no angular differentiation of the fitted parameters.

## A dual calculation for the pressure step

The following is a way to implement [X168/amplitude](../X168/amplitude.md)
by contracting symbols, without right inverses on spaces of polynomials.
One still has to prove the transverse equations and track their coefficients.
Use the four scalar variables of X154 (49) again.
Work modulo smooth linear rows of order at most 14. Fix the transverse
plane at the evaluation point and eliminate the longitudinal derivatives
as in the first paragraph following (A2). The two indeterminates $X,Y$
below are now symbols of constant derivatives in this plane.

Write $Z=(X-iY)/2$ and $\Delta=X^2+Y^2$. Call a homogeneous degree-$j$
test polynomial $p$ admissible at $(b,c)$ when $Z^bY^c$ divides it.
Use the pairing $[p,f]=p(\partial)f/j!$, so the response on
$(\xi+i\eta)^j$ is $p(1,i)$. At each degree use the same test
$\sigma_j$ for the two free coefficients $U_j=[\sigma_j,u]$ and
$V_j=[\sigma_j,v]$. Choose
$$
  \sigma_j=i^{-c} Z^bY^c X^{j-b-c}
  \quad\text{with}\quad
  (j,b,c)=(15,1,2),(16,7,8),(17,7,8).
$$
The extra divisibility at degree 16 matches `CoreZero.positivePart`
and gives $V_{16}=\chi$ exactly.

The point of this choice is the division
$$
             p=p(1,i)\sigma_j+\Delta q.
$$
For $b\ge1$ and $\sigma_j$ at least as divisible as required,
$q$ exists and is admissible at $(b-1,c)$. Indeed the difference
already contains $Z^bY^c$ and vanishes at $(1,i)$, so the remaining
homogeneous factor contains $X+iY$. This is division of a polynomial
with constant coefficients. It can be implemented by telescoping powers
of $Y$ against $iX$.

In each of (51) solve for the following contracted slots with the listed
minimum divisibilities. The qualitative change from degree 15 to degree
16 comes from retaining the next input degree.

| degree | $u$ | $z$ | $v$ | $w$ |
|---|---|---|---|---|
| 15 | (1,0) | (1,1) | (1,1) | (1,2) |
| 16 | (3,3) | (3,4) | (4,4) | (4,5) |
| 17 | (6,6) | (6,7) | (7,7) | (7,8) |

* For $u$ apply the division above and (51) to $q\Delta$. For $z$
  use $p/Y$ in the first divergence, so $Xp/Y$ tests $u$.
* For $v$ apply the same division to $d=c_0 v+A_1 u+c_0 k z$,
  where $c_0$ denotes the positive normal derivative of total pressure.
  In the top symbol the coefficient values are frozen. For the $u,z$
  terms in $d$, $q\Delta$ has the original divisibility. The new
  $Sq$ test of $u$ costs one $Z$. At degree 15 it need have no $Z$.
  Here (53) at index 14 implies the lower-row claim for $S u_{15}$
  directly. Indeed modulo the order-14 rows, $u_{15}$ is harmonic
  by (51) and $X S u_{15}=0$ by (53). The homogeneous polynomial
  $S u_{15}$ is harmonic of degree 13 and independent of $\xi$, hence zero.
  For $w$ use $p/Y$ in the second divergence, so $Xp/Y$ tests $v$.
* A product coefficient costs at most one unit of each divisibility per
  derivative landing on it. In an order-$r$ equation tested in degree
  $j-r$, any input at degree $h<j$ costs at most $j-h$ such units,
  on top of the loss for $q$ or $p/Y$. For example, in the degree-17
  $u$ row the worst test after the division and one coefficient derivative
  has $(4,5)$ at degree 16, and after two has $(3,4)$ at degree 15.
  These suffice for all four slots. The table follows by the stated
  order of the solves. In $v$ the same-degree $Sq$ test on $u$ after
  subtracting the representative contributes only a multiple of
  $\lambda U_j$ modulo lower degrees, since $S(1,i)=\lambda$.
* Test (52) in degrees $13,14,15$ with the last column budgets.
  Test (53) at index 15 in degree 13 with $(3,3)$, and at index 16
  in degree 14 with $(6,6)$. Only $u$ occurs at the highest degree in
  (53). In $d\chi$ the constant extra derivative uses $(7,8)$ in
  degree 17. The moving-slot terms at degree 16 can lose one of each
  and still fit. This supplies the same positive rows for (A4) and
  (A5). The choice of representatives absorbs smooth lower terms into
  the free coefficients. In (52) the same-degree pure $V_j$ column
  is unchanged. The same-degree $U_j$ column may change by multiples
  of $\lambda$. For the (53) row the replacement in the order-$j+1$
  $u$ column contributes a term with the small transverse block of
  $\nabla B$, so the limiting degree-$j$ diagonal is unchanged.

M247's `row6` and `row7` assert existence of rows of the right orders.
For the diagonal and covariance one needs specific representatives.
Keep coefficient expressions during the differentiations leading from
`row5_eq` to (6) and (7), or differentiate the transverse equations with
all lower rows retained. A pointwise choice of some representation in
`IsLinOrder` does not give the needed covariance. The diagonal check
at a general circle is in [X154/flat_frame](../X154/flat_frame.md#principal-polynomials)
with the jet qualification in [X154/zero_hessian](../X154/zero_hessian.md).
Only nonvanishing and the complex direction are used in the Lean pressure
interface. No rescaling to radius or field strength one is required there.

For instance, writing $c_0$ for the core normal derivative of total pressure
and $\rho$ for the radius, the limiting coefficients in (A4) should be
$a_0=-c_0/(2\rho(m+1))$ and $a_1=1/(2\rho)$. These come from the
$2c_0^2 X^2 v/\rho$ and $2c_0 X^2 u/\rho$ rows, respectively.
Thus $B_*=-c_0/(4\rho^2)$ and $\beta(K)=c_0 q/(2\rho)$ on the core.
Both are nonzero. The identity
$(N^\flat+iL^\flat)(K)=-i(N\Psi+iL\Psi)/|B|$ supplies the exact
two smooth coefficients required by `SpinRow`.
