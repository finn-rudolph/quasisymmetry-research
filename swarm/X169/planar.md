# No nonsymmetric resonant torus when the individual lines are planar

**CLAIM, written proof for review.** In the analytic filling of the
brief assume that the field lines are planar. Their planes can vary
with **both** orbit labels and need not foliate physical space.
It suffices that the scalar
$$
       \det(B,(B\cdot\nabla)B,(B\cdot\nabla)^2 B)
$$
vanish on some nonempty open set. A single resonant angular QS torus
then forces $B=c\nabla\phi$ on the whole connected filling, in a
fixed rigid frame, $c\ne0$. All supplied levels are rotation invariant.
In particular a pair involving any resonant torus is impossible
without symmetry in this class. [turning.md](turning.md) treats
both types under the different plane-foliation assumption.

## 1. The line family

The scalar condition continues analytically. On an orbit with some
nonzero curvature it makes the binormal constant on a curved arc,
by differentiating the unit normal to the osculating plane. The plane
equation then holds for the whole trajectory by analyticity. Every
trajectory is bounded and complete and its speed bounded away from
zero on its torus or the axis, so a straight trajectory is impossible.

Each regular torus has a nonsingular closed one-form annihilating
$B$, obtained by contracting the induced area divided by the norm
of the supplied label gradient with $B$. This is closed because
$B$ is solenoidal and tangent to the nearby levels (or use the
volume disintegration in level coordinates). Its periods on the
two generators cannot both vanish. With incommensurable periods
all its leaves would be dense, impossible for plane curves on an
embedded torus. To see the density directly take its primitive $f$
on the universal cover. A vector field on the torus on which the
form is one lifts to a complete field, so flow identifies the cover
with $f^{-1}(0)\times\mathbb R$ and all fibers are connected.
The dense period subgroup translates any fiber to a dense family
of them. Thus the periods are commensurable and after a normalization
give an integral primitive class. Integration to a circle gives a
submersion with connected circle fibers, also by the same cover
argument. The direction of the pair of periods varies continuously
in a collar and is rational, hence constant.

Consequently around the selected torus we have a smooth family of
simple closed magnetic orbits, with labels $(s,r)$, $r$ the supplied
torus label, $s$ a circle label for lines on a fixed torus. This
follows by taking the smooth circle primitives just described on
the tori and using the local trivialization of the resulting pair
of submersions. It can also be done by flowing the compact fibers
a short time along smooth lifts of the label coordinate vectors.
The period $P$ in flow time and the action $\mathcal A=\oint B^\flat$
are smooth in these labels. The plane of each curve is smooth in
the labels, since three noncollinear marked points determine it.

On this family $d\mathcal A=-P\,dp$ by first variation of a line
integral, since $i_B dB^\flat=dp$. On the resonant torus the speed
$u(s)$ is constant on each line, with $u$ nonconstant in $s$.
If $p'(r)\ne0$ there, the action identity makes both $\mathcal A$
and $P$ constant on that torus, contrary to $\mathcal A=P u^2$.
Thus $\nabla p=0$ there. In particular $J=\operatorname{curl}B$
is parallel to $B$ there and $J\cdot B/|B|^2$ is constant along
each line. Indeed in the volume
$$
        J=\frac{J\cdot B}{|B|^2}B+\frac{B\times\nabla p}{|B|^2},
$$
and the divergence of the second term vanishes at $\nabla p=0$.

## 2. The support function of a regular family

Fix the selected $r$ for now. Let $T,\nu,n$ be the unit tangent,
an in-plane normal and the unit plane normal of each orbit.
The position is denoted by $x$. Use flow time $t$ but allow any
time phase for taking label derivatives, as it only alters their
tangent component. Write
$$
       v_i=\nu\cdot x_i,\qquad w_i=n\cdot x_i\qquad(i=s,r).
$$
Transport a plane frame and origin along $s$ as in turning §2
so their derivatives are perpendicular to the plane. Let $q$ be
the two in-plane coordinates. Each normal displacement is affine
in $q$ on the given line,
$$
           w_s=a+b\cdot q,\qquad w_r=c+d\cdot q .                 \tag{1}
$$
This follows by differentiating the plane equation with respect
to the indicated label at the orbit. It uses planarity of the
neighboring orbits, not the existence of parallel or disjoint
planes. The derivative of the plane normal in the $s$ direction
is represented by $-b$.

Force balance $(B\cdot\nabla)B=\nabla(p+|B|^2/2)$ gives
$$
                         u^2\kappa v_s=u u'                          \tag{2}
$$
for signed curvature in the direction $\nu$, with $u'=du/ds$.
Take an open interval of $u'\ne0$ approaching an endpoint with
$u'=0$ on the label circle. Such an interval exists since $u$ is
nonconstant. At its endpoint $v_s=0$ by (2) and density of nonzero
curvature on a nonstraight analytic curve. Hence $w_s$ is nowhere
zero on that entire line by immersion. Shrink to an open part of
the interval next to the endpoint so that $w_s$ stays nonzero.
On it every curve has nonzero curvature everywhere by (2), so is
strictly convex, being a simple closed plane curve. Use the outward
normal $\nu=(\cos\theta,\sin\theta)$, $T=(-\sin\theta,\cos\theta)$
by choice of frame orientation, and the support function $L(s,\theta)$.
Then
$$
 q=L\nu+L_\theta T,\quad \rho=L+L_{\theta\theta}>0,\quad
 \kappa=-1/\rho,\quad \partial_t=(u/\rho)\partial_\theta .
$$
Since the frame moves normally to the plane, $v_s=L_s$. Thus (2)
gives
$$
      L_s=\alpha\rho,\qquad \alpha=-u'/u\ne0 .                     \tag{3}
$$
The $j$-th Fourier coefficient of $L$ is a constant times
$u(s)^{j^2-1}$. Therefore for each interior $s$ it is bounded by
$C\exp(-c_1 j^2)$ with $c_1>0$, by comparison to a nearby member
with larger $u$. In particular its Laurent series in $z=e^{i\theta}$
converges throughout $0<|z|<\infty$. This exceptionally strong
regularity will be used only on this interval.

## 3. A second equation on each plane curve

Here $s$ is fixed on that interval and primes on functions of
$\theta$ mean $\partial_\theta$. Put
$$
 A=n\cdot D_\nu B,\qquad C=\nu\cdot D_n B,\qquad
 D=\nu\cdot D_\nu B .
$$
We have $n\cdot D_n B=-D$ by divergence freeness and constancy of
$u$ along the orbit. Also $\lambda=(A-C)/u$ is constant on the
orbit by §1, since up to orientation it is $J\cdot B/|B|^2$.
Differentiating a family of trajectories at fixed flow time gives
$$
    \partial_t v_i=D v_i+C w_i,\qquad
    \partial_t w_i=A v_i-D w_i .                                  \tag{4}
$$
The term from $\partial_t\nu$ cancels the curvature term from the
tangential variation and $\partial_t n=0$. Reparametrization cannot
change (4), which only concerns the normal components.
In particular $J_0=v_s w_r-v_r w_s$ is a nonzero constant along
the orbit, by immersion and zero trace in (4). Hence
$$
 H=A/u=\frac{(b\cdot T)(c+d\cdot q)-(d\cdot T)(a+b\cdot q)}{J_0}
                  =H_1(\theta)+\gamma L ,
$$
where $H_1$ is a real pure first harmonic and $\gamma$ a real
constant, by (1) and $\det(q,T)=L$. Set $w=w_s=a+b\cdot q$.
Using $v_s=\alpha\rho$ in
$\partial_t(v_s w_s)=A(v_s^2+w_s^2)-u\lambda w_s^2$ gives
$$
 \alpha(\rho' w+\rho^2 b\cdot T)
       =\rho\left[H\alpha^2\rho^2+(H-\lambda)w^2\right].           \tag{5}
$$

## 4. Why (5) forces a circle

We give the growth argument explicitly. Suppose $L$ has a nonzero
mode of order $\ge2$ in absolute value. Reality gives a positive
such order. Let $M(R)=\max_{|z|=R}|L(z)|$ and $D_z=z\partial_z$.
For arbitrarily large $R$ we can take a differentiability point of
the convex function $\log M(e^x)$ at $x=\log R$, and a maximizing
$z$ there. Put $k=(d/dx)\log M(e^x)$ there. Then
$$
 D_z L=k L,\qquad \Re(D_z^2 L/L)\ge k^2,\qquad
      |D_z^j L|\le C_j(\log R)^j M(R)\quad(1\le j\le3).            \tag{6}
$$
The first two statements follow by the angular maximum and the
first radial derivative there (the radial function for that point
touches the maximum from below). Indeed the second angular derivative
of $\log|L|$ is nonpositive. For the bounds, the Gaussian series gives
$\log M(e^x)=O(x^2)$ for large $x$, and the coefficient of positive
order at least two gives $M(R)\ge c R^2$. Convexity follows from the
maximum principle on annuli applied to $\log|L|$ minus the affine
interpolant in $\log|z|$. Thus the slopes are $O(x)$ by comparison
with $2x$, and eventually $k\ge3/2$. Cauchy estimates on
$\xi\mapsto L(z e^\xi)$ for $|\xi|\le1/\log R$ give (6).
In particular $|\rho|\ge(k^2-1)M(R)$ and
$|\rho|+|\rho'|\lesssim (\log R)^3 M(R)$.

If $b\ne0$, write $b\cdot\nu=d_1 z+\bar d_1/z$ with $d_1\ne0$.
Then
$$
 w=a+d_1 z(L-D_z L)+\bar d_1 z^{-1}(L+D_z L).
$$
At the chosen points $|w|\gtrsim R M(R)$ and
$|w|\lesssim R(\log R)M(R)$, so $\rho/w\to0$.
Equation (5) holds as a Laurent identity. Divide it by $\rho w^2$.
The left side tends to zero by (6) and $b\cdot T=O(R)$, while
the right side is $H(1+o(1))-\lambda$. If $\gamma\ne0$ then
$|H|\to\infty$ since $M(R)\gtrsim R^2$. The same happens for
a nonzero $H_1$ with $\gamma=0$. Thus $H=\lambda=0$. Now (5)
says $(\rho w)'=0$. As $w\ne0$ on the real loop, its curvature
is a nonzero constant times the affine $w$. The integral of the
curvature vector over arclength is zero, whereas
$\int w\nu\,d\ell$ is the enclosed area times $b$ by the
divergence theorem. This is impossible for $b\ne0$.

If $b=0$, then $w=a\ne0$ and $H$ is a pure first harmonic.
If this harmonic is nonzero, division of (5) by $H\rho^3$
and (6) give $0=\alpha^2$ in the limit. Otherwise (5) gives
$\rho'/\rho$ constant, so $\rho$ is constant by periodicity.
Neither is compatible with the assumed higher mode. This proves
that $L$ has only constant and first harmonics, hence the loop
is circular.

For a circle $\rho$ is a positive constant, $w$ a constant plus
a first harmonic, and $H$ also a constant plus a first harmonic.
If $b\ne0$, the third harmonic of (5) forces the first harmonic
of $H$ to vanish. The second then forces $H=\lambda$, and the
first is impossible since $b\cdot T$ is nonconstant.
Therefore $b=0$ for all these circles. In particular their plane
normals are fixed along $s$, the planes are parallel, and (3)
keeps their in-plane centre fixed in the transported coordinates,
since the first Fourier coefficients do not change.
Their radii times speed are constant, and $w_s=a\ne0$ makes the
height vary regularly. They form an open annular patch of a
surface of revolution, with $B=c\nabla\phi$ on the patch.
The cylindrical radius varies on that patch by $u'\ne0$.

## 5. Propagation off a circular patch

Here is an elementary analytic Cauchy argument for the symmetry
step, independent of the support-function calculation. On any
smooth surface patch of revolution with $B$ purely azimuthal,
azimuth-independent there, and $p$ constant there, the analytic
MHD equations imply rotational invariance throughout the connected
domain. Work with meridional normal distance $x$, meridional arclength
$s$ on the patch and azimuth $\phi$. The scale factors are
$1,h(s,x),R(s,x)>0$. Write $A,C,D$ for the components of $B$ in
the corresponding orthonormal frame, so on $x=0$ one has
$A=C=0$, $D=D_0(s)\ne0$. Write $Q$ for subtraction of the azimuthal
mean of scalar components. We prove by induction
$$
               Q(A,C,D,p)=O(x^k)\quad(k\ge1)
$$
on the patch, starting with the given traces. Orders are ordinary
Taylor orders with smooth tangential coefficients. Divergence gives
$A=O(x^2)$ and $QA=O(x^{k+1})$ since
$\partial_x(h R A)=-\partial_s(R C)-\partial_\phi(h D)$.
The oscillatory part of the normal acceleration is $O(x^k)$:
the only normal derivative is multiplied by $A$, and all frame
coefficients are independent of azimuth in this frame. Thus
$Q(p+|B|^2/2)=O(x^{k+1})$ from the normal equation.
In $Q(B\cdot\nabla p)=0$ the only term at order $k$ is
$(D_0/R)\partial_\phi Qp$, since $C=O(x)$ and $p$ is constant
on the patch. This proves $Qp=O(x^{k+1})$, then
$QD=O(x^{k+1})$ from total pressure. Finally the meridional
tangential acceleration at oscillatory order $k$ is just
$(D_0/R)\partial_\phi Q C$: normal derivatives carry $A$,
the meridional transport has $C=O(x)$ and $C_s=O(x)$, and the
centripetal term uses $D^2$. It must vanish by the improved total
pressure bound. This proves the induction. All jets of the Lie
derivative of $B$ by the physical rotation vanish at a point, so
analyticity gives the symmetry everywhere.

In the present line family we can conclude more. The azimuthal
field on the patch has a one-turn identity return map also for
nearby lines. Indeed the smooth family of simple closed orbits
from §1 includes the circular orbit, so nearby curves stay close,
with the same single azimuthal turn and nonzero angular velocity.
By symmetry the meridional velocity is independent of $\phi$.
If $C=x^k C_k(s)+O(x^{k+1})$ with $k\ge1$, divergence and
$A|_{x=0}=0$ give $A=O(x^{k+1})$. Follow one turn in azimuth.
The change in $s$ is
$\pm 2\pi x^k R(s,0) C_k(s)/(h(s,0)D_0(s))+O(x^{k+1})$
because the changes of $x,s$ are respectively $O(x^{k+1}),O(x^k)$
on that turn. Therefore $C_k=0$. Induction and analyticity give
$A=C=0$ in an open set (apply analyticity to the fixed cylindrical
meridional components). Now force balance in vector
form gives $\nabla(p+D^2/2)=-D^2 e_R/R$, so $D^2$ is locally a
function of $R$ only. Since $R$ varies on the patch, $D=c/R$
on an open set. Continue analytically as in [planes §5](planes.md).
This proves the stated theorem.
