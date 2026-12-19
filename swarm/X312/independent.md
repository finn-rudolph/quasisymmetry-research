# The two-coordinate obstruction behind 27 and 28

Supporting detail for the [cost map](math_cost_map.md). This is one of the largest differences between build records and mathematical difficulty. The [X165 review](../X165/REVIEW_1.md#verdicts) accepts the extension of [X161](../X161/REVIEW.md) to both dimensions and both early waves. [X250 §4](../X250/REVIEW.md#4-the-endpoint-in-28) simplifies just one end of the argument.

## Input and purpose

The first pair is $(1,1)$, the second $(2,2)$. At least one is active. For $n\ne0$, $g_{\rm ax}n=p_*/h$ in lowest terms, $h=1$ or 2. On $\xi=e^{i|n|l}$ a real wave is a sum of the two opposite Laurent terms of its angular index. Complex constants are allowed in the residue calculations. Reality is used at the original center and on the profiles, and keeps **both** terms of every active wave. Fix $x=-n\sigma$, $P=D\log k$, $p=P+x$, $Y=\tau-I_2+n/k^2$, $G=p^2+Y^2$. The [four rows](../X161/rows.md) after Riccati have 48,269,881,2392 reduced terms, with highest arclength jets of orders 2,3,3,5 in $p,Y$. They are differential combinations $Q,C,M,N$ of $Q_2,C_{32},Q_3,C_{43}$. In particular $C=C_{32}-k^2(D^2+xD-5(x^2+n^2))Q/(8n)$. Full re-solving of the shape with each wave present matters.

[27](../../lean-pressure/statements/IndependentClockDimension.md) assumes the first **three**, independence of $k,\xi$ and reality of the Taylor data. It gives a finite field over $k,\xi$ or over **independent** $k,\xi,x$. [28](../../lean-pressure/statements/IndependentClockExclusion.md) adds the fourth and rules out both fields. The consumer 29 needs only that an early wave puts $k$ over the clock, so it can invoke the dependent part of 25. One may use all P5 equations to establish that implication. The $D^4 k$ index from 24 is unnecessary on this path. One-variable differentiation and reality on the formal field are sufficient, no convergence or continuation of coefficients at other places is assumed.

## 27. Paying to select a projection

The norm proof in [X165](../X165/norm.md) truncates the generic-direction argument of 20 at **dimension**, and that changes the cost. For $G=0$ the real Pinney integral suffices. Otherwise the polar system has one extra generator, the clock. In particular its differential field has finite ordinary transcendence degree $r$.
 
* If $G$ is transcendental over $k,\xi$, take a pole over both generic units. The proper section $1/G=0$ has dimension $r-1$. The cut by the quartic and nine Lie derivatives bounds the projective curve degrees, as in 20. The only possible curves are V,A,I. At $r=4$ one needs an entire product of one curve with both units. This saves the isolated directions and nearly all the exceptional-point calculations in 20. On V and A take one good point each with a four- or five-column normal test. On I the new terms number 2,13,196 in the three changed polynomials. Specialize at a zero of the first cosine, possible in the product. One must still show that the extra **linear** column at nearby phases and all $\ell$ is killed by the projection. In the first eight entries at $u=1$ it is in four old columns with factors $j(9/760,311/3040,-2203/7600,75/608)$ in the review's normalization. Only then can one use the three old quadratic obstructions to H1. The perturbation of the clock derivative costs $1/\rho$ on this chart.
* If $G$ is algebraic and $r\ge4$ then $x$ and one conic coordinate must be free. Solve for angular rate $W$ and $L=DW$ rationally. A quadratic term in $x$ forces its coefficient constant on the conic by the weight-eight term. A square of a linear form proportional to the rank-two conic form must be zero, and the remaining $4Yw^3$ excludes this degree. At degree at most one the possible coefficient has no pole in $p+iY$, including zero or infinity. The equations force $d_0=3$, $G=I_2^2-k^2/4$, independent of the clock. The first pair makes $W$ contain clock power one, $L$ contain power two, with $4GL^2/k^2$ alone at power four. For the second alone the uncancelled sine is in $DL$.
* It remains to justify the extra coordinate $x$ when $r=3$. If it is algebraic over the base, separable differentiation and conjugation give $Y=t_0p+b_0$ with $1+t_0^2\ne0$ in [X165's third-coordinate proof](../X165/norm.md#L135). At a $p$ pole, excessive rates give a forbidden pure radial direction. A varying direction must be on A. The extra stationary rate $2/3$ would require $117t_0^2+145=0$, impossible by reality. At A, changing the three correction variables cannot absorb the $n/K$ column by [X152 G](../X152/directions.md). Terms of bounded forcing start at order two, beyond this check. Thus $x$ is free.

This is already a useful saving over keeping the finer dimension and clock-pole classifications of X152 E–G. A proof using the fourth equation from 28 can also use [the smaller weighted cut](sections.md). Another option is to keep the older P5 classification if needed elsewhere.


## 28. The cost of the same pole in two dimensions

Take $H=1/k$, over a generic clock and, if available, generic tilt. The extra derivative acting on coefficients is harmless at some poles and potentially worse than every clock order at others. This is the reason for the next splits.

**1. Diverging $P$.** With the extra coordinate $x$ use [X165 high spin](../X165/high_spin.md) first. Growth $k^{2+m}$ of $Y$, $m>0$, with $p=O(k^m)$ and derivative loss at most $m$ is excluded by a quartic and a rank check (minor $-43200$ at one point, gcd 104 on the other chart). Then $-D/P$ is $H\partial_H$ plus coefficient derivations of strictly positive order. Lift a copy of the constants by recursion with pivots $j/e$ at all positive orders in an $e$-fold ramification. The original wave still has bounded derivatives and transcendental initial cosine. The same method applies on the surface, there with only the clock derivative.

[X161 slopes](../X161/slopes.md), [growing](../X161/growing.md) and [X165 second §1](../X165/second.md#1-growing-logarithmic-speed) repeat part of the ordinary pole work of 21 and 25. Signed steep growth uses a quintic with positive coefficients over $4a^2-a-2$ at $a>1$. With $y=\lim P/k$ the final checks are as follows.

| $y^2$ | What remains to check |
|---|---|
| $-1/4$ bounded tilt and spin | Integer indicial roots $1$ triple, $2,3,4$. At second order $2x_*^2+n^2=0$ excludes generic tilt. For a surface, reality, two further pivots and $N_5-8(M_6+x_*M_5)/5$ cancel the free coefficients. Opposite frequencies force two constraints giving $E=b_{02}-b_{20}=89/36$, final residual $398483/27$. With only the second pair the two sine ratios cannot cancel simultaneously. |
| $-1/9,5/583$ linear tilt with bounded spin | Two factored sextics exclude fractional inputs. First forcing needs both orders 1 and 2, using frequency separation at the latter. Residuals $1056/25,242186048/87875$. With just the second pair the order-two moving part $4b_{22}(0)$ cannot be scalar. |
| $-3711/57904$ linear tilt and spin | For the first pair, the transcendental cosine already appears in $M$. For the second, the additional indicial factor $s(s+2)(s+3)(143492s^3-2805516s^2+16999595s-32205205)$ has no positive rational root. Use the same order-two moving part. |

**2. Bounded $P$.** Now $D$ preserves $H$ order. Growing $x$ would give $Y\sim-k^2x^2/(2n)$, against the leading term of $Q$. For $1<\operatorname{growth}Y\le2$ the published proof uses either a one-dimensional endpoint argument or a unit ideal on a residue system, needed when $x$ is free. See the common replacement below. Once $Y=O(k)$, take $t=\xi$ or $\xi^{-1}$ and $D t=jn t$ with $j^2=-1$. Put $X=x/(jn),U=p/(jn),T=HY,\partial=D/(jn)$. In the residue at $H=0$, $c=t^{-2}(X-1)/(X+1)$ is a constant after orienting so $X$ tends to 1. In dimension three $c$ may be a new independent constant. At a second place $t=0$ the limit of $(X,U,T)$ is $(1,1-R,T_*)$. Neither a uniform bound on the second orders nor a common clock specialization is automatic. Boundedness follows from the highest $U^2$ coefficients $9/4$ in $C/T$, $3(T^2+1)(16T^2+1)$ in $M$ and the high-spin fixed-point test.

At $g=T_*^2=0$ the remaining $N$ constraint is $-4(R-1)^2(2R-1)/15$. At $g\ne0$, $C/T$ gives $(R-1)(9R+2g-4)/4$ after two profile solves. On the second line $N$ gives $-2(R-1)^2(3R-2)(16R-7)/5$. This yields full speed $R=1$ and three lower points $(R,g)=(1/2,0),(2/3,-1),(7/16,1/32)$. Keeping only P4 loses those two $N$ cuts. The [X165 review pilot](../X165/review/p4.md) on the extra line is partial and graded CLAIM. No independent P4 existence or nonexistence result follows.

**3. The second expansion.** [X165 projection §§3–4](../X165/projection.md#3-removing-the-extra-derivative) is the central saving. A formal Taylor translation of the extra coefficients straightens all their derivatives of positive $H$ order. Its degree-$a$ pivot at clock power $q$ is $q+aR+\partial_{\log t}$. One resonant integration may increase log degree. Bounds are separately finite per $H$ degree, sufficient to retain the lowest term and the chain rule. Taking $H=tZ$ at all four speeds gives
$$
 \partial=t\partial_t+\partial_{\log t}+(X-U-1)Z\partial_Z,\qquad
 S=s+(R-1)a\quad\text{at }Z^a t^s.
$$
This avoids constructing a different diagonal curve at each speed. In dimension two no extra derivative or logarithms are needed.

The four scaled equations use $H^{2,3,2,4}$ and divisions by $(jn)^{2,2,2,3}$. The first wave starts with $H$ exponents $(2,2,1,1)$, the second $(\infty,3,2,2)$, first squares at four or later and cubic transport in $N$ at four. The lowest growing terms in $M,N$ contain the factor $X-1$ on **free jets**. At a new $Z$ degree, solve the tilt pivot $S-2$, then the two-column speed and spin equations by highest log coefficient first.

* At the two lower nonzero spin points the minor gcd is $S-3$. At zero spin the two diagonal entries are $2(S-3)/3$ and either $-(2S-1)^2/16$ or $-S(S-1)/4$. At full speed nonzero spin a resultant contains $S(S-4)^2(S-3)^5(S-2)(S-1)(2S-3)^2(5S-3)(4S^2-8S+7)$. The zero rate requires a gcd. For full speed zero spin a possible constant-in-$t$ mode squared leaves $-8$ times its square.
* These comparisons exclude negative orders by induction on $Z$. The first positive order is at least $3/5$, except for a half-speed $1/2$ input of $Z$ degree **zero**. Its square cannot affect a positive $Z$ degree at order one. Omitting this order check would invalidate the source separation. Riccati gives $[t]X=2ZT_*/(n(2-R))$. The unforced terms at that order have degree one in $Z$, first forcing degree two and second degree three.

**4. End tests.** At $Z^2t$, the augmented first-wave determinants are $6,308/9,3848229/8388608$ at the lower speeds, then 2 at full speed zero spin and $3g(g+1)(2g-1)$ otherwise. For the second wave at $Z^3t$ the source is $(0,-1/2,-12T_*)$, including the Riccati correction. The two lower nonzero spin determinants are $-58T_*,-3749745T_*/131072$.

* Earlier first-wave end tests separated moving tilt, whose constants on the two full-speed branches require $d_0=54/5,78/7$ simultaneously or $-69/14,-59/12$ simultaneously. Fixed tilt needs the **opposite** polarization. Earlier second-wave tests left $g=1/2,-2/3$ and compared different minors in dimension three and a Riccati relation on the surface.
* [X250 §4](../X250/REVIEW.md#4-the-endpoint-in-28) uses both remaining columns. For the second pair, $-4T_*(2g-1)(3g+2)$ and $32T_*(4g^2+g-1)/15$ are coprime off zero spin. For the first, the $Zt$ minors rule out $g=1/2$ and force $g=-1,d_0=26/3,b_{11}=c_{21}=0$. At order two only $1+1$ can contribute and degree-zero input at one is absent. A rank defect requires adjoining the derivative of the kernel column to handle logs. The determinant $-448T_*/45$ excludes the opposite amplitude for both signs. This applies in both dimensions given the straightening and weight bounds. With only the growing polarization that step is unavailable. [A different test](onephase.md) uses the same four rows at two higher clock degrees and also covers that case.
* **Second wave alone, zero spin** remains in [X165 second §§2,4](../X165/second.md). At half speed use weight $3s-a$ to exclude negative weights and delay tilt to weight two. The response $[Z^3t]T=-2B$ squared at $Z^6t^2$ gives $30B^2$. At full speed $T_1=V(Z)+\log(t)(d_0 Z/n-2BZ^3)$. The highest log square in $M$ at $Z^6t^2$ gives $-20B^2$. A log-free proof at this step alone would not prove the dimension-three result.

The accepted X165 projection bypasses X152 T,U and X159–160's dimension-three clock-pole analysis after the coordinate choice. The opposite amplitude bypasses the free-leading-coefficient finish of X161. These improvements do not touch the dependent clock curve or exclude high waves when neither early wave is present.


## Small tests of possible replacements

### A rank test before considering a pole

**X312, CLAIM, exact internally checked.** Here is a common proof for the difficult growth $1<\operatorname{growth}Y\le2$ of step 2. This removes the use of a unit ideal in dimension three and the restriction to one-dimensional coefficient fields in the other proof of that growth bound. It changes no upstream weights.

Start with [the high system of X161](../X161/slow.md#bounding-the-two-components) over any characteristic-zero differential field containing $\mathbb C$ as constants. Here $h,z$ are residues of $\partial Y/Y,-Y/(nk^2)$, and prime denotes the residue derivation, with no assumption that this is Euler.
$$
\begin{aligned}
 X'&=X^2-1+2z,& z'&=(h-2U+2X)z,\\
 h'&=UX/2+2Uh+Xh/2-2h^2+3z/2+1/4,\\
 U'&=4U^2-5UX/2-6Uh-21X^2/8-13Xh/4+8h^2+1/4,\\
 f&=13Xh+5X^2+10z-1=0.
\end{aligned}
$$
In particular $5X'=-13Xh-4$. At $X'=0$, $X\ne0$, $h,z$ are constant. For $z=0$, $X^2=1$ and $h'=0$ gives $U=-21X/26$ but $U'=3407/1352$. Otherwise $U=X+h/2$ and $h'=U'=0$ require $169X^4-104X^2+64=2106X^2+1344=0$, impossible.

For $X'\ne0$ the key step is **one** evaluation. Use $f$ to remove $z$, and write $f'=a(X,h)U+b(X,h)$. At $X=h=U=0,z=1/10$ one gets
$$
 f=f'=0,\qquad a=-2,\qquad f''=-181/50.
$$
Thus $X,h$ are algebraically dependent. If $a$ vanishes there is already a nonzero polynomial relation. Otherwise substitute $U=-b/a$ in $f''$ after differentiation. The displayed value proves that the rational result is not identically zero. This argument decides **dependence**, with no inference about special solutions from the sample point. Now $h,z$ are algebraic over $\mathbb C(X)$. Differentiation gives $h'=X' dh/dX$ and similarly for $z$. One of $h',z'$ solves for $U$, since $X+4h=z=0$ would force $7X^2=4$.

Compare at $X=\infty$ in this finite extension.

* If $h\sim b_* X^a$ with $a>1$, $X'/X\sim-13h/5$ and $z\sim-13Xh/10$. The $h'$ equation forces $U/h\to1-13a/10$ and the $z'$ equation forces $U/h\to9/5+13a/10$. Impossible.
* If $h=O(X)$ then $X'=O(X^2)$, so $U=O(X)$ as otherwise $U'=O(UX)$ conflicts with $4U^2$. Both ratios $r=h/X,\ u=U/X$ have finite residues and $(1/X)\partial$ kills these residues by Puiseux differentiation. Write $v=-(5+13r)/10$, $\alpha=-13r/5$ for the residues of $z/X^2,X'/X^2$. The two derivative equations read
$$
 \alpha r=u/2+2ur+r/2-2r^2+3v/2,\qquad
 \alpha u=4u^2-5u/2-6ur-21/8-13r/4+8r^2.
$$
If $v=0$ they give $u=r=-5/13$ and a residual $1161/1352$. If $v\ne0$, $z'$ gives $u=1+r/2-\alpha$. The two remaining polynomials $136r^2+42r-5$ and $1436r^2+416r-45$ are coprime. This ends the proof.

**Alternative certificate.** At $X'\ne0$ one may avoid the extra place altogether. For $i=2,3$ form $F_i=\sum_j [U^j]f^{(i)}(-b)^j a^{i-j}$ after substituting for $z$. These are necessary even at $a=0$ because $-b=aU$. Their degrees in $h$ are 5,7. At $X=1$ modulo 7 both degrees are preserved and their gcd is one. Hence their $12\times12$ Sylvester determinant is a nonzero polynomial over $\mathbb Q$ in $X$, impossible with nonconstant $X$. [residue.py](residue.py), [output](residue.txt) check both proofs, including the Bézout identity for the last assertion. The single characteristic gives a nonzero minor over the rationals, with no lifting of a unit ideal. The first proof illustrates a useful alternative elsewhere. Where only algebraicity is needed, a single nonzero value after eliminating a linear pivot sometimes suffices. A further argument is always needed on the resulting algebraic locus.

### Extra rows before taking the endpoint

**X312, negative control, exact internally checked.** [six.py](six.py), [output](six.txt) add the remaining P5 combinations $A,B$ of $C_{42},Q_4$ (5817,16964 terms) at their natural $H^6$ scaling. After the same first two profile solves the leading values vanish on the entire four-speed list. In absolute spin coordinates, on the full-speed line, the augmented $QCA,QCB$ minors at $Z^2t$ for the first wave and $Z^3t$ for the second alone vanish identically. At $g=-1,1/2$ the two homogeneous $QC$ columns are independent and both new rows are consistent for a nonzero first source. Thus simply adjoining these two leading equations does not replace the opposite-amplitude argument. [Lowering both weights](onephase.md) from six to four still gives the very same two roots. The two augmented minors are explicit multiples of the old one after adjusting the second row on free jets. At the last full-speed case a different four-row argument works even with only the growing first amplitude. One $4\times4$ matrix at $Z^4t^2$ forces a nonzero tilt coefficient and at $Z^5t^2$ forces it to vanish. It handles logarithms. This improves the scope of the final test and makes searching the same orders of the extra rows less attractive.

Reproduce from the repository root with

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/residue.py
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/six.py
~~~

