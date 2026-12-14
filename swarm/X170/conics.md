# Geometry of the generator curves, without prescribing their parametrization

**CLAIM, internal proof.** A one-torus restriction for the analytic [brief](BRIEF.md), in the **transverse** case. The primitive QS generator is $K=N\partial_{\theta_B}+M\partial_{\phi_B}$. Its orbits are the phase circles, or the connected components of the regular strength contours. The time on these orbits matters in [orbits.md](orbits.md) and [embedding.md, §3](embedding.md). Here there is no such hypothesis.

**Theorem 1.** If the generator orbits on the selected torus are ellipses as **sets** in Cartesian space, including circles, they are coaxial circles, $K$ is physical rotation up to orientation, and the field on the torus is rotational. This does not assume anything about the transform except transversality. It excludes transverse QH, and leaves only the QA cases of [indicial.md](indicial.md). In particular shear is excluded unless the transform is rational, pressure is active and the discrete condition there holds.

**Theorem 2.** At irrational transform a more general shape is impossible. Even on an open band of phase circles, suppose there is a regular trigonometric parametrization
$$
      Q(t,\theta)=\sum_{j=-n}^n Q_j(t)e^{ij\theta}
$$
of each generator orbit once, with coefficients analytic in magnetic time $t$. Assume on the band that $Q_n\cdot Q_n\ne0$ (bilinear dot) and that the Laurent polynomial $Q_\theta\cdot Q_\theta$ has only simple roots in $\mathbb C^*$. Then the given transverse angular QS torus cannot occur. No relation between the parameter $\theta$ and the generator time is assumed. The shapes need not be planar, and the degree $n$ is arbitrary.

## 1. A change of speed

Use magnetic time $t$ and generator time $u$ on the cover as in [orbits.md, §1](orbits.md). Thus
$$
 X(t+L,u)=X(t,u+\eta),\quad X(t,u+2\pi)=X(t,u),\quad
 |X_t|^2=b(t)^2,\qquad X_t\cdot X_u=A
$$
for constant $A$. For each $u$, $X(t,u)$ is analytic along the flow, with the same property for derivatives in $u$ by analytic dependence on initial conditions. On the given band write $X(t,u)=Q(t,\theta(t,u))$, choosing $\theta_u>0$. Put
$$
 E=Q_\theta^2,\qquad F=Q_t\cdot Q_\theta,\qquad G=Q_t^2,\qquad
 H=F+E\theta_t .
$$
All functions on the right are now viewed as functions of $t,\theta$, except that $\theta_t$ denotes the velocity at fixed $u$, evaluated at the inverse point. We have
$$
           H^2=D:=F^2+E(b^2-G),\qquad \theta_u H=A.               \tag{1}
$$
For $A\ne0$, $H$ has strict sign. Compatibility of the two derivatives of the inverse function $u(t,\theta)$ gives
$$
             H_t+\partial_\theta\left(\frac{D-H F}{E}\right)=0, \tag{2}
$$
where $H_t$ is at fixed $\theta$. It is the equation for the transported angular density $H/A$. For $A=0$ simply use $H=D=0$.

For $A\ne0$ work over the meromorphic coefficient field in $t$, allowing local restriction to an ordinary subinterval. If $D$ is not the square of a rational function in $e^{i\theta}$ even over an algebraic extension of the coefficient field, (2) forces
$$
                    D/E=c(t)
$$
since $H_t=H D_t/(2D)$ and the rational and irrational parts separate. Otherwise $H$ itself is a Laurent polynomial of degree at most $2n$ in each direction, by (1). Indeed one takes the local square root on a subinterval with nonzero leading coefficient, agreeing with the real sign. Its coefficients are analytic by Fourier integration. These alternatives can equally be taken over the field of meromorphic germs at an ordinary point. In particular they apply to a noncircular geometric ellipse: its parametrization by a center and two semiaxes can be chosen analytic on a small band. One justification is that the unique plane and center and the positive definite plane quadratic form defining the ellipse can be fitted from finitely many distinct analytic points $X(t,u_j)$ on it. Choose a noncollinear triple and five distinct points for the conic (uniqueness follows also by restricting a quadratic polynomial to an ellipse). The simple principal axes can then be continued analytically. For circles a noncollinear triple suffices.

## 2. A non-null leading coefficient

Assume the two hypotheses on the Laurent polynomials in Theorem 2, with no arithmetic assumption for now. Thus $E$ has top and bottom degrees $2n,-2n$ and only simple nonzero roots. In the case $D/E=c(t)$, $E$ divides $F^2$ hence divides $F$, so $F/E$ is independent of $\theta$ by degrees. Translate $\theta$ by a function of $t$ to make $F=0$. This leaves $D/E$ independent of angle. Equation (2) gives $H_t=0$, hence $E=H(\theta)^2/c(t)$. But the top coefficient of $E$ is $-n^2 Q_n^2$, constant by $F=0$ at degree $2n$. It is nonzero, so $c$ is constant, and $E$ is independent of $t$. As $G=b^2-c$ this would be a locally flat metric. The curvature then vanishes everywhere by analytic continuation in magnetic time at each $u$. This is impossible at a maximum of $|X|^2$ on a compact immersed torus, where the Hessian test gives a definite second form.

In the Laurent case (2) says that $H(H-F)/E$ cannot have a pole at any point of $\mathbb C^*$, since its angular derivative is Laurent. At a root of $E$ either $H-F=0$ or $H=0$, which also implies $F=0$ by (1). The same conclusion for $A=0$ follows from $H=0$ and $E\mid F^2$. The simple-root hypothesis and degrees therefore give
$$
                     \theta_t=(H-F)/E=\beta(t).
$$
By a translation we obtain a trigonometric parametrization in a **fixed** circle variable $\theta=\Theta(u)$ independent of $t$. It now holds for all real $t$, by analytic continuation of the evaluations $X(t,\Theta^{-1}(\theta))$ (interpolate from $2n+1$ distinct points and continue the identity). In this fixed parametrization
$$
       |Q_t|^2=b(t)^2,\qquad Q_t\cdot Q_\theta=A/\Theta'(u)
                         \quad\text{independent of }t .            \tag{3}
$$

If the transform is irrational, the span of the scalar functions of $u$ given by the components $X_i(t,\cdot)$ at all $t$ is now finite dimensional, contained in the span of $e^{ij\Theta(u)}$, $|j|\le n$. It is stable under $u\mapsto u+\eta$ and its inverse. This shift is unitary on that subspace in the usual circle $L^2$ norm. Each eigenfunction is a single Fourier mode by the distinct multipliers $e^{ij\eta}$ at irrational direction. Thus the orbits have finite expansion in **actual generator time**. The contradiction now follows from [orbits.md](orbits.md), proving Theorem 2. The argument needs only the stated hypotheses on an open band.

## 3. Noncircular ellipses at any transform

For $Q=c+a_1\cos\theta+a_2\sin\theta$ with noncircular ellipse image, $Q_1^2\ne0$ and $E$ has four simple complex zeros, since its constant plus second harmonic has strictly positive minimum on the real circle and is nonconstant. Thus (3) holds. Write $P=Q_1$ in the resulting fixed parametrization. Then $P'^2=0$, $P'\cdot P$ is constant, so $P^2$ is constant by boundedness on the real axis. Here all coefficients of the continued parametrization are bounded by boundedness of $X$.

If $P$ is constant the first identity gives $c'$ nonzero. The second would have to be zero since a pure first harmonic cannot have strict sign. Then $c'$ is normal to a fixed plane, contradicting boundedness and the speed lower bound. Otherwise where $P'\ne0$ the vector $P''$ is orthogonal to $P,P'$, hence parallel to $P'$, since $P^2\ne0$ and $P'$ is null. The projective line of $P'$ is constant and the resulting affine line for $P$ extends globally by analyticity. After a rigid choice of axes the embedding in complex horizontal and real vertical coordinates is therefore
$$
      Q=(Z(t)+r(t)e^{i\theta},\ h(t)+\operatorname{Re}(d e^{i\theta})),
      \qquad d\ne0\text{ constant}.
$$
Indeed the affine offset is perpendicular to the fixed null direction, so its horizontal part is absorbed in that direction. The first harmonic of $|Q_t|^2$ gives $Z'=0$. The first harmonic of $Q_t\cdot Q_\theta$ then gives $h'$ constant, hence zero. The minor semiaxis $|r|$ is nonzero by immersion and periodic by recurrence of the **image** ellipse. At an extremum of $|r|$, $Q_t$ is parallel to the horizontal circle tangent. Taking a point with zero vertical $\theta$ derivative gives rank loss. This proves that there cannot even be a band of noncircular ellipses. In particular the hypotheses of Theorem 1 leave only circles, since a noncircular member would persist.

## 4. Geometric circles with nonzero pairing

Write $Q=c(t)+R(t)e(t,\theta)$ with $e=e_1\cos\theta+e_2\sin\theta$ a unit vector in the circle plane, $n=e_1\times e_2$ and $\tau=e_\theta$. Choose the frame parallel with respect to its in-plane spin, so $e_t=-(n'\cdot e)n$. Put $p$ for the projection of $c'$ into the plane and $s=c'\cdot n$. The three components of $X_t$ along $(e,\tau,n)$ are
$$
               R'+p\cdot e,\qquad h=p\cdot\tau+R\theta_t,
                         \qquad s-R n'\cdot e .
$$
Thus $H=R h$, $h^2=b^2-(R'+p\cdot e)^2-(s-R n'\cdot e)^2$ is at most second harmonic, and (2) reads
$$
              (Rh)_t+\partial_\theta(h^2-h\,p\cdot\tau)=0.        \tag{4}
$$
Suppose $A\ne0$. Unless $h$ is independent of $\theta$, it must be a constant plus a nonzero first harmonic by the same radical separation as above. On an interval with nonzero first harmonic, the second harmonic in (4) forces that first harmonic to be exactly $p\cdot\tau$ (the positive top coefficient of a product is the product of the two positive top coefficients). Write $h=h_0+p\cdot\tau$, $h_0\ne0$ by strict sign. Since $(p\cdot e)^2+(p\cdot\tau)^2=|p|^2$, the second harmonic in the speed square gives $n'=0$. The first harmonic gives $R'p\cdot e+h_0 p\cdot\tau=0$, impossible for nonzero $p$. Therefore $h$ is independent of angle. Now $\theta_u=A/(Rh)$ is identically one by the degree. Equation (4) forces $p=0$, and the speed square gives $n'=0$. All circles are coaxial and the action is rotation.

## 5. Geometric circles with zero pairing

Now $h=0$. The speed condition says the affine map on the unit plane circle
$$
              e\longmapsto (R',s)+(p\cdot e,-R n'\cdot e)
$$
has constant positive norm. Comparing first and second harmonics, either $p=n'=0$, or
$$
           R'=s=0,\qquad c'=p=\epsilon R\, n\times n',\qquad
                    b=R|n'|,\qquad\epsilon\in\{1,-1\}.            \tag{5}
$$
The alternatives cannot meet since in the second $|p|=b$ is bounded below. In the first, the centers move along one fixed axis, $\theta_t=0$ in the chosen frame and the magnetic lines are planar meridians of a torus of revolution. This is excluded by the finite-transform marking, since the magnetic class would have zero longitudinal winding.

In (5) take $n$ oriented by increasing $u$. Both the centers and normals are periodic in $t$ with period $L$. We show that the resulting circles cannot be embedded disjointly.

Two neighbouring circles are linked with absolute linking number one. For a direct verification, the first-order normal displacement of the next circle relative to the first, resolved in the planar radial and plane-normal directions along the first, is
$$
                        (p\cdot e,-R n'\cdot e).
$$
It traverses a circle centered at zero exactly once by (5). Equivalently, the next circle crosses the first plane at two nearby simple zeros of the second coordinate after division by the time increment. The radial displacements have opposite signs there, so exactly one crossing is inside the first disk. By continuity **every** distinct pair is linked: the space of ordered pairs of distinct labels on a circle is connected.

In particular two normals $n_i,n_j$ at distinct labels cannot be parallel or antiparallel. Moreover
$$
                       (n_i\times n_j)\cdot(c_j-c_i)>0             \tag{6}
$$
after choosing the overall sign in this inequality (replace $>$ by $<$ if necessary). Indeed if this product were zero, the two disk chords on the common line of the planes would have the same center, whenever both exist. The boundary of one disk would have zero or two opposite crossings with the other disk, never linking one. Tangencies give the same conclusion by perturbing the radii slightly while keeping the circles disjoint. The sign therefore cannot change.

The normal curve lies in an open hemisphere. Otherwise zero belongs to its convex hull by strict separation of a compact convex set, giving $\sum_i a_i n_i=0$ for positive weights on finitely many distinct normals. Summing (6) with weights $a_i a_j$ gives zero by bilinearity, impossible. On the other hand $n$ is a simple regular spherical loop in that hemisphere. For a pole $e_*$ of the hemisphere, Stokes' theorem gives
$$
                  e_*\cdot\oint n\times dn
                         =\pm2\int_\Omega e_*\cdot n\,dS\ne0 ,
$$
using the disk it encloses in the hemisphere. This contradicts closure of $c$ by (5). It finishes the zero-pairing case.

In the surviving case of §4 the primitive generator is rotation and $B=X_t$ is equivariant, so the conclusions of Theorem 1 follow by the preferred longitude marking and [indicial.md](indicial.md). $\square$

The degree assumptions in Theorem 2 are used to divide by the squared speed polynomial. Repeated complex zeros or a null top harmonic can allow a rational angular correction with poles or nonconstant degree. The circle proof addresses only a special null-top case. There is no assumption here about how the circle or ellipse images continue off the selected physical torus.
