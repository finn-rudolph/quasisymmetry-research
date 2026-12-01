# Isolation of the circle and global rigidity from hyperbolic dilation

For $a_F=a_G=0$ with arbitrary $d_{FG},d_{GG}$, the global question remains open. Every closed solution has $a_{FFF}=0$. The real part of $\hat P$ gives a second first integral, (10). Center $m$ by $\oint m\kappa^2\,ds=0$, put $\rho^2=\oint|\mu|^2\kappa^2\,ds/\oint\kappa^2\,ds$, and let $D_0^2=d_{FG}^2+\rho^2d_{GG}^2$ in these coordinates. When $D_0>0$, the two integrals give an explicit primitive of the dilation moment,
\[
 \frac m u=\frac{(d_{GG}T-d_{FG}S')'}{D_0^2}.
\]
They imply two rigidity results that allow stops of the hyperbolic curve and require no assumed derivative bounds.

- At bounded curvature ratio $\max\kappa^2/\min\kappa^2$, sufficiently small $L^3D_0/\min\kappa^2$ forces a circle. In particular, at bounded $L^2E$, sufficiently small $L^5D_0$ suffices.
- At bounded $L^5D_0$, sufficiently small $L^2\operatorname{osc}(\kappa^2)$ forces a circle, with no bound on energy or mean curvature.

For arbitrary forcing, every solution whose hyperbolic image contains an open arc lying on an algebraic plane curve is a circle. More generally this holds whenever $w=\kappa^2$ and $w^\prime$ satisfy any polynomial relation. This includes algebraic dependence of torsion on $w$ and squared curvature algebraic in the arclength exponential or in elliptic functions. Equations (13)–(14) bound the dilation integral. I have no estimate that excludes every remaining loop.

For the original first target with general parameters, known result 3 of the brief gives an affirmative answer with $k=11$ for every $N$ and $M$, via the derivative estimate below. This conclusion inherits the “proved in outline” status of that input. The previously established global classes consist of circles under the following hypotheses.

- $a_F=a_G=d_{FG}=d_{GG}=0$, including all seven constants zero.
- Curves of constant curvature, and loops for which $m$ is a smooth function of $u$ (including every planar curve). Both conclusions use only the first equation.
- Loops whose image in the upper half-plane lies on a hyperbolic geodesic.
- Curves with constant hyperbolic speed $2|p|$.
- Curves with the mirror symmetry that makes $\kappa$ even and $\tau$ odd about the same point of the arclength circle.

## A periodic derivative estimate

Fix $L=2\pi N$. Work first on the larger set where $1/2\le\kappa\le 2$, $\|\kappa-1\|_{C^{11}}+\|\tau\|_{C^{11}}\le1$, and $m$ and the constants have the stated bounds. All constants in the estimates below can be chosen uniformly on this set. The relation $m'=2u\operatorname{Im}p$ gives the required derivative bounds on $m$.

The essential feature of $\hat P$ is that its pure third-order term is $2u p'''$ and its only fourth-order term is $8u^2\bar p\,p^{(4)}$. In fact, after removing $2u p'''$ and the terms independent of the jets of $p$, every monomial contains a factor $p^{(j)}$ or $\overline{p^{(j)}}$ with $0\le j\le2$. Divide by $2u$ and take one such factor out of each monomial. Along the solution this gives
\[
p'''= f(u,m)+\sum_{j=0}^2\big(b_j(s)p^{(j)}+c_j(s)\overline{p^{(j)}}\big).
\tag{1}
\]
Here $f$ is smooth for $u>0$ and also depends on the seven constants. The coefficients $b_j,c_j$ are functions of $u,m$ and the jets of $p$ through order four, with denominators at most powers of $u$. In particular they have uniformly bounded $C^6$ norms, since $p=\kappa'/\kappa+i\tau$ is bounded in $C^{10}$. The fourth-order term contributes a coefficient $-4u p^{(4)}$ to $c_0$.

The inhomogeneity has derivative
\[
\frac{d}{ds} f(u,m)=-2u f_u\operatorname{Re}p+2u f_m\operatorname{Im}p.
\]
The coefficients on the right are bounded in $C^5$. Consequently, differentiating (1) six times and using the product rule gives
\[
\|p^{(9)}\|_{L^2}\le C\|p\|_{H^8}.
\tag{2}
\]
This is an estimate around the whole closed loop. To close it, periodic integration by parts gives $D_j^2\le D_{j-1}D_{j+1}$ for $1\le j<9$, where $D_j=\|p^{(j)}\|_{L^2}$. Thus $D_j\le D_0^{1-j/9}D_9^{j/9}$ for $0<j<9$ (a zero derivative yields a constant periodic function). If $D_9>D_0>0$, (2) now gives $D_9\le C' D_0^{1/9}D_9^{8/9}$. Including the other cases, we obtain
\[
\|p\|_{H^9}\le C''\|p\|_{L^2}.
\tag{3}
\]

Since $\kappa'=\kappa\operatorname{Re}p$ and $\tau=\operatorname{Im}p$, Poincaré's inequality and the uniform $C^8$ bound on $\kappa$ give
\[
\|\kappa-\langle\kappa\rangle\|_{H^9}+\|\tau\|_{H^9}
\le C\|p\|_{H^9}
\le C\|p\|_{L^2}
\le \Lambda\big(\|\kappa-\langle\kappa\rangle\|_{H^8}+\|\tau\|_{H^8}\big).
\]
Here $\Lambda$ depends only on $N,M$. Fix it first. Smallness in $C^{11}$ makes both the mean curvature error and the $H^8$ size arbitrarily small at fixed $L$. Applying known result 3 in the brief with this $\Lambda$ proves the first target.

## Height and the first integral

Write $p=x+iy$, $h=I$, and $E=|p|^2+\kappa^2/4$. Since $(\kappa^2/4)'=x/(2u)$, the first equation says
\[
E'
=\frac{h+a_F m+\tfrac12 a_G(m^2+u^2)}{u}.
\tag{4}
\]
When $a_F=a_G=0$, integration around the loop gives $h\oint ds/u=0$, so $E$ is constant. The same conclusion holds for $a_G=0$ and constant $m$, with $h+a_Fm=0$.

More generally suppose the image of $\mu$ lies in a smooth graph $m=f(u)$. Take $r$ to be signed hyperbolic arclength along this graph, increasing with $u$, so $dr/du=\sqrt{1+f'(u)^2}/u>0$. The height potential $w(r)=1/u(r)$ has $w_r<0$. Along the loop $4E=(r')^2+w(r)$, and the right side of (4) is a function of $r$ alone. Multiply by $r'$ and integrate. The primitive of that function is periodic along the loop, and the kinetic term integrates to zero as well. Explicitly,
\[
 0=4\oint E'r'\,ds
 =\oint \left(\tfrac23((r')^3)' + w_r(r')^2\right)\,ds .
\]
Thus $r'\equiv0$. This includes every planar curve in the problem, for which $m$ is constant. In each case constant $\mu$ gives constant curvature and zero torsion, hence a circle, allowing multiple coverings.

There is also rigidity if $u$ is constant. In that case $y=m'/(2u)$, and (4) gives $m'm''=2u P(m)$ for a polynomial $P(m)=h+a_Fm+a_G(m^2+u^2)/2$. Multiplication by $m'$ and integration give $(m')^3=6u\int^m P(t)\,dt+c$. Thus the signed velocity $m'$ is a single-valued function of $m$. A nonconstant periodic function cannot have this property. If $m'$ is positive at one point, it is positive at every crossing of that level. The return from above the level to below it requires a crossing with nonpositive derivative. The same argument applies with signs reversed. Hence $m$ is constant and $p=0$.

## A second first integral when $a_G=0$

Put $w=\kappa^2$, $y=\tau$, $R=|p|^2$, $Z=\operatorname{Im}(\bar p p')$, and set
\[
 S=Z+(E+R)y,\qquad V=I+a_Fm.
\]
For $a_G=0$, the first equation is $E'=wV$. Subject to this equation, the imaginary part of the polynomial is a total derivative.
\[
\begin{split}
 w\operatorname{Im}\hat P&=8J',\\
 J&=u S''-3V(y'+2xy)+a_Fu\left(3x'+\frac{x^2-11y^2}{2}\right)
       +d_{FG}m+\tfrac12d_{GG}|\mu|^2.
\end{split}
\tag{5}
\]
In particular $J$ is constant on solutions. One can verify the identity without division by any derivative. In the polynomial as printed, set $a_G=0$, write $p=x+iy$, and use $w'=2xw$, $m'=2y/w$. For any constant $I$, put $H=E'-wV$. Direct collection of the imaginary terms gives
\[
 w\operatorname{Im}\hat P-8J'
 =u\left[-16yH''+32(xy-y')H'+(16Z-24y'')H\right].
\]
The exact check in [check.py](check.py) performs these operations on the polynomial read from the brief. Its command is

```sh
~/Code/lanes/.venv/bin/python check.py
```

## Hyperbolic dilation rules out a closed trajectory

Suppose $a_F=a_G=d_{FG}=d_{GG}=0$. By (4), $I=0$ and $E$ is constant. By (5), $S''=Jw$ with $J$ constant. Integration and $w>0$ give $J=0$, and periodicity once more gives $S'=0$.

Equip the upper half-plane with the metric $g=(dm^2+du^2)/u^2$ and its usual orientation. Let $v=\mu'$, let $\nabla_s$ denote covariant differentiation, and let $\mathcal J$ denote rotation by $+\pi/2$. The horizontal translation field $K=\partial_m$ and dilation field $D=m\partial_m+u\partial_u$ are Killing fields. The two constants of the motion have the geometric expressions
\[
 E=\tfrac14\big(|v|_g^2+w\big),\qquad
 S=\tfrac14 g(\mathcal J v,\nabla_s v)+\tfrac18 g(K,v).
\tag{6}
\]
Indeed, in the oriented frame $(u\partial_m,u\partial_u)$, $v$ has complex component $-2ip$ and covariant differentiation of a component is $d/ds+2iy$. Thus $g(\mathcal J v,\nabla_s v)=4(Z+2Ry)$ and $g(K,v)=2wy$, which gives (6).

On a regular arc, constancy of $E$ gives a real function $b$ such that
\[
 \nabla_s v=-\tfrac12\nabla w+b\mathcal J v.
\tag{7}
\]
The potential $w=1/u$ satisfies $\nabla w=-\partial_u$ and $g(K,\mathcal J v)=w'$. Substitution in (6) gives $S=Rb+g(K,v)/4$. Since $K$ is Killing and $K w=0$, equation (7) gives $(g(K,v))'=b w'$. Also $R'=-w'/4$. Consequently
\[
 S'=R b'.
\]
The magnetic coefficient $b$ is therefore constant on every regular arc.

If the loop is nonconstant, these arcwise constants agree. At an endpoint of a regular arc, $v=0$ and (7) gives $\nabla_s v=-\nabla w/2\ne0$ by continuity. Each such endpoint is isolated. An accumulation point of such endpoints would have $v=0$ and $\nabla_s v=-\nabla w/2\ne0$ as well, which precludes accumulation. There are therefore finitely many endpoints, and the regular arcs, if they have endpoints, meet at isolated zeros around the loop. Differentiating (7) along either adjacent arc gives $\nabla_s^2 v=b\mathcal J\nabla_s v$ at their shared endpoint. Smoothness fixes the same $b$ on both sides. We now have (7) everywhere with one constant $b$.

Finally $D w=-w$ and $g(D,\mathcal J v)=(m/u)'$. Pairing (7) with the Killing field $D$ gives the drift identity
\[
 \frac{d}{ds}\left(g(D,v)-b\,\frac{m}{u}\right)=\frac{w}{2}>0.
\tag{8}
\]
This contradicts periodicity. Hence $v\equiv0$, or equivalently $p\equiv0$, and the space curve is a circle. This argument includes all seven constants zero. A helix evades (8) precisely because its primitive $m$ is nonperiodic.

## Mirror symmetry

Assume, after shifting the arclength origin, that $\kappa(-s)=\kappa(s)$ and $\tau(-s)=-\tau(s)$. This is the mirror class, which includes an axis carried from $s$ to $-s$ by an orientation-reversing Euclidean isometry. A stellarator symmetry uses a proper rotation and gives even $\kappa$ and even $\tau$. The functions $u,m,E$ are even, so (4) makes $E'$ both odd and even. Thus $E$ is constant and
\[
 I+a_Fm+\tfrac12a_G|\mu|^2=0.
\tag{9}
\]
If $a_G=0$ and $a_F\ne0$, $m$ is constant and the planar result applies. If both vanish, then (5) says $uS''+d_{FG}m+d_{GG}|\mu|^2/2$ is constant. Here $p$ and $S$ are odd, so taking the odd part gives $S''=0$. The argument (6)–(8) for constant $E,S$ again gives a circle.

Suppose $a_G\ne0$. Equation (9) confines $\mu$ to a hyperbolic geodesic, the semicircle with center $c=-a_F/a_G$ and some radius $r>0$. Its signed hyperbolic arclength $t$ can be chosen so that
\[
 m=c+r\tanh t,\qquad u=r\,\operatorname{sech}t,\qquad
 4E=(t')^2+\frac{\cosh t}{r}.
\]
On any regular arc, $t''=-\sinh t/(2r)$. As the path lies on a geodesic, the signed area term in (6) vanishes, giving $S=g(K,v)/8=t'/(8r)$. Write $P_0$ for the polynomial with all constants zero. Constancy of $E$ allows us to apply (5) to $P_0$ with $V=0$, giving on the arc
\[
 w\operatorname{Im}P_0=(8uS'')'=\frac{\sinh t}{4r^2}.
\]

In $w\operatorname{Im}\hat P$, the jet-dependent terms involving the constants are odd under the reflection. This follows by sending each jet of order $j$ to $(-1)^{j+1}$ times itself. The jet-free imaginary terms are even. Consequently the even part of $w\operatorname{Im}\hat P=0$ reads
\[
 0=\frac{\sinh t}{4r^2}
 +4a_G\big[a_{FF}-2a_F\eta+a_F(3m^2-u^2)+2a_G m|\mu|^2\big].
\]
Use $|\mu|^2=2cm+r^2-c^2$ and $a_F=-a_Gc$. Up to an additive constant the right side becomes
\[
 \frac{\sinh t}{4r^2}+8a_G^2 r^3\tanh t.
\]
This function is strictly increasing in $t$. It cannot vanish up to a constant on any regular arc, so $\mu$ is constant.

It follows that no nonconstant solution can run along any hyperbolic geodesic. Vertical geodesics give the planar case. On a semicircle use $m=c+r\tanh t$, $u=r\operatorname{sech}t$ as above. The numerator on the right of (4) is affine in $m$, because $|\mu|^2=2cm+r^2-c^2$. It vanishes at both extrema of $t$, where $v=0$ and $E'=0$. For a nonconstant loop these are different values of $m$, so $E$ is constant. The energy equation gives $t''=-\sinh t/(2r)$ wherever $t'\ne0$. At an endpoint of such an arc, $\cosh t=4Er>1$ (somewhere $t'\ne0$), so $t''\ne0$ by continuity. These endpoints are isolated with no accumulation, by the same argument as for (7), and the scalar ODE holds everywhere. Uniqueness for this smooth ODE makes $t$ even about a turning point, so the reflection result applies.

## Constant hyperbolic speed

Assume $R=Q$ is constant and positive. Then (4) gives $x=2I+2a_Fm+a_G|\mu|^2$. At an extremum of $m$ we have $y=0$, $x^2=Q$ and $x'=0$ by constancy of $R$. Differentiating the formula for $x$ there gives $0=-4a_Gu^2x$. Thus $a_G=0$. Also $a_F\ne0$, since otherwise $x$ would be constant and periodicity of $u$ would force $x=0$, leaving $m'=2uy$ of fixed nonzero sign.

Put $\beta=-2a_F$. Then $x=-\beta(m-m_0)$ for a constant $m_0$, and $x'=-2\beta u y$. Since $x^2+y^2=Q$, this gives $y'=2\beta u x$ wherever $y\ne0$. At a boundary point of this set the same derivative formula gives $y'\ne0$, so the zeros are isolated and the formula holds everywhere. (The case $y\equiv0$ is planar.) Consequently
\[
 y=c-\beta u,\qquad p'=2i\beta u p
\]
for a constant $c$. The direction of $p$ makes full turns, as its angular velocity has fixed nonzero sign and $p$ is periodic. Thus $\mu$ traverses a Euclidean circle in the upper half-plane and $c^2>Q$.

The flux (5) fixes the two $d$'s. Indeed $V=x/2$, $S=2Qc+wy/4$, and substitution of $x',y'$ from above gives
\[
 J=\text{constant}+(2c^2+Q/4)y+d_{FG}m+\tfrac12d_{GG}|\mu|^2.
\]
Its coefficients of $x$ and $y$ must both vanish on the circle, hence
\[
 d_{FG}=-m_0d_{GG},\qquad d_{GG}=\frac{\beta^2}{c}(2c^2+Q/4).
\]
Now take the mean of $\operatorname{Re}\hat P$ at the two points with the same $y$. It is a polynomial $q(y)$, since the jets are obtained from $x+iy$ by the derivation $2(c-y)(x\partial_y-y\partial_x)$, and averaging replaces $x^{2j}$ by $(Q-y^2)^j$ and kills odd powers. It must vanish identically. The same script verifies the two coefficients needed below.
\[
 [y^4]q=-\frac{192}{\beta^2}(c\beta-2c^2Q+Q^2),\qquad
 [y^2]q\big|_{\beta=Q(2c^2-Q)/c}=
 \frac{2(32c^4-38c^2Q+7Q^2)}{Q(2c^2-Q)}.
\]
The first fixes $\beta$ to the indicated value. The second is strictly positive, since its numerator inside parentheses equals $Q^2+26Q(c^2-Q)+32(c^2-Q)^2$. This contradiction excludes every positive constant speed. Zero speed gives a circle.

## The real equation when $a_F=a_G=0$

Write $d=d_{FG}$, $g_0=d_{GG}$, $f=a_{FFF}$, and $q=m^2+u^2$. The imaginary equation gives $S''=w(c-dm-g_0q/2)$ for a real constant $c$. Define two globally smooth quantities
\[
 H=2E^2+\frac{w^2}{16}-\frac14|\nabla_s v|_g^2,\qquad
 T=uH-mS'.
\]
Then every periodic solution satisfies $a_{FFF}=0$, and the two polynomial equations, subject to constant $E$, have the first integrals
\[
 \boxed{\quad S''=w(c-dm-g_0q/2),\qquad T'=w(k+2cm-dq/2) .\quad}
\tag{10}
\]
Here $k$ is a second real constant. Conversely, for $f=0$, (10) and constant $E$ imply both polynomial equations.

To verify the real identity, on a regular arc (7) gives
\[
 x'=(2y-b)y-w/4,\qquad y'=(b-2y)x,\qquad
 S=Rb+wy/2,\qquad H=2E^2-bS.
\]
The last formula also follows from
$|p'+2iyp|^2=w^2/16+bS$. Set $e=S''-w(c-dm-g_0q/2)$ and $K=uT'-2cm+dq/2$. Direct differentiation gives
\[
 \frac{\operatorname{Re}\hat P}{8}
   =\frac f2+(K+um e)'-6u^2ye.
\tag{11}
\]
The exact polynomial check uses only the four displayed substitutions, $w'=2xw$, and $m'=2uy$. The command can be run from this directory.

```sh
~/Code/lanes/.venv/bin/python check_real.py
```

All quantities in (11) have smooth definitions at $v=0$. The identity holds on open stationary arcs by direct substitution, and extends to their boundaries and all other zeros by continuity. Now $e=0$ by the imaginary equation, so $K'=-f/2$. Integrating gives $f=0$ and then $K=k$. Reversing the calculation proves the converse. In particular this argument for (10) requires no global regularity assumption on the moving loop.

The constants in (10) have a useful normalization. Translate $m$, with the corresponding change of $d$, so that $\oint mw\,ds=0$, and put $\rho^2=\oint qw\,ds/\oint w\,ds>0$. Integrating (10) gives $c=g_0\rho^2/2$ and $k=d\rho^2/2$. Thus
\[
 \begin{pmatrix} S''\\ T'\end{pmatrix}
 =\begin{pmatrix}-d&-g_0\\g_0\rho^2&-d\end{pmatrix}
 \begin{pmatrix}mw\\(q-\rho^2)w/2\end{pmatrix}.
\tag{12}
\]
When $(d,g_0)\ne(0,0)$, the dilation moment therefore has the primitive $(g_0 T-d S')/(d^2+g_0^2\rho^2)$. On a regular loop the three integrated Killing identities from the question now give
\[
 \oint b' S''\,ds=-\frac d2\oint w\,ds,\qquad
 \oint b' T'\,ds=\frac{g_0\rho^2}{2}\oint w\,ds .
\tag{13}
\]
In particular $d=\oint w'(b')^2\,ds/(4\oint w\,ds)$, because $S'=Rb'$ and $R'=-w'/4$.

### A bound on the dilation integral

In the centered coordinates of (12), set $X=mw$ and $Y=(q-\rho^2)w/(2\rho)$. For a nonconstant regular loop let $D_0=(d^2+g_0^2\rho^2)^{1/2}$. Periodicity gives $\oint S'\,ds=0$. By the sharp periodic Poincaré inequality and (12),
\[
 \|S'\|_2\le\frac{L}{2\pi}\|S''\|_2
 \le\frac{L D_0}{2\pi}\left(\int(X^2+Y^2)\,ds\right)^{1/2}.
\]
Thus the dilation identity imposes
\[
 \frac12\oint w\,ds
 =\oint S'\left(\frac{X}{R}-\left\langle\frac{X}{R}\right\rangle\right)ds
 \le\frac{L D_0}{2\pi}
 \left\|\frac{X}{R}-\left\langle\frac{X}{R}\right\rangle\right\|_2
 \left(\int (X^2+Y^2)\,ds\right)^{1/2}.
\tag{14}
\]
Here the brackets are ordinary arclength means. In particular, on a class with fixed length, $u,1/u,|m|$ bounded and $R$ bounded below by a positive number, (14) excludes a whole neighborhood of $(d,g_0)=(0,0)$. The denominator involving $R$ limits the estimate at a stop of $\mu$.

There is also an exact test for a candidate loop when the two forcing constants are free. For a centered nonconstant loop of constant $E$ put $Z_0=X+iY$, $U_0=S''+iT'/\rho$. Equation (12) says $U_0=(-d+i\rho g_0)Z_0$. Hence by (10) the full equations for some $d,g_0$ and $f=0$ are equivalent to the single equality
\[
 \left(\int |Z_0|^2\right)\left(\int |U_0|^2\right)
   -\left|\int U_0\overline{Z_0}\right|^2=0 .
\]
Indeed equality in Cauchy–Schwarz gives the constant multiplier $(\int U_0\overline{Z_0})/(\int|Z_0|^2)$, which determines both real constants. This criterion also holds at stops.

### What can happen at a stop

The two integrals determine the first two jets of $p$ at a stop of a nonconstant solution. Put $\Phi=S''$, $\Psi=T'$. At a stop $s_0$, we have $\Phi(s_0)\ne0$. With all quantities evaluated there, put $h=2E(\Psi+m\Phi)/\Phi$. Then
\[
 p'=-E\,\frac{h^2+ih}{1+h^2},\qquad
 p''=\frac{\Phi}{E}\,[3h+i(1-2h^2)] .
\]
In fact $h\ne0$, and every stop is an ordinary semicubical cusp of $\mu$.

Indeed, $w=4E$ at a stop, so $u$ has its global minimum there. For a nonconstant loop, $\rho^2>u(s_0)^2$ by the weighted mean defining $\rho$ and the centering of $m$. The pair $(\Phi,\Psi)$ cannot vanish there. Otherwise (12), with nonzero forcing by (8), would give $m=0$, $u=\rho$. Write $p'=A+iB$, $p''=C+iD$. Differentiating the energy twice and three times gives
\[
 A(A+E)+B^2=0,\qquad (3A+E)C+3BD=0.
\]
The smooth definitions of $S,H,T$ give $\Phi=(A+E)D-BC$ and $\Psi+m\Phi=uH'=C/6$, where the last equality uses the second jet relation. If $A=-E$, these equations would give $B=C=\Phi=\Psi=0$. Thus $A+E>0$. Combining the equations yields $E(A+E)C+3B\Phi=0$, so $\Phi=0$ would again give $C=\Psi=0$. Substitution of the stated $h$ now gives the displayed jets.

To exclude $h=0$, suppose $p'=0$. At the stop, all first derivatives of $m,u,\Phi,\Psi$ vanish, because $\Phi,\Psi$ are functions of position by (10). We also have $m''=u''=0$. Differentiating $T=uH-mS'$ twice therefore yields $0=T''=uH''$. But $w'=w''=0$ and $H=2E^2+w^2/16-|p'+2iyp|^2$ give $H''=-2|p''|^2$. This contradicts $p''=i\Phi/E\ne0$. Hence $h\ne0$, and the displayed jets give $\operatorname{Im}(\overline{p'}p'')=2h^2\Phi\ne0$. Since $\mu'=-2iup$ and $u'=0$ at the stop, $\mu''$ and $\mu'''$ are linearly independent there. This is the ordinary cusp criterion. Thus all stops are isolated and cannot lie on a smooth embedded image curve. The magnetic field has a simple pole at each one, since in local time $t=s-s_0$ we have $Rb=S-wy/2=-EBt+O(t^2)$ and $B\ne0$. In particular a nonconstant stellarator-symmetric solution cannot stop at a symmetry section, where even torsion gives $B=y'=0$.

In fact all these smooth solutions are real analytic, including at their stops. On $R>0$ the frame equations, $w'=2xw$, $m'=2uy$, $S'=a$ and $a'=\Phi$ form an analytic first-order system after setting $b=(S-wy/2)/R$. At a stop take $t=s-s_0$, $p=tP_1$, $S=tQ_1$ and $Y_1=\operatorname{Im}P_1$. The smooth functions $P_1,Q_1$ satisfy $P_1(0)\ne0$ by the cusp result. Write $B_1=(Q_1-wY_1/2)/|P_1|^2$. The equations become
\[
\begin{split}
 tP_1'&=-P_1+iB_1P_1-2it^2Y_1P_1-w/4,\qquad tQ_1'=a-Q_1,\\
 tw'&=2t^2w\operatorname{Re}P_1,\qquad tm'=2t^2uY_1,\qquad ta'=t\Phi .
\end{split}
\]
In real components this is $tU'=F(t,U)$ with $F$ analytic near the initial value.

For completeness a smooth solution of such a regular singular system is analytic. Put $A=F_U(0,U(0))$, take an integer $N>\|A\|+1$ and let $U_N$ be the degree $N$ Taylor polynomial of the given solution. Its residual is $O(t^{N+1})$. Substitution of $U=U_N+t^N V$ gives $tV'=(A-NI)V+tG(t,V)$ with $G$ analytic and $V(0)=0$. The bounded solution satisfies
\[
 V(t)=t\int_0^1 r^{NI-A}G(rt,V(rt))\,dr .
\]
Indeed $\|r^{NI-A}\|\le r^{N-\|A\|}$ handles the boundary term at zero. On a small complex disk the right side is a contraction on a closed ball of bounded holomorphic functions by the factor $t$ and a uniform local Lipschitz bound for $G$. It has the same uniqueness property on the real interval. The given smooth solution therefore agrees with the analytic one.

### Two uniform rigidity results, including stops

**Theorem.** Suppose $a_F=a_G=0$ and fix $A<\infty$. Use the centered forcing size $D_0=(d^2+g_0^2\rho^2)^{1/2}$. Among closed solutions with $L^2E\le A$ the following hold.

1. There exists $\delta(A)>0$ such that $L^5D_0<\delta(A)$ forces a circle.
2. For each $B<\infty$ there exists $\delta(A,B)>0$ such that $L^5D_0\le B$ and $L^2\operatorname{osc}(\kappa^2)<\delta(A,B)$ force a circle.

Both statements allow zeros of $p$. The second uses only the oscillation of squared curvature as a smallness hypothesis and is independent of known result 3.

By similarity take $L=1$. The energy becomes $L^2E$ and the forcing size becomes $L^5D_0$, since $w,p,m$ become $L^2w,Lp,m/L^2$ and $d,g_0$ become $L^5d,L^7g_0$. We can work throughout with $D_0\le B$. There are uniform positive lower and upper bounds for $w$. Indeed $w\le4E\le4A$, and $\oint\gamma'\,ds=0$ gives $\int w\,ds\ge4\pi^2$ by the periodic Poincaré inequality applied to the unit tangent. The bound $|(\log w)'|\le2\sqrt A$ then gives the lower bound. Constants below may depend on $A,B$.

Write $a=S'$, $\epsilon=\max|p|$, and consider only noncircles, so $\epsilon>0$. Centering, $m'=2uy$ and $w'=2xw$ give $\|m\|_\infty=O(\epsilon)$ and $\operatorname{osc}u=O(\epsilon)$. Thus $\rho$ is bounded above and below, and $X,Y=O(\epsilon)$. By (12) and periodicity,
\[
 |a|+|a'|+|T'|+|T-\langle T\rangle|=O(D_0\epsilon).
\tag{15}
\]
We will also use the global algebraic identity
\[
 S^2-\tfrac12 wyS=R(2E^2-H),
\tag{16}
\]
which follows on regular arcs from $S=Rb+wy/2$ and $H=2E^2-bS$, and holds at rest by the smooth definitions.

**Compactness at bounded forcing.** We claim that $H$ and $p'$ are uniformly bounded. The means $\langle T\rangle$ are bounded above by $H\le 2E^2+w^2/16$ and $T=uH-ma$. Suppose $t=-\langle T\rangle\to+\infty$ along a sequence. By $H=w(T+ma)$ and (15), $2E^2-H$ lies between fixed positive multiples of $t$. Dividing (16) by $R$ and using $|y|\le\sqrt R$ gives $|S|\asymp\sqrt{Rt}$, also valid at $R=0$. Since $\operatorname{osc} S=O(\epsilon)$ by (15), evaluation at $R=\epsilon^2$ gives $|S|\asymp\epsilon\sqrt t$ throughout the loop. Consequently $R\asymp\epsilon^2$ and the loop is regular. We have
\[
 |b|=|(2E^2-H)/S|\asymp\sqrt t/\epsilon,\qquad
 |b'|=|a/R|=O(1/\epsilon),\qquad |p'|=O(\sqrt t)
\]
by the smooth formula for $H$. In particular $h=b-2y$ satisfies $|h|\asymp\sqrt t/\epsilon$. The frame equation $p'=ihp-w/4$ gives, on any subinterval,
\[
 \int u p\,ds=\left[\frac{up}{ih}\right]-\int p\left(\frac{u}{ih}\right)'ds+\int\frac{ds}{4ih}.
\tag{17}
\]
Here $|h'|=O(1/\epsilon+\sqrt t)$, $|u'|=O(\epsilon)$ and $\epsilon\le\sqrt A$. Each term is $O(\epsilon/\sqrt t)$. Since $\mu'=-2iup$, its Euclidean diameter $\ell$ is $O(\epsilon/\sqrt t)$. Centering sharpens the bounds on $X,Y$ to $O(\ell)$, using that $0$ belongs to the range of $m$ and $\rho^2$ belongs to the range of $q$. Formula (14) and $R\asymp\epsilon^2$ would then give $\int w/2=O(D_0\ell^2/\epsilon^2)=O(1/t)$, a contradiction. Thus $\langle T\rangle$ is bounded on both sides. Equations (15) and $H=w(T+ma)$ bound $H$, hence $p'$ is bounded as claimed. In particular $\mu$ is precompact in $C^1$ and (16) gives $|S|\le C\sqrt R$.

**Isolation at small hyperbolic speed.** Suppose $\epsilon\to0$ along a sequence at bounded forcing. We show this is impossible. The first equation gives $w=4(E-R)$, so $\operatorname{osc}u=O(\epsilon^2)$ and $q-\rho^2=O(\epsilon^2)$. Pass to a subsequence with $E\to E_*>0$, $w\to w_*=4E_*$, and $d\to d_*$. The functions $M=m/\epsilon$ are uniformly bounded and equi-Lipschitz. The functions $U=S/\epsilon$ have bounded first and second derivatives by (15) and are bounded by (16). We can take limits $M\to M_*$ uniformly and $U\to U_*$ in $C^1$. By (12),
\[
 U''=-dwM+O(\epsilon)\longrightarrow -d_*w_*M_*
\]
uniformly, so the last expression is $U_*''$. By (15), $H=w(T+ma)$ has a constant limit after extraction. Write $F_*=\lim(2E^2-H)$. The frame equation for $x'$ gives the smooth identity
\[
 (2E^2-H)\,y/\epsilon=(2y^2-w/4-x')U.
\]
It holds also at zeros of $p$ by $S=0$ there. Since $x'U=(xU)'-xU'\to0$ in distributions and $M'=2uy/\epsilon$ is bounded, the limit is
\[
 F_* M_*'=-2E_*U_*/w_*,\qquad U_*''=-d_*w_*M_* .
\]
If $F_*=0$ the first equation gives $U_*=0$. Otherwise $U_*'''=c_*U_*$ for a real constant $c_*$. Periodic integration against $U_*$ gives $U_*=0$ when $c_*\ne0$. When $c_*=0$, periodicity makes $U_*$ constant, and the first equation integrated again gives $U_*=0$. Evaluating (16) at a maximum of $R$ now gives $F_*=0$ in every case. We have established the uniform limits
\[
 S/\epsilon\to0,\qquad a'/\epsilon=U''\to0,\qquad H\to2E_*^2>0.
\tag{18}
\]

Let $s_0$ be a point with $R(s_0)=\epsilon^2$. Then $R'=-wx/2$ gives $x(s_0)=0$, so $y(s_0)=\sigma\epsilon$ with $\sigma=\pm1$. By $S=Rb+wy/2$ and (18),
\[
 \epsilon b(s_0)=-\sigma w_*/2+o(1),\qquad
 (bR+Ey)(s_0)/\epsilon=-\sigma w_*/4+o(1).
\]
On every regular arc the real first integral also gives
\[
 xH+(bR+Ey)b'=-\tfrac12 w(T'+m a').
\tag{19}
\]
Indeed $T=uH-ma$, $H'=-(S+bR)b'$ and $a=Rb'$. At $s_0$, (15) and (19) imply $b'=O(1)$ and hence $a(s_0)=O(\epsilon^2)$.

On $J=[s_0,s_0+\eta\epsilon]$ with fixed sufficiently small $\eta>0$, bounded $p'$ ensures $R\ge\epsilon^2/4$. By (18), $a/\epsilon^2$ is bounded there with oscillation $o(1)$. Consequently $b'=O(1)$ on $J$, so $\epsilon b$ is bounded with oscillation $o(1)$. The two identities
\[
 \frac{(bR+Ey)b'}{\epsilon}
 =\frac{a}{\epsilon^2}\left(\epsilon b+E\frac{y/\epsilon}{R/\epsilon^2}\right),
 \qquad
 \frac{y/\epsilon}{R/\epsilon^2}
 =\frac2w\left(\frac{S/\epsilon}{R/\epsilon^2}-\epsilon b\right)
\]
show that the leftmost expression has oscillation $o(1)$ on $J$. By (12) and $X',Y'=O(\epsilon)$ the same holds for $w(T'+ma')/\epsilon$. Thus (19), $x(s_0)=0$ and (18) give $\sup_J|x|/\epsilon=o(1)$. But $x'=(2y-b)y-w/4$ gives $x'(s_0)=w_*/4+o(1)$. Since $|b|=O(1/\epsilon)$, $b'=O(1)$ and $p'$ is bounded, the product $by$ varies on $J$ by at most $C\eta+o(1)$. Taking $\eta$ small yields $x'\ge w_*/8$ on $J$, contradicting the estimate for $x$. This rules out $\epsilon\to0$.

For conclusion 2, if $\operatorname{osc}w\to0$, the $C^1$ compactness proved above forces $x=w'/(2w)\to0$. Since $y^2=E-w/4-x^2$ then has a constant subsequential limit and $\int uy=0$, that limit is zero. Hence $\epsilon\to0$, just excluded.

### Weak forcing at any energy under a curvature-ratio bound

A scale-invariant strengthening of conclusion 1 is as follows. For every $K<\infty$ there is a $c(K)>0$ such that
\[
 \frac{\max w}{\min w}\le K,\qquad \frac{L^3D_0}{\min w}<c(K)
 \quad\Longrightarrow\quad \gamma\text{ is a circle}.
\]
Indeed the ratios are unchanged by normalizing the length to one. This implies conclusion 1, since at bounded normalized energy the curvature-ratio bound and the lower bound on $w$ were proved above.

Suppose a sequence of noncircles has $L=1$, $\lambda=\min w$, $\max w\le K\lambda$ and $D_0/\lambda\to0$. Here $\lambda\ge4\pi^2/K$ but need not be bounded above. We first establish $X,Y=O(\epsilon)$ with constants depending only on $K$. Set $M=\lambda m$, $U=\lambda u$, $r_0=\lambda\rho$. The function $U$ lies between $1/K$ and $1$, and $|M'|+|U'|\le4\epsilon$. Centering gives $P=\sup|M|\le2\epsilon$ and $r_0^2\asymp 1+\int M^2$. We have $X=M/U$ and $Y=(M^2+U^2-r_0^2)/(2Ur_0)$. If $\epsilon\le1$ use $\operatorname{osc}U=O(\epsilon)$ and $P=O(\epsilon)$ in this centered expression. If $\epsilon\ge1$, Lipschitz continuity gives $\int M^2\ge cP^3/\epsilon$ by integrating where $|M|\ge P/2$ around a maximizer. Hence $P^2/r_0=O(\sqrt{P\epsilon})=O(\epsilon)$ and $r_0=O(1+\epsilon)$. These prove the estimates.

If $\min R/\epsilon^2$ stayed bounded below, (14) would give $\lambda/2\le O(D_0)$. Thus $\min R=o(\epsilon^2)$ after extraction, allowing zeros. Since $\operatorname{osc}R=\operatorname{osc}w/4$, we obtain $\epsilon^2=O(\lambda)$ and $E\asymp\lambda$. By (12),
\[
 |a|+|a'|=O(D_0\epsilon),\quad
 |T'|+|T-\langle T\rangle|=O(D_0\epsilon(1+\epsilon)/\lambda),
 \quad H=w\langle T\rangle+o(\lambda^2).
\]
The last estimate follows from $H=w(T+ma)$. The upper bound $H\le 2E^2+w^2/16$ gives $\langle T\rangle/\lambda$ bounded above. If it tended to $-\infty$, we would have $2E^2-H\asymp\lambda|\langle T\rangle|\gg\lambda^2$. By (16), $|S|\asymp\sqrt{R\lambda|\langle T\rangle|}$ everywhere. Its values at $\max R$ and $\min R$ would contradict $\operatorname{osc} S=O(D_0\epsilon)=o(\lambda\epsilon)$. Hence $H=O(\lambda^2)$, and (16) gives $|S|\le C\lambda\sqrt R$. Evaluating at $\min R$ and using the oscillation bound now gives $S=o(\lambda\epsilon)$ uniformly.

On $R\ge\epsilon^2/2$ we have $b=(S-wy/2)/R=O(\lambda/\epsilon)$ and $H=2E^2-bS=2E^2+o(\lambda^2)$. Thus $\langle T\rangle\asymp\lambda$. Compare points at which $R=\epsilon^2$ and $R=\epsilon^2/2$. Their $w$ values differ by $2\epsilon^2$, whereas their $w\langle T\rangle$ values differ by $o(\lambda^2)$. Hence $\epsilon^2=o(\lambda)$. In particular $w$ has oscillation $o(\lambda)$, $H=2E^2+o(\lambda^2)$ everywhere, and $|p'|=O(\lambda)$ by the smooth formula for $H$.

At a maximum $s_0$ of $R$, the relation $R'=-wx/2$ gives $x=0$, $y=\sigma\epsilon$, $\sigma=\pm1$. There $\epsilon b=-\sigma w/2+o(\lambda)$, and $(bR+Ey)/\epsilon=-\sigma w/4+o(\lambda)$. Equation (19) therefore gives $b'(s_0)=O(D_0(1+\epsilon)/\lambda)$. On the interval of length $\eta\epsilon/\lambda$ to the right of $s_0$ for fixed small $\eta>0$, the bound on $p'$ gives $R\ge\epsilon^2/4$. Since $a'=O(D_0\epsilon)$ and $a=Rb'$, the same bound for $b'$ holds throughout the interval. Also $b=O(\lambda/\epsilon)$. At $s_0$ we have $x'=(2y-b)y-w/4=w/4+o(\lambda)$. Across the interval $by$ varies by at most $C\eta\lambda+o(\lambda)$ by the bounds for $p'$ and $b'$. Choosing $\eta$ small gives $x'\ge\lambda/8$, so $x$ grows to at least $\eta\epsilon/8$. But (19) and $H\asymp\lambda^2$ bound $|x|/\epsilon$ throughout by $O(D_0(1+\epsilon)/\lambda^2)=o(1)$. This contradiction proves the strengthening.

### Removing the energy bound under curvature bounds

In the normalization $L=1$, suppose $0<\alpha\le w\le\beta$ and $D_0\le B$. Then $E$ is bounded in terms of $\alpha,\beta,B$ alone. Together with conclusion 2 this proves isolation in the uniform norm of curvature alone, with no a priori control on torsion, on derivatives or on the centered $m$. In particular, for $a_F=a_G=0$ the first target at fixed length follows with just $\|\kappa-1\|_\infty$ small, independently of known result 3.

Suppose instead $E\to\infty$. Then $R=E-w/4\asymp E$, so the loops are regular. Put $M_0=\|m\|_\infty$ in centered coordinates. From $m'=2uy$ we have $M_0=O(\sqrt E)$. The lower and upper bounds on $w$ give $\int q\asymp\rho^2$, whence $\|q\|_2\le(\sup q\int q)^{1/2}=O((1+M_0)\rho)$. Thus $\|X\|_2+\|Y\|_2=O(1+M_0)$. By (12), $\int a=0$ and $a=Rb'$,
\[
 \|b'\|_\infty\le C(1+M_0)/E=O(E^{-1/2}).
\]
Set $k_1=w(b-2y)$. The horizontal Killing identity and the frame equation take the forms
\[
 k_1'=wb',\qquad S=Eb-k_1/4,\qquad 2p'=-k_1\mu'-w/2.
\]
Hence both $b$ and $k_1$ have oscillation $O(E^{-1/2})$. At a zero of $y$ and a zero of $x$, the values of $y$ differ by at least $c\sqrt E$. Such points exist by periodicity of $m$ and $w$. Since $2y=b-k_1u$ and $u$ is bounded, $\sup|k_1|\ge c_1\sqrt E$. The small oscillation gives the same lower bound up to a fixed factor everywhere. The frame equation now reads
\[
 m'=-2x'/k_1-w/(2k_1).
\]
Integrating by parts on any subinterval, the boundary term is $O(1)$ because $|x|\le\sqrt E$, and the two integral terms are bounded by $2\|xk_1'/k_1^2\|_\infty+\|w/(2k_1)\|_\infty=O(E^{-1/2})$. Consequently $M_0=O(1)$ by centering. The dilation integral $\oint b'mw$ now tends to zero, contradicting $\oint w/2\ge\alpha/2$. This proves the energy bound.

One can even drop the curvature bounds from the small-oscillation statement. For every $B<\infty$ there exists $\delta(B)>0$ such that $L^5D_0\le B$ and $L^2\operatorname{osc}w<\delta(B)$ force a circle. Otherwise normalize $L=1$ and take noncircles with oscillation tending to zero. Then $\int w\ge4\pi^2$ gives $\min w\ge2\pi^2$ and $\max w/\min w\le2$ eventually. The curvature-ratio theorem gives $\min w\le B/c(2)$ for these noncircles. Thus $w$ lies in a fixed compact positive interval, the energy bound applies, and conclusion 2 excludes the sequence.

### Global rigidity for algebraic trajectories

**Theorem.** Suppose $a_F=a_G=0$, with arbitrary $d_{FG},d_{GG}$. If $w=\kappa^2$ and its arclength derivative $w'$ satisfy any nonzero polynomial relation with constant coefficients, every closed solution is a circle. In particular the conclusion holds in each of the following cases.

- The hyperbolic loop $\mu$ lies on any real algebraic plane curve, with any traversal speed and allowing stops.
- The torsion is algebraic over $\mathbb C(w)$ for nonconstant $w$.
- The squared curvature is algebraic over $\mathbb C(e^{2\pi i s/L})$, or algebraic over a field of elliptic functions of arclength.

For the first implication, away from the finitely many exceptional levels on a nonhorizontal irreducible branch, $m$ is algebraic in $u$ and
\[
 (u')^2=\frac{4Eu^2-u}{1+(dm/du)^2}.
\]
For the second, $(w')^2=4w^2(E-w/4-y^2)$. For the third, $w,w'$ are meromorphic on the same compact algebraic curve and hence algebraically dependent. Horizontal arcs have $w$ constant and are covered directly. All of these implications can be used locally on the arcs where $w'\ne0$.

**Proof.** The cases $w$ constant and $D_0=0$ were settled above. We prove that $S$ is constant by showing that its meromorphic continuation has no pole. On a moving arc use $w$ as coordinate. Take an algebraic branch of $w'$ over $\mathbb C(w)$, set $x=w'/(2w)$, and adjoin $y$ by $y^2=E-w/4-x^2$. The derivation $D=w'\,d/dw$ preserves this algebraic function field. Consequently $S=xy'-yx'+(2E-w/4)y$ and its derivatives are in it. The first identity in (10) expresses $m$ algebraically as well, since $(d,g_0)\ne(0,0)$. On the compact normalization of the resulting field, $w,m,p=x+iy,b=2y+y'/x,S,H,T$ are meromorphic, as is the nonzero differential $\omega=dw/w'$. Primes denote $D=d/\omega$. Local identities on the real arc continue as meromorphic identities. Real analyticity lets us choose an ordinary branch away from the exceptional levels of the defining polynomial.

We use $\Phi=S''$, $\Psi=T'$ and the cubic $P(v)=k+3cv-3dv^2/2-g_0v^3/2$. The equations (10) are equivalently
\[
 \frac{\Phi}{w}=\frac{P'(m)}3-\frac{g_0u^2}2,\qquad
 \frac{\Psi+m\Phi}{w}=P(m)-\frac{(d+g_0m)u^2}{2}.
 \tag{20}
\]
In $P'(m)$ the prime is the polynomial derivative. All finite roots of $P$ are simple, and $P$ has degree at least two. Indeed its centered expression is $\rho^2/2$ times $d\operatorname{Re}[(1+iv/\rho)^3]+g_0\rho\operatorname{Im}[(1+iv/\rho)^3]$ for real $v$, where real and imaginary parts are taken after cubing. Its homogeneous cubic has three distinct real projective roots.

First consider a point where $\omega$ is holomorphic, possibly zero. A local primitive $t=\int\omega$, vanishing at the point, gives convergent Puiseux expansions in $t$, with $D=d/dt$. A pole of $S$ of any positive order in $t$ would give a pole of order greater than two in $\Phi$. We verify that it cannot occur.

- If $w$ is finite and nonzero, then $x=O(1+|t|^{\eta-1})$ for some $\eta>0$ by the expansion of $w$. The same bound holds for $y$ by the energy, so $m'=2y/w$ is integrable and $m$ is bounded. Thus $\Phi$ is bounded.
- If $w\sim C t^{-n}$ has a pole, $n>0$, then $x\sim-n/(2t)$, $y=O(|t|^{-\max(1,n/2)})$ and $m'=2y/w$ is integrable. Thus $\Phi=O(t^{-n})$. This suffices for $n\le2$. For $n>2$, $y^2\sim-w/4$ and $S\sim-wy/4$, since $xy'-yx'=O(y/t^2)$ has smaller order. Then $S''$ has pole order $3n/2+2>n$, impossible.
- If $w\sim Ct^n$ has a zero, $n>0$, then $x\sim n/(2t)$, $y\sim \sigma i x$ for $\sigma=\pm1$, and $m\sim-\sigma i u$ by $m'=2uy$. It follows that $\Phi,\Psi=O(t^{-n})$, sufficient for $n\le2$. For $n>2$, $b=2y+y'/x\sim\sigma i(n-1)/t$ and $S=Rb+wy/2\sim \sigma i E(n-1)/t$. Hence $H=2E^2-bS\sim E(n-1)^2/t^2$ and $T=uH-mS'\sim E n(n-1)u/t^2$. This makes the pole order of $T'$ equal to $n+3$, contradicting the estimate for $\Psi$.

It remains to check the poles of $\omega$. At such a point $D$ preserves bounded meromorphic functions, and $x=D\log w/2$ is bounded. If $w$ is bounded, so are $y$ and $S$, by the energy and the definition of $S$. Suppose $w$ has a pole. Then $y^2\sim-w/4$ and $S\sim-wy/4$ because $D$ does not increase pole orders. If $\omega$ has a simple pole, $D$ preserves the pole order of a function with a pole, as seen in a local uniformizer. Also $m'=2y/w\to0$ forces $m$ bounded. Thus $\Phi=O(w)$ while $S''$ has the strictly larger pole order of $wy$. This excludes a simple pole of $\omega$ with $w$ unbounded.

At a higher pole of $\omega$, take a rescaled negative power $v$ of the local uniformizer such that $v\to\infty$ and $Dv\to1$. Explicitly, for $\omega\sim A t^{-j-1}dt$, $j>0$, take $v=-A t^{-j}/j$. Leading powers in $v$ then differentiate by the usual power rule under $D$ whenever their exponent is nonzero. Write $w\sim C v^r$ with $r>0$ and $y\sim Yv^{r/2}$, where $Y^2=-C/4$. We have
\[
 x\sim r/(2v),\qquad b\sim3y,\qquad S\sim-wy/4,\qquad H\sim-3w^2/16.
\]
Using $\Psi+m\Phi=(uH)'-m'S'$ and $m'=2y/w$ gives
\[
 \frac{\Psi+m\Phi}{w}\sim -\frac{3r}{8v}.
\]
In fact $(uH)'/w\sim-3r/(16v)$ and $m'S'/w\sim 3r/(16v)$.

For $r<2$, the derivative $m'\sim(2Y/C)v^{-r/2}$ forces $m$ to diverge as a nonzero multiple of $v^{1-r/2}$. The polynomial $P(m)$ then dominates the $u^2$ term in (20) and diverges, contradicting the last display. For $r=2$ no Puiseux leading power of $m$ can have derivative asymptotic to a nonzero multiple of $1/v$. Finally if $r>2$, $m$ tends to a finite $m_*$ and (20) shows $P(m_*)=0$. Its simple root gives $\Phi/w\to P'(m_*)/3\ne0$. Since $S\sim-CYv^{3r/2}/4$, the leading order of $S''/w$ is $v^{r/2-2}$. Hence $r=4$. At that exponent the two coefficients in (20) are inconsistent. Namely
\[
 \frac{\Phi}{w}\longrightarrow-\frac{15Y}{2},\qquad
 m-m_*\sim -\frac{2Y}{Cv},
\]
so $P'(m_*)=-45Y/2$ and $P(m)\sim(45Y^2/C)/v=-45/(4v)$. But the required coefficient of $1/v$ in the second equation of (20) is $-3r/8=-3/2$, and its $u^2$ term is $O(v^{-8})$. The last check in [check_real.py](check_real.py) also verifies these two coefficients. This excludes the last possible pole.

Thus $S$ is holomorphic on a compact connected Riemann surface, hence constant. On the original loop, $S$ is constant on the chosen real arc. Real analyticity, including at stops, extends this equality around the whole loop, and (6)–(8) give a circle. For the same reason it suffices that a polynomial relation in $(m,u)$ or $(w,w')$ hold on any open interval.

A related argument allows a temporal criterion on torsion alone, or on either of the functions $m$ and $S''$. If $y=\tau$, $m$, or $\Phi=S''$ is algebraic over $\mathbb C(e^{2\pi i s/L})$ or over a field of elliptic functions of $s$, every closed solution is a circle. More generally use any meromorphic differential function field $K$ of transcendence degree one over $\mathbb C$ containing the indicated function, with derivation $D=d/ds$. A constant $y$ or $m$ gives the planar case by periodicity, and constant $\Phi$ gives constant $S$ by periodicity. It suffices to show that $u$ is algebraic over $K$, since then $w,w'$ are algebraically dependent and the theorem applies.

Suppose $u$ is transcendental over $K$. The following local computations take place at the formal place $u=0$ of the one-variable field $K(u)$, using Puiseux expansions over the algebraic closure of $K$. Thus a nonzero coefficient in $K$ has order zero in $u$. Extend $D$ by $Du=-2ux$. Whenever $Du\sim c u^\alpha$ with $\alpha<1$, differentiating a leading term $B u^j$ with $j\ne0$ gives $jcB u^{j+\alpha-1}$ to leading order. Differentiation of the coefficient $B$ has higher order. This rule follows from coefficientwise differentiation of the Puiseux series and agrees with implicit differentiation on the algebraic field.

- For $y\in K$ nonconstant, $x^2=E-1/(4u)-y^2$ gives $x\sim X u^{-1/2}$ with $X^2=-1/4$. Then $S=2Ey+R y'/x\sim-(y'/4X)u^{-1/2}$. The rule shows that $\Phi=S''$ has pole order $3/2$. Equation (20) makes $m$ algebraic over $K(u)$, and $m'=2uy$ precludes a pole of $m$ by the same rule. This gives $\Phi=O(u^{-1})$ from (10), a contradiction.
- For $m\in K$ nonconstant, $y=m'/(2u)=Y/u$ with $Y\ne0$, and $x\sim X/u$ with $X^2=-Y^2$. We get $Du\sim-2X$, $b=2y+y'/x\sim4y$ and $S\sim-Y/(2u^2)$. Then $\Phi$ has pole order four, again contradicting (10).
- For $\Phi\in K$ nonconstant, the first equation of (20) first gives $m=m_0+M_1u+O(u^2)$, where $P'(m_0)=0$ and $M_1=-\Phi/(d+g_0m_0)$. Indeed the finite roots of $c-dm-g_0m^2/2=0$ are simple since $d^2+2g_0c=D_0^2>0$ (for $g_0=0$ it is linear). Now $m'=2uy$ yields $y=-m_u x+O(1)$ by differentiating the coefficients of $m$ at fixed $u$. The energy therefore gives $x\sim X u^{-1/2}$ and $y\sim Y u^{-1/2}$, with $(1+M_1^2)X^2=-1/4$ and $Y=-M_1X\ne0$. Here $1+M_1^2$ is nonzero because $\Phi$ is nonconstant. Thus $b\sim3y$, $S\sim-Yu^{-3/2}/4$, and $S''$ has pole order $5/2$. This contradicts $\Phi\in K$.

All three expansions involve functions algebraic over $K(u)$. In the last case the formula for $y$ is exactly affine in $x$ and the energy is quadratic. The argument applies on real analytic subarcs and then by continuity as in the theorem.

### Force and torque in the spatial Frenet frame

The same magnetic coefficient has a spatial meaning. Use $\mathbf t,\mathbf n,\mathbf b$ for the Frenet frame and define
\[
 \mathbf F=(w/2-E)\mathbf t+\kappa'\mathbf n+\kappa\tau\mathbf b,\qquad
 \mathbf G=\kappa\mathbf b.
\]
The energy identity gives $|\mathbf F|=E$. Frenet differentiation gives $\mathbf G'=\mathbf t\times\mathbf F$ and, wherever $p\ne0$,
\[
 \mathbf F'=b\mathbf G',\qquad
 (\gamma\times\mathbf F-\mathbf G)'=b(\gamma\times\mathbf G+\mathbf t)' .
\]
For the first identity the normal and binormal components of $\mathbf F'$ are $-\kappa by,\kappa bx$ by (7). For the second use $\mathbf t\times\mathbf G=-\mathbf t'$. In particular a regular closed solution satisfies the six scalar conditions
\[
 \oint b'\mathbf G\,ds=0,\qquad
 \oint b'(\gamma\times\mathbf G+\mathbf t)\,ds=0 .
\]
Taking the scalar product with $\gamma$ in the force identity also gives
$\oint b'\gamma\cdot\mathbf G\,ds=\oint(w/2-E)\,ds$. Subtract this from the hyperbolic dilation identity to obtain
\[
 EL=\oint b'\big(mw-\gamma\cdot\mathbf G\big)\,ds .
\]
These identities incorporate position closure. Their right sides are independent of the choice of spatial origin by the force and torque balances.

In particular (14) can be sharpened by orthogonal projection. Let $\mathcal H$ be the real span in $L^2(ds)$ of $1,w/R,Y/R$ and the six components of $\mathbf G/R$ and $(\gamma\times\mathbf G+\mathbf t)/R$. For a regular solution $a=Rb'$ is orthogonal to $\mathcal H$ by periodicity and the Killing, force and torque balances. Consequently
\[
 \frac12\int w\,ds
 \le \frac{L D_0}{2\pi}\,\|(X,Y)\|_2\,
                \operatorname{dist}_{L^2}(X/R,\mathcal H).
\]
This excludes any regular loop with $X/R\in\mathcal H$ at every forcing strength.

## A period balance for the stellarator-symmetric parameters

For $a_G=0$, write $a=a_F$, $V=I+am$ and $q=m^2+u^2$. The real equation gives the necessary condition
\[
 f L=\int\left[12V^2-6amV+3a^2q+3a(4uE+u'')m'\right]ds .
\tag{21}
\]
In particular, in the stellarator-symmetric geometry one can take $m$ odd about a symmetry section. Then $E'=wV$ gives $I=0$, and the first three terms become $3a^2(3m^2+u^2)$. The remaining integral has undetermined sign.

For a verification, use $E'=wV$ and (5) with constant value $J=c$. On these two equations,
\[
 \frac{\operatorname{Re}\hat P}{8}
  =\frac f2+\mathcal B'-6V^2+3amV-\frac32 a^2q-3a u^2(S+2Ey),
\]
where, with the smooth definition of $H$ from (10),
\[
\begin{split}
\mathcal B={}&u^2(H'-2xH-2yS')+
       \tfrac12u^2(d+g_0m)-3cm+\tfrac32dm^2+\tfrac12g_0m^3\\
 &+uV(2x'-4x^2+2y^2+6E)+a u^2(2y'-6xy)-25am/8 .
\end{split}
\]
The last check in [check.py](check.py) verifies the equality as a polynomial identity, retaining the errors in the energy equation and the imaginary first integral. Finally, integrating $Z=xy'-yx'$ by parts in the definition of $S$ gives
\[
 \oint u^2(S+2Ey)\,ds
 =\oint u(4x^2+2y^2-x')m'\,ds
 =\tfrac12\oint(4uE+u'')m'\,ds .
\]
Here $\oint m'=0$ eliminates the constant terms. This proves (21).

## What remains open

For general parameters the first target is conditional on known result 3 in the brief, which was supplied in outline. For $a_F=a_G=0$ the uniform-curvature result above is independent of that input. For the resumed global question, (12) makes the dilation moment an exact derivative and (14) controls its pairing with $b'$ on regular loops. The uniform weak-forcing theorem also treats loops on which $b$ itself can be singular. For unrestricted forcing the right side of (14) can exceed $\oint w/2$, and the term $xH+(bR+Ey)b'$ in (19) has no sign established here. Any remaining counterexample would have $w$ and $w^\prime$ algebraically independent. Neither a general rigidity proof nor a noncircular closed solution has been obtained. The stretch case $a_G=d_{FG}=0$, $a_F\ne0$ likewise remains open.

One direction for further work is the fixed real cubic
\[
 P(t)=k+3ct-\tfrac32dt^2-\tfrac12g_0t^3 .
\]
In centered coordinates its homogeneous form in the variables $(1,t/\rho)$ is a real linear combination of the real and imaginary parts of $(1+it/\rho)^3$, by the formulas for $c,k$. For nonzero forcing it has three distinct real projective roots. In particular it never vanishes in the upper half-plane. Putting $z=m+iu$, polynomial expansion in (10) gives
\[
 T'+z S''=\frac{P(z)}u-\frac{2i}{3}P'(z).
\]
Consequently the real function $V(z)=\log(|P(z)|^2/u^3)$ satisfies
\[
 \partial_z V=\frac{3i}{2}\frac{T'+z S''}{P(z)},\qquad
 \partial_z=\tfrac12(\partial_m-i\partial_u).
\]
This potential is strictly geodesically convex and has its unique minimum at $i\rho$. Indeed, up to a constant it is a sum of three functions $\log(|z-r|^2/u)$, one for each root $r$, with $-\log u$ for a root at infinity. Each has unit hyperbolic gradient and Hessian $g-d\beta\otimes d\beta$, as one checks first for $\beta=-\log u$ and then by the isometry $z\mapsto-1/(z-r)$. The three distinct boundary directions have no common tangent line at any point, so their Hessians have positive definite sum. The gradient vanishes at $i\rho$ by (12). These calculations concern the functions of position on the right of (10), independently of whether the orbit visits $i\rho$. A remaining question is whether the factor $P(z)$ in the gradient relation can be handled when pairing the forces with $b'$.

A second possibility is to bound the distance to the span of the spatial and hyperbolic moment functions in the sharpened dilation estimate. A third is to ask if (19) and its propagation under the magnetic equation force an algebraic relation between $w$ and $w'$. The algebraic-trajectory theorem would turn either a relation on a single open interval or the corresponding relation for $(m,u)$ into global rigidity. I have not established either implication for unrestricted forcing.
