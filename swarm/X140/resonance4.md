# A third-derivative obstruction at a single resonant torus, including shear

X140, R21. CLAIM pending review. A strengthening of the earlier
[shorter test](resonance.md). This proof uses the long optional
mixed-quadratic exclusion but no level-five classification.
It applies whether or not a filling is supplied.

**Theorem.** In the setting of [resonance.md](resonance.md),
$\mathcal T=O_S(4)$ forces the azimuthal field. Thus in any
nonazimuthal example $\mathcal T$ has a nonzero normal derivative
of order one, two or three somewhere on that torus.

**Shorter special case.** The only branch using the long mixed
exclusion has a nondegenerate extremum of $F|_S$ transverse to a
closed line and nonzero linear shear at that line. Either a degenerate
local extremum or identity linear return at a local extremum suffices
to bypass the entire mixed argument. The remaining proof uses the
moments and the Killing derivative below, without X62 or the algebraic
trajectory argument of constant_energy.md.

The new point is to use a **critical** closed line of $F|_S$,
where $W$ vanishes. In the last case the fourth-order strength
jet has uncontrolled time dependence. We use a Euclidean Killing
field along the critical line and only the first four coefficients
in the normal defining coordinate of the torus.

## 1. Coordinates at an extremal line

We can assume $G$ is a nonzero germ since otherwise the result
follows by resonance.md §2. On every local potential section through
$S$ its section arc is analytic. Indeed choose a small time such that
the disk function $G$ at that time is not the zero germ, possible
by analyticity on the tube. It vanishes on the smooth arc. The
convergent Puiseux argument of [selection.md §1](selection.md)
then makes the arc analytic. Transport by $B/F$ makes $S$ analytic.

Choose any local maximum or minimum of $F|_S$, for example a global
maximum. On each section arc $F$ is nonconstant as a germ, since
otherwise it would be constant on an open patch by transport and
hence on all of $S$. Its critical points on the arc are isolated.
Thus the critical set on the torus is a compact one-manifold tangent
to $B$, so the chosen extremum lies on a closed line. Take this as
the limiting line. The order of the first variation from the extremal
value across it is finite and **even**.

Use unit strength on this line by scaling, and let $L$ be its least
positive potential period. The magnetic return $P$ after $L$ maps
the arc through the base point into itself locally and preserves
$F$ on it. It preserves orientation on this arc since the flow on
the orientable surface preserves orientation and the oriented flow
direction. Thus it preserves each side of the base point. By strict
monotonicity of $F$ on each side, $P$ fixes the arc pointwise. This
gives regular bands on both sides with the same returning time $L$.

Use analytic coordinates $r,\theta$ as in resonance.md §3, centred
at this point. In particular $r=0$ is the arc, $dr\wedge d\theta$
is the area form. The construction (70) now uses analytic coefficients.
Write $a_1$ for its first shear. We can assume $a_1$ is not identically
zero on the arc. Otherwise (71) for $m=1,2$ and the subsequent
argument give $G=O_S(3)$ on the adjacent regular band, which suffices
by resonance.md §2. On the dense set of points of the arc where
$a_1 F_0'\ne0$, apply (71),(72) up to order three. It follows that
the coefficients of $F$ through degree three in $r$ are time
independent, including at the limiting point by continuity.

As in (70) write $B/F=\partial_t+Z$, where $t$ is potential time.
The section velocity is Hamiltonian,
$$
 Z=-\Psi_\theta\partial_r+\Psi_r\partial_\theta,\qquad
 \Psi=\sum_{j=1}^4 r^{j+1}a_j(\theta)/(j+1).
$$
Let $f_*$ be the time-independent Taylor polynomial of $F$ in $r$
through degree three. In these coordinates
$$
             F=f_*+O(r^4),\qquad G=f_* Z f_*+O(r^4).              \tag{93}
$$
This follows since $\partial_t+Z$ preserves the ideal of $r^4$.
At the limiting line $F_0'=0$ and the coefficient of $r$ in $G$
is $F_0 a_1 F_0'$, so $dG=0$ there. The curvature equation of
[moment.md §2](moment.md) gives $k>0$ all along this closed
line, and $dF=2k e_1^\flat$ is normal to $S$. Thus $(f_*)_r\ne0$.

Take $X_*=(f_*-1)/2$ and complete it to analytic section coordinates
$X_*,Y$ with $dX_*\wedge dY=dr\wedge d\theta$, both zero at the base
point. In actual physical coordinates use $X=(F-1)/2$ and this same
$Y$. We have $X=X_*+O(r^4)$. Thus, expressing $\Psi$ as a function
of $X_*,Y$ and evaluating it instead at $X,Y$, we have
$$
       G=-2(1+2X)^2\Psi_Y(X,Y)+O(r^4),\qquad
       B(Y)=F\Psi_X(X,Y)+O(r^4).                                  \tag{94}
$$
Also $dX\wedge dY=\iota_{\partial_t}(F dV)+O(r^3)$. In the exact
coordinates $t,X_*,Y$ we have $F dV=dt\wedge dX_*\wedge dY$
and $B/F=\partial_t+Z$, so
$F\partial_t=B+\nabla\Psi(X_*,Y)\times B$ as in (18).
Consequently both the Jacobian through degree one needed for (32)
and the quadratic transport of $Y$ are available. All the involved
transverse jets through degree three are periodic over $L$, by
the seam argument after (70). We are not assuming an actual
normalized witness.

Write the section arc as $X=\varphi(Y)$, with $\varphi$ of finite
even order $d\ge2$ at zero. The same graph holds in $X_*,Y$, and $r$ is
a unit times $X-\varphi(Y)$, with leading linear part a constant
multiple of $X$. The polynomial Hamiltonian in $r$ satisfies
$$
             \Psi(X,Y)=(X-\varphi(Y))^2 A(X,Y).
$$
Thus $\Psi_2=\alpha X^2/2$ with $\alpha=2A(0,0)$, and
$\alpha\ne0$ exactly when $a_1(0)\ne0$. The linear coordinates on
the physical normal plane are $X_1=ks$, $Y_1=b/k+mks$ where $s,b$
are normal and binormal distance, and $m'=\alpha+2y/w$ as in (19).
These follow from (94) through degree one. We have used $L$ for
the period and use a prime for unit-speed arclength differentiation.

## 2. What the existing moments give at the limiting line

Write $A_j,\varphi_j$ for homogeneous parts of $A,\varphi$ in
this paragraph. Then
$$
       \Psi_3=X^2 A_1-\alpha X\varphi_2,\qquad
       \Psi_4=X^2 A_2-2X\varphi_2 A_1+
                    \alpha\varphi_2^2/2-\alpha X\varphi_3 .
$$
If $\alpha\varphi_2\ne0$, the quadratic of $G$ has a nonzero mixed
term by (94), and no pure $Y^2$ term. As $A$ is a unit, $\Psi$
has a weak sign. Thus (29) holds after the usual linear shift
of $Y$ by a constant multiple of $X$. This case is excluded by
[mixed.md](mixed.md) through [angle.md](angle.md).
In detail the inputs to (30),(31) are precisely the quadratic and
cubic of $G$ from (94), the transported $Y$ through order two, (32),
the sign test on $\Psi$ and periodicity of the axis data. The shift
retains all these jet identities. The exclusion is for this ODE
system, so it applies here.

Otherwise $\Psi_3=X^2 A_1$. By (94) the quadratic of $G$ is a
constant multiple of $X_1^2$. Its trace would have strict sign
unless zero, impossible by $\Delta G=8E'$ and periodicity. Hence
$A_1$ is a multiple of $X$, and $E$ is constant. Also
$\alpha\varphi_3=0$ since either $\alpha=0$ or $d\ge4$ by evenness.
Thus $\Psi_4$ is divisible by $X^2$, and
$$
                   G_3=A_3 X_1^3+B_3 X_1^2Y_1
$$
for constants $A_3,B_3$ now denoting the cubic coefficients of $G$.
By the binormal trace (14),(21), $\nu S_{\rm mom}''=-B_3/8$.
Here $S_{\rm mom}$ is the quantity called $S$ in moment.md.
Periodicity gives $B_3=0$ and constant $S_{\rm mom}$.

For $\alpha=0$, periodic $m$ gives (16), so the limiting orbit is
a circle by [moment.md §3](moment.md). Apply §3 below.

For $\alpha\ne0$, use the companion trace (20)–(21) with the shear
correction in [constant_energy.md §1](constant_energy.md). Since
$S_{\rm mom}$ is constant this reads $(\nu H)'=-3A_3 w/8$, hence
$A_3=0$ by periodicity. Thus $G=O(\delta^4)$ in transverse distance
$\delta$ to the limiting line. Constant $w$ is impossible by closure
and the nonzero shear. On a moving arc the constant $E,S_{\rm mom}$
give constant $h$ and $H=2E^2-hS_{\rm mom}$, so $(\nu H)'=0$
forces $H=0$. This gives (26) by the first paragraph of
constant_energy.md §4. The functions
$1,m,m^2+\nu^2$ are linearly independent, with $\nu=1/w$.
Indeed $m'=\alpha+\nu(h+D\nu)$ makes a constant $m$ impossible.
The other dependence would give $(m+c_*)^2+\nu^2=C_*>0$ for real
constants, impossible by precisely the polynomial comparison at
the end of constant_energy.md §3 using (19),(26). We do **not** assume
(28) for this fourth-order term. Equation (93) would not justify it.

## 3. A circle at the critical line

If this line is circular, compare with its azimuthal reference as in
(17). A first nonzero difference of potentials has degree $j+1$,
$j\ge2$. Its $G_j$ is a nonzero planar harmonic polynomial somewhere,
and the velocity difference has order at least $j$. On the section
the return consequently differs from identity by $O(\delta^j)$.
Indeed in a circular Frenet tube with arclength as time the transverse
velocity is $O(\delta^j)$, giving this displacement for bounded time.
The local potential section is a graph over the normal plane, so its
return coordinates have the same estimate, even for repeated traversal.
Thus $a_1(\theta)=O(\theta^{j-1})$ by (70) or the first derivative
of $P$ on $r=0$.

On $S$, $G=0$ while $G_r=F_0 a_1 F_0'=O(\theta^j)$ by criticality
and (93). Thus at every point on the limiting orbit the degree-$j$
term of $G$ is divisible by the **square** of the defining linear
form of the torus. Indeed in the section variables the coefficients
of $\theta^j$ and $r\theta^{j-1}$ both vanish at this degree.
The coordinate change is nonsingular at each time. This contradicts
the simple nodal lines of a nonzero homogeneous harmonic polynomial.
Thus the field is azimuthal in this case.

## 4. A Killing field on the last oscillating branch

Use the constant vector from constant_energy.md §4,
$$
           V=(w/2-E)e_0+k'e_1+k(y-h)e_2 .
$$
Here $h$ is the constant in the rod equations (26).
Along the axis the vector $J+h e_0$, $J=k e_2$, has derivative
$-V\times e_0$ by the Frenet equations. Therefore it is the
restriction of a Euclidean Killing field $K$ whose linear part is
$v\mapsto-V\times v$. Along the axis
$D_B K=(DB)K$, since $D_B J=(DB)J$ there.
Thus the single-valued harmonic function
$$
                       Q=K\chi-h=K\cdot B-h
$$
vanishes together with its differential on the axis. Harmonicity
follows by commuting the Laplacian with the Killing derivative.
Skew symmetry and vacuum give
$$
           [K,B]=\nabla Q,\qquad K F=2B(Q),\qquad
                     K G=2B^2(Q)+\nabla Q\cdot\nabla F.          \tag{95}
$$
If $Q$ has a first nonzero transverse term of degree $j\ge2$, it is
planar harmonic and the first term of $K G$ is
$2k\partial_s Q_j$ of degree $j-1$, also nonzero and planar harmonic.
Indeed $B$ preserves transverse order. Then $K X$ has order at least
$j$. If $Q$ is identically zero, so are $K X$ and $K G$.

By (94) and analytic division in $X$ at $X=\varphi(Y)$, write
$$
       G=\sum_{i=0}^3 X^i B_i(Y)+(X-\varphi(Y))^4 C(t,X,Y),
                                                                    \tag{96}
$$
with $B_i$ time independent. One can use the ordinary cubic Taylor
polynomial in $X-\varphi(Y)$ of the first term on the right of
(94). On $X=\varphi(Y)$ the $X$ derivative of $G$ is
$$
                4(1+2\varphi)^2 A(\varphi,Y)\varphi'(Y).
$$
It has exact order $d-1$ since $A(0,0)\ne0$. All terms with
$i\ge2$ in that derivative have order at least $d$, so $B_1$
has order exactly $d-1$. Let $D$ be the smallest total degree of
a term involving a positive power of $Y$ in the sum in (96).
Thus $4\le D\le d$ since $G=O(\delta^4)$.

Consider $K G$ through degree $D-1$. The part $K X\,G_X$ is above
the first possible nonzero degree of $K G$ by (95), or zero.
The remaining derivative involves $K Y,K t$, with $K Y=1$ on
the axis because $K=J+h e_0$ there. Through degree $D-1$, derivatives
in $Y,t$ of the last term in (96) are divisible in the Taylor series
by $X^4$: differentiating the fourth power in $Y$ gives a factor
of order at least $3+d-1>D-1$, and replacing $X-\varphi$ by $X$
in its fourth power costs order at least $3+d$.

If $K G$ first appears below degree $D-1$, this would make its leading
harmonic polynomial divisible by $X_1^4$, impossible. Hence at degree
$D-1$ we have a polynomial harmonic in physical normals (possibly
zero) of the form
$$
     P(X_1,Y_1)+X_1^4 R_*(t,X_1,Y_1),
$$
where $P$ is the $Y$ derivative of the degree-$D$ part of the sum
in (96). It is a **nonzero fixed polynomial** of degree at most
three in $X_1$, homogeneous of total degree $D-1\ge3$.
This follows also if $K G$ has higher order or vanishes identically,
since then $K X$ makes no contribution at degree $D-1$.

Apply the physical planar Laplacian divided by $w$, namely
$\partial_X^2+2m\partial_X\partial_Y+(m^2+\nu^2)\partial_Y^2$
on the linear coordinates. The coefficients at powers zero and one
of $X$ receive no contribution from $X^4 R_*$. By independence of
$1,m,m^2+\nu^2$, each of the three second derivatives of $P$ has
both coefficients zero. The $X$ second derivative therefore forces
the coefficients of $P$ at powers two and three of $X$ to vanish,
and the $Y$ second derivative forces the same at powers zero and one since the total
degree is at least three. This contradicts $P\ne0$.

The contradiction excludes the last branch and proves the theorem.
