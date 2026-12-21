# Periodic force-free fields are analytic, and cannot leave a rotation across a closed-line band

**CLAIM, complete argument for review.** Here force-free includes a variable multiplier, allowed to vary across the lines of a single torus. All fields are smooth, solenoidal and nowhere zero. Two results are useful separately.

**Theorem A (interior).** Suppose $\operatorname{curl}B=\lambda B$ in a Euclidean open set, and locally about each trajectory under consideration there is a smooth transversal disk on which the flow returns to the initial point in a smooth positive time, with the whole intervening trajectory in the open set. Then $B$ and $\lambda$ are real analytic in Cartesian coordinates there. The return may be a multiple of the least period. In particular this holds on every open regular band of nested magnetic tori with constant pressure and all lines closed. No symmetry, angular regularity assumption, sign of $\lambda$, or proximity to a reference solution is required.

**Corollary (filled periodic case).** A smooth nonvanishing force-free field with all lines closed in a solid torus smoothly filled by nested regular invariant tori off one closed magnetic axis is analytic also through that axis. Here the inner solids are to shrink to the axis, with no regularity of the flux label on it needed. The return hypothesis in A follows from the filling.

**Theorem B (one-sided continuation).** In the setting of [this brief](BRIEF.md), suppose pressure is constant and every line closes on a short exterior collar of the joining torus. Then $B$ retains the rotation there, and throughout any connected such exterior. The same holds for any rotational joining torus with rotational trace of $B$ in the interior of a smooth MHS equilibrium, without requiring the inner field to be rotational. In the latter statement assume a regular nested foliation with leaf pressure near the torus. The given exterior tori need not retain the rotation. For example [the Kepler construction](kepler.md) uses exactly this freedom.

This answers the constant-pressure closed-line case of the lane negatively, including mixed joining fields where the azimuthal argument of [X167, ends §2](../X167/ends.md#2-a-plateau-of-azimuthal-homology) does not apply. Theorem A gives another route to interior analyticity for the force-free case of [M187](../M187/analytic.md), without a smallness restriction once there is a smooth periodic flow chart. At an exceptional closed orbit the smooth return assumption in A matters. No conclusion for a general isolated rational torus surrounded by nonclosed lines is implied.

## 1. Coordinates

Take coordinates $(y^1,y^2,t)$ with $t$ of period $2\pi$ on the flow, writing
$$
      X(y,0)=\Sigma(y),\qquad B(X)=b(y)X_t,\qquad
      \lambda(X)=\lambda(y).
$$
Here $b=2\pi/$return time is positive, $\Sigma$ is a transversal and the multiplier is time-independent by divergence. These coordinates give an immersion along the entire circuit by the flow derivative and transversality. Overlap is harmless. One may change to an affine section near any chosen initial point, by sliding the old section along the flow. Transversality gives a smooth change of labels, and the same period works along the flow. Write $E_i=X_i$ for the three coordinate vectors, $\xi^i$ for their Euclidean dual vectors, and $H=\det(E_1,E_2,E_t)\ne0$. All estimates are on compact immersed products, in the coordinates just given. Physical derivatives and Euclidean operators can be used on each sheet.

For A use a small label disk. For B use $y=(r,\alpha)\in[0,d]\times S^1$ with $r=0$ on the joining torus. In the nonazimuthal case choose an equivariant section
$\Sigma(r,\alpha)=\mathcal R_\alpha \Sigma(r,0)$ by taking a transverse arc in a meridian half-plane, with initial point on the joining torus and $r>0$ on the exterior. This works if the trace has a meridional component nowhere zero. In the purely azimuthal case use a fixed physical azimuth section, as at the end of §5 below.

For completeness, on any regular band with all lines closed, the needed smooth return exists locally uniformly up to a regular end torus. On a leaf use the closed forms $B^\flat$ restricted to the leaf and $\iota_B\iota_N\Omega$ with $N=\nabla s/|\nabla s|^2$ and volume $\Omega$. They are a coframe by nonvanishing, tangency of curl and divergence, as in [X167, continuation §1](../X167/continuation.md#1-statements-and-geometry). Their integrals normalized by the period matrix give smooth straight angles. The projective slope is a continuous rational, hence fixed right through the end torus. Integrate the reciprocal positive speed in a primitive period to obtain a smooth positive return time. In the rotational trace case, the meridional component either vanishes identically or has no zero. Indeed a zero gives a purely azimuthal circular line there, so all lines on that torus have azimuthal homology. Any nonzero meridional flow in the rotational phase portrait would then be nonclosed or have nonzero meridional winding.

## 2. A first-order estimate with the unknown multiplier retained

Linearize the map
$$
 (X,b,\lambda)\longmapsto
     \mathcal F=(\operatorname{div}_X B,\ \operatorname{curl}_X B-\lambda B),
                   \qquad B=b X_t .                                \tag{1}
$$
Subscripts mean Cartesian differentiation through the coordinate map. Use variations $(Y,\sigma,\Lambda)$ with $Y(y,0)=0$ and $\sigma,\Lambda$ independent of time. They are compactly supported in the interior of the label domain. Introduce the Eulerian variation
$$
        V=bY_t+\sigma X_t-\nabla_Y B,\qquad
        Y=E_i z^i,\quad V=E_i v^i .
$$
Thus $v^a=b z_t^a$ for $a=1,2$ and $v^t=b z_t^t+\sigma-z^a b_a$. In particular
$$
    \int v^1\,dt=\int v^2\,dt=0,\qquad
    \|Y\|_{H^j}+\|Y_t\|_{H^j}+\|\sigma\|_{H^j}\le C_j\|v\|_{H^j}.       \tag{2}
$$
Indeed integrate first the two transverse equations from $t=0$, then take the time mean in the last equation to obtain $\sigma$ and integrate it as well. Periodic integration with value zero at a point on these zero-mean inputs is bounded already for $L^2$, and the same holds after label derivatives. Sobolev spaces here use all coordinate derivatives, with the evident identification of functions constant in $t$. The linearization is
$$
    D\mathcal F=(\operatorname{div} V,\ \operatorname{curl} V
                             -\lambda V-(\Lambda-Y\lambda)B).          \tag{3}
$$
One way to check it is to vary at fixed physical point, where $V$ and $\Lambda-Y\lambda$ are the variations, and then use that the original residual vanishes identically.

We claim on a sufficiently small disk or short rotational collar, for any fixed integer $q\ge 3$,
$$
  \|Y\|_{H^q}+\|Y_t\|_{H^q}+\|\sigma\|_{H^q}+\|\Lambda\|_{H^{q-1}}
                                     \le C_q\|D\mathcal F\|_{H^{q-1}} . \tag{4}
$$
On the collar we use that $E_i,\xi^i,B$ at $r=0$ are independent of $\alpha$ in the rotating frame. For the version of B with just a rotational trace, first use the jet argument of §5 to ensure this for $E_r$ as well. Alternatively localize the principal estimate in short arcs of $\alpha$, as explained below.

Here is the key estimate on an arbitrary pair $(v,\Lambda)$ obeying just the mean condition of (2). Let
$$
            \mathcal D(v,\Lambda)=(\operatorname{div} V,\
                                             \operatorname{curl} V-\Lambda B).
$$
Freeze $E_i,\xi^i,B$ at the central label, retaining all $t$ dependence. On the rotational collar freeze at $r=0$ using the rotating frame. Use only the principal terms
$$
      \mathcal D_0(v,\Lambda)
         =\sum_i(\xi^i\cdot E\,\partial_i v,\ \xi^i\times E\,\partial_i v)
                    -(0,\Lambda B)                                  \tag{5}
$$
at these frozen coefficients. Extend by zero in the nonperiodic label directions. Take the Fourier transform in both labels, using Fourier series on a circle. For each label covector $k\ne0$, let $u=k/|k|$, $w=(-u_2,u_1)$. For $k=0$ use any such oriented orthonormal pair. Define
$$
     \xi=u_a\xi^a,\quad \eta=w_a\xi^a,\qquad
     h=\frac{\xi\cdot\eta}{|\xi|^2},\qquad W=\frac{\xi\times\eta}{|\xi|^2}.
$$
The row $(h,W)$ sends the label-derivative terms of (5) to
$i|k|\,w_a\widehat v^a$, since $h\xi+W\times\xi=\eta$. Its time integral is zero. In the time-derivative term integrate by parts, costing at most $C\|\widehat v(k,\cdot)\|_{L^2_t}$. The coefficients and their time derivatives are bounded uniformly in the chosen pair. Finally
$$
            W\cdot B=\frac{b |E_t|^2}{H|\xi|^2}
$$
has fixed sign and is bounded away from zero. The multiplier $\widehat\Lambda$ is independent of time. Thus the same integrated test bounds it by
$C(\|\widehat{\mathcal D_0}\|_{L^2_t}+\|\widehat v\|_{L^2_t})$ at each $k$.

By Plancherel, with $\epsilon$ the label radius or collar width,
$$
 \|\Lambda\|_2\le C(\|\mathcal D\|_2+\|v\|_2)
                 +C\epsilon(\|\partial v\|_2+\|\Lambda\|_2).         \tag{6}
$$
Derivatives of frames are order zero. The usual integration by parts
$\|\nabla V\|^2=\|\operatorname{div} V\|^2+\|\operatorname{curl} V\|^2$
in Euclidean volume holds on the flat immersed product for compact support, by the divergence theorem there. It gives
$\|\partial v\|_2\le C(\|\mathcal D\|_2+\|\Lambda\|_2+\|v\|_2)$.
Use this in (6) and shrink, obtaining
$$
        \|\partial v\|_2+\|\Lambda\|_2
                    \le C(\|\mathcal D\|_2+\|v\|_2).                 \tag{7}
$$
No loss in the disk size occurs here. If the boundary frame varies, first work on finitely many short arcs with (6) and a partition in $\alpha$ only. The mean condition is preserved, and all partition derivatives contribute only a fixed multiple of $\|v\|_2$. Choose the arcs for absorption first, then the radial width.

Apply (7) to all derivatives through order $q-1$. Each $t$ derivative of $\Lambda$ is zero, and the mean condition persists for derivatives of $v$. Commutators contain at most $q-1$ derivatives of $v$ and $q-2$ of $\Lambda$. Iterating the estimate, using (3) and (2) for the lower terms, gives
$$
       \|v\|_{H^q}+\|\Lambda\|_{H^{q-1}}
                  \le C_q(\|D\mathcal F\|_{H^{q-1}}+\|v\|_2).
$$
The last term absorbs by Poincaré in a short direction of the label domain. This proves (4).

## 3. Analytic changes of variables

Take $q=4$, or any larger fixed integer. For the variation space use the Hilbert completion of the smooth compactly supported triples above in the left norm of (4), with $Y(y,0)=0$. The linearization has a bounded left inverse from the full output Hilbert space, by orthogonal projection onto its closed image. Map (1) is analytic near the given solution on this affine space. Indeed $H^{q-1}$ in three variables is a multiplication algebra, $DX$ and $D(bX_t)$ have this regularity, and the inverse Jacobian is analytic by the geometric series. The same argument applies to the explicit modifications of (1) below. Analyticity here is as a map between function spaces, with no hypothesis of spatial analyticity on the center of the ball.

Suppose a smooth family of actual solutions to modified equations $\mathcal F_w=0$ is obtained by a coordinate change, with $\mathcal F_0=\mathcal F$, analytic dependence of the **equations** on the finite parameter $w$, and the difference from the original solution in the variation space, tending to zero. Apply the fixed left inverse to $\mathcal F_w$. The derivative in the unknowns is now the identity at the center. The analytic implicit function theorem gives a unique nearby branch for these projected equations. Hence the actual transformed solutions depend analytically on $w$. Only a left inverse is used.

For A take the affine section in §1. Around an interior point with time away from $t=0$, use
$$
     \widetilde y=y+\chi(y)u,\qquad
     \widetilde t=t+\chi(y)\chi_0(t)w ,
$$
where $u\in\mathbb R^2,\ w\in\mathbb R$, the smooth cutoffs are one near the point, $\chi$ is supported inside the label disk and $\chi_0$ vanishes near the time section. The transformed unknowns are
$$
 X_*(y,t)=X(\widetilde y,\widetilde t)-\Sigma(\widetilde y)+\Sigma(y),
                \qquad b_*=b(\widetilde y),\quad \lambda_*=\lambda(\widetilde y).
$$
The correction enforces the required value of the map at $t=0$. In the modified equations use the immersion $X_*+\Sigma(\widetilde y)-\Sigma(y)$ and the field $b_* \partial_t X_*/(\partial_t\widetilde t)$, with multiplier $\lambda_*$. These expressions involve only the parameters, the unknowns and prescribed smooth functions. They are analytic in those parameters and unknowns by the preceding algebra argument. They give exactly the old field through a reparametrization for the displayed transformed solution. Its difference is supported inside the disk and smooth in all variables. This proves analytic dependence on translations near the point. Point evaluation gives joint real analyticity in $(y,t)$ of $X,b,\lambda$ there. Every point can be viewed away from the section by starting on the same orbit at a different point. The analytic inverse on each sheet proves A.

To prove the corollary take a smooth tubular longitude about the axis, increasing along $B$ at a rate bounded away from zero in a small tube. All sufficiently small inner solids lie in that tube. On the regular tori the period direction in a smooth marking is a fixed primitive rational by §1. The integral of the longitude form around that primitive class in units of $2\pi$ is an integer $n>0$ independent of the torus, by continuity. The return after precisely $n$ longitude turns is therefore the identity on the punctured section near the axis. The positive longitudinal velocity gives a smooth time for those $n$ turns by the ordinary flow theorem and transversality, including at the center where the trajectory traverses the axis $n$ times. Thus A applies also to the axis.

## 4. The defect has a regular normal equation

Let $R$ be the physical infinitesimal rotation. On the unknown side use the periodic chart with labels $(r,\alpha)$, where only the first label has to vanish on the joining torus. This step works also with a meridian section and $t$ following azimuthal lines. Put
$$
     V=[R,B]=E_i v^i,\qquad l=R\lambda .
$$
Isometry invariance, the transport of $\lambda$ and the chart expression for $B$ give
$$
   \operatorname{div} V=0,\qquad \operatorname{curl} V=\lambda V+l B,
       \qquad b\,\partial_t l=-v^a\lambda_a,\qquad
       v^a=-b\,\partial_t R^a \quad(a=r,\alpha).                    \tag{8}
$$
In particular $\int v^a\,dt=0$ on every line, with no derivative loss. The oscillatory part $l-\bar l$ is obtained by the zero-mean time primitive of $-v^a\lambda_a/b$.

In the full, variable-coefficient div-curl equations take the row $(h,W)$ of §2 with $\xi=\nabla r,\eta=\nabla\alpha$. The term containing radial derivatives of $v$ is exactly $\partial_r v^\alpha$. Its mean is zero, as is the mean of $v^\alpha$ itself. The mean of $W\cdot B$ is bounded away from zero. Thus $\bar l$ is obtained from the time integral of a linear combination of $v,v_t,v_\alpha,l-\bar l$ with smooth coefficients. Finally the coefficient of $\partial_r v$ in div-curl has a smooth left inverse, since
$$
             |\xi\cdot P|^2+|\xi\times P|^2=|\xi|^2 |P|^2 .
$$
Consequently
$$
   l=\mathcal P_r v,\qquad \partial_r v=\mathcal A_r v,             \tag{9}
$$
where the operators use smooth multipliers, time means and primitives, and at most one angular derivative. They do not use radial derivatives of $v$ or any division by derivatives of a profile. Their coefficients are algebraic in $E_i,\xi^i,B,b,\lambda$ and their first derivatives as needed for the frames, apart from taking time means and a scalar reciprocal. In particular (9) holds up to $r=0$.

## 5. Rotational jets and angular analyticity up to the join

If the field has rotational trace on the joining torus, $R$ is tangent to it, so $V=0$ there. Equation (9) first gives $l=0$ there, then by successive differentiation all jets of $V,l$ vanish there. This uses only smoothness, including for the coefficients of (9). It is automatic also by rotational matching under the original hypotheses of the brief.

For the nonazimuthal case use the equivariant section in §1. The rotations of $B$ have the same jets there as $B$, and likewise for $\lambda$. Hence the return time and $X$ have the rotational jets as well. In detail the difference of the rotated and original trajectories with their initial points identified has zero label jets by differentiating the flow ODE. Locally solve for the return near the prescribed positive time by projecting onto one transverse scalar equation with nonzero time derivative. This carries equality of all jets to the period. Thus rotation by $-\theta$ after translating $\alpha$ by $\theta$ preserves every jet at $r=0$ of $X$, and translation preserves those of $b,\lambda$.

Now use $q=4$ and the collar version of (4). Take a smooth cutoff $\chi(r)$ equal to one near zero and supported away from $d$. For $\theta=w\chi(r)$ and $w$ a small parameter let
$$
    X_*(r,\alpha,t)=\mathcal R_{-\theta}X(r,\alpha+\theta,t),\quad
    (b_*,\lambda_*)(r,\alpha)=(b,\lambda)(r,\alpha+\theta).
$$
The section at $t=0$ is unchanged. The differences vanish to all orders at $r=0$ and vanish near $r=d$. They belong to the variation space by cutting off near $0$ and passing to the limit in its finite derivative norms. In the modified equations take $B_*=b_*\partial_t X_*$. In computing the physical derivatives through $X_*$, replace the radial derivative on both $X_*,B_*$ by
$$
                 \partial_r+\theta'(\mathscr R-\partial_\alpha),
$$
where $\mathscr R$ is the constant infinitesimal rotation matrix about an axis through the chosen origin. The chain rule gives the old equations rotated and evaluated at the shifted label. The modified equations are analytic in $w$ and the unknowns. Section 3 now gives uniform analyticity in $\alpha$ up to $r=0$ of $X,b,\lambda$ with the derivatives controlled by Sobolev embedding. Precisely, the relevant shifts are literal translations times an analytic matrix on a subcollar. Evaluation and differentiation in $H^4$ in dimension three give uniform factorial bounds for those translations in $C^2$ there.

In the purely azimuthal case the same jet conclusion in the first paragraph is available using a meridian section, for example $r=s$ and $\alpha$ a smooth coordinate on its intersection with each torus. Apply [X167, ends Theorem 3](../X167/ends.md#2-a-plateau-of-azimuthal-homology). To spell out the trace-only variant, rotational trace gives $B=C\nabla\phi$ on the joining torus by closedness of the restricted form. The only other use of inner rotation in that proof is that the meridional derivative matrix of $(B^\rho,B^z)/B^\phi$ on the joining meridian is independent of $\phi$, and that the rotation defect is flat for the cutoff estimate. Both follow from the first paragraph here. The identity one-turn return forces this matrix to vanish by its zero tangent column and real eigenvalues. The line Poincaré and div-curl estimates of that proof then apply verbatim, using the zero extension of the flat defect to the inner side. This proves B for the azimuthal case.

## 6. Uniqueness up to the join

The [interior magnetic-time analyticity theorem](../../knowledge/graph/6102a54e.md) is available on the compact joining torus and a small closed collar, since there is smooth MHS on both sides. By its [local estimates](../../rounds/R22/strategy/strategy.tex) the time strip is uniform there for trajectories and their first spatial variations, by a finite covering. Thus $X$ and its first label derivatives are uniformly analytic in $t$, including at zero radius. Indeed $X$ is the magnetic flow at time $t/b$ from the section, so differentiating in a label uses just those variations and the time derivative. The variable period is bounded away from zero. The same holds for any fixed number of further time derivatives on a smaller strip.

Only first spatial derivatives of $B$ and of the coordinate frame occur in (8)–(9). For clarity about the latter, $E_i$ differentiations may use **second label derivatives** of $X$. Uniform analyticity in $t$ for these follows already by interpolation on a smaller strip. For example take Fourier coefficients in $t$. They decay uniformly like $Ce^{-\rho |l|}$ for first derivatives and have uniformly bounded higher real label derivatives of any fixed finite order by smoothness. The elementary estimate for one first derivative by a difference quotient with step $e^{-\rho|l|/2}$ and bounded second derivative gives exponential decay with half the exponent. One-sided quotients suffice at the endpoints. This also covers any other fixed finite jet needed here. All these coefficients have uniform $\alpha$ strips by §5 (take larger fixed $q$ there if needed). The two separate bounds imply joint angular analyticity on smaller strips. Indeed the double Fourier coefficients have both bounds, so have their geometric mean. Matrix inverses and scalar reciprocals in the calculation are regular on a smaller strip by compactness.

In particular $v$, and the coefficients of (9), are bounded in a fixed joint angular strip, uniformly on the small collar. In the absolute Fourier norm on a strip of width $\rho$ the operators in (9) map to the norm on width $\rho-h$ with cost at most $C/h$ for $0<h<\rho$, from the single angular derivative and the bounded means and primitives. Iterate the identity $v(r)=\int_0^r\mathcal A_u v(u)\,du$ from the zero trace, sharing a fixed strip loss $d_0$ among $n$ integrations. The norm on the smaller strip is bounded by
$$
                  C_0(C n/d_0)^n r^n/n! .
$$
It is zero for all sufficiently small $r$. This proves continuation throughout a positive subcollar in all cases. The chart images contain a full neighbourhood on that side by compactness of the joining torus and transversality. Theorem A then continues the vanishing of $[R,B]$ throughout the connected exterior by the identity theorem, because each interior closed-line torus has such a return chart. This proves B.

**Scope and relevance.** The means in (2) and (8) are essential. In (2) they follow from a variation of an entire periodic flow chart, allowing its speed $b$ to change. In (8) they follow directly from the infinitesimal rotation. The force-free assumption is what leaves a single multiplier independent of time in (1). In an active pressure band there is another variation involving the gradient of a quantity constant on the lines. It can defeat (4) and (9), as the [pressure example](quartic.md) illustrates. Neither result here assumes the displayed magnetic foliation itself is analytic.

