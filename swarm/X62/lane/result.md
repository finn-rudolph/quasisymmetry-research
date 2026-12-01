# Circle rigidity and the two variational branches of the degenerate axis

**Every closed solution with $a_F=a_G=0$ is a circle, for arbitrary $d_{FG},d_{GG}$.** The rigidity already follows from periodicity of the intrinsic data and of $m$. No assumption on torsion sign, closeness to a circle, or regularity of the hyperbolic velocity is needed.

On the levels $I=a_{FFF}=0$ selected by periodicity, every moving solution in this sector has $d_{FG}=d_{GG}=0$. The two moment equations would otherwise force the hyperbolic path onto an algebraic curve where their pole orders are incompatible. The surviving solutions are circular helices and two integrable families with opposite signs of the constant magnetic coefficient. A reversible kinetic action with one cyclic coordinate gives both families on specified momentum levels and the helices as relative equilibria. Each family also has its own length action on the hyperbolic plane. Their distinct normal accelerations at the same initial state obstruct a single regular first-order action there for the oriented system.

For **all seven constants**, a closed spatial axis contained in a sphere is a circle. The same conclusion holds when the hyperbolic image lies on any Euclidean ellipse. For $a_G=0$, $a_F\ne0$, I also obtain circle rigidity for hyperbolic images on any nondegenerate Euclidean conic and for squared curvature given by a finite Fourier series or algebraic over an elliptic function field of arclength. The unrestricted circle question remains open.

## The reduced equations and the classification

Use $z=m+iu$, $w=1/u$, $j=(m^2+u^2)/2$, $x=\operatorname{Re}p=w'/(2w)$, $y=\operatorname{Im}p=m'/(2u)$, and $v=z'$. Equip the upper half-plane with $g=(dm^2+du^2)/u^2$ and positive right-angle rotation $\mathcal J$. Let $r=x^2+y^2$. When $a_F=a_G=0$ the first original equation gives $E'=Iw$ for $E=r+w/4$. On a periodic solution $I=0$, so $E$ is constant. On $r>0$ there is a unique real $b$ with
\[
 \nabla_s v=-\tfrac12\nabla w+b\mathcal J v .
\]
Indeed the energy fixes the component of acceleration along $v$. The horizontal Killing field gives $(2wy)'=bw'$. The moving frame equations are
\[
 x'=(2y-b)y-w/4,\qquad y'=(b-2y)x,\qquad u'=-2ux,\qquad m'=2uy .
\]
On the regular set X59's two moment variables can be formed from
\[
 S=rb+wy/2,\quad a=S'=rb',\quad H=2E^2-bS,\quad T=uH-ma .
\]
The formula for $S'$ follows from the horizontal Killing identity and $r'=-w'/4$. [X59, reduced moment equations](X59_result.md)

For $d=d_{FG}$ and $g_0=d_{GG}$ put
\[
 C=ua'+dm+g_0j,\qquad K=uT'-2mC+dj .                              \tag{1}
\]
The exact bridge to the original system is $w\operatorname{Im}\hat P/8=C'$ and $\operatorname{Re}\hat P/8=a_{FFF}/2+K'+3mC'$. The quantities used here extend smoothly to rest points by $S=xy'-yx'+(E+r)y$ and $H=2E^2+w^2/16-|p'+2iyp|^2$. The bridge holds there by continuity or by direct substitution on an open stationary interval. Periodicity gives $a_{FFF}=0$, then both (1) are constant. Conversely, constant $E,C,K$ give both original equations when $a_F=a_G=a_{FFF}=0$.

**Local classification.** Fix $E>0$ and consider these two constant moment equations. Every nonstationary solution has $d=g_0=C=K=0$ and is one of the following.

- If $w$ is constant, $y$ is a nonzero constant and $m'=2uy$. The space curve is a circular helix.
- For nonconstant $w$, the magnetic equation holds with a single constant $b$ and $H=0$. Conversely these conditions suffice. At any regular state the two choices are the two real roots
\[
          r b^2+(wy/2)b-2E^2=0 .                                    \tag{2}
\]
Both occur, by solving the smooth constant-field magnetic equation with that initial value. Indeed $S'=0$ and $H'=0$, so $a=T=0$ and both moments vanish along the entire solution. Horizontal states can also belong to the helical family.

The algebraic dimension theorem and the meromorphic argument below establish exhaustiveness.

## A length action and quadratures for each branch

Let $\sigma=\pm1$ denote the sign in (2) and fix $E$. For an arbitrary nonzero parameter velocity $(\dot m,\dot u)$ in $w<4E$, let $(e_1,e_2)$ be its **Euclidean** unit direction. Put $\chi=w/(4\sqrt2 E)$. The action has one-homogeneous density
\[
 L_\sigma=
 \dot m\,\operatorname{arsinh}(\chi e_1)
 +\dot u\,\arcsin\!\left(\frac{\chi e_2}{\sqrt{1+\chi^2}}\right)
 +\frac{\sigma}{2}\log(r/E)\,\dot m,\qquad r=E-w/4 .
                                                                    \tag{3}
\]
The first two terms give a reversible, strictly convex length in the usual transverse sense. The last is a magnetic one-form. The base length is the support function of the oval $\cosh P_m=\sqrt{1+\chi^2}\cos P_u$ around the origin with $|P_u|<\pi/2$.

To check the variational equation directly, set $(e_1,e_2)=(\cos\theta,\sin\theta)$. The derivatives in $\theta$ of the two inverse functions in (3) form the vector
\[
   \frac{\chi}{\sqrt{1+\chi^2\cos^2\theta}}(-\sin\theta,\cos\theta).
\]
It is perpendicular to the velocity, so differentiating $L_\sigma$ in the velocity simply returns the two displayed momenta, with the magnetic shift in the horizontal one. The positive scalar factor also proves transverse regularity. Parametrize the extremal by the energy clock $|z'|_g=2\sqrt r$. The horizontal Killing momentum is $Y=2wy=2w\sqrt r\,e_1$. Equation (2) gives
\[
 b_\sigma=\sigma\frac{\sqrt2 E}{\sqrt r}
       \exp[-\sigma\operatorname{arsinh}(\chi e_1)],\qquad
 \partial_{\dot m} L_\sigma=-\sigma\log(|b_\sigma|/\sqrt{2E}) .
\]
Since $m$ is cyclic, $b_\sigma$ is conserved. Where $w'\ne0$ the cyclic equation is the whole scalar shape equation by homogeneity. Differentiating $Y=8E^2/b_\sigma-4rb_\sigma$ and using $Y'=bw'$ for the actual coefficient of a fixed-energy path gives $b=b_\sigma$. Conversely the magnetic branch conserves this momentum. Both shape equations give a smooth normal acceleration for every direction, by transverse regularity on the variational side and the smooth root formula on the magnetic side. Agreement for $w'\ne0$ extends to horizontal directions. Thus (3) gives exactly the indicated branch, including its turning points.

Equivalently, on the four-dimensional canonical cotangent bundle use the zero level of
\[
 \mathscr H_\sigma=
 \cosh\!\left(P_m-\tfrac{\sigma}{2}\log(r/E)\right)-\sqrt{1+\chi^2}\cos P_u ,
 \qquad |P_u|<\pi/2 .
\]
Its momentum gradient on that level is $\chi(e_1,e_2)$, so it parametrizes the same extremals with a different clock. The two integrals $\mathscr H_\sigma,P_m$ Poisson commute and are independent at nonhorizontal directions. This gives Liouville integrability for each branch. On an increasing graph $m=m(u)$ every branch extremal also strictly minimizes (3) among graphs with the same endpoints because the density is independent of $m$ and its second derivative in $t=dm/du$ is
\[
           \frac{\chi}{(1+t^2)^{3/2}\sqrt{1+\chi^2t^2/(1+t^2)}}>0 .
\]
Thus the second variation is the integral of this weight times $(\delta m_u)^2$.

### A single reversible action with a cyclic coordinate

The two densities obey $L_+(-v)=L_-(v)$. In particular their unoriented path images agree. They are also the two momentum reductions of one regular action. Write $\mathcal F$ for the reversible length in (3) and $A=\tfrac12\log(r/E)\,dm$. On $\{w<4E\}\times S^1$, with cyclic angle $\phi$, take the kinetic action with density
\[
       \widetilde L(v,\dot\phi)
       =\tfrac12\mathcal F(v)^2+\tfrac12\bigl(\dot\phi+A(v)\bigr)^2 .
\]
This is reversible and has positive velocity Hessian for $v\ne0$. Indeed $\mathcal F>0$ and its transverse Hessian is positive, so $\mathcal F^2/2$ has positive Hessian in the base velocities. The last square supplies the remaining vertical direction.

The conserved fiber momentum is $j_\phi=\dot\phi+A(v)$. Subtracting $j_\phi\dot\phi$ and eliminating $\dot\phi$ gives the Routhian $\mathcal F^2/2+j_\phi A(v)-j_\phi^2/2$. The conserved kinetic energy gives constant $h=\mathcal F(v)>0$. Since the Euler–Lagrange derivative of $\mathcal F^2/2$ along such a path equals $h$ times that of $\mathcal F$, the projected length density is $\mathcal F+\eta A$ with $\eta=j_\phi/h$. Conversely every extremal of this density lifts after choosing constant $\mathcal F$-speed and integrating $\dot\phi=\eta h-A(v)$. Thus lifting at energy one and $j_\phi^2=1$ gives exactly the two branches, in their energy clocks after reparametrization. The lifted Hamiltonian and the momenta conjugate to $m,\phi$ are three commuting integrals on a six-dimensional phase space. They are independent wherever $\dot u\ne0$, because the Hamiltonian derivative in $P_u$ is $\dot u$.

All the remaining moving solutions are horizontal relative equilibria of this same action. For $\dot u=0$ let $\epsilon=\operatorname{sgn}\dot m$. The shape equation of $\mathcal F+\eta A$ at constant horizontal velocity is
\[
 \partial_u\left[\operatorname{arsinh}\chi+
             \tfrac{\epsilon\eta}{2}\log(r/E)\right]=0,
 \qquad \eta=\frac{\epsilon\sqrt2\,r}{E\sqrt{1+\chi^2}} .
\]
Every height and either orientation therefore gives a lifted geodesic with constant $\dot m,\dot\phi$. Returning to the energy clock gives $x=0$, $y=\epsilon\sqrt r$, exactly the circular helices. Consequently, at each $E$, the projections from $j_\phi^2=h^2$ together with the horizontal relative equilibria give the entire moving classification. The momentum condition matters because the lift has other geodesics as well.

### The rod action and the period defect

There is also a direct rod description. On either branch the space curve is critical for $\int(\kappa^2/2+E+b\tau)\,ds$, with $E,b$ held fixed in the variation. For a compactly supported normal variation $f\mathbf n+h\mathbf b_{\rm Fr}$ let $A=f'-\tau h$, $B=h'+\tau f$. Frenet differentiation gives $\delta ds=-\kappa f\,ds$, $\delta\kappa=\kappa^2 f+A'-\tau B$, and $\delta(\tau\,ds)=[((\tau A+B')/\kappa)'+\kappa B]ds$. Integration by parts gives the two coefficients
\[
 \kappa''+(\kappa^2/2-E)\kappa-\kappa\tau^2+b\kappa\tau,\qquad
 2\kappa'\tau+\kappa\tau'-b\kappa'.
\]
These vanish by the moving frame equations. Ordinary rod criticality is supplemented here by the energy level and (2). The constant-curvature helices likewise solve the rod equation with $b=2y-w/(4y)$.

For the usual hyperbolic kinetic metric and potential $w/2$, a magnetic one-form would give a coefficient $b$ depending only on position. At fixed position and energy, (2) cannot hold with one value of $b$ over an interval of horizontal velocities $y$. The two real roots in (2) have opposite signs. Their accelerations at the same regular position and velocity differ by $(b_+-b_-)\mathcal J v$. Thus no single regular first-order action on $H^2$ in the arclength clock has exactly this system as its Euler–Lagrange equations. The normal-acceleration ambiguity also rules out a single transversely regular one-homogeneous action for the oriented paths on this fixed energy shell. For genuinely higher-order finite-jet actions on unparametrized curves at fixed energy, a regular scalar graph density of order $n\ge2$ gives an equation of order $2n$ and permits arbitrary initial second derivative. The classification allows only the two curvatures at a nonhorizontal direction. If the highest-derivative Hessian vanishes identically, a scalar density is locally affine in that derivative and subtraction of a total derivative lowers its order. These obstructions leave room for actions with additional dependent functions or separately specified integral levels.

For quadratures, $P_0=2wy-bw$ is constant. On (2) it equals $8E^2/b-4Eb$. The separated equations are
\[
 (u')^2=4Eu^2-u-u^2(b+P_0u)^2,\qquad m'=u(b+P_0u).                \tag{4}
\]
For $P_0\ne0$ the effective potential $1/u+(b+P_0u)^2$ is strictly convex and tends to infinity at both ends of $u>0$. Every nonconstant admissible orbit therefore oscillates between the two simple roots $u_-<u_+$ at level $4E$. Writing $F(u)$ for the right side of the first equation of (4), its intrinsic period is $\mathcal L=2\int_{u_-}^{u_+}du/\sqrt{F(u)}$, and integration of any function of $u$ over that period uses the same measure. Smooth continuation follows from $u''=F'(u)/2$. When $P_0=0$ there is only one positive turning point, since $b^2=2E$ and $F=2Eu^2-u$. The real frame equation yields $2x'=P_0m'-w/2$, so a period of curvature and torsion has the exact defect
\[
        P_0\,[m(s+L)-m(s)]=\tfrac12\int_s^{s+L}w\,ds>0.           \tag{5}
\]
The same identity applies to a constant-field helix. Thus no moving member has periodic $m$. In the stationary case $\tau=0$ and $\kappa$ is a positive constant. Spatial closure is exactly $\kappa L=2\pi N$ with $N$ a positive integer. In this sector the original constants at a circle are constrained only by $a_{FFF}=0$ in addition to $a_F=a_G=0$.

The squared curvature itself is elliptic on every oscillating branch. Put $D=4E-b^2$. Equation (4) gives $w'^2=-w^3+Dw^2-2bP_0w-P_0^2$. The substitution $w=D/3-4\wp(s-s_0)$ gives the Weierstrass invariants
\[
           g_2=D^2/12-bP_0/2,\qquad
           g_3=-D^3/216+bP_0D/24+P_0^2/16 .
\]
The phase $s_0$ selects the real oscillation. The torsion is $(b+P_0/w)/2$, so it belongs to the same elliptic function field.

### The spatial period conditions

The rod interpretation supplies explicit spatial periods as well. Denote the Frenet tangent and binormal by $\mathbf t,\mathbf b_{\rm Fr}$ and set $\mathbf G=\kappa\mathbf b_{\rm Fr}$. The conserved force and torque for the rod action are
\[
 \mathbf P=(w/2-E)\mathbf t+\kappa'\mathbf n+\kappa(y-b)\mathbf b_{\rm Fr},
 \qquad \mathbf J=\gamma\times\mathbf P-\mathbf G-b\mathbf t .
\]
Indeed $\mathbf P'=0$ is the pair of variation coefficients above, and $(\mathbf G+b\mathbf t)'=\mathbf t\times\mathbf P$ by Frenet differentiation. On the two branches their scalar levels are
\[
       |\mathbf P|^2=4Eb^2-7E^2,\qquad
       \mathbf P\cdot(\mathbf G+b\mathbf t)=4E^2/b-3Eb .
\]
Conversely, these levels select the branches among rod extremals with fixed tension $E$ and nonzero $b$. In fact the second scalar is $P_0/2-bE$ and the first is $E^2-bP_0+w(x^2+y^2+w/4-E)$ before imposing the levels. Thus they give the required energy and (2).

Write $P_*=|\mathbf P|$. On (2) the tangent never aligns with $\mathbf P$, which also proves $P_*>0$. Alignment would require $x=0$, $y=b$, $w=4(E-b^2)$, and the left side of (2) would be $-[(b^2-E)^2+E^2]$. Over an intrinsic period the translation along this force direction and the longitude advance of the unit tangent are
\[
 Z_*=\oint\frac{w/2-E}{P_*}\,ds,\qquad
 \Delta\varphi=\oint\frac{P_*\,w(y-b)}{P_*^2-(w/2-E)^2}\,ds .
\]
The second formula is the polar angle derivative $\widehat{\mathbf P}\cdot(\mathbf t\times\mathbf t')/[1-(\widehat{\mathbf P}\cdot\mathbf t)^2]$. All integrands are functions of $u$ in (4). Spatial closure after an integer number of periods is equivalent to $Z_*=0$ and $\Delta\varphi/(2\pi)\in\mathbb Q$. Indeed the tangent and its Frenet frame rotate about $\mathbf P$ by this angle each period. Choosing the spatial origin so that $\mathbf J$ is parallel to $\mathbf P$ makes the perpendicular component of position equal to $\mathbf P\times(\mathbf G+b\mathbf t)/P_*^2$. It undergoes exactly the same rotation. The independent condition (5) already rules out simultaneous closure of $m$.

The spatial translation $Z_*$ actually vanishes on at least one oscillating branch. Set $E=1$ and $t=b^2\in[3,8]$ with $b>0$. The cubic $f(w)=w^2(4-w)-(bw+P_0)^2$ has simple roots $-c<0<w_-<w_+<4$. Indeed $f(0),f(4)<0$ and $f(4-8/t)>0$. The arclength mean of $w$ on the positive interval is its arcsine-law mean weighted by the strictly decreasing function $(w+c)^{-1/2}$, hence is strictly less than $(w_-+w_+)/2$. At $t=3$, $f(-3)=20/3>0$ gives $c<3$, so $w_-+w_+=4-3+c<4$ and the mean is less than two. At $t=8$ the lower root is exactly two, so the mean is greater than two. The weighted means depend continuously on $t$, as seen by an affine change to a fixed interval. Thus for some $t$ the mean is two and $Z_*=0$, while (5) still gives nonzero drift in $m$.

## Algebraic dimension of the fixed moment equations

**Theorem.** Fix the values $E,C=c,K=k$ in the reduced system. Suppose $(c,d,g_0)\ne(0,0,0)$. Every regular real solution arc with $w'\ne0$ and $y\ne0$ satisfies a nonzero polynomial relation between $m$ and $w$. In particular its squared curvature and the arclength derivative of its squared curvature are algebraically dependent.

The second moment gives $b'$ algebraically, and the first moment tests the derivative of that value. The proof uses leading orders of algebraic functions at infinity to bound the dimension left by this compatibility test.

Define the real cubic of the moments, including its lower-degree specializations, by
\[
 P(t)=k+3ct-3dt^2/2-g_0t^3/2,\qquad n=\deg P\in\{1,2,3\}.
\]
Write $\Phi=a'$ and $\Xi=T'+m a'$. Equations (1) give
\[
 u\Phi=P'(m)/3-g_0u^2/2,\qquad u\Xi=P(m)-(d+g_0m)u^2/2 .        \tag{6}
\]
The prime on $P$ is its polynomial derivative. On a regular arc $m,u,x,y,b,a$ obey an analytic ordinary differential equation, by the moving frame equations, $b'=a/r$ and (6). Work in their field of complex meromorphic germs. Thus algebraic dependence means an actual polynomial identity along the arc.

### The state has transcendence degree at most two

Put $p=x+iy$, so $x-iy=r/p$. Since $a=rb'$ and $H'=-(S+br)b'$, the identity $\Xi=(uH)'-m'a$ gives
\[
 W:=u\Xi=-2u^2[xH+(rb+Ey)b'] .
\]
For $D_0=rb+Ey\ne0$ the second moment therefore gives
\[
 b'=F=-\frac{xH+Q}{rb+Ey},\qquad Q=\frac{P(m)}{2u^2}-\frac{d+g_0m}{4}.   \tag{7}
\]
On functions of $u,p,m$ the arclength derivative has the form $X_0+bV$, where $X_0$ is independent of $b$, $V=ip\partial_p$, $Vx=-y$ and $Vy=x$. The compatibility equation is
\[
 r[(X_0+bV)F+F_b F]+r'F=\Phi .                                    \tag{8}
\]
The partial derivatives are computed first in rational expressions in the state variables and then evaluated on the trajectory. At fixed $u,p,m$ the leading term of the left side as a rational function of the indeterminate $b$ is $-ry b^2$, since $F=xb+O(1)$. Thus (8) makes $b$ algebraic over $\mathbb C(u,p,m)$. If $D_0$ vanishes identically, $b=-Ey/r$ gives this directly, and the real moment $W=u\Xi$ expresses the degree-$n$ polynomial in (6) algebraically in $u,p$ and their frame derivatives. In particular this case already has transcendence degree at most two.

Suppose now that $u,p,m$ are algebraically independent. Take a place over $m=\infty$ of the algebraic field just obtained, with coefficient field the algebraic closure of $\mathbb C(u,p)$. We use degree to mean leading exponent in $m$ at this place. The elementary rules used here and below are the leading-term rules for algebraic functions in characteristic zero. After a finite ramification they have Laurent series with coefficients in the algebraic closure of the coefficient field. Differentiation in a base variable differentiates the coefficients, while $\partial_m$ lowers degree by at least one. These rules agree with implicit differentiation because derivations extend uniquely to separable algebraic extensions. This is the characteristic-zero Newton–Puiseux theorem applied with a function field as coefficient field. [Kedlaya, introduction](https://www.ams.org/proc/2001-129-12/S0002-9939-01-06001-4/S0002-9939-01-06001-4.pdf)

If $b$ were bounded there, arclength differentiation would preserve boundedness, since the $u,p,m$ velocities are bounded. This contradicts $W=u\Xi$ in (6). Write $b\sim Bm^\alpha$, $\alpha>0$. In (8), after division by $r$, the two terms of highest possible degree are
\[
      -y b^2,\qquad -\frac{r Q^2}{(rb+Ey)^3}.
\]
All other terms, including the right side, have degree at most $\max(\alpha,n-\alpha,n-1)$. To see the bound, write $F=xb+O(1)-Q/(rb+Ey)$ with the bounded rational remainder independent of $m$. The $bV$ derivative of $xb$ gives the first displayed term. In $F_b F$ the product of the two terms containing $Q$ gives the second. The derivative of $Q$ under $X_0+bV$ is $O(m^n)$, since $Q$ is independent of $p$, and the base derivative of $rb+Ey$ at fixed $b$ is $O(b)$. These facts bound all cross terms as stated.

The maximum of $2\alpha$ and $2n-3\alpha$ strictly exceeds that error bound for $1\le n\le3$. Therefore $\alpha=2n/5$, and cancellation gives
\[
    B^5=-\frac{Q_n^2}{r^2y},\qquad Q_n=[m^n]Q .
\]
In particular $VB\ne0$. Arclength differentiation of $Bm^\alpha$ has leading coefficient $BVB$ at degree $2\alpha$, contributed by the term $bV$. But (7) gives $\deg b'\le\max(\alpha,n-\alpha)<2\alpha$. This contradiction establishes the dimension bound.

### A chart adapted to the horizontal Killing momentum

It remains to exclude transcendence degree two with $m,w$ independent. Assume this independence. All state functions are now algebraic over $\mathbb C(m,w)$. Introduce the coordinates and derivative
\[
 r=E-w/4,\quad Y=2wy,\quad N=w',\quad N^2=4w^2r-Y^2,\quad
 \zeta=m-i/w,\qquad \dot h=\frac{dh}{dr}.
\]
Here $w=4(E-r)$ and $r'=-N/4$. In the field of the independent variables $r,\zeta$ we have
\[
 \dot h=\partial_rh+e\,\partial_\zeta h,\qquad
 e=\dot\zeta=-\frac4{w^2}(Y/N+i).
\]
Since $Y'=bw'$, one has $b=-\dot Y/4$. Use the moment combinations
\[
 A=-iN r\ddot Y,\qquad J=32E^2+\dot Y(Y-r\dot Y)+A.
\]
Indeed $S=(Y-r\dot Y)/4$, $16a=iA$ and $J=16(H-ia)$. The two moment equations in this chart are
\[
 \dot A=64i\Phi/N,\qquad
 \dot{(J/w)}=-\frac{64}{N}\left(wP(\zeta)+\frac{2i}{3}P'(\zeta)\right)+i e A.    \tag{9}
\]
For the second one, expansion of the cubic in (6) gives $T'+\zeta a'=wP(\zeta)+(2i/3)P'(\zeta)$, and $T+\zeta a=J/(16w)$.

At a place over $m=\infty$ with coefficient field $\overline{\mathbb C(r)}$, $Y$ must have a pole. Otherwise $N,r',m'$ are bounded, and arclength differentiation preserves boundedness. Both $p$ and $1/p$ are then bounded since $r$ is a nonzero field element. The equation $p'=i(b-2y)p-w/4$ bounds $b$, and therefore $W$, contrary to (6). Conjugating the place if necessary gives $N/Y\to i$ since all the original state variables $m,w,N,Y,b$ are real on the trajectory. Passing from $m$ to $\zeta=m-i/w$ does not change the place. Denote degree at this place by $\deg$, now with respect to $\zeta$. Write
\[
 Y\sim D(r)\zeta^\ell,\qquad \ell>0 .
\]
The coefficient $D$ is algebraic in $r$. The exact identity $N^2=4w^2r-Y^2$ gives $e\sim 8ir/Y^2$. Thus the dot derivative cannot increase degree and acts at each leading degree by ordinary differentiation of the coefficient in $r$.

Since $A,J$ have degree at most $2\ell$, (9) gives $3\ell\ge n$. The leading coefficient of $A$ at degree $2\ell$ is $rDD_{rr}$, and that of $J$ is $D^2(rD_r/D)_r$. The first equation of (9) makes $rDD_{rr}$ a constant, since $\deg(\Phi/N)=n-1-\ell<2\ell$.

We record the elementary algebraic consequence. If $rDD_{rr}=0$ then $D=s+t r$. Otherwise $D D_{rr}=c_1/r$ with $c_1\ne0$. At finite $r\ne0$ there can be neither poles nor zeros. In fact a leading power $\beta$ at a zero would have to satisfy $2\beta-2=0$, but the linear leading power then contributes zero to $D_{rr}$ and the product tends to zero. A pole gives a pole of order greater than two in the product. At $r=0$ the simple pole of the right side forces the leading exponent $1/2$. A finite nonzero value there would require a term with second derivative of order $r^{-1}$, impossible for a Puiseux power. At infinity the same power balance gives $D\asymp r^{1/2}$, the only other possible leading power $r^1$ requiring a nonzero $r^{-2}$ term in $D_{rr}$ from an exponent zero. Consequently $D^2/r$ has no pole or zero on its compact algebraic curve and is constant.

For $D=s+tr$ the leading coefficient of $J$ is $st$, and for $D\propto\sqrt r$ it is zero. If $3\ell=n$, the second equation of (9) would give $(st/w)_r=$ a nonzero constant times $w/(s+tr)$, or $0=$ a nonzero constant times $w/\sqrt r$. At $r=E$ the derivative of $st/w$ has a double pole if $st\ne0$, while $w/(s+tr)$ is bounded. With $st=0$ the left side vanishes identically. Thus $3\ell>n$, the same coefficient equation gives $st=0$, and the possible leading shapes are
\[
                D=c_0 r^\lambda,\qquad \lambda=0,\ 1,\ 1/2,qquad c_0\ne0 .       \tag{10}
\]

### Excluding the two affine shapes together

For $\lambda=0,1$ use the exact factorization
\[
       Y=U+Vr,\qquad UV=-32E^2,\qquad Z=U-Vr .
\]
Choose the algebraic root with $U\sim Y$ if $\lambda=0$ and $Vr\sim Y$ if $\lambda=1$. The leading coefficient of $U$ is constant in $r$ in both cases. Put $h=\dot U/U$ and $B=Z^2 h$. Thus $\deg h<0$ if $h\ne0$. Direct differentiation, using $\dot V=-Vh$, gives the exact identities
\[
 A=r\frac{N/i}{Z}\left(\dot B-\frac{Y}{Z^3}B^2\right),\qquad
 J=A+B-r B^2/Z^2.                                                    \tag{11}
\]
For example $\dot Y=V+Zh$, and $\ddot Y=\dot B/Z-Yh^2$. The choice of $UV$ cancels the constant $32E^2$ in $J$. This factorization is the algebraic form of the two constant-field branches (2).

If $B=0$ then $A=J=0$, contradicting the nonzero polynomial term in (9). Otherwise write $s=\deg B<2\ell$ and denote its leading coefficient by $B_0(r)$. The coefficients of $A,J$ at degree $s$ are $\epsilon r B_{0,r}$ and $B_0+\epsilon r B_{0,r}$, respectively, where $\epsilon=1$ for $\lambda=0$ and $-1$ for $\lambda=1$. Their degrees are at most $s$. The polynomial term in the second equation of (9) has degree $n-\ell$ and $\deg(eA)<s$, hence $s\ge n-\ell$. At degree $s$ the first equation gives $(rB_{0,r})_r=0$. Algebraicity requires $B_0$ constant, since $dr/r$ has no algebraic primitive. Now the second equation at degree $s$ has left side $B_0(1/w)_r\ne0$. This forces $s=n-\ell$ and would make $(1/w)_r$ a nonzero constant times $w/r^\lambda$. At $r=E>0$ the first has a double pole and the second vanishes. This excludes both affine shapes.

### Excluding the square-root shape

For $\lambda=1/2$ use $Z=Y/\sqrt r$, $B=Z\dot Z$ and $j_0=N/(iY)$. Here $Z\sim c_0\zeta^\ell$, $\deg B<2\ell$, and $j_0^2=1-4w^2/Z^2$ with $j_0\to1$. The exact identities replacing (11) are
\[
 \begin{split}
 A&=j_0\left(-Z^2/4+rB+r^2\dot B-r^2B^2/Z^2\right),\\
 J&=32E^2+(1-j_0)Z^2/4+j_0(rB+r^2\dot B)-(1+j_0)r^2B^2/Z^2 .
 \end{split}                                                         \tag{12}
\]
In particular $(1-j_0)Z^2/4=w^2/(1+j_0)\to w^2/2$. We use $A+Z^2/4$ to read off bounded coefficients, with $\dot{(Z^2/4)}=B/2$ exactly. Also $ieA\to2$.

If $s=\deg B>\max(0,n-\ell)$, the coefficient of $\zeta^s$ in $\dot A$ must vanish by (9). From (12) it is
\[
     \mathcal L B_0=(r B_0+r^2 B_{0,r})_r-B_0/2 .
\]
This Euler operator has exponents $-1\pm1/\sqrt2$. A nonzero algebraic function has a rational leading exponent at $r=0$, so its algebraic kernel is zero. Hence $s\le\max(0,n-\ell)$. If $n-\ell>0$, (9) requires $s=n-\ell$ in order that $J$ reach that degree. The first equation still gives $\mathcal L B_0=0$, a contradiction.

It remains that $n-\ell\le0$ and $B$ is bounded, including the possibility $B=0$. Let $B_0$ denote its coefficient at degree zero. The right side of the first equation in (9) has negative degree. Taking degree zero on the left of that equation by (12) gives
\[
          \mathcal L B_0=4w,\qquad B_0=32E-32r/7 .
\]
Indeed $(w^2/2)_r=-4w$, and the displayed particular solution is the unique algebraic one by the kernel calculation. At degree zero $J$ now has coefficient
\[
 J_0=32E^2+w^2/2+rB_0+r^2 B_{0,r}.
\]
At $r=E$ its value is $384E^2/7\ne0$. The left side of the second equation of (9) therefore has coefficient $(J_0/w)_r$ with a double pole at $r=E$. On the right the coefficient is $2$ plus either zero or a constant times $w/\sqrt r$, both regular there. This last contradiction excludes the square-root shape.

We have excluded independent $m,w$. On a real arc with $w'\ne0$ their algebraic dependence gives an algebraic branch $m=m(u)$. Substitution in the energy gives $(u')^2=(4Eu^2-u)/(1+m_u^2)$, with positive denominator. Thus $w,w'$ are algebraically dependent, proving the theorem.

## The meromorphic step on an algebraic arc

Here are details of the implication used from [X59, “Global rigidity for algebraic trajectories”](X59_result.md). We include the argument because it applies locally and the final coefficient comparison also works at multiple roots. On that arc $w,w'$ satisfy an algebraic relation, with $w'\ne0$. Adjoin $y$ by the energy relation to the algebraic function field, put $x=w'/(2w)$, and use the derivation $d/\omega$ with $\omega=dw/w'$. The preceding theorem already gives $m$ algebraic over $\mathbb C(w)$. Thus all quantities used in (6), including $b=2y+y'/x$, are meromorphic on a compact connected algebraic curve. It suffices to show that $S$ has no pole. The valuation estimates that follow use $S=xy'-yx'+(2E-w/4)y$ as well as $H=2E^2-bS$.

At a point where $\omega$ is holomorphic use the possibly ramified local time $t=\int\omega$. A pole of $S$ would give a pole of order greater than two in $\Phi=S''$ in this time. For $w$ finite and nonzero, $x$ and $y$ are $O(1+|t|^{\epsilon-1})$ for some $\epsilon>0$, so $m'=2y/w$ is integrable and (6) bounds $\Phi$. For $w\sim C_1t^{-j}$, $j>0$, one has $x\sim-j/(2t)$, $y=O(|t|^{-\max(1,j/2)})$, and again $m$ is bounded. Thus $\Phi=O(t^{-j})$, sufficient for $j\le2$. If $j>2$, $y^2\sim-w/4$ and $S\sim-wy/4$, whose second derivative has strictly larger pole order than $j$. For $w\sim C_1t^j$, $j>0$, we have $x\sim j/(2t)$, $y\sim\sigma i x$, $m\sim-\sigma i u$, $\sigma=\pm1$. Both $\Phi$ and $T'$ are $O(t^{-j})$ from (1). This suffices for $j\le2$. For $j>2$ the formulas for $b,S,H,T$ successively give
\[
 b\sim\sigma i(j-1)/t,\quad S\sim\sigma i E(j-1)/t,\quad
 H\sim E(j-1)^2/t^2,\quad T\sim E j(j-1)u/t^2 .
\]
This contradicts the bound on $T'$.

At a pole of $\omega$, arclength differentiation does not increase pole orders, and $x$ is bounded. Bounded $w$ gives bounded $y,S$. If $w$ has a pole, $y^2\sim-w/4$ and $S\sim-wy/4$. At a simple pole of $\omega$, differentiation preserves every positive pole order. Thus $m'=2y/w\to0$ implies bounded $m$, whereas $S''$ has pole order greater than that of $w$, contradicting (6).

At a higher pole take a negative power $v_0$ of a local uniformizer, scaled so that $v_0'\to1$. Write $w\sim C_1 v_0^j$, $y\sim Y_1 v_0^{j/2}$, where $j>0$ and $Y_1^2=-C_1/4$. Leading powers with nonzero exponent differentiate by the ordinary power rule. Then $b\sim3y$, $H\sim-3w^2/16$, and
\[
 \frac{(uH)'-m'S'}w=\frac{\Xi}w\sim-\frac{3j}{8v_0}.
\]
The two contributions are $-3j/(16v_0)$ and $-3j/(16v_0)$. By (6), $m$ must be bounded, hence tends to a finite root $m_*$ of $P$. Since $m'\sim(2Y_1/C_1)v_0^{-j/2}$, one must have $j>2$ (a nonzero $1/v_0$ term would require a logarithm). Write $h$ for the multiplicity of this root. The leading terms of $P(m)$ and $m-m_*$ give
\[
 h(1-j/2)=-1,\qquad m-m_*\sim-2hY_1 v_0^{-1/h}/C_1.
\]
Now $(m-m_*)P'(m)\sim hP(m)$. Multiplying the first equation of (6) by $m-m_*$ and using $S\sim-C_1Y_1v_0^{3j/2}/4$ shows that the coefficient of $1/v_0$ in $(m-m_*)S''/w$ is both
\[
 -\frac{h}{8}(3j/2)(3j/2-1)\quad\hbox{and}\quad-\frac{h j}{8}.
\]
The omitted terms involving $u^2$ have strictly smaller order. Equality gives $j=10/9$, contrary to $j>2$. This excludes the last possible pole. Holomorphy on the compact curve now makes $S$ constant.

## Completing the local classification

Suppose first that $w'\ne0$ and $y\ne0$ on an arc. For nonconstant $P$ the dimension theorem and meromorphic step give $S'=0$. Thus $b$ is constant and $\Phi=0$. If $d=g_0=0$ this forces $c=0$, contrary to $P$ being nonconstant. Otherwise $dm+g_0(m^2+u^2)/2=c$ confines the arc to a hyperbolic geodesic. Its unit normal $\nu=\mathcal J v/|v|_g$ is parallel along it. Since $\operatorname{Hess}_g w=wg$, $dw(\nu)$ is constant. The normal component of the magnetic equation gives $b|v|_g=dw(\nu)/2$. Here $|v|_g^2=4E-w$ varies. Hence $b=0$, and $dw(\nu)=0$ makes the tangent vertical, contrary to $y\ne0$. This rules out nonconstant $P$.

Now $c=d=g_0=0$ and $P=k$ is constant. In particular $a=S'$ is a constant, say $a_0$. We show $a_0=0$ even without a period assumption. Suppose $a_0\ne0$ and use $S$ as an affine arclength coordinate. With $Y,N,r$ as above, the identities $S=rb+Y/4$, $H=2E^2-bS$ and $(uH)'=kw+m'a_0$ give
\[
 HN=-kw^3-a_0\left[Y+\frac{w(2S-Y/4)}r\right],
 \qquad b=(S-Y/4)/r,\qquad N^2=4w^2r-Y^2 .                          \tag{13}
\]
If $r,S$ are algebraically independent, squaring the first equation makes $Y$ algebraic over their field. Its degree-four coefficient is nonzero, since $H$ is affine in $Y$ with slope $S/(4r)$. At a place over $S=\infty$ with coefficient field $\overline{\mathbb C(r)}$, bounded $Y$ gives $H\sim-S^2/r$ and $N\sim 2a_0w/S$ by (13). The derivative $(-N/4)\partial_r+a_0\partial_S$ then sends bounded $Y$ to a function tending to zero, whereas $Y'=bN\to 2a_0w/r$. Thus $Y$ has a pole. Write $\ell=\deg_S Y>0$. Then $N\sim\pm iY$ and (13) gives $\deg_S H\le\max(1-\ell,0)$. From $H=2E^2-S(S-Y/4)/r$ it follows that $\ell=1$, $Y=4S+O(S^{-1})$, and $b=O(S^{-1})$. Since $b'=a_0/r$, necessarily $b\sim B(r)/S$ and
\[
                    \mp i B_r=a_0/r .
\]
This would give an algebraic primitive of $dr/r$. Consequently $r$ is algebraic over $\mathbb C(S)$. Equation (13) makes $Y,N$ algebraic there as well.

At arclength infinity $S=a_0s+\mathrm{constant}$ has a pole. If $w$ is bounded there, $x=w'/(2w)$ is bounded, and so are $y$ and $S$. If $w\sim C_1s^j$, $j>0$, the same power calculation as in the meromorphic step gives $\Xi/w\sim-3j/(8s)$, whereas $\Xi/w=k$ is constant. Both alternatives are impossible. Thus $a_0=0$.

It follows that $b,H$ are constant on the regular arc and $k=H u u'$. If $H\ne0$, the separated energy equation in (4), valid for any constant $b$ with $P_0=2wy-bw$, would make
\[
       (u u')^2=4Eu^4-u^3-u^4(b+P_0u)^2
\]
constant throughout an interval of $u$ values. Its nonzero cubic coefficient forbids this. Hence $H=0$ and $k=0$.

For completeness, the exceptional directions introduce no additional moving solutions. On an arc with $w'\ne0$, $y$ cannot be identically zero. Otherwise $m=m_0$, $b=0$ by the equation for $y'$, and $a=0$, $H=2E^2$. The first moment forces $g_0=0$, and the second gives $2E^2u u'=k+2cm_0-d(m_0^2+u^2)/2$. Squaring contradicts $(u')^2=4Eu^2-u$ by the same cubic coefficient. Thus a nonconstant $w$ has a subarc of the type already treated. On a connected regular component the analytic frame system propagates its constant $b$ and $H=0$. At such an arc $S=2E^2/b\ne0$, and the smooth expression for $S$ vanishes at any stop. Consequently the component cannot end at an interior stop. A regular component with $w$ constant has constant nonzero $y$, so is a helix and cannot end at a stop either. Along it $m$ varies affinely, and the moments give $d=g_0=c=k=0$ by comparing coefficients of $m$. This proves the classification, including for smooth data which were not initially assumed analytic at a stop.


## What extends when the energy varies

**A magnetic obstruction for the full first equation.** For $(a_F,a_G)\ne(0,0)$ there is no magnetic action with the hyperbolic kinetic metric and any position potential whose local flow satisfies even the first original equation on an open subset of $TH^2$. The value of $I$ may vary between trajectories. Indeed, for a natural magnetic flow $\nabla_s v=-\nabla U+B\mathcal Jv$, the original quantity is
\[
 I=g(X,v)-a_F m-a_Gj,\qquad X^\flat=\tfrac u4(dw-2dU),
\]
by differentiating $E=(|v|_g^2+w)/4$. The part of $I'$ quadratic in velocity is $\tfrac12(\mathcal L_Xg)(v,v)$. Therefore $X$ is Killing. Moreover $d(wX^\flat)=0$. The general local hyperbolic Killing field is
\[
 X=[\alpha+\beta m+\delta(m^2-u^2)]\partial_m+u(\beta+2\delta m)\partial_u .
\]
These three generators follow from the translations, dilations and special conformal isometries, and exhaust the fields since a Killing field is determined by its value and skew derivative at one point. The $dm\wedge du$ coefficient in $d(wX^\flat)$ is $3(\alpha+\beta m+\delta m^2)/u^4+\delta/u^2$. Thus $X=0$, and conservation of $I$ for an open interval of directions would require $d(a_Fm+a_Gj)=0$, which forces $a_F=a_G=0$. This applies in particular to the stellarator-symmetric parameters.

The spatial rod balance also has a variable-energy extension. On a regular trajectory let $\lambda=E'/(2r)$ and define $b$ by $\nabla_s v=-\nabla w/2+\lambda v+b\mathcal Jv$. For $\mathbf F=(w/2-E)\mathbf t+\kappa'\mathbf n+\kappa y\mathbf b_{\rm Fr}$ the exact balances are
\[
 |\mathbf F|=E,\qquad \mathbf G'=\mathbf t\times\mathbf F,\qquad
 \mathbf F'=b\mathbf G'+\lambda(\mathbf F-E\mathbf t).
\]
They follow from $p'=i(b-2y)p-w/4+\lambda p$. The formula above, $S=rb+wy/2$ and the imaginary flux displayed below give an analytic first-order system on $r>0$. Its variables are $m,u,p,S,S'$, and the flux determines $S''$. Hence identities on open arcs propagate along connected regular components.

For even $\kappa,\tau$, $\lambda$ is odd and $\rho=\exp(-\int_0^s\lambda)$ is periodic. With the dilation Killing field $D_1=m\partial_m+u\partial_u$, the hyperbolic balance becomes
\[
       (\rho g(D_1,v)-\rho b\,mw)'=\rho w/2-(\rho b)'mw .
\]
This uses $D_1w=-w$ and $g(D_1,\mathcal J v)=(mw)'$. In particular a regular loop in this symmetry class with $b'=\lambda b$ cannot close. For constant $b$, after centering $m$ to be odd, the first equation gives $E'=amw$ when $a_G=0$. The identity then requires $ab<0$, since $\int \rho w=-ab\int\rho m^2w^2/r$.

**Every closed spherical space axis is a circle, for all seven constants.** In fact the first equation suffices whenever $(a_F,a_G)\ne(0,0)$. Write $V=I+a_Fm+a_Gj$, so $E'=wV$. For a spherical axis the hyperbolic height $u$ is a smooth function of $m$ and $j=(m^2+u^2)/2$ is strictly convex in $m$.

Indeed let $O$ be the sphere center and $R$ its radius. Differentiating $|O-\gamma|^2$ twice gives $O-\gamma=\rho\mathbf n+h\mathbf b_{\rm Fr}$ with $\rho=1/\kappa>0$. Frenet differentiation gives $\rho'=h\tau$, $h'=-\rho\tau$. Write $\rho=R\cos\theta$, $h=-R\sin\theta$ with $-\pi/2<\theta<\pi/2$. Then $\theta'=\tau$, $u=R^2\cos^2\theta$, and $m$ equals a primitive of $2R^2\cos^2\theta$ in $\theta$, up to a constant. In particular $dm/d\theta=2u>0$ as a relation on the supporting graph, even if the trajectory turns. Hence
\[
       u_m=-\tan\theta,\qquad
       j_{mm}=1+u_m^2+u u_{mm}=\tfrac12\sec^2\theta>0.
\]
At both extrema of a nonconstant periodic $m$, $m'=u'=0$ gives $E'=0$. Thus $V$ vanishes at both endpoints of its $m$ interval. For $a_G\ne0$ strict convexity or concavity makes $V$ have one strict sign throughout the interior, contradicting $\oint Vw\,ds=0$. For $a_G=0$, $a_F\ne0$ a nonconstant affine $V$ cannot vanish at both ends. Constant $m$ gives constant $\theta$ and the spatial circle. The remaining parameters $a_F=a_G=0$ are covered by the main classification. The same endpoint proof applies to any smooth hyperbolic graph $u=U(m)$ on which $m^2+U(m)^2$ is strictly convex or strictly concave.

**A closed-orbit result for the stretch sector.** Suppose $a_G=0$, $a=a_F\ne0$, and the hyperbolic image lies on any nondegenerate Euclidean conic, including an ordinary hyperbolic circle. Then every closed solution is a circle in space. There is no assumption on the speed, the two forcing constants, or symmetry of the traversal.

The first equation alone deals with every image that is a proper compact arc of the conic. More generally, any nonstationary stretch solution whose entire image is a compact embedded interval must meet the vertical line $m=m_*=-I/a$ in at least three distinct image points. Indeed at either endpoint the derivative along the supporting smooth curve must vanish, so $E'=0$ and $m=m_*$. Also $0=\oint E'\,ds=a\oint(m-m_*)w\,ds$, so $m-m_*$ must take both signs and have a further zero in the interior. If $m$ is constant the planar argument already gives a circle. A nondegenerate conic has at most two intersections with a line. Its only other possible compact connected nontrivial image is an entire ellipse contained in $H^2$. It remains to consider that case.

On a regular moving subarc let $\ell$ be signed hyperbolic arclength on the ellipse, $t$ its oriented unit tangent, $k_h$ its signed geodesic curvature, and $v_0=\ell'$. Put $D_K=g(\partial_m,t)$ and $V=I+am$. From $4E=v_0^2+w$ and $E'=Vw$ one obtains the differential identity
\[
       2v_0^2\,dv_0+v_0\,dw=4Vw\,d\ell.                           \tag{14}
\]
The imaginary flux from X59 is
\[
 c=uS''-3V(y'+2xy)+a u\{3x'+(x^2-11y^2)/2\}+dm+g_0j .
\]
Here $S=k_hv_0^3/4+D_Kv_0/8$ by the intrinsic formula for $S$. All the shape coefficients are algebraic functions on a finite cover of the ellipse, because $d\ell=\sqrt{dm^2+du^2}/u$ and differentiation in $\ell$ preserves that field. The flux is rational in $v_0$ over this field. Indeed $x,y$ are linear in $v_0$ and $v_0'=2Vw/v_0-w_\ell/2$. The coefficient of $v_0^5$ in $S''$ is $k_{h,\ell\ell}/4$, whereas the other terms of the flux outside $uS''$ have degree at most two. If $k_{h,\ell\ell}$ vanishes identically, $k_h$ is constant by periodicity of hyperbolic arclength on the shape. In this case $D_{K,\ell}=k_h w_\ell$ by the Killing identity. The top term of $S'$ is then $-k_h w_\ell v_0^2/4$, yielding coefficient $-k_h w_{\ell\ell}/4$ at degree three in $S''$. This coefficient is nonzero somewhere since a closed ellipse has nonconstant height and cannot be a hyperbolic geodesic. Thus in either case the constant flux gives a nonzero algebraic equation for $v_0$. We may read (14) as an identity of meromorphic differentials on a compact curve.

At an infinity point of a noncircular ellipse, $u$ has a pole and $m=\lambda u+O(1)$, with a nonreal slope $\lambda$ and $1+\lambda^2\ne0$. In fact the two slopes solve the leading real positive-definite quadratic of the ellipse, and the pair $\{i,-i\}$ occurs precisely for a circle. Then $4Vw\,d\ell=4V\sqrt{1+m_u^2}\,du/u^2$ has a simple pole with nonzero residue. The differential $dw$ is holomorphic. A pole of $v_0$ of order $h$ would give $2v_0^2\,dv_0$ a pole of order $3h+1$ which neither remaining term can cancel. Bounded $v_0$ makes the left side holomorphic, again impossible. These arguments persist on the finite cover.

In fact the noncircular-ellipse argument gives a local obstruction for algebraic paths of any degree. If a moving solution arc lies on an irreducible real plane curve with defining polynomial $Q(m,u)$, then the highest homogeneous part of $Q$ must have the form
\[
                    C m^h u^k(m^2+u^2)^l
\]
for nonnegative integers $h,k,l$. To see this, suppose a point at infinity has $m/u\to\lambda$ with finite nonzero $\lambda\ne\pm i$. On any branch there, $u$ has a pole, $m_u\to\lambda$, and $d\ell=\sqrt{1+m_u^2}\,du/u$ has nonzero residue, also after passage to a finite cover. The algebraicity argument for $v_0$ needs no periodic traversal here. If $k_{h,\ell\ell}=0$, then $dk_h=C_1d\ell$ forces $C_1=0$ by residues. A constant $k_h=0$ is excluded since hyperbolic geodesics are vertical lines or semicircles normal to the boundary, all with other infinity directions. Also $w_{\ell\ell}=0$ would give $dw=C_2d\ell$, hence $C_2=0$, impossible since $u$ has a pole. Thus the degree-five or the degree-three coefficient of the flux above always makes $v_0$ algebraic. But the right side of (14) has a simple pole with nonzero residue, and the same pole-order comparison excludes $v_0$. The only remaining projective infinity directions are $m=0$, $u=0$, and $m=\pm i u$. The highest homogeneous part factors over $\mathbb C$ into the corresponding linear factors, with equal multiplicities for the conjugate pair because $Q$ is real. The real arc includes nonsingular real points, so an irreducible real defining polynomial here is also complex irreducible.

For a Euclidean circle, at a finite point with $u\ne0$ the right side of (14) is holomorphic, and at an infinity point it has at most a simple pole because $m=O(u)$ and $d\ell=O(du/u)$ there. Thus $v_0$ can have a pole only above $u=0$. At either point there, $m$ is nonreal because the circle lies strictly above the real axis, and $1+m_u^2$ is finite and nonzero by the circle equation. Therefore
\[
      U=4Vw\,d\ell/dw=U_*+O(1/w),\qquad U_*\ne0 .
\]
If $v_0$ has a pole, (14) gives $dw/dv_0=2v_0^2/(U-v_0)\sim-2v_0$, whence $w\sim-v_0^2$. In the exact division
\[
        \frac{dw}{dv_0}=-2v_0-2U-\frac{2U^2}{v_0-U}
\]
the coefficient of $1/v_0$ is therefore $-2U_*^2$. This would give the exact differential $dw$ a nonzero residue. Hence $v_0$ is holomorphic on the compact curve and is constant. On each real regular component the hyperbolic speed is consequently constant, so a positive-speed component cannot end at a stop. The constant-speed calculation recalled below rules out a closed positive-speed solution. Zero hyperbolic speed gives the spatial circle. This proves the assertion and in particular treats stellarator-symmetric loops of elliptic hyperbolic shape.

**Every Euclidean ellipse gives circle rigidity for all seven constants.** This includes every hyperbolic metric circle. First take an ellipse strictly inside the upper half-plane, with center $(m_c,u_c)$. It remains to consider $a_G\ne0$. Put $V=I+a_Fm+a_Gj$. Equation (14) still holds.

We first show the signed speed $v_0$ is again algebraic. With $v$ an independent speed variable, the derivative on the shape field extended by $v$ is
\[
       D=v\partial_\ell+(-w_\ell/2+2Vw/v)\partial_v .
\]
Let $D_0$ denote the same derivative with $V=0$. Both raise degree in $v$ by at most one, and $D-D_0$ lowers it by at least two. Since $p,\bar p$ are linear in $v$, their arclength jets of order $j$ have degree at most $j+1$, and switching $D$ to $D_0$ changes a jet of order $j\ge1$ only in degrees at most $j-2$. In the supplied polynomial the jet weight is at most six in the parameter-free terms and at most three in every term involving the constants, assigning weight $j+1$ to each jet. These weight bounds are also checked in the script. Thus all coefficients of degree four or higher in $w\operatorname{Im}\hat P/8$ agree with the parameter-free calculation using $D_0$.

The latter is exactly $D_0(u D_0^2 S)$ by (1), since $D_0$ preserves $4E=v^2+w$. From $S=k_hv^3/4+D_Kv/8$ its degree-six coefficient is $(u k_{h,\ell\ell})_\ell/4$. This is nonzero for every noncircular ellipse. Otherwise $k_{h,\ell\ell}=C_1 w$, whose integral around the ellipse gives $C_1=0$ and hence constant $k_h$. In Euclidean arclength $s_e$, the hyperbolic curvature formula $k_h=u k_e+\nu_u$ for Euclidean curvature $k_e$ and Euclidean unit normal $\nu$ gives $dk_h/ds_e=u\,dk_e/ds_e$. A noncircular ellipse has nonconstant Euclidean curvature.

For a Euclidean circle of radius $R$, the same formula gives the constant $k_h=u_c/R$ for its positive orientation. Using $D_{K,\ell}=k_hw_\ell$ as above, the degree-four coefficient is $-k_h(u w_{\ell\ell})_\ell/4$. It is nonzero as a function on the shape. Indeed $u w_{\ell\ell}=C_1$ would give $w_{\ell\ell}=C_1 w$, whose integral around the circle forces $C_1=0$ and then constant $w$. The full imaginary equation is therefore a nonzero rational equation for the speed.

On a noncircular ellipse take a point at infinity and set $t=1/u=w$. One has
\[
 m=\lambda u+\mu+O(1/u),\qquad
 \mu=m_c-\lambda u_c,\qquad m_u=\lambda+O(1/u^2),
\]
since the centered equation is a homogeneous positive-definite quadratic equal to one. Its two distinct slopes $\lambda$ are nonreal and $1+\lambda^2\ne0$. The differential on the right of (14) is
\[
 4V\sqrt{1+m_u^2}\,du/u^2
 =-4\sqrt{1+\lambda^2}\left[
     \frac{a_G(1+\lambda^2)}{2t^2}
      +\frac{\lambda(a_F+a_G\mu)}t+O(1)\right]dt .
\]
Its residue is nonzero because $u_c>0$ makes $\mu$ nonreal. A double pole on this side forces $v_0$ to have leading degree $t^{-1/3}$ by comparing $2v_0^2 dv_0$ and $v_0\,dt$. On the finite cover $v_0\,dt$ is then holomorphic and $2v_0^2 dv_0$ is exact. Their sum has zero residue, giving a contradiction.

For a Euclidean circle, $j=m_c m+u_c u+(R^2-m_c^2-u_c^2)/2$ makes $V$ affine in $m,u$, and the earlier circle residue proof now applies. At its infinity points $V=O(u)$ by affinity. At $u=0$ the two values of $m$ are nonreal conjugates, and $V$ cannot vanish at either. Otherwise its real affine expression would vanish at both, making $V=a_Gu_c u$ on the entire circle, contrary to $\oint Vw\,ds=0$. Thus $U_*\ne0$ at both points and the same exact-differential argument forces constant speed on every regular component. A positive constant speed would give $r>0$ constant on the full loop and $x=2V$. At an extremum of $m$, $y=0$, $x\ne0$ and $x'=0$ by $r'=0$. Differentiating $x=2V$ there instead gives $x'=-4a_Gu^2 x\ne0$. This proves the assertion for an ellipse inside the upper half-plane.

Finally suppose the ellipse meets the boundary, so its compact real image in $H^2$ is a proper arc or a point. On a noncircular ellipse the degree-six coefficient is still nonzero. In fact $d/d\ell=u\,d/ds_e$ and $k_h=u k_e+\nu_u$ are smooth up to a real point with $u=0$. If $u k_{h,\ell\ell}$ were constant it would vanish there. Then $k_{h,\ell}$ would be constant on the positive-height arc and also vanish at its boundary. This would force constant Euclidean curvature. Thus the residue comparison at infinity still applies, forcing $a_F+a_G(m_c-\lambda u_c)=0$. Since $\lambda$ is nonreal and the constants are real, this requires $u_c=0$ and $a_F=-a_Gm_c$. Now $V$ is a constant plus $a_G[(m-m_c)^2+u^2]/2$. A nonstationary compact arc must contain at least three distinct zeros of $V$, by the two endpoints and the weighted mean argument above. But a circle centered at $(m_c,0)$ meets the noncircular ellipse with the same center in at most four points in opposite pairs, of which at most two have positive height. This rules out the arc.

On a Euclidean circle meeting the boundary, $V$ is affine on the shape, so three distinct zeros force $V$ to vanish identically. Its $u$ coefficient gives $a_Gu_c=0$, hence $u_c=0$. The positive part of the circle is a hyperbolic geodesic, already excluded for all constants by the reflection argument of X59. [X59, “Mirror symmetry”](X59_result.md)

## An obstruction to elliptic integration in the stretch sector

**Theorem.** Suppose $a_G=0$, $a=a_F\ne0$, with arbitrary remaining constants. A closed solution is a circle if either of the following holds.

1. Its squared curvature $w$ is a finite Fourier series in arclength.
2. Its squared curvature is algebraic over an elliptic function field of arclength.

There is no corresponding assumption on torsion or on $m$. More generally, put $w$ on a compact algebraic time curve whose arclength differential $\omega$ is holomorphic or has only simple poles. The same rigidity holds if the poles of $w$ are all poles of $\omega$, or if none of them are poles of $\omega$. For instance it also holds for $w$ rational in $e^{2\pi i s/L}$ and bounded at zero and infinity. All statements about algebraic temporal data concern analytic branches, with the given smooth periodic values on the real loop. A smooth branch of an algebraic equation in one analytic variable is analytic, by the local Puiseux theorem.

**A linear differential operator on torsion.** Write $V=I+am$, $G=x^2+w/4$ and $D=2x^2+w/4-x'$. The first equation and $m'$ give
\[
       2yy'=wV-G',\qquad V'=2ay/w .
\]
The imaginary flux in the preceding section simplifies to
\[
   c=u\left[(xy'+Dy)''-3(G'y)'
                +a\left(3x'+x^2/2+y^2/2\right)\right]+dm+g_0j .       \tag{15}
\]
In fact $S=xy'+Dy+2y^3$. Differentiate $(2y^3)'=3(wV-G')y$ once and use $w'=2xw$ and $V'=2ay/w$. This cancels both terms multiplied by $-3V$ in the original flux. Integration gives the following normalization even at variable energy, with all integrals taken in $ds$,
\[
 c\oint w=d\oint mw+g_0\oint jw+\tfrac a2\oint(x^2+y^2).
\]

Let $K_0$ be the given temporal differential function field containing a nonconstant $w$, taking a finite algebraic extension to include $w$ if needed. We claim $y,V$ are algebraic over $K_0$. Work on an arc with $x,y\ne0$. Such an arc exists unless $y\equiv0$, since the nonconstant analytic $w$ has isolated critical points. For $y\equiv0$, periodicity gives $E'=0$ and the extrema of $w$ give constant $w$. If $y$ is already algebraic, $V$ follows from the first equation. Otherwise treat $y$ as transcendental. Using $y'=(wV-G')/(2y)$ and $V'=2ay/w$ in (15) makes it a polynomial equation for $V$ over $K_0(y)$. Its cubic coefficient, from $uxy'''$, is $3uxw^3/(8y^5)\ne0$. Thus $V$ is algebraic there. Take a place over $y=\infty$ with coefficients in $\overline{K_0}$, and write $\alpha=\deg_y V$. The arclength derivative is the coefficient derivation plus $y'\partial_y$. The relation $V'=2ay/w$ forces $1\le\alpha\le2$. Indeed for $\alpha<1$ differentiation gives degree below one, and for $\alpha>2$ the contribution from $y'\partial_y V$ has degree $2\alpha-2>\alpha$. In particular the derivation cannot increase degree.

The differentiated terms in (15) now have degree at most one. Thus $auy^2/2$ must cancel against a term involving $V$ in $dm+g_0j$. If $g_0\ne0$ this forces $\alpha=1$ and $V\sim B y$ with $B^2=-a^3u/g_0$. Since $y'=O(1)$ the leading coefficient relation in $V'$ gives $B'=2au$. Differentiation of $B^2$ yields $B'=-xB$ and hence $x^2=-4g_0 u/a$. This is impossible for nonconstant periodic $w>0$ by evaluating at an extremum. The identity on an arc extends analytically in the given $w$. If $g_0=0$, cancellation requires $d\ne0$, $\alpha=2$ and $V\sim B y^2$ with $B=-a^2u/(2d)$. The degree-two coefficient of $V'$ gives $B'+wB^2=0$, making $u'/u$ a nonzero constant, again impossible. This proves the claim. All subsequent computations are therefore on a compact algebraic curve with meromorphic $w,x,y,E,V,m$ and arclength derivative $d/\omega$. The pullback of a holomorphic differential is holomorphic, and a simple pole remains simple under a finite cover.

**At a simple pole of $\omega$, $r=x^2+y^2$ is bounded.** Here $x=w'/(2w)$ is bounded and differentiation preserves the order of every pole. Suppose $y$ has a pole. From $V=x/2+u r'$ and $V'=2a u y$, $u y^2$ must be bounded, since otherwise $V$ and $V'$ would have the pole order of $uy^2$, strictly greater than that of $uy$. Thus $w$ has a pole, $V,m$ are bounded, and at leading order $w'/w\to\gamma$, $y'/y\to\delta$, where $\gamma\ne0$ and $0<\delta/\gamma\le1/2$ is the ratio of pole orders. In (15), the terms involving differentiation of $wy/4$ and $w'y/4$ contribute at the order of $y$ a coefficient
\[
                    (\gamma+\delta)(\delta-2\gamma)/4 .
\]
All other terms are $o(y)$, since derivatives do not increase pole orders and $u y^2$ is bounded. The coefficient is nonzero, a contradiction.

**At a holomorphic point of $\omega$, $E$ is bounded.** Put $t=\int\omega$ locally, with $t=0$ at the point. Suppose $E\sim E_0t^{-h}$, $h>0$, and write $w\sim W t^{-j}$, with $j=0$ including finite nonzero $w$. The exact relation
\[
                   2a y=E''-2xE'
\]
follows from the two first-order identities above. Unless $j=h+1$, it gives $y\sim h(h+1-j)E_0t^{-h-2}/(2a)$. The energy then requires $j=2h+4$ to cancel $y^2$. Thus any remaining possibility has $j>1$, $j>h$ and bounded $V=E'/w$. In particular bounded $w$ suffices for the assertion immediately.

If $j>2$, then $y^2\sim-w/4$ and $S\sim-wy/4$ since $xy'-yx'=O(y/t^2)$. In the original flux $uS''$ has pole order $j/2+2$, while $V(y'+2xy)$ has order at most $j/2+1$ and the other terms are bounded. For $1<j<2$, use $r\sim-w/4$, $x\sim-j/(2t)$ and $y/x\to\sigma i$, $\sigma=\pm1$. The identity $xy'-yx'=x^2(r/x^2)'/(2y/x)$ gives $xy'-yx'\sim-\sigma i(2-j)r/(2t)$. Hence $S\sim-\sigma i r/t$ and $uS''$ has pole order three, greater than that of any other flux term. For $j=2$ with $W\ne-4$, $y\sim Y_0/t$ with $Y_0\ne0$, so $xy'-yx'=o(t^{-3})$ and $S\sim-wy/4$ gives the same contradiction.

This leaves $j=2$, $h=1$, $W=-4$. Then $y=o(t^{-1})$. If $y\sim Y_0t^{-q}$ had a pole with $0<q<1$, $x\sim-1/t$ and $E+r\sim1/t^2$ would give $S\sim qY_0t^{-q-2}$. The pole order $q+2$ of $uS''$ again exceeds that of all other terms. Thus $y$ is bounded, $V\to V_*\ne0$, $m-m_*=O(t^3)$, and $m_u=m'/u'=O(t)$. On a finite cover take the signed speed $v_0$ with $v_0^2=4E-w\sim-w$. Equation (14) holds on every algebraic arc, and its coefficient $U=4Vw\,d\ell/dw=\pm4V\sqrt{1+m_u^2}$ is $U_*+O(1/w)$, $U_*\ne0$. The nonzero residue of $dw$ computed after (14) is a contradiction. This proves boundedness of $E$.

For elliptic temporal data $\omega$ is everywhere holomorphic, so $E$ is constant. Then $E'=wV$ implies constant $m$ and $y=0$. This contradicts the choice of an arc with $y\ne0$. For a finite Fourier series take the base variable $z_0=e^{2\pi i s/L}$. The form $\omega=L\,dz_0/(2\pi i z_0)$ has only simple poles over zero and infinity, and $w$ has no poles away from these fibers. At holomorphic points of $\omega$, bounded $E,w$ bound $r$. At its poles, the simple-pole argument bounds $r$. Consequently $r$ is constant on the compact curve. On the real regular component that positive constant propagates by the analytic system above, and the component cannot end at $r=0$. The constant-speed result therefore applies to the whole loop. The same reasoning works whenever all poles of $w$ lie over poles of $\omega$. If their pole sets are disjoint, $E$ is bounded at holomorphic points of $\omega$ by the finite-time argument and at its poles by boundedness of $r,w$. Again $E$ is constant. For the omitted case of constant $w$, the first equation integrates to a relation $(m')^3=F(m)$, so a nonconstant periodic $m$ would have incompatible crossing directions at a regular level.


### A necessary parameter value for a rational or algebraic Fourier parametrization

More generally take $w$ algebraic over $\mathbb C(z_0)$, $z_0=e^{i\nu s}$ with $\nu=2\pi/L$, allowing poles at arbitrary points. The same field argument applies to $y,V$. If the closed axis is noncircular, $w$ must have a pole over zero or infinity and also a pole elsewhere. At the former pole write $w\sim W z_0^\ell$ where $\ell\in\mathbb Q\setminus\{0\}$ is signed. Then
\[
       a_{FFF}=3I^2-\tfrac{9}{16}\nu^2\ell^2 .
\]
In particular $a_{FFF}\ge3I^2$ excludes every such noncircle. For a rational function of $z_0$ the exponent is an integer.

Indeed $x\to i\nu\ell/2$, $y$ is bounded by the simple-pole argument, and $V=x/2+u r'\to V_*=i\nu\ell/4$. Write $m_*=(V_*-I)/a$. In the real balance underlying X59's (21) the primitive has leading terms $u^2(H'-2xH-2yS')+6uVE$, with the rest bounded when $u\to0$ and $m,V,p,p'$ are bounded. Since $H=O(w^2)$ and $S=O(w)$, the primitive is bounded and its derivative tends to zero. Its derivative on solutions is
\[
 -a_{FFF}/2+6V^2-3amV+\tfrac32a^2(m^2+u^2)+3a u^2(S+2Ey).
\]
Taking the limit yields $a_{FFF}=12V_*^2-6am_*V_*+3a^2m_*^2=9V_*^2+3I^2$. The script also checks this boundary identity directly at $u=0$, where the derivatives of $p$ tend to zero. [X59, real balance preceding (21)](X59_result.md)

### The constant-speed endpoint

For reference, this is the constant-speed calculation of X59, with its two real coefficients independently checked in the accompanying script. Suppose $r=q_0>0$ is constant and $a_G=0$, $a_F=a\ne0$. Set $\beta=-2a$. The first equation gives $x=2V=-\beta(m-m_0)$, $x'=-2\beta u y$. Thus $y'=2\beta ux$ where $y\ne0$, and everywhere by analyticity of a regular solution. The identically zero alternative is planar. Hence $y=c_0-\beta u$ and $p'=2i\beta u p$. The direction of $p$ makes full turns around a period, so $c_0^2>q_0$ by positivity of $u$.

Substitution into the imaginary flux gives a constant plus $(2c_0^2+q_0/4)y+dm+g_0j$. For example $S=2q_0 c_0+wy/4$ and $(wy)'=2c_0 w x$. The coefficients of $x,y$ on their circle must vanish, giving $d=-m_0g_0$ and $g_0=\beta^2(2c_0^2+q_0/4)/c_0$. The real equation averaged at the two values of $x$ over the same $y$ is a polynomial in $y$, using $x^2=q_0-y^2$. Its coefficient at $y^4$ is $-192(c_0\beta-2c_0^2q_0+q_0^2)/\beta^2$. Setting this to zero and substituting in the $y^2$ coefficient gives
\[
 \frac{2(32c_0^4-38c_0^2q_0+7q_0^2)}{q_0(2c_0^2-q_0)}>0 ,
\]
since the polynomial in the numerator equals $q_0^2+26q_0(c_0^2-q_0)+32(c_0^2-q_0)^2$. This contradicts the real equation. [X59, “Constant hyperbolic speed”](X59_result.md)

### The sign issue in the real period balance

Even with stellarator symmetry, the first equation, the imaginary moment and periodicity of the intrinsic data allow either sign for the right side of X59's real period identity. Set $x^2+y^2=1$ in the preceding constant-speed family, with $c_0=2$, any $\beta>0$, $a=-\beta/2$, $m=-x/\beta$, $u=(2-y)/\beta$. Evolve $(x,y)$ by $2(2-y)(-y,x)$ from $(0,1)$. This gives even $\kappa,\tau$, odd $m$, $I=0$, and the imaginary equation holds with $d=0$, $g_0=33\beta^2/8$. If angular brackets denote arclength means, the number required of $a_{FFF}$ by the period identity is
\[
 3a^2\langle3m^2+u^2\rangle+3a\langle(4uE+u'')m'\rangle
   =6\sqrt3-\frac{27}{4}-\frac{21\sqrt3}{\beta}.
\]
For the evaluation set $y=\cos\theta$ and weight angular means by $(2-y)^{-1}$. This gives $\langle y\rangle=2-\sqrt3$ and $\langle y^2\rangle=4-2\sqrt3$. The second term uses $\langle m'\rangle=0$, $4uE+u''=1+4u(2+2y-2y^2)$ and the unweighted mean of $(2-y)y(2+2y-2y^2)$, which is $7/4$. The result changes sign as $\beta$ varies. As the constant-speed calculation shows, these examples fail the pointwise real equation. This identifies the limitation of an argument using only that period balance on the first two equations. [X59, equation (21)](X59_result.md)

## Exact checks

The accompanying [check.py](check.py) verifies the algebraic identities directly. Run from this directory with the supplied environment.

```sh
taskset -c 16-19 ~/Code/lanes/.venv/bin/python check.py
```

## What remains open

The unrestricted seven-constant circle question remains open here. In particular the arguments for $a_F\ne0$ do not classify all stellarator-symmetric solutions or produce an action on the full variable-energy phase space. For $a_F=a_G=0$ the result is global, so the near-circle question in that sector needs no smallness assumption. The general-parameter near-circle target is not independently resolved here.

For the variable-energy problem I would next combine (15) with the real balance in X59, looking for a second equation with the same cancellation of high powers of torsion. One precise intermediate target is to bound the transcendence degree of $(w,w',y,m)$ on a moving arc when $a_G=0$, as the two moments did in the constant-energy problem. The temporal obstruction still permits an algebraic time curve with higher-order poles of $ds$, or with poles of $w$ both over simple poles of $ds$ and elsewhere. I did not pursue an isospectral deformation of the parallel normal frame. There is a concrete starting point. With $\Theta'=\tau$, let $F=\kappa e^{i\Theta}$, $G=zF$ and $\alpha=p e^{2i\Theta}$. From $z'=-2iup$ and the variable-energy frame equation,
\[
 F'=\alpha\bar F,\qquad G'=\alpha\bar G,\qquad
 \alpha'=(\lambda+i b)\alpha-F^2/4,\qquad \operatorname{Im}(\bar F G)=1 .
\]
The real linear system for the two columns has trace zero, and their three symmetric inner products are exactly $w,mw,(m^2+u^2)w$. I would look for a deformation of this system that recovers the two variable-energy fluxes.
