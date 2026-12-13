# A common curvature test for the second pair

**CLAIM, internally checked.** In [X161's stronger local formulation](../X161/theorem.md#L9) the **second** transported pair is impossible too, still using just $Q_2,C_{32},Q_3,C_{43}$. This extends also to the independent-tilt case of [the projection argument](projection.md). Thus no first or second pair can occur in either of these finite fields. The degree-three pairs are unrestricted inputs. The [dimension bound and independence test](norm.md) give the two finite fields for any real Taylor solution with **independent $k,\xi$** and an early pair. In this application the four identities suffice without an additional dimension assumption.

First eliminate the first pair by X161 or [the opposite amplitude](endpoint.md), and [the independent-tilt extension](projection.md). Assume the second is nonzero. The two polarizations in $(a_{22},b_{22}^{\rm osc})$ have nonzero cosine coefficients and opposite sine ratios. All phases are on the same clock. A finite clock root with $D\xi=In\xi$ works also at denominator two. Use $P=p-x,\ H=1/k,\ d_0=2-4b_{20}+2b_{02}-\mathrm{pp}$. In ordinary calculations abbreviate this oscillator by $(c,d)$. One useful simplification is the **entire change** in three unscaled rows
$$
 \Delta Q=0,\quad \Delta C=-d/2,\quad
 \Delta M=(7nH^4-8H^2Y-2I_2H^2+2n+2xp/n)d+2(p-x)c.
 \tag{1}
$$
See [ordinary.py](ordinary.py), [output](ordinary.txt) and the absence of cubic terms in these rows in [X161](../X161/matrix.md).

## 1. Growing logarithmic speed

For the three-dimensional field use [§1 of the projection argument](projection.md#1-before-the-second-limit). Its fast-spin lemma and the bounded-tilt exclusions up to $2(\lim x)^2+n^2=0$ allow the first pair to vanish. Thus it remains to consider the surface at a $P$ pole. Use [X161's ordinary lift](../X161/growing.md#transfer-of-the-ordinary-pole-tests), with generic initial clock, and [the detailed slopes](../X161/slopes.md). The following are the only changes.

* At divergent tilt and $P\sim y k^a$ with $a>1$ the leading $Q,C$ still solve for $d_0$ and $\lim (p^2+Y^2)/k^2$. Without the first pair the remaining normalized $N$ of [the steep calculation](../X161/slopes.md#steep-speed) is
$$
 -\frac{a^2(1640a^5+7059a^4+10264a^3+6932a^2+2208a+256)}
 {20(4a^2-a-2)}\ne0.
$$
This also gives a single sign test for the scalar part when the first pair is present. In that case the extra summand is proportional to the initial first cosine alone.
* For the remaining three linear-tilt slopes put $z=1/(yk)$, $x\sim P\sim1/z$, $S=\lim zY$. Besides the two $S=0$ determinants of [Lemma 1](../X161/growing.md#remaining-jet-checks), one needs the mixed slope $y^2=-3711/57904$, $S^2=29/(16y^2)-4$. The Riccati, $Q,C$ indicial determinant at exponent $s$ there is proportional to
$$
 s(s+2)(s+3)(143492s^3-2805516s^2+16999595s-32205205).
$$
It has no positive rational root. The calculation uses the same recurrence for normalized $p,Y$ jets as Lemma 1, now initialized by $2,S$. In all three cases the three unknown series $z(x,P,Y)$ have **scalar** coefficients through order two. Indeed the leading values are scalar, the recursion has zero homogeneous kernel at every positive rational exponent through two, and the changes (1) to $Q,C$ have no effect through this order. The possible negative power of $z^4 M$ has been removed identically by $\Pi=0$ as in [the last slope test](../X161/slopes.md#divergent-tilt-and-0a1) ($\Pi=(12(b_{02}-b_{20})-d_0+2)b_{11}+4c_{21}$). Thus the moving part of $[z^2](nz^4 M)$ is exactly $4d(0)$ by (1). It cannot be scalar.
* At bounded tilt and $y^2=-1/4$ use [the fast combination](../X161/growing.md#fast-speed-with-bounded-tilt) through $N_5-8(M_6+A M_5)/5$. Its free coefficients cancel with the first pair zero too. The moving part is $-(n^2c(0)+nA d(0))/50$. It cannot vanish because of the two opposite sine ratios and $n\ne0$.

All other slope tests use bounds on the oscillator terms or identities valid when the first pair is zero. [ordinary.py](ordinary.py) adapts the exact signed and linearized jet routines of [X162](../X162/four.py). The mixed determinant is rational in $S^2$, equivalently conjugate the displayed test in [the output](ordinary.txt).

## 2. Bounded speed, a common scaling below full speed

Use [X161's Lemma 2](../X161/slow.md) for the surface, [projection §§1–3](projection.md#1-before-the-second-limit) for three dimensions. We now have $t,\partial,X,U,T,R,T_*,g$ as there. In both cases we can write
$$
 \partial=t\partial_t+\partial_l+(X-U)H\partial_H ,
 \qquad \partial X=X^2-1+H^4-2HT/n .
$$
Coefficients at each $H$ degree are Laurent-Puiseux in $t$ with polynomial dependence on $l$, constant in $l$ at $H$ degree zero and throughout the surface case. The limits of $(X,U,T)$ at $H=0$ and then $t=0$ are $(1,1-R,T_*)$ with $T_*^2=g$. Write $B$ for the **nonzero amplitude** of the growing polarization, so $(c,d)=(jn^2,-n^2)B t^{-2}+O(t^2)$. In the bounded scaling of [Lemma 2](../X161/slow.md) the changes to $\mathcal C,\mathcal M$ from this part of (1) are
$$
 -B H^3 t^{-2}/2,\qquad
 B t^{-2}\{2nH^2(1-X)(1+U)-8H^3 T-2I_2 H^4+7nH^6\}.       \tag{2}
$$

For all $R<1$ take **$Z=H/t^{2/3}$**, regardless of $R$. Use only Riccati and $\mathcal Q,\mathcal C,\mathcal M$ from here to the end of this section. At a new $Z$ degree $a>0$ and $t$ exponent $s$ the indicial rate is
$$
 S=s+(R-2/3)a,
$$
with $\partial_l$ added on polynomials. At $s\le0$ this rate is nonpositive. By the [linear tests](../X161/matrix.md#linear-tests) there is no homogeneous kernel for any of the three possible $R<1$. This includes the double spin root $1/2$ at $R=1/2$, which is outside this range.

All coefficients are regular in $t$ in the exponent sense, and $X-1=O(t^{2/3})$. Here and below only finitely many $Z$ degrees are needed. Induct in $Z$ degree. At degree zero $X-1=O(t^2)$. The only explicit negative power of $t$ in (2) multiplies $X-1$ of earlier degree, so sources cannot produce negative exponents. Any first negative exponent at a new degree would violate the homogeneous rank, by taking its highest log power. Riccati then gives the stronger bound on $X-1$, since below $2/3$ the pivot $S-2$ is nonzero and every nonlinear term contains an earlier $X-1$ or its Euler derivative. In these inductions a factor of the new degree acting by $Z\partial_Z$ on a degree-zero series gives zero. This also justifies the same comparisons when $R=2/3$.

At $t$ order zero the first change to $(U,T)$ can only be at $Z^3$, by (2) and $[t^{2/3}]X$ starting at $Z^1$ with coefficient $2T_*/(n(2-R))$ by Riccati. For $g\ne0$ the new columns are the two usual absolute variations at $S=3R-2$, and the $B$ source
$$
                 (0,-1/2,-12T_*) .
$$
No logarithmic terms can help, since the homogeneous columns are independent. The determinants from [modes.py](modes.py), [output](modes.txt) are $-58T_*$ at $R=2/3$ and $-3749745 T_*/131072$ at $R=7/16$. Both contradict $B\ne0$.

At $R=1/2,\ g=0$ the equations for $Z^3$ set $[Z^3t^0]U=0$ and $v=[Z^3t^0]T=-2B$ by $-v/4-B/2=0$. Then $[t^{2/3}](X-1)$ begins at $Z^4$ with coefficient $v/n$, since the Riccati rate is zero there. No source occurs at intermediate $Z$ degrees at $t$ order zero. At $Z^6t^0$ the unforced rows $\mathcal Q,\mathcal M$ use a $U$ variation of rate $-1$ and the square of the spin of rate $-1/2$. There is no linear spin column. The former solves for $[Z^6t^0]U=3v^2$ and the latter leaves $2v^2$. Include (2) to obtain
$$
                     2v^2-3Bv-8Bv=30B^2\ne0 .
$$
The jet rule in this check uses $H\partial^iY$ varying by $(-1)^i v$ at $Z^3$, since $S-R=-1$. All sources here are constant in $l$, and the stated $U$ pivots are nonzero.

## 3. Full speed with nonzero limiting spin

At $R=1$ set $Z=H/t$. Use the [zero and first order bounds](projection.md#4-which-indicial-tests-survive-logarithms), which still apply without the first pair, through the lower bound $3/5$. Thus $[t]X=2ZT_*/n$. At $Z^3t$ the same source $(0,-1/2,-12T_*)$ occurs by (2). All unforced explicit terms at rate one have degree one. The determinant of the two homogeneous columns and this source at rate one is
$$
                  -4T_*(2g-1)(3g+2).
$$
When nonzero the highest log test again applies. This leaves $g=1/2,-2/3$.

For the independent tilt, $X_0=1+2ct^2+\cdots$ with $c\ne0$ and no logs at $Z=0$ as in [projection §5](projection.md#5-the-residue-tilt-cannot-move), where $c$ there is the tilt coordinate. The two $\mathcal Q,\mathcal C$ determinants at $Z=0$ have no rational roots below two. At rate two the minors on the three variations in $X,U,T$ from $\mathcal Q,\mathcal C,\mathcal M$ and $\mathcal Q,\mathcal C,\mathcal N$ respectively are
$$
\begin{array}{c|cc}
g&QCM&QCN\\\hline
1/2&2(14d_0+69)&-2(12d_0+59)/5\\
-2/3&2(567d_0-4016)/243&-2(1377d_0-9832)/3645
\end{array}
$$
They never vanish together. The same real-profile argument as in §5 sets $b_{11}=c_{21}=0$ since $g$ is real. This excludes the independent tilt.

On the surface there are no logs, and the rate-two Riccati comparison of [the opposite amplitude argument](endpoint.md) gives $[t]T=T_*[t]U$. Here the homogeneous $\mathcal Q,\mathcal C$ determinants have no positive rational roots below two, so only $1+1$ contributes at rate two. With this restriction on the rate-one variations and no $X$ variation at $Z^3t$, the $\mathcal C$ response is $3T_*$ times the $\mathcal Q$ response. The corresponding sources are $-B/2,0$, impossible.

## 4. Full speed at zero spin

Here the logarithms matter. Allow them even for a surface. At $R=1,g=0$ the zero-order triple is $(1,0,0)$ by [the zero-rate shortcut](projection.md#4-which-indicial-tests-survive-logarithms). Reality gives $b_{11}=c_{21}=0$. No fractional exponent can occur below order two, by the indicial factors $S-2,\ S-3,\ S(S-1)$ and integral explicit exponents. At order one $X_1=U_1=0$ by Riccati and $\mathcal Q$. The $\mathcal C$ row becomes
$$
 -\tfrac14(1+\partial_l)\partial_l T_1+d_0Z/(4n)-BZ^3/2=0 ,
$$
so $T_1=V(Z)+l L(Z)$ with $L=d_0Z/n-2BZ^3$. This already contradicts a log-free solution. In general Riccati gives $\partial_l X_2=-2ZT_1/n$, hence $[l^2]X_2=-ZL/n$.

At order two $\mathcal Q$ gives a polynomial $U_2$ of log degree at most two by its nonzero pivot. In the $l^2$ part, with $x'=-ZL/n$, the unforced leading rows give $[l^2]U_2=d_0x'-L^2$ and, after this solve, $\mathcal M=2d_0x'-4L^2$. The linear spin column vanishes in both rows. These are ordinary highest-coefficient comparisons since $\partial_l$ lowers log degree. The $Z\partial_Z$ term has no contribution on the constant triple and has zero order-one multiplier. Unforced terms with positive $H$ power contribute at most one log. By (2) the remaining $\mathcal M$ term at $l^2$ is $-2nBZ^2x'$. The total is
$$
             -2 Z^2(d_0/n-2BZ^2)(3d_0/n-5BZ^2).
$$
Its $Z^6$ coefficient is $-20B^2\ne0$. This excludes even the independent tilt and completes the extension.

Run the checks from the root

    PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X165 -u swarm/X165/ordinary.py
    PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X165 -u swarm/X165/modes.py

The programs use X162's exporter with four rows only. [modes.py](modes.py) evaluates the variations, pulse sources and two squared spin responses. Its symbol $d$ is $d_0$. Its symbols $B,F$ denote the profile combinations $j b_{11},j c_{21}$, and the amplitude above is called "amp" in its zero-spin tests.
