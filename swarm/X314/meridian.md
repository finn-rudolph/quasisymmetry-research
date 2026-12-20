# The zero angular momentum case

**CLAIM. Proposition 12.** Assume an analytic filling in [the brief](BRIEF.md), $R Q=0$ on some open subset for a unit angular speed rotation field, and a nonconstant angular QS torus $S$ with $B\cdot R=0$ on it. If the selection is transverse, then $[R,B]=0$ throughout the connected solid and the rotation preserves $S$. If it is resonant and some magnetic line is nonclosed, the selection is impossible.

Together with [M](active-fold.md) this removes the finite transform restriction for **any filling with a nonclosed line** under rotational total pressure. In this case [A §6](rotation.md) gives preservation of the supplied filling. For an all-closed resonance use [K](closed-resonance.md) regardless of momentum.

## 1. Meridional geometry

The selection misses the rotation axis. Otherwise at a point of intersection $B$ cannot be parallel to the axis, since the Newton equation with rotational $Q$ would confine the complete orbit to this line. Thus the spatial gradient of $L=B\cdot R$ there is nonzero. Its zero level locally equals $S$ and contains an open axial interval. Continuing at every such point would put the whole rotation axis in the compact $S$. Consequently orbits on $S$ are planar, in half-planes of constant azimuth $\phi$, and they are closed since a planar orbit cannot be dense in a regular torus.

For a transverse selection use $t,y$ of A §4 with $B=\partial_t$, $Y=\partial_y$, $A=B\cdot Y$ a constant. Then in meridional notation $\phi=\phi(y)$ and
$$
      v=\dot q,\quad v^2=F(t)>0,\quad\dot v=\nabla_q Q,\qquad
          v\cdot q_y=A,\quad \nabla_q Q\cdot q_y=0 .
$$
If $A=0$, $q_y=0$ on every orbit by density of points where $v$ and its derivative are independent. Indeed these are time analytic and an orbit confined to a straight line is impossible. The torus and field trace are rotational. We show in §3 that this suffices for the ambient conclusion.

## 2. A nonzero pairing is impossible

Suppose $A\ne0$, so $q_y$ is nowhere zero. A zero of $\delta=\det(B,Y,R)$ exists by zero rotation flux. It requires $q_y=(A/F)v$, forcing a critical time. On $S$, $D=[R,B]$ is normal at any such zero by $L|_S=0$ and closedness of $B^\flat|_S$. If $D=0$ at the zero, then $D=0$ on the whole orbit by A (1), so $Rs=0$ on the orbit as well, impossible at a regular time. Thus the zero is simple in time by $B(Rs)=-D s$ and extends around the whole circle at that time as in A §5.

Here the normal strip and equal circulation comparison of A §5 applies directly, with $\ell=0$ and $q_y$ already a nonzero multiple of $v$ on the fold. The two nearby sheets have opposite nonzero normal velocity components, equal nonzero tangential components, and equal $\ddot Q$. Consequently the calculation in A §2 gives parallel level curves in the meridional plane with
$$
                 2(Q(x)-p_S)-v_N(x)^2=I(s)^2/(1-k(s)x)^2 ,
$$
where $x$ is signed normal distance and $s$ here denotes arclength on the reference curve. One can use the regular folded arc itself as reference by the smooth root construction in A §5. In detail the root $Z$ is constant along each nearby projected phase arc with nonzero normal derivative up to the fold. The mixed Hessian calculation makes $|\nabla Z|$ a function of $Z$ on those arcs, so the distance coordinates extend to the fold. Since $I$ is nonzero, the curvature $k$ is constant. The same holds locally around the whole immersed closed fold curve. It is a circle of radius $\rho_0>0$ with center $(r_*,z_*)$, $r_*>\rho_0$.

Place the time origin at this fold. The radial $Q$-germ and common initial speed and tangent fix nearby trajectories up to rotation about $(r_*,z_*)$ in the meridional plane. The initial parameter has constant angular rate since $q_y=(A/F)v$ there. Thus for small $t$
$$
 r=r_*+\rho(t)\cos(\theta(t)+m y),\qquad
 z=z_*+\rho(t)\sin(\theta(t)+m y),\quad m\ne0 .
$$
Here $m$ is an integer and $\dot\theta$ is nonzero. Set $a=\det(v,q_y)=m\rho\dot\rho$. Then $\delta=-ra$ and $\dot a(0)\ne0$.

Write $\nabla s=h_* B\times Y$ for the supplied label, $J=c(y)B-h_*p'Y$, and $dL=L_1(y)\,ds$ on $S$. This last relation uses only $L|_S=0$ and $B L=0$ and invariance of $ds$. The general determinant calculation of [Lemma 2 §1](point-fold.md), before dividing by momentum, gives
$$
       (r a)^{\displaystyle\cdot}=d(y)a^2+
                                 [H(y) F(t)+G(y)] r^2 ,            \tag{1}
$$
where $d=h_* L_1$, $H=h_* L_1\phi_y^2+c\phi_y$ and $G=-h_*p' A\phi_y$. Indeed $F Y^2-A^2=a^2+F r^2\phi_y^2$ and $R\cdot Y=r^2\phi_y$.

All three unknown functions of $y$ in (1) are rational in $e^{imy}$ on an open arc by solving at three fixed times. Use zero and two nearby distinct positive times with $a\ne0$ and $F(t)\ne F(0)$. After subtracting the first row divided by $r^2$, noninvertibility identically would require the two remaining functions $r(t,y)^2$ to be proportional, impossible by their constant radius offset $r_*>0$ and different small angular shifts. Hence (1) is a rational identity for every nearby time.

At the two simple complex roots of $r(t,y)=0$, varying with $t$, avoid the finite poles of the rational functions. Both roots vary since at zero $\dot\theta\ne0$ and $\dot\rho=0$. From (1) and its $y$ derivative at such a root,
$$
       d=\dot r/a,\qquad
       d_y=(\dot r_y a+r_y\dot a)/a^2 .
$$
Differentiate the first identity following that root, using $\dot y=-\dot r/r_y$, and substitute the second. This gives
$$
                      \ddot r+\dot r\,\dot r_y/r_y=0 .
$$
At both roots $\ddot r$ has the same value since the force is radial about $(r_*,z_*)$ in the real parametrization, thus $\ddot r$ is a scalar times $r-r_*$. Write $\lambda=\dot\rho/\rho$ and $\nu=\dot\theta/m$. Then
$$
      \dot r=\lambda(r-r_*)+\nu r_y,\qquad
      \dot r_y=\lambda r_y-\nu m^2(r-r_*).
$$
The part of $\dot r\,\dot r_y/r_y$ changing sign between the two roots is $\lambda\nu(r_y^2-m^2 r_*^2)/r_y$. It is nonzero since $r_y^2=m^2(\rho^2-r_*^2)<0$ and $\lambda\nu\ne0$ at nearby positive times. This contradiction proves $A=0$.

## 3. Rotation from a meridional trace

The following extends A, Lemma 1 to an everywhere meridional rotational trace. Take its defining coordinate $x$ with $Bx=O(x^2)$ and its meridional arclength $l$. Suppose $D=x^jD_0+\cdots$ with $j\ge1$ its first nonzero degree. The same leading equations there with azimuthal speed zero give
$$
         D_0=a T+c e_\phi,\qquad va,\ rc\ \text{constant on each orbit},
               \qquad k v a=0 .
$$
Since $k$ is nonzero somewhere, $a=0$. Use the return map to a section $l=\mathrm{const}$ with coordinates $x,\phi$. We have $\partial_\phi L=D\cdot R$ since $R$ is Killing. Write $L=l_m x^m+\cdots+l_j(\phi)x^j+\cdots$ on this section with $1\le m\le j$ minimal. The coefficient $l_j$ has nonzero derivative somewhere because $rc$ is constant along each orbit. Coefficients below $j$ are independent of $\phi$ throughout the collar, and $l_m$ is allowed to vary when $m=j$.

Here are the section expansions, with $T_0=\oint dt/r^2>0$ on the trace. Both meridional components of $B$ in the rotational coordinates are independent of $\phi$ through degree $j$, since $D_0$ is azimuthal. The section area density preserved by the return is likewise independent of $\phi$ through degree $j$ and positive at zero (choose orientation). Hence through degree $j$ the radial return is independent of $\phi$, tangent to identity, and the angular return is
$$
       \phi_{\rm ret}=\phi+\sum_{i=m}^{j-1} c_i x^i+
                     (c_j+T_0 l_j(\phi)) x^j +O(x^{j+1}) .
$$
Indeed the radius variation to order $j$ solves the scalar equation $dx/dl=B^x/B^l$ with rotation-independent coefficients. The azimuthal increment is the conserved initial $L$ times the time integral of $1/r^2$ up to return, whose Taylor coefficients through order $j$ are independent of the initial azimuth. In particular the first angular shift is $T_0 l_m x^m$ (take $c_j=0$ when $m=j$).

Area preservation makes all radial displacement coefficients through degree $j$ zero. If the first one were $c x^i$, $2\le i\le j$, its Jacobian term $i c x^{i-1}$ could not be canceled since the angular derivative differs from one only at degree $j$ and the section density changes only at order $i$ or higher. Thus $x_{\rm ret}=x+\xi(\phi)x^{j+1}+O(x^{j+2})$. Comparing Jacobians at degree $j$ gives
$$
                    (j+1)\xi+T_0 l_j'=0 .
$$
On the other hand $L$ is conserved. At degree $m+j$ in the displacement of $L$ we get $m l_m\xi+T_0 l_m l_j'=0$. This forces $l_j'=0$ everywhere, using $m<j+1$, also if $m=j$ by continuity. This contradiction proves the rotation by Cartesian analyticity.

## 4. A resonant meridional selection with some nonclosed line

As in Proposition 3, $L=L(s)$, the compact enclosed solid $V$ misses the rotation line and the azimuth has nonzero degree on its generator. Thus each meridional closed line on $S$ has zero class in $V$. Also $S$ is analytic since $L$ is analytic, vanishes there and is nonzero on irrational tori, using the finite order argument of J §1.

Use [J §§2–3](resonance-rotation.md) with $d=f=2(Q-p_S)$ and $g=\nabla_q f$. The meridional speed on $S$ is already positive. At ordinary strength levels $R$ is transverse by independence from $B$. The analytic launch argument of J §2 gives $g\ne0$ also on the critical orbits. J (2) therefore holds throughout $V$ with $d=f$. At regular points with $f>0$ it reads
$$
                \operatorname{div}_q(g/|g|)=-|g|/(2f).              \tag{2}
$$

In fact $f>0$ throughout $V$. Otherwise take a meridional slice of $V$ containing a point with $f\le0$. A regular positive sublevel slightly above zero in that slice is nonempty and compactly inside the slice, since $f$ is positive on $S$. At a point of greatest radius on its boundary the outward normal is $g/|g|=e_r$ and the divergence of that normal is nonnegative, by the second derivative of radius on the boundary curve. This contradicts (2).

There is no full rotation circle inside $V$. Use the set $\Omega$ of J §3. If nonempty it contains a regular level loop enclosing a disk in $\Omega$ with a nonempty compact extremum set inside. As there, approximate a point of greatest radius of this extremum set by regular points. The resulting limit Newton trajectory remains at the extremal $f$ for a common short time, with nonzero speed since $f>0$. Its acceleration vanishes since $g=0$ on the extremum set. In fact at **every** point of this compact set the same argument gives a straight segment through the point with nonzero speed contained in the set. This is impossible at a point maximizing the squared distance to a fixed origin, by strict convexity of squared distance on a line.

Consequently as in J §3 the formula $\epsilon\sqrt f\,\mathcal J g/|g|$ gives a rotational curl-free field on $V$ agreeing with the meridional trace on $S$. Its line integral along a closed magnetic orbit on $S$ is strictly positive, contradicting zero homology in $V$. This completes Proposition 12.
