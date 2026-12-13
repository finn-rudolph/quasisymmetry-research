# One-circle smallness for a flat primitive

**CLAIM, internally checked.** In the hypotheses of the brief assume
$\Psi-\Psi_0$ flat at the core. Use the core radius one. We may assume
that zero relative phase speed has no open interval near the core,
since otherwise [Q5 §5c–d](../../rounds/R22/strategy/REVIEW.md#L111)
already gives rotation on an open shell and continuation. Put
$$
 d_0=|\nabla\Psi|,\qquad s_0=d_0+|\nabla^2\Psi|.
$$
Here these are pointwise ambient derivative norms. On the entire $K$
circle of a point $P$ near the core, fit a unit angular speed rotation
$R_*$ as in [cylindrical.md §1](cylindrical.md), killing the first
harmonics of the radial and axial components of $v=K-R_*$. Hold this
field fixed for spatial derivatives. We claim that, for every pair of
fixed nonnegative integers $k,a$,
$$
        \|j^k v\|_\infty+\|j^k n\|_\infty\le C_{k,a} s_0(P)^a ,
       \qquad n=\langle\lambda_p\rangle_K-\lambda_p,\quad
       \lambda_p=(\operatorname{curl}B)\cdot B/F.               \tag{39}
$$
The estimates of this file are local on a circle. No thickness of a
magnetic shell enters. In particular this is a relative size bound
at points approaching a flat zero, where comparison to a power of
distance from the axis alone could lose every estimate.

## Conventions and defect

Write $s=s_0(P)$ and use the orbit parameter $t$, $D=d/dt$ for this
file only. The actual smooth equations for $n$ used in cylindrical.md
extend from $d_0\ne0$ by continuity. Along the orbit
$\|d_0\|_\infty\le C d_0(P)$ and $\|s_0\|_\infty\le C s$ by invariance
and bounded flow derivatives. Recover $n$ as the periodic primitive of
$$
                       Kn=(K-AB/F)n .
$$
The vector on the right is $O(d_0)$ with first derivatives $O(s_0)$,
by $\nabla\Psi=B\times K$. All coefficients have bounded higher
derivatives. Differentiate the integral at the starting point as in
cylindrical.md. For $a_j=\|j^j n\|_\infty$ (jet order $j$),
$$
 a_j\le C_j\big(d_0(P)a_{j+1}+s a_j+a_{j-1}\big),\qquad a_{-1}=0 .
$$
For arbitrary fixed $j$ absorb the middle term on a sufficiently small
tube. Induction on the desired power and then on the jet order gives
$a_j=O(d_0(P)^a)$ for all fixed $j,a$. This includes the case of an
isolated zero-speed leaf. No current profile is imposed.

Set $\eta=s+\|j^1v\|_\infty$. Work with a sequence of small circles.
Use $I^p$ to mean $O(\eta^{p-\delta})$ for every fixed $0<\delta<1$,
in supremum and with any fixed number of $t$ derivatives. All
unscaled fields under consideration have uniformly bounded derivatives
of all fixed orders. Thus a bound of this kind just on the value, even
in $L^2$ on the circle, suffices by periodic interpolation, taking the
higher order arbitrarily large. The convention respects products and
any fixed number of differentiations in $t$ or mean-free integrations.
If a size parameter is zero one can first increase it by an arbitrary
positive quantity and then take the limit.

## Angular equations as a recurrence

Use the fitted cylindrical frame and notation $u,b,Z,q,s_{\rm dir}$ of
(33)–(35) in cylindrical.md, writing $s_{\rm dir}$ for the ratio called
$s$ there. Thus $u,b,Z$ are the physical components of $v$.
Subscripts $\rho,y$ are meridional derivative slots evaluated on the
orbit. The two direction ratios and their first derivatives are
$I^1$, by $B=(AK+K\times\nabla\Psi)/|K|^2$. Every fixed higher
derivative of the ratios is $o(1)$ in every fixed $C^j$ norm in $t$
by the flat primitive and formal rotation.

First all fixed jets of $v$ are $I^1$. For induction assume this through
order $j-1$, $j\ge2$. In (35) use meridional slots through $j-1$.
There are three sources of errors of size $I^1$.

* A direction ratio or first derivative costs $I^1$. If all such
  factors have at least two derivatives on them, even in the twist
  term (through $j$ slots on $T_i$), the remaining strain derivative
  uses at most $j-1$ derivatives of $v$.
* Replacing $\partial_\phi$ by $D$ and freezing the coefficients
  $\rho$ after slot differentiation cost $I^1$ by the factor $v$ or
  $\rho-\rho_0$, $\rho_0=\rho(P)$. All higher derivatives being
  multiplied are bounded. This applies also to the first equation
  in (34) through $j$ slots.
* The means through order $j$ are $I^1$. Differentiate the exact
  period integral in cylindrical.md. A derivative of the flow of
  order $2$ through $j-1$ is $I^1$ by the induction and the variational
  equations. An order $j$ derivative of that flow multiplies a first
  derivative of $v$. The discrepancy of the first variational matrix
  from the rigid one is $I^1$.

Now (35) gives the order $j$ slots from lower ones, including all
$t$ derivatives, and (34)'s first equation gives $b$. Mixed angular
slots follow by replacing one $\partial_\phi$ at a time. This proves
the induction.

Suppose all fixed jets are $I^p$ for some integer $p\ge1$. We show
they are $I^{p+1}$. Replacements, freezing, and means in the preceding
argument now cost $I^{p+1}$ through every fixed order since they have at
least two solution factors, counting the flow discrepancy and
$\rho-\rho_0$ as one. The latter estimates follow by the same
variational argument. The defect already has arbitrary powers.
We work modulo $I^{p+1}$, still allowing any fixed number of $t$
derivatives. Recall (35):
$$
 u_\rho=(1+D^2)u/\rho+e_1,\quad u_y=D^2 Z/\rho+e_2,\quad
 Z_y=-u_\rho+e_3,\qquad Z_\rho=u_y+2Z/\rho+e_4.              \tag{40}
$$
Slot differentiation on these arrays retains all derivatives of
$1/\rho$ as in (35), with final evaluation at $\rho_0$.

Write $A_1=u_\rho$, $W=u_y$, $S_1$ for the array of all first
meridional derivatives of $u,Z$, and $S_2$ for their second ones.
In this paragraph $o_j$ denotes any linear combination with coefficients
$o(1)$ in all fixed $C^k$ norms of $t$, applied to the indicated
arrays. The error list modulo $I^{p+1}$ is
$$
\begin{array}{c|ccc}
 &0\text{ slots}&1\text{ slot}&2\text{ slots}\\ \hline
 e_1,e_2&0&0&D o_j(S_1)\\
 e_3&0&0&0\\
 e_4&0&D^{-1}o_j(S_1)&D^{-1}o_j(S_1,S_2).
\end{array}                                                    \tag{41}
$$
Here $D^{-1}$ always removes a mean first. Indeed $E$ through three
slots has at least one ratio differentiated at most once and hence
vanishes modulo the stated errors. Of $T_i$ through three derivatives
only terms with two or three derivatives on a direction ratio remain.
In the first two relations these occur with one $D$ on $T_i$, in
the last one with a periodic integration on the curl expression,
exactly as in the derivation of (35).

Set $H_* = \|(A_1,W)\|_{L^2}$. Then $\|S_1\|_{L^2}\le C H_*$ modulo
$I^{p+1}$ by (40), inversion of $D^2$ on mean-free $Z$ and the mean
estimates. Also $\|S_2\|_{H^{-2}}\le C H_*$ modulo $I^{p+1}$ by one
slot in (40) and (41). Compare crossed derivatives of $Z$ as in (27)
of [angular_jet.md](angular_jet.md). At degree zero this gives
$$
          2(1+D^2)u/\rho_0^2=D^{-1}o_j(S_1)\pmod {I^{p+1}}.
$$
In particular $\|A_1\|_{L^2}\le o(1)H_*$ modulo $I^{p+1}$.
With one extra $y$ slot the left side is $2(1+D^2)W/\rho_0^2$.
The right side is bounded in $H^{-1}$ by $o(1)H_*$ modulo $I^{p+1}$.
Indeed the errors in (41) at degree two enter undifferentiated in $t$,
and those at degree one with at most $D^2$. Multiplication by the
coefficients costs $o(1)$ also on the displayed negative Sobolev spaces
by duality. The first harmonics of $W$ vanish modulo $I^{p+1}$ by
(40) and the fit of $Z$. The inverse of $1+D^2$ off those harmonics
maps $H^{-1}$ to $H^1$. This gives $H_*\le o(1)H_*+O(\eta^{p+1-\delta})$
for every fixed $\delta$. Absorb and interpolate. Now (40), the fit
of $u$, and (34) give $j^1v\in I^{p+1}$. Repeat the induction in jet
order above. In its first bullet a low ratio derivative always
multiplies an $I^p$ jet, and the other terms are controlled by the
improved lower orders. This proves $j^k v\in I^{p+1}$ for every $k$.

Thus $\|j^1v\|=o(\eta)$, so $\eta\le2s$ on small circles, and taking
arbitrarily high exponents proves (39).

## Consequences for jets

Use a fixed calibrated orientation of the field with $B$ along the
positive azimuth on the axis, replacing $B,\Psi$ by their negatives
if needed. Normalize $|B|=1$ on the unit core. All fixed jets of
$K,B,F,p,A,\Psi$ in the fitted rotating frame, evaluated around one
circle, are independent of $t$ modulo $O(s^a)$ for every fixed $a$.
For the scalars this follows by differentiating invariance, for $B$
by $[K,B]=0$, and for $K$ by (39). The same holds for all smooth
differential expressions in those jets in the rotating frame. These
claims apply after any fixed number of spatial derivatives as well.
The defect of rotational invariance has the corresponding differentiated
bounds, with the same fixed $R_*$. The orbits and all fixed derivatives
of their flow differ from those of $R_*$ by these errors for bounded
times by the variational equations. The fitted $R_*$ is never
differentiated as a function of the base point in these assertions.
