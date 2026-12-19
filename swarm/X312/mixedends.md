# Fast and linear ordinary poles at a divergent end of 25

**X312 • CLAIM, internally checked.** Here is a different trade from [X242](../X242/shortcut.md) in the two mixed cases of [L](../X152/mixed.md) and [N](../X152/ordinaryfirst.md). In the fast case use a second degree-two trigonometric polynomial. It is the derivative of a combination with only a simple pole. This saves two logarithmic orders, handles both first-wave cases together and has no exceptional pivot. In the linear case **for the physical consumer** the ordinary poles would already lie on the physical orbit. For both, keep the short rationality argument in N. This proposal still needs the ordinary comparisons that supply the two profiles and a few of their next coefficients.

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

For precision about rationality, the old $\mathcal H=G+K/2-F$ (fast) or $G-20K/583$ (linear) has no ordinary poles. Match its tails of degrees two and one. The constant term is common and real by compactness, and determines $X_2$ because $[r^2]n^2r^2\mathcal H$ after $Q,C$ at order two is affine with nonzero slope. Order three uses Riccati, $C$ and the matched order of $\mathcal H$. For every higher integer order the indicial test in [N](../X152/ordinaryfirst.md#rationality) gives uniqueness from Riccati, $Q,C$. The same test rules out fractional exponents. Only the first two pairs enter $Q,C$, and their returning parts are fixed by reality. This gives one expansion, so $K,x,Y$ are rational in $\xi$, without any assertion about $k$. Reflection makes $K,Y$ even and $x$ odd in the clock angle. Neither the uniqueness nor the nonzero slope uses a division by the first amplitude. We use rationality so that derivatives of ordinary regular functions remain regular.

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
have no ordinary pole. Indeed the sign cancels before the second derivative, and there is no linear correction to the speed $-Dz$. Both are even Laurent polynomials of degrees at most two and three respectively. $\mathcal Z$ is already in N. Define $P_j=[r^j]r^2\mathcal P$ and $Z_j=[r^j]n^3 r^3\mathcal Z$. For the new calculation only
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

## Linear poles on the physical orbit

Assume in addition that $K$ is analytic and bounded along the real axis for a full clock cycle and agrees with the given germ. This is available at [30](math_cost_map.md#where-the-proof-asks-for-more-than-it-consumes). At **any** ordinary linear curvature pole the first cosine $a$ is zero by $n^2M_1,n^2\mathcal B_3$ of N. The combination there is $34255157266\,a/170246125$. If the first pair vanishes identically, $M_3=-6c$ in L forces the second cosine $c$ to vanish at the pole. The second pair is nonzero in this case. A nonzero real harmonic $b\xi^m+\bar b\xi^{-m}$ has all its zeros on the unit circle. Hence there would be a pole of **rational** $K$ on the physical orbit. For $K=P/Q$ in lowest terms, $QK=P$ continues there, a contradiction at the pole. This avoids all pole counts, the cubic in $c_{12}$ and the logarithmic elimination in this type.

The analytic hypothesis matters for this argument. At a single germ the rational function might have a real pole outside the germ. Also, on a larger cover an ordinary pole need not be on the physical sheet. The rationality check above addresses the latter issue. [Internal recheck](mixedlocal.py), [output](mixedlocal.txt) uses X152's own disk and lift. For a local consumer retain X242 or the original argument unless a further cut is proved.

Both programs run from the root with `SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/mixedends.py` and the same command with `mixedlocal.py`. These are internal checks on top of existing sources, including X152's earlier reduction multipliers.
