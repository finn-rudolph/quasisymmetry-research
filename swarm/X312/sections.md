# Two smaller tests in the common algebraicity proof

Supporting detail for the [cost map](math_cost_map.md). **X312, CLAIM with exact internal checks.** I work at the input of [X153 L](../X153/lifts.md), using its charts. The first test needs the fourth row or its Laurent variant, as in 13 and 20. The second uses just the same rows as L. This is a local replacement for the two longest exceptional branches of H2, conditional on the surrounding proof and with the same profile freedoms. I make no claim of a shorter formal build. There is also a smaller projective section calculation below.

## A regular row on the tilt chart

Take $K=k^2$, $X=-n\sigma$, $p=D\log k+X$, $T=\tau-I_2+n/K$, $G=p^2+T^2$ in 20. For 13 take the corresponding $V$ variables of [X157](../X157/algebraic.md), in particular $n=1$ in the chart and no constant $n^2$ in $DX$. Put $\alpha=DG/(2G)$, $\beta=(pDT-TDp)/G$ and use the [X153 H chart](../X153/horizon.md)
$$
 (u,v,a,b,s,c)=(p/X,T/X,\alpha/X,\beta/X,D\beta/X^2,1/X),\qquad
 \ell=1/K,\quad y=K/G,\quad w=\Pi cy/(n\ell),\quad g=u^2+v^2.
$$
Write $\delta=D/X$, $\lambda=DX/X^2$, $R=KQ_3/(GX^4)$ using the reduced third equation, $N$ for the [reduction](../X151/pole7.py) of the fourth equation $C_{43}$. Use the actual reduced row with all its profiles. [X250 §2](../X250/REVIEW.md#2-the-fast-point-of-20) warns of a 98-term discrepancy if another packing is used without correction. For $V$ use the corrected rows. The relations include
$$
 c^2=\ell y g,\qquad n^2\ell w^2=\Pi^2 y^3 g,\qquad \delta c=-\lambda c.
$$
The following observation avoids denominators when $u=v=0$, a point outside the usual signed lift near $p=\infty$.

**Lemma.** $\mathcal N=c^5 N/G$ extends polynomially on this chart. On the boundary $c=\ell=0$ it agrees with the homogenized polynomial of [X153 S](../X153/n_form.txt), after converting the profile. The same assertion holds with any fixed scale $\rho$ in the principal chart at $K$ a unit, replacing $X^5$ by $\rho^5$ in the denominator of $N/(GX^5)$.

Give $X$ weight 1, each $P_j=D^jp,T_j=D^jT$ weight $j+1$. Separate the factor $K^L$ from each monomial. The ordinary weight $h$ satisfies $h\le7$, $h+2L\le7$. At $h=6,7$ every term in the **signed** polynomial has both a $P_j+iT_j$ and a $P_r-iT_r$ factor. Indeed setting all $T_j=\pm i P_j$ kills each of the two parts identically. [mixed.py](mixed.py) checks this simultaneously in the three free-jet systems, and [mixed.txt](mixed.txt) gives the support. Equivalently use X153's two signed weight bounds. On the flow each $(P_j\pm iT_j)/X^{j+1}$ is $(u\pm iv)$ times a polynomial, starting at 1 for the multiplier and iterating $\delta+a\pm ib+j\lambda$ from $j$ to $j+1$.

The prefactor at $(h,L)$ is $\ell^{1-L}y c^{5-h}$. For $h\ge6$ remove one such pair using $g\ell y=c^2$, leaving $\ell^{-L}c^{7-h}$. For $h\le5,L>1$ replace $L-1$ factors $c^2$ by $\ell y g$. All remaining exponents are nonnegative. At a finite unit $K$ use $c^2=g/G$ instead. On the overlap multiply [S's polynomial](../X153/n_form.txt) by $u^5$, substitute $(x,v,a,b,s)=(1/u,v/u,a/u,b/u,s/u^2)$ and use $h_p=h_X-31d/16+17/8$. The equality on the full boundary follows as a polynomial identity by the signed recurrence. The two $h$ conventions are already distinguished in [X157](../X157/algebraic.md#compact-charts-and-the-scope-of-the-transfer).

In 13 the deformation there also transfers the first normal jet. Each substitution in this proof respects its weights, including the extraction of the mixed pair. The normalized $\mathcal N$ has weight zero. The two correction terms from (5) become multiples of $c^2 y^2g$ and $c^4 y$, and the $R$ correction is $6D_4c^2 y^2g$. They have zero linear part and vanish on $c=0$. At degree two on $\ell=c=0$ the chart and both polynomials coincide with those of 20 for the appropriate $d,h_X$. This transfer uses the polynomial deformation **before** its specialization. No limit of solutions is involved.

In 20 set $N=P(\zeta)$ along the germ, a real finite Laurent polynomial in its clock. This includes constants. On the entire dense open chart we have $|DN|\le C(1+|N|)$, by integrality of both tails as in [X152 V §1](../X152/cubic.md#1-what-changes-in-the-proof-of-x153). Consequently
$$
 (\delta+2a+5\lambda)\mathcal N=c^6 DN/G,\qquad
 |c^6 DN/G|\le C|c|(|\mathcal N|+|c|^5|\ell y|).
$$
For 13 the left side vanishes. We will apply the estimate at actual nearby points, without differentiating a residue.

## A. H2 at $d=0$ by two quadratic coefficients

At $y=1$ take regular points approaching H2 in the chart as in [L](../X153/lifts.md#normal-equations-at-a-moving-boundary-point). Use $v=-iV$, $b=iB$, $s=iS$, $u=U$, $a=A$ for the normals, also $c,w$. The conjugate substitution gives the other sign. Let $\epsilon$ be the maximum norm of the normals. Then $c=o(\epsilon)$ by the first relation. Neither $\ell$ nor $y$ is a normal. With $E=(\delta+1/2)R$, put
$$
 L_*=(\delta+5)E,\qquad
 D_*=(\delta+2a+5\lambda)(\mathcal N-9R/5).
$$
The linear terms of $\mathcal N-9R/5$ and $E$ are exactly $27w/20$ and $27w/8$ for **all** $\ell,y$ and profiles. Both have zero constant part. Since $\delta w=(-5+O(\epsilon))w$, both $L_*,D_*$ start in degree two, uniformly in $\ell$. On the regular points $R=0$ identically along the flow. Thus $E=L_*=0$ and $D_*=o(\epsilon^2)$ by the estimate. In particular $w=o(\epsilon)$ and $A=-13U/10+o(\epsilon)$ at $y=1$ from the linear term of $R$.

Pass to a normalized limit of the normals divided by $\epsilon$. Use the same time variable $t$ on the flow of **all** nearby points with $\delta=-t\partial_t/2$ and $t=1$ initially. On a fixed small complex time neighborhood the normal sizes stay $O(\epsilon)$ by invariance of the normal ideal and continuous dependence. The regular chart inequalities persist since the nonzero factors obey multiplicative equations. Hence the same limits and the estimate hold along that flow. The resulting linear solutions, with letters now denoting constants, are
$$
 y=t^4,\quad U(t)=U t^2,\quad V(t)=V t^2,\quad
 A(t)=-U t^2(1+3t^4/10),\quad
 B(t)=V t^2+W t^4+J t^7,\quad S(t)=-W t^4-5Jt^7/2.
$$
For example $\delta B=S-B$, $\delta S=5(V-B)/2-9S/2$. Evaluating the quadratic forms at these solutions and $\ell=c=w=0$ gives polynomials vanishing near 1. With $H=h_X$ the needed coefficients are
$$
 \begin{aligned}
 [t^{14}]L_*&=-364J^2,& 10[t^8]L_*&=-47U^2+20V^2+35W^2,\\
 40[t^{12}]L_*&=220H(U^2-V^2)-129U^2,&
 60[t^{12}]D_*&=116H(U^2-V^2)-69U^2 .
 \end{aligned}
$$
Therefore $J=U=0$ since $220\cdot69-116\cdot129=216$. A nonzero limit requires both $V$ and $W$ nonzero. The relation for $w^2$ forces $\Pi=0$. Now $w=0$ identically, so $E$ itself starts quadratically and $[t^{10}]E=18VW$, a contradiction.

This replaces L's projective Gröbner calculations and the cubic after the degree-nine filter. It uses one extra row already supplied by 13 and 20. [zero.py](zero.py), [tiltfull.py](tiltfull.py), [tilt.py](tilt.py) and [output](zero.txt) check the identities by direct signed expansion of the full row through linear order for arbitrary $\ell$ and quadratic order at $c=\ell=0$, and compare to the overlap with S. In particular testing only the boundary fails to justify the quadratic step in the presence of variable $\ell$.


## B. H2 at $d=-3/4$ without a second point

This uses just $R$ and the chart, so it also works at L's own interface. Keep the point $y=1$ throughout. Use [L's shifted variables](../X153/lifts.md#normal-equations-at-a-moving-boundary-point) $A,B,S,U,V,w,c$, so in particular $g=U^2-V^2$. The limiting direction satisfies $U\sim V$ with $V$ of size comparable to $\epsilon$, $c=o(V)$. Indeed L's matrix on $A,B,S,U,w$ in the first five rows $\delta^jR,\ 0\le j<5$ has determinant $-12256768125/1073741824$ at $\ell=0$ and its kernel with $c=0$ is generated by
$$
 (A,B,S,U,V,w)=(-5/4,3/4,3/16,1,1,0).
$$
Use these five rows to solve the five pivots analytically in $(V,c,\ell)$. Write $F_j$ for $\delta^jR$ after this substitution at $y=1$.

Retain [L's auxiliary graph](../X153/lifts.md) for all $\ell$ on $c=0$. On that graph $U=V$ and $w=-16V^3$ solve the equations modulo $V^4$ at $y=1$. The invariance modulo $(w+16V^3y,V^4)$ before fixing $y$ proves this also for $j=6$. There is no linear term in $c$ in $F_5,F_6$ for any small $\ell$ by the constant span calculation. Thus we replace the need to identify every reduced boundary curve at $y=16$ by **two more coefficients** at $1$.

* For $\Pi\ne0$ use L directly. From $c=n\ell w/\Pi$, $w=O(V^3)+O(c)$ we have $c=o(V^3)$, while $[V^4]F_5$ at $\ell=0$ is $867195/244$. The mixed terms are $O(cV)+O(c^2)$.
* For $\Pi=0$ we have $w=0$ on the actual chart. Write $z(\ell)=[c]w$, $z_0=z(0)$ in the implicit solution. The two linear coefficients satisfy
$$
 [c]U=-144z(\ell)/17,\qquad
 \left(1-\tfrac{12}{5}(I_2^2+3i b_{11})\ell\right)z(\ell)=z_0 .
$$
Here $i$ denotes the chosen one of the two signs. The expansions in the two variables are uniform in small $\ell$,
$$
 0=w=-16V^3+z(\ell)c+O(V^4,cV,c^2),
 \qquad U-V=-144z(\ell)c/17+O(V^4,cV,c^2).
$$
For $z_0=0$ we have $U-V=O(V^4,cV)$ using $c=o(V)$. Thus $c^2=\ell(U+V)(U-V)$ implies $c=o(V^2)$ by dividing absolute values by $|V|^4$ and bounding $(|c|/|V|^2)^2$ by $O(|\ell|)(|V|+|c|/|V|^2)$. This contradicts the equation for $w$. For $z_0\ne0$, absorb the mixed terms in the $w$ equation to obtain $c=O(V^3)$, $z_0 c/V^3\to16$.

At $\ell=0$ write $a_j=[V^4]F_j$, $[cV]F_j=z_0 b_j$. In terms of the free coefficient $H=h_X$ the two rows are
$$
\begin{array}{c|c|c}
 j & a_j & b_j \\ \hline
 5 & 867195/244 & 15(44400384H-29998363)/1061888\\
 6 & -98964225/976 & -75(1013393664H-684362029)/4247552.
\end{array}
$$
Now $F_j/V^4\to a_j+16b_j$. Vanishing requires **both**
$$
 44400384H-14273227=1013393664H-325451773=0,
$$
which are incompatible. This argument requires no normality or dimension hypothesis on a surface after the appearance of the H2 germ.

[odd.py](odd.py), [output](odd.txt) check these statements over the rational function ring, with $i^2=-1$. The mixed coefficient after implicit substitution is just the Hessian on the two lifted tangent vectors, projected off the first five rows, since the projection kills the five implicit second derivatives. This uses the full field through degree two, including the $c$ terms. For the pure fourth coefficient one uses the boundary field alone. To transfer to 13, substitute [X157's weights](../X157/algebraic.md#compact-charts-and-the-scope-of-the-transfer) in the identities before taking the limit. The linear $c$ coefficient and the mixed one acquire the same factor $1/t$ because $c'=c/t$ and the other normals, besides $c$, have weight zero. The $\ell$ factor involving $I_2^2+3i b_{11}$ has weight zero. The implicit jets have finite limits by the common invertible pivot and regularity of the polynomial chart. The additional $R$ term $6D_4c^2 y^2g$ cannot affect a linear or mixed quadratic coefficient or the pure $c=0$ comparison. Neither proof assumes $z_0$ survives specialization as a nonzero constant.


## C. A smaller section certificate, lower priority

Use [P's principal chart](../X153/directions.md#compact-chart) at a unit $K$. Write $c=1/\rho$, $m=1/G$, $x=X/\rho$, with $u,v,a,b,s$ normalized by the largest scale. Here $c^2=m(u^2+v^2)$ and we restrict to $c=m=0$. Let $D_0$ denote the unprojected homogeneous field there. For 27 take a generic clock unit and **add $C_{43}=0$** from 28. The [X165 comparison](../X165/norm.md) then gives the same principal field. No assertion here at a pole of a transported wave. Denote the two stored [principal rows](../X151/principal_rows.txt) by $R_0$ and $J$ at Q3 and C43 respectively. By the lemma, $\mathcal N$ restricts on the principal section to a weight-five polynomial even on $u^2+v^2=0$. On all three systems the 113 leading monomials at weight seven give the **same** polynomial after polar substitution and extraction of $u^2+v^2$. The 74-term result is
$$
 J+\tfrac4{15}D_0R_0+\tfrac1{15}(8x-12u+8a)R_0 .
$$
This is checked in [mixed.py](mixed.py) by direct coefficient comparison. Thus $J$ vanishes in 13 and on the altered interface of 27. In 20 the derivative estimate above gives $(D_0+2a)J=0$ on this section. Indeed the Euler correction in the normalized derivative cancels the scale derivative for a homogeneous weight-five term. The same derivation works directly with a fixed scale. There is no need to assert $\mathcal N=0$ for an unbounded Laurent residual. All these identities can be differentiated on the invariant principal section because they hold everywhere on its reduced intersection with the closure. In particular they hold along the principal motions before applying a projective test.

In [X250 §1](../X250/REVIEW.md#1-the-weighted-section) keep the same section $b=x+v$ after differentiation. Take just $0,\ldots,3$ Lie derivatives each of $R_0$ and of the indicated extra polynomial. [section.py](section.py), [output](section.txt) give the ranks below by reduction at 65521 and 65519. A surviving minor is an exact lower bound over $\mathbb Q$. In the first line the input is X250's rank with orders $0,\ldots,9$.

| Equations | Weight | Matrix | Rank |
|---|---:|---:|---:|
| $R_0$ | 15 | $2571\times2160$ | 2152 |
| $R_0,(D_0+2a)J$ | 13 | $1501\times1344$ | 1336 |
| $R_0,J$ | 12 | $1161\times1036$ | 1028 |

The upper bounds are exact as well. [X151's tangency check](../X151/principal_check.py) covers $J$ on V,A,I. The eight distinct evaluations of X250 at weight $d$ are separated by $a^d,a^{d-2}s,u^d,u^{d-1}v,x^d,x^{d-1}u,x^{d-1}a,x^{d-2}u^2$. Hence the span is the entire kernel. The failed-equation product there has weight at most ten, at most $d-1$ in both tests. The same invariant-space argument gives the same dichotomy. One must still apply it to a motion and check the stationary list. The original weight-15 problem already has a verified arithmetic approach in [X251](../X251/REVIEW.md), so this smaller test alone is a poor reason to change a working proof. It isolates how much a fourth residual helps. The extra linear H2 test at $y=1$ by itself failed to change rank at all four exceptional parameters, as recorded in [tilt.txt](tilt.txt).

### Reproduction

From the repository root, one at a time,

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/mixed.py
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/section.py
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/tilt.py
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/tiltfull.py
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/zero.py
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/odd.py
~~~

These checks reuse X151, X153, X157, X161 and X250 source generators. They are internal evidence, with no independent rederivation of those inputs.

