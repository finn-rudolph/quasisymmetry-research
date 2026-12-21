# Can the total pressure retain the rotation?

**CLAIM.** Write $R$ for the rotational Killing field and $Q=p+|B|^2/2$ (sign convention $\nabla_B B=\nabla Q$). Here are two obstructions to prescribing a rotational $Q$, allowing it to be nonanalytic across the join.

1. For a mixed joining field, $RQ=0$ forces continuation of the rotation if the line chart is uniformly analytic in its line label as specified below. No periodicity or condition on pressure is needed. The same holds at a poloidal join with an exterior band of closed lines.
2. On a closed-line band with constant pressure, $RQ=0$ forces the same conclusion for smooth data alone.

Both statements assume the smooth nonvanishing MHS and flux conditions of the brief and a rotational field and leaves on the inner side. Only a small regular collar is needed. The azimuthal joining case followed by closed lines is already [X167, ends Theorem 3](../X167/ends.md#2-a-plateau-of-azimuthal-homology). In particular any attempt to preserve the **strength alone** in a force-free closed-line construction is obstructed. The first statement also treats nonquadratic potentials with active pressure, including many candidate analytic angular formulas. It requires no analytic dependence on the radial coordinate.

## 1. Three initial components and a divergence equation

At a nonazimuthal join take coordinates $X(s,t,\alpha)$ starting on a transverse circle on each leaf and following $B=X_t$ in physical magnetic time. On the joining torus start the circles equivariantly, with $\alpha$ the physical rotation. Use any fixed time interval long enough to contain more than one whole meridian circuit at the join. The chart can be an immersion with overlaps. Its volume determinant $H$ has one strict sign and is independent of $t$. In the closed case the return time $T(s,\alpha)$ of a whole closed line is smooth, positive and bounded after shrinking. Indeed the return map on the section preserves the positive transverse flux density, is conjugate by its primitive to a rotation, and the continuous rational slope is constant. Use the fixed number of returns determined by that slope and extend the time interval if needed. The resulting identification $(s,T(s,\alpha),\alpha)\sim(s,0,\alpha)$ does not change $s,\alpha$ components of tangent vectors.

The unknown $v=[R,B]$ is divergence-free. By isometry invariance of the connection and the rotational $Q$ hypothesis it satisfies
$$
      \nabla_B v+\nabla_v B=0.                                      \tag{1}
$$
This is a linear ODE along each line. Thus in chart components
$$
          v^i=L_i(s,t,\alpha)c(s,\alpha),\qquad i=s,t,\alpha ,
$$
for smooth rows of length three. Here $c$ consists of the initial chart components, with basis vectors at $t=0$ as initial Cartesian data. If the lines close there are two additional homogeneous linear equations
$$
                  \int_0^T v^s\,dt=\int_0^T v^\alpha\,dt=0,         \tag{2}
$$
since $v=-\partial_t R$ in the chart. Denote by $P$ the two rows in (2) when used. Divergence gives an entire family of rows
$$
             L_s c_s+L_\alpha c_\alpha+L_0 c=0.                   \tag{3}
$$
All its coefficients are smooth. At $s=0$, $c=0$.

## 2. Injectivity of the radial rows

We show that at the join the rows $L_s(t)$ span the dual of the initial data in the mixed case. In the poloidal case add the rows of (2). Take an ODE solution tangent to the joining surface throughout the chosen interval. On this surface $X_\alpha=R$ and $B^\flat$ restricts to a closed form by force balance. The tangential part of (1) is the restricted $\mathcal L_B(v^\flat)=0$ since $\iota_v dB^\flat$ restricts to zero. Thus
$$
                 v\cdot B=a,\qquad v\cdot R=d
$$
are real constants along the segment. Write $B=b T+(m/\rho^2)R$, where $T$ is the meridian unit tangent in the direction of traversal, $b>0$, and $m=B\cdot R$ is constant by axisymmetry and tangential force balance. Thus $v=((a-md/\rho^2)/b)T+(d/\rho^2)R$. A unit normal $N$ lies in the meridian plane. With physical arclength $l$ and $dT/dl=\kappa N$, the normal component of (1) is
$$
             (a-md/\rho^2)\kappa-(md/\rho^3)N_\rho=0 .              \tag{4}
$$
Indeed the normal second fundamental form is diagonal in the meridional and rotational directions. Using $N_z N_\rho=-T_z T_\rho$, equation (4) gives
$$
                      \frac d{dl}\big((a-md/\rho^2)T_z^2\big)=0 .
$$
The constant vanishes at a height extremum. On some open arc both $T_\rho$ and $T_z$ are nonzero, since the curve closes and its tangent is continuous. Hence $a=md=0$. In the mixed case this gives $v=0$. In the poloidal case $v^\alpha=d/\rho^2$, which vanishes by (2). This proves injectivity as asserted.

## 3. Analyticity in just the label

A sufficient hypothesis for statement 1 is that the components of the chart $X$ and their derivatives through order three admit uniformly bounded holomorphic extensions in $\alpha$ to a fixed strip about the real circle for small $s$ and all the fixed times. At a poloidal join one can take a chart of full closed lines with normalized magnetic time instead, assuming the same regularity of that chart and its period. In this alternative use $B=(2\pi/T)\partial_t$ and integrate (2) in the normalized time with factor $T/(2\pi)$. Terms from differentiating that factor in the bracket have only a $t$ component. At the join the period is constant in $\alpha$, so the argument of §2 still holds. In the mixed case (2) is unnecessary.

In either chart $v$ and the rows in (3) have this strip property on a smaller strip. To see it, compute $\nabla B$ there from the derivatives of the chart and its inverse differential, whose denominator stays nonzero by compactness. The ODE fundamental matrix is analytic by its iterated integrals with bounded coefficients. Its first parameter derivatives follow by the differentiated equation. At a poloidal join use the normalized-time chart so the extra rows also enjoy these bounds.

By §2, stacking finitely many time evaluations of (3) with the $s$ derivatives of (2) when needed gives a full-column-rank coefficient of $c_s$. One can use the same evaluations for the entire circle by compactness, adding rows as needed. Its Gram inverse is analytic on a smaller strip, using transpose on the complex extension. Thus
$$
                    c_s=M(s,\alpha)c_\alpha+N(s,\alpha)c .         \tag{5}
$$
This particular solution and both coefficients are bounded in a fixed strip. Iterating the integral of (5) from zero $n$ times, divide a fixed strip loss $d$ into $n$ equal parts. Cauchy's estimate bounds the result by $C_0(C_1 n/d)^n s^n/n!$ with constants independent of $n$. This tends to zero for a short interval. Thus $c=0$, proving statement 1.

## 4. Constant pressure, with smooth angular data

When $p$ is constant on the exterior, $B\cdot v=R(|B|^2/2)=0$ there. Use two initial components in a smooth frame for $B^\perp$ on the section. The frame at the join can be chosen by rotation, and extended smoothly by projection and orthogonalization. Work in physical magnetic time. For all initial data in this frame, $v\cdot B$ stays zero along each line. Its time derivative by (1) is $v\cdot\nabla_B B-B\cdot\nabla_v B=v p=0$.

Use equations (3) and both the $s$ and $\alpha$ derivatives of (2). The principal rows at the join are independent of $\alpha$ by the choice of initial circles and frame, which can be made from an equivariant section on the inner side extended smoothly across. They have full column rank at every real covector $(\xi_s,\xi_\alpha)\ne0$. Indeed a kernel vector would have to satisfy (2) and
$$
                 \xi_s v^s(t)+\xi_\alpha v^\alpha(t)=0
$$
for the whole line. If $\xi_\alpha=0$, §2 rules it out. Otherwise $v^s$ vanishes somewhere by its zero integral, and $v^\alpha$ vanishes there too. Then $v$ is both parallel and perpendicular to $B$ there, impossible by ODE uniqueness. Compactness of the covector circle reduces this argument to finitely many time evaluations.

For precision, the overdetermined system with two real unknowns contains a square elliptic evolution on the whole small cylinder. At the join apply constant row operations to write its principal blocks as
$$
      \binom{I}{0}\partial_s+\binom{A}{C}\partial_\alpha .
$$
Some constant $K$ makes $A+K C$ have nonreal conjugate eigenvalues. For rank zero of $C$ this already holds and for rank two the sum can be prescribed arbitrarily. For rank one take a basis with $\ker C$ spanned by $e_1$. The first column $(a,b)^t$ of $A$ has $b\ne0$ by the real rank test. Set the second column of the sum to $(-b,a)^t$. This proves the assertion. Use those same row combinations on a collar and invert the radial block there. The $\alpha$ block keeps separated nonreal eigenvalues. Take a smooth complex left eigenvector close to the fixed one at zero. Its pairing $z$ with the real unknowns is an invertible real-linear change to a complex scalar. Thus
$$
             |z_s+(a+i\beta)z_\alpha|\le C|z|,\qquad \beta>0
$$
for smooth real coefficients, choosing the positive imaginary part. Conjugate by the angular flow of the real transport $a$ to remove it, still with smooth positive $\beta$ after the coordinate change.

Here is a short uniqueness argument needing no analytic assumption. Put $w=z/\sqrt\beta$ in the new coordinates. Then $w_s=K_s w+r$ with $K_s=-i\sqrt\beta\,\partial_\alpha\sqrt\beta$ symmetric in the fixed circle measure and $\|r\|\le C\|w\|$. On a nonzero interval set $q=\langle w,K_s w\rangle/\|w\|^2$. Writing $h=\beta_s/(2\beta)$ we have $\partial_s K_s=hK_s+K_s h$. Differentiation therefore gives
$$
 q'\ge 2\|(K_s-q)w\|^2/\|w\|^2
       -C_1\|(K_s-q)w\|/\|w\|-C_2|q|\ge -C_3(1+|q|).
$$
This bounds the positive part of $q$ above backwards on any finite interval. Hence $\partial_s\log\|w\|\le q+C$ is bounded above backwards, excluding a zero at the left endpoint. This proves statement 2.

**Scope.** The argument with two components also applies on any closed-line band where $R p=0$ and $RQ=0$ throughout, using $B\cdot v=0$ as an extra algebraic row for the actual solution. In the principal test one can then simply use this row and its two derivatives at every time, without claiming preservation for arbitrary initial data. For genuinely moving pressure with $p'\ne0$, the initial system has three unknowns and a real principal kernel has not been excluded here. Statement 1 instead needs a fixed strip in the line label.
