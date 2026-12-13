# A smooth filled base for the closed-line construction

**CLAIM.** The nonlinear loss of rotation in [closed.md](closed.md) can be realized in a **filled Euclidean solid torus**, with nonvanishing field including on the magnetic axis. The resulting field is angular QS on an open interval of regular pressure tori with nonconstant strength, nonzero finite rotational transform and nonzero transform derivative, and has no Euclidean rotation on the full domain. This would answer [Question 2.a](../../OPEN_QUESTIONS.md#2a-can-quasisymmetry-hold-on-an-interval-of-flux-values) positively and [2.c](../../OPEN_QUESTIONS.md#2c-does-quasisymmetry-on-one-flux-surface-force-zero-magnetic-shear-there) negatively. The argument below supplies precisely the inner filling needed for the nonlinear theorem. It does not impose QS outside the selected interval.

In a toroidal vacuum field we may choose a nonconvex rotational meridian. Turn on poloidal flux with infinite-order contact, let the toroidal coefficient go to zero while the field stays nonvanishing, and prescribe pressure derivatives at the new end. A thin-layer limit reduces the geometric sign conditions to signed curvature moments of an explicit planar curve.

## 1. Target data at the join

Use the cylindrical convention and equation (5) of [closed.md](closed.md) and equations (2), (3), (7), (9)–(11) of [rates.md](rates.md). The join will have a purely poloidal field, $s$ equal to poloidal flux up to an additive constant there. Write $u=1/|\nabla s|$ and $\kappa$ for signed meridian curvature, positive for a circle with normal pointing out of the enclosed disk. Throughout this proof arclength integrals include $1/(2\pi)$. We need
$$
 D_E=2\oint \rho\kappa u^2\,d\ell,\qquad
 D_E=D_E'=D_E''=0,\qquad D_E'''<0,\quad P=p'(s)>0,\quad C_0>0
 \tag{1}
$$
All these are evaluated at the join. $C_0$ is from (9) of [rates.md](rates.md). We also want sign-changing curvature and $1/(\rho u)$ nonconstant. In the limit of zero layer thickness we take $u=1$. Put $F_j=\oint \rho^j\kappa\,d\ell$. At $u=1$ the data simplify to
$$
 D_E=2F_1,\qquad D_E'/4=\oint \rho\kappa^2\,d\ell + P F_3,\qquad
 C_0=4\oint \rho^3\kappa^2\,d\ell+2P F_5.                    \tag{2}
$$
For $D_E'$ in [rates (3)](rates.md#1-meridians-and-derivatives-of-the-averages) use $\oint\kappa n_\rho\,d\ell=0$ by $\rho_{\ell\ell}=-\kappa n_\rho$. For $C_0$ see [rates (10)](rates.md#3-the-second-scalar-coefficient). The averaged square in (11) there is strictly positive when $\kappa$ changes sign.

We exhibit an analytic family of embedded curves on which $F_1$ has a simple zero with $F_3<0<F_5$. Begin with the rectangle $1\le\rho\le9/2$, $0\le z\le 5$ and make two rectangular notches on the left, with $1<z<2$ and $3<z<4$, extending from the left edge to $\rho=a$ where $a$ is close to $15/4$. Use the simple polygonal outline, oriented counterclockwise in $(\rho,z)$. There are six positive right angles at $\rho=1$, two at $\rho=9/2$ and four negative right angles at $\rho=a$. Thus the limiting $F_j$ are
$$
 \tfrac12\left(3+(9/2)^j-2a^j\right).
$$
At $a=15/4$ these give $F_1=0$, $\partial_a F_1=-1$, $F_3<0<F_5$.

Here are details of the smoothing, to retain the parameter derivative. Parametrize every edge linearly on a fixed unit time interval and convolve the periodic path with a nonnegative smooth even unit-integral kernel supported on a short interval of size $\delta$. The path stays linear away from vertices, and near each vertex its derivative is a convex combination of the two adjoining nonzero perpendicular velocities. Their lengths are uniformly bounded above and away from zero for $a$ near $15/4$. The path is regular and embedded for small $\delta$ by separation away from vertices and strict monotonicity along the bisector of the velocities locally. The turning integral at each rounded vertex is its signed angle, independent of $a$. In the rescaled vertex interval the velocities and their $a$ derivatives are uniformly bounded, and the positions and their $a$ derivatives differ from those of the vertex by $O(\delta)$. Thus $F_j$ and their first $a$ derivatives converge uniformly to the displayed values. Approximate a fixed sufficiently fine smoothing by finite Fourier sums in path time. Convergence with two path derivatives and one $a$ derivative holds, for instance by smoothness and the affine parameter dependence. Embeddedness, positivity of $\rho$, and the simple root with the two strict signs persist, after adjusting $a$. This gives a fixed real-analytic family of initial curves $\Gamma_a$.

At that root, (2) fixes a positive $P_0=P$ by $D_E'=0$. By (2)–(3) of [rates.md](rates.md), the coefficient of $P'$ in $D_E''$ and of $P''$ in $D_E'''$ is $4F_3$. No derivatives of the profiles of higher order occur. Indeed the normal motion of the curve and of $u$ involves only $P$ itself. We can prescribe $P_1=P'$ and $P_2=P''$ uniquely to give $D_E''=0$ and $D_E'''=-1$. Thus the Jacobian of these four equations is lower triangular and invertible in $(a,P_0,P_1,P_2)$ at zero thickness. Both rate coefficients are positive by (2) and the sign change of $\kappa$. The strength $1/\rho$ is nonconstant.

## 2. A transition from a vacuum core

For this section write $r$ for an outward regular label, with $r=0$ on $\Gamma_a$ and the final join at $r=\epsilon>0$. The label of §1 will be $s=r-\epsilon$. We solve for embedded curves $X(r,\theta)=(\rho,z)$ in the meridian, starting with the analytic parametrization of $\Gamma_a$, and a positive scalar $x=|\nabla r|^2$. Evolve with normal speed $1/\sqrt x$. At small thickness this gives valid coordinates and then indeed $|\nabla r|^2=x$ by the definition of the speed.

Choose smooth nondecreasing $\beta(v)$, $0\le v\le1$, equal to $\arcsin e^{-1/v}$ near 0 with $\beta(0)=0$, and equal to $\pi/2$ from $v=1/2$ onwards. Put
$$
 f(v)=\sin\beta(v),\qquad i(v)=\cos\beta(v),\qquad v=r/\epsilon .
$$
Thus $f>0$ for $v>0$ and $f$ is flat at zero. Use a smooth cutoff $0\le\chi(v)\le1$ equal to zero through $v=2/3$ and to one near $1$. Put
$$
 p_r=(1-\chi(v))f(v)^2+\chi(v)\big(P_0+P_1(r-\epsilon)+P_2(r-\epsilon)^2/2\big).
$$
Define the rotational field on the layer by
$$
 B=\frac{f}{\rho}(-r_z\partial_\rho+r_\rho\partial_z)
       +\frac{i}{\rho^2}\partial_\alpha .                   \tag{3}
$$
Here $\alpha$ is the physical azimuth. This is divergence-free, tangent to the tori, and never zero if $x>0$. For $v>0$ the poloidal flux $\Psi$ has $\Psi_r=f$, the toroidal coefficient is $i$, and the radial Grad–Shafranov equation, multiplied by $f$, is
$$
 f^2\Delta^*r + f f_r x=-\rho^2 p_r -i i_r
                         =-\rho^2p_r+f f_r .
$$
This follows directly by applying curl to (3), using $\partial_r(f^2+i^2)=0$. Since $\Delta^* r=\tfrac12 x_r+(\kappa-n_\rho/\rho)\sqrt x$ in normal flow coordinates, the exact equations to solve in $v$ are
$$
 \begin{split}
 X_v&=\epsilon n/\sqrt x,\qquad X(0)=\Gamma_a,\\
 (x-1)_v+2(f_v/f)(x-1)
     &=-2\epsilon\left[\sqrt{x}(\kappa-n_\rho/\rho)+\rho^2p_r/f^2\right],
             \qquad x(0)=1 .
 \end{split}                                                 \tag{4}
$$
The pressure quotient is smooth since $p_r/f^2=1$ near $v=0$. In fact $p_r>0$ throughout $0<r\le\epsilon$ for small thickness and parameters close to the limiting ones. At small $v$ the coefficient $f_v/f$ is singular with the **damping** sign. The solution is smooth up to zero, as verified next.

## 3. Uniform existence of the layer

We prove that for $\epsilon$ sufficiently small, (4) has a smooth solution on $0\le v\le1$, analytic in $\theta$ with a common positive strip. It and its angular derivatives of any fixed order approach $\Gamma_a,1$ uniformly as $\epsilon\to0$, with smooth dependence on all four parameters of §1 and $\epsilon$ including zero. This is a statement about the rescaled equations. No field is being defined at physical zero thickness.

Adjoin $Y=X_\theta$ as an independent variable, evolving by $Y_v=\epsilon\partial_\theta(n/\sqrt x)$. The unit normal is the outward signed quarter-turn of $Y/|Y|$ and $\kappa=\det(Y,Y_\theta)/|Y|^3$. Thus the three right sides after taking out $\epsilon$ are analytic functions of $(X,Y,x)$ with explicit smooth $v$ dependence, plus such coefficients times first angular derivatives. The initial data are $(\Gamma_a,\partial_\theta\Gamma_a,1)$. Use the integral from 0 for the first two equations, and on the third the operator
$$
 (\mathcal K h)(v)=f(v)^{-2}\int_0^v f(w)^2 h(w)\,dw .
$$
Its kernel is bounded in absolute value by 1 for $0<w\le v$. Work with the norm
$$
 \sum_{m\in\mathbb Z}\sup_{0\le v\le1}
        e^{(\rho_0-\delta v)|m|}|z_m(v)|,\qquad 0<\delta<\rho_0 ,
$$
where $z_m$ are angular Fourier coefficients, $\rho_0$ small enough for analytic base coefficients and their nonvanishing denominators. This is a Banach algebra for continuous coefficients. Both integrations applied to $a\,\partial_\theta z$ are bounded bilinear maps in this norm. Indeed for input frequencies $p,q$, output $m=p+q$, the radial integration supplies at most $\min(1,1/(\delta |m|))$ for $m\ne0$ and 1 for $m=0$. The remaining factor
$$
 \frac{|q|}{\max(1,|m|)}
 \exp\big[-(\rho_0-\delta)(|p|+|q|-|m|)\big]
$$
is bounded, as in [closed_convergence §1](closed_convergence.md#1-analytic-estimates-for-the-surface-maps). Therefore the integral equations are a contraction on a fixed ball about the initial functions for small $\epsilon$, uniformly for parameters near the choices at zero thickness. Analytic coefficient compositions follow by expansion about the initial functions, using a small strip for the initial analytic inverses. The same argument gives analytic dependence in the finite parameters by the analytic implicit function theorem in this algebra (or by iteration for nearby complex parameters using analytic square-root branches). The cutoff and $f$ are fixed functions of $v$. The integral equations give $Y=X_\theta$ after a small strip loss. In particular the shape and $x$ change by $O(\epsilon)$ as claimed.

At $v>0$ smoothness follows from (4) and differentiation, with a small further strip loss for each fixed angular derivative. At $0$, $f(v)=e^{-1/v}$ locally. There
$$
 (\mathcal K h)(v)=v^2\int_0^\infty
        \frac{e^{-2w}}{(1+v w)^2}\,
        h\!\left(\frac{v}{1+v w}\right)\,dw .
$$
If $h$ is $C^j$ up to zero, the quotient $(\mathcal K h)/v^2$ is $C^j$ there by domination with an exponentially integrable polynomial. Since $(\mathcal K h)'=h-2(\mathcal K h)/v^2$, there is a gain of one radial derivative. Iterating the three equations, allowing smaller angular strips, proves smoothness up to 0. The curves form an embedded collar because they are uniformly close in $C^1$ to the initial curve and have strictly positive normal velocity in the physical label. In a common tubular neighbourhood each is a graph over the initial curve, and for fixed footpoint its normal distance increases strictly by the positive speed.

## 4. Exact adjustment and gluing

At $r=\epsilon$, $f=1$ and $i=0$ on a neighbourhood from the left. Thus $s=r-\epsilon$ is the pure poloidal flux label up to a constant, $u=1/\sqrt{x}$, and $P$ has the exact three indicated jets. Use the actual end shape and $u$ in (1), evaluating its derivatives by the normal equations (2)–(3) of [rates.md](rates.md). These are smooth functions of the four parameters and $\epsilon$, up to zero thickness by §3. No division by the thickness is needed in these formulas. At zero the values are precisely those of §1. The ordinary implicit function theorem therefore adjusts the four parameters for every sufficiently small positive $\epsilon$ to meet the four equalities. The strict signs, nonconstant strength and analyticity in the meridian angle persist. In particular $D=b^2 D_E$ has a cubic zero with negative leading coefficient.

Extend the reference rotational solution a little past the join by (5) of [closed.md](closed.md), using the analytic end curve and normal derivative $\sqrt{x}$ and extending $P$ by its prescribed quadratic polynomial. Analytic Cauchy–Kowalevski in the signed distance coordinate applies. The coefficient of the pure normal second derivative is one. Local analytic solutions agree on overlaps by uniqueness of their Cauchy germs and give a common neighbourhood by compactness. The jets agree with the layer on the whole end torus because the equation recursively determines all normal derivatives from the two Cauchy data. Thus we may instead attach the exact nonsymmetric outer solution of [closed.md](closed.md) with its infinite-order match. The label and field in physical space have identical jets since the embedding remains a diffeomorphism. The pressure profile is the same.

On the inner disk of $\Gamma_a$ put $B=\nabla\alpha$ and $p$ constant at its value on the initial edge. This is smooth and nonvanishing since $\rho>0$ throughout. Equation (3) matches it to every order by flatness of $f,i-1$. The toroidal vacuum preserves any rotational foliation. For clarity, a smooth global label can be obtained as follows. Use the smooth planar Schoenflies theorem for the embedded smooth meridian to identify the enclosed closed disk smoothly with the unit disk. Pull back the squared radial function, normalized to be 0 at its boundary and negative inside. Its regular level curves are nested and shrink to its sole critical point. Extend the layer label $r$ smoothly a short distance into the disk (ordinary smooth extension in a collar), keeping its outward derivative positive. In the disk coordinates near the boundary let $t\le0$ be the normalized squared radial label. The extension $r$ vanishes at $t=0$ and has $\partial_t r$ bounded below by a positive constant. On a shorter collar interpolate from $t$ to $r$ by $(1-\eta(t))t+\eta(t)r$. Choose the cutoff from zero to one with $|t\eta'(t)|$ as small as desired by spreading the transition in $\log(-t)$. Since $|r-t|\le C|t|$ this keeps the derivative positive. Use the squared radial label deeper inside. Revolving gives the prescribed smooth nested magnetic tori and a circular magnetic axis, where $B$ remains nonzero.

A common additive shift of the label can set the axis value to zero. The pressure is constant near the core and a smooth function of that global label. Taking a sufficiently short outer subcollar keeps the whole joined object embedded, by compactness and the outward orientation at the common torus. If a boundary is desired, take one interior positive leaf as the boundary. All derivatives match across both joins, so there is no current sheet or field-free region. A small inner interval next to the nonlinear join has pure poloidal rotation-invariant field, pressure gradient and nonconstant strength. Its joint Boozer phase and the exclusion of every rotation of the full field follow from [closed §3](closed.md#3-from-the-linearization-to-exact-loss-of-symmetry).

The regular label just constructed is the one in the [M180 setting](../M180/BRIEF.md#the-problem) and [Question 2](../../OPEN_QUESTIONS.md#notation). Pressure itself is a regular coordinate everywhere in the active layer, including the shell and the loss of rotation. For the convention of a scalar equal to pressure wherever $dp\ne0$, one can also use a second smooth first integral equal to $p(r)$ for $r\ge0$ and to $p(0)-\int_r^0 e^{1/v}\,dv$ in the vacuum disk. It is strictly increasing and has exactly the same leaves. Shift pressure by a constant to make this integral label zero on the axis. This second scalar has vanishing derivative at the edge of the vacuum, where the original regular label still supplies the foliation.

## 5. A sheared QA shell with both field components present

One can select the shell strictly within the transition (3), where the usual finite toroidal-flux chart is nonsingular. On a compact interval where $\beta'(v)>0$ and $0<\beta<\pi/2$ define
$$
 M(v)=\oint\frac{d\ell}{\rho\sqrt x}.
$$
The azimuthal advance in turns per meridian turn under (3) is $i(v)M(v)/f(v)$. Indeed the physical meridional speed is $f\sqrt x/\rho$ and the angular speed is $i/\rho^2$. Thus in the standard meridian-longitude marking
$$
 \iota(v)=\frac{\tan\beta(v)}{M(v)},\qquad
 |B|^2=\frac{f(v)^2 x+i(v)^2}{\rho^2}.
$$
The factor $1/(2\pi)$ is included in the integral defining $M$. By (4) and the uniform strip bounds, $M$ has a positive constant limit and $M_v=O(\epsilon)$ on that compact interval. Thus $\iota$ and its derivative are strictly positive for sufficiently small positive $\epsilon$. This is preserved as nonzero shear under regular changes of label, in particular to pressure or toroidal flux there. The strength is a uniformly small perturbation of $1/\rho$ along the limiting noncircular meridian, and varies on each of the selected tori. Their pressure derivative is positive.

For the joint Boozer convention, $B^\flat$ restricted to a leaf and $\iota_B(dA/|\nabla r|)$ are closed, the first by tangency of curl and the second by divergence. They wedge to $|B|^2 dA/|\nabla r|$. Integrating and normalizing their periods gives angular coordinates with both forms constant, since the period determinant equals the nonzero integral of the wedge and the induced covering has degree one. The physical rotation preserves both forms, so its contractions with them are constant on each torus. Its orbits are exactly the marked longitudes, each of least period $2\pi$. Hence it is $\partial_{\varphi_B}$ in the marked angles and the same primitive $(M,N)=(1,0)$ works throughout the selected interval. This argument uses no implication from weak QS on closed lines. It supplies infinitely many distinct selected tori with the same helicity and nonzero shear on the **same** nonaxisymmetric equilibrium. The first loss of symmetry is farther out, at a different torus where the lines are meridians.
