# Incompatible clocks in separated total pressure

**CLAIM, internal proof.** The main result in this family. This replaces the critical-point exception of [mechanical.md](mechanical.md) at irrational direction. Neither of the two periodic profiles is assumed reflection-symmetric, Morse or trigonometric.

**Theorem 1.** In the nonrotational analytic filling of the [brief](BRIEF.md), suppose that on a collar of the selected torus the **total pressure** separates in one Cartesian direction:
$$
                p+\tfrac12|B|^2=F(q)-V(z),\qquad q\in\mathbb R^2.    \tag{1}
$$
Here $F,V$ are real analytic on neighbourhoods of the respective projections as in [mechanical.md](mechanical.md). Then at any **irrational** angular QS torus, of any helicity, the shear vanishes. In fact it suffices that the direction be irrational there and nonconstant arbitrarily close. The **resonant** angular QS case with nonzero shear is impossible as well. Both conclusions hold with any pressure profile.

At a transverse rational torus normalize the QS phase $y$ to magnetic time, $B y=1$, and put
$$
 B=(u,v),\qquad E=V(z)+v^2/2,\qquad A=\operatorname{curl}(v e_z).
$$
Under nonzero shear **$A y$ cannot be a nonzero constant**. At irrational direction it is automatically constant. For rational direction Proposition 2 excludes the locked case and gives a nonvanishing condition. Propositions 3 and 4 treat additional cases of variable relative speed, including a reflection of the strength profile when the covector is proportional to the phase differential.

The new obstruction is in §§2–6. At a fold of the horizontal projection its Jacobian has a forced derivative. Comparing the two passages through the bottom of the vertical well forces the strength profile to be even in time. The resulting reversal of the planar metric would reverse a simple closed loop by an orientation-preserving isometry.

## 1. The vertical energy throughout the filling

Under (1) the equations for a trajectory in magnetic time are
$$
 \dot q=u,\qquad \dot u=\nabla_q F,\qquad \dot z=v,\qquad
 \dot v=-V'(z).
$$
We explain why there is a **single well** on the height range under discussion. The vertical equation continues to the whole connected domain analytically. Indeed the horizontal derivatives of the vertical derivative of total pressure vanish identically. The resulting germs of one-variable functions continue uniquely along the interval of heights: a path in the domain continues a germ along its height path, and overlapping interval germs continue uniquely over their union. Thus $V$ exists on the interval with the same normalization, and $E$ is an analytic first integral. The global horizontal part need not be used.

Initially $E$ is constant on each torus of a sheared collar by density of irrational directions. At an irrational selected direction without a shear assumption, it is constant at least on the selected torus. The function $V$ is nonconstant, since constant vertical velocity along confined orbits must be zero and the field could not have a dense line on a compact torus. Whenever $E$ is constant on one regular torus, the vertical oscillator has a nonconstant trajectory there, since otherwise fixed $E$ would make the torus planar. By recurrence the trajectory is a periodic oval with two ordinary turns, $V'\ne0$. This oval is a connected component of the energy level (the simple endpoints isolate the allowed interval), so the entire torus maps to this oval. At a turn $dE=V'dz$ is nonzero in space. If $E$ is constant on nearby leaves, it is therefore a regular label on the entire torus.

Here is a detail needed if one starts with just a single irrational torus. Invariance gives $dE$ transported by the invertible derivative of the flow. In straight coordinates $(s,\theta,\phi)$ on the original smooth foliation, $E_\theta=E_\phi=0$ on that torus. Differentiating $(\partial_\phi+\iota\partial_\theta)E=0$ shows $E_s$ is invariant there, hence constant by density and nonzero by the turn. Thus $E$ has compact regular tori as levels on a collar. Their direction is analytic in $E$ by the periods of the closed form obtained from the magnetic flux (one can use projective direction and change charts). In particular any nearby level of irrational direction is densely foliated by the field. To justify straightening on these levels, at first the flux form alone is available. Alternatively, use the independent commuting solenoidal fields $A,B$ there: $A\times B=-\nabla E$ by the vertical equation, hence they span each level and commute by taking curl. Their dual forms on the level are closed by commutation and give straight angles by integration and period normalization. This justification works on every regular $E$ collar.

If the new direction is nonconstant on such a collar, irrational levels are dense. The original leaves nearby must be these levels: any one with nonconstant $E$ would meet a dense orbit of some irrational level, contain that entire compact level and hence coincide with it. A constant irrational direction gives the same conclusion on this initial collar, contradicting the assumed variation of the original direction arbitrarily close. A constant rational direction cannot include the selected irrational torus.

Continue the equality of the given leaves and the regular $E$ levels inward. At a first limiting regular leaf, $E$ is constant by continuity, its angle derivatives on all nearby given leaves on the known side vanish, and its transverse derivative is constant on the limiting torus by smoothness from that side. It is nonzero by the turn. The resulting analytic level collar has nonconstant direction by analyticity and overlap with the previous one. The dense-orbit argument continues the equality. This open-and-closed argument works also when starting from nonzero shear at a rational torus.

Consequently $E$ is constant on the axis by continuity, and critical there. In detail the common transverse monotone $E$ levels tend to a single value, and every axis point is an accumulation point. A regular point of $E$ on the axis would have off-axis neighbours at that same value, impossible. At maximum height on the axis, $v=0$ and $V'=0$, so the vertical oscillator is fixed along the axis. Translate this height to zero. The turning heights vary continuously with the tori, tend to zero toward the axis, and never have $V'=0$ before reaching it. The upper turn has $V'>0$ and the lower $V'<0$. Their ranges sweep the full two intervals between zero and the respective turns on the selected torus. This proves the single-well assertion. The minimum at zero may be arbitrarily degenerate of finite order.

For resonance the commuting fields already finish the argument. Their flows are transitive on the regular $E$ torus, so all closed magnetic lines have equal primitive time. A resonant angular profile is constant along each, and the circulation of $B^\flat$ is the same on all primitive lines by closedness. This makes the strength constant. See also [mechanical.md, §6](mechanical.md).

## 2. Two independent phases

On the transverse torus take $x$ the time phase of the vertical oscillation and $y$ the time phase of the nonconstant squared strength $f(y)$. Thus $B x=B y=1$, and $A x=0$. The first phase has the primitive oscillator period, while the second uses the primitive angular QS phase with time reparametrization as in [mechanical.md, §1](mechanical.md). All data are analytic on the torus. For the latter assertion the joint Boozer coframe uses the regular label $E$ and the analytic metric and field. The strength profile itself is sampled by an analytic trajectory. Write
$$
                B^\flat|_S=f(y)dy+\lambda .
$$
The form $\lambda$ is a constant multiple of the flux coframe form annihilating $B$. In particular $\lambda(A)$ is constant, since $A\times B=-\nabla E$ (evaluate the flux form by using any transverse vector with $dE$ equal to one). Also $B(A y)=0$ by commutation. Thus $\nu=A y$ is automatically a constant at irrational direction. If it is zero, $dx=dy$ and [mechanical.md, §§2–3](mechanical.md) exclude the irrational case. Indeed this uses equality of circulations of two horizontal lifts, then closedness of their sum and difference to force concentric circles, or bounded straight planar motions in the zero-circulation alternative.

It remains to exclude **every constant $\nu\ne0$**, also at rational direction. The two phases give a covering of a product of circles. Use them as coordinates on its universal cover, with field derivative $\dot{}=\partial_x+\partial_y$ and $A=\nu\partial_y$. Use $q=q(x,y)$ for planar position. Set
$$
 \begin{gathered}
 C=-\lambda(A)/\nu,\qquad
 a=C-v(x)^2,\qquad b=f(y)-C,\qquad r=a+b,\\
 u=q_x+q_y,\qquad |u|^2=r,\qquad u\cdot q_y=b,\qquad
 D=\det(q_x,q_y)=\det(u,q_y),\\
 d=\partial_z v,\qquad w=-v/\nu,\qquad k=w'=V'/\nu,\qquad
 D=E_z/\nu=k-w d .                                                \tag{2}
 \end{gathered}
$$
A prime on a function of one variable denotes its own derivative. The determinant identity uses $\nabla_q v=\nu i q_y$ with $i$ positive quarter turn, and $u\cdot\nabla_q v=-E_z$. The tangent $q_y$ never vanishes since $A$ is horizontal and nonzero.

In fact **$b$ never vanishes and $r>0$**. If $b(y_0)=0$, follow this fixed $y_0$ between two consecutive turns in $x$. At both ends $D=k$ with opposite signs. But $D^2=r|q_y|^2-b^2$, so at any zero on the path we have $r=0$. The zeros of $r=a(x)+b(y)$ are isolated since both terms are nonconstant analytic and the sum is nonnegative everywhere. Near such a zero with $b(y_0)=0$ one has $a,b\ge0$ separately, hence $b^2\le r^2$. The identity for $D^2$ then makes $D$ nonzero in a punctured neighbourhood, preventing a sign change. This contradiction proves the assertions.

## 3. Evolution of the planar Jacobian

With $p=P(E)$ on the collar put $\delta=1+P'(E)$. Then
$$
 J+P'(E) A=h B,\qquad
 \partial_z u=-h i u+\delta\nabla_q v .
$$
The scalar $h$ is constant on the torus by divergence and density of irrational tori in the interval. The equations hold through pressure-critical and force-free levels. Differentiating $Bv=-V'$ with respect to physical height gives
$$
      \dot d=M-V''-d^2,\qquad
      M=\nu h b-\nu^2\delta(b^2+D^2)/r .
$$
Since $w''=-V'' w$, (2) gives $\dot D=-D d-w M$. Away from turns this is the regular scalar equation
$$
 \dot D=G(x,y,D)=-D(k-D)/w-w M.                                    \tag{3}
$$

At **every** zero of $D$, $\dot D\ne0$. Indeed there $q_y=(b/r)u$. Follow the constant-coefficient variation $Y=q_y-(b/r)_0 u$ along the trajectory, with the ratio frozen at this point. It satisfies the linearized planar Newton equation. At the point $Y=0$ and $\dot Y$ is perpendicular to $u$, since $|u|^2=2(F(q)-p-E)$ and the variation stays on the same torus. If $\dot D=\det(u,\dot Y)$ also vanished, the entire variation would vanish by uniqueness, contradicting the next turn where $D\ne0$.

Write $\phi$ for a local planar angle of $u$. Closedness of $u\cdot dq$ on the torus follows by subtracting $v dz$ from $B^\flat$. The metric relations (2), or differentiating $q_y=(b+iD)u/r$, now give
$$
 \begin{aligned}
 2Dr\,P_1&=N:=a b'-b a',& P_1&=\dot\phi,\\
 Y_1&=\frac{\dot D-D\dot r/(2r)+b P_1}{r},&Y_1&=\phi_y .
 \end{aligned}                                                      \tag{4}
$$
For example $\dot u\cdot q_y=b'/2$ follows by differentiating the mixed entry, and gives the first equation. The second is the imaginary part of $u_y=\dot q_y$ divided by $u$ in complex planar notation. We use $\dot Y_1=\partial_y P_1$.

At any extremum $y_0$ of $b$, the segment of fixed $y_0$ between consecutive turns must have a zero of $D$. By (4) it must have $a'=0$, hence must be the unique passage $x_0$ through the bottom of the well on this segment. This gives a zero at **both** passages with the same $y_0$. At each, $k=d=0$, $w\ne0$, $G\ne0$.

## 4. Compatibility along the zero curve

First dispose of $a_0=a(x_0)=0$. Near $x_0$, $a$ vanishes to an even order $\ge2$, so $N=a b'-b a'$ has zero set precisely $x=x_0$ near $(x_0,y_0)$ since $b\ne0$. The simple zero curve of $D$ must be this curve. There $r=b$, $\dot D=G=H b$ with $H=-w(\nu h-\nu^2\delta)\ne0$ constant along it, and $\ddot D=H b'$ by (3). Differentiating the first of (4) once and twice along the flow gives on the curve
$$
        P_1=-a''/(2H b),\qquad
        \dot P_1=-a'''/(4H b)-P_1 b'/b.
$$
The second equation of (4) gives $\dot Y_1=\dot P_1-H b'/(2b)$ there. But $\partial_y P_1=-P_1 b'/b$, so $2H^2 b'+a'''=0$ identically near $y_0$. This is impossible for nonconstant periodic analytic $b$.

Henceforth $a_0\ne0$. Near the two points use
$$
 A_1(x)=a'/a,\qquad B_1(y)=b'/b,\qquad
 U=A_1',\quad V_1=B_1',\qquad U_2=A_1'',\quad V_2=B_1'' .
$$
The subscripts here distinguish scalar functions from the fields and the potential. Along the curve $D=0$ we have $A_1=B_1=t$. For real coordinates the locus $A_1=B_1$ is locally a **unique** curve through the point: both functions vanish to odd order at an extremum, so both are strictly monotone nearby. The zero curve of $D$, a smooth analytic arc, thus gives that whole local locus, including both sides of the extremum. Off its center, $U,V_1$ are nonzero and the curve is $x=X(y)$ with $p_1=X'=V_1/U$. Put, along it,
$$
       c=\frac{a b}{2rG},\qquad G=-w b(\nu h-\nu^2\delta b/r).
$$
On this curve $\dot r/r=t$ and $\ddot D/G=t$. Indeed the derivative of $b/r$ along the flow is zero at $D=0$, the $D^2$ derivative also vanishes, and the term $k/w$ in differentiating $-w M$ cancels the $-k/w$ from the first term of (3). Differentiate (4) along the flow to find
$$
 \begin{aligned}
 P_1&=c(V_1-U),\\
 \dot P_1&=\tfrac c2\{V_2-U_2+t(V_1-U)\},\\
 \dot Y_1&=\frac{-Gt/2+b\dot P_1}{r}.
 \end{aligned}                                                      \tag{5}
$$
For the second formula use $N=ab(B_1-A_1)$, so $\ddot N=ab(V_2-U_2+4t(V_1-U))$ on the curve. No derivatives transverse to $S$ other than (3) are used.

Differentiate $P_1$ along this curve with respect to $y$ and substitute $\partial_y P_1=\dot Y_1$. Thus
$$
 (c(V_1-U))'=p_1\dot P_1+(1-p_1)\dot Y_1 .
$$
The derivative on the left is the curve derivative. For clarity define $Q_1$ by
$$
 \frac{c'}{c}=\frac{t}{U}Q_1,\qquad
 Q_1=(V_1-U)\frac{(\nu h-\nu^2\delta)b}{\nu h r-\nu^2\delta b}
                   +\frac{V_1 a}{2(C-a)}.
$$
This follows from $c=-a/(2w(\nu h r-\nu^2\delta b))$ and $k/w=-a t/(2(C-a))$. Substitution gives the key equation along $A_1=B_1$:
$$
 \boxed{\begin{aligned}
 0={}&[(2a+b)U-a V_1]V_2+[bU-(a+2b)V_1]U_2\\
     &+t(V_1-U)
          \left(2r Q_1-aV_1-bU-\frac{2r G^2}{ab}\right).
 \end{aligned}}                                                    \tag{6}
$$
It extends to the center by continuity. All its coefficients are regular there. In particular $w$ enters the final equation only squared. The formula is reversible under simultaneous reversal of both local time variables. The calculation in (5)–(6) is checked in [turn.py](turn.py).

## 5. The profile has a reflection

We show that some extremum $y_0$ allows **unique continuation of $b$ from $(b,B_1,V_1)$ there by (6)**. All the derivatives of $a$ in (6) are given independently by the vertical motion.

First suppose $U(x_0)\ne0$. The value $a''(x_0)>0$ is the same at both passages, and $U=a''/a$ at the center. At either a maximum or a minimum of $b$ we must have
$$
                       (2a+b)U-a V_1\ne0.                          \tag{7}
$$
Indeed equality at both would give at both
$$
                       a+r=\frac{a^2 b''}{b a''}.
$$
If $b>0$, the left side is strictly larger at a maximum, but the right side is nonpositive there and nonnegative at a minimum. If $b<0$, then $a>0$ and already the minimum gives a contradiction. Choose an extremum satisfying (7). Solve $A_1(x)=B_1$ locally for $x$. Equation (6) then gives an analytic ODE in $y$ for $(b,B_1,V_1)$ since $b'=b B_1$, $B_1'=V_1$, and the coefficient of $V_2$ is nonzero. Local uniqueness follows.

Next suppose $U(x_0)=0$. We claim every maximum of $b$ is nondegenerate. Otherwise write at this maximum
$$
 A_1\sim \alpha(x-x_0)^j,\qquad B_1\sim\beta(y-y_0)^l,
            \qquad j,l\ge3\text{ odd}.
$$
Along the curve parametrized by $t>0$ tending to zero, $U,V_1$ have orders $1-1/j,1-1/l$ in $t$ respectively, and
$$
                 U_2\sim\frac{j-1}{j}\frac{U^2}{t},\qquad
                 V_2\sim\frac{l-1}{l}\frac{V_1^2}{t}.
$$
If $j<l$, $b U U_2$ is the unique leading term in (6), since $V_1=o(U)$ and $t=o(|U_2|)$. If $j>l$ the unique leading term is $-a V_1 V_2$. Both are impossible. If $j=l$, put $p_0=\lim V_1/U$, a nonzero real number. The leading terms in (6) give
$$
 (2a+b-a p_0)p_0^2+b-(a+2b)p_0=(1-p_0)^2(b-a p_0)=0 .
$$
Here $p_0$ is the limiting slope $dx/dy$ of the smooth zero curve of $D$, so $p_0=1$ contradicts $\dot D\ne0$. The signs of $\alpha,\beta$ are those of $1/a,-1/b$ respectively, from the minimum of $a$ and maximum of $b$. Hence $p_0$ has sign opposite to $b/a$, another contradiction. This proves the claim.

At such a maximum $U=0$ but $V_1\ne0$, so the coefficient of $V_2$ in (6) is $-a V_1\ne0$. This time use $x$ as independent variable and solve for $(y,b,V_1)$:
$$
        \frac{dy}{dx}=\frac{U}{V_1},\qquad
        \frac{db}{dx}=b A_1\frac{U}{V_1},\qquad
        \frac{dV_1}{dx}=V_2\frac{U}{V_1}
$$
with $V_2$ given by (6). This is again a regular analytic ODE. The locally strictly monotone correspondence of $x,y$ gives uniqueness of the profile as a function of $y$, even at the point where $dy/dx=0$.

Place the time origins at an upper vertical turn and the chosen $y_0$. Then $z(-x)=z(x)$ and $a(-x)=a(x)$. The two bottom passages are at $x_0,-x_0$. The profile $b(-y)$ satisfies the **same** equation (6) at $x_0$ as $b(y)$, using the equation from $-x_0$ and simultaneous reversal. It has the same $b,B_1=0,V_1$ initial data. In the second ODE formulation the initial $y$ is zero in both cases. Uniqueness proves $b(-y)=b(y)$ locally, hence globally by analyticity. This uses neither vertical spatial symmetry nor any reflection hypothesis on the strength.

## 6. The orientation contradiction

The function $\widehat D(x,y)=D(-x,-y)$ obeys (3) with the same coefficients wherever $w\ne0$: $w$ is odd and $k$ even, while $b$ is now even. Near $(x_0,0)$ it has the **same** zero curve as $D$, by the unique local real locus $A_1=B_1$ and the other passage at $-x_0$. This curve is transverse to the flow by §3. Uniqueness for (3) on the lines crossing it gives $\widehat D=D$ on an open set, hence everywhere on the universal cover by analyticity. This argument works even at rational transform.

The maps $q(x,y)$ and $q(-x,-y)$ thus have the same first fundamental form as planar maps, by (2) and $|q_y|^2=(b^2+D^2)/r$. Near any turn both are local diffeomorphisms and their planar Jacobians have the same sign. Consequently they differ by one orientation-preserving planar rigid motion there (an isometry between open planar sets is rigid, for instance by preservation of the flat connection). This identity continues everywhere by analyticity. On $x=0$ it reverses the simple closed horizontal phase loop $y\mapsto q(0,y)$ by that rigid motion. Indeed the connected fiber is parametrized periodically by $y$ up to its primitive deck period, and the height is fixed. Such reversal is impossible because an orientation-preserving rigid motion taking a Jordan curve to itself preserves the boundary orientation of its bounded interior. This finishes Theorem 1. $\square$

The proof in §§2–6 needs only a single well, the indicated constants in (2) and (3), and an actual smooth embedded turn loop. The filled analytic hypothesis supplies the well and the continuation arguments. At rational direction $A y$ can a priori depend on the line label. Then $b$ in (2) need not depend only on the second clock in commuting coordinates, and (6) does not follow as written.

## 7. Rational complement at a stationary relative phase

The same equations allow two more exclusions. Use local clocks $(x,s)$ given by $B=\partial_x,\ A=\partial_s$, with $x$ still vertical time. Then $y=x+\gamma(s)$ locally. Put $\nu=\gamma'$ and $L=\lambda(A)$ constant as before. In this section
$$
 Y=q_s,\qquad H=u\cdot Y=\nu f(x+\gamma)+L,\qquad
 D=\det(u,Y)=E_z=V'+v d .
$$
These are the **unscaled** $Y,D$. There is no assumption $\nu\ne0$. Differentiation gives $\dot u\cdot Y=u\cdot\dot Y=\nu f'/2$, and the vertical equation gives
$$
                   \dot D=-D d+v(h H-\delta |Y|^2).              \tag{8}
$$
Here $\dot{}=\partial_x$ and $\delta=1+P'(E)$ as before. The commuting chart is periodic in $x$ for rational direction, with one common primitive magnetic period. One can use for $s$ the time of $A$ around the chosen connected horizontal turn loop, continuing the coordinates by the flow of $B$. In particular all estimates below can be made on compact time intervals including a full period.

**Proposition 2.** In Theorem 1 at a transverse rational torus with nonzero shear:

1. $\nu$ cannot be identically zero, regardless of $L$.
2. If $L=0$, then $\nu$ has no zero. In particular this excludes the case of zero-degree relative shift when $B^\flat$ is proportional to the primitive QS phase differential on the torus.

*Proof of 1.* If $\nu=0$ identically the time phases are locked. The case $L\ne0$ is already excluded by [mechanical.md, §3](mechanical.md). For $L=0$, both velocity and acceleration are orthogonal to $Y$, so each projected trajectory is straight, first on the nonzero-speed arcs and then throughout by analyticity. At the upper vertical turn $x=0$ all projected velocities have the same positive speed and the same normal orientation to the horizontal loop $c(s)=q(0,s)$. Write $n(s)$ for that oriented unit normal. The same horizontal squared speed $f(x+\gamma)-v^2$ applies to all lines, so
$$
                 q(x,s)=c(s)+\rho(x)n(s),\qquad \rho(0)=0 .
$$
The equality of signed speeds follows first near $0$, then by analyticity. At $x=0$, $D=V'$ is constant and nonzero, so $|c'|$ is a positive constant. At the first zero of $\rho'$ after $0$, $\rho$ is positive and $\rho''\ne0$ by uniqueness of planar Newton motion (a zero velocity at zero acceleration would be stationary). Also $v\ne0$ there. Now $D=0$ and (8) gives
$$
                 |\rho''|\,|Y|=|v\delta|\,|Y|^2 .
$$
Consequently $|Y|$ is constant on this other loop. But $Y=c'+\rho n'$ never vanishes, so the signed curvature of $c$ is constant. These are concentric circles and $F$ is constant along each by (1) and the clocks. This forces rotation by [mechanical.md, §2](mechanical.md), a contradiction.

*Proof of 2.* Suppose $L=0$ and $\nu(s_0)=0$ is an isolated zero. The line at $s_0$ has the straight planar motion just used. Its speed is nonzero at the turns, and its planar stops are simple, since the planar acceleration there cannot vanish. Hence the zeros of $D$ on this periodic orbit are simple: they are the planar stops and $Y\ne0$ is normal to the line. Continue one zero to $x_*(s)$ and use $t=x-x_*(s)$ to measure time along each neighbouring line. Retain $Y=q_s$ **at fixed original $x$** in all the formulas. At $t=0$, $u$ is parallel to $Y$ and $u=O(|\nu|)$, since $H=\nu f$ and $|Y|$ is bounded below.

We claim that with $l(t)=|Y(t)|$ one has $\dot l(0)=O(|\nu|)$. The constants may be uniform for all $s$ near $s_0$. First the unit vector $e=Y/l$ satisfies $\dot e=O(|\nu|)$ throughout a period. In fact the identity
$$
          D\,\det(Y,\dot Y)=H Y\cdot\dot Y-|Y|^2 u\cdot\dot Y
               =\nu(fY\cdot\dot Y-|Y|^2 f'/2)
$$
gives the estimate off the zeros of $D$. It remains uniform across their small neighbourhoods: each zero continues simply and the expression in parentheses vanishes at the continued zero for $\nu\ne0$. Divide by $t-t_{\rm zero}$ and use the bounded first derivatives and a uniform lower bound on the simple quotient of $D$. There are no further zeros by compactness. This proves the estimate.

Next $q(t)-q(-t)=O(|\nu|)$ over a full period by planar Newton uniqueness and continuous dependence with bounded derivatives, comparing initial velocities $u(0)$ and $-u(0)$. The variational equation $\ddot Y=(\nabla_q^2 F)Y$ thus gives
$$
             \ddot l/l=e\cdot(\nabla_q^2 F)e+|\dot e|^2,
$$
whose values at $t,-t$ differ by $O(|\nu|)$. The Wronskian of $l(t)$ and $l(-t)$ has derivative $O(|\nu|)$, and vanishes somewhere in each period because the positive ratio of the two periodic functions has an extremum. It is therefore $O(|\nu|)$ at zero. This proves the claim.

At the chosen zero of $D$, differentiate $H$ at fixed $x$:
$$
          \nu' f+\nu^2 f'=Y\cdot\dot Y+u\cdot\partial_s Y
                           =O(|\nu|).
$$
The strict positivity of $f$ implies $|\nu'|\le C_1|\nu|$, excluding an isolated zero. A non-isolated zero gives $\nu\equiv0$ by analyticity, excluded in part 1. This proves Proposition 2. $\square$

The identity involving the two planar determinants is the two-dimensional dot and area identity with $D=\det(u,Y)$. The hypotheses in the rational case that still need to be handled are **variable** relative speed $\nu$, with $\nu$ nowhere zero if $L=0$.

[Exact algebra script](turn.py), [output](turn.txt). Run from the root with
`SW_MEM_GB=1 swarm/sw run X170 swarm/X170/turn.py`. This checks the Jacobian evolution, the special $a_0=0$ formulas, the regular fold equations and the leading polynomial in the doubly degenerate case. It does not certify the analytic arguments.

## 8. A rational exclusion even at variable relative phase

**Proposition 3 (CLAIM).** In the transverse rational case with shear, if $L=0$, then also $\delta\ne0$. Equivalently, when the covector is proportional to the angular phase differential, **even the single-surface slope** $p_E=-1$ is impossible under separation (1) with shear. This does not assume that $p+E$ is constant on a collar, the condition treated in [vertical.md](vertical.md). Constancy of $A y$ is not assumed here.

By Proposition 2, $A y=\nu$ has no zeros. Therefore use the two phases of §2 as coordinates on a cover, now with $\nu$ a function of $s=y-x$ by commutation. The identities (2) hold with $C=0$, $a=-v^2$, $b=f>0$, and $D=(V'+v d)/\nu$ (thus normalized as in §2). Since $u\cdot q_y=b>0$, $r$ is positive everywhere. Assume $\delta=0$. The Riccati equation for $D$ becomes
$$
          \dot D=\frac{V'D-\nu D^2}{v}+v h b .                    \tag{9}
$$
This is (8) after dividing by $\nu$ and using $\dot\nu=0$. In particular $h\ne0$ since a zero of $D$ between turns must have nonzero flow derivative by the variation argument of §3, still valid because $q_y$ is a commuting variation.

The fold equation (6) holds **unchanged** with $\delta=0$. Indeed (4) is purely kinematic and $a,b$ are still functions of their own variables. The fold value $G=v h b$ is independent of $\nu$, and $\ddot D/G=t$ there as before, since the coefficient of $\nu$ in (9) is quadratic in $D$. The derivative $c'/c$ in §4 thus has no derivative of $\nu$ either. The proof in §5 now gives the same global evenness of $b$ with an extremum at zero.

We need a different uniqueness step since $\nu(s)$ in (9) has not yet been shown symmetric. Put $\widehat D(x,y)=D(-x,-y)$ using the same origins as in §5. Both $D$ and $\widehat D$ satisfy (4) and $\dot Y_1=\partial_y P_1$ with the same $a,b$. For the reflected functions use $-\phi_x(-x,-y),-\phi_y(-x,-y)$ as the corresponding angle derivatives. Near a well-bottom passage at a **minimum** of $b$, the two functions have the same zero curve. Indeed the argument of §4 works at every extremum since now $a<0$ away from the turns, and the reflected extremum is also a minimum. On that curve both have flow derivative $G=v h b$, since the sign change of $v$ in (9) is canceled by time reversal.

Write the curve as $x=X(s)$ with $s=y-x$ and set $\tau=x-X(s)$. These are regular analytic coordinates since $\dot D\ne0$. Here $\dot{}=\partial_\tau$ and $\partial_y=\partial_s-X'\partial_\tau$. If the functions differ, write
$$
             D-\widehat D=e(s)\tau^j+O(\tau^{j+1}),\qquad
                        j\ge2,\quad e\not\equiv0 .
$$
Use (4) first away from the zero curve and then by its removable limits. The differences of $P_1$ and of $Y_1$ have coefficients at order $j-1$ equal to
$$
       -P_1 e/G,\qquad (j-bP_1/G)e/r
$$
with the right sides evaluated on the curve. Comparing order $j-2$ of $\dot Y_1=\partial_y P_1$ on an interval with $e\ne0$ gives
$$
             j=(b+rX')P_1/G
               =-\frac{a b}{2rG^2}(b U+a V_1) .                 \tag{10}
$$
For the last equality use $X'=V_1/(U-V_1)$ and (5), first away from the center of the arc. At nearby noncentral points $U<0,V_1>0$ from the strict minimum of $a<0$ at the bottom and the strict minimum of $b>0$ (both analytic). Thus the right side is negative. This is impossible.

Consequently the determinant is even under simultaneous reversal, first near this arc and then everywhere. Section 6 gives the same contradiction from the horizontal turn loop. This proves Proposition 3. For $\delta\ne0$ the fold value $v b(h-\delta\nu b/r)$ can depend on the line, so the unchanged equation (6) can no longer be used this way.

## 9. Reversal at one magnetic line

There is a stronger result when the **profile**, as opposed to the torus or field, has a reflection. In particular variable relative speed need not respect that reflection beforehand.

**Proposition 4 (CLAIM).** In Theorem 1 at a transverse rational torus with shear, if $L=0$ then the strength profile has **no reflection** in its angular argument. This includes all values of $\delta$. In particular a single cosine with arbitrary phase, or any profile even about some origin, is excluded here. For $L$ arbitrary there is the further test at the end of the section.

A reflection of the angular argument is equivalent to one in the magnetic time phase. Indeed the time change differentiates to a constant times the reciprocal squared strength, even about the same point. Place a reflection center at $y=0$ and take the vertical time origin at the upper turn. Use §8 coordinates $x,y$ with $s=y-x$, $A y=\nu(s)\ne0$ by Proposition 2, $a=-v^2$, $b=f(y)$ and $D=\det(u,q_y)$. On the universal cover let $\widehat D(x,y)=D(-x,-y)$ and $\widehat\nu(s)=\nu(-s)$. Both sets of functions satisfy (4) and
$$
 \dot D=\frac{V'D-\nu D^2}{v}
           +v\left(h b-\delta\nu\,\frac{b^2+D^2}{r}\right).       \tag{11}
$$
Here $V'=V'(z(x))$ is even in $x$, $v$ odd, and the phase identities use the negative reflected angle derivatives. Again $r>0$, and $\dot D$ is nonzero at a zero of $D$ by §3.

First, the two determinants vanish on a **common graph** $x=X(s)$ defined for every real $s$, between the upper and following lower turn. At a minimum of $b$ there is a zero at the passage through the bottom of the well for each determinant, by §§3–4. Both zero arcs lie on $a'/a=b'/b$, a unique local real arc there by strict monotonicity near the two extrema. Continue the zero of $D$ along $s$, using $\dot D=\partial_x|_s\ne0$ at each zero. The graph cannot end at finite $s$, by compactness of the closed time segment, the nonzero values at the two turns and local continuation at every limiting zero. Equivalently there are finitely many simple zeros along each such segment and their order cannot change. The analytic function $\widehat D(X(s),X(s)+s)$ vanishes on the initial arc and therefore everywhere. This continuation concerns equality of the **zero curves**, before solving for either determinant.

Suppose $\nu(s)-\nu(-s)$ has a nonzero leading term of order $j\ge1$ at zero. In coordinates $x,s$ all differences below use comparison at the same point. On a neighbourhood of the common graph at $s=0$, (11) with zero initial value at $X(s)$ gives
$$
                          D-\widehat D=O(s^j).
$$
One may simply differentiate the two regular ODEs at fixed distance from the graph through order $j-1$. The vanishing coefficients continue by analyticity in $x$ to a neighbourhood of the upper turn. There $D$ has no zeros. By (4) both $P_1-\widehat P_1$ and $Y_1-\widehat Y_1$ are $O(s^j)$ there. But $\partial_s P_1=\dot Y_1$ in these coordinates. Consequently
$$
                 P_1-\widehat P_1=O(s^{j+1})
$$
on that neighbourhood. At the turn $a=a'=0$, $a''=-2(V')^2$ and $D=V'/\nu$. Differentiating $2DrP_1=a b'-b a'$ along the flow gives
$$
              \dot P_1(0,s)=V'\nu(s)
$$
and the reflected formula with $\nu(-s)$. This contradicts the extra order of vanishing. Thus $\nu$ is even by analyticity. Equation (11) and the common zero graph now force $D=\widehat D$ on an open set and hence everywhere. The orientation contradiction in §6 applies. This proves Proposition 4. It gives another way to finish §8 once evenness has been obtained from (6).

**A test for $L\ne0$.** Suppose $A y$ never vanishes and the strength profile is even as above. Use the same coordinates, now with $C(s)=-L/\nu(s)$,
$$
     a=C(s)-v^2,\quad b=f(y)-C(s),\quad r=f(y)-v^2 .
$$
Equations (4) and (11) still hold with primes on $a,b$ meaning **flow** derivatives: $u\cdot\dot q_y=f'/2$ and $\dot u\cdot q_y=f'/2$ are unchanged. On the line $s=0$ consider the explicit function
$$
          N_0(x)=(C(0)-v^2)f'(x)-(f(x)-C(0))\,2v V' .
$$
If $r>0$ on this time segment and $N_0$ has just one zero between the two turns and it is simple, shear is impossible. Indeed both determinants must vanish at that point by opposite signs at the turns and (4), and vanish simply there as in §3. The two zero graphs now solve the two equations $N=0$ and $\widehat N=0$ with the same simple leading equation. If $\nu-\widehat\nu$ has order $j$, the graphs agree through order $j-1$ by the implicit function theorem. Thus the ODE comparison gives $D-\widehat D=O(s^j)$ again. The argument using (4) gives the same extra order for $P_1-\widehat P_1$. At the upper turn, however,
$$
 P_1(0,s)=-\frac{L f'(s)}{2V'f(s)},\qquad
 \dot P_1(0,s)
 =\frac{-L f''(s)+2(V')^2(\nu(s) f(s)+L)}{2 V'f(s)}
    -P_1(0,s)\left(\dot D/D+f'/f\right).
$$
Since $f'(0)=0$, the difference of the last terms is $O(s^{j+1})$, leaving the same contradiction. If $\nu$ is even the graphs coincide locally and (11) gives the same orientation contradiction. One may choose either turn and any reflection center for this test, with $C(0)$ taken on the corresponding line.
