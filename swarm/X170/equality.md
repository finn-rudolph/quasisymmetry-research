# Analysis at three times the central bandwidth

**CLAIM, internal proof.** Under the conditions of [triple.md](triple.md), suppose the shear is nonzero with $D=3d$ and all central zeros simple. We show there must then be a pair of **distinct** affine intersection point germs of $U,U^*$ in (1) there satisfying
$$
   \log(Z_i/Z_j)-q\log(W_i/W_j)\equiv 2\pi i(c+e q),
                              \qquad c,e\in\mathbb Z.                \tag{1}
$$
In particular with **algebraic coefficient dependence on direction** as in [monodromy.md, §1](monodromy.md) one must have $D>3d$, without any nodal, tangency, square-free or projection assumptions on the neighbouring curves. The inequality $D\ge3d$ of triple.md needs no algebraicity or nonalignment. Below we also exclude equality for some merely analytic leading profiles.

## 1. Detecting a single crossing

Write
$$
 A=\overline{A(1/\bar Z)},\quad
 U=1+A Z^b H(W),\qquad V=U^*=1+A Z^{-b} K(W),\qquad K=H^* ,
$$
as in [triple.md, (1)](triple.md). Both are simple factors. We can take $b\ge0$ by inverting $Z$ if necessary, replacing the direction by its negative in that coordinate. Work on the small side $q>0$. At every nearby high rational direction the two components have opposite pure selections, and $A=0$ has no affine intersection with either component. Other poles come only from the vertical simple components.

On an interval separated from zero the finite affine intersections of $U,V$ can be labeled analytically, counting distinct positions. The directional projection can have other critical points as well. The **entire** selected pushforward of the time residues, as a function of the line label $Z^n W^{-m}$, is constant. Its singularities at a finite nonzero value come only from local clusters at intersections of differently selected factors, by contour integration as in [monodromy.md, §5](monodromy.md). In particular a singularity from one position must cancel locally with the other positions over the same value.

In a neighbourhood of each position use the *relative* base parameter
$$
       \ell=\log(Z/Z_i)-q\log(W/W_i).
$$
It suffices to compute the principal parts in $\ell$ of the sums over selected roots near each position, using time differential $d\log W$ at fixed $\ell$. For a rational projection the conversion from $\ell$ to the projected ratio is $e^{n\ell}$ and the time differential is $n\,d\log w$ in the unimodular coordinates. These conversions are common to all positions above a projected value. The local sums are meromorphic germs with coefficients analytic in $q$ on a smaller interval and bounded pole order there. For example use Weierstrass preparation at the positions in $\ell,\log(W/W_i)$ for the two analytic factors, and invert one prepared polynomial modulo the other by their nonzero resultant in the base variable. This separates the two sets of poles and the total residue over one set is then a contour integral with at worst that resultant as denominator. Shrink at an ordinary parameter where the local degrees and orders of vanishing of these finitely many resultants are constant. No local curve lies wholly over $\ell=0$ since the irreducible factors are non-binomial.

Thus the [alignment lemma of trace.md, §5](trace.md) applies separately to every negative Laurent coefficient. If any such principal part is nonzero somewhere on an open interval, (1) follows. In fact each such coefficient must cancel in its own class (1). The algebraic impossibility of (1) is immediate by differentiating as in [monodromy.md, §4](monodromy.md): the logarithm of the algebraic $W$ ratio would be algebraic, forcing both ratios constant and then one. Positions of the factors are algebraic if the coefficients of $P$ are, by factorization and elimination in fixed degrees.

Two sufficient local tests for a nonzero principal part are useful.

* An ordinary transverse intersection of the two curves with no third factor gives a nonzero residue of the simple logarithmic two-form on either curve. Its pushforward gives a nonzero simple pole even if the projection ramifies on one branch. See [trace.md, §4](trace.md).
* If only one curve is known smooth and unramified for the projection at the position, its single local time residue has a pole there because it is a unit divided by the other factor restricted to the smooth graph. The full small-cluster sum of both factors is regular by the contour integral, so also the other side gives a pole. This works even at higher contact.

It remains to produce at least one such crossing. The endpoints of the range of $b$ require different arguments.

## 2. The centered case $b=0$

For each small parameter there is a point $W$ on the unit circle where $H(W)$ is real nonzero. Indeed the polynomial has value zero at the origin and is nonconstant. Its image of the closed disk meets the positive real axis at a largest positive point, attained on the boundary by openness. There $H=K$ and $A(Z)=-1/H(W)$ gives an exterior root tending to infinity since $H\to0$. For large $|Z|$, $Z A'/A\to d$ uniformly as the top coefficient has nonzero limit. Both factors are smooth here. If both were tangent to the time direction we would have
$$
                    W H'/H = W K'/K = -q Z A'/A .
$$
The first two quantities are negative conjugates on the circle, so their common value would have to be purely imaginary. This contradicts $q\ne0$ and $\Re(Z A'/A)>0$. Hence the second crossing test applies. This argument works at all sufficiently small parameters, and therefore also on an interval of ordinary parameters as in §1.

Here is a sufficient condition with analytic coefficients even if (1) has not been checked. Write $H=q^\nu H_0+o(q^\nu)$ for its nonzero leading polynomial and let $a$ be the largest positive real value attained by $H_0$ on the closed disk. Suppose **every** preimage on the circle of $a$ is simple as a root of $H_0-H_0^*$. Then equality is impossible. In fact some such point persists as a unit-circle solution of $H=K$ by the simple crossing of the imaginary part. Choose one and an exterior root $Z$ above it. Any possible partner in (1) has the same leading $Z$ monomial and has a $W$ ratio with order zero as in [triple.md, §4](triple.md). Its limiting $W$ must satisfy $H_0=H_0^*=a$. There can be no such point off the unit circle, for one of the reciprocal points would be an interior preimage of $a$. All these limiting positions have only simple continuations as roots of $H=K$, which are therefore on the circle by reality. The two $H$ values are real positive and asymptotic to $q^\nu a$, and corresponding exterior $Z$ roots on the same leading branch must have equal absolute values by (1). The modulus along that branch is strictly monotone in the real $H$ value by $\Re(Z A'/A)>0$, since $d\log Z/d\log H=-1/(Z A'/A)$. There are $d$ separate branches with distinct leading coefficients, seen by rescaling $Z$ by $q^{\nu/d}$. Thus $Z_i=Z_j$ and then (1) forces $W_i=W_j$, impossible.

## 3. A first scale for $0<b\le d$

Set $u=d+b,\ v=d-b$ and $a_d=\lim_{q\to0} A_d(q)\ne0$. Write $\nu_j>0$ for the order of the nonzero coefficient of $W^j$ in $H$, using Puiseux powers. Choose $\lambda>0,\sigma>0$ by
$$
 u\lambda=\min_j(\nu_j+j\sigma),\qquad
 v\lambda=\min_j(\nu_j-j\sigma).
$$
Indeed the first minimum increases strictly and the second decreases strictly, from the same positive value at zero, and $u>v\ge0$. For $v=0$ take the first zero of the second minimum. Set $Z=q^{-\lambda}\xi,\ W=q^\sigma y$. The factors tend on compact subsets of the complex torus to
$$
       U_0=1+\xi^u B(y),\qquad V_0=1+\xi^v C(1/y),                 \tag{2}
$$
where $B,C$ are positive-power polynomials (no constant term), with coefficients from the respective minimizing terms times $a_d$. If the degree ranges of $B,C$ are $[s,l],[t,k]$, then
$$
                              1\le s\le l\le t\le k.
$$
Indeed any minimizer on the increasing side is at most every minimizer on the decreasing side by subtracting the two inequalities defining them.

## 4. A simple intersection if $v>0$

Write $g=\gcd(u,v)$ and $a=u/g,\ c=v/g$, so $a\ge2$. Intersections require
$$
                  R(y)=\frac{B(y)^c}{C(1/y)^a}=(-1)^{c-a}.
$$
At nonzero finite $y$ where both polynomials are nonzero this condition is also sufficient. It is the consistency condition for a nonzero $\xi^g$ with its coprime powers determined by (2), and a simple solution gives an ordinary transverse intersection by logarithmic differentiation.

As a rational map, $R$ has degree $N\ge cs+ak\ge 1+2k$ by its order at zero. Its value at infinity is infinity. The logarithmic derivative $yR'/R$ has a numerator, after removing the monomials and before any further cancellation, of degree at most
$$
                      T=(l-s)+(k-t)\le k-1 .
$$
It is not identically zero. Among the $N$ preimages counting multiplicity of the indicated nonzero constant, at most $2T$ can be lost to multiplicities or simultaneous zeros of $B,C(1/y)$. Indeed a preimage of multiplicity $j\ge2$ uses at least $j-1$ numerator zeros, and at a simultaneous zero giving even a simple preimage the uncleared common denominator in the logarithmic derivative supplies an extra numerator zero. Neither zero nor infinity occurs. This proves existence of an ordinary transverse intersection in the limit. By the implicit function theorem it persists for small positive $q$, proving the first crossing test of §1.

For merely analytic coefficients, it suffices if one of these simple limiting solutions $y$ has no different preimage $y'$ sharing **both** values $B(y),C(1/y)$. In fact a partner in (1) has the same leading $\xi$ and finite nonzero limiting $y'$ by the bounded-ratio argument, and must satisfy (2) there. Agreement of both coordinates is excluded by the simple implicit solution. For instance the additional condition holds when one of the two polynomials is linear.

## 5. The endpoint $v=0$

Now $u=2d$ and $V_0$ is independent of $\xi$. The function $1+C(1/y)$ has at least $t$ distinct finite nonzero zeros. Indeed $1+C(x)$ has degree $k$ and its derivative has at least $t-1$ zeros at the origin, leaving at most $k-t$ for the multiplicity excess. At least one such zero $y_0$ has $B(y_0)\ne0$ since $B$ has at most $l-s<t$ nonzero roots. Use a small disk about $y_0$ with no other zeros of $V_0$. The equation $U=0$ gives $2d$ analytic branches $\xi_j(q,y)$ in this disk, continuing the distinct nonzero roots of $1+\xi^{2d}B(y)=0$ at zero.

Restrict the scaled $V$ to each such graph. These functions $F_j(q,y)$ converge to $V_0(y)$ and at least two differ by $q^\delta$ times a unit on a smaller disk. To see this, expand
$$
      A(Z) Z^{-d}= A_d(q)+\sum_{i=1}^{2d} A_{d-i}(q)q^{\lambda i}\xi^{-i}.
$$
The first nonconstant-in-$\xi$ order $\delta$ is at most $\lambda d$, since $A_0(0)>0$ here denotes the central constant Fourier coefficient. Its coefficient is a nonzero polynomial in $\xi^{-1}$ of degree at most $d$, with no constant term. It cannot be constant on all $2d$ distinct values at $y_0$. The scaled $K$ has a nonzero limit there by $V_0(y_0)=0$, so this proves the assertion for two restrictions $F_1,F_2$ after relabeling.

Let $r$ now denote the multiplicity of $y_0$ in $V_0$. Write $F_1-F_2=q^\delta L$ with $L$ a unit, and consider $F_1/L$. On the disk this converges holomorphically to a function with zero of order $r$ at $y_0$. On a sufficiently small fixed circle the derivative therefore counts exactly $r-1$ zeros inside for small $q$ by Rouché. But the values $0,q^\delta$ each have $r$ preimages counting multiplicity in the disk. If neither value had a simple preimage they would use at least $2\lceil r/2\rceil$ derivative zeros, a contradiction. A simple preimage is a transverse intersection on one of the two graphs, proving the first crossing test here as well.

For an additional analytic sufficient condition, if $1+C(1/y)$ has a **simple** zero $y_0$ with $B(y_0)\ne0$ and no other zero sharing $B(y_0)$, the argument at the end of §4 applies without algebraicity.

This completes the claimed exclusions. The argument leaves possible analytic moving alignments when the profile conditions fail. Nor does the factor count by itself limit larger bandwidth once several nonvertical components can enter.
