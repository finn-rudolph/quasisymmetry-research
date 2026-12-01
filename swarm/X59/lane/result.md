# Isolation of the circle and global rigidity from hyperbolic dilation

The first target holds with $k=11$ for every $N$ and $M$. Without any smallness assumption, the following classes of closed solutions consist of circles.

- $a_F=a_G=d_{FG}=d_{GG}=0$, including all seven constants zero.
- Curves of constant curvature, and loops for which $m$ is a smooth function of $u$ (including every planar curve).
- Loops whose image in the upper half-plane lies on a hyperbolic geodesic.
- Curves with constant hyperbolic speed $2|p|$.
- Curves for which $\kappa$ is even and $\tau$ is odd about the same point of the arclength circle.

There is also a second first integral for arbitrary $a_F$ when $a_G=0$. Among the global arguments, only the constant-speed case needs the real part of $\hat P$.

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

## Reflection symmetry

Assume, after shifting the arclength origin, that $\kappa(-s)=\kappa(s)$ and $\tau(-s)=-\tau(s)$. This includes an axis carried from $s$ to $-s$ by an orientation-reversing Euclidean isometry. The functions $u,m,E$ are even, so (4) makes $E'$ both odd and even. Thus $E$ is constant and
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

## What remains open

Isolation uses known result 3 of the brief. The global arguments apply already to periodic Frenet data with periodic $m$. They leave open whether every closed solution of the unrestricted system is a circle, including the case of arbitrary remaining constants with $a_G=0$.

Even for $a_F=a_G=0$, the two constants $d_{FG},d_{GG}$ give a specific obstruction to the dilation proof. On a regular loop, (5) and (6) give
\[
 S'=Rb',\qquad S''=w\left(J-d_{FG}m-\tfrac12d_{GG}|\mu|^2\right).
\]
With variable $b$, the right side of (8) acquires the term $-b'm/u$. The first integral and the imaginary equation have supplied no sign for its integral. I would next try to express the real equation in terms of $R,b$ and the hyperbolic Killing fields, and test whether it controls $\oint b'm/u$. Another direction left unexplored is a force or torque identity in the spatial Frenet frame that uses $\oint\gamma'\,ds=0$ in addition to closure of $\mu$.
