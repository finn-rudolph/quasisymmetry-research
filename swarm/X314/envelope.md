# A regular fold with varying angular momentum

**CLAIM. Proposition 13.** Keep the analytic filling of [Theorem N](momentum.md) with $RQ=0$ on an open set. On a transverse angular torus $S$ allow the angular momentum $\ell=B\cdot R$ to vary with the orbit. Suppose the field has no commuting rotation. Use magnetic time $t$ and phase coordinate $y$ with $Y=\partial_y$, $B=\partial_t$, $B\cdot Y=A_*$ constant and $F=B^2=F(t)$, as in [A §4](rotation.md). If $R$ is tangent at any point with $\dot F\ne0$, $\ell\ne0$, then
$$
                         [R,B]=0
$$
on **some complete orbit on $S$** with nonzero momentum and $Y=(A_*/\ell)R$ along it. In particular $A_*\ne0$.

Here is a stronger local obstruction. Consider a simple moving fold in the meridional projection at such a point. Follow it in the direction of increasing strength, reversing time and field if necessary. Its squared momentum strictly increases. The fold must reach an orbit where the projected family stops, **before** the next critical time of strength. At a stop the first variation in $y$ of both the meridional position and velocity vanishes for the entire orbit. The argument does not assert that a fold ending in a reversal of the projected family can be continued in the physical torus through that reversal.

The proof below uses no assumption on pressure, shear or current. The new ingredient is the transport of the two allowed velocity branches by their mean on strength contours. We keep the metric and ordinary magnetic time throughout.

## 1. Local sheets

Let $q=(r,z)$, $v=\dot q$, in cylindrical coordinates about the rotation line. We work locally at positive radius, with the unit angular speed generator. A nonzero momentum keeps the whole orbit at positive radius. We have
$$
    \dot\phi=\ell/r^2,\quad |v|^2+\ell^2/r^2=F,\quad
    \dot v=\nabla_q Q+(\ell^2/r^3)e_r,\quad
                      Q(q)=p_S+F(t)/2 .                              \tag{1}
$$
In a regular phase band, $t$ itself is locally a real analytic function of $q$ by the last equality. The meridional velocities have fixed normal component along the level curves. At a tangency $q_y=0$, since it is parallel to $v$ and annihilated by $dQ$. Thus $Y=(A_*/\ell)R$ and $A_*\ne0$ by immersion. Moreover
$$
                  \partial_y v=0\quad\Longrightarrow\quad D=[R,B]=0
$$
at such a point. Indeed $\ell_y=0$ follows from the energy, so the velocity derivative is just the rigid rotation derivative. Conversely if $D=0$ at the tangency then $\partial_y v=0$. In that case $D=0$ on the whole orbit by [A (1)](rotation.md), and $Y=(A_*/\ell)R$ continues by the variational equation.

Otherwise $q_y$ has a simple zero in time, in the scalar coordinate along the strength contour, since $\partial_y v\ne0$ is tangent to that contour. Locally the tangencies are a graph $t=t_c(y)$. If $t_c$ is nonconstant on an interval, shrink to an arc with $t_c'\ne0$. At each such point, $q_{yy}\ne0$ and there is a simple fold of projection at fixed $t$. We call these simple moving folds.

We exclude the alternative of constant $t_c$ on an interval. There $q$ is a fixed point and the velocities range over an arc with fixed nonzero meridional normal component $a$ and varying meridional tangential component $w$. Compare $Q$ to the potential depending only on radial distance from the point on the rotation axis reached along the normal line through $q$, agreeing on that normal line. When the normal is vertical, use just a function of height. In both cases the comparison potential has exactly the same strength history for all those launches, in the sense that its history is independent of the launch direction on the arc. Indeed in the central case the initial radial velocity and the magnitude of the angular momentum about the center are fixed. In the height case the vertical motion is common. Their Cartesian potential germs agree with $Q$. For if the first differing meridional Taylor term had degree $n\ge2$, the two accelerations along matched launches would first differ at order at least $n-1$, so positions differ by order at least $n+1$. The differing term of $Q(q(t))$ at degree $n$ would thus be the homogeneous difference evaluated at $(a,w)$. It is independent of $w$ and vanishes at $w=0$, so is zero identically, impossible. The potentials have the same gradient initially by their construction. Hence there is an extra symmetry. A potential depending only on height is impossible by bounded trajectories. A central potential gives a rotation by the planar congruence argument of [N §1](momentum.md), which uses constancy of the momentum component only in its final identification of **which** rotation. For the existence of a rotation no such constancy is needed.

## 2. A mean coordinate and a discriminant

Work in a small real analytic meridional chart with time $t$ as one coordinate. Let $N$ be the unit normal along which the fixed velocity component $a>0$, and $T$ an oriented unit contour tangent. Thus $\nabla t=N/a$, $\nabla Q=(\dot F/(2a))N$. Write
$$
  k=\langle\nabla_T N,T\rangle,\qquad
  \kappa=N_r/r,\quad \mu=T_r/r,\qquad d=k-\kappa .
$$
Here $k,\kappa$ are the two signed principal curvatures of the surface of revolution of the contour, with the sign convention indicated. Write $w=T\cdot v$. Since $\nabla_N N=-(T a/a)T$, the normal component of (1) is
$$
       a N a + 2 w T a-d w^2-\kappa(F-a^2)=\dot F/(2a).              \tag{2}
$$
At a simple fold the two nearby velocities are distinct by $\partial_y v\ne0$. Unless $d$ is identically zero, their tangential components are
$$
                      w=m\pm\sqrt{H},\qquad T a=d m                 \tag{3}
$$
with $m,H$ smooth up to the simple fold from the doubly covered side, $H$ zero simply in the contour direction there. Indeed use as $m$ the arithmetic mean and as $H$ the squared half difference. At the fold these are smooth one-sided by taking the square-root coordinate of the simple fold and using evenness. The squared difference has a simple zero by the nonzero velocity derivative. The relations extend by continuity even at an umbilic. No analytic regularity of the supplied label is needed.

If $d=0$ identically, (2) gives $T a=0$. The normals are straight and along a contour $T\kappa=\mu d=0$, so each contour is a circular arc centered on the axis or a horizontal line. Normal distances are functions only of $t$, and this again gives a central or height-only potential, excluded in §1.

Use the flow of $aN+mT$ as coordinate lines, with $s$ a local initial contour coordinate, oriented to give $q_s=b T$ with $b>0$. This $s$ is **not** the flux label. Dots from now on mean differentiation at fixed $s$ in this chart, and $T=b^{-1}\partial_s$ on scalars. The meridional motion on either sheet has derivative $\partial_t\pm\sqrt H\,T$. The tangential force equation on each is
$$
        a N w+w T w=a T a-a k w+\mu(F-a^2-w^2).
$$
Averaging and differencing, also using (2), gives
$$
\begin{aligned}
 \dot a&=\dot F/(2a)+\kappa(F-a^2)+d H,\\
 \dot m&=-a\kappa m+\mu(F-a^2-m^2-H)-\tfrac12 T H,\\
 \dot H&=-2(\dot b/b+2\mu m)H,\qquad \dot b/b=a k+T m.               \tag{4}
\end{aligned}
$$
Indeed $\dot N=\kappa m T$, so the mean motion preserves the center on the axis of the sphere tangent to the contour whenever that center is finite. We will not divide by $\kappa$. By differentiation,
$$
  \dot\kappa=-a\kappa^2,\quad T\kappa=\mu d,\quad
                  \dot d=d(\mu m-\dot b/b-a\kappa).
$$
For the last identity use $\dot k=T(\kappa m)-k\dot b/b$.

Set
$$
  Z=\exp\int_{t_0}^t a\kappa\,dt,\qquad
  E=\exp\int_{t_0}^t \mu m\,dt,\qquad
  P=\dot F/(2a^2).
$$
Thus $r=r_0 E Z$, and for two smooth initial functions $\chi,D_0$,
$$
             H=\frac{\chi(s)}{b^2 E^4},\qquad
             d=\frac{D_0(s)E}{bZ}.
$$
The fold is transported at a fixed $s$, which we set to zero, with $\chi(0)=0,\ \chi'(0)\ne0$. This also follows directly since at a moving fold $q_y=0$ and the velocity is the limiting mean. Here and below primes on initial data mean $s$ derivatives. Let $j\ge0$ be the finite order of $D_0$ at zero, $c=j+3/2$. Indeed $d$ is analytic on the initial contour in its analytic arclength coordinate, and cannot vanish on an arc through the fold since transport would make $d=0$ on an open set. This includes an umbilic throughout the fold.

## 3. The sign and a bound on the contour scale

Commute $\partial_t$ with $T$ on $a$, using $T a=d m$ and (4). The result is
$$
 P m=\tfrac32 T H+(\mu+T\log|d|)H .
$$
Initially this holds off zeros of $d$. Multiplying out gives
$$
   P m b^3 E^4=\tfrac32\chi'
      +\chi\big((\log|D_0 r_0|)_s-4 b_s/b-4 E_s/E\big).              \tag{5}
$$
The right side is regular at the fold. On that fold, henceforth with $\dot F>0$, we have
$$
\begin{aligned}
   P m b^3 E^4&=c\chi'(0),\\
   \dot a&=P a+\kappa(F-a^2),\\
   \dot m&=-a\kappa m+\mu(F-a^2-m^2)-P m/(2c),\\
                    (\ell^2)^{\displaystyle\cdot}&=r^2 P m^2/c>0 .  \tag{6}
\end{aligned}
$$
Indeed $T H=P m/c$ there, and differentiate $\ell^2=r^2(F-a^2-m^2)$ using $\dot r/r=a\kappa+\mu m$. The last derivative follows the **fold**, not a single magnetic orbit.

For completeness we derive the additional control needed when $\dot F$ approaches zero. Differentiate (5) in $s$ at zero, with $T m=\dot b/b-ak$. For some constant $C_0$ fixed by the initial functions,
$$
    (3c+4)b_s/b+(4c+4)E_s/E
          +c b\big((T m)/m-2 d m/a\big)=C_0 .                       \tag{7}
$$
Also
$$
    E_s/E=b\mu-(\log r_0)_s-Z_s/Z,\qquad
   (Z_s/Z)^{\displaystyle\cdot}=b d(\kappa m+a\mu).
$$
Finally differentiate the mean acceleration in the $s$ direction and pair with $T$. Directly from (4) it is
$$
      \ddot q=\frac{\dot F}{2a}N+(F-a^2-m^2)e_r/r
                         +H(dN-\mu T)-\tfrac12(T H)T.
$$
Since $(bT)^{\displaystyle\cdot\cdot}\cdot T=\ddot b-b(\kappa m)^2$, at the fold we obtain
$$
\begin{aligned}
 \ddot b={}& b\big[(\kappa m)^2+k a P
       -2\mu m(\dot b/b-a\kappa)-\mu^2(F-a^2-m^2)-\mu Pm/c\big]\\
 &\quad-\frac{P m}{2c}\big[\chi''(0)/\chi'(0)-5 b_s/b-8 E_s/E\big].
                                                                    \tag{8}
\end{aligned}
$$
The last bracket uses $b T^2H=(T H)(\chi''/\chi'-5 b_s/b-8 E_s/E)$ there. Thus (7) eliminates $b_s/b$. In particular when $d b$ and $Z_s/Z$ are bounded, all other geometric quantities $a,m,\mu,\kappa,P$ are bounded, $P/a$ is bounded, and $|m|$ stays bounded below, (8) gives $|\ddot b|\le C(1+|b|+|\dot b|)$ with a uniform constant. No separate bound for $k$ is needed because $bk=b\kappa+bd$.

## 4. Continuation on the regular band

Continue the simple moving fold in increasing $t$ on the physical torus as long as it remains such a fold before the next critical time. All preceding identities continue. To give details, on the ordinary open double sheets the quadratic (2) determines the two velocities uniquely wherever $d\ne0$. The mean-coordinate chart thus agrees on overlaps by ordinary differential equation uniqueness. Along any simple moving fold the mean and squared difference are smooth up to it, by the square-root argument of §2. Thus (3)–(8) continue on consecutive small strips, including possible umbilics, by solving for the initial coordinate of the mean flow on overlaps. The transport of $d$ preserves its finite order $j$ across the moving fold. Equivalently take $s$ initially on the double-covered side and extend it with the mean flow over each compact subinterval. Only smooth finite jets at the fold are needed for (5)–(8). The case $d=0$ on an open strip has already been excluded.

By (6) the radius stays bounded below, since $\ell^2$ is bounded below and $F$ is bounded above. Hence $\mu,\kappa$ are bounded. All of $a,m$ are bounded by the speed bound. $E,Z$ are bounded above and below by positive constants, so $bd$ and $Z_s/Z$ are bounded too.

Suppose the first endpoint is at a regular time. Then $a$ is bounded below by the boundedness of $\nabla Q$ on the compact $S$. Also $P$ is positive and bounded above and below. We claim $b$ stays bounded above and below. The lower bound follows from (6). In applying (7)–(8) for the upper bound we need not first know a lower bound for $|m|$. Its only denominator occurs via the term $b(T m)/m$ in (7), multiplied by $P m$ in (8). Thus the same linear growth estimate applies. Integration over a finite time bounds $b,\dot b$, and (6) now bounds $|m|$ below. In particular the contour derivative of the squared half difference $T H=P m/c$ stays bounded away from zero.

At any accumulation point on the compact torus we have $q_y=0$. If $\partial_y v$ is nonzero there, the fold remains simple in the projection at fixed time. In fact on the preceding fold
$$
            2(T\cdot\partial_y v)^2=(T H)(T\cdot q_{yy})
$$
by differentiating $(T\cdot v-m)^2=H$ twice at fixed $t$. The boundedness of $T H$ gives a nonzero right-hand position derivative in the limit. The fold graph then continues locally by the implicit function theorem, contradicting maximality. Thus a regular endpoint gives a stopped orbit as claimed.

## 5. The next critical time cannot be the endpoint

Suppose instead the physical moving fold reaches the next critical time $t_*$. Write $\tau=t_*-t$. The meridional speed at the fold is bounded below by immersion. Indeed $Y=(A_*/\ell)R$ there, $\ell$ is bounded away from zero, and $|B\times Y|$ has a positive lower bound on $S$. Thus $a^2+m^2$ stays bounded below.

The quantity $F-a^2$ has a limit by $(F-a^2)^{\displaystyle\cdot}=-2a\kappa(F-a^2)$. If $a$ has positive limit, (7)–(8) and the same cancellation as in §4 give bounded $b$, impossible by $P\to0$ and (6). Hence $a\to0$ and $|m|$ stays bounded below. Equation (6) for $m$ shows $P$ integrable up to $t_*$ by integrating the logarithm of $|m|$ and using $P>0$. The curvature $\kappa$ must have a nonzero limit, since $\dot\kappa=-a\kappa^2$ and $\kappa\equiv0$ would make $a$ increasing. The equation for $a$, using the integrating factor for $P$, gives
$$
              a/\tau\ \longrightarrow\ -\kappa_* F(t_*)>0 .
$$
As $F$ is time analytic, integrability of $P$ now requires the zero of $\dot F$ to have order at least two. If the order is at least three, $P/a$ is bounded, $P\to0$, and again (7)–(8) contradict (6).

Only order two remains. In this case $P$ has a positive limit. All of $P,a,m,E,b$ have bounded derivatives through order two up to this endpoint. Here are details of the apparent division by zero. Write $a=\tau u$ with $u$ tending to a positive limit. Then $d a/d\tau$ is a smooth function of $\tau,a,\kappa$ plus $\tau$ times a smooth function of $\tau,u$. Initially $a,\kappa$ are $C^1$ up to zero by their equations, so $\tau u'\to0$. Differentiating $d a/d\tau$ once gives a continuous limit by this last relation, so $a$ is $C^2$ and $u$ is $C^1$ by averaging $d a/d\tau$ on $[0,\tau]$. Now $\tau u''\to0$ by differentiating $a=\tau u$ twice, and the same argument gives $a$ of class $C^3$ and $u$ of class $C^2$. Thus $P$ is $C^2$, and the displayed claims follow from the other equations, including (6) for $b$.

If $j=0$, $d$ has a nonzero limit. In (7) the summand $-2c b d m/a$ is then unbounded and all other terms except $b_s/b$ are bounded. Thus $b_s/b$ is unbounded, contrary to (8), since $P m$ has nonzero limit. If $j>0$, $d=0$ on the fold. Write $g=\dot F/(2a)=aP$ so $\nabla Q=gN$. We have $T g=-P d m=0$ there. Consequently
$$
             \dot g=a\,\nabla^2 Q(N,N)+m\,T g\longrightarrow 0
$$
by compactness of the physical torus. This contradicts the nonzero first derivative of $aP$ at $t_*$. This finishes the proof of Proposition 13.

Selected coefficient identities have **exact** internal checks [envelope_check.py](envelope_check.py), [log](envelope_check.txt). Run

    SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X314 swarm/X314/envelope_check.py
