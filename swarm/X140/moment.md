# Integer transform and the binormal moment

X140, R21. Written proof, CLAIM pending review. The binormal moment was proposed in
[S5](../../rounds/R21/strategy/strategy.tex). This derivation gives explicit third-jet
entries and trace reductions, without solving for a derivative of curvature or torsion.
The brief writer's exact series checks in [brief/](brief/) are additional internal checks.

## 1. Standalone theorem for pairs

Let $(B,u)$ be a pair along a closed embedded curve $\Gamma$ in the sense of
[N](../../lean/statements/N.md). Thus $B$ is smooth and vacuum, $u$ is at least
$C^1$, $\operatorname{div}u=0$, $[u,B]=0$, $u\cdot B=1$, and on $\Gamma$,
$B$ is nonzero tangent and $u$ parallel to $B$. Suppose in a tube
$$
  (B\times u)^\flat=d\Psi,\qquad \Psi=\Lambda(s),\qquad \Lambda'(0)=0,
$$
where $s$ is a smooth first integral of $B$, zero and critical along $\Gamma$,
with positive definite transverse Hessian. A negative definite Hessian is allowed
by changing sign. Then $\Gamma$ is a round circle and, near it,
$$
                     B=c\nabla\phi,\qquad u=K/c,                    \tag{9}
$$
where $c\ne0$ is constant, $\phi$ is azimuth about the circle's axis and $K$
is the rotation field $\partial_\phi$. In particular $\Psi$ is locally constant.
The same conclusion holds without assuming $B(s)=0$ if one uses C7 [edee85c6]
in the constant-primitive case, as detailed below.

**Pair identities.** The flux form is closed by the bracket and divergence equations
and has period zero on the axis, so a primitive exists. Write $F=|B|^2$, $G=B(F)$,
$Z=B\times\nabla F$, $W=B\cdot(\nabla F\times\nabla G)$. Cartan's formula gives
$\mathcal L_u B^\flat=0$ by vacuum and $u\cdot B=1$. Commutation then gives
$uF=0$, $uG=0$. Hence $F$ is constant on $\Gamma$, and
$$
 B\times\nabla\Psi=B-Fu,\qquad G=-Z\Psi,\qquad
 dG(v)=-D^2\Psi(Z,v),\quad W=-D^2\Psi(Z,Z)\quad\text{on }\Gamma.    \tag{10}
$$
Only the last two identities are restricted to the axis. They follow since
$d\Psi=0$ there. In particular the identity in [9307579c] uses no ellipticity.
Also $dF$ is nonzero everywhere on $\Gamma$. Its vanishing at one point would
propagate by the $u$-flow along the entire axis, which would then be straight by
$D_B B=\nabla F/2$.

We can take $\Lambda'$ smooth from the right at zero. Indeed on $s>0$ it exists
by restriction to a transverse curve. On a normal disk take Morse coordinates
$s=\xi^2+\eta^2$. Choose the $\xi$-diameter so $Zs$ has a simple zero along it,
possible by $Z\ne0$ normal and definiteness. Now $-G/(Zs)=\Lambda'(\xi^2)$
extends smoothly along that diameter by ordinary division by $\xi$, since
$G=0$ on $\Gamma$. It is even, hence smooth in $\xi^2$ up to zero by repeated
application of $(2\xi)^{-1}\partial_\xi$. Its limit equals $\Lambda'(0)$ by
the mean-value theorem. Thus $G=-\Lambda'(s) Zs=O(\delta^3)$, where $\delta$
is transverse distance. If $B(s)=0$ was not assumed and $\Lambda'$ has a first
nonzero Taylor term, $B\Psi=0$ implies $B(s)=0$ near the core. A flat $\Lambda'$
makes $G$ flat on the core and hence identically zero by analyticity. If in
that case no invariant $s$ was assumed, C7 and the closed orbit give the
azimuthal field immediately, and §5 below identifies $u$.

Scale $B$ and $u$ inversely to give $|B|=1$ on $\Gamma$, leaving $\Psi$ unchanged.
Use the new $F,G,Z$ throughout. We first establish a moment for **any** harmonic
potential $\chi$ with $B=\nabla\chi$ along a unit-speed field line and
$G=O(\delta^3)$, without a pair.

## 2. Computation of the binormal moment

Let $L$ be arclength, primes its derivatives and $D$ Euclidean differentiation.
Put
$$
 A=D^2\chi,\qquad V=\operatorname{tr}(A^2),\qquad U=\operatorname{tr}(A^3),
 \qquad D_0=D^2(F/2).
$$
Direct differentiation and harmonicity give
$$
 \nabla F=2AB,\qquad D_0=A^2+D_B A,\qquad
 \Delta F=2V,\qquad \Delta G/4=B(V)+U .                            \tag{11}
$$
Indeed $\Delta G=B(\Delta F)+2\operatorname{tr}(A D^2 F)$ and
$2\operatorname{tr}(A D_B A)=B(V)$. On the axis $\nabla F/2$ is the curvature
vector $\boldsymbol\kappa$. Projecting $0=\nabla G=A\nabla F+D_B\nabla F$
normally gives $\nabla_L^\perp\boldsymbol\kappa=-A_\perp\boldsymbol\kappa$.
On a closed field line uniqueness for this linear equation makes curvature
nowhere zero. Locally take an arc of positive curvature.

Let $e_0,e_1,e_2$ be the positive Frenet frame, $k$ curvature and $y$ torsion.
Set
$$
 x=k'/k,\quad w=k^2,\quad r=x^2+y^2,\quad E=r+w/4,\quad
 p=x'-2y^2,\quad q=y'+2xy,\qquad
 S=xq-yp+wy/4=xy'-yx'+(E+r)y .
$$
The normal equation, $A e_0=k e_1$, symmetry and zero trace give the first matrix
below. The second has the frame derivatives as columns.
$$
 A=\begin{pmatrix}0&k&0\\k&-x&-y\\0&-y&x\end{pmatrix},\qquad
 \Omega=\begin{pmatrix}0&-k&0\\k&0&-y\\0&y&0\end{pmatrix}.
$$
In particular $V=2(w+r),\ U=-3wx$. Since the jets of $G$ through order two
vanish along the axis, (11) gives
$$
                       0=V'+U=2E'.                                \tag{12}
$$
The binormal vector $J=k e_2$ satisfies $D_LJ=AJ$. Thus
$D_J(Bv)=(D_J v)'$ there for any smooth scalar $v$, by the ordinary product rule.

Here are the algebraic details needed for the transverse derivative of (11).
Write $C_i=D_{e_i}A$, and $\dot M=M'+\Omega M-M\Omega$ for expressing
covariant differentiation in the frame. Then $C_0=\dot A$ and
$$
 C_0=\begin{pmatrix}
 -2w&2kx&2ky\\2kx&2w-p&-q\\2ky&-q&p
 \end{pmatrix},\qquad
 D_0=A^2+C_0=\begin{pmatrix}
 -w&kx&ky\\kx&3w+r-p&-q\\ky&-q&r+p
 \end{pmatrix}.
$$
Twice differentiating $G/2=B(F/2)$ yields
$$
 0=D^2(G/2)=k C_1 + D_0'+T D_0+D_0 T^t,\qquad
 T=\Omega+A=\begin{pmatrix}0&0&0\\2k&-x&-2y\\0&0&x\end{pmatrix}.
$$
The first term uses $\nabla(F/2)=k e_1$. Consequently the 12 and 22 entries
of $k C_1$ are respectively
$$
 a=q'+2y(r+p-w),\qquad b=-(r+p)'-2x(r+p).
$$
Full symmetry of $D^3\chi$ and zero trace give
$$
 k C_2=\begin{pmatrix}
 2wy&-kq&kp\\-kq&a&b\\kp&b&-2wy-a
 \end{pmatrix}.
$$
Tracing now gives the following two short reductions.
$$
 \begin{aligned}
 D_J U/3
  &=\operatorname{tr}(A^2 k C_2)
    =2w^2 y+2wxq-2wyp+w a-2wry
    =w(q'+2xq)=(wy)'',\\
 -D_J V/4
  &=-\tfrac12\operatorname{tr}(A k C_2)
    =wq+x(a+wy)+yb
    =wq+xq'-wxy-y(r+p)'\\
  &=S'+\tfrac34(wy)'-2y E'.
 \end{aligned}                                                    \tag{13}
$$
For the last equality use $x'q-y'p=yr'$, $w'=2xw$. No division by $x$ or
$y$ has been made. Using (11),(12) along the entire arc, the terms in $(wy)''$
cancel and we obtain
$$
                 \boxed{D_J(\Delta G/4)=-4S''.}                    \tag{14}
$$

**Why the two intermediate formulas in the brief differ.** The
[scalar check](brief/moment_check.py) first solves the normal-square
and mixed equations of $G_2=0$. The normal-square and binormal-square
equations together cannot determine the two free coefficients since
their sum is already $4E'$. The remaining binormal-square coefficient
of $G$ is therefore $4E'$ before imposing the last equation. In this
calculation retain $D^2(G/2)$ on the left of the formula for $kC_1$.
Its 22 entry adds $4E'$ to $b$ in $kC_2$. As $A_{12}=-y$ and
$(A^2)_{12}=0$, this adds $-16yE'$ to $D_J V$ and nothing to
$D_J U$. Thus the difference from differentiating the reductions
(13) without the last equation is exactly $-16(yE')'$. This explains
the nonzero intermediate difference in [the transcript](brief/moment_check.txt).
Both calculations give (14) when the required full $G_2=0$ holds.

## 3. Sign, linear return and the circle

Return to the pair. On each normal plane use physical coordinates
$a,b$ in directions $e_1,e_2$ and denote the degree-two term of $s$ by $Q(a,b)$.
Since $Z=2k e_2$ on the axis, (10) gives the homogeneous cubic
$$
                    G_3=-2\Lambda''(0) k Q Q_b .
$$
A derivative of $D^2G=0$ along the axis shows $D^3G$ vanishes there with any
tangential argument. Thus $D_J\Delta G$ uses just the normal cubic and equals
$$
 -2\Lambda''(0) k^2
 \left[(\operatorname{tr}D^2 Q)Q_{bb}+2|D^2Q\,e_2|^2\right].
$$
The bracket comes from $\partial_b\Delta_{a,b}(Q Q_b)$ and is strictly positive.
Integrate around $\Gamma$. The integral is zero by (14), so $\Lambda''(0)=0$.
In particular $G=O(\delta^4)$ and (14) gives $S''=0$, hence $S$ constant by
periodicity.

The transverse variational equation of $B$ in the Frenet frame is
$$
                   a'=-x a,\qquad b'=-2y a+x b .                   \tag{15}
$$
Indeed subtract $\Omega$ from $A$ in the variational equation. The tangential
component drops out of the two normal rows. Hence $k a$ is constant and
$(b/k)'=-2(y/w) k a$. The transverse linear return is a shear of determinant
one in these coordinates, also for the first-return map to any transverse
section identified with the normal quotient. The change of return time only
adds a tangent vector. Since the first integral $s$ has a definite Hessian on
that quotient, the shear preserves a positive definite form and so is the
identity, as a nontrivial shear has unbounded powers. Therefore
$$
                         \oint y/w\,dL=0 .                         \tag{16}
$$

For later use, **$E,S$ constant and (16) force a circle** in this setting.
If $r>0$ on some arc, (12) means $(x'+w/4,y')$ is perpendicular to $(x,y)$.
There is a smooth function $h$ on this arc such that
$$
        x'=(2y-h)y-w/4,\qquad y'=(h-2y)x .
$$
Substitution gives $S=rh+wy/2$ and $S'=rh'$, using $r'=-w'/4$.
Thus $h$ is constant. With this fixed constant these two equations extend along
the entire axis by real analyticity of the integral curve and its Frenet data
($k>0$). They imply $(2wy-hw)'=0$. Put $C=2wy-hw$. Then
$x'=C y/w-w/4$, impossible on integration around the axis by (16).
Thus $r\equiv0$, so $k$ is constant and $y=0$, giving a circle.

## 4. Harmonic uniqueness at the circle

In the unit-speed normalization the azimuthal reference potential $\chi_*$
is the circle radius times azimuth, oriented along $B$. Its gradient and Hessian
agree on the axis with those of $\chi$ by the matrix $A$ above with $x=y=0$.
The potentials have the same period and their difference can be taken zero
on the circle. If the analytic difference is nonzero, let $P_d(L,a,b)$ be
its first nonzero homogeneous transverse term, $d\ge3$. The lowest-degree
Laplace equation gives $\Delta_{a,b}P_d=0$. In fact the metric in the
Frenet tube is $da^2+db^2+(1-ka)^2 dL^2$, so all remaining terms of the
Laplacian lower degree by at most one.

The change in $F$ starts at degree at least $d$, because the reference field
is purely tangential and the squared transverse change starts at $2d-2$.
The reference field differentiates in $L$ without lowering degree, and its
own $G$ is zero. The first change in $G$ is therefore
$$
                      G_{d-1}=2k\,\partial_a P_d .                 \tag{17}
$$
This is nonzero wherever $P_d(L,\cdot)$ is a nonzero polynomial. A homogeneous
harmonic polynomial of degree $d\ge3$ independent of $a$ would vanish.
If $\Lambda'$ is flat, $G$ is flat, contradicting (17). Otherwise let its
first nonzero Taylor term be $c_j s^j$, $j\ge1$. By (10) the leading term
of $G$ is $-2k c_j Q^j Q_b$. This has exactly one real nodal line, whereas a
nonzero planar harmonic homogeneous polynomial of degree $2j+1$ has $2j+1$
distinct nodal lines, by the sine and cosine solutions of the polar Laplace
equation. Again (17) is impossible. Thus $B$ is azimuthal.

## 5. The witness and continuation

For $B=c\nabla\phi$ the vector $Z$ in (10) is everywhere nonzero and parallel
to the rotation axis. Since $G=0$, $\Psi$ is constant along small line segments
parallel to that axis. Such a segment through a point of $\Gamma$ samples every
sufficiently small $s\ge0$ by definiteness. Thus $\Lambda$ is constant near
zero and $u=B/F=K/c$ by (10). This proves the theorem. If the vacuum field
extends to a connected larger domain, $R^2 B=c K$ there by analytic continuation,
where $R$ is cylindrical distance to the line. The field cannot be regular at
a point of the line since its norm nearby would be $|c|/R$. This proves the
field assertion throughout. Every invariant torus in a compact filling of the
kind considered here consists of complete rotation orbits.

## 6. The resonant filling

For completeness one can dispense with C7 in the main application. Suppose
$G\equiv0$ in the smooth nested filling, with no Hessian hypothesis. Then
$F$ is constant along the axis and §§2–3 apply to give $k>0$, $E,S$ constant
after the same scaling. In particular $F$ restricted to a potential section
has nonzero differential at its centre. Each sufficiently small enclosing
circle contains points of larger and smaller $F$ by testing on two opposite
rays. Since $P$ preserves $F$, its rotation on each such circle is rational.
Continuity gives one rational value and hence $P^q=1$ near the axis for
some $q>0$. The shear (15) must be the identity, giving (16). Section 3
forces the circle, and (17) with $G=0$ proves the field is azimuthal.
This argument uses only the regular annular coordinates of the continuation
proof. A normalized witness is $K/c$.

## 7. Why the hypothesis on the primitive matters

The statement concerns a witness with the specified primitive. Even on a closed
circle one can choose a different, non-Killing normalized witness if that
hypothesis is dropped. For example in a tube about $R=R_0>0$, $z=0$, in
cylindrical coordinates, take
$$
 B=c\nabla\phi,\qquad
 u=\partial_\phi/c+R(R-R_0)\partial_z/c,\qquad c\ne0 .
$$
Both divergences vanish, $B$ is curl free and these fields commute because their
coefficients depend only on $R$ and both are tangent to $R=\mathrm{const}$.
They have pairing one, are parallel on the circle and
$(B\times u)^\flat=(R-R_0)dR$. Here $W$ vanishes identically and $u$ has nonzero
$Rz$ strain on the circle. The primitive $(R-R_0)^2/2$ vanishes on a cylinder,
so it has no strict transverse extremum and cannot be a function of a definite
label. This example has an axisymmetric field and does not answer Question 2.
