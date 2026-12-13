# Sharpness on a clock curve

**Yes to the first part of [X164 question 2](../X164/REVIEW.md#open-questions-and-next-steps).** A real P4 germ with nonzero degree-one transport exists even with **all pressure derivatives zero**. A second specialization at nonzero pressure slope satisfies all four X161 rows and has nonzero degree-one transport too. In particular independence of $k,\xi$ cannot simply be dropped from the four-row argument. This is a finite-order result only, with no spatial return condition. Evidence is **exact calculation**, mathematical conclusions **CLAIM, internally checked**.

## The family

In the [X164 disk conventions](../X164/REVIEW.md#verdicts) put $w=1$, take the longitudinal scale $g=1/n$ with $n>0$, and use zero transform derivatives, $c_{03}=0$, mean gauge, $B_0=\eta=1,\ I_0=0$. Start with [X152's real conic](../X152/axis.md#4-the-forced-harmonic-filters) at the **negative** ratio $\Omega/n=-1/2$. Write
$$
 \begin{gathered}
 A>1,\quad n^2=56/(243A),\quad I_2=3An/2,\qquad
 K=k^2=A+\sqrt{A^2-1}\cos(nl),\\
 \sigma=\sqrt{A^2-1}\sin(nl)/K,\qquad
 \tau=n/(2K),\qquad \xi=e^{inl}.
 \end{gathered}
$$
Set
$$
 v=\frac{117181 A^2-136864}{243(219A^2+28)},\quad
 (a_{11},b_{11}^{\rm osc})=nv(-K\sigma,K-A),\quad
 (a_{22},b_{22}^{\rm osc})=(0,0).
$$
Indeed $D K=-n K\sigma$, $D(K\sigma)=n(K-A)$, so the pair obeys $D(a,b)=n(-b,a)$. Its squared magnitude is $n^2v^2(A^2-1)$, nonzero except at the single excluded value $A^2=136864/117181$. The data are real analytic, $K>0$. Since $D\sigma=n(1+\sigma^2-K^{-2})/2$, $x=-n\sigma,\ p=-3n\sigma/2,\ Y=3n(K^{-1}-A)/2$ satisfy the two axis equations. Also $p^2+Y^2=9n^2(A^2-1)/4\ne0$. The curvature and clock are algebraically dependent by construction.

Use the profiles in [examples.txt, lines 4–11](examples.txt#L4), in particular
$$
             \mathrm{pp}=\frac{28(85A^2-112)}{6561 A^2}.
$$
These are axial constants. In this convention the line for $I_4$ gives $I_4/(An)$. Set all unspecified higher profile coefficients and transported additions to zero for the P4 test. For a self-contained choice at **$A^2=112/85$** use
$$
 \begin{gathered}
 v=1972/8649,\quad \mathrm{pp}=0,\quad b_{11}=c_{21}=0,\\
 b_{20}=21791/17298,\quad b_{02}=115295/51894,\\
 c_{30}=16658873113/10771948944,\quad
 c_{12}=1500947077/10771948944,\qquad
 I_4/(An)=18575556673/7181299296.
 \end{gathered}
$$
This gives the desired P4 example.

## Direct checks

Use the [X152 shape reconstruction](../X152/check.py#L162) with both phases allowed. The degree-one free parameters of its conic routine are $U_1=0,V_1=nv$. Its [lower solve](../X152/check.py#L260) uses triangular pivots invertible over $\mathbb Q[A^{\pm1},n^{\pm1}]$ and fixes the lower profiles and the vanishing second pair. To check the solution substitute it in the **uncombined** $Q_2,C_{32},Q_3$. Reduce to powers $k^i\sigma^j$ with $j=0,1$ via $\sigma^2=-1+2A/k^2-k^{-4}$. Denote these coefficients by $[i,j]$. The only remaining coefficients, before choosing $n^2,v$, with $I_2=3An/2$, are among $[2,0]C_{32},[0,0]Q_3$. The former divided by $n$ is $243An^2/8-7$. After setting $n^2=56/(243A)$ the latter divided by $n^2$ becomes
$$
 \frac{(53217 A^2+6804)v-117181A^2+136864}{26244 A}.
$$
Both vanish. All denominators in the solved profiles are products of nonzero rational constants and powers of $A$ and $219A^2+28$.

[examples.py](examples.py) uses the [X152](../X152/meridian.py) and [Q5](../../rounds/R22/strategy/review/rows.py) recurrences with exact shape and row comparisons. It also starts from the free Cartesian jets in [X162](../X162/cartesian.py#L134), obtains all needed jets by applying $D$ to the displayed $p,Y$, and compares all six raw polynomials after substitution before using the lower-profile solve. This is a check using existing implementations. It is not an independent referee review.

## How far the four rows go

Keep the same family and allow the index-one cubic addition
$$
 (a_{31}, b_{31}^{\rm osc})=V_a(-K\sigma,K-A)
$$
with the cubic of index three zero. Set the quartic strength coefficients and $\mathrm{pp2}$ to zero. The only remaining $C_{43}$ coefficients are $[2,1]$ and $[4,1]$. The former has pivot $1/5$ on $V_a$. The latter divided by $n^3$ is $(36-37v)/30$. Hence the choice
$$
 A^2=5308912/2419885,\qquad v=36/37,\qquad
 \frac{V_a}{A n^3}=-58676507714214142240/580772104607475459
$$
satisfies all four $Q_2,C_{32},Q_3,C_{43}$ with a real nonzero first pair. The other rows have
$$
 [4,0]C_{42}/n^3=-108/37,\qquad [4,0]Q_4/n^4=540/37.
$$
In fact the respective expressions on this family are $-(36-7v)/10$ and $(36+38v)/5$, independent of the free quartic profiles. This agrees with [X152's first-harmonic test](../X152/check.py#L311) and is consistent with [X164's P5 exclusion](../X164/REVIEW.md#why-p5-suffices-for-the-early-transport-tests).

Run from the root

    PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X165 -u swarm/X165/examples.py
