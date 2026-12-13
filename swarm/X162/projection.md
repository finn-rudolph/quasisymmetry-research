# Checking the curvature projection

This is an interface check for [X161](../X161/theorem.md) with an alternative transfer through its first growth list. The author's [current direct proof](../X161/slopes.md) redoes the growth tests on forced rows. Here we can use the unforced endpoint calculations after checking the changed terms. Use [the finite field and the formal lift](fields.md). The stronger X161 theorem is a separate local input. I check the route needed here for a genuine real Taylor germ. In particular the two signed factors of the norm are nonzero in this field. No grade here upgrades a pending source.

## 1. Growing logarithmic speed

Suppose $P=p-x\sim y k^a$ with $a>0$ rational, $y\ne0$ in the lifted coefficient field. After the lift $D=P k\,d/dk$. On a term $c k^b$, the nominal coefficient of $D^j$ at power $b+ja$ is $c y^j\prod_{i=0}^{j-1}(b+ia)$, also when that product vanishes. The oscillator derivatives, including all differentiated forcing in the reduced rows, are bounded by transport. Their initial values are Laurent sums at one transcendental clock. This transfers **local** jet calculations only. For example one cannot import all of [X152 M](../X152/firstplaces.md#L3), since it also compares profiles with logarithmic places of an algebraic orbit over the clock.

### A short transfer using X151 endpoints

Use $Y=Y_c$, and write $Q,C,M,N,\mathcal A,\mathcal B$ for the differential combinations in [X151 E](../X151/pole_edges.md#L39), evaluated on the forced rows. One may **multiply the original multipliers into the forced rows**. [cartesian.py](cartesian.py) builds the six raw polynomials from the real disk using $W\cdot W-nW\cdot RX$, $\det(X_u,X_v,W)$, the radial equation and the angular projection. It applies [row_lifts](../X151/row_lifts.txt) by addition, then [drop43](../X151/drop43.txt), [drop42](../X151/drop42.txt) and [dropQ4](../X151/dropQ4.txt) by subtraction. All twelve polynomials agree identically with the X152 exporter, including every forcing term ([exact check](cartesian.txt)). The fact that particular multipliers give the *same* forced reduction is checked here, beyond just showing they give necessary equations. The proof only uses $Q,C,M,N,\mathcal B$. The comparison builds $\mathcal A$ as a control. All subsequent tests discard $C_{42}$ before applying the multipliers and need only the [five input rows](../X161/rows.md).

Write $\delta$ for the change due to all oscillator pairs, fixing the free $p,Y$ jets. [faces.py](faces.py), [exact output](faces.txt) give
$$
 \delta Q=2(a_{11}p+b_{11}^{\rm osc}n)/3,\qquad
 \deg_k\delta C\le b+c
$$
whenever $p=O(k^b)$, $a\le b$, $Y=O(k^c)$, $b,c\ge0$. In fact each monomial of $\delta C$ has nonpositive explicit $k$ exponent and contains at most one factor of each growth, counting $DY$ in both. This elementary bound avoids the converted signed rows of X87 in the transfer to two variables.

1. If $x$ has a pole, [X151 endpoints, 30–57](../X151/endpoints.md#L30) gives $x\sim a y k^a$, $Y=O(k^{\max(a,1)})$. To check the hypotheses of those balances, if $P=o(x)$ then $\delta Q=O(x)$ against $x^2 Y^2$ with $Y\sim-k^2x^2/(2n)$. If $x=o(P)$ then $\delta Q=O(P)$ against $P^2Y^2$ with $Y$ of order $k^2Px$. In a tie of exponent $a$ the first two unforced tests have weights $6a+4,8a+6$ versus at most $a,3a+2$. Once the tilt amplitude is fixed the only possible faster spin exponent $c>\max(a,1)$ is $c=a+1$ by $Q$ at $2a+2c$. The $C$ test at $5a+3$ still applies.
2. If $x$ is bounded, use [endpoints, 152–199](../X151/endpoints.md#L152). For $c>\max(a,1)$ the same $Q$ weight comparison applies. For $0<a\le1$, $Y=O(k)$, the tests at $2a+2,2a+3$ are unchanged, forcing $a=1,\ y^2=-1/4,\ Y=o(k)$. The $C$ test at $4+c$ excludes $0<c<1$.
3. For $a>1$ in either case the weak spin limit at weight $4a$ in $Q$ gives a small component $q_*=p-jY=o(k^a)$ for one sign $j^2=-1$. The tests at weight $3a+c$ when $q_*$ has exponent $2-a<c<a$ are above the change $a$ in $Q$, so $q_*=O(k^{2-a})$ by [endpoints, 59–77 and 174–199](../X151/endpoints.md#L59). With bounded $x$ the final two weights $2+2a,2+3a$ survive against $a,2a$ and exclude this. With divergent $x$, use the [replacement determinant in X152 M](../X152/firstplaces.md#L40), [grade](../X152/REVIEW.md#L53). My check takes the joint top weights for $a=1$ and the recession direction, with nominal signed jets and the nonzero powers of $y$ removed. For the coefficients of $\lim(p^2+Y^2)/k^2,\ d_0,\ 1$, the determinant of $Q,C,\mathcal B$ is
$$
 \frac{6j}{5n^2}a^7(a+1)(3a+2)(5a+2)(7a+4)(11a^2+28a+8),
$$
which cannot vanish. X161 has the negative because it puts the constant term on the right. This comparison allows the small component to be of strictly lower order.
4. For divergent $x$ at $0<a\le1$, $0\le c\le1$ a spin bound, the changes in $M,N$ have respective weights at most $3a+c,2+4a+c$ by affine bounds at the four corners. Thus [X151 E, 149–162](../X151/pole_edges.md#L149) applies at weights $2+2a,2+2a+c,2+3a$ in $Q,C,M$. In particular $\Pi=0$. Then [X151 H](../X151/infinity.md#the-remaining-divergent-tilts) applies at $2+2a,4+3a$ in $M,N$ for $a<1$. Both tests are strictly above the changes. At $a=1,c=1$ in $z=1/(yk)$ with $S=\lim zY$ the changes of the leading terms of $z^4 M,z^7 N$ are $9Sa_{11}/(2n),-3Sa_{11}/(5ny^2)$. On returning to powers of $k$, these cancel in $[N]_7+2y[M]_4/15$. For $c<1$ they both vanish. Thus the slopes and exclusion of intermediate spin in H survive.

This gives exactly [X161's table](../X161/growing.md#L32). In addition to the bounded pair in item 2, the remaining slopes have $x\sim y k$, either $Y=O(1)$ at $y^2=-1/9,5/583$, or $S\ne0$ at $y^2=-3711/57904$. In each case the leading constants $y$ and $S$ belong to $\mathbb C$ by the tabulated equations. This is needed for Laurent separation. The comparison did not use the global-field hypothesis of any of the one-dimensional theorems.


### The ordinary lifts

The three indicial determinants at $S=0$ in [X151 I, first corrections](../X151/affine.md#first-corrections-at-infinity) are also checked from the forced Cartesian jets at the end of [faces.txt](faces.txt). With $V_0=1$, each variation of a normalized jet at rate $s$ propagates by $\delta f_{i+1}=(i+1-s)\delta f_i+(i+1)(f_i)_0\delta V$. At linear tilt insert $d_0=8+80y^2$ from the weight-four $Q$ equation. At bounded tilt it is left free. For $z=1/(yk)$ set $(X,V,U)=z(x,P,Y)$. The Riccati equation and normalized $Q,C$ have precisely those first variations, since their changes have strictly positive $z$ order by the bounds above. The oscillators satisfy regular differential equations with denominator $V$, a unit. At any first noninteger exponent in the triple, their expansions are still integral through that exponent by coefficient recursion. A new fractional coefficient would have to lie in the kernel of the indicial matrix, impossible since the displayed determinants have no noninteger rational root. For $S\ne0$ only constant terms are used. No common pole location, degree or real initial value of any oscillator at the complex place is assumed.

[ordinary_check.py](ordinary_check.py) starts again from the Cartesian equations and the multiplier identities. It computes all the following tests without importing the X161 lifts. [series.py](series.py) is a coefficient routine shared by the checks. For a normalized jet $f_i=z^{1+i}D^i f$ its next value is $V(i+1-z\partial_z)f_i$, and hence each coefficient uses only the same or lower orders. At order $d$ in a product the routine sums over exponents adding to $d$. It checks the absence of negative shifts after profile constraints and multiplies back every linear solve. Orders on the equations are those of [X161 Lemma 1](../X161/growing.md#remaining-jet-checks).

* When $S\ne0$, the entire oscillator change of $[z^4M]_0$ is $9Sa_{11}/(2n)$. The remainder is scalar. This contradicts nonzero first-pair transport at the transcendental initial clock.
* At the two other divergent tilts, $M_0$ fixes $c_{30}$ without a comparison to a different projection. The first-order $\mathcal B$ forces $b_{11}=0$. Writing $m=n^2 M_1,\ b=n^2\mathcal B_3$, the combination $b\partial_{a_{11}}\partial_{c_{12}}m-m\partial_{a_{11}}\partial_{c_{12}}b$ is $2106a_{11}/7$ or $34255157266a_{11}/170246125$. This is a polynomial combination of two zero values. The partials are multipliers, with no claim about differentiating a solution in a free parameter.
* For bounded tilt, $N_1$ fixes $V_1=0$. $Q_2,N_2$ with Riccati and the spin solve give $A^2=-n^2/2$ for $A=X_1$, $b_{11}=0$ and $d_0=12E+7$, $E=b_{02}-b_{20}$. Here subscripts indicate coefficient orders. The step uses reality of $E,d_0,b_{11}$ since the sole nonreal summand in $E$ is $Ab_{11}/n$. The same reasoning on $M_3$ gives $c_{21}=0$. The $C_3,N_3$ solves have pivots $n^2/2,32A/3$. At the remaining resonances keep $U_3,U_4$ free. In $N_5-8(M_6+A M_5)/5$ both cancel. The only frequency-one terms are $n^2a_{11} L+nA b_{11}^{\rm osc}H_1$ as in Lemma 1. Both Laurent powers have nonzero cosine coefficient and opposite nonzero sine ratios. Therefore $L=H_1=0$, giving $E=89/36$. The remaining $C_4$ residual after eliminating $L$ is $398483/27$. No cubic can contribute by the exact delays in [faces.txt](faces.txt).

See [ordinary_check.txt](ordinary_check.txt). This covers all $P$ poles. It needs no hypothesis on the tilt as a function of the clock over generic $k$.


## 2. Bounded speed and successive limits

Now $P$ is bounded, even allowed to vanish. Put $t=\xi$ or $\xi^{-1}$, $Dt=jn t$ and
$$
 \partial=D/(jn)=t\partial_t+(X-U)H\partial_H,\quad H=1/k,\quad
 X=x/(jn),\quad U=p/(jn),\quad T=HY .
$$
This resets $X,U$ from §1. Use $Q,C,M,N$ scaled exactly as in [X161 Lemma 2](../X161/slow.md#L15), denoted here by calligraphic letters. A prime denotes $t\partial_t$ on the coefficient field. Derivation preserves $H$ order since $X-U$ is bounded. Consequently if $x$ has a pole, $p\sim x$ and $Y\sim-k^2x^2/(2n)$ as in §1. The leading term $2x^2Y^2$ of $3Q$ is impossible. Thus $x,p$ are bounded and $Y=O(k^2)$.

[bounded.py](bounded.py), [exact output](bounded.txt) check the weights, both types of limit, their linearizations and their forcing columns starting with [the independent disk](cartesian.py). The two endpoint inequalities for powers $k^rY^c$ count derivatives of $Y$ in $c$. They are $r+c\le d$, $r+2c\le d+s$ for $(d,s)=(2,2),(3,3),(2,4)$ on $Q,C,M$. For $1<\beta<2$ equality at the highest bound for spin exponent $\beta$ requires equality in **both** inequalities. At $\beta=2$ additional monomials have $c>s$, hence an additional power of $Y/k^2$. No oscillator survives at these orders. For $N$ only $r+c\le4$ is used in this step.

### A direct alternative to the unit ideal

If $Y$ has exponent $1<\beta\le2$, let $h,z$ be the residues of $\partial Y/Y,-H^2Y/n$. Use $X,U$ also for their residues. As in [Lemma 2](../X161/slow.md#bounding-the-two-components) the equations give
$$
\begin{aligned}
 X'&=X^2-1+2z,& z'&=(h-2U+2X)z,& 0&=5X'+13Xh+4,\\
 h'&=UX/2+2Uh+Xh/2-2h^2+3z/2+1/4,\\
 U'&=4U^2-5UX/2-6Uh-21X^2/8-13Xh/4+8h^2+1/4 .
\end{aligned}
$$
At a place over $t=0$ an Euler derivative never increases pole order. Every logarithmic Euler derivative of a nonzero element is bounded.

* If $X$ has a pole then $z\sim-X^2/2$ and $h$ is bounded. Therefore $U=X+O(1)$ from $z'/z$, contradicting $U'\sim-9X^2/8$.
* Thus $X,z$ are bounded. If $X\to0$, then $z\to1/2$ and $Xh\to-4/13$. This forces a pole of $h$ and $U=h/2+O(1)$, contradicting $h'\sim-h^2$. Hence $X$ is a unit and $h$ is bounded. A pole of $U$ would give $U'\sim4U^2$.
* All limits are now finite and derivatives vanish in the limit. Write the same letters for the limits. Then $Xh=-4/13$, $z=(1-X^2)/2$. At $z=0$, $X^2=1$ and $h'=0$ gives $XU=-21/26$, leaving $3407/1352$ in $U'$. At $z\ne0$, $U=X+h/2$ and $U'+6h'=0$ gives $X^2=110/91$. But $h'=2/13-X^2/4-16/(169X^2)$ is nonzero there.

This excludes all $1<\beta\le2$ without differentiating the polynomial relation or computing a Gröbner basis. It uses algebraic dependence over the clock in the **residue field only**.

### The surviving clock limits

Now $T=O(1)$. On the residue at $H=0$,
$$
 X_0'=X_0^2-1.
$$
Unless $X_0=-1$ identically, $(X_0-1)/(X_0+1)$ is a constant times $t^2$, with constant in $\mathbb C$ by Puiseux expansion. In the exceptional case reverse $t$ and $j$. Thus $X_0=1+O(t^2)$ at the chosen endpoint. For $T_0\ne0$ use $h=U_0-X_0+T_0'/T_0$, $G=T_0^2$. When $T_0=0$ identically, $\mathcal Q,\mathcal M,\mathcal N$ at $G=0$ are independent of $h$ and its jets. This is also seen before division by $T_0$ by setting all its jets zero.

If $U_0$ has a pole, $h=U_0+O(1)$ when defined and derivatives have at most its pole order. The quadratic coefficients in $\mathcal C/T_0,\mathcal M$ are $9/4,\ 3(G+1)(16G+1)$ with $G$ degrees bounded by $1,2$. The first excludes bounded $G$ when $T_0\ne0$, the second a pole of $G$ and also $T_0=0$. With $U_0$ bounded, a pole of $G$ would give the highest powers of $G$ in $\mathcal Q,\mathcal C/T_0,\mathcal M$. These are the simultaneous equalities above, hence the high equations at a fixed point with $z=0$, already impossible.

Set $(X_0,U_0,T_0)\to(1,1-R,T_*)$, $g=T_*^2$. At $g=0$ omit $\mathcal C$ and at $g\ne0$ use $\mathcal C/T_0$. Eliminate $E$ by $\mathcal Q$, $C_0$ by $\mathcal M$, with constant pivots. The result in [bounded.txt](bounded.txt) gives $(R-1)^2(2R-1)=0$ at $g=0$. Otherwise the spin condition is $(R-1)(9R+2g-4)=0$, and on the second line $\mathcal N$ forces $(R-1)^2(3R-2)(16R-7)=0$. The full list is $R=1$ with arbitrary $g$, or $(R,g)=(1/2,0),(2/3,-1),(7/16,1/32)$. These are **successive** limits. No diagonal expansion has yet been taken.


## 3. Passing from successive limits to a common scale

After the [common expansion](fields.md#2-existence-and-differentiation-of-places), put $Z=H/t^R$. With a common denominator enlarged to absorb $R/e$,
$$
 X,U,T\ \in\ \mathbb C((t^{1/b}))[[Z^{1/e}]],\qquad
 \partial=t\partial_t+(X-U-R)Z\partial_Z,\qquad
 \partial X=X^2-1+H^4-2HT/n .
$$
Substitution makes sense coefficientwise at each $Z$ degree. It would be premature to interchange the two expansions here.

For comparison with [X161 Lemma 3](../X161/matrix.md#linear-tests) I used the independent normalized jets $V_i=H\partial^iY$. With $X$ variation zero, at rate $S$ write $v_i$ for their variations and $u$ for that of $U$. Since $V_{i+1}=(\partial+U-X)V_i$,
$$
 v_{i+1}=(S-R)v_i+u(-R)^i T_*,\qquad v_0=\Delta T .
$$
This gives both columns without division by $T_*$. Only for $g\ne0$ then use relative $\Delta T$ and divide $\mathcal C$ by $T_*$. For the first nonzero $t$ coefficient of a new positive $Z$ degree, lower degrees supply known sources. The term $X_0-U_0-R$ is $o(1)$, and $Z\partial_Z$ kills degree zero. Thus at that rate the homogeneous part really does use $S$, even for iterated derivatives. Riccati has pivot $S-2$ on $X$.

Here are the ranks checked in [bounded.txt](bounded.txt) by [bounded.py](bounded.py). At the two $R<1,\ g\ne0$ states the gcd of the $QC,QM$ minors is $S-3$. For $g=0$ the $QC$ matrix is diagonal with pivots $2(S-3)/3$ and $-(2S-1)^2/16$ or $-S(S-1)/4$ according as $R=1/2$ or $1$. For $R=1,\ g\ne0$ the resultant in $g$ of the minors has only the possible rational roots $0,3/5,1,3/2,2,3,4$. At zero their gcd in $g$ is $g$. These are necessary conditions for a kernel, with no sufficiency assertion.

The growing first coefficient is $jn A_+/t$, its sine $j$ times that, with $A_+\ne0$. The lower bounds in [Lemma 3's table](../X161/matrix.md#the-two-formal-variables) and the factors $X-1$ at powers $H,H^2$ for the first and second growing harmonics hold on the free jets. The check separates angular index one and three at cubic degree. In particular there is no mixed term. For the first source, let $L_i$ be the $H^i$ part linear in the pair evaluated at cosine $jn$ and sine $-n$. Since $L_1$ vanishes at $X=1$ for **all** other jets, the column at $Z^2t^{2R-1}$ per unit amplitude is
$$
 L_2+\frac{2T_*}{n(2-R)}\partial_X L_1
$$
at the constant data. Only the Riccati correction to $X$ can contribute to $L_1$ at that order. The following checks justify using this column.

* **$R<1$.** Induct on positive $Z$ degree $a<2$. All coefficients there have $t$ order at least $R$, and $[Z^a]X$ has order at least 2 for $a<1$. Indeed for $a<1$ there is no explicit source, and products of two earlier positive degrees have order at least $2R$. The ranks exclude a first exponent below $R$. For the stronger $X$ bound each nonlinear Riccati term includes a previous positive-degree $X$ factor and the pivot fails only at 2. For $1\le a<2$ unforced terms with explicit $H$ have order at least $R$. The earliest growing term has order at least $R-1+2$ by the stronger bound and $X_0-1=O(t^2)$. Thus the same induction applies. At $a=1$ Riccati gives $[Zt^R]X=2T_*/(n(2-R))$. At $a=2$ products have order at least $2R$, and the possible earlier second source is $O(t^{2R-2+2})$. The rank tests exclude any term below $2R-1$, and Riccati gives zero $X$ variation at this target. Thus only the displayed column enters, including when $2R-1=-1/8$.
* **$R=1$.** No explicit term has negative $t$ power by the table. Induction on positive $Z$ degrees and the negative-rate tests give genuine double power series. Now take the $t$-constant terms $\bar X,\bar U,\bar T$. The induced derivation is $(\bar X-\bar U-1)Z\partial_Z$ with coefficient vanishing at $Z=0$. The first nonconstant term of $\bar X$ would contradict Riccati, so $\bar X=1$. All explicit oscillator terms left at $t=0$ now vanish by divisibility. For $g\ne0$ rate zero has no kernel, so $\bar U=0,\bar T=T_*$. At $g=0$ suppose $\bar T$ starts at degree $a>0$. Write $G=\bar T^2$ and $r=-\bar U Z\partial_Z\log\bar T=(-a+o(1))\bar U$. Then $h=-1+\bar U+r$ and its derivative is $O(\bar U^2)$. The leading comparisons $\mathcal Q=-2\bar U+6G+\cdots$, $\mathcal C/\bar T-9\mathcal Q/4=(-5\bar U+r)/4+\cdots$ have remainders of higher order than the larger of $\bar U,G$. Thus $\bar U\sim3G$, $a=-5$, impossible. With $\bar T=0$, $\mathcal Q$ gives $\bar U=0$. In every case the $t$-constant terms are independent of $Z$.
* Still at $R=1$, a first rate $0<S<1$ in $t$ has zero $X$ variation. The residual order-zero oscillator terms contain $X-1$ and the $Z$ derivative acts on constants. The ranks therefore give $S\ge3/5$. Products of positives have order above one. At $t^1$, $X$ has coefficient $2ZT_*/n$, and the unforced explicit terms have $Z$ degree one. The second growing pair starts at $Z^3$ at this rate and the third pairs start no earlier than $Z^4$. Thus the displayed column is again correct at degree two.

At $g=0$ take just $\mathcal Q,\mathcal M$ and the $U$ and source columns. At $g\ne0$ use the two columns and source on $\mathcal Q,\mathcal C,\mathcal M$. The augmented determinants at $R=1/2,2/3,7/16$ are $6,308/9,3848229/8388608$. At $R=1$ they are 2 for $g=0$ and $3g(g+1)(2g-1)$ otherwise. Hence $A_+\ne0$ leaves only $R=1$, $g=-1$ or $1/2$.


## 4. The final two residues

Use the [coefficient lift](fields.md#a-single-formal-change-for-two-uses) at the now regular corner. In these coefficients $\partial=(X-U)H\partial_H$, with $H/t$ having transcendental initial value $Z_0$. Reality gives $b_{11}=c_{21}=0$ from $E=B_*-1/2-3g$, $C_0=-F_*+(58g^2+8g+1)/6$, where $B_*=j b_{11}, F_*=j c_{21}$. Let $A,B,F$ denote growing cosine amplitudes in $Ha_{11}/(jn),H^2 a_{22}/(jn^2),H^3 a_{33}/(jn^3)$ respectively. These are fixed multiples of $Z_0,Z_0^2,Z_0^3$, with $A=A_+Z_0\ne0$. The opposite first amplitude has order two after scaling.

Use [X161 Lemma 4](../X161/diagonal.md#which-exponents-enter). The $QC$ minor at $g=-1$ is $(S-3)(S-2)(5S-3)/2$. At $g=1/2$ it is $-(S-3)(3S^2-7S+6)/2$. In the first case take the additive semigroup generated by $1,3/5$, in the second by $1$. A first positive exponent outside this set cannot have a Riccati kernel and so has zero $X$ coefficient. All lower oscillator corrections are in the semigroup by their regular Euler transport, and at explicit order zero the growing terms contain $X-1$. Thus the remaining homogeneous system has no kernel at that exponent either. No sum to the integer two can contain a noninteger member of either semigroup. One does not have to solve the $3/5$ resonance.

### A shorter last comparison

Write $V=U_1$ in powers of $H$. Riccati gives $X_1=2T_*/n,\ T_1=T_* V$. For a growing mode of index $m$ the logarithmic derivative of its scaled amplitude is $m(X-U-1)$. Hence its first correction is $m(X_1-V)$ times its initial value. Use this for each growing mode. [last.py](last.py) keeps an arbitrary next correction and the independent opposite first amplitude at order two.

For $g=1/2$, solving $\mathcal Q_1$ for $V$ leaves $\mathcal C_1=-B/2-1/(8n)$, impossible by the two different powers of $Z_0$. For $g=-1$ the first two rows give
$$
 V=2T_*(9-d_0)/n-A/2,\qquad
 0=-B/2+(3d_0/4-13/2)/n .
$$
So $B=0$, the second pair vanishes and $d_0=26/3$. Keep $b_{20}$ and $F$ arbitrary. At order two take the single combination
$$
 \mathcal N_2+(127\mathcal Q_2-56T_*\mathcal C_2+2\mathcal M_2)/15 .
$$
[Exact output](last.txt) shows that $X_2,U_2,T_2$, both second-order first-pair coefficients and all unsolved jets cancel. Group by the powers of $Z_0$, assigning weights $1,3$ to $A,F$. The weight-two term is $31 A^2/30$. Thus the combination cannot vanish. This saves the two first-order $\mathcal M,\mathcal N$ solves, even though the **$d_0$ specialization matters**. Before imposing it the multiplier of $X_2$ is $-d_0^2/15+62d_0/45-104/15$. There is no use of the higher alternative obstruction of [X161's raw check](../X161/audit.md).

This completes the check of exhaustiveness in the dimension-two application. The separate review status of the exclusion is in [result.md](result.md).

## Reproduction

Run in order from the repository root. All computations are over exact rational polynomial rings, including the formal inverse and sign relations. The four X151 multiplier files and all inputs are identified in the [manifest](sources.sha256). The equations for this check require no private scratch files.

~~~sh
for name in cartesian faces ordinary_check bounded last
do
    SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X162 -u "swarm/X162/$name.py" || exit 3
done
~~~

The corresponding text files are complete standard output. X152 is imported only for the comparison in the first command. The other four commands start from this lane's disk with the published multipliers.
