# Exact forced test on the two conics

**Lemma C (CLAIM, exact internal checks).** Of the two possibilities
in [Lemma L](places.md), $n/\omega=4/3$ is impossible through level
five. The other, $n/\omega=2$, is impossible through level six,
even retaining both phases of both quartic harmonics. Only $C_{52}$
is used at that last level. For the sharpness of the order see
[the level-five point](sharpness.md).

## 1. The actual reconstruction

Use $A>1$ for the shape parameter called $a$ in (1) of L,
$\lambda=n/\omega$, $W=\omega$, $w=Dk$, $K=k^2$, and
$$
 I_2=W(v+(\lambda-1)A),\quad
 \tau=W(v-1/K),\quad \sigma=w/(Wk),\quad
 w^2=W^2(2A-K-1/K),\quad Dw=W^2(-k+k^{-3}).
$$
Thus $v$ in this calculation is a real parameter. Set
$$
 \xi=K-A,\qquad \eta=-kw/W,\qquad Z=\xi+i\eta .
$$
Then $DZ=2iWZ$ and $|Z|^2=A^2-1>0$. The general surviving
cubic pair in the notation of T is
$$ a_m+i b_m=(a_C+i b_C)Z^{m\lambda/2}, $$
with $(\lambda,m)=(4/3,3)$ or $(2,1)$. In the second case use
also $(a_j^*+ib_j^*)Z^j$, $j=2,4$, for the two quartic pairs.
The new constants are freely real.

[conic.py](conic.py) uses [X87's Cartesian recurrence](../X87/boozer.py)
on this differential ring, with $j_2=j_4=0$. It adds the homogeneous
terms **to the source before reconstruction**. For disk variables
$x,y$ the term for a pair $a,b$ at degree $d$ and index $j$ is
$$
 (x^2+y^2)^{(d-j)/2}\big(a\Re (x+iy)^j+b\Im (x+iy)^j\big).
$$
The code checks transport for each and recomputes the product
$S\beta$ through degree four. Thus both the degree-four binormal
solve and degree-five shape see the cubic change, including its
product with $S_1$. No strength coefficient is set to zero and
$c_{03}$ is retained throughout. A distinct meridian method for
these conics is in [X152 §4.1](../X152/axis.md#4-the-forced-harmonic-filters).
We use no results of that calculation.

After reduction by $w^2$ the notation $Y[j,l]$ means the coefficient
of $k^j w^l$, $l=0,1$. They must vanish separately. Indeed the
quartic $k^4-2Ak^2+1$ has four simple roots, so $w$ is not rational
in $k$, and $k$ moves on the arc.

## 2. Pivots

Use the following equations in the listed order. Every pivot is a
nonzero rational times a Laurent monomial in $A,W$. The check uses
[X151's coefficient routine](../X151/ellipse_direct.py) and verifies
each inverse by multiplication. The first eight choices are common.

| Row | Solve for | Row | Solve for |
|---|---|---|---|
| $Q_2[1,1]$ | $b_{11}$ | $Q_3[2,0]$ | $c_{12}$ |
| $C_{32}[1,1]$ | $c_{21}$ | $Q_2[0,0]$ | $\mathrm{pp}$ |
| $Q_2[2,0]$ | $b_{02}$ | $C_{32}[0,0]$ | $I_4$ |
| $C_{32}[2,0]$ | $b_{20}$ | $Q_3[0,0]$ | $c_{30}$ |

Read the first pair of columns top to bottom, then the second pair.
Now take the corresponding column below.

| $\lambda=4/3$ | $\lambda=2$ |
|---|---|
| $C_{43}[4,0],a_C$ | $C_{43}[0,0],a_C$ |
| $C_{42}[4,0],b_C$ | $C_{42}[1,1],e_{13}$ |
| $C_{43}[0,0],e_{13}$ | $C_{43}[2,0],e_{31}$ |
| $C_{42}[1,1],e_{31}$ | $C_{43}[1,1],e_{04}$ |
| $C_{43}[1,1],e_{04}$ | $C_{42}[2,0],b_C$ |
| $C_{42}[0,0],\mathrm{pp}_2$ | $Q_4[2,0],e_{22}$ |
| $C_{42}[2,0],e_{22}$ | $C_{42}[0,0],e_{40}$ |
| $Q_4[2,0],e_{40}$ | $Q_4[0,0],\mathrm{pp}_2$ |

The resulting $a_C$ is zero in both cases. At $4/3$ we get
$b_C=4W^3/243$. At $2$ take $C_{52}[8,0],[7,1]$ for
$b_4^*,a_4^*$ with pivots $-32,32/W$. Both vanish.
There is no condition on the other quartic pair in this test.

In the two respective cases $Q_2[-2,0]$ is
$$
 \frac{16}{243}W^2(HW^2-27/4),\quad H=9Av^2+A-18v,
 \qquad\text{or}\qquad
 \frac83W^2(HW^2-1),\quad H=Av^2+5A+6v.
$$
Thus $H$ cannot vanish, and we substitute the indicated $W^2$.
After removing only powers of $W,A,H$ and nonzero rational factors,
use the primitive polynomials $F,G,J$ given in the
[transcript](conic_cert.txt). The selected rows are

| Polynomial | $\lambda=4/3$ | $\lambda=2$ |
|---|---|---|
| $F$ | $Q_3[-2,0]$ | $Q_3[-2,0]$ |
| $G$ | $Q_4[-2,0]$ | $Q_4[-2,0]$ |
| $J$ | $Q_4[0,0]$ | $C_{52}[4,0]$ |

## 3. Contradictions

At $4/3$, take the two resultants of $F$ with $G,J$ in $v$.
They have degrees 38 and 41 in $A$ with monic gcd
$$ A^7(A-1)^2(A+1)^2 . $$
This excludes $A>1$. In [the check](conic_cert.py) the fixed
$12\times12$ Sylvester determinants are verified against the
polynomials at 42 and 47 integer points. The respective bounds on
degree in $A$ are 41 and 46. A Bézout identity is checked by
multiplication. Common finite roots force both determinants to
vanish even if a specialized leading coefficient drops.

At $2$ the last polynomial simplifies to
$$ J=A(v^2-3)+22v . $$
Thus $v\ne0$, $v^2\ne3$ and $A=22v/(3-v^2)$. In $F,G$ substitute
this value and remove the denominators, one factor $v$ and rational
units. With $z=v^2$ the resulting polynomials are
$$
 \begin{aligned}
 &-199z^4+31770z^3+127944z^2-303938z+4743,\\
 &1095z^7-1460246z^6+74285123z^5+1626831090z^4\\
 &\qquad{}+5125328525z^3-16016146874z^2+355141449z-1822338 .
 \end{aligned}
$$
They are relatively prime, checked by a Bézout identity in $v$.
This proves Lemma C.

To reproduce from the repository root run
`PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X158 swarm/X158/conic_cert.py`.

## 4. Second engine, internal check

[curl_check.py](curl_check.py) constructs the forced problem separately
in [Q5's disk curl](../../rounds/R22/strategy/review/rows.py) with
$\eta$ in place of $w$. It uses $Dk=-W\eta/k$,
$D\eta=2W(K-A)$, $\eta^2=2AK-K^2-1$. The oscillator is expanded
as a binomial before solving for the density, the radial covector and
the shape. After substitution of $w=-W\eta/k$, every raw row and
all 12 or 15 shape components agree with the first computation before
any profile pivot. The [transcript](curl_check.txt) includes all four
level-six rows at $\lambda=2$. Run
`PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X158 swarm/X158/curl_check.py`.
