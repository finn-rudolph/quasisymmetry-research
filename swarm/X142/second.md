# The constructed direction fails the second-order two-trace condition

**Result (CLAIM, written proof, internally checked).** Use precisely the two curves and any integer $n\ge10^{250}$ of [nested.md](nested.md). The simultaneous real meridional kernel at frequency $n$ has dimension one, and at $2n$ it is zero. No smooth vacuum or magnetostatic branch as in [audit.md](audit.md) with smoothly moving tori can have its **first nonaxisymmetric coefficient in the fitted frame supported at $\pm n$ alone**. This includes the case of earlier axisymmetric poloidal fields. The obstruction occurs by order $2k$ if that coefficient occurs at order $k$. It is a test of the particular example, without assuming reflection of the branch. Other first frequencies, mixtures and other geometries require separate analysis.

## The necessary double-frequency equation

Write $h$ for the normalized real kernel element of nested.md. The two kernel assertions will be verified below. The nonaxisymmetric part of the first such coefficient must then, by the reduction in audit.md, be the gradient of $h\sin n\phi$ after a constant angular shift and normalization of the parameter. All coefficients here are ordinary powers of $\epsilon$.

No field coefficient of frequency $2n$ occurs below $2k$. Indeed, induct on the first such frequency at order $j<2k$. In projected force balance the only surviving term is the curl of that coefficient crossed with $B_0$, since two nonaxisymmetric contributions cost at least $2k$, and all earlier coefficients at $2n$ vanish. Thus it is a harmonic gradient by the pressure and period argument of audit.md. Tangency of the two meridional normal graphs, as in that file, excludes $2n$ graph terms before order $j$ too. On each graph expand $d_S F\wedge d_S G=0$ with $F=|B|^2$, $G=BF$. In frequency $2n$ at order $j$, the only term is $d_S F_0\wedge d_S G^{(2n)}_j$. A moving graph gives no extra term since $G_0$ vanishes throughout, while lower-order products cannot supply that frequency. The curves are analytic with $R_s\ne0$ on a dense set. Thus the $2n$ trace of $G_j$ is zero. The homogeneous $2n$ kernel assertion forces this field coefficient to vanish, and tangency then excludes the graph term at that frequency and order as well.

At order $2k$ the only extra product in the projected force balance would come from the two order-$k$ nonaxisymmetric parts. The order-$k$ part is curl free, so that product vanishes. Hence the $2n$ field coefficient is again a harmonic gradient. Denote the sine potential at $2n$ by $g(R,z)\sin 2n\phi$, so $\mathcal L_{2n}g=0$. In the surface wedge identity the only new quadratic term outside the order-$2k$ trace of $G$ would pair the two order-$k$ traces at frequency $n$. The order-$k$ trace of $G$ at $n$ is identically zero. Therefore the pullback of $G$ at order $2k$ must again have zero $2n$ mode. These arguments use derivatives of composed functions, so lower graph corrections are included in the frequency count.

Here is the explicit quadratic term. In ambient coordinates the order-$k$ parts at $n$ of $F,G$ are $2nh R^{-2}\cos n\phi$ and $-2R^{-4}W\sin n\phi$, respectively. The cosine coefficient in $F$ at $2n,2k$ is
\[
 4n g/R^2+n^2h^2/(2R^2)-|\nabla h|^2/2 ,
\]
where gradients of amplitudes are meridional. Applying $B_0$, the order-$k$ perturbation to the order-$k$ strength, and the order-$2k$ field to $F_0$ gives for the ambient sine coefficient of $G$
\[
 -2R^{-4}\big[W_{2n}(g)-nR^2|\nabla h|^2+n h W\big],
 \qquad W_{2n}(g)=Rg_R+4n^2g .
\]
The graph displacement at $n,k$ is $-R^2(\partial_{\bf n}h)\cos n\phi/n$ by tangency. Differentiating the $G$ trace in the normal direction and using $\nabla W=(\partial_{\bf n}W){\bf n}$ on the curves adds $R^{-2}\nabla h\cdot\nabla W/n$ to the sine coefficient. With $W=0$ the two required traces are
\[
 W_{2n}(g)= n R^2|\nabla h|^2 +\frac{R^2}{2n}\nabla h\cdot\nabla W .            \tag{1}
\]
A free axisymmetric graph drift cannot change (1). The following estimates show that no such $g$ exists.

## A uniform comparison on the scaled outer domain

Use $Z=x+iy$, $R=1-\delta x$, $\delta=1/n^2\le10^{-500}$, $Z=F(t)$ as in nested.md. From now on $F$ denotes that polynomial and all gradients are scaled in $x,y$ unless otherwise indicated. We use [certify.py](certify.py) and [certify.txt](certify.txt) for exact rational checks. The domain is reflection invariant in $y$ since $F$ has real coefficients. The kernel element $h$ and $W$ are even, so the regular inner curve fixed by the radial root is invariant too.

Take $a=1$ or $4$. The scaled field and oblique variable at frequency $\sqrt a\,n$ obey
\[
 \Delta v=\delta(v_x/R+a v/R^2),\qquad A=(a v-Rv_x)/\delta ,
 \quad \Delta A= 2a(a-\delta)v/R^2-\delta(A_x/R+a A/R^2).                    \tag{2}
\]
This follows from the same commutator as in audit.md. In (1) take $a=4$, $p=n^2$, $v=g/(n p^2)$ so $A=W_{2n}(g)/(n p^2)$. Each physical gradient in (1) contributes a factor $p$ times a scaled gradient with the $x$ direction reversed. The required data on both curves become
\[
 A=b=R^2\big(|\nabla h|^2+\tfrac{\delta}{2}\nabla h\cdot\nabla W\big) .
\]
For the homogeneous kernel questions take $b=0$. Put $\sigma=1$ in the forced case and $\sigma=0$ otherwise.

For any smooth solution satisfying just the outer condition, define
\[
 U=v-i R v_y/a,\quad u=U(0),\quad
 Q_a=(I-P)(\overline{F(t)}e^{a F(t)}),\quad
 E=P(e^{F(t)+\overline{F(t)}})-e^{F(t)+\overline{F(t)}} ,
\]
where $P$ is harmonic extension from $|t|=1$. We claim that throughout the closed disk
\[
 \big|(A-b)\circ F-\sigma E-\tfrac a2\Re(uQ_a)\big|
 \le10^{-50}(\sigma+|u|).                                                 \tag{3}
\]
The function $b$ in this expression is evaluated by the formula above also in the interior. If $\sigma=u=0$ the field $v$ itself must vanish.

Here are details to keep the comparison valid even for an arbitrarily large homogeneous component added to the second-order solution. Use $X=\sup|U|$, $Y=\sup (|A|+|\nabla A|)$ in the scaled domain. We have $|F|<113$, $|F'|<127$ on the unit disk, and $|F'|>40$. The estimates of nested.md give
\[
 \sup |\nabla(h-\Re e^Z)|<10^{-137},\qquad
 \sup |\nabla W|<10^{123},\qquad \sup |b-\sigma e^{2x}|\le10^{-80}\sigma .
\]
Indeed $\sup|\nabla\Re e^Z|<10^{50}$ and gradients transform with factor $1/|F'|$. The harmonic extension of the outer data for $A$ is bounded with its first derivatives in $t$ by $10^{103}\sigma$. To verify this last estimate, in the radius-2 coefficient norm of nested.md each scaled gradient component is controlled by the star norm divided by 40, by the two chain rules for $\partial_x,\partial_y$. Thus $\|b\circ F-\sigma e^{F(t)+F(s)}\|_2<\sigma$ in the forced case, by the star bounds $10^{116}$ for the limiting $H_0$, $10^{-137}$ for $H-H_0$, $10^{123}$ for $V$ and $\|R-1\|_2<260\delta$. The difference vanishes in the homogeneous case. Projection followed by a first derivative at radius 1 costs at most the radius-2 norm. The radius-1 norm of the exponential itself is at most $e^{226}$, and its two first derivatives together cost at most $254 e^{226}$ there. Projection cannot increase their summed coefficient bound.

For a zero-boundary Poisson equation on the unit disk, a source of supremum norm one gives a solution bounded by $1/4$ and a gradient bounded by 4. The first estimate uses the quadratic barrier, the second follows by integrating the gradient of the disk Green function, bounded by $1/(\pi |t-s|)$ from $|1-\bar s t|\ge |t-s|$. Pulling (2) back multiplies its source by $|F'|^2$. Consequently
\[
 Y\le 10^{103}\sigma+5\cdot127^2(40X+10\delta Y)
 \ \Longrightarrow\ Y\le10^{104}\sigma+10^7 X .                         \tag{4}
\]

For the other estimate, differentiate (2) to get
\[
 U_x=\frac aR U+i\delta v_y/a-\delta A/R+i\delta A_y/a,\qquad
 U_y=\frac{ia}R U-i\delta(a+\delta)A/(aR)-i\delta A_x/a .
\]
For example $v_{yy}=-a^2v/R^2+\delta(a+\delta)A/R^2+\delta A_x/R$. Hence the differential $dU-aU\,dZ$ has norm at most $2000\delta(X+Y)$. Integrate from $0$ along $F(\tau t)$, $0\le\tau\le1$, of length at most 127. Variation of constants and $e^{508}<10^{221}$ give
\[
 \sup |U-u e^{aZ}|\le10^{227}\delta (X+Y),\qquad
 X\le 10^{197}|u|+10^{-273}(X+Y).
\]
Using (4), $X\le10^{198}(\sigma+|u|)$, $Y\le10^{206}(\sigma+|u|)$. This proves the zero assertion if $\sigma=u=0$, and in general
$\sup |v-\Re(u e^{aZ})|\le10^{-66}(\sigma+|u|)$.
Finally $\Delta\Re(\bar Z u e^{aZ})=4a\Re(u e^{aZ})$. Thus the comparison function $\sigma P(e^{F+\bar F})+(a/2)\Re(uQ_a)$ has boundary data $\sigma e^{2x}$ and scaled Laplacian $2a^2\Re(u e^{aZ})$. Subtract it from $A$. The source difference in (2) has supremum norm below $10^{-63}(\sigma+|u|)$ by the preceding estimates. The factor $127^2/4$ from the Dirichlet bound and the two errors in $b$ give (3). No analytic continuation of the unknown second-order coefficient across the outer circle is used.

## Checks on the small oval

Put $c_j=[t^j]e^{aF(t)}$. Up to degree one,
\[
 Q_a=-\sum_{j=1}^4 f_j c_j
       -\sum_{j=1}^4(f_j c_{j+1} t+ f_{j+1}c_j\bar t)+O(|t|^2).
\]
The radius-$1/100$ norm of $Q_a$ is at most $(2+10^7)e^8<4\cdot10^{10}$ as in nested.md. For $|t|\le2\cdot10^{-20}$ the omitted terms are below $2\cdot10^{-25}$ in modulus and their first directional derivatives below $10^{-4}$, by summing with the ratio $|t|/(1/100)$. The rational checks in certify.py therefore imply
* $-\sum f_j c_j$ at $a=4$ is between $7\cdot10^6$ and $8\cdot10^6$. On the real segment $|t|\le2\cdot10^{-20}$ the function $Q_4$ is real, is between $6\cdot10^6$ and $9\cdot10^6$, and has derivative above $4\cdot10^8$.
* On the positive imaginary segment $t=i r$ in the oval's radial range, $|\Im Q_4|\ge4\cdot10^8 r$ and $|\Im Q_1|\ge300 r$, by the sums $\sum (f_j c_{j+1}-f_{j+1}c_j)$ and the derivative bound.

Split any solution into even and odd parts in $y$. In the homogeneous case $u$ is purely imaginary for an odd solution, real for an even solution. Evaluating (3) at the imaginary-axis point of the inner curve forces $u=0$ for either odd homogeneous solution if $A=0$ on that curve. A real-axis point likewise forces $u=0$ for an even homogeneous solution at $a=4$. In each case (4) and the bound on $X$ give $v=0$. At $a=1$ any even homogeneous solution is fixed by its central value by the same bounds. Existence of the normalized one is already proved. This verifies both kernel assertions for all smooth solutions.

In the forced case it suffices to take the even part since $b$ is even. Thus $u$ is real. Write $P_0=P(e^{F+\bar F})(0)\ge1+100^2$ by Parseval for $e^F$. On the small real segment the positive harmonic extension differs from $P_0$ by at most $10^{-18}P_0$ and has derivative bounded by $3P_0$, e.g. by differentiating the unit disk Poisson kernel at these radii. Since $e^{2F(t)}$ there is below 2 with derivative below 300,
\[
 0.9 P_0<E(t)<1.1P_0,\qquad |E'(t)|\le4P_0 .
\]
It follows that
\[
 \left(\frac{E}{Q_4}\right)'(t)<
 -10^{-6}P_0
\]
by the preceding bounds on $Q_4,Q_4'$. Take the real-axis points $t_-<0<t_+$ of the inner curve, at least $10^{-20}$ apart. If (1) held, (3) at either point would imply $|u|<P_0$ and
\[
 \left|\frac{E(t_\pm)}{Q_4(t_\pm)}+2u\right|<10^{-54}P_0 .
\]
Their left-hand expressions before taking absolute values differ by at least $10^{-26}P_0$. This contradiction proves the double-frequency obstruction.
