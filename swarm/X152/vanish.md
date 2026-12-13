# Logarithmic zeros exclude every tested defect jet

**Theorem H, X152. CLAIM with exact internal checks.** Maintain the
smooth real disk, gauges, constant nonzero rational transform and
phase conventions of [Theorem A](axis.md). Suppose the equations
hold through $L\ge4$. If at any real axial point the curvature Taylor
series $k$ is algebraic over $\mathbb C(u)$, $u=e^{il/g}$, and a
nonzero defect jet occurs in degree $j\le L-2$, then **$k$ has a
pole at every place over both zero and infinity of $u$**. The
possible pole orders at $L\ge5$ are restricted by
[Theorem B](fourier.md) and [Theorem C](spin.md). There is no
assumption on the torsion.

In particular any rational function $k^2$ of $u$ with numerator
degree at most denominator degree rules out all tested defect jets.
More generally the local exclusion at a zero below applies to
arbitrary Puiseux data with the same real oscillator condition.

## 1. The shifted tilt

By [Theorem D](algebraic.md) a defect requires nonconstant curvature
data. Tilt and torsion are then algebraic over $\mathbb C(u)$ too.
If $k$ is finite nonzero at any place over infinity, Theorem D already
gives the contradiction. Take a place over infinity at which
$k\to0$. We use growth in $h=1/k^2$. Arclength differentiation
$D=(i/g)u\partial_u$ preserves growth, $P=Dk/k$ is bounded, and
the logarithmic derivative of any divergent Puiseux function has
a nonzero limit. The pairs $(a,b),(c,d)$ of the first two homogeneous
solutions have growth exponents $\rho,2\rho$ for some $\rho>0$
if present. Reality gives both growing components in each nonzero
pair. Write
$$
 n=w/g,\quad x=-n\sigma=Jnh+s,\quad J^2=-1,\quad
 T=\tau-I_2=-J(s+P)+\frac{Ds-s^2-n^2}{2nh}.
$$
This expression for $T$ is Riccati. It uses the signed shift of
[X151](../X151/zero_places.md) with bounded logarithmic speed.
Initially $J$ is arbitrary.

Let $s$ have growth exponent $r\ge1$. For $Q_2,C_{32},Q_3$
respectively, excluding the second pair and giving the first pair
weight $5r-2$, the bounds are $6r-2,8r-3,10r-3$. These are direct
monomial bounds, weighting all derivatives of $s$ by $r$. The first
pair has degree at most $1,1,2$ in the three rows and its only
quadratic term in $Q_3$ is $ha^2/2$. The second contributes exactly
$-d/2$ to $C_{32}$. If the first pair grew faster than the stated
weight, then $C_{32}$ would preclude the second, and the quadratic
term would dominate $Q_3$. At equality the second pair is still
absent since $2(5r-2)>8r-3$.

For $r>1$ the top of $Q_2$ reads
$$
                      s^6/(6n^2h^2)+2sa/3 .
$$
Hence a matching first pair is required, and the top of $Q_3$ is
$h(a+s^5/(2n^2 h^2))^2/2$, incompatible with the preceding row.

At $r=1$ put $S=\lim s/(Jnh)$ and $A=\lim a/(Jn^3h^3)$.
Without a matching first pair, $Q_2$ already requires
$S^3(S+2)^3=0$. With a match the two equations, up to nonzero
factors, are
$$
 S^3(S+2)^3+4(S+1)A=0,\qquad
       (S^3(S+2)^2+2A)(S^2(S+2)^3+2A)=0 .
$$
The first choice of factor makes the first equation
$-S^4(S+2)^2=0$, the second gives $-S^2(S+2)^4=0$.
Neither permits $A\ne0$. We may therefore choose the sign of $J$
so $s=o(h)$, since $S=-2$ just exchanges the signs.

## 2. Eliminating the first pair

For $0<r<1$ the sole top of the particular $Q_2$ is
$-4Jnh s^3/3$ while the first pair contributes
$2(pa+nb)/3$, $p=x+P\sim Jnh$. Thus $a\sim2s^3$ and
$\rho=3r$. The same monomial bound at $r=0$ shows that if $s$ is
bounded no growing first pair is possible at all.

To see the next obstruction for $0<r<1$, put $f=-3Q_2^{\rm part}/2$,
where the superscript means that both oscillators are set to zero.
The two linear equations from $Q_2,DQ_2$ give
$$
 \Delta=p^2+n^2+Dp,\quad \Delta a=pf+Df,\quad
        n\Delta b=\Delta f-p(pf+Df).
$$
In particular $\Delta\sim-n^2h^2$. Substitute into
$\Delta(C_{32}+d/2)$. All monomials in this polynomial have
$h$ power at most two and that power plus total degree in the $s$ jets
at most six. The part attaining both bounds is exactly
$$
                       15 Jn^2 h^2 s^3 Ds .
$$
Hence this is the sole top for $0<r<1$, at growth $2+4r$ with
nonzero coefficient. The term $\Delta d/2$ is absent or has growth
$2+6r$. Thus $C_{32}$ is impossible and $s$ is bounded. All bounds
and face identities here and above are checked by [vanish.py](vanish.py)
using the full oscillator rows. This proves in particular $a=b=0$
and $T=O(1)$.

## 3. A regular normal frame to all tested orders

Write $z=k^2$. Use the following complex frame in the normal plane,
where $N,L$ are the original Frenet normal and binormal. Here $L$
as a vector is distinct from the level.
$$
      U=(N-JL)/k,\qquad V=kL.
$$
The change has determinant one. The bilinear Gram matrix and
connection are regular at this place, since
$$
 U^2=0,\qquad U\cdot V=-J,\qquad V^2=z,\qquad
 DU=(J\tau-P)U-\mathbf t,\quad
 DV=(P-J\tau)V-z\tau U,\quad
 D\mathbf t=zU+JV .
$$
Here and below regular means bounded in the local Puiseux ring.
There is no need to continue the frame itself as a meromorphic
function. The displayed coefficients suffice for computing every
dot product and determinant. The linear disk displacement in disk
coordinates $X,Y$ is $XU+(Y-sX/n)V$, with regular coefficients.

Use the recurrence of [Section 1 of Theorem A](axis.md#1-necessary-rows-directly-from-the-embedding).
If earlier shape coefficients and defect inputs are regular, the
degree-$m$ radial equation fixes a regular tangent component with
pivot $m$. The longitudinal equation fixes a regular $U$ component
with pivot $-2$ because $D\mathbf t\cdot U=1$ and
$D\mathbf t\cdot V=0$. The determinant fixes the $Y$ derivative
of the $V$ component with pivot one. Thus the only undetermined
part is $f_m X^m V$, and setting $f_m=0$ first gives regular old
terms in $T_m$. Restoring this part, the exact formula from Theorem A
gives the extra terms
$$
  \frac{mz}{m+1}\big((Df_m+2n\sigma f_m)X^{m-1}
                 -(m-1)n f_m X^{m-2}Y\big).
$$
If the input at degree $m-1$ is regular, the first coefficient
forces $f_m$ regular. Indeed $zDf_m$ is smaller than a hypothetical
pole of $f_m$ while $2n z\sigma\to-2Jn\ne0$. This argument avoids
division by the small pivot proportional to $z$ in the second
coefficient.

At the first defect degree $j\ge2$, all the old coefficients are
therefore regular through the tentative shape at $m=j+1$.
The coefficient of $Y^j$ in $T_m$ is independent of $f_m$. It
receives the direct contribution of
$R_\theta\beta_j^{\rm osc}/(j+2)$. For the largest active index
the growing exponential has nonzero coefficient there since the
$Y^j$ coefficient of $(X\pm iY)^a(X^2+Y^2)^{(j-a)/2}$ is
$(\pm i)^a$. All smaller indices have smaller growth. This is a
contradiction at the first tested row, proving the exclusion above
$u=\infty$. Conjugation on the real Taylor field sends $u$ to $1/u$
and preserves $k$. It exchanges the two sets of places, proving the
claim above zero as well.

## Reproduction

    SW_THREADS=1 swarm/sw run X152 swarm/X152/vanish.py

[Transcript](vanish.txt). The conclusion concerns defect jets. It
does not exclude smooth flat defects or force the remaining pole
orders to occur.
