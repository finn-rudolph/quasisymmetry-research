# Arbitrary planar closed orbits at a mixed join

**Theorem. CLAIM for review.** In the smooth setting of [the brief](BRIEF.md), suppose every exterior trajectory on some collar is a planar closed curve. If both components, meridional and toroidal, are present on the rotational joining torus, the field retains the same rotation on a positive subcollar. The planes can depend arbitrarily on the line and the flux label. The speed and orbit shapes are unrestricted, as is the pressure profile. This extends the mixed case of the [ellipse result](ellipse.md). The argument below concerns the field, since an assigned flux label in a force-free band need not be determined by it.

For an azimuthal joining field [X167, ends §2](../X167/ends.md#2-a-plateau-of-azimuthal-homology) already gives continuation for all closed-line exteriors. The purely poloidal case with arbitrary pressure is outside this proof. A vertical orbit plane at that join has different geometry. For constant pressure the [periodic force-free theorem](periodic_beltrami.md) applies without planarity or winding restrictions.

## 1. Periodic chart and equations

Use [the section and chart of the periodic proof](periodic_beltrami.md#1-coordinates) with $y^1=r,\ y^2=\alpha$ and $0\le r\le d$. Thus $X(y,0)=\Sigma(y)$ is fixed and equivariant under rotation of $\alpha$, $t$ has period $2\pi$, $E_i=X_i$, $T=X_t$, $B=b(y)T$ in physical coordinates on the chart. The speed factor is constant in time by definition. Every transverse jet at $r=0$ is equivariant, since the trajectories for a prescribed time have this property on the rotational side and the first return near the given period is obtained by a transverse scalar equation. The pressure $p$ is a function of $y$ alone. The flux coordinate of the brief is a function of $y$ with positive $r$ derivative at $r=0$ and zero $\alpha$ derivative there. We use $g_{ij}=E_i\cdot E_j$ for the full three-dimensional metric, $g=g_{tt}$ for brevity when unambiguous.

The joining curves are themselves planar, by taking a smooth limit. Each is noncollinear since it is closed, smooth and regular. Use three fixed times giving noncollinear samples at the join and hence on the collar. In the definition of the nonlinear map below take $N(X)$ to be the normalized cross product of the two differences at these times. For definiteness include $0$ as the first time, changing the others as needed. Put
$$
   \mathcal Q(X)=N(X)\cdot(X-X(y,0)),\quad
   \mathfrak b=b T\cdot dX,\qquad \Omega=d\mathfrak b .
$$
The equations are
$$
 \operatorname{div}_X B=0,\qquad \Omega_{ta}=p_a/b\ (a=1,2),\qquad
                   \Omega_{12}=C(y),\qquad \mathcal Q(X)=0 .         \tag{1}
$$
Force balance gives the middle pair $\Omega_{ta}=p_a/b$. Then $d\Omega=0$ makes $\partial_t\Omega_{12}$ independent of $t$, and periodicity makes it zero, justifying the unknown $C$. These equations do not divide by an active pressure gradient.

Take variations $(Y,\sigma,\pi,\Lambda)$ of $(X,b,p,C)$ with $Y(y,0)=0$. Write $Y=E_i z^i,\ V=E_i v^i=bY_t+\sigma T-\nabla_Y B$. As in [(2) of the periodic proof](periodic_beltrami.md#2-a-first-order-estimate-with-the-unknown-multiplier-retained),
$$
 v^a=b z_t^a,\qquad v^t=b z_t^t+\sigma-z^a b_a,\qquad \bar v^a=0.     \tag{2}
$$
The bar is time average. These equations recover $z,\sigma$ from $v$ by time integration, with $z(0)=0$ and $\sigma=\overline{v^t+z^a b_a}$. The operation $v\mapsto z$ at fixed label is bounded from $L^2_t$ into $H^1_t$, thus compact into continuous functions. It depends smoothly on the label as a bounded operator. Define
$$
    \rho_i=g_{ij}v^j+z^j\Omega_{ji},\qquad
    P_X v=d\mathcal Q_X[Y].
$$
The linearization of (1) is
$$
  \operatorname{div} V,\qquad
    (d\rho)_{ta}-\pi_a/b+p_a\sigma/b^2,\qquad
    (d\rho)_{12}-\Lambda,\qquad P_X v .                             \tag{3}
$$
Indeed the pulled-back variation of $\mathfrak b$ is $V^\flat+\iota_Y\Omega$ up to an exact form, by differentiating the pullback. The last equation $P_Xv=0$ says precisely that $N\cdot Y$ is affine in the planar position $X$. The three samples determine the affine function uniquely. Conversely the variation of the fitted plane gives such an affine function, so agreement everywhere is the equation. In particular $P_X$ uses only $z$ and three of its evaluations, and is compact from $L^2_t$ into $L^2_t$.

## 2. Geometry on the joining orbit

Choose the physical axis vertical, with infinitesimal generator $R$. On the joining torus $E_\alpha=R$. Write the horizontal projection as a vector $f(t)$ in the plane and let $m=\det(f,f_t)=T\cdot R$. It is a nonzero constant on this line since rotational force has no azimuthal component. The orbit cannot be in a vertical plane, as its horizontal projection has strictly monotone argument and surrounds the origin. It cannot be horizontal, as the meridian is traversed. Thus the inclined orbit plane intersects the rotation axis at one point $o$. Since $f_{tt}$ is parallel to $f$, the plane equation gives
$$
        T_t=A(t)(X-o),\qquad R_0=|X-o|>0 .                          \tag{4}
$$
Rotation gives the same $o$ around the torus. The line winds once about the axis in absolute value, since its horizontal projection is a simple closed curve and its argument is monotone. The meridional curve has nonconstant $R_0$ since a simple closed meridian away from the axis cannot lie on a centered sphere.

Let $\nu$ be true polar angle in the plane about $o$, measured from a horizontal ray. Then $\mu=(Z-Z(o))/R_0=h\sin\nu$, where $Z$ is physical height and $0<h<1$. The angle $\nu$ traverses a full turn monotonically. Write $N$ for the fixed plane normal of this orbit. We need the following two facts.

* For every nonzero real transverse label combination $U=u^a E_a$ with coefficients independent of $t$, $N\cdot U$ changes sign and has at least two distinct zeros. For $U=R$ this follows from $N\cdot R$ being a nonzero multiple of $R_0\cos\nu$. At the two points $\mu=\pm h$, the same fixed vector $N$ is parallel to the gradient of $\mu$ with the **same** orientation factor, since the two unit vectors $(X-o)/R_0$ are opposite. The gradient points towards opposite sides of the torus at maximum and minimum. In detail the meridian disk lies in the half-plane of positive cylindrical radius, where $\mu$ has no critical point. Its maximum and minimum are therefore attained on the boundary, with outward and inward gradients. Hence the normal flux derivative $ds(N)$ has opposite signs at those points. For $u^1\ne0$, $ds(U)=u^1s_r$ is a nonzero constant and $N$ is normal to the torus there. This gives opposite signs of $N\cdot U$ and proves the assertion. This function has only isolated zeros, as it is affine on the plane by planarity of the neighbouring lines and $X$ is analytic in $t$ by [magnetic-time analyticity](../../knowledge/graph/6102a54e.md).
* For any such $U$ put $K=T\cdot U/g$. Then
$$
                    2T_t\cdot(U-KT)/g                               \tag{5}
$$
cannot be constant. If $u^1\ne0$, at the maximum and minimum of $R_0$ the vectors $X-o$ are normal to the torus, and $(X-o)\cdot U$ has opposite signs by the same disk argument. At a maximum $T_t\cdot(X-o)\le -g<0$, by twice differentiating $R_0^2$. If the scalar $A$ in (4) vanishes anywhere, (5) vanishes there and is nonzero at the maximum. Otherwise $A$ has fixed sign and (5) takes opposite signs at the two extrema. For $U=R$, $T_t\cdot R=0$ and (5) is $-m g_t/g^2$. A constant derivative of the periodic function $m/g$ must vanish. But $g$ cannot be constant, since $g_t=A(R_0^2)_t$, $A\ne0$ around a maximum and $R_0$ is nonconstant analytic.

The elementary sign changes here avoid a classification of the radial force law or the motion of the plane centers across the collar.

## 3. No transverse real characteristic

Fix a nonzero real transverse covector $\kappa$ at the join. Keep $t$ dependence, and take the leading derivatives in (3) in the $\kappa$ direction, with the full undifferentiated planarity row. Equivalently consider the following homogeneous conditions with (2):
$$
  \kappa_a v^a=0,\qquad \rho_t=-\pi/b,\qquad
  \rho_U=\text{constant in }t,\qquad P_Xv=0 ,                        \tag{6}
$$
where $U=-\kappa_2 E_1+\kappa_1 E_2$, $\rho_U=-\kappa_2\rho_1+\kappa_1\rho_2$, and $\pi$ is constant in $t$. The third row is the leading $(12)$ equation with unknown $\Lambda$ retained. It is enough to check real variables after absorbing the Fourier factor $i$ into that scalar. The result also applies to complexified inputs.

By (2) and the first equation $Y=z^t T+w U$ with $w(0)=0$. The planarity row makes $w N\cdot U$ affine in $X$. It vanishes at two distinct zeros of $N\cdot U$, itself a nonzero affine function in $X$. Restricted to a plane, affine functions vanishing at two distinct points form a one-dimensional space. Hence $w$ is constant off the isolated zeros, and by continuity is zero. This argument also applies to the $H^1_t$ variations in the estimate below.

Write $a=z^t$. We now have $V=(b a_t+\sigma)T$, so (6) reduces to
$$
       (b a_t+\sigma)g=-\pi/b,\qquad -\pi K+a p_U=\text{constant},
              \qquad p_U=-\kappa_2p_1+\kappa_1p_2 .
$$
If $\pi\ne0$, average the first equation after division by $g$ and differentiate the second. They imply
$$
                  K_t=-\frac{p_U}{b^2}(1/g-\overline{1/g}).
$$
But $T_t\cdot U-T\cdot U_t=p_U/b^2+(b_U/b)g$ by the actual equations (1), with $b_U$ defined like $p_U$. Differentiating $K$ thus gives
$$
          2T_t\cdot(U-KT)/g=b_U/b+(p_U/b^2)\overline{1/g} ,
$$
contradicting (5). Consequently $\pi=0$, and periodicity with $a(0)=0$ gives $\sigma=a=0$. All variables vanish. This proves injectivity for every transverse real direction.

## 4. Estimate and angular regularity

Here are details connecting the real test to the smooth nonlinear problem. Write $D(v,\pi,\Lambda)$ for the first three outputs of (3), using (2). For triples compactly supported in the interior of a short collar with $\bar v^a=0$, one has
$$
 \|v\|_{H^1}+\|\pi\|_{H^1}+\|\Lambda\|_2
   \le C\big(\|D\|_2+\|P_Xv\|_{H^1}+\|v\|_2+\|\pi\|_2\big).          \tag{7}
$$
In fact the first label derivatives of $P_Xv$ suffice on the right. To prove this freeze the coefficients at $r=0$ in the rotating basis. They are then independent of $\alpha$. This includes the time operator recovering $z$ in (2), its use in $\rho$ and the derivative of the fitted plane in the planarity row. Each varies by $O(d)$ in the appropriate bounded operator norm on $L^2_t$ as $r$ moves over $[0,d]$, since all are explicit smooth multipliers, primitives, averages and evaluations of a primitive. Denote the frozen operators by a subscript 0. Keep just the following terms in $D_0$:
$$
 \partial_i v^i,\qquad
  \partial_t(g_{aj} v^j)-\partial_a(\rho_t+\pi/b),\qquad
  \partial_1\rho_2-\partial_2\rho_1-\Lambda .
$$
Here $\rho$ uses the frozen coefficients. The omitted time derivative of $\Omega_{ia}z^i$ costs $O(\|v\|_2)$. The terms from differentiating actual coefficients in the label directions likewise cost at most $C(\|v\|_2+\|\pi\|_2)$. Therefore unfreezing in (7) adds only these lower terms and $Cd$ times its left side, absorbed by shrinking $d$.

For the frozen estimate extend by zero in $r$ and take Fourier transform in both labels. At frequency $k$ write $K_0=1+|k|$. If the estimate failed there would be a sequence with
$$
  K_0\|v\|_{L^2_t}+\|v_t\|_{L^2_t}+K_0|\pi|+|\Lambda|=1,
  \quad \|D_0\|_{L^2_t}+|k|\|P_0v\|_{L^2_t}+\|v\|_{L^2_t}+|\pi|\to0 .
$$
We suppress Fourier hats. If $|k|\to\infty$ pass to $k/|k|\to\kappa$ and take weak limits of $|k|v$ and limits of $|k|\pi,\Lambda$ on subsequences. Then $|k|z$ converges strongly in $C^0_t$ by (2). Unscaled $v_t$ tends weakly to zero, since $v\to0$. The weak limit equations are exactly (6), with the constant in its third equation equal to the limit of $\Lambda/i$. In taking this limit the planarity equation passes by compactness, including the three evaluations. Section 3 gives zero for all limits, in particular strong convergence of $|k|z,|k|\pi,\Lambda$ to zero. If $|k|$ remains bounded, these same strong conclusions follow from $v,\pi\to0$ and the third row of $D_0$.

It follows in either case that the frozen ordinary div-curl outputs of $v$ tend to zero. Indeed the extra terms with a label derivative of $z$ cost $O(|k|\|z\|_{L^2_t})$ and the extra time derivatives cost $O(\|v\|_{L^2_t})$. The ordinary frozen estimate bounds $|k|\|v\|_{L^2_t}+\|v_t\|_{L^2_t}$ by these div-curl norms and $C\|v\|_{L^2_t}$. For an elementary proof, freeze the remaining smooth positive metric on finitely many short time intervals. At constant metric and a real three-covector $\tau$ the symbol is $(\tau_i v^i,\tau\wedge(gv))$, bounded below by $c|\tau|\,|v|$ by the Euclidean dot and cross product identity after a fixed linear change. Plancherel in time on cutoff pieces gives the estimate. Absorb the small metric oscillation, paying a fixed lower-order cost for cutoff derivatives. This contradicts the normalization. The frozen estimate is proved uniformly, and summation and absorption give (7).

For fixed integer $q\ge4$, apply (7) to label derivatives through order $q-1$. Commuting label differentiations with the reconstruction (2) costs one fewer label derivative because all its coefficient derivatives are bounded operators into $H^1_t$. Commutators in the planarity row obey the same bound, including the one outside label derivative in (7). Thus induction controls all pure label derivatives through $q$ of $v,\pi$, through $q-1$ of $\Lambda$, and one time derivative of $v$ through $q-1$ label derivatives. For the remaining mixed derivatives use the ordinary three-dimensional div-curl estimate with derivatives through order $q-1$ containing at least one $t$ derivative. In the terms $\partial_a z^j$ with such a derivative use (2), costing at most $q-1$ derivatives of $v$. When time differentiation hits only coefficients, a pure label derivative of $z$ of order at most $q-1$ also suffices. Terms in $\pi,\Lambda$ are controlled by the pure label bounds. This gives
$$
 \|v\|_{H^q}+\|\pi\|_{H^q}+\|\Lambda\|_{H^{q-1}}
 \le C_q\big(\|D\|_{H^{q-1}}+\|P_Xv\|_{H^q}+\|v\|_2+\|\pi\|_2\big).
$$
All constants can be fixed independently of small collar width. Poincaré in $r$ absorbs the two lower terms. Equations (2) control $\|Y\|_{H^q}+\|Y_t\|_{H^q}+\|\sigma\|_{H^q}$ as well.

Use now [the analytic left-inverse argument](periodic_beltrami.md#3-analytic-changes-of-variables) on the same Hilbert completion with added pressure variation in $H^q$ and $\Lambda$ in $H^{q-1}$. Map (1), with $C$ subtracted in the corresponding equation, takes values in $H^{q-1}$ for its differential outputs and $H^q$ for planarity. It is analytic. In particular evaluation of $X$ at the three fixed times is bounded into label $H^q$ by the norms on $X,X_t$. The fitted normal uses only products, normalization away from zero and these evaluations.

Make the same cutoff angular translation and physical counterrotation as in [§5 there](periodic_beltrami.md#5-rotational-jets-and-angular-analyticity-up-to-the-join), translating $b,p,C$ as scalar functions. The differences are flat at the join and compactly supported away from the outer end. Correct the physical radial derivatives in (1) exactly as there, and replace $p_r$ by $p_r-\theta' p_\alpha$. In evaluating $\Omega_{ij}$ use $\partial_i B\cdot E_j-\partial_j B\cdot E_i$ with the corrected derivative on both physical maps. The planarity equation is invariant under the rotation at each fixed label. The modified equations are analytic in the shift parameter and the unknowns, with derivative in the unknowns at zero bounded below by the estimate just proved. The analytic implicit function theorem after applying a bounded left inverse proves uniform angular analyticity in $\alpha$ up to the join. Together with [magnetic-time analyticity](../../knowledge/graph/6102a54e.md), this gives joint angular analyticity on smaller strips for the coefficients and all fixed finite jets used below, by [the difference-quotient and Fourier argument](periodic_beltrami.md#6-uniqueness-up-to-the-join).

## 5. Regular normal evolution of the rotation defect

Differentiate the actual solution under a **constant** shift in $\alpha$ followed by counterrotation. Thus $Y=X_\alpha-\mathscr R X$ with $\mathscr R$ the rotation matrix generator, and $\sigma=b_\alpha,\pi=p_\alpha,\Lambda=C_\alpha$. This solves the homogeneous linearized system (3). All variations vanish at $r=0$ by rotational matching. We show that
$$
        \partial_r(v,\pi)=\mathcal A_r(v,\pi)
$$
with at most one angular derivative of loss on the analytic strips just obtained. No derivative of $\Lambda$ is needed.

Indeed write $w=\partial_r v,\ q_0=\partial_r\pi$. Use (2) to reconstruct $z[w],\sigma[w]$ by the same integration at the current label. In differentiating $z[v]$ radially the additional terms from derivatives of coefficients are known order-zero functions of $v$. The divergence, $(tr)$ and $(r\alpha)$ equations, and the radial derivative of $P_X v=0$, therefore give
$$
     w^r=f_1,\qquad \rho_t[w]+q_0/b=f_2,\qquad
     \rho_\alpha[w]-\Lambda=f_3,\qquad P_X w=f_4 .                  \tag{8}
$$
The right sides use $v,\pi$ with at most one $t$ or $\alpha$ derivative, multiplications and the bounded operations in (2). For example in the third equation the other first term is $\partial_\alpha\rho_r[v]$. In the fourth it is $-(\partial_r P_X)v$, differentiating coefficients only.

To invert on the actual range, first treat $q_0,\Lambda,\sigma[w]$ as three unknown constants in time. The first three equations solve pointwise for $w$ in terms of these constants and $z[w]$, since $w^r$ is given and the metric on $T,E_\alpha$ is positive definite. Equation (2) is then a smooth linear ODE in time for $z[w]$ from zero initial value. Impose $z[w](2\pi)=0$ and the last equation of (8). At $r=0$ the linear map on the three constants in these tests has zero kernel by (6) with $\kappa=(1,0)$. Thus finitely many rows, using time evaluations for the last equation, contain an invertible three-row minor. The same choice works all around the joining torus by rotation and throughout a sufficiently short collar. Ordinary time integration, evaluation and this matrix inverse are uniformly bounded on smaller joint angular strips. For the ODE this follows by iteration along straight segments from $0$ in one bounded rectangle over $[0,2\pi]$. Its solutions for the actual inputs are periodic by construction. Real identities extend to complex angles by uniqueness. This proves the claimed normal evolution with strip cost at most $C/h$ for a loss of width $h$, by the Cauchy estimate.

Iterating the normal integral from zero with $n$ equal shares of a fixed strip loss $d_0$ gives the bound $C_0(Cn/d_0)^n r^n/n!$ on a smaller strip. The estimate can be applied successively to the actual solution on nested strips, so no assertion about off-range periodic solutions of (8) is needed. It follows that $v=\pi=0$ on a short collar and then that $Y=\sigma=\Lambda=0$. Thus the field retains the rotation. This proves the theorem.

