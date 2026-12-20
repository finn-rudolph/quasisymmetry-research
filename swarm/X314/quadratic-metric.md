# A quadratic dependence on the affine parameter

**CLAIM.** These arguments cover two of the remaining cases in [metric.md](metric.md), a shear with translations and an oblique expansion of a plane leaving the third coordinate fixed. We use $D=B\cdot\nabla$, $V=T B$ and the analytic flux functions of [period-metric §1](period-metric.md).

## 1. Two roots of a common quadratic

Suppose the affine metric $H$ is a quadratic polynomial in $q$, with $q=k$ or $q=e^{ak}$ for $a\ne0$, $k$ the affine time. Write
$$
          P(q,x)=\overline{V^T H(q)V}=A q^2+2C q+E,\qquad A>0
$$
on the entire regular part. We need the cases where $p_1=\partial_k\log(T\circ\varphi_k)$ continued as a rational function of $q$ by [metric (2)](metric.md) has growth strictly below the degree of $\partial_k P$ at infinity. For the exponential parameter assume also that $E$ is nonconstant.

The minimum $m=E-C^2/A$ of the quadratic is nonconstant on the regular part. If constant, at any tangency point of $K$ on any supplied torus we have $K I=0$, $I=T^2\bar F$. Hence $I=m$ there, since the parameter derivative in time is nonzero at time zero. Thus $I$ would be constant throughout, whereas $P$ has positive leading coefficient. Also $K I\not\equiv0$.

The rational function
$$
                 \psi=p_1/(\partial_k P)
$$
is a meromorphic function of $P$ locally in the joint variables $q,x$ at a generic real starting point. Indeed $T$ is locally a function of $I$, and the derivative is its logarithmic derivative with respect to $I$. Thus $d\psi\wedge dP=0$ continues rationally. Near $q=-C/A$ at a generic point, $P$ is a submersion in the joint variables since $dm\ne0$. So $\psi$ is meromorphic in $P$ there as well, by using $P$ as a coordinate. This proves it is even in $q+C/A$ at each generic point, hence rational in $P$. For example multiply numerator and denominator by the reflected denominator to make both polynomials even. The rational function of $P$ is the **same** on a local patch of base points, by agreement with the same germ of the logarithmic derivative at a regular real time.

It is nonzero by nonconstant $u$, and tends to zero at infinity by the degree bound. Let $P_*$ be a finite pole. Generically $P_*\ne m$ and, for the exponential parameter, $P_*\ne E$. The two roots of $P=P_*$ are distinct and correspond to finite complex times. At both, $p_1$ has a pole. Therefore $V^T H(q)V=P_*$ all along the line at each root by [period-metric (2)](period-metric.md). This last implication only uses the rational identities of §1 there and has no growth requirement. The nonsingular conic argument there gives $P_*\ne0$. Equivalently, on this open family,
$$
             V^T H(q) V=P_*+\gamma(P(q,x)-P_*),
       \qquad \gamma=\frac{[q^2] V^T H(q)V}{A} .                  \tag{1}
$$
This is equality of quadratic polynomials with the indicated leading terms and two common values.

## 2. A scalar moment that cannot be constant

Suppose $z$ is a real rank-one limit coordinate as in [metric §2](metric.md), with $K z=0$. Then $\overline{(T D z)^2}$ is nonconstant on the regular part. We give details, since the scalar force in this case need not initially be a power.

In that reference (3) gives
$$
                 Dg_z=c(z)(D z) g_z,\qquad g_z=D^2 z .             \tag{2}
$$
Here $c$ is meromorphic in the real variable on the projected coordinate interval. Indeed $c=Dg_z/((D z)g_z)$ is a quotient of analytic functions on the domain with $dc\wedge dz=0$ wherever defined. On any small box take a generic vertical slice defining a one-variable meromorphic quotient. The equality to the original quotient follows by constancy in the other variables on an open set and analytic continuation after clearing denominators. The interval functions agree on overlaps and glue along chains of boxes by the one-variable identity theorem.

Choose a nonconstant periodic height motion on a regular line for which $D z\ne0$ whenever it encounters a pole of $c$. Such a choice can be made in a compact band of regular tori. There are finitely many relevant pole heights there. At each height the subset of $D z=0$ in a plane patch has area zero unless $D z$ vanishes identically in that patch, by real analyticity. The latter patches are invariant locally and thus give constant heights by time analyticity. The magnetic-flow saturation of the area-zero subsets has volume zero by smoothness, using countably many compact time intervals. This proves the claimed choice. In particular all extrema on the chosen orbit avoid poles and are simple turns. At an ordinary height a zero of $g_z$ would imply identically zero acceleration on a time interval by (2).

Between consecutive turns, time inversion defines $g_z=h(z)$ analytic in height. It extends a little beyond both endpoints by (2) with $c$ analytic there. On this whole interval $h'/h=c$ meromorphically. Thus on the full chosen line $D^2 z=h(z)$, and on nearby lines
$$
                             D^2 z=\sigma h(z)
$$
with a positive constant $\sigma$ per line close to one. Indeed choose the factor by evaluating at an ordinary height, use (2) on a small time interval and continue in time. Nearby trajectories remain in the interval of definition through a full period by continuity of the magnetic period; the reference trajectory repeats the same oscillation between the first two turns by time reversal.

Use the scalar time $\sqrt{\sigma}$ times magnetic time, potential $W'=-h$, and energy $e=(D z)^2/(2\sigma)+W(z)$. Here $\sigma$ is analytic locally near a reference stop by $g_z/h(z)$ and $W'$ is nonzero at that stop, so the energy varies over an open interval. Write $z_\pm(e)$ for the two consecutive turning heights. The scalar period and action are
$$
       P_s(e)=2\int_{z_-}^{z_+}\frac{dz}{\sqrt{2(e-W(z))}},\qquad
       A_s(e)=2\int_{z_-}^{z_+}\sqrt{2(e-W(z))}\,dz .
$$
If the number of such oscillations per primitive line is $j$, the moment in question is $j^2 P_s A_s$. The positive integer $j$ is locally fixed since both periods are continuous. These two integrals are analytic throughout the interval of continuation with simple turning endpoints and strictly positive interior kinetic energy. This follows by scaling to a fixed interval and factoring the two simple endpoint zeros of $e-W$.

Decrease $e$ to the first critical value encountered by this oscillation. The interval shrinks inside the original one. There is such a value since the original well contains at least one minimum and the potential is analytic with nonstationary endpoints. If the limiting interval has positive length, a critical contact at the limiting level, interior or at an endpoint, makes the period diverge, while the action stays bounded away from zero. Indeed the reciprocal square root of the limiting kinetic energy is nonintegrable at a zero of order at least two, and one can first restrict the integrals to compact subintervals away from the contact. If the interval collapses to a minimum of order $2l$, write $W=e_*+s^{2l}$ in an analytic coordinate $s$ with nonzero derivative. Scaling $s$ by $(e-e_*)^{1/(2l)}$ shows $P_s A_s$ is of order $(e-e_*)^{1/l}$ and tends to zero. Neither outcome allows a constant positive product on the initial open interval. This proves the claim.

## 3. Oblique expansion of a plane with a stationary third coordinate

Suppose the linear flow is $(X,z)\mapsto(qX,z)$, $q=e^{ak}$, in oblique coordinates with the horizontal plane and vertical line nonorthogonal. Horizontal translation is absorbed in its center. The real rank-one limit at $q=0$ excludes a nonzero vertical translation by [metric §2](metric.md). Write $V=(v,w)$ and the physical squared speed as
$$
                V^T H(q)V=q^2 v^T G_h v+2q w\,b\cdot v+G_{33}w^2
$$
with $b\ne0$. On all lines $A>0$ since a wholly vertical line is impossible. By §2, $E$ is nonconstant. By [metric (2)](metric.md) the growth of $p_1$ at infinity is at most linear. Indeed the numerator has degree at most two, and the denominator generically has degree at least one. Otherwise $(D z)b\cdot B_h$ is constant on every line and zero at a height turn, hence vanishes identically, contrary to analyticity and full span. This gives the required growth bound for §1.

Now $C$ of §1 is generically nonzero. If identically zero, $K I=2a A$ would be nowhere zero, contradicting tangency. At a height turn on one of the lines of (1) with $C\ne0$ one has $w=0$, so the linear coefficient in (1) gives $\gamma=0$, hence $v=0$. This contradicts nonvanishing.

## 4. A shear

In orthonormal coordinates take $K=(y+b_1,b_2,b_3)$. The rank-one limit at infinity excludes $b_2\ne0$. Use $q=k$ so the metric evaluates as
$$
        V^T H(q)V=(V_x+q V_y)^2+V_y^2+V_z^2 .
$$
Here subscripts on $V$ denote components. The same limit gives bounded $p_1$ at infinity. Every regular trajectory has nonconstant $y$. Otherwise $K$ acts on its plane by translation. A nonzero translation by every small time would produce closed trajectories intersecting the original. Indeed two sufficiently small translates of a simple closed plane curve have overlapping enclosed interiors and cannot strictly contain one another by equal areas, and the curves cannot coincide under a nonzero translation. This contradicts uniqueness. If the translation is zero, $K$ vanishes on the plane. On the regular part $[K,V]=0$ by $K\log T=-u$. Hence $\partial_x V_z=0$ off the plane and by continuity on it. Along the proposed constant-$y$ line this makes the derivative of $V_z$ in normalized time equal to $(\partial_z V_z)V_z$. Recurrence forces $V_z=0$, again impossible.

Consequently $A=\overline{V_y^2}>0$ everywhere, so §1 applies. Comparing linear and leading coefficients of (1) gives
$$
              V_x=\ell V_y,\qquad
       \ell=\frac{\overline{V_x V_y}}{\overline{V_y^2}},\qquad
            |V|^2=P_*+\frac{V_y^2}{\overline{V_y^2}}(I-P_*) .
                                                                       \tag{3}
$$
The identities continue on the entire regular part. $P_*$ is real and positive by evaluation at a $y$ turn.

On the selected angular torus $I,T$ are constant and the QS is transverse by [commuting §1](commuting.md). Thus in aligned normalized time $|V|^2$ has one common nonconstant waveform. By (3), $I\ne P_*$ and $\gamma=V_y^2/\overline{V_y^2}$ has a common waveform too. Put $m_h=(1+\ell^2)\overline{V_y^2}$ on each line. Since
$$
                  V_z^2=P_*+(I-P_*-m_h)\gamma
$$
is nonnegative and vanishes at a height turn, $m_h=I-P_*+P_*/\max\gamma$ is the same on every line.

In particular the plane trajectories have one common shape in aligned time, with horizontal direction $(\ell,1,0)/\sqrt{1+\ell^2}$ and the fixed vertical direction. The two velocity components in this frame have fixed squares. The signs in their analytic square roots are locally fixed in the line parameter by continuity at a nonzero time for each. Thus in-plane displacement under variation along the initial QS phase circle is just translation. Indeed the frame's horizontal derivative is normal to the plane. On the aligned finite cover used in [finite §2](finite.md), the pairing of this displacement with the velocity is constant in time by the angular covariant condition. Its time integral is zero since the trajectory closes. The velocities span the plane, so the translation vanishes. This leaves purely normal displacement of congruent plane trajectories, impossible by [the disk argument in finite §2](finite.md). This excludes the shear.
