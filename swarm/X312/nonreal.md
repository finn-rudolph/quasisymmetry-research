# Only two harmonics of each row in the nonreal case of 25 O

**X312 • CLAIM with exact internal checks.** Keep [X152 O](../X152/regular.md) through the product chart and the difference of the two pressure equations. At a nonreal phase we can stop at order **three** of two scaled rows at a single end and use conjugation. Three determinants of size six and two resultants of degrees **71 and 72** replace the fourteen-equation ideal. There is no case split for a vanishing leading coefficient. Together with [the real-phase calculation](clock.md#new-test-for-k-and-o-resolve-the-double-root-first) this covers the last two algebraic tests of O.

## A common product chart with no root count

Both the real and nonreal tests can start here. Keep the compactness argument for $F,V$ in [X152 K](../X152/sinusoid.md) through
$$
 F=a_0+e(\xi+\xi^{-1}),\qquad
 V=v_2\xi^2+2e(L-1)\xi+v_0,\qquad
 v_2=\frac{n^2 e^2}{2g},\qquad v_0=\frac{e^2}{\bar v_2},
$$
where $e>0$, $g\ne0$, $\xi$ is the rotated clock and $VV^*=F^2-1$. These formulas also hold when the first wave is present, given common $L$ and the ordinary regularity used by O. Write
$$
 \lambda=\bar g/|g|,\quad D_1=|v_2|,\quad B_1=|v_0|,\quad \sigma_0=(L-1)/\lambda.
$$
Now $V=\lambda(D_1\xi^2+2e\sigma_0\xi+B_1)$, $D_1B_1=e^2$. The coefficients at degrees one and zero of the product give
$$
 a_0=D_1\bar\sigma_0+B_1\sigma_0,\qquad
 D_1^2+B_1^2+4e^2|\sigma_0|^2=a_0^2+2e^2-1 .
$$
Equality $D_1=B_1$ would give $4e^2(\Im\sigma_0)^2=-1$. Thus $\sigma_0$ is real and $(\sigma_0^2-1)(D_1-B_1)^2=1$. The original real germ has $F\ge1$ at its center, so $\sigma_0>1$ since $D_1+B_1\ge 2e$. This recovers the parameters of O by direct comparison. Write $S=g\lambda\sigma_0>0$ and use the same normalized clock in both tests.

## Data at one end

Use O's $z,w_*,g,t,R,D,H$ with $t=\bar g$, $g\ne t$, $S=Rgt>0$, $H=zw_*>0$ and $J^2=-1$. Here $D$ is a real profile combination. Denote the arclength derivative by $D_l$ and set $s=1/z$, so $D_l/n=-Js\partial_s$. Write $\widetilde U=s^2 n^2K$, which has constant coefficient $g$. Take $Q=Q_2$ and
$$
 C=C_{32}-\frac{K}{8n}\big(D_l^2 Q+xD_l Q-5(x^2+n^2)Q\big)
$$
from [the Cartesian recursion](../X162/cartesian.py). O gives the remaining profiles except $c_{12},n I_4$ and gives $x,p,Y$ by rational functions. In $s$ use the orders $0,1,-1$ respectively and $\widetilde U$ as their common denominator. The first and second pairs have orders at least $-1,-2$. Euler differentiation preserves these bounds. Substitution through degree three gives
$$
 \begin{aligned}
 s^2\widetilde U^4 Q
 &=s^2\widetilde U^3(g\,q_2+s g\,q_1)+O(s^4),\\
 s^3\widetilde U^5 n C
 &=s^2\widetilde U^3(g^3 c_5+s g^2 c_4)+O(s^4).
 \end{aligned}
$$
In this display $q_i,c_i$ are normalized harmonic coefficients. They do not refer to the profile named $c_{12}$ or the oscillator $c$. The script checks the scaling bounds term by term, the two cancelled orders and both retained coefficients. The tested equations and their conjugates must vanish. Conjugation of the coefficients amounts to swapping $g,t$. All four agree with [the full calculation](../X152/angular.py) after removal of its powers of $g$. No central harmonic is used.

## Two lines and three quadratics

Take means and differences divided by $g-t$ of the paired coefficients, writing them with last index 0 and 1 respectively. Express in $U=g+t$, $V=gt$. These letters are independent of $\widetilde U$ above. The means $c_{50},c_{40}$ solve for $c_{12},n I_4$ with pivots $4,-1$. The difference $q_{21}$ gives
$$
                  6 D=\tfrac83 RHV+\tfrac49 RV-\tfrac49 R-\tfrac2{27}U+\tfrac{146}{27}.
$$
After these substitutions make each remaining polynomial monic in lexicographic order $R,H,U,V$. No parameter is inverted by this normalization. Then
$$
 \ell=q_{11}-R q_{20},\qquad h=c_{51},\qquad
 A=q_{20},\qquad B=q_{10}-Uq_{11},\qquad C_*=c_{41}
$$
are two affine polynomials and three quadratics in $U,V$, in that order. Their sizes in $R,H,U,V$ are $14,10,17,17,26$. In particular the top quadratic of $q_{11}$ is $R$ times the top quadratic of $q_{20}$, and the cubic of $q_{10}$ is $U$ times that same top part of $q_{11}$. Solving the two lines alone would require a determinantal exception. Use instead the nine rows
$$
            \ell,\ U\ell,\ V\ell,\ h,\ Uh,\ Vh,\ A,\ B,\ C_*
$$
on the six columns $1,U,V,U^2,UV,V^2$. The rows annihilate the column of monomials at a solution, with first component one.

Use the following three minors with row indices from zero. Divide by the stated power of $R$ and a nonzero numerical constant.

| Rows | Removed power | Degrees in $R,H$ | Terms |
|---|---:|---|---:|
| 345678 | 2 | 7, 6 | 44 |
| 245678 | 1 | 9, 5 | 47 |
| 034568 | 2 | 8, 6 | 51 |

The resultants in $H$ of the first with the other two, treating the degrees as fixed, have sizes 11 and 12 and degrees 71 and 72 in $R$. Their gcd is one. The script rechecks the resultant degrees by evaluation at 81 and 91 full-degree fibers, using the total-degree bounds explained in [the clock note](clock.md#new-test-for-k-and-o-resolve-the-double-root-first). It multiplies back the Bézout identity. As before a degree drop at a proposed solution would preserve the necessary vanishing. This finishes the nonreal case, conditional on the product chart.

[Program](nonreal.py), [output](nonreal.txt). Run `SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/nonreal.py` from the root. Both row derivations use the same earlier chart and conventions. This is an internal cross-check.

## Real phase from the same clock

Take $g=t\ne0$ and keep $W=nI_2$ free, using (1) of [J](../X152/global.md) just once to obtain the pressure slope. Put
$$
 v=\frac{1-S/g}{2},\qquad m=\frac{H-1}{4},\qquad
 T=\frac12+\frac{z+w_*}{4},\qquad \mu=\frac{n^2}{16g}.
$$
Here $T$ is the sinusoidal variable called $t$ in [the real calculation](clock.md#new-test-for-k-and-o-resolve-the-double-root-first). Since $S/g=\lambda\sigma_0$, the inequality $\sigma_0>1$ gives $v<0$ or $v>1$. Also $H=D_1/B_1>0$, $H\ne1$, and $n^4=4(S^2-g^2)(H-1)^2$. Thus $\mu^2=m^2v(v-1)$, $m\ne0$ and $4m+1>0$. Directly, with $\zeta=-D_l T/n$,
$$
 \zeta^2=T(1-T)+m,\qquad
 \widetilde U=16g s^2 L_0,\qquad L_0=T(T-v)-vm,\qquad
 K=L_0/\mu,\qquad A=(T-v)\zeta/\mu.
$$
Here $A=Kx/n$. This avoids a separate argument at the double root of the quartic in the real parametrization. The double root used later to eliminate $W/g$ in the clock note is a different one.

The only coefficients of the three scaled numerators in [X152's real pullback](../X152/pull.py) used by [sinusoid.py](sinusoid.py) have $T$ degrees $2,1,0$ for $Q$, $5,4$ for $C$ and $8,7,6$ for $M$. Indeed in division by monic $L_0$, the three highest coordinates $L_0^4,TL_0^3,L_0^3$ are triangular in the three highest polynomial coefficients. The lower coordinates turn out to vanish after reduction and may simply be omitted. For the comparison let these three polynomials truncated to the indicated degrees be $q(T),c(T),b(T)$ respectively. Use $s T=(1+2s+Hs^2)/4$. The needed identities are
$$
 \begin{aligned}
 s^2\widetilde U^4 Q
 &=s^2\widetilde U^3(16g)s^2q(T)+O(s^5),\\
 s^3\widetilde U^5 n C
 &=s^2\widetilde U^3(16g)^2s^5c(T)+O(s^4),\\
 s^2\widetilde U^7 M
 &=s^2\widetilde U^3(16g)^3s^8b(T)+O(s^5).
 \end{aligned}
$$
In each case the factor after removing $s^2$ is a unit times the reversed polynomial in a parameter with nonzero linear term. Thus these tests at one end suffice. [realend.py](realend.py) checks all eight coefficients by [the same short expansion](nonreal.py) using X162, with X152 as the full-polynomial comparison. [Output](realend.txt). Run `SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/realend.py`.
