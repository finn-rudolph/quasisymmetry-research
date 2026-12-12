# A full-tube formal shear deformation

**CLAIM for review, formal in a shear parameter.** Start from the *second* transverse solution, [phase.md](phase.md), with pair $(4,5m)$ and $m$ sufficiently large and odd. It has a deformation solving scalar-pressure force balance, solenoidality, the full flux foliation and the same QS trace to every order in a parameter $\gamma$. On the selected torus the transform is still $m$ and its flux derivative has a **nonzero linear coefficient**. The coefficients are smooth through the core and extend through an exterior collar. This is not an exact sheared equilibrium. In particular I do not interchange a formal series with a convergent one.

The reason for choosing the second example is [shear.md](shear.md). Its compatibility relation both permits the required first-order shear and supplies the linear system to enforce the mean equation at every subsequent order.

## 1. Equations with a return drift

Use the physical time coordinate $\tau$ of the closed-line construction and an unknown first integral $s(y)$ on the disk. In this file only, write $\theta$ for the ordinary polar angle called $s$ in transverse.md. Let $s=0$ be the design circle $r=1$ and choose pressure $p=\gamma s$. We will normalize the toroidal flux coordinate $\psi$ by $\psi'(0)=1$. In formulas with argument $s$, a prime denotes differentiation with respect to this label.

Use two scalar functions $H(s),\rho(s)$ with $\rho(0)=0$. Define
\[
 R(s)^2=1-2\gamma\int_0^s H(v)\,dv,\qquad R>0.
\]
Here $R$ is a scalar, unrelated to planar rotation in the other files. Use a slow label vector $w(y)$ and set
\[
 \begin{split}
 V&=X_\tau,\qquad W=V+X_y w,\qquad h=W\cdot V,\quad
 \beta_i=W\cdot X_i/h,\\
 \mu&=\log\frac{\det(V,X_1,X_2)}{\epsilon^2 h},
 \qquad \Omega=\epsilon^2 R(s)e^{\Pi\mu}\,dy_1\wedge dy_2,\\
 \iota_w\Omega&=-\gamma\,\frac{\rho(s)}{R(s)}\,d_y s,\qquad
 B\circ X= R(s) W/h .
 \end{split}                                                   \tag{1}
\]
Thus $h$ need not be the squared norm of $W$. At zero drift these quantities agree with the old ones, with $\beta=m\epsilon^2 b$. The implicit equation for $w$ at each label is regular at $\gamma=0$ because of its explicit factor $\gamma$. At any fixed formal order the new $w$ coefficient uses only earlier map and label data. Use $\Pi$ for time average over a full period, which on our equivariant scalar coefficients is also the cell average, and $Q=1-\Pi$.

Require $Q\mu=0$. Then $\iota_B d{\rm Vol}=\Omega-d\tau\wedge\iota_w\Omega$ is closed and $B s=0$. The covector is
\[
                         B^\flat=R(d\tau+\beta).
\]
By contraction with $\partial_\tau+w$, the label components of $\iota_B d B^\flat=dp$ are equivalent to
\[
 \partial_\tau(R\beta)-d_y R+\iota_w d_y(R\beta)
                                     =\gamma(h/R)\,d_y s.        \tag{2}
\]
The $\tau$ component follows by contraction with the flow direction since $w s=0$. Set
\[
 \lambda=\frac{d_y\Pi(R\beta)}{\Omega},\qquad \bar h=\Pi h .
\]
The ratio denotes the multiplier between two top forms on the disk. Using $RR'=-\gamma H$, the mean equation holds exactly if
\[
                     \bar h+\rho(s)\lambda=H(s).               \tag{3}
\]
For the oscillatory part impose
\[
 Q\beta=\frac1R\,\partial_\tau^{-1} Q
             \left[\gamma(h/R)d_y s-\iota_w d_y(R\beta)\right]. \tag{4}
\]
Use the zero-mean primitive. This replaces the old projected covector equation. In particular at $\gamma=0$ the left side is precisely $m\epsilon^2 Qb$ and the right side vanishes. At every positive order the right side needs only earlier coefficients. The same applies to the drift terms in $Q\mu$. The formula includes normal and tangential components, without presupposing that $b$ is constant on a line at positive shear.

Because $w=0,R=1$ at $s=0$, impose the unaltered trace of transverse.md there with the phase $\chi=4\theta-z(\theta)$ of phase.md. Equation (4) implies that $\beta_\theta$ is time independent on the design circle. Keep the gauge (4) of transverse.md as well. Choose
\[
 H(0)=\Pi\exp\big(2\kappa[\tfrac12+\operatorname{Re}(A e^{it} E(\theta))]\big),
\]
independent of $\theta$. This is precisely $\bar h$ on the design circle.

## 2. Solving for the flux contours

The following scalars depend on the solution at the circle. Use $\Omega_{r\theta}$ for its density in polar coordinates and define
\[
 I=\langle\Pi\beta_\theta\rangle_\theta,\qquad
 \alpha'_\theta=\frac{\partial_\theta\chi+m\Pi\beta_\theta}{4+m I},\qquad
 D_{\rm req}=\frac{\alpha'_\theta\,\partial_r\bar h}{\Omega_{r\theta}}.
\]
Thus $\alpha'_\theta$ is the required label-angle derivative, of mean one. Angular brackets denote ordinary $\theta$ average. Put
\[
 C=4m u\epsilon^2 c_0/a^2,\quad
 J_*=\langle D_{\rm req}\rangle_\theta,\qquad
 L_*=\langle\lambda\rangle_\theta\big|_{r=1},
\]
where $u=m^{-2/3}$ and $c_0,a$ are from phase.md. In particular $C>0$ at the constructed solution. Fix a sufficiently small positive constant $b_*$ and use
\[
 \rho(s)=\frac{b_*}{C}(\exp(s/b_*)-1),\qquad
 H(s)=H(0)+J_*s+L_*\rho(s).                                  \tag{5}
\]
Require
\[
       \lambda+C D_{\rm req}=L_*+C J_* \quad\text{at }r=1.      \tag{6}
\]
There is no algebraic loop at a coefficient solve. The evaluation of $R,w$ in $D_{\rm req},\lambda$ uses $H,\rho$ from earlier orders because of the factors $\gamma$ in (1). At zero shear (6) is exactly the compatibility equation of phase.md on solutions of the other equations.

Here is the solution of (3) at zero shear over the full disk. In that equation $\bar h,\lambda$ are then independent of the sought label $s$. Solve
\[
 \bar h(y)-H(0)=J_*s+\rho(s)(L_*-\lambda(y)).                 \tag{7}
\]
The radial derivative of $\bar h$ at the circle is strictly positive. Its disk Hessian is $2u\,\mathrm{Id}+O(u^2)$ by transverse.md and phase.md. Thus it is strictly less than its boundary value in the interior. Moreover $J_*>0$ and
\[
 J_*+(L_*-\lambda(y))/C=D_{\rm req}>0
\]
on the circle by (6). In a fixed small inner annulus the right side of (7) has strictly positive $s$ derivative uniformly for all $s\le0$, by $0<\rho'\le1/C$ there. It has a unique nonpositive root, vanishing on the boundary. On the remaining compact inner disk $\bar h-H(0)$ is bounded away from zero negatively. Since $|\rho|\le b_*/C$ for $s\le0$, every nonpositive solution lies in a small neighborhood of $(\bar h-H(0))/J_*$ uniformly separated from zero for sufficiently small $b_*$. There the $s$ derivative tends uniformly to $J_*$ as $b_*\to0$, giving uniqueness and existence by bracketing. These arguments apply on overlapping closed subregions. They give a smooth function extending past the circle by the implicit function theorem. On the inner disk the convergence to $(\bar h-H(0))/J_*$ holds in $C^2$ by exponential decay of all derivatives of $\rho$ of positive order there. In the outer annulus the numerator $\partial_r\bar h+\rho\partial_r\lambda$ in the radial derivative of $s$ remains positive for small $b_*$. We take $m$ fixed first, then $b_*$ sufficiently small for these statements. This label has one nondegenerate minimum near the center, no other critical point, and a filled family of regular circles by the Morse lemma and flow along its normalized gradient. The location of the chosen core is free. The implicit solution preserves the complex angular regularity after a small initial strip reduction, by the uniform positive denominator and analytic operations.

At all higher orders the current label coefficient enters (7), with its other quantities now evaluated from (1), with exactly the same nonvanishing multiplier $J_*+\rho'(s)(L_*-\lambda)$ at the base. Indeed every other dependence on the new label in those quantities has an explicit factor of $\gamma$. The new coefficient is therefore obtained pointwise after solving the other equations. It vanishes on the circle by the choice of $H(0)$. Radial differentiation of (3), using (5),(6), gives
\[
 \partial_r s=\Omega_{r\theta}/\alpha'_\theta\quad (r=1).       \tag{8}
\]
Consequently the enclosed flux divided by $2\pi$ has $\psi'(0)=1$, as promised. Its angular spacing is exactly the required one, so the identical Boozer phase calculation applies at the selected torus.

On any regular contour use the angle normalized by $\Omega=d\psi\wedge d\alpha$. Then $w$ equals $\gamma\rho(s)/(R\psi')$ times $\partial_\alpha$. The line slope in $(\theta_B,\varphi_B)$ with the transported marking is
\[
 \iota=m+\frac{\gamma\rho(s)}{R(s)\psi'(s)},\qquad
            \left.\frac{d\iota}{d\psi}\right|_{s=0}=\gamma/C . \tag{9}
\]
This uses the slope on the universal cover in the product coordinates. The change to normalized angles has the same periods and cannot change the slope. Formula (9) is a formal identity, with nonzero coefficient of $\gamma$ independent of all higher orders. The pressure derivative there is $\gamma$. In particular their ratio agrees with (2) of shear.md.

## 3. Induction on the disk

We give the order of operations. Impose (1),(3),(4) of this file, $Q\mu=0$, the trace and gauges, and (6). At order $n\ge1$ in $\gamma$:

1. Everything involving the new terms $R-1,w$ or the explicit factor $\gamma$ in (4) can be evaluated as an inhomogeneity. Indeed at the unknown order all coefficients of $X,s,H,\rho$ inside the factors multiplying $\gamma$ have index at most $n-1$. Equations (1),(5) have already determined the necessary scalar profile coefficients. Only $s$ and finitely many of its derivatives occur, including those in $\lambda$. All these data are smooth in Cartesian labels through the axis.
2. The linearized equations for the new $X$, trace amplitude, mean gauge and phase are exactly the derivative of the closed problem at the converged solution of phase.md. This includes the equations for the zero-mean components of the covector and determinant, with known right sides. Use the inverse from [phase-inverse.md](phase-inverse.md). The approximate derivative there equals the actual one at zero residual.
3. One detail is that (6) here uses **normal derivatives** whereas (4) of phase.md uses tangential boundary formulas. At the base, (4) of phase.md is a nonzero scalar multiple of the nonconstant part of (6) evaluated by those formulas, by (1),(2) of phase.md. In a variation satisfying the *homogeneous linearized* closed bulk and trace equations the two evaluations of (6) have equal derivatives. Indeed the derivation in phase.md §2 uses just these identities, including $\partial_\theta\Pi h=0$ and $\partial_\tau\beta=0$, and their tangential or bulk derivatives. They hold to first order on the dual numbers. The required spacing in $D_{\rm req}$ depends only on the trace and the phase. Thus for arbitrary right sides, first solve the closed equations other than (6) by the ordinary inverse at fixed phase. Evaluate the defect of the **actual** (6) on this particular solution, including the known earlier-order terms. Correct by a homogeneous variation of the other equations using the last scalar inverse of phase-inverse.md on this defect. This homogeneous variation satisfies the normal version by the preceding identity. A derivative of the scalar prefactor of the projected equation times its zero projected residual contributes nothing.
4. Compute $J_*,L_*,H,\rho$ at this order, then the new label coefficient by (7). It sees no derivative of that coefficient, and the multiplier stays separated from zero. All equations are now satisfied through order $n$.

In this argument $s$ is a scalar invariant under the two finite symmetries of phase.md. The gradient rotated by $J$ in (1) transforms with a sign under reflection, as appropriate for a drift relative to a reversed time orientation. More explicitly on $(y,\tau)\mapsto(Sy,-\tau)$, $w\mapsto-S w$, $W$ changes by minus the physical rotation or reflection applied to it, $\beta$ changes as a negated pulled-back one-form, and $\lambda$ is invariant since the disk orientation is reversed. Hence (2) and the mean and oscillatory equations respect that symmetry. The $2\pi/5$ shift is orientation preserving and preserves all the equations as well. Thus the defects in the scalar equation are in the even zero-mean subspace used by that inverse.

There is no assumption of a convergent series here. Linear solves and differentiation can use successively smaller angular strips, with the positive decrements chosen summably, for example geometric with sum less than half the starting strip. Each step needs finitely many shrinkages, of arbitrary positive size, and the inverse has no change of the base solution from one order to the next. Start inside the width of the exact solution and the implicit label of §2. The analytic scalar profiles in (5) are useful here, since cutting off in a nonradial label could destroy angular analyticity. This gives the formal solution on the closed disk at a common positive angular width.

## 4. Exterior collar for all coefficients

We supply the continuation detail because a formal solution only on the inside of a target surface would leave a geometric gap. For the **closed** geometric operators on a general map $X$, write
\[
 \beta^X_i=V\cdot X_i/|V|^2,\qquad
 \mu^X=\log\big(\det(V,X_1,X_2)/(\epsilon^2 |V|^2)\big).
\]
At each coefficient we have prescribed sources for $Q\beta^X,Q\mu^X$ from earlier orders by steps 1–2. They extend if those earlier coefficients extend. The mean embedding gauge is known at this order from its solved angular function. The needed linear radial problem is the linearization about the base of the following inhomogeneous version of [collar.md](collar.md). In this paragraph all $h,V,W,L,N$ have the geometric meanings in collar.md, with $\theta$ for the ordinary polar angle. Let prescribed zero-mean sources be $u_r,u_\theta,e$ for $\beta^X_r,\beta^X_\theta,\mu^X$ after applying $Q$. The subscripts on $u$ denote components. Use
\[
 X_r=w_c V+\eta W+\rho_c N,\qquad
 w_c=\bar w_c+u_r,\quad
 \rho_c=\epsilon^2 k e^e\sqrt h/L ,
\]
where the scalars $\bar w_c,k$ are independent of $\tau$. In place of (31) of collar.md the general identity, with $\beta_c=\beta^X_\theta$, is
\[
 \partial_r\beta_c=\partial_\theta w_c+
 w_c\partial_\tau\beta_c-\beta_c\partial_\tau w_c
       +(L^2/h)\partial_\tau\eta-(2\rho_c/h)N\cdot\partial_\tau W.
\]
Set its left side equal to $\partial_r u_\theta$ plus an unknown time-independent scalar. Solve for $\partial_\tau\eta$, choosing that scalar uniquely by zero mean with the positive weight $h/L^2$. Take a centered primitive plus an unknown mean. Then $\bar w_c,k,\Pi\eta$ are solved by the same three mean equations as in transverse.md §4, with the same invertible matrix at the base. This determines the radial derivative. It directly ensures $\partial_r Q\beta_c=\partial_r u_\theta$, so equality at the initial circle suffices. The other two projected equations are imposed in the formula.

Upon extracting one new power of $\gamma$, this is a linear inhomogeneous evolution in $r$ for the unknown coefficient of $X$. The homogeneous part is the same at *every* order. Use the angular Banach spaces of collar.md §2 with one time derivative in the norm. For the pair of time and angular derivatives of the variation the operator has bound $C/(b'-b)$ from width $b'$ to $b<b'$. Indeed the undifferentiated right side for $X_r$ has a bounded linearization there at equal width by the same primitive estimate as in that file. Only the outer angular derivative loses width. The data and previously differentiated sources are analytic on every slightly smaller angular strip. The explicit powers of $m$ are fixed at this stage.

Here is a way to keep the radial interval common to all orders. Use decreasing intercepts $b_n$ as in §3, below the initial widths, with positive limit $b_\infty$. Require analyticity on every narrower strip than $b_n-K(r-1)$, with $K$ a sufficiently large constant independent of $n$. Restrict $0\le r-1\le b_\infty/(2K)$ and shrink further for the base if needed. In the evolution from radius $r_1$ to $r_2$, use $K(r_2-r_1)$ of width margin. The $j$-fold time-ordered operator integral from that initial radius is bounded by
\[
 \frac{(C j/K)^j}{j!}
\]
by splitting the width margin into $j$ equal parts. This is summable for $K>e C$. For an integrated forcing start each such estimate at its integration radius, using the spare width from the previous order and, when needed, working on an arbitrarily slightly narrower target strip. This constructs the solution by the integral series including the inhomogeneity. It also gives uniqueness by iteration of the integral inequality. Recover the map by integrating $X_r$, and solve the algebraic label and profile equations on this collar. Derivatives in $r$ of every finite order are available on narrower strips by the evolution. On the initial circle all radial derivatives match those from inside by the differentiated radial equation and the data, which agree by induction. The extension is therefore smooth across it. The scalar multiplier in §2 remains invertible by a fixed initial reduction of the collar. The argument does not require a lower bound on the size of a convergence interval in $\gamma$.

## 5. Exact scope

This proves a formal family on a common disk and exterior collar. The equations have smooth coefficients in space, and each finite truncation is close in every fixed low norm to the base as $\gamma\to0$. The axis can move. Its formal position is determined from the critical point of $s$ by the nondegenerate Hessian. In particular neither the coordinate singularity of an angle at the axis nor an exterior-boundary solvability condition has been left to a numerical continuation.

The order-by-order solve uses $\partial_\tau^{-1}$ only on the complement of its kernel. At fixed nonzero shear the second term on the left in the oscillatory equation (2) contains a label derivative of the unknown covector. Its cost increases with meridional frequency and cannot be bounded as a small perturbation of the time derivative in the norms used for the closed case. There is no convergence estimate in this argument.
