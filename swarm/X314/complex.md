# Affine generators with a conjugate eigenvalue pair

**CLAIM.** The standing case of [metric.md](metric.md) is impossible for a nonreal eigenvalue.

Use a real basis with horizontal part $M_h=aI+\omega J$, $J$ a quarter turn, $\omega\ne0$, and vertical part $M_z=c$. Call the coordinates $(x,y,z)$ and shift the horizontal center to zero. Write $C=G^{-1}$. In $C_t=e^{-tM} C e^{-tM^T}$ the horizontal scalar, horizontal traceless block, mixed block and vertical scalar have exponents
$$
            -2a,\qquad -2a\pm2i\omega,\qquad
                   -(a+c)\pm i\omega,\qquad -2c
$$
respectively. Each nonzero rotating block supplies its two independent real components by independence of exponentials. If both rotating blocks are present the inverse span has dimension at least five, excluded in [metric §4](metric.md). If both vanish the physical motion is uniaxial. We treat the two remaining cases separately.

## 1. A useful complex projection

When the horizontal block of $G$ is nonscalar, $H_t$ has a complex rank-one limit corresponding to $\xi=x+i y$. Indeed take purely imaginary $t$ with the sign giving the leading horizontal second harmonic and divide by its coefficient. The real parts of the eigenvalues only supply unit factors on this path and the mixed rotation terms are of lower order. By [metric (4)](metric.md),
$$
              \xi\, D g_\xi=n(D\xi)g_\xi,\qquad g_\xi=D^2 \xi       \tag{1}
$$
for a constant complex $n$ since $K\xi=(a+i\omega)\xi$. On a generic line $\xi$ is nowhere zero and $g_\xi$ is then nowhere zero. For the first assertion the saturation of the straight line $\xi=0$ by the magnetic flow has measure zero, being covered by countably many smooth two-parameter images. The avoidance is open on the regular part by continuity of the period. For the second, use (1) and the span hypothesis.

If the horizontal acceleration is radial, $g_h=\mu(x,y,z)(x,y)$ with **real** coefficient, then $D\mu=0$ on this open family. Indeed the projected angular momentum $x B_y-y B_x$ is a first integral and nonzero on generic lines by [metric §3](metric.md). Thus $D\xi$ never vanishes there. At an extremum of the nonzero real $\mu$ on such a line, (1) gives $n=1$, proving the assertion.

## 2. A nonscalar horizontal inverse block without mixing

If $a\ne c$, the inverse span contains all three symmetric horizontal matrices and the vertical diagonal unit. Normalize the direction of $g$ to $(v,w,1)$. Equation [metric (1)](metric.md) gives
$$
               w_x=v_y=0,\qquad v_x=w_y,\qquad v w_z-w v_z=0 .
$$
Thus $v=A(z)x+b(z)$, $w=A(z)y+d(z)$. If $A=0$ identically, the last relation gives proper span. Otherwise $b/A,d/A$ are constant. The direction is proportional to $(x-x_0,y-y_0,Z(z))$. The horizontal center is fixed by $K$ by acceleration covariance, so $x_0=y_0=0$.

If $a=c$, use complex eigenvector coordinates $\xi,z,\bar\xi$ in the order of [diagonal §3](diagonal.md). The middle scalar exponent coincides with the extreme cross exponent. The extreme diagonal coefficients of the inverse metric in these coordinates are nonzero since the real horizontal block is nonscalar. The extreme cross coefficient is nonzero by positivity. Thus precisely the same direction equations (3) there hold in these coordinates. For clarity, upon normalizing $g_z$ to one, $v=g_\xi/g_z$ depends on $\xi,z$ and $w=g_{\bar\xi}/g_z$ on $\bar\xi,z$. Their extreme derivatives are either both nonzero generically or both identically zero by conjugation. In the latter case (3) there gives a constant ratio and proper span. Complexify locally in the former case. The separated-function calculation through $p_1 K_1=p_3 K_3$ applies verbatim. Both extreme rates are nonzero, so $p_1=p_3=0$. Hence again the direction is proportional to $(x,y,Z(z))$ in real coordinates. The common slope is real by conjugation.

In either case $g=\mu(x,y,Z(z))$, with the notation meaning a scalar $\mu$ multiplying the displayed vector. That vector is a physical gradient, since $G$ is block diagonal. By §1, $D\mu=0$, so $d\mu\wedge dQ=0$ and $DF\not\equiv0$ give constant $\mu$, locally and thus $u=0$ by horizontal covariance. This is impossible.

## 3. Mixed inverse block, different expansion rates

Now the horizontal inverse block is scalar. Rescaling the horizontal and vertical units makes
$$
        C=\begin{pmatrix}I&b\\ b^T&1\end{pmatrix},
                \qquad 0<|b|<1 .
$$
If $a\ne c$, the inverse span contains the horizontal identity and vertical unit separately, besides both mixed terms. As above normalize to $(v,w,1)$. For $R=(v,w)^T$ and its horizontal derivative matrix $L$ the equations are
$$
          L=L^T,\qquad R_z\parallel R,\qquad
                       R_z=(L-\operatorname{tr}(L)I)R .           \tag{2}
$$
For example the two mixed equations are $w_z=v w_x-w v_x$, $v_z=w v_y-v w_y$.

On a generic open set the unit vector $n=R/|R|$ is independent of $z$ and has straight integral lines in the horizontal plane, since $L n$ is parallel to $n$. As a unit planar direction constant along itself, it is locally $\nabla_h r$ for a signed distance $r$ (its planar curl vanishes). Symmetry of $L$ then gives $R=f(r,z)n$. The last equation of (2) reads $f_z=-f^2\Delta_h r$. Thus the level curves of $r$ have constant curvature along each. They and their parallel curves are parallel lines or concentric circles. The first case gives proper span. In the second take the positive radius $r$ and absorb the orientation in $f$. We have $\Delta_h r=1/r$, so $r/f=z+h(r)$. Hence the direction in these coordinates is proportional to
$$
                       (x-x_0,y-y_0,z+h(r)) .
$$
Horizontal covariance fixes the center at zero. Write $K_z=c z+d$. If $c=0$ and $d\ne0$ this contradicts the real rank-one limit for the vertical coordinate in [metric §2](metric.md) (take real time with the vertical exponent dominant). Shift the center for $c\ne0$ so $d=0$ in every remaining case. Vertical covariance now gives $a r h'=c h$. If $c=0$ this is a central force, excluded by [metric §3](metric.md). For $c\ne0$ the function $h$ is either zero or nowhere zero and continues to every $r>0$. The direction relation therefore continues off the vertical line, whose removal leaves the open solid connected.

The vertical projection gives a patch of $z=0$ with $g_z=0$ by the same rank-one limit. If $h\ne0$, all of $g$ vanishes there, impossible by [metric §2](metric.md) since the dual of $dz$ is not a right eigenvector. The case $h=0$ is again central.

## 4. Mixed inverse block, equal expansion rates

Still use the matrix $C$ in §3, now with $a=c$. The physical squared norm in this frame is
$$
    \|(v,w)\|_G^2=|v|^2+\frac{(w-b\cdot v)^2}{1-|b|^2},
                   \qquad v\in\mathbb R^2,\ w\in\mathbb R .        \tag{3}
$$
Here $G$ has nonscalar horizontal block, so (1) and the complex rank-one limits at both Laurent endpoints apply. By [period-metric §2](period-metric.md) we must have $a=0$. The velocity $V=T B$ on each line decomposes into horizontal $v$ and vertical $w$ in these coordinates. The finite motion replaces $b\cdot v$ in (3) by $b\cdot R_k v$ with $R_k$ the horizontal rotation of angle $\omega k$.

The second harmonic of $P$ of [period-metric §1](period-metric.md) is generically present. Otherwise $\overline{(D\xi)^2}=0$ on all regular lines. By (1),
$$
                   (1+n)(D\xi)^2-2\xi g_\xi
$$
is a first integral. Its mean is zero by integration by parts. Therefore $D\xi/\xi$ on a generic line satisfies
$$
             D(D\xi/\xi)=\tfrac12(n-1)(D\xi/\xi)^2 .
$$
Every periodic solution is constant, by taking a reciprocal off zero. Hence the horizontal trajectory is a uniform circle with constant nonzero angular speed on each generic orbit.

This is impossible. By (3), a physical orthonormal frame may use horizontal coordinates $x,y$ and vertical coordinate $Z=(z-b\cdot(x,y))/\sqrt{1-|b|^2}$. In physical cylindrical coordinates write $\Omega$ for the angular speed, $W=D Z$ for the vertical speed. The radial speed is zero and $D\Omega=0$. Thus $Q_\phi=0$, $Q_r=-r\Omega^2$. Locally $\Omega$ is independent of $\phi$ and, by $D\Omega=0$ where $W\ne0$, also of $Z$. Divergence then gives $W_Z=0$. The height acceleration $D W=\Omega W_\phi=Q_Z$ is independent of $\phi$ and $Z$, so $D^2 W=0$. These local identities on a nonempty open set would force $W=0$ on every trajectory by analyticity and boundedness. This contradicts full span.

Consequently $P$ has both Laurent degrees $\pm2$ on a generic patch. By [period-metric §§1, 3](period-metric.md) there is a pole of $p_1$ at a finite nonzero rotation parameter $\zeta=e^{i\omega k}$. If it is on the unit circle, $J_k\ne0$ there because $g_\xi$ never vanishes on a generic line. Then there are two distinct poles with the same $P$.

## 5. The pole conditions give an ellipse of projected velocities

Take first any pole off the unit circle. Rotate the horizontal axes to write $b\cdot R_k v=\beta v_1+i\gamma v_2$ with $\beta,\gamma$ real and $\gamma\ne0$. At this pole (3) is constant along the line by [period-metric (2)](period-metric.md). Its imaginary part gives $v_2(w-\beta v_1)$ constant. Since $v_2$ has mean zero the product vanishes. The projected orbit cannot lie in a straight line. Otherwise the horizontal acceleration, which is nowhere zero by §1, has one fixed direction and strict sign against some constant vector, contrary to its zero mean. Hence $w=\beta v_1$ by time analyticity. Thus the magnetic trajectory lies in a plane which is a graph over the horizontal plane.

If all poles are on the unit circle, take the indicated two values with the same $P$. The difference of the two squared terms in (3) vanishes along the line. The difference of the linear forms cannot vanish identically, by the distinct rotating covectors and the same straight-line exclusion. Hence their sum vanishes. Again $w$ is a real linear function of $v$ on this line and the trajectory is a graph in a plane.

Substitute the linear relation into the constant norm at the pole. This gives
$$
                            v^T L v=C_0
$$
for a real symmetric matrix $L$ and a nonzero constant $C_0$ (in the nonreal case the square has become $-\gamma^2 v_2^2$). Every horizontal direction occurs projectively, since each nonzero real linear functional on the velocity has zero mean, and $v$ never vanishes by the graph relation and nonvanishing field. Therefore $L/C_0$ is positive definite. The horizontal velocity runs on a centered ellipse, everywhere regularly since $g_\xi\ne0$.

Over a primitive orbit the projected position is a simple regular closed plane curve by the graph property. Its tangent has winding $1$ or $-1$ by the turning theorem. The velocity goes around the ellipse with that winding, and its derivative $g_\xi$ has the same winding. Integrating (1) around the line shows this winding equals $n$ times the winding of the position around zero. The latter must therefore be nonzero, and for a simple curve equals the tangent winding with its orientation. Thus $n=1$. Now $D^2\xi/\xi$ is constant along the line. Periodicity and nonconstant projection give a single harmonic of the position, hence the same for the full trajectory plus its constant by the graph property.

These arguments apply on a generic open set. [Theorem C](finite.md) excludes this case since the selected torus is transverse by [commuting §1](commuting.md). This completes the complex eigenvalue case.
