# A third-derivative obstruction at a single resonant torus, including shear

X140, R21. CLAIM pending review. A strengthening of the independent
[shorter test](resonance.md). This proof uses the long optional
mixed-quadratic exclusion but no level-five classification.
It applies whether or not a filling is supplied.

**Theorem.** In the setting of [resonance.md](resonance.md),
$\mathcal T=O_S(4)$ forces the azimuthal field. Thus in any
nonazimuthal example $\mathcal T$ has a nonzero normal derivative
of order one, two or three somewhere on that torus.

The new point is to use a **critical** closed line of $F|_S$,
where $W$ vanishes. In the last case the fourth-order strength
jet has uncontrolled time dependence. We use a Euclidean Killing
field along the critical line and only the first four coefficients
in the normal defining coordinate of the torus.

## 1. Coordinates at an end of the band

Use the annulus and limiting line of resonance.md §1. We can assume
$G$ is a nonzero germ since otherwise the result follows by §2 there.
On the section through the limiting line the arc of $S$ is analytic.
Indeed choose a finite time such that the disk function $G$ at that
time is not the zero germ, possible by analyticity on the tube.
It vanishes on the smooth arc. The convergent Puiseux argument
of [selection.md §1](selection.md) then makes the arc analytic.
The magnetic return $P$ after the common period $L$ of the band
fixes the arc pointwise, by analyticity and the sequence of returning
points. The strength restricted to the arc is not constant because
the limiting point is approached through distinct values. Extend the
arc slightly past the limiting point. Use unit strength on the limiting
line by constant scaling, scaling the period as well. A repeated
traversal in this period causes no problem.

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
order $d\ge2$ at zero. The same graph holds in $X_*,Y$, and $r$ is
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

If $\alpha=0$ then $\Psi_3$ is divisible by $X^2$. The quadratic of
$G$ is therefore a constant multiple of $X_1^2$. By $\Delta G=8E'$
and periodicity it vanishes. Then (21) holds and [409e2084], exact
ACCEPTED, gives a round circle as in
[degenerate.md §§2–3](degenerate.md). These steps use just the
periodic $m$ with zero shear and the constant-coefficient cubic in
(94). We exclude the circle in §3 below.

If $\alpha\ne0$, $\Psi$ has a weak sign since $A$ is a unit,
so $\Psi_3$ has no pure $Y^3$ and (29) holds in the mixed case.
If $G_2$ is nonzero it is mixed after a shift of $Y$ by a constant
multiple of $X$, since a pure $X_1^2$ is impossible by periodicity.
This is excluded by [mixed.md](mixed.md) through [angle.md](angle.md).
In detail the inputs to (30),(31) are precisely the quadratic and
cubic of $G$ from (94), the transported $Y$ through order two, (32),
the sign test on $\Psi$ and periodicity of the axis data. The shift
retains all these jet identities. The exclusion is for this ODE
system, so it applies here.

It remains to have $\alpha\ne0$ and $G=O(\delta^3)$ in transverse
distance $\delta$ to the limiting line. Use
[constant_energy.md §§1–3](constant_energy.md) and the first paragraph
of its §4. Their inputs are (19), constant $E$ and the two traces of
a constant-coefficient cubic in $X_1,Y_1$ as supplied by (94).
They give $G=O(\delta^4)$ and the constant-$h$ equations (26)
with $w$ variable and $H=0$. The case of constant $w$ is impossible
there by closure and the nonzero shear. In particular $m$ is
transcendental over $\mathbb C(\nu)$ for $\nu=1/w$, as proved just
after (28) using (26),(19) alone. We use only that
$1,m,m^2+\nu^2$ are linearly independent. We do **not** assume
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
both coefficients zero. The $X$ second derivative kills its
coefficients at powers two and three of $X$, and the $Y$ second
derivative kills those at powers zero and one since the total
degree is at least three. This contradicts $P\ne0$.

The contradiction excludes the last branch and proves the theorem.
