# Winding, a strict modulus inequality and the one-turn phase

**CLAIM for review.** These are exact analytic arguments, applicable to the
force-free leading problem in [M183 §§4–5](../M183/result.md),
[549111d3](../../knowledge/graph/549111d3.md) and
[d63ddb2c](../../knowledge/graph/d63ddb2c.md). No statement in this file by
itself implies a finite-amplitude equilibrium.

Let a nonconstant complex harmonic map $f=P+\overline{N}$ be smooth on the
closed unit disk, $P,N$ holomorphic and $N(0)=0$. Suppose its modulus is
constant on the unit circle and also on the circle of radius $r$, $0<r<1$.
Normalize the constants to $1,k$ respectively. Then $0<k<1$ by harmonic
uniqueness and the strict maximum principle. Write $q=r^2$.

## 1. The two windings always agree

Put
$$
 A(z)=f(z)\quad (|z|=1),\qquad
 C(z)=P(z)+\overline{N(q/\bar z)}\quad(q\le |z|\le1).
$$
The second function is holomorphic on the open annulus, smooth on its
closure, and $C=f$ on $|z|=r$. The identity theorem applied on that circle
gives
$$
 C(z)\overline{C(q/\bar z)}=k^2 .                                      \tag{1}
$$
In particular $C$ is zero-free on the closed annulus. For $|z|=1$,
$$
 C(z)+C(qz)=A(z)+f(qz).
$$
But $|f(qz)|<k$ and the two nonzero summands on the left have the same
argument by (1). Thus $\Re(C(z)/A(z))>0$. Consequently the winding $w$ of
$A$ equals that of $C$ at either edge and at $r$. This uses neither real
analyticity nor a sign condition on the angular derivatives.

The means of $\log |C|$ on annular circles are affine in log radius,
with slope $w$ by Cauchy–Riemann. For $a_j$ the Fourier coefficients of
$A$, Jensen's inequality for the logarithm and Parseval give
$$
 k^2 r^{-2w}\le \langle |C(z)|^2\rangle
 =1-\sum_{j<0}(1-q^{2|j|})|a_j|^2, \qquad |z|=1.
$$
Using $C(qz)$ instead gives
$$
 k^2 r^{2w}\le 1-\sum_{j>0}(1-q^{2j})|a_j|^2 .
$$
In particular **$k\le r^{|w|}$ with equality only for a pure monomial**.
Indeed, for $w>0$ equality kills $N$ and then equality in Jensen makes
$|P|$ constant on all annular circles by (1) and harmonicity of
$\log|P|$ with the two constant boundary values. More directly
$\log|P|=w\log|z|$ on $r\le |z|\le1$, so $P/z^w$ is constant. Conjugate
for $w<0$. Equality for $w=0$ is impossible.

In particular there is **no nonmonomial rational example**, of any
degree, multiplicity, or winding. M183 D.2 (accepted in the scope of
[the review, item 12](../M183/REVIEW.md)) gives exactly this equality
for rational data. To see the last input directly, if $A$ is rational,
$C$ keeps all its exterior poles and scales all its interior poles by $q$
including multiplicities. At infinity $C-A=O(1/z)$, while at zero
$C(z)-A(z/q)=O(z)$. Reflection in the unit circle for $A$ and (1) for
$C$ now give the zeros of $C$ by keeping the exterior zeros and scaling
the interior ones by $q$. Conjugate $f$ if necessary so $A$ has either a
pole or a finite nonzero value at infinity (a zero there becomes a pole
by $A\mapsto1/A$). Then $C/A$ has the limit 1 at infinity and no
exterior divisor, so the mean of $\log|C/A|$ on $|z|=1$ is zero.
This gives $k=r^w$. This also shows that (5.2) in M183 with $k=r^w$
cannot give any additional solutions.

## 2. A necessary crossing for nonmonomials

Use $h=P-P(q\,\cdot)$, $g=N-N(q\,\cdot)$. On $|z|=1$ put
$$
 b=\frac{C(qz)}{A}=1-\frac{h}{A},\qquad
 c=A\overline{C(z)}=1-Ag.
$$
Then
$$
 bc=k^2,\qquad b+\bar c=1+\bar A f(qz),\qquad
 b+c=1+k^2-hg .                                                       \tag{2}
$$
The last sum is holomorphic into the disk. Write $b=B e^{i\xi}$,
$c=D e^{-i\xi}$ with $B,D>0$. We have
$| (B+D)e^{i\xi}-1 |< k <1$, so $B+D<2\cos\xi$. Hence
$$
 |h|^2-|g|^2=(D-B)(2\cos\xi-B-D).                                   \tag{3}
$$

Suppose $|h|>|g|$ on the unit circle. Then $B<k<D$ there. The function
$S=1+k^2-hg$ omits the real ray $(-\infty,2k]$ on the circle, since a
real value of $b+c$ requires $\sin\xi=0$ and then $b,c>0$ unequal.
It omits that ray in the disk as well by the argument principle, since
the winding about every point on that ray equals the winding about an
arbitrarily distant point. The roots of $X^2-SX+k^2=0$ never have
modulus $k$ (that would put $S$ in $[-2k,2k]$). The smaller root
therefore gives a single-valued holomorphic continuation of $b$ to the
disk, $|b|<k$. Thus $A=h/(1-b)$ extends holomorphically, forcing $g=0$
and the monomial by §1 or the two constant moduli in the holomorphic
case. Conjugate if $|g|>|h|$ everywhere.

In particular every nonmonomial must have a point where $|h|=|g|$,
equivalently $C(z)=C(qz)$ by (1), (3). At that point $h=\bar g$.

## 3. Monotone winding of magnitude one suffices for rigidity

Suppose $A$ goes weakly monotonically around the circle once, in the
positive sense. Then $|P(z)-P(qz)|>|N(z)-N(qz)|$ for every $|z|=1$.
Here are details including weak monotonicity to avoid any assumption of
strictly positive limiting spacing.

For a harmonic extension of such data the real derivative of $f$ is
invertible at every interior point. Precompose by a disk automorphism
taking zero there; the new angular map is still weakly monotone and onto.
For every real linear projection of the boundary map to a unit direction,
let $u$ be its projected boundary function minus its average. The
projection ranges over $[-1,1]$ before subtracting the mean. The positive
and negative arcs of $u$ are nonempty and separated by two points (one
may choose any point in each intervening zero interval). A real affine
function on the plane vanishing on the chord through those points can
be signed so its product with $u$ is nonnegative everywhere and positive
on a nonempty arc. Since $u$ has mean zero, this gives a nonzero first
Fourier mode. Thus every projection has nonzero gradient at zero.
The proper local diffeomorphism of the open disk into itself has degree
one by boundary winding, hence is an orientation preserving diffeomorphism.

For two points in the interior join their images by a straight segment
$w(t)$, and lift it to $z(t)$. The differential inequality
$|P'|>|N'|$ implies
$$
 |(P\circ z)'|>|w'-(P\circ z)'|,\qquad
 2\Re\,((P\circ z)'\overline{w'})>|w'|^2.
$$
The second inequality integrates to
$|\Delta P|>|\Delta N|$. This still holds with one prescribed boundary
endpoint by moving that endpoint radially to it from inside. Indeed the
strict positive excess over $|w'|^2$ integrated on the first half of the
segment is bounded below uniformly, by compactness in the open image disk,
since the other endpoint stays interior and the limiting segment has
positive length. This proves the desired inequality with other endpoint
$qz$. By §2, $f=cz$ for a unimodular constant $c$. For negative winding
of magnitude one conjugation gives $c\bar z$.

## 4. Locking any other harmonic suffices, with no winding assumption

Suppose that for some integer $n\ge2$ there is a complex harmonic $f_n$
smooth on the closed disk, equal to $A^n$ on the outer circle and to
$\lambda f^n$ on the inner circle for some constant $\lambda$. Then $f$
is a monomial. In the application to translated profiles this applies
after normalization whenever another positive time frequency is present.
Vanishing on one whole circle forces the harmonic in question to be zero
on the whole disk.

Use $C_n$ defined from $f_n$ as $C$ from $f$. By holomorphy,
$C_n=\lambda C^n$ throughout the annulus. Let $h_n$ be the corresponding
holomorphic difference of the positive parts. On $|z|=1$ this gives
$$
 h_n=A^n(1-\lambda b^n),\qquad h=A(1-b),\qquad
 R(b)=\frac{1-\lambda b^n}{(1-b)^n}.
$$
The rational function $R(X)$ is not invariant under $X\mapsto k^2/X$,
since it has a pole at $1$ (even if $\lambda=1$) and none at $k^2$.
Consequently
$$
 R(X)=U(X+k^2/X)+X V(X+k^2/X)
$$
for rational functions $U,V$ with $V\not\equiv0$. This follows by
reducing modulo $X^2-SX+k^2$ over the field of rational functions of
$S$, or by subtracting the two conjugate values and dividing by
$X-k^2/X$. If $S=1+k^2-hg$ is constant then $hg=0$ by its value at
zero and the conclusion is immediate. Otherwise clear denominators to
write
$$
 D(S)h_n= h^n\big(U_0(S)+b V_0(S)\big)
$$
on the whole circle for polynomials $D,U_0,V_0$ with $V_0\not\equiv0$.
The equality extends by continuity across the exceptional boundary
points. Indeed a disk holomorphic function continuous to the boundary
and zero on an open arc is identically zero by reflection, so the
exceptional finite values of $S$ have preimage with empty interior on
the circle.

Write $J=D(S)h_n-h^n U_0(S)$, $L=h^n V_0(S)$. These are holomorphic
with $L\not\equiv0$, and $J=bL$ on the circle. Thus
$J^2-SJL+k^2L^2=0$ there and on the disk. The quotient $J/L$ is a
bounded holomorphic root (all interior singularities are removable).
For the conclusion one need not assume it has a continuous boundary
extension. In fact it does. At a boundary point with distinct roots
the restriction to a small connected half-neighborhood in the disk
must pick a single local branch, by continuity of the polynomial and
separation of the roots. At a double root both branches have the same
limit. Thus it extends continuously, agreeing with $b$ on the dense
set where $L\ne0$, hence everywhere. In particular $b,c$ are disk
holomorphic, continuous on its closure.

Now $A=h/(1-b)$ on the boundary where the denominator is nonzero.
The division at boundary zeros requires care. The holomorphic identity
$bc=k^2$ gives $(1-b)(1-c)=hg$. On a neighborhood of any boundary
point with $b=1$ use $1/A=g/(1-c)$, a continuous holomorphic quotient
nonzero there since $|A|=1$ and $c=k^2$. Thus $A$ has a meromorphic
extension to the disk continuous and nonzero on a collar of the
boundary. It has only finitely many poles and zeros. By removing them
with finite Blaschke factors and applying the maximum principle to the
remaining function and its reciprocal, $A$ is rational. Apply §1.

## 5. Nonmonomials do exist for the bare disk problem

For **every** $0<r<1$ there are nonmonomial real-analytic solutions
with $P'(0)\ne0$, arbitrarily close to a nonzero constant. Their
winding is zero. This distinguishes the two-modulus test (even with
locking in the sense of §4 except that all other time harmonics are
zero) from the **spacing** test for a QS equilibrium.

For a real $\delta$ seek
$$
 P=1+\delta p,\qquad N=-\delta p+\delta^2 v,\qquad
 p(z)=z+O(z^2),\quad v(0)=0 .
$$
The precise constant value of $|f|$ on the outer circle is left free,
then we rescale. Let $\mathcal P$ keep just the strictly positive Fourier
modes, $d_q p=p-p(q\,\cdot)$, and $u=-p+\delta v$. Impose on the unit
circle
$$
 \begin{split}
 0&=\mathcal P\big(v+\bar v+|p-\bar p+\delta\bar v|^2\big),\\
 0&=\mathcal P\big(p\,\overline{d_qp}+u\,\overline{d_qu}\big).
 \end{split}                                                        \tag{4}
$$
The first equation is precisely the nonconstant part of $|f|^2=\mathrm{const}$
after division by $\delta^2$. For the second, write
$A=\sum a_j z^j$ on $|z|=1$. For $\ell>0$ subtract the inner
squared-modulus coefficient divided by $r^\ell$ from the outer one.
Opposite-sign pairs cancel. The difference is
$$
 \sum_{j>0}(1-q^j)
 (a_{j+\ell}\bar a_j+a_{-j}\bar a_{-j-\ell}),
$$
exactly $\delta^2$ times the coefficient in the second row of (4).
So the conditions are equivalent for $\delta\ne0$.

Use complex Fourier series of finite norm
$\sum |f_j|R^{|j|}$ for any fixed $R>1$, viewed as a real Banach algebra.
The unknowns $p-z,v$ have modes $\ge2,\ge1$ respectively. Both rows
are real analytic into the subspace of strictly positive modes.
At $\delta=0$ a solution is $p=z, v=z^2$. The derivative in $v$ is the
identity in the first row and zero in the second. The derivative of
the second row in $p$ is $2(1-q)\dot p/z$, since the other summand
$2z\,\overline{d_q\dot p}$ has only negative modes. This is an
isomorphism onto the stated range. The implicit function theorem gives
the claimed family for sufficiently small real nonzero $\delta$.
Indeed $P'(0)=\delta$ before rescaling, both analytic parts are
nonconstant and $f$ is uniformly close to 1 on the full disk.
To get formal phase locking as a translated profile one can use just
the oscillation $2\Re(e^{it} f)$, at both radii. Its phase on either
circle is nonconstant and of degree zero, incompatible with the
limiting X144 spacing as explained in [spin.md](spin.md).

The estimates and the argument are local in $\delta$ for each fixed
$r$. There is no analytic dependence claimed at $r=1$.

## 6. Two additional restrictions on the bare test

A nonmonomial necessarily has $k>1/3$. At a point of §2 with
$C(z)=C(qz)$ we have $2k=|A(z)+f(qz)|>1-k$.
In particular for nonzero winding the radius ratio must satisfy
$r>3^{-1/|w|}$. Equivalently the bare test is rigid for
$r^{|w|}\le1/3$, with no phase inequality needed.

Suppose moreover that **both** circle phases are weakly monotone
with positive winding $w$. Then the annulus $r<|z|<1$ maps by
$f$ as a regular $w$-sheeted covering of $k<|\zeta|<1$.
In fact at either boundary
$\Re(\bar f\,\partial_r f)>0$ by the boundary maximum principle
applied to $|f|^2$ on the appropriate filled disk. If the angular
speed of the phase is $\omega\ge0$,
$$
       2zP'=r_z\partial_{r_z} f+\omega f
$$
there, where $r_z=|z|$. Thus $zP'$ has the same winding $w$
and no zero on each boundary, and has no zeros between them.
The Jacobian at the boundary is nonnegative by the same two
derivatives, strictly positive at some point. Hence
$|N'/P'|<1$ throughout the open annulus by the maximum principle.
This makes $f$ a positive local diffeomorphism there. For an image
point strictly inside $|\zeta|=k$ the difference of boundary
degrees is zero, and for $k<|\zeta|<1$ it is $w$.
The local inverse theorem and compactness therefore give
the covering assertion, excluding points of modulus $k$ in
the open annulus by openness. Conjugation treats negative windings.

This last argument does not extend the degree-one proof through
the entire disk. The bound on $N'/P'$ between the circles gives
no control at the zeros of $P'$ **inside** the smaller disk.
In the force-free equilibrium application the second-harmonic
obstruction of [double.md](double.md) handles all such windings.

