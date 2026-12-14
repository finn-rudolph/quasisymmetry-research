# Second fast harmonic in the periodic force-free chart

**CLAIM for review.** In [spin §1](spin.md) the leading first harmonic
must always be the bending monomial $b_*z/2$. In particular the two
helicities are QA. This removes the extra alternatives in the hypotheses
of [spin §2](spin.md). The result applies at every winding, without a
rationality assumption. The argument starts with the extra assumption of
a second-order expansion, then removes it in §4.

Write the limiting circles as $|z|=R$ and $|z|=rR$ with $0<r<1$,
$q=r^2$. For the leading signal $f_1=P(z)+T(\bar z)$ use
$T(w)=\overline{N(\bar w)}$ with $T(0)=0$. Suppose this harmonic function
is not a monomial. By [disk §§1,4](disk.md) the circle data are not
rational and all other positive frequency coefficients $f_n$ vanish.
In particular neither $P$ nor $T$ is a polynomial. Indeed, if the
negative part were polynomial, multiplication by a power of $z$ on the
outer circle would give holomorphic disk data of constant modulus,
necessarily a finite Blaschke product up to scaling. Conjugate for the
other case. Since the circle is interior, $P,T$ are holomorphic past it.

## 1. The compulsory term in the second harmonic

Use the gauge (4) in spin.md. Let $U=R(t)(y+u\eta+u^2\eta_2+\cdots)$,
$Z=u\zeta+u^2\zeta_2+\cdots$. For this section denote the positive first
coefficient of $\eta$ by $\xi$, the positive second coefficient of
$\eta_2$ by $\xi_2$, and that of $\zeta_2+Jy\cdot\eta_2$ by $v_2$.
All products of Fourier coefficients and dot products are complex
bilinear. From (1)–(2) in spin.md the only time frequencies in
$\eta,\zeta$ are $\pm1$. With $e_+=(1,i)$ and $e_-=(1,-i)$ write
$$
 \xi=\nabla(Q_1(z)+L(\bar z))=a(z)e_++l(\bar z)e_-,
 \qquad a=Q_1',\quad l=L'.
$$
These functions include an arbitrary translation in the constant
term of $a$. The first signal and its derivatives are
$$
 \begin{split}
 P(z)&=p_0+b_*z/2+z a(z)-Q_1(z),\qquad T(w)=w l(w)+3 L(w),\\
 P'(z)&=b_*/2+z a'(z),\qquad T'(w)=4l(w)+w l'(w).
 \end{split}                                                       \tag{1}
$$
Take $Q_1(0)=L(0)=0$. Primes on one-variable functions always mean
derivatives of those functions in their displayed arguments.

Let $G$ denote the coefficient of $u^2 e^{2it}$ in $F$. The required
formula, up to arbitrary harmonic summands $H(z)+K(w)$, is
$$
 G(z,w)=H(z)+K(w)+P'(z)l(w)+a(z)\big(T'(w)+4l(w)\big),\qquad w=\bar z.
                                                                      \tag{2}
$$
Here and below the independent argument $w$ is a complex variable,
not the integer winding in spin.md.

To verify (2) directly, in [X144 (1)](../X144/transverse.md) write
$D_0=U_t-\epsilon Z(1,0)^t$ and $l_0=1+\epsilon U_1+\kappa Z_t$.
Through order two $D_0=U_t+O(u^3)$, and $l_0-1=O(u^2)$ has only
first time harmonics at that order. In the determinant and covector
formulas the terms involving $\kappa Z_i$, the factor $h^{-1}$, and
$l_0$ therefore introduce no second time harmonic at order two.
In fact $h=1+\kappa |y|^2+O(u^2)$, with at most first harmonics
in that error at order two. Consequently the two bulk equations give
$$
 \operatorname{div}\xi_2=-\det D_y\xi=4 a'l',\qquad
 \nabla v_2+(2i+2J)\xi_2=-(D_y\xi)^t(J+i)\xi=-4i l a' e_+ .          \tag{3}
$$
Indeed $(J+i)\xi=2i l e_-$ and $e_+\cdot e_-=2$.
If $\xi_2=A_2e_++B_2e_-$, (3) gives
$$
 v_2=-4i a l+V(w),\quad B_2=a l'+i V'(w)/4,\quad
 A_2=a'l+U_2(z)
$$
by the $z$ and $\bar z$ derivatives and
$\operatorname{div}\xi_2=2(\partial_{\bar z}A_2+\partial_z B_2)$.
The additive functions are holomorphic in their indicated variables.

For the strength, using $(h-1)/(2\kappa)$ instead of $\log h/(2\kappa)$
does not change this coefficient: the difference at order two uses
at most the stationary seed and the first variation with only first
harmonics. The former quantity is
$$
 |D_0|^2/2+\sigma U_1+Z_t+\tfrac\kappa2(\sigma U_1+Z_t)^2 .
$$
The last square starts at order three including the prefactor. Also
$((J+i)\xi)^2=0$. Thus $G=y\cdot\xi_2+2i v_2+b_*l$, since the
$e^{2it}$ coefficient of $(R(t)\eta)_1$ is $l$. The mixed terms in this
expression are $z a'l+w a l'+8al$, giving (2) after (1) and absorption
of a purely antiholomorphic term into $K$.

## 2. Comparing the two traces on a common complex variable

Each actual $F_2$ on a selected curve is a scalar multiple of $F_1^2$.
As the first variation of $F_2$ is zero throughout, division by $u^2$
and passage to the limit give constants $\beta,\gamma$ with
$$
     G=\beta f_1^2 \quad (|z|=R),\qquad
     G=\gamma f_1^2 \quad (|z|=rR).
$$
For example evaluate $F_2/F_1^2$ at one point of each curve to see
convergence of the constants. No terms from contour motion enter here.

Put $A=P(z)+T(R^2/z)$, $C=P(z)+T(qR^2/z)$, $h_1=P(z)-P(qz)$,
$b=C(qz)/A$. As in disk.md the outer and inner moduli are
$s_0,k s_0$, and with $g_1=N(z)-N(qz)$ one has
$$
 b+\frac{k^2}{b}=1+k^2-\frac{h_1 g_1}{s_0^2}=:S(z),\qquad
 A=\frac{h_1}{1-b}=\frac{s_0^2(1-k^2/b)}{g_1}.                     \tag{4}
$$
These are identities of germs along the outer circle. The quantity
$S$ is holomorphic on a neighborhood of the closed disk. The formula
for $C$ is holomorphic across the closed annulus $qR\le |z|\le R$.
Apply the identity theorem to the inner trace with $w=qR^2/z$
and evaluate it at $qz$, $|z|=R$; the arguments $qz$ and $R^2/z$
now lie in the two holomorphy disks of (2). Subtracting the result
from the outer identity, with $D=z\partial_z$, $\Delta p=p(z)-p(qz)$
and $l_*(z)=l(R^2/z)$, yields
$$
 \Delta H+\big((D+4)\Delta a\big) l_*+
       (\Delta a)(4-D)l_*=(\beta-\gamma b^2) A^2.                  \tag{5}
$$
Here $\Delta P'=D\Delta a$ and
$$
 (4-D)l_* = T'(R^2/z)=-\frac{z}{R^2}D(A-P).                        \tag{6}
$$
In particular $\Delta a$ is nonzero as a function, since otherwise
$a$ is constant and (1) makes $P$ affine.

## 3. The branch obstruction

The discriminant $S^2-4k^2$ has a zero of odd order in $|z|<R$.
Otherwise it has a holomorphic square root throughout the disk
(all zeros have even multiplicity, so factor them and take a logarithm
of a nonvanishing factor). Zeros on the circle have even order too,
since $b$ is analytic in a collar and is a root of the quadratic.
Hence $b$ could be extended holomorphically throughout by matching
one germ and (4) would extend $A$ meromorphically over the closed disk.
This would make the boundary data rational by the finite Blaschke
factorization, already excluded. The discriminant is nonzero at the
origin as $k<1$.

We can therefore continue (4) to either local sheet near zero from
the germ in (5), avoiding zero and the finitely many branch points
and zeros of $h_1g_1$. A loop about the odd-order zero interchanges
the roots. Along these paths continue $l_*$ by the linear differential
equation (6). All other coefficients in (5) are single-valued, and (5)
persists. Let $j\ge1$ be the vanishing order of $g_1$ at zero.
There $h_1$ has order one by $P'(0)=b_*/2$.
On the sheet with $b\to1$ we have $A\sim c z^{-j}$, $c\ne0$,
and $1-b=h_1/A$ has order $j+1$. On any fixed small sector
(6) gives $l_*=O(|z|^{1-j})$: integrate after multiplying by
$z^{-4}$, allowing an additional $z^4\log z$ term at a resonant
higher power. Since $\Delta H,\Delta a,D\Delta a$ vanish at zero,
the left side of (5) is $O(|z|^{2-j})$. If $\beta\ne\gamma$ the
right side has order $-2j$. If $\beta=\gamma\ne0$ it has order
$1-j$. Both contradict the bound, so $\beta=\gamma=0$.

Now compare two continuations of (5) on a sector near zero, one on
each sheet. Their difference $L_*$ in $l_*$ satisfies
$$
 (\Delta a)D L_*=\big(D\Delta a+8\Delta a\big)L_*,
 \qquad L_* = c_* z^8\Delta a
$$
by division on a sufficiently small punctured sector. But (6) implies
$(4-D)L_*=-(z/R^2)D(A_+-A_-)$ with a nonzero leading term of order
$1-j$, since $A$ on the other sheet vanishes at zero.
This contradicts the displayed solution. The argument uses no
assumption on the orders of the odd branch points, or on the actual
values of the free harmonic terms in (2).

## 4. No need for a second-order expansion

In fact retain only the hypotheses of spin §1, with the first
variations converging in $C^3$ on the common disk (one may take
convergence in $C^4$ before the small gauge change). We work with
the projected second Fourier coefficients of $R(-t)U-y$ and
$Z+Jy\cdot(R(-t)U-y)$ divided by $u^2$, calling them $\xi_2,v_2$
again. Their sizes need not be bounded. Put $G_u=F_2/u^2$.
The Taylor expansions of the **equations** in §1 give
$$
 \operatorname{div}\xi_2=f_u,\qquad
 \nabla v_2+(2i+2J)\xi_2=p_u,\qquad
 G_u=y\cdot\xi_2+2i v_2+b_*l+o(1).
$$
Here $f_u,p_u$ converge in $C^1$ to the right sides of (3), and the
last error tends to zero in $C^2$. Indeed retain the exact linear terms
at zero parameters, which include the potentially large second
coefficients, then expand the smooth residuals in the entire deviations,
$\sigma,\kappa=O(u)$. A purely parameter-linear term has no second
harmonic. Every quadratic term divided by $u^2$ can use the limiting
first variations, with an $o(1)$ error, and any term with an undetermined
bounded ratio $\kappa/u$ has zero second harmonic at the limit as in §1.
All residuals are smooth functions of first derivatives and scaled
parameters at the seed.

This gives convergence of $\Delta_y G_u$ uniformly, independently of
any homogeneous second coefficients. With $d_u=\operatorname{curl}\xi_2$
use
$$
 2i d_u=\operatorname{curl}p_u-2 f_u,\quad
 \Delta_y\xi_2=\nabla f_u+J\nabla d_u,\quad
 \Delta_y v_2=\operatorname{div}p_u-2i f_u+2d_u .
$$
The limit of $\Delta_y G_u$ is exactly $\Delta_y G_*$ for the mixed part
$G_*$ of (2), by the particular solution of (3) in §1.
The contours are smooth small perturbations of the two circles and
bound disks. Write the exact outer relation
$G_u=\beta_u(F_1/u)^2$. If $|\beta_u|$ tends to infinity along a
subsequence, $G_u/\beta_u$ tends uniformly throughout the moving outer
disk to the harmonic extension of $A^2$ from $|z|=R$. Here the comparison
function extends harmonically past that circle by the exponentially
decaying Fourier series of the analytic circle data. The boundary
error tends to zero uniformly, and so does the Laplacian error, hence
the assertion by the maximum principle with a quadratic barrier.
On the inner circle the limit must be a scalar multiple of $f_1^2$,
by evaluating the exact translated-profile ratio at one point to
bound and extract its scalar. This contradicts disk §4.

Thus $\beta_u$ stays bounded, and along a subsequence it tends to a
complex $\beta$. Compare $G_u$ as above to $G_*$ plus the harmonic
extension of $\beta A^2-G_*$ from the outer circle. This gives a limit
of the form (2) with analytic harmonic terms on a neighborhood of the
closed disk. It also supplies the inner relation with some $\gamma$ by
the same ratio argument. Sections 2–3 now apply without change.

In particular this proof controls sequences, not only formal parameter
branches, **at the level of the leading rigidity statement**. It excludes
two distinct limiting positive radii with a nonmonomial leading first
harmonic or with any helicity other than QA for sufficiently small
members. A sequence with a monomial leading harmonic and higher
symmetry-breaking terms beyond all orders would require more than
spin §2.
