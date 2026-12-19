# Fast and linear ordinary poles at a divergent end of 25

**X312 • CLAIM, internally checked.** Here is a different trade from [X242](../X242/shortcut.md) in the two mixed cases of [L](../X152/mixed.md) and [N](../X152/ordinaryfirst.md). In **both** cases a second degree-two trigonometric polynomial saves two logarithmic orders, handles both first-wave cases together and has no exceptional pivot. Take a trace to allow ramification even at finite curvature. In the linear case **for the physical consumer** a separate argument already puts the ordinary poles on the physical orbit. This proposal still needs the ordinary comparisons that supply the two profiles and a few of their next coefficients.

## What is assumed

Use the notation of L and N. We are past the classification of all ordinary places. There is at least one ordinary curvature pole. All such poles have the same type and $B=c_{21}=0$. The growing spin parameter $g=t_0^2$ satisfies the fast or linear quadratic in [the clock note](clock.md#4-a-shortcut-and-its-bill). Write
$$
 K=k^2,\quad A=Kx/n,\quad 2F=K(1+x^2/n^2)+1/K,\quad G=p^2+Y^2 .
$$
The field elements $K,A,F,G,KY$ are regular away from the curvature poles and the clock ends. Put $D\xi=Jn\xi$, $J^2=-1$ and rotate as in N, with $r=\rho/\xi$, $\rho>0$, $E=\rho^{-2}$. The first two terms of the expansions of $U,V,X$ are common at infinity by the leading comparison. In detail
$$
 K=gU^2/(n^2r^2),\quad Y=gV/(nr),\quad x=-JnX,\qquad
 (U,V,X)=(1,1,1)+r(-L,2-2L,2)+O(r^2).
$$
When the first pair vanishes use [K's comparison of harmonics 2 and 3](../X152/sinusoid.md) to fix $\rho$. The same equations of N allow zero first amplitude in this parametrization.

The old $\mathcal H=G+K/2-F$ (fast) or $G-20K/583$ (linear) has no ordinary poles. Match its tails of degrees two and one. The constant term is common and real by compactness, and determines $X_2$ because $[r^2]n^2r^2\mathcal H$ after $Q,C$ at order two is affine with nonzero slope. Order three uses Riccati, $C$ and the matched order of $\mathcal H$. Order four uses Riccati, $Q,C$. The [indicial test](../X152/ordinaryfirst.md#rationality) excludes intervening fractional orders. Only the first two pairs enter $Q,C$, and their returning parts are fixed by reality. The coefficients in $U,V,X$ through order four are thus **common and real**. Neither the uniqueness nor the nonzero slope uses a division by the first amplitude.

### Why differentiation is allowed

Let $\langle f\rangle$ be the field trace down to $\mathbb C(\xi)$ divided by the degree. Suppose $\mathcal P$ is a constant linear combination of derivatives of $K,A,F$, including order zero. At an ordinary base point, assume that $\mathcal P$ is regular on every local branch where $K$ has a pole. Then $\langle\mathcal P\rangle$ is regular at that base point. Indeed, the sum over conjugates with $K$ finite is invariant under local monodromy. Each of the sums of $K,A,F$ over **those conjugates** is therefore an ordinary Taylor series. Its derivatives stay regular and give the corresponding sum of the derivatives. Add in the contributions of the poles separately. This avoids inferring that a derivative of a regular Puiseux series is regular.

At the clock ends $D$ is Euler, so $\langle\mathcal P\rangle$ has degree at most two and the common coefficients through order four are unchanged. Likewise use $\langle\mathcal Z\rangle$ for $\mathcal Z=K(Y-Y_0)$ when $Y=Y_0+O(1/K)$ at every ordinary pole. This has degree at most three. In the combinations below the normalized coefficients through the needed orders are real, and the tails at zero are the reflections of those at infinity. A Laurent polynomial of degree three is determined by the four real coefficients at powers $3,2,1,0$ and their reflections. Both traces are therefore even in the clock angle. This argument uses a single real germ and gives no constraint on the number of ordinary poles.

## Fast poles

Use X152's $z$ with $K=-4/z^2$, $D=-(1+O(z^2))d/dz$ and the ordinary comparisons
$$
 x=X_1-\frac{n^2}{2}z+O(z^2),\qquad X_1^2=-n^2/2,\qquad
 Y=Y_0+O(z^2).
$$
Here $Y_0$ is fixed by the two ordinary $C$ equations of orders three and four in L, together with $c_{12}$. The sign of $X_1$ is local. Put $q=F-K/4$. Directly
$$
 q=\frac{2X_1}z+O(1),\qquad A=-\frac{4X_1}{nz^2}+\frac{2n}z+O(1),\qquad
 Dq+\frac n2 A=\frac{n^2}z+O(1).
$$
Thus the two functions
$$
 \mathcal P=D^2q+\frac n2 DA+\frac{n^2}4 K,\qquad
 \mathcal Z=K(Y-Y_0)
$$
are regular at every ordinary curvature pole. The sign cancels before the second derivative, the lift is integral there by L and there is no linear correction to the speed $-Dz$. Apply the trace argument. $\mathcal Z$ is already in N. Define $P_j=[r^j]r^2\mathcal P$ and $Z_j=[r^j]n^3 r^3\mathcal Z$. For the new calculation only
$$
 P_3=E P_1,\qquad P_4=E^2 P_0,\qquad Z_4=E Z_2
$$
are needed. If $k_j,b_j,q_j$ are the coefficients of $r^j$ in $n^2r^2(K,JA,q)$, the new coefficients are simply
$$
 P_j=-(2-j)^2q_j+(2-j)b_j/2+k_j/4 .
$$
This gives a way to test this cancellation directly in another row generator.

### Projection through order four

Keep [N's log lift](../X152/logharm.py) and [the substitution in Q at order three](../X152/elimh.py). Denote $n^4$ by $f_4$, $nI_2$ by $W$. Write the residual $Q_3=u E+v X_2+w$. Here $u,v$ are affine in $L$ with independent coefficient vectors over the quadratic field. For constants $\gamma,\eta$ with $\gamma u+\eta v=1$ the substitution
$$
 E=-\gamma w+v T,\qquad X_2=-\eta w-u T
$$
covers every solution. Use $M_2$ for $nI_4$. In what follows write $H_4,P_3,P_4,Z_4$ for the **residuals** after subtracting their opposite tails.

Use the columns $(1,T,f_4,T^2,Tf_4)$, with coefficients in $\mathbb Q(g)[L,W]$. All seven rows
$$
 M_3,\ M_4,\ H_4,\ Z_4,\ P_3,\ P_4,\ f_4 P_3
$$
lie in these columns. Write $[a,b]$ for the determinant of the first three rows followed by $a,b$. The three polynomials below must vanish. The last is a sum in order to avoid a spurious common factor in the projection. No determinant is used as a divisor.

| Polynomial | Total degree in $L,W$ | Degree in $W$ |
|---|---:|---:|
| $R=[Z_4,f_4P_3]$ | 11 | 7 |
| $S=[Z_4,P_3]$ | 9 | 4 |
| $T_*=[Z_4,P_4]+[P_3,f_4P_3]$ | 11 | 6 |

The fixed-size Sylvester determinants of $R$ with $S,T_*$ in $W$ have sizes 11 and 13. For total degrees $x,y$ and degrees $m,n$ in $W$, their degrees in $L$ are bounded by $nx+my-mn$ since each determinant term uses indices summing to $mn$. Thus the bounds are **79 and 101**. Under each of the specializations
$$
 (p,g)=(65519,30538),\qquad (65497,28398)
$$
they attain both bounds and admit a Bézout identity with right side one. This is a characteristic-zero exclusion. If a pair of the original projections had a common zero, its Sylvester determinant in $L$ would be zero. After reduction this same determinant is nonzero because the degrees are preserved and the reductions are coprime. All reductions are defined on the subring generated by the coefficients used. This proves nonvanishing for either embedding of the quadratic field. A drop in $W$ degree at a candidate $L$ does not invalidate the necessity of the first two determinants.

[Exact check](mixedends.py) and [output](mixedends.txt). The code forms the four five-row determinants in the quadratic field. It computes the projected polynomials after reduction by interpolation at full-degree fibers and adds two verification points per projection. Previously the separate monomial minors, without the sum, left a common quadratic modulo 65519. A generic last pivot in $M_3$ would have needed its own test. The present projection requires neither that pivot nor restriction to a particular first amplitude.

## Linear poles at a single Taylor germ

Here $y^2=5/583$, $K=1/(y^2 z^2)$ and $D=-V\,d/dz$. Only in the next two displays use $X,V$ in the **ordinary** chart of L, so $x=X/z$. After $B=0$ the ordinary equations give
$$
 X=1+X_2z^2+X_3z^3+O(z^4),\quad
 V=1+(3X_2+n^2)z^2+4X_3z^3+O(z^4),\quad
 X_3=2a(0)/1889,\qquad Y=Y_0+O(z^2).
$$
Here $a$ is the first cosine and $nY_0$ is the linear formula in [logharm.py](../X152/logharm.py). The pivot $n^2M_1,n^2\mathcal B_3$ of N gives $a(0)=0$ even when the first pair is allowed. We do not use the subsequent ordinary cubic, the pole count, or any knowledge of $X_2$. With $f=2F$ put
$$
 \mathcal P=-2D^2 K+6D(Kx)-6n^2 f+4n^2 K.
$$
After multiplication by $y^2 z^4$ the terms to consider are
$$
 -2(6V^2-2VzV')+6V(3X-zX')-6X^2-2n^2 z^2
   =12X_3 z^3+O(z^4).
$$
This is the point of the combination. Both the free quadratic coefficient and the constant part of the quadratic jet cancel by Riccati. Thus $\mathcal P$ is regular at the curvature poles. [Ordinary check](mixedlocal.py), [output](mixedlocal.txt).

Return to the logarithmic chart. Use $k_j,b_j$ as before, now with $d_j=[r^j]n^2r^2 f$. Read off
$$
 P_j=(2(2-j)^2+4)k_j+6(2-j)b_j-6 d_j .
$$
Use the same three trace conditions and $Q_3$ substitution as at a fast pole. In the linear case the $P_3$ residual solves for $c_{12}$ with constant nonzero coefficient over $\mathbb Q(g)$, then $P_4$ solves for $f_4=n^4$ with the same kind of pivot. There remain two quadratics $M_3,M_4$ and two cubics $H_4,Z_4$ in $T$. Number the rows
$$
                   M_3,\ M_4,\ H_4,\ Z_4,\ T M_3,\ T M_4
$$
from 0 to 5 in columns $1,T,T^2,T^3$. Write $[ijkl]$ for the determinant of those four rows. Use

| Polynomial | Total degree in $L,W$ | Degree in $W$ |
|---|---:|---:|
| $R=[0124]$ | 12 | 8 |
| $S=[0123]+[0145]$ | 13 | 8 |
| $T_*=[0234]$ | 13 | 10 |

The two resultant bounds from the fast case are now 136 and 144. Each decreases by **two**. To see it, for each polynomial $P$ of total degree $d$ take $\lambda^d P(1/\lambda,w/\lambda)$. Its reduction at $\lambda=0$ has a common monic quadratic factor with the other two, checked by exact division in [linearends.py](linearends.py). Thus the constant Sylvester matrix for each pair has corank at least two, as all combinations are multiples of that quadratic. Its determinant vanishes to order at least two by multilinearity. Scaling back, the new bounds are **134 and 142**. At both specializations
$$
 (p,g)=(65449,28575),\qquad (65437,17855)
$$
the polynomials attain these bounds with gcd one. [Exact output](linearends.txt). The same characteristic-zero argument as above finishes the local case.

## Linear poles on the physical orbit

Assume in addition that $K$ is analytic and bounded along the real axis for a full clock cycle and agrees with the given germ. This is available at [30](math_cost_map.md#where-the-proof-asks-for-more-than-it-consumes). At **any** ordinary linear curvature pole the first cosine $a$ is zero by $n^2M_1,n^2\mathcal B_3$ of N. The combination there is $34255157266\,a/170246125$. If the first pair vanishes identically, $M_3=-6c$ in L forces the second cosine $c$ to vanish at the pole. The second pair is nonzero in this case. A nonzero real harmonic $b\xi^m+\bar b\xi^{-m}$ has all its zeros on the unit circle. Hence there would be a pole of **rational** $K$ on the physical orbit. For $K=P/Q$ in lowest terms, $QK=P$ continues there, a contradiction at the pole. This avoids all pole counts, the cubic in $c_{12}$ and the logarithmic elimination in this type.

The analytic hypothesis matters for this argument. At a single germ the rational function might have a real pole outside the germ. Also, on a larger cover an ordinary pole need not be on the physical sheet. For this alternative only, continue the unique logarithmic lift at every order $j\ge4$ by Riccati and $Q,C$ as in N. Every embedding of $K,x,Y$ into the Puiseux series at infinity gives the same expansion. Separability gives rationality of the three functions in $\xi$, which addresses the latter issue. [Internal recheck](mixedlocal.py), [output](mixedlocal.txt) uses X152's own disk and lift. For a local consumer use the preceding calculation instead.

The programs run from the root with `SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/mixedends.py` and the same command with `mixedlocal.py` and `linearends.py`. These are internal checks on top of existing sources, including X152's earlier reduction multipliers.
