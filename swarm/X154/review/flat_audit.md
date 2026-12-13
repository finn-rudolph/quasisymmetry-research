# X154 · Referee audit of the zero-Hessian proof

**ACCEPTED.** This is part of [the review](../REVIEW.md). I use the
notation and hypotheses there. In §§1–5 the primitive is flat after
subtraction of its core value. §6 checks the modifications when the
first nonconstant term has finite degree at least four. The whole
argument starts with $K-R$ flat. The separate calculation in
[circle.md](../circle.md) supplies this from circularity.

Use unit radius and core field strength, with $B$ along $K$ on the
core. Work by contradiction in a sufficiently small tube with no
rotational shell. The zero-speed interval result and propagation from
Q5 exclude any open zero-speed interval there. In particular the
smooth scalar defect from §1 of the review is available. Write
$d=|\nabla\Psi|$, $s=d+|\nabla^2\Psi|$. All orders of differentiation
below are fixed before shrinking the tube. Constants need only be
uniform in position, including the limit of a sequence of circles.

## 1. Relative estimates on the individual orbit

[flat_orbit.md, 11–173](../flat_orbit.md#L11) and
[cylindrical.md, 61–74, 118–199](../cylindrical.md#L61).

Differentiating $\Psi\circ\Phi_t=\Psi$ through order two bounds $d,s$
around the orbit by their initial values times a uniform constant,
also in reverse. The vector $K-AB/F$ equals $\nabla\Psi\times B/F$.
Recover $n$ by integrating $Kn=(K-AB/F)n$ on the circle with zero
mean. When $j$ derivatives strike the integral, terms with zero and
one derivative on this vector cost $C_j d\,a_{j+1}$ and $C_js a_j$,
where $a_j$ bounds the $j$-jet of $n$. All other terms cost at most
$C_j a_{j-1}$. Absorb $C_js$ at each fixed order. Starting with
bounded jets, a gain from power $a$ of $d$ to $a+1$ follows first
at $j=0$, and then successively at every fixed $j$. This even proves
the assertion on an individual zero-speed circle.

Fit $R_*$ by the four real first harmonics and hold it fixed under
spatial differentiation. The invertible derivative at the core is
the translation and tilt calculation in §5 of the review. The period
identity is obtained by integrating $\partial_t(P_{-t}\Phi_t)$,
where $P_t$ is the fitted rotation flow. Its differentiated form
bounds the means of the arrays, with derivative order unchanged.
For example at order $j$ the highest flow derivative multiplies
a first derivative of the displacement, and the isolated top derivative
of displacement is evaluated on first flow derivatives. Their
difference from the rigid ones is controlled by the first variation
equation. This holds also for physical component derivatives in the
fitted frame, by changing slots on the same orbit.

Here are my checks of the iteration in (40)–(41). Put
$\epsilon=s+\|j^1(K-R_*)\|_\infty$ and use $I^p$ as there. A uniform
$L^2$ bound at all exponents below $p$, together with bounded angular
derivatives of arbitrary fixed order, implies the same bounds in
every fixed angular $C^j$ norm by interpolation. Products add exponents.
The first induction to $I^1$ uses at most $j$ meridian derivatives on
$T_i$ in computing order $j$. If two or more hit a direction ratio,
at most $j-1$ hit the displacement counting the original strain slot.
Otherwise the ratio is small. Bounded higher derivatives suffice at
this stage. The order-$j$ means have the same bound by the period
identity. The recurrences therefore give all fixed jets in $I^1$.

For the step from $I^p$ to $I^{p+1}$ the replacement of the time
derivative, freezing the radius **after** slot differentiation, and
the errors in the means each have two small factors. A derivative of
order at most three on the quadratic expression $E$ in (34) leaves
a ratio with at most one derivative. The only terms to retain are
derivatives of order at least two on a ratio in $T_i$. These give
exactly the last column and the bottom middle entry of (41), with
the time derivative on the mixed equations and its mean-free inverse
on the curl. The ratio derivatives tend to zero at a flat primitive.

For clarity, if $D$ here denotes circle differentiation, eliminating
$Z_y,Z_\rho$ and comparing their crossed derivatives gives
$$
 \frac{2(1+D^2)u}{\rho^2}
 = \frac{-e_1+(D^2+2)e_3}{\rho}
    +(e_1)_\rho+(e_2)_y-(e_3)_\rho+(e_4)_y .
$$
All slots are taken before final evaluation. This follows by
expanding $-u_{\rho\rho}-u_{yy}-2Z_y/\rho+(e_3)_\rho-(e_4)_y=0$.
It shows explicitly that two time derivatives never land on a
two-slot error. Write $H_*=\|(u_\rho,u_y)\|_2$.
Modulo $I^{p+1}$, the one-slot solution array costs $O(H_*)$ in
$L^2$ by the inverse of $D^2$ on mean-free functions. The two-slot
array costs $O(H_*)$ in $H^{-2}$ by (40). Thus the displayed right
side costs $o(1)H_*$ in $L^2$ and its height derivative costs
$o(1)H_*$ in $H^{-1}$. Multiplication on those spaces follows by
duality from the bounded angular coefficient derivatives. The first
estimate controls $u_\rho$. In the second, the first harmonics of
$u_y$ are negligible by the fit of $Z$. The inverse of $1+D^2$ on
the other frequencies controls $u_y$. Absorption gives $H_*\in
I^{p+1}$, then (34), (40) and the fit give the full first jet there.
The first induction now repeats, with an $I^p$ factor wherever a
low derivative of a ratio was used. In particular $\epsilon\le2s$
eventually, proving (39). Vanishing size can be handled by adding a
positive constant to $\epsilon$ and taking its limit.

Every background coefficient and any fixed derivatives in rotated
slots are now invariant to $O(s^a)$ for arbitrary fixed $a$. This
follows by comparing to the fitted rigid flow using the variational
equations and $[K,B]=0$. No bound on how the fitting parameters
vary from orbit to orbit is used.

## 2. Selecting critical points with large current derivative

[flat_record.md, 32–209](../flat_record.md#L32).

Let $J$ be the circle mean of $(\operatorname{curl}B)\cdot B/F$,
$x=(1/F-1)/2$. On any regular leaf $J=J_0+J_1x$ by the angular
equations and continuity. Evaluating at two transverse sections
with distinct $x$ shows local smoothness in the regular label.
Contracting $\operatorname{curl}B=(J-n)B+B\times\nabla p/F$ with
$K$ gives $A(J-n)-\nabla p\cdot\nabla\Psi/F$. The divergence of
$B\times K$ subtracts $B\cdot\operatorname{curl}K$. By (39) and
$B=(AK+K\times\nabla\Psi)/|K|^2$ the latter costs $O(d)+O(s^a)$,
proving (45). At a flat primitive the squeeze makes $A,p$ constant
to all orders and $B$ agrees formally with the azimuthal vacuum.
Thus $J$ is flat. On the line of zero disk height take two
opposite intersections. Their $x$ separation can be arbitrarily
small relative to leaf width $r$. The derivative bound on the
**line segment** bounds the slope of their secant by every power
of $r$. Affinity extends the resulting bound to the full leaf.

I checked the two signed support distances $b_\pm$ separately.
Maxima of the positive or negative coordinate have positive outward
normal speed in any increasing regular parameter. Compactness
bounds those speeds away from zero and infinity locally, so both
distances are locally bi-Lipschitz as functions of the label.
With $b$ one distance, $r=b_++b_-$ gives $0<db/dr\le1$ almost
everywhere. On a nonzero-speed component let $f(b)$ be the
increasing signed primitive. The point where a line is first reached
in the nesting minimizes that signed primitive locally on the line.
Consequently a lower test for $f$ is a lower test for the disk
function at **every** such minimum. A smooth restriction at fixed
height touches from above, giving the same slope whenever the lower
test exists.

If the lower test has positive second derivative, its disk Hessian
bound is positive semidefinite. The metric trace controls its norm
up to the gradient contribution, uniformly in longitude. Absorb
$O(s^2)$ in (45). This yields $P''-CP'\le Cj(r(b))$ with
$j=\max |J|$ on the leaf. The same inequality is immediate for
nonpositive second derivative. Subtract the solution with equality
and zero initial slope and change coordinate using derivative
$\exp(Cb)$. Failure of concavity would give a lower test of strictly
positive curvature by lowering a slightly convex perturbation of a
chord. The initial slope is zero at a zero-speed endpoint and also
at the core by the horizontal ray. This proves (46), including
multiple support points, since $db\le dr$.

For (47a) at almost every $b$ subtract any $\delta>0$ from the
second Taylor derivative of $f$ to get a lower test. Each negative
disk eigenvalue is bounded in magnitude by $(f'')_-+\delta$.
Hence the trace bound controls the maximum of $s$ at all support
points by $C(j+f'+(f'')_-)$ after $\delta\downarrow0$.
The singular part of the distributional second derivative is
nonpositive by the concavity just proved. On each component,
including one truncated on the right, the initial slope is zero
and the terminal slope nonnegative. Thus the absolutely continuous
negative variation is at most the positive variation. The latter is
bounded by integrating (47), with (46) bounding the first derivative.
This proves (47a) after summing. Nonisolated zeros cause no missing
term, since both first and second derivatives of the primitive in
the regular label vanish there. Isolated zeros are countable.

The running maximum $J_*$ has total increase $j(r_*)$ up to the
maximizer of $j/r^t$ and $J_*\le j(r_*)(r/r_*)^t$. It is absolutely
continuous locally away from zero and tends to zero there. The
integral cost in (47a) plus that of $J_*/r$ is at most
$(Cr_* /(t+1)+1/t)j(r_*)$. At a differentiability point of
increase exceeding $\sqrt t$ times the integrand, any active signed
support value has the same derivative as $J_*$. The envelope
calculation gives $J_*'=|\partial_xJ|b_\pm'$ there because $dJ$
and $dx$ are proportional. Dividing by the **active** speed gives
(42) without an eccentricity bound.

Finally magnetic time parametrizes the projected circle locally
when $d>0$. Its nonconstant analytic $F$ has isolated finite-order
extrema. The opposite signs on a short interval persist on nearby
leaves. Cover the zeros in a closed strip by countably many implicit
graphs for the first simple derivative of each zero, using compact
subintervals and the closed lower-derivative conditions. Baire on the
label interval gives an open graph of critical points. Only criticality
and the relaxed bounds need persist on the graph. The lift
is transverse to $B$. If the fitted variation jets through $p$ vanish
on that whole lift, the period recovery in §4 below gives the same
vanishing for $K-R_*$. Since $\nabla^2K=0$ there, its affine part
is constant along the connected lift. Successively the $DU$ and $DV$
equations give the missing normal derivatives of all orders.
The parallel factor starts at one and has derivative $-u/A$. Along
each trajectory $K$ is the pushforward of its initial value by
commutation, so Q5 §5d gives analyticity of both $K$ and the fixed
rotation in magnetic time. Equality therefore reaches every point
on the projected orbit and gives an open shell. This justifies the
nonvanishing choice at [flat.md, 39–58](../flat.md#L39).

## 3. Derivation and elimination of the transverse equations

[flat_frame.md, 29–254](../flat_frame.md#L29) and
[flat_dispersion.md, 12–218](../flat_dispersion.md#L12).

Use $c=|\nabla_\perp H|$, $b=|B|$, $X=N$, $Y=L$, $q=A/F$,
$K=qB+gN+hL$ and $P=g+i h$. In this notation the vector called
$c$ in the main review is $\nabla H$. The comparison field at the
chosen point is $A(P_0)e_\phi/\rho$. To bound $\nabla(DB)$
differentiate the algebraic formula for $B$ along $B$ first. Then
$DA=0$, $D\nabla\Psi=-M^\top\nabla\Psi$ and $DK$ is given to
arbitrary accuracy by the fitted skew matrix acting on $B$.
One more derivative costs $O(s)$ in the difference from the model
since a derivative of $M$ is multiplied by $\nabla\Psi$. This proves
the first derivative estimates for $c,N,L$ without controlling a
second derivative of $A$ by $s$. Higher fixed derivatives converge
to the model here by flatness.

For $(u,z,v,w)=(UH,U_L,V_N,V_L)$ write
$p_2=-Yb$ and $V_T=p_1u+p_2z$. From $YH=0$,
$$
 Y(DH)=[Y,B]H=c(M_{NL}+b\tau)+(TH)Yb.
$$
Thus the coefficient $a$ in $Du$ is precisely $k=M_{NL}+b\tau$.
In particular $p_2=0$ at $DH=0$ by $dp\parallel d\Psi$ and the
squeeze at zero. The divergence of each vector has the first-order
part in (49), since the longitudinal derivative on $V_T$ can use
$Du,Dz$ at zero differential order. Commuting past transverse slots
and substituting for $D$ preserves the total derivative count. At
top order a longitudinal slot on $v,w$ gives $-(X,Y)u$, up to a
speed factor for a unit slot. Two such slots drop an order. Thus
the first two divergence consequences in the main review yield
(51). The next gives (52), with longitudinal substitutions confined
to the second derivatives of $u$ in its unspecified matrix. The last
gives $4cXS u$ at order three in (53).

I checked the lower harmonic coefficients independently by pulling
back the linearized equation by the circular flow. Set
$\Omega=A/\rho^2$, $c=A^2/\rho^3$ in this paragraph. A radial
derivative at fixed final longitude acts on pulled-back scalars as
$\partial_\rho+(2t/\rho)\partial_t$. Write $v_r=-v$ for the outward
component of $V$, $V_\phi=-u/b$. Differentiating the rotating basis
as well as the field gives
$$
 \dot u=-c v_r,\quad \dot v_r=-u_\rho-2u/\rho-2t\dot u/\rho,
 \qquad \dot w=-u_y,\qquad
 (v_r)_\rho+2v_r/\rho+2t\dot v_r/\rho+w_y=0 .
$$
With $D_j=\partial_\rho+2j/\rho$, time derivative $j\ge1$ of
divergence at zero therefore gives
$(D_{j+1}D_j+\partial_y^2)u^{(j-1)}=0$ in time-jet notation.
Use $u^{(j+1)}=c D_j u^{(j-1)}$. Subtract $c\partial_\rho$ of
row $j$ from row $j+2$, for $j=1,2$. Modulo trace, the coefficients
on $u_{\rho\rho}$ and $v_{\rho\rho}$ respectively are $2c/\rho$
and $2c^2/\rho$. These agree with (54) and the [independent
output](independent.txt). Replacing a trace using earlier equations
in this derivation leaves the harmonic coefficients unchanged.

In degree $j$ solve first the Laplacian on $u$, then $Y$ on $z$,
then the Laplacian on $v$, then $Y$ on $w$. With
$\zeta=\xi+i\eta$, $\lambda=(N+iL)\cdot\nabla_{N+iL}B$, the
nonharmonic lift for $v$ is $(j/c)\lambda u_j^+
\bar\zeta\zeta^{j-1}$ and its conjugate. The divergence of the
vector lift without the extra pure term is $(2j/c)\lambda u_j^+
\zeta^{j-1}$, canceled by adding $(2i/c)\lambda u_j^+\zeta^j$
to $w$. The real column of $z$ is $E\xi^j$. Since $d_j$ in
(51) has no real source at this order, the accompanying pair is
$(-k E\xi^j,W\xi^j+jkE\xi^{j-1}\eta)$. In (52) a free positive
harmonic pair gives $(2-6)c\lambda$ times the second derivative
factor. For the real pair I get
$$
 2ck\,W+\bigl[G_L-k Q_N+2ck(M_{LL}-M_{NN})
                     +p_2(Q_T+2cM_{NT})\bigr]E
$$
on $\xi^{j-2}$ after dividing by $j(j-1)$, and
$2ck^2(j-2)E$ on $\xi^{j-3}\eta$. Here
$G=\nabla(D^2H)$ and $Q=2D(\nabla H)$ as in (52).
In particular the correction to $G_L$ at $DH=0$ is $O(s)|k|$.
This gives the required stronger estimate even as $k$ vanishes.
Taking the pure harmonic coefficients in (53) one degree lower
bounds $\lambda_\pm u_j^\pm$ by lower jets, including the
difference between the free and trace conventions for $W$.
The harmonic powers and the two real terms are independent by
applying the Laplacian. These computations give (57)–(59).

I checked the longer elimination as a finite linear construction.
The high derivatives are taken in fixed rectangular transverse
directions. The first four transports in (49) solve locally for the
longitudinal derivatives, with a triangular principal matrix at the
point. Eliminating the bounded number of longitudinal derivatives
in each low-order equation **before** transverse prolongation
preserves differential order. Terms below the band have bounded
linear coefficients. Within it the three families in (62) remain
separate for the following reasons.

* In degree $j$ their annihilators impose zeros of multiplicity
  $B+1$ at three distinct projective points. The product of the
  three powers gives codimension $3(B+1)$ for $j\ge3(B+1)-1$.
* A coefficient multiplying input degree $h$ in the order-$j$
  equation has degree at most $j-h$. This cost telescopes. The
  $\eta$ primitive on the real family raises its width by one,
  and on a harmonic family one can integrate by parts until the
  polynomial of small degree has been differentiated away. The
  Laplacian inverse in complex variables raises the smaller exponent
  by one. For the real family, successive corrections after two
  $\xi$ integrations lower the $\eta$ exponent by two. Thus four
  inversions per step and the telescoping cost fit $5(l+2)$ at
  depth $l$. For $l=500$ the directness threshold is 7532,
  below $m-l-2=9498$ for $m=10000$.
* Take pure coefficients by fixed projections of the **original**
  transverse polynomials. Their change from the free parameters
  is triangular with diagonal one because the lift in $v$ has no
  pure harmonic. This fixes the projection of $i n v$ exactly,
  including the lower terms. No multiple of $n$ goes into the
  discarded rows.

For one sign the $l$ equations from (52) and $l-1$ from (53)
solve for $l$ coefficients of $u$ and $l-1$ of $v$. At the
unit circular model their successive diagonals are $2j(j-1)$
and $2(j-1)(j-2)$ in the indexing of flat_dispersion.md lines
144–160. The inverse persists smoothly. The top datum $V_m^+$
enters this system only via $\lambda V_m^+$. One order higher the
two rows give, modulo lower data,
$\lambda U=a_0V_m^+$ and $\lambda V=a_1U+a_2V_m^+$, where
$a_0\to-1/(2(m+1))$ and $a_1\to1/2$ by the two independently
computed coefficients. Finally $Kv$ has top columns
$(m+1)(-qU+PV)$ and a multiple of $\lambda U$. Multiplication
by $\lambda^2$ gives (60) with limits $1/2,-1/4$. This argument
does not divide by $\lambda$. All linear maps can be chosen smoothly
using the point's frame and fixed right inverses or bounded
nonsingular minors.

For the actual scalar Fourier projection, derivatives at the initial
point differentiate the flow under a fixed integral. Comparing its
jets with the rigid flow and using §1 in rotated slots costs
$O(s^a)\|\mathcal Y_j\|_2$ through order $j$ on the unknown for any
fixed $a$. This applies to the already reduced differential identities
since each holds on the original orbit. In particular derivatives
through two on the projected identity require at most $m+3$ on the
unknown. The frequency equation on the scalar projection is exact.

## 4. Finding a usable integer frequency

[flat_modes.md, 9–260](../flat_modes.md#L9). I used the two cases there
with $d=o(s)$, normalized through $p=m+3$ in $L^2$ on the orbit.
All order bounds below allow constants depending on the fixed orders.

**Means.** Write $W_*=K-R_*=U+fK$ before division by the norm.
Since $Kf=-\operatorname{div}U$ is order zero by (2), winding once
recovers $f$ including its mean as in the main review, in $L^2$
through the same jet order. Differentiate the period identity
of §1 first along $B$. It changes $W_*$ in the integrand to
$V+MW_*$ since $d\Phi_t B=B\circ\Phi_t$. Consequently, after any
$j$ spatial derivatives the two identities bound rotated means
first of $W_*$ and then of $V$ by $O(s^\infty)\|\mathcal Y_j\|_2$.
The estimate is relative even if $j>p$. Rotation of input slots
costs the same error by (39). Projecting along $K$ gives the result
for $U$ and the four scalar arrays. The fitted first harmonics give
the required small first modes of $u,z$ since the direction being
projected out is azimuthal to arbitrary order in $s$.

**Trace estimates.** Extending the two trace functionals by an $X$
slot gives factor $j+1$ on the corresponding next traces. A $Y$ slot
kills the pure real term, leaving just $(j+1)kE_{j+1}$ for $W_j$
besides lower terms. The lift is controlled by (57). Commuting $D$
through $z$ gives $W_j$ and an $O(s)$ top error since the transverse
commutator is small and $Dz$ has order zero. In $D W_j$ the apparent
extra derivative is a derivative of the transverse trace of $u$.
Use (4) and (49) to lower it. At the circular limit only $u_j$
appears at top order, also for the longitudinal commutator on $w$.
The harmonic row of (59) bounds this by $Cs|\mathcal Y_j|$ plus
lower terms. This gives (65) as smooth rows.

In case II the real rows give losses $s^{-2},s^{-3}$ and the
harmonic rows cost at most $s^{-24}$. Thus $|g|\le s^8$ suffices for
the real traces and $|hk|s^{-2}=o(1)$. In case I, $g=0$ exactly.
At fixed $H$, the projection of $Y$ to the disk is a uniformly
nonzero multiple of the tangent of one level line. Both $DH$ and
$D^2H$ descend to the disk. It follows that either $k=0$ identically
on this fiber, or it is comparable to $k_0$ and
$b_*=Y(D^2H)/(2Y(DH))$ is a **real constant**. There is no uniform
lower bound required for $|k_0|$.

More explicitly, put $e=k_0 E_{j+1}$, $w_*=k_0 W_{j+1}$,
$Z_0=\|\mathcal Y_j\|_2$. From the real coefficient in §3 and
$K=qD+hY$ one obtains
$$
 \|w_*+b_*e\|_2+\|Ke-qw_*\|_2
 \le C Z_0+ Cs(\|e\|_2+\|w_*\|_2).
$$
In the second term, the harmonic loss $s^{-2}$ is paid by the
product $|k_0|O(s)$. The same right side bounds the mean of $e$
by the relative estimate above, with an arbitrarily small coefficient
on the last two norms. Now
$\|(K+qb_*)e\|_2^2=\|Ke\|_2^2+q^2 b_*^2\|e\|_2^2$.
The circle Poincaré inequality controls $e$ modulo its mean.
Use the first equation to control $w_*$ and absorb. This proves
(67). For $k=0$ only the products are needed, and they vanish.
No estimate of either unweighted next trace was used. Even at
$j=p$, $K$ on the whole array needs just $u_{p+1}$ from $D$,
while $hY$ kills both pure real powers. This proves (68) and a
tail norm $O(s^6)$ above $s^{-30}$.

**Descending a derivative.** For each nonzero integer, let $y_j$
be the norm of the actual Fourier jet of the scalars. The prolonged
$K$ equations and (59) give
$|n|y_{j-1}\le C y_{j-1}+Cs y_j+O(s^\infty)$, proving (69) above a
fixed frequency. For the finite remaining list, set $l_*=i n$.
On the circular model, $Du=cv$, $Dz=w$ and the other two transports
give for $a=-u/c$,
$$
 \rho a_\rho=(1+l_*^2)a,\qquad \rho a_y=l_*^2z,\qquad z_y=-a_\rho .
$$
The last is the $U$ divergence. Crossing on $a$ gives
$\rho z_\rho=(2+l_*^2)z$ through $j-2$, crossing on $z$ gives
$(1+l_*^2)a=0$ through $j-3$. This kills both values for
$|n|>1$ and the fit does so for $|n|=1$. Differentiating in order
kills the remaining slots through $j-1$ and the extra $u_j$,
which gives the bounded left inverse used in (69). Only the top
slots other than $u_j$ have been moved to the error with factor $s$.

Sum (69) for the normalized top order up to the cutoff, including
the mean and tail bounds separately. Then $\|\mathcal Y_{p-1}\|_2=o(1)$.
The two trace transports (68) and their means give small $W_p$, then
small $E_p$. Also $u_p$ is small. A positive amount of the norm
must therefore be on $v_p^\pm$. Parseval among $O(s^{-30})$ modes
supplies a nonzero mode of size at least a constant times $s^{15}$.
By (59) the norm one degree down is at least a constant times $s^{39}$.

For each lower drop use the trace equations at that same frequency.
In I first express $K E_{j+1}$ on the orbit using $g=0$ and the
$Y$ trace relation. It then has order at most $j+1\le p$.
Project with the smooth coefficients $k,Y(D^2H)/(2c)$ before
forming their quotient. The estimates for $e,w_*$ above now use
$|i n+q b_*|\ge\max(1,q|b_*|)$. No projection error is multiplied
by an uncontrolled ratio. In II the polynomial losses preserve
$O(s^\infty)$. At order $j$ solve for $W_j$ first and then $E_j$,
using $|n|\ge1$. These and $u_j$ are bounded by $o(1)y_j+
C y_{j-1}+O(s^\infty)$, so (69) gives (71). Two more drops cost
at most $s^{48}$ in the lower bound, reaching $s^{87}$ at $m$.
Projection changes by lower terms are absorbed by (69), so one
$|V_m^\pm|\ge s^{90}$. This sign may be chosen anew at order $m$.
The remainder through two derivatives in (60) costs $O(s^{498})$.
The reciprocal through two derivatives costs at most $O(s^{-270})$.
This proves (64) with room to spare. In particular the same integer
is held fixed through the differentiations.

## 5. The contradiction

[flat.md, 20–219](../flat.md#L20). At the support points $d=o(s)$
by (42), (45), $g=0$ and $|\nabla J|/s\to\infty$. Affinity bounds
$|J_1|$ by twice the leaf maximum divided by width. These bounds
persist with relaxed constants on the short critical arcs. The
selection in §2 applies there. In II at a displaced point, $k$
and $\lambda$ are nonzero on the whole fiber and locally bounded
away from zero for that fixed fiber. Hence (55), (57), (59) control
the next jet by the preceding one. A zero jet on the whole fiber
would propagate along short segments and give equality on a saturated
patch by compactness and the periods. The patch contains transverse
tori by density and yields a shell by magnetic-time analyticity.
This justifies the other nonvanishing assertion.

For $e=N+iL$, $\nabla\Psi=b(gL-hN)$ gives $P=-i e\Psi/b$.
The quarter-turn in $K\times\nabla\Psi$ gives
$\lambda=i\mu\nabla^2\Psi(e,e)+O(d)+O(s^\infty)$,
$\mu=(K\cdot T)/|K|^2$. Use the actual formula with fixed fitted
rotation to differentiate. Longitudinal slots on the primitive
lose one order by $B\Psi=0$. The terms containing the symmetric
derivative of $K$ or $K\cdot\operatorname{curl}K$ and their
derivatives cost arbitrary powers by (39). In (44) the pressure
term contains $\nabla p$, bounded by $Cd$, with all higher derivatives
bounded. This proves the errors in (74). Contraction of a real
transverse cubic $(a,b_1,c_1,d_1)$ with $e,e$ gives
$(a-c_1+2ib_1,b_1-d_1+2ic_1)$, an invertible real map. Thus
$E=|\nabla\lambda|\gg s$ in the sense $E/s\to\infty$, and
$|\nabla J|+|\nabla^3\Psi|=O(E)$.

Write the frequency polynomial as $in\lambda^2-A_*\lambda-B_*P$
after conjugation if needed. Its first derivative shows
$|2in\lambda-A_*|E=O(s)$. Combining with twice its value and
$|\lambda|\ge s^{12}$ gives $P/\lambda\to1$ from the coefficients
in §3. This excludes I, so $|\lambda|=o(s)$. The Hessian is
$\ell I+o(s)$ transversely, $|\ell|\asymp s$. The transverse block
of $\nabla B$ is consequently the quarter-turn times $\mu\ell+o(s)$
and $b\tau=O(d)+O(s^\infty)$ by differentiating $N$ along $qB=K-gN-hL$
in the fitted frame. Thus $|k|\gtrsim s$.

If $|\lambda|<s^{12}$, move $s^{10}$ and $2s^{10}$ in one direction
with derivative of magnitude at least $E/\sqrt3$. Taylor remainders
$O(s^{20})$ are negligible against $s^{10}E$. The new shears have
ratio tending to two and each dominates $s^{11}$. Both points satisfy
II because $P$ changes by $O(s^{11})$, $g$ starts at zero, and
$s,E,k$ change by $O(s^{10})$. The ratios $P/\lambda$ cannot both
tend to one. This test permits the two integers to be different.

At the original critical point in II, $|\lambda|\asymp d$ and
$|n|\asymp1/d$. With $C_*=2in\lambda-A_*$ the first derivative
now reads $C_*\nabla\lambda=-i B_*\ell e/b+o(s)$.
So $|C_*|\asymp s/E$ and $\nabla\lambda$ lies along the complex
null direction $e$ up to $o(E)$. In the second derivative the
term $-2in\nabla\lambda\otimes\nabla\lambda$ dominates $O(E+s)$.
After division by $C_*$ the scale is $D_*=E^3/(ds)$.
The transverse trace is $o(D_*)$ and the $\bar e,\bar e$ contraction
has magnitude comparable to $D_*$. Symmetry of $\nabla^4\Psi$
and $e\otimes\bar e$ acting as transverse trace on symmetric entries
turn these respectively into the trace-free part and the trace of the
**real** transverse Hessian of $J$ up to a factor $i\mu A$ and
$O(E+s)$ errors. Thus $|\nabla^2J(L,L)|\gtrsim D_*$.
At this point the differentials of the label, $x$ and $\Psi$ are
parallel and killed by $L$. Taking two derivatives of
$J=J_0+J_1 x$ and eliminating the second derivative of the label
using $\Psi$ yields precisely the last formula at flat.md 205–209.
Its bound divided by $D_*$ is $O((ds+s^2)/E^2)=o(1)$.
The contradiction proves the required shell exists.

## 6. Finite-order changes

[zero_hessian.md, 15–235](../zero_hessian.md#L15). I checked the
following changes for the alternative proof at finite order.

1. The ray sign argument removes the cubic. The squeeze gives
   $A-A_0,p-p_0=O(r^4)$ in physical distance, so the meridional
   direction ratios start in degree three. Their third derivatives
   at the core are real angular constants. In the iteration of §1
   only the two-slot error from the differentiated curl can carry
   these constants times a first derivative. The first crossed equation
   already makes both diagonal strains small. The off-diagonal
   combination is $u_y+Z_\rho=2(1+D^{-2})u_y$ modulo the target
   errors by (40). Its mean-free primitive times a real constant is
   skew-adjoint and commutes with $1+D^2$. The sum of the multipliers
   has modulus at least that of the real part off the two fitted modes.
   Higher ratio derivatives in the induction multiply lower displacement
   jets, for which the improvement has already been proved. This
   verifies (39) without assuming a flat primitive.
2. Here $J=O(r^2)$ in physical distance and hence in width by the
   secant argument, which bounds the slope by $O(r)$. Maximize $j/r$
   on shrinking intervals. The integral of the modified cost in
   zero_hessian.md lines 61–65 is at most
   $(1/4+C\sqrt{r_*})j(r_*)$. The same active-side calculation yields
   $|\nabla J|/s\to\infty$ and $|J_1|=O(|\nabla J|)$. The latter
   suffices in the final comparison of §5.
3. I checked the dependence of the frequency coefficient on higher
   background derivatives. Write $\mathcal T$ for the skew $N,L$
   block of frame rotation along $B$. The two commutator columns
   on transverse slots are $\mathcal T-M_{\perp\perp}$, and the
   transverse output matrix on $(v,w)$ is $-M_{\perp\perp}-\mathcal T$.
   Thus $-D$ of divergence cancels the rotation matrices and gives
   $2\sum M_{ij}\partial_i V_j$ in the transverse entries and
   $2b\kappa p_2 Xz$ in (79). The longitudinal commutator entries
   give first derivatives of $u$ and order-zero terms. In formal
   rotating coordinates $D$ preserves the order of a rotational
   coefficient error and raises no derivative beyond (49).
   Relative to the circular model the frame errors start at degree
   three and first derivatives at degree two. In (79) errors in
   the first-order coefficients start at degree two and in order
   zero at least at degree one. After one $D$, two derivatives
   falling on a transport coefficient can affect the zero-order
   term, but the second-order coefficients still agree to order
   $O(r^2)$ and the first-order ones to $O(r)$. At the next step
   only one derivative of the second-order coefficients can enter
   the second-order row through the elimination of $X\Delta_0 u$.
   Thus (52) has the required circular principal part at the core.
   The next transport on first-order rows can produce second
   derivatives only of $u$. The coefficient on harmonic $v$ in
   (53) therefore retains its circular value. In the prolonged
   system the third-order part vanishes at the core, and one
   derivative on its coefficients affects only the $u_j$ column
   at order $j$. Ordering the unknowns by degree, $u_j$ before
   $v_j$, now gives the same two diagonals as §3. No agreement of
   the lower rows to all orders with a vacuum field is needed.
4. For bounded nonzero frequency in (69), rescale a violating
   sequence to $y_{j-1}=1$, $s y_j=o(1)$, making the prescribed
   errors tend to zero for each fixed target power. The $u_j$
   slots are bounded by (59). The parallel scalar is controlled
   through the same orders by $in f_n$ and (2). Use the pullback
   projection of $\eta=\mathcal L_K B^\flat$. Since $\eta(B)=0$,
   $\mathcal L_B\eta=0$ and $[K,B]=0$, the projection satisfies
   $in\eta_n=\mathcal L_{K-qB}\eta_n$. A derivative on the one-form
   or the first derivative on $K-qB$ costs $O(s y_j)$ through
   order $j-2$. All other terms use lower derivatives of the
   one-form. Induction gives vanishing through $j-2$ in the limit.
   Projection commutes with the strain to the required accuracy by
   (39) and the original period bounds before rescaling. This
   supplies at least the three slots used in (26)–(27), so the
   limiting transverse values vanish as in §4 of the main review.
   If all lower degrees vanish, the transports in degree $a-1$
   kill $u_a$, divergence leaves $z_a=C\xi^a$, and in degree $a$
   the transports give $v_a=0$, $w_a=in z_a$,
   $Xu_{a+1}=0$, $Yu_{a+1}=n^2 z_a$. Equality of mixed derivatives
   kills $C$ for $a\ge1$. The last possible drift at $a=j-1$
   costs $s y_j=o(1)$. This contradicts the unit norm.

These checks leave (64) and the contradiction in §5 unchanged.
This route and the Laurent-series proof in the main review are
independent ways to cover the finite-order part once the angular
and formal inputs are in place.
