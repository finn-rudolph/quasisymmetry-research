# What a fully flat label at a periodic core would have to do

X140, R21. CLAIM pending review. This is an additional reduction, separate from
the proofs for definite labels and regular accumulation. It isolates precisely
the remaining field problem when **no** smooth defining function has a nonzero
jet at the axis.

Use [continuation.md](continuation.md), (1)–(2), with $B^\flat$ of period
$2\pi$ and $P$ of finite order $q$, taken least. We study transverse selected
circles shrinking to $o$. The resonance and $M=0$ tests remain unchanged.
In this file we **do not** assume (5), the analytic divergence identity.
If (5) holds, [periodic.md](periodic.md) gives a contradiction already.

## 1. An equivalent local field condition

If such accumulation occurs, after shrinking the disk there is a complex
real-analytic function $z$ on it and a real-analytic function $\Phi$ on a
neighbourhood of zero in $\mathbb C$ with
$$
 \begin{gathered}
 z(o)=0,\quad \operatorname{rank}_{\mathbb R} dz(o)\ge1,\qquad
 z(Pa)=e^{2\pi i\nu}z(a),\qquad \nu=j/q,\quad j\in\mathbb Z_{>0},\quad (j,q)=1,\\
 f(a,t)=\Phi(e^{i\nu t}z(a)),\qquad
 \Phi(\xi)=f(o,0)+2\operatorname{Re}\xi+O(|\xi|^2).
 \end{gathered}                                                       \tag{54}
$$
The map $z$ is a homeomorphism onto a disk, analytically invertible off $o$.
In particular $|B|$ is constant on the axis. The selected leaves close to
it have $|M|=1$ in the transported marking.

Conversely, **if** a vacuum field with the indicated potential section and
return realizes (54) with such a map $z$, a smooth flat invariant label
can be supplied to it so as to make infinitely many tori accumulating at
the axis QS, with one pair. This construction is given below. No such
vacuum field has been established here.

### Proof of necessity

Use the averages, $R,H,h,z_k,\alpha$ in [periodic.md](periodic.md).
Equation (7) and closedness of $\alpha$ on $R>0$ still hold. Indeed the
calculation $\mathcal L_V H=0$, $VR=0$, $\alpha(V)=-1$ uses only
$V f=-f_t$ on $W_0\ne0$. It follows by Stokes on small disks that $R(o)=0$.
Also $dh(o)=0$ since $h$ is constant on every selected circle. Otherwise
opposite rays would give values strictly above and below $h(o)$ on the
same circle. The nonvanishing observation after (1) now gives a mode
$z_j$, $j>0$, with $dz_j(o)\ne0$. Write $z=z_j$.

On each selected circle $\partial_\theta z_k=i(k/q)\gamma z_k$,
$\gamma=-1/\lambda$. For each nonzero germ $z_k$ its restriction is nowhere
zero on every sufficiently small circle of the sequence. Otherwise it would
vanish on whole circles shrinking to $o$, impossible by analytic uniqueness.
Thus $z$ has constant positive modulus on these circles and nonzero winding.
If the rank at $o$ is two, $z$ is already a local analytic coordinate of
degree $\pm1$. In rank one, rotate the mode by a constant for the analysis
and take coordinates $x=\operatorname{Re}z,y$ with
$z=x+iV_1(x,y)$, $dV_1(0)=0$. The restriction $V_1(0,y)$ cannot vanish
identically since every small surrounding circle meets $x=0$. Write its first
term as $c y^d$, $d\ge2$, $c\ne0$. In particular $o$ is an isolated zero.
The local degree of $z$ is zero for even $d$ and $\pm1$ for odd $d$, by
counting the signed preimages of a small regular value on the imaginary axis.
The nonzero winding forces odd $d\ge3$.

Consequently on either branch $j\gamma/q=\pm1$, the sign fixed by the
orientation. Every nonzero mode has $k\gamma/q$ integral, hence $k$ a
multiple of $j$. The $z$-map takes each sufficiently small selected circle
diffeomorphically onto its round circle, by the exact angular derivative.
The seam formula gives the claimed action of $P$ on $z$. Comparing its
rotation on the selected circles with $z$ of winding $\pm1$ there gives
$\iota+\lambda\in\mathbb Z$, hence $|M|=1$.

For the rank-one case put $r=|z|^2$. Its small positive levels are connected
regular circles. Indeed in analytic coordinates it has the form
$\xi^2+\eta^{2d}$. To see this, minimize $x^2+V_1(x,y)^2$ in $x$ near
zero by the implicit function theorem. The minimizer $x_*(y)$ has order at
least $d+1$ since $V_{1,x}(0,0)=0$. The minimum is
$c^2 y^{2d}+O(y^{2d+1})$, absorbable by a change of $y$. The difference
from the minimum is $(x-x_*)^2$ times a positive analytic unit, giving
the other coordinate. Thus small selected circles are whole $r$-levels.
On them $dz$ has full rank, since the tangential derivative has nonzero
angular speed and $dr\ne0$.

In fact $dz$ has full rank on a punctured disk. If $V_{1,y}$ had zeros
arbitrarily near the origin off it, a continuous path of such zeros tending
to zero would meet every sufficiently small selected circle, impossible.
Here the elementary analytic zero-set fact follows from Weierstrass
preparation in $y$, allowed by the finite order on $x=0$. For the resulting
monic polynomial, take the squarefree part over the field of meromorphic
germs in $x$. On each sufficiently small open half-interval in $x$ the
coefficients have no poles and its discriminant never vanishes. Real roots
there continue along the interval, and tend to zero at its inner end by
the original Weierstrass polynomial. On $x=0$ the zero is isolated.
Thus $z$ on each small $r$-circle is a local diffeomorphism of degree
$\pm1$, hence a diffeomorphism. This proves the homeomorphism property
including continuity of the inverse at zero. It also shows that $q$ is the
denominator of $\nu$ in lowest terms, since a power of $P$ identical on this
neighbourhood is identical on the disk by analytic continuation.

For completeness, the waveform in (54) is analytic even in the possibly
singular coordinate $z$. On the punctured disk $h$ and the ratios
$z_{nj}/z^n$ for positive $n$ are constant on the $r$-circles. Indeed $V$
annihilates each ratio and $r,h$ on the dense patches where it is defined,
since $V z_k=-i(k/q)z_k$. Thus the differentials wedge to zero with
$dr$, and we use connectedness. The resulting functions of $r$ have
convergent Laurent expansions at zero with at most a finite pole. Restrict
to an analytic line on which $z$ has a simple zero, and change its signed
parameter to $\xi$ with $r=\xi^2$. The restrictions are even meromorphic
functions of $\xi$. A pole is impossible. For a ratio, a pole of order
$p>0$ would give the analytic identity
$$
             (z\bar z)^p z_{nj}=z^n U(r),\qquad U(0)\ne0.
$$
On the complexification, the smooth complex curve $\bar z=0$ is not
contained in $z=0$. In rank one this follows from $V_1(0,y)\not\equiv0$,
and in rank two it is immediate. Restriction to the curve contradicts
the identity. The average $h$ is bounded, so has no pole either.

Thus $z_{nj}=z^n Q_n(r)$ and $h=Q_0(r)$ with analytic coefficients.
The representation gives a convergent analytic sum near zero. Indeed
all $z_{nj}$ extend with a common bound to a fixed complex section
neighbourhood by compactness of the time period. On the chosen line,
take a common small circle $|\xi|=\epsilon$ where $|z|\ge c_*\epsilon$.
The even Laurent argument and pole removal give
$|Q_n|\le C(c_*\epsilon)^{-n}$ on $|r|\le\epsilon^2$. Summing the
Fourier series with conjugate terms now gives (54), undoing the constant
rotation of $z$ if one was used. Its linear part follows from $z=z_j$.

### Proof of sufficiency when one may choose the label

Choose $\delta=\pm1$ so $I=|z|^2$, $\phi=\delta\arg z$ give positive
orientation on the punctured disk, with
$\omega=D(I,\phi)\,dI\wedge d\phi$, $D>0$. By (54), $P$ translates
$\phi$ by $2\pi\delta\nu$, and $D$ is invariant under this translation.
Take a decreasing sequence $I_n\to0$ and disjoint small radial bands
$|I-I_n|<\epsilon_n$ away from zero. Set
$$
 d_n(\phi)=\frac{D(I_n,\phi)}{2\max_\phi D(I_n,\phi)},\qquad
 S=I+\sum_n (d_n(\phi)-1)(I-I_n)
                        \chi_*((I-I_n)/\epsilon_n),
$$
where $0\le\chi_*\le1$ is a smooth bump supported in $(-1,1)$, one at
zero and nonincreasing with absolute argument. This $P$-invariant $S$ is
smooth on the punctured disk with $S_I\ge d_n>0$ on each band, since
$\chi_*(t)+t\chi_*'(t)\le1$. Outside the bands $S=I$.
In particular $S\to0$ at $o$ and $S=I_n$ precisely on $I=I_n$.

Choose an increasing relabeling $\rho=\Lambda(S)$ making it smooth and
flat at $o$ while keeping $\Lambda'>0$ on the regular interval.
Here is one construction. Take a locally finite sequence of nonnegative
smooth bumps $b_n$ on the positive $S$-interval, supported away from
zero individually, positive in sum and tending in support to zero, with
a finite supplement near the outer boundary. Each
$\int_0^{S} b_n(z_*)\,dz_*$ extends smoothly, identically zero near $o$.
On a compact disk multiply each by a positive weight small enough that
its norms through order $n$ are at most $2^{-n}$. The sum has the desired
properties. Transport by (1) to obtain a smooth invariant label in space.

On the levels $I=I_n$ the derivative $\rho_I$ is proportional to
$D(I_n,\phi)$ with a factor constant on the circle. Thus the action angle
$\theta$ of §1 in [continuation.md](continuation.md) equals $\phi$ there
up to an origin. In detail, $\omega=(D/\rho_I)d\rho\wedge d\phi$,
and normalization divides the angle derivative by the mean of $D/\rho_I$.
We may take $\iota=\delta\nu$ with a suitable lift. The profile in (54)
then depends only on $\theta+\iota t$ on each such torus, and is nonconstant
for small $I_n$. This gives the promised sequence, irrespective of whether
the density $D$ is invariant under continuous rotation. It shows why
vanishing of (5) cannot simply be inferred for a purely flat label by the
interior flatness argument.

## 2. Return orders and an obstruction from the existing level-five theorem

In rank one the derivative of $z$ at $o$ has image a real line preserved
by rotation through $2\pi\nu$, so $q\le2$. Also $d_D f(o,t)$ is a
nonzero covector times a pure sinusoid with a suitable phase. Since first
derivatives along the orbit vanish, the axis curvature vector has simple
zeros at the zeros of the sinusoid, by $D_B B=\nabla F/2$.

In rank two we claim $q\le3$. More precisely, the Jacobian $J_z$ defined
by $d\operatorname{Re}z\wedge d\operatorname{Im}z=J_z\omega$ must have
a **nonradial Taylor term of degree at most three in $z$**. If $q\ge4$
this is impossible because $P$ preserves $\omega$, hence $J_z$ is invariant
under rotation of order $q$. Such a rotation acts on the monomial
$z^a\bar z^b$ by a character with exponent $a-b$.

Here is the proof. Normalize to unit axis speed, changing potential time,
frequency and profile by the corresponding constant scalings, which
preserve the property of a radial three-jet. Put $\xi=e^{i\nu t}z(a)$,
using the rescaled frequency. By (54) the map $\xi\mapsto(F,G)$ has
invertible derivative at zero: in the original normalization its two
linear parts are $2\operatorname{Re}\xi$ and
$-2\nu f(o,0)\operatorname{Im}\xi$. The derivative along $B$ acts on
functions of $\xi$ by $F$ times the rotation derivative of frequency
$\nu$. Consequently $H=B G=h(F,G)$ analytically, with
$h_F=-\nu^2<0$ and $h_G=0$ at $(1,0)$ after the scaling.
Write $J_*$ for the Jacobian of this plane map. By (1),
$$
         W=F J_*(\xi) J_z(a).
$$
If $J_z$ has radial three-jet in $z$, replace it here by its rotation
average, giving a nonvanishing analytic $w(F,G)$ with $W-w(F,G)$ of
transverse order at least four along the whole axis. The profile relation
$h_G=G(\log|w|)_F+h(\log|w|)_G$ holds exactly. Indeed
$B(\log|W|)=h_G$ by divergence in the local coordinates $(t,F,G)$,
and $W/w$ is constant along the magnetic lines, since $|\xi|=|z(a)|$.

Thus we have actual real data through level five, in exactly the sense
of [M145, Theorem (H)](../M145/hierarchy.md), [M145 review](../M145/REVIEW.md),
exact and ACCEPTED. The harmonic potential has unit gradient along the axis,
$W\ne0$ implies nonvanishing curvature, $H-h$ vanishes identically and
$W-w$ vanishes through degree three. The cited theorem is for formal
profile pairs satisfying the profile relation and does not require an
actual divergence-free witness. Apply [38754102], the exact ACCEPTED
real level-five classification at $h_F\ne0$. It forces constant Frenet
data along the axis. For clarity, the last sign step needs only those
data. In the parallel frame of [M156 §1](../M156/composition.tex),
$t_*=1/|K|^2$, $a_*=g/K$, $c_*=Q\bar K/K$ are constant, with
$K$ complex curvature, $Q$ the quadrupole and $g$ the linear coefficient
of $G$. The level-two equations are
$K'=g-2\bar K Q$, $g'=h_F K-2\bar g Q$,
$4\operatorname{Im}(\bar K g)=w_0\ne0$. Thus torsion
$\operatorname{Im}(a_*-2c_*)$ is constant, hence zero by closure of
the constant-curvature curve. The two equations then give
$h_F=a_*^2+2c_*(\bar a_*-a_*)$, with
$2\operatorname{Im}c_*=\operatorname{Im}a_*\ne0$.
Taking the real part gives $h_F=|a_*|^2>0$, a contradiction.

This leaves only orders one through three in the rank-two case with
nonradial density at low order, and orders one and two in the ramified
rank-one case. None of these is needed for accumulation at an interior
regular torus, or at any core admitting a smooth label with a nonzero jet.

## 3. The remaining axis cannot have an improper Euclidean symmetry

This is an additional obstruction for **both** ranks, including any planar axis.
A spherical axis is impossible too. No divergence identity (5) is used.
Use unit speed on the axis, length $\mathcal L$, and write $\Omega=2\pi j/(q\mathcal L)$
for the frequency in that normalization. The plane map in §2 from $\xi$
to $(F,G)$ has invertible derivative in both ranks. Therefore
$W=F J_*(\xi)J_z(a)$ has **strictly one sign off the axis** in a small tube,
and is identically zero on the axis in rank one. Also $H=h(F,G)$ in both
ranks with $h_F=-\Omega^2$, $h_G=0$ on the axis.

### Rank two

For completeness, the argument from level two alone is as follows
(compare the loop identity [4e61c220], proved ACCEPTED). In the Frenet
frame write
$$
 \nabla F/2=k e_1,\qquad \nabla G/2=k(a e_1+d e_2),\qquad A=D B .
$$
Here $k>0$, and $d=c/k^2$ with $4c=W|_\Gamma\ne0$ constant by §2.
First $\nabla G=A\nabla F+D_B\nabla F$ gives
$a=k'/k+A_{11}$, $d=\tau+A_{12}$. Then
$-\Omega^2\nabla F=\nabla H=A\nabla G+D_B\nabla G$ gives
$$
              -\Omega^2=a'+a^2+d^2-2\tau d .
$$
In particular $\oint\tau/k^2\ne0$, and the arclength mean satisfies
$\langle\tau^2\rangle>\Omega^2$. Indeed equality would require
$a=0$, $d=\tau$, hence $\tau^2=\Omega^2$ pointwise, forcing constant
curvature and torsion and a nonclosing helix.

An improper Euclidean isometry preserving the axis reverses torsion,
even if it reverses arclength orientation, so is excluded. For an axis
on a sphere of radius $R$ the outward radius unit vector is
$-\cos\eta\,e_1+\sin\eta\,e_2$ with $\cos\eta=1/(Rk)>0$,
by differentiating its orthogonality to the tangent. Hence $\eta$ is
single valued and $\eta'=\tau$. This also makes $\oint\tau/k^2=0$.

### Rank one

In this case the curvature vector has simple zeros, already excluding
spherical curves. On the arclength cover write $d_D f(o,L)=p(L)\ell$
for a fixed nonzero covector $\ell$ and a pure real sinusoid $p$ of
frequency $\Omega$. Along an arc with $p\ne0$,
$$
                    \nabla G=(p'/p)\nabla F.                       \tag{55}
$$
Indeed $G=f f_t$ and $f=1$, $f_t=0$ on the orbit, and both differentials
annihilate the tangent. The zeros of $p$ are determined intrinsically
by the zeros of the curvature vector. On this arc the axis and (55)
determine the full symmetric trace-free matrix $D B$. They give its
action on the tangent by $D_B B=k e_1$, its action on the normal by
$\nabla G=A\nabla F+D_B\nabla F$, and the last entry by zero trace.

Suppose an improper Euclidean isometry $R$ with linear part $O$ maps
the axis onto itself, sending $L$ to $\epsilon L+L_*$ for $\epsilon=\pm1$.
Compare $B$ and $\widetilde B=\epsilon O^t B\circ R$. They agree on
the axis. In (55) for $\widetilde B$ the sinusoid is
$p(\epsilon L+L_*)$, proportional to $p(L)$ since it has the same
frequency and zero set. Hence $D\widetilde B=D B$ on every arc of
positive curvature. But
$$
                 \widetilde W=-W\circ R
$$
by the cross product and the two orientation factors $\epsilon$.
Thus $W-\widetilde W$ is strictly of one sign off the axis.

To see why this is impossible, take harmonic potentials for the two
fields on such an arc. Their difference, after subtracting a constant,
has transverse order at least three and is not identically zero. Let
$P_d(L,a,b)$ be its first homogeneous normal term, in physical Frenet
coordinates. As in (17) it is harmonic in $a,b$. The same argument
applies with torsion: differentiation along the tangent on scalars is
$(\partial_L+\tau(b\partial_a-a\partial_b))/(1-ka)$ and preserves
transverse order. Since both fields have transverse components of order
at least one, the strength difference is $O(\delta^d)$ for transverse
distance $\delta$. Thus
$$
 G-\widetilde G=2k\partial_a P_d+O(\delta^d),\qquad
 W-\widetilde W=4k^2\partial_a\partial_b P_d+O(\delta^{d-1}).
$$
The last leading term is nonzero where $P_d$ is nonzero. A polynomial
of degree $d\ge3$ with zero mixed derivative could contain only $a^d$
and $b^d$, impossible by harmonicity. It is itself harmonic of positive
degree, so changes sign. This is the contradiction.

### Additional axis tests in rank one

Choose the signed Frenet frame on the arclength cover by writing
$T'=k_s e_1$ with $k_s=p\beta$, $\beta>0$, absorbing the amplitude in
$\ell$ so that $p$ has unit amplitude. The frame extends analytically
at the simple curvature zeros, and is periodic on the $q$-fold cover.
Write $x=\beta'/\beta$ and $y=\tau$. The normal block of $A$ is
$(-x,-y;-y,x)$ by (55), hence (15) holds with $k$ replaced by $\beta$
in its solution. Since the linear return on that cover is the identity,
$$
                       \oint y/\beta^2\,dL=0 .
$$
At **each** zero of $p$ there are further constraints
$$
          \beta''=\beta y^2,\qquad (\beta^2 y)'=0 .                 \tag{56}
$$
Indeed in the rank-one coordinates of §1 the derivative $V_{1,y}$
there (now $y$ denotes the second disk coordinate) has one strict
sign on the punctured disk and vanishes at the centre. Its first
derivatives vanish there. Consequently every section Hessian of $f$
at $o$ annihilates $\ker\ell$. At $p=0$ the ambient differential of
$F$ is zero, so the section Hessian is simply its ambient Hessian on
the section tangent plane. The transported $\ker\ell$ is the binormal
line by continuity from $p\ne0$. In $D^2(F/2)=A^2+D_B A$ the 22 and 12
entries are $x'+x^2-y^2$ and $-y'-2xy$ by the displayed normal block,
which gives (56).
