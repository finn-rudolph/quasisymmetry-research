# An exact transverse quasi-helical torus with active pressure

**Main theorem (CLAIM, submitted for independent review).** For every sufficiently large integer $m$, there is a smooth nonvanishing magnetic field in a smooth embedded solid torus solving exact MHD force balance with a smooth pressure strictly decreasing through fully nested pressure tori about one closed magnetic axis. The field has no continuous Euclidean symmetry. One **interior** regular pressure torus has nonconstant strength, exactly quasisymmetric with
\[
                   (M,N)=(1,2m),\qquad \iota=m,\qquad M\iota-N=-m
\]
in the positively linking meridian and the zero-linking longitude. The magnetic shear is zero. This gives an active-pressure QH answer to [Question 2](../../OPEN_QUESTIONS.md#2-can-a-non-axisymmetric-equilibrium-be-exactly-quasisymmetric-on-one-flux-surface), subject to review.

This is a second construction using [pressure.md](pressure.md) and its two linked proofs. It uses a different scaling of the unknowns and a different spectral crossing. The reason it works at the same aspect ratio as the QA construction is the **size** of the desired wave. [X144's bending identity](../X144/bending.md) would exclude a QH wave of the QA size with nearly uniform limiting spacing. Here the desired wave is larger by a factor $m^{1/3}$. A mode that solves the homogeneous bulk and trace problem displaces the surface, so the product of the wave and the displacement can balance bending. We use the exact stress integral as one row of the nonlinear problem to avoid a vanishing leading derivative in that row.

## 1. Equations

Use §§1–2 of [pressure.md](pressure.md) with
\[
 \delta=m^{-1/3},\quad u=\delta^2,\quad \epsilon=\delta^4,\quad
 U=\mathcal R(t)(y+\delta Y),\qquad Z=\delta Z_1 .
\]
In particular $F=(h-1)/(2u)$, $S=\Pi F$, $P=T^{-1}QF$, and the exact bulk equations remain
\[
 Q\mu=0,\qquad Q(b+c(S)P\,d_y S)=0,\quad
 a(S)=(1+2S/d^2)^{\gamma/4},\quad c=2(\log a)'/(1+2u S).         \tag{1}
\]
Use the same reflection, same gauges $\Pi Y=y\mathcal H q$, $\Pi Z_1=0$ and real normalizations
\[
                     [y\cdot Y]_{1,1}=0,\qquad [y\cdot Y]_{-3,1}=1 .
                                                                    \tag{2}
\]
Here $\mathcal H$ denotes harmonic extension of a boundary scalar, and the indices refer to $e^{i(js+nt)}$ in the labels. The desired unprojected trace is
\[
 F|_{r=1}=\tfrac12+\delta A\,g(t-\chi(s)),
 \qquad g(v)=\cos v+\cos(2v),                                    \tag{3}
\]
where $A$ is an unknown real scalar. The angle $\chi$ is the odd degree-one lift with
\[
  \chi'=(1+u\overline{\Pi b_s})\alpha'-u\Pi b_s,\qquad
  \alpha'=\mathcal D^{-1}/\overline{\mathcal D^{-1}}.             \tag{4}
\]
Use exactly the off-solution expression (5) of [pressure-collar.md](pressure-collar.md) for $\mathcal D$. Its derivative estimate (6) and the radial continuation hold here: the mean targets for $U_r$ there are now $\partial_r(y+\delta y\mathcal H q)$; the limiting matrix is unchanged. All smallness estimates for deviation of the geometry are now $O(\delta)$. The sign in (4) gives $\chi=\alpha-m f$ in the notation of pressure.md. Thus on a solution $\vartheta_B-2m\varphi_B=\chi-t$ and
\[
 |B|=a(1/2)\left[1+u+2u\delta A g(\vartheta_B-2m\varphi_B)\right]^{-1/2}.
                                                                    \tag{5}
\]
Here we used that $g$ is even. It has a fundamental as well as a second harmonic.

Divide (1) and the trace difference in (3) by $\delta$, and omit the coefficient of $\cos(s+t)$ in the trace difference. The sine coefficient is absent by reflection. Row (6) below replaces the omitted coefficient. At a zero of the projected equations the mean of the trace is still imposed, so $S=1/2$ on this circle.

## 2. The missing equation by stress balance

In cylindrical coordinates $(R,\phi,z_{\rm cyl})$ use the solenoidal vector
\[
 \mathcal U=\frac{R+1}{2R}e_R-\frac{z_{\rm cyl}}{2R}e_z ,
\]
where $e_R$ here is at the true physical azimuth. Write
\[
 D=\epsilon^{-1}\mathcal U(X)\cdot (X_s\times V)|_{r=1},\qquad
 I_{\rm vol}=\frac1{4\pi^2\epsilon^2}
   \int_{X(\text{disk}\times\mathbb T)}
     \frac{B_R^2+R B_z^2-(R+1)B_\phi^2-z_{\rm cyl} B_R B_z}{2R^2}
                                                   \,d{\rm Vol}.
\]
In evaluating the residual use $B=a(S)V/h$ and pull this integral back to the fixed disk by $X$, even off solutions. Let $\langle\cdot\rangle$ denote the average in $s,t$ and $a_b=a(1/2)$. Impose the scalar row
\[
 \mathcal C=I_{\rm vol}+
 \frac{a_b^2 A}{\delta}
 \left\langle
 \frac{g(t-\chi)D}{(1+u)(1+u+2u\delta A g(t-\chi))}
 \right\rangle=0.                                                \tag{6}
\]
Indeed the divergence-free stress tensor $(p+|B|^2/2)\operatorname{Id}-B\otimes B$ paired with $\nabla\mathcal U$ gives precisely the volume integrand. On $S=1/2$ the traction is purely normal, and any constant times $\mathcal U\cdot\nu$ integrates to zero. The identity therefore says that $I_{\rm vol}$ equals
\[
 \epsilon^{-1}\left\langle
     (|B|^2/2-a_b^2/(2(1+u))) D
                 \right\rangle .
\]
This gives (6) upon using (3), by $u\delta/\epsilon=1/\delta$. It also proves the converse needed for the projected solve. On actual bulk solutions the only trace error allowed is $\delta e_0\cos(s+t)$ for some real $e_0$. Subtract the two stress formulas, one with target $F$, the other with actual $F$. The difference is a nonzero constant multiple of
\[
 e_0\left\langle
 \frac{\cos(s+t)D}{(1+2u F_{\rm target})(1+2u F_{\rm actual})}
 \right\rangle .
\]
The factor of $e_0$ in brackets tends to $1/2$ since $D\to\cos(s+t)$. This proves (3) exactly. No information about the force on the exterior collar is needed for the integral.

The row (6) has a regular limit for all nearby scaled inputs. The integrand average multiplying $1/\delta$ vanishes identically at zero since $D=\cos(s+t)$ and $\chi=s$. The area factor is regular using $X_s/\epsilon=E U_s+\delta e_\phi Z_s$ and the formula for $V$. The physical-frame components used to evaluate the integral are functions of $1+\epsilon U_1,m\epsilon^2 Z$ and the scaled section, with denominators bounded away from zero. The volume Jacobian divided by $\epsilon^2$ is $h e^\mu$. Averages over $\tau$ equal averages in $t$ for these frame-invariant integrands. In particular (6) uses no time shift through a change of angular chart.

## 3. The new spectral crossing

At $\delta=0$ use $z=QY$, $v=Q(Z_1+Jy\cdot Y)$, $\lambda=\gamma r^2/(d^2+r^2)$, $\Lambda=\lambda y/r^2$. The mean equations give $q=0$. The remaining bulk and projected trace at zero are
\[
 \operatorname{div}z=0,\quad
 \nabla v+Tz+2Jz+\Lambda(v+T^{-1}y\cdot z)=0,\qquad
 Tv+y\cdot z=A g(t-s)\quad(r=1)                                 \tag{7}
\]
with the $(1,1)$ pair omitted. There is no leading bending term because $u/\delta=\delta$. We tune the mode $(j,n)=(-3,1)$ of (7). In (1) of [pressure-inverse.md](pressure-inverse.md), $C_0=j(j-2n)/n^2$ is then 15. Write $x=\log r$, $d=e^{-L}$ and $a_2=a^2$. We show there are $L,\gamma_*$ with $0<\gamma_*<0.63$ such that this mode is a simple zero with nonvanishing profile derivative and the only other zero pairs are the universal translations $(1,1),(-1,-1)$ and its own conjugate.

For all sufficiently large $L$ the form for $(-3,1)$ has a first loss of positivity in $0.6<\gamma<0.63$. At $\gamma\le0.6$ its potential $9-15\lambda$ is strictly positive for finite $L$. At $\gamma=0.63$ the potential after conjugation by $a_2^{-1/2}$ is $9-15\lambda+\lambda^2/4+\partial_x\lambda/2$, negative on an arbitrarily long interval as $L\to\infty$, so use the same Dirichlet sine trial as for the QA case. The positive regular kernel $H$ at the crossing can be normalized by $H(1)=1$. Now $W=\partial_x H+15 H$ satisfies
\[
          \partial_x W=(15-\lambda)W+(9-225)H .
\]
It is positive before the right endpoint by the same sign argument. Formula (2) of pressure-inverse.md holds with 15 replacing 3, so the crossing is simple and transverse.

There can be no other kernel with $C_0\ge0$ except possibly $(-1,1),(-2,1)$ and conjugates: for $|n|\ge2$ the ratio $C_0/j^2\le5/4$ and for $n=1$, $j\le-4$ it is at most $3/2$. Positive $j$ at positive $n$ with $C_0\ge0$ are harmless. For $C_0<0$ use completion of the square as before.

We justify avoiding the two remaining coincidences. The first crossing $\gamma_*(L)$ is real analytic for all sufficiently large $L$. Indeed the regular solution of the radial equation normalized at the left end by its leading $r^3$ coefficient is analytic in the parameters locally by its convergent regular series and ODE continuation. The endpoint determinant has nonzero derivative as just proved. The root continues as the first crossing locally, since the form is coercive on compact subintervals before the first crossing, and the nearby simple root is the only one in its neighborhood. For each remaining pair $j=-p$, $p=1,2$, evaluate its regular solution and Robin residual along this analytic curve. This residual cannot vanish identically. Otherwise the number of zeros of the regular solution before the right endpoint would be locally constant by ODE uniqueness at each zero, nonvanishing of the endpoint value and the locally uniform regular asymptotics on the left. But after the same conjugation the potential
\[
        p^2-p(p+2)\lambda+\lambda^2/4+\partial_x\lambda/2
\]
is bounded above by a strictly negative constant on intervals of lengths tending to infinity. This follows since $\lambda$ is uniformly close to a number in $[0.6,0.63]$ on $-L+10\le x\le0$. The number of zeros tends to infinity by Sturm comparison with a constant negative potential. Hence each exceptional determinant has isolated zeros, and we can take a fixed large $L$ avoiding both. Fix that $L$ and its crossing. This selection does not depend on $m$.

## 4. The value of the stress row at zero

For given $A$ solve (7) at this profile. The translation is removed by (2). The mode $(-3,1)$ is normalized by the other condition of (2). The other nonzero pairs are $(-1,1),(-2,2)$ from the target and their conjugates. They are uniquely solved by §3. At this limiting solution $\Pi Y=\Pi Z_1=0$. On such inputs
\[
 \chi=s+O(\delta^2),\qquad
 D=\cos(s+t)+\delta\,\partial_s
          [Y_r\sin(s+t)+Y_s\cos(s+t)]+O(\delta^2),               \tag{8}
\]
where $Y_s$ denotes the **unit tangential component**. For the first formula, in the co-rotating frame at $u=0$ the tangential scalar functional (5) of pressure-collar.md has no explicit time dependence and is time averaged. To see this, remove $\mathcal R(t)$ from all planar vectors in the dot and cross products, replacing its differentiated action by $T+J$; the limiting frame derivatives involving $1/m$ and the bending terms vanish. Its first variation at the time-independent seed consequently factors through the time averages of $Y,Z_1$, which vanish. All axial $O(\sqrt u)$ factors in these scalars occur in pairs. For the second formula use $X_s/\epsilon$ in §2. At order $\delta$ the axial part of $X_s/\epsilon$ and the transverse part of $V$ make no contribution to the radial projection of their cross product, and the physical test field equals $e_R+O(\epsilon)$.

The $(-3,1)$ boundary Fourier coefficients of $(Y_r,Y_s)$ are $(1,5i)$ because $\partial_x H=-15H$ and $Y_s=i\partial_x H/(jr)$ in this mode. Thus its contribution to $[D]_{-2,2}/\delta$ at zero is
\[
                       -2i\left(\frac1{2i}+\frac{5i}{2}\right)=4 .
\]
None of the other modes contributes to this coefficient or to $[D]_{-1,1}$ to first order: the only shifts in (8) are $(1,1),(-1,-1)$. Including conjugates, the leading value of the entire average divided by $\delta$ in (6) is 4. Meanwhile
\[
      I_{\rm vol}\longrightarrow -\int_0^1 r\,a(r^2/2)^2\,dr .
\]
Consequently there is a positive amplitude
\[
                 A_*=\frac{1}{4a_b^2}\int_0^1 r\,a(r^2/2)^2\,dr . \tag{9}
\]
This gives a solution of all the limiting equations. The derivative of the scalar stress row **after** solving the preceding equations with $A$ as parameter is $4a_b^2$, since the same calculation holds for every nearby $A$. This is a nonzero bounded pivot for the missing equation.


## 5. Inverse and exact solution

We specify how [pressure-inverse.md](pressure-inverse.md) applies, including checks on the new row and on the uniform constants.

1. Use precisely the width norms (3),(4) there with $u=\delta^2$, adding absolute value for the scalar residual (6). In the reference solve replace the first-order bending $e$ by zero, the amplitude column by $-g(t-s)$ in the trace, and $p_*$ by $(\partial_\gamma\Lambda) T^{-1}(Tv_*+y\cdot z_*)$. The limiting fields are those of §4. The high-time energy proof is unchanged since $\|\Lambda\otimes y\|\le0.63$, and the bounded-time proof has the same positive lower bound for the large-$|j|$ forms up to a change of constants. For the finite modes solve first with $\delta A$ temporarily given. The $(1,1)$ radial equation now has prescribed $H(1)$ from (2) and no Robin output. It is uniquely solvable with the usual bound: the regular homogeneous solution is $r$, nonzero at the endpoint; equivalently the Dirichlet form has no kernel and is Fredholm. At $(-3,1)$ the $\gamma$ column pairs nontrivially by §3, and the normalization fixes the homogeneous component. Neither the forcing from $\delta A$ nor the other harmonics enter this compatibility equation. They can be solved afterwards. Thus for arbitrary data this gives an affine solution in $\delta A$ and the derivative in §4 determines it from the scalar row, with a bounded inverse. The scalar functional on arbitrary variations is bounded as shown next.

2. For the exact differential use (7)–(10) of pressure-inverse.md with $P/\delta$ in the profile column. There is a factor $\delta$ on the variation of the phase term in the cosine series, since the unscaled variation of $(U,Z)$ is $\delta(\mathcal R(t)\delta Y,\delta Z_1)$ here. Formula (6) of pressure-collar.md then bounds the error by $C\delta$ in the boundary norm. The bulk estimates of §4 in the inverse proof remain valid with smallness measured by $\rho=\delta+|\mathfrak y-\mathfrak y_*|_{80,w}$. In particular $g_{ij}-I_{ij}$, $\mu$, $b-Jy$ and $P$ have size $O(\delta)$, and the terms already multiplied by $u$ such as the time tilt satisfy the same $u W_*\le\sqrt u$ bound. For the drift of the divergence equation one uses $W_*\le N$ on $z$, and the mean bounds there. An $O(\delta)$ coefficient in place of $O(u)$ is sufficient. The small difference from the reference profile column follows by (7) here. The projections discarding a single real Fourier coefficient and adding the two normalization rows are bounded on these same widths.

3. To check the scalar row on the completed spaces, write its average numerator as $\mathcal N(\delta,\mathfrak y)$, with smooth amplitude factors included. It vanishes at $\delta=0$ identically in the unknowns. All quantities after factoring the indicated geometric scalings are smooth in $\delta$ with bounded derivatives on a common fixed low neighborhood. In particular $\mathcal N/\delta=\int_0^1\partial_\delta\mathcal N(v\delta,\mathfrak y)\,dv$. Its derivative in variations of the scaled unknowns is bounded in absolute value by
\[
 C\big(\|(\delta Y,\delta Z_1)\|_b+|\delta A|+|\delta\gamma|\big). \tag{10}
\]
Indeed variation of $D$ introduces at most a single $s$ or $t$ derivative of the boundary variation, which can be integrated by parts against smooth factors on the torus. Variation of $\chi$ has the bound (6) of pressure-collar.md. The same estimates hold for one or two parameter derivatives of the factors, since this only differentiates bounded smooth coefficients, with the same orders of tangential derivatives. The volume integral derivative is bounded by the corresponding bulk $L^2$ norm **plus** boundary norm and profile variation. To see this, after pulling back the volume, its integrand uses only $(U,Z)$, their first derivatives, and $S$ (a time mean of a first-derivative expression). Move time averages to the other factor and integrate by parts in the Cartesian disk and time; the only surface terms use undifferentiated variations at $r=1$. All remaining coefficients are bounded with bounded first derivatives. This proof also bounds the difference of these functionals from the limiting one by $C\rho$ times the same norms, via the product rule or a further parameter or coefficient differentiation. The limits of the divided expressions use at most two parameter derivatives. The ordinary unweighted integrals suffice for absolute values, hence also for a scalar datum on the whole strip. Recovering the variations by (7),(10) and the mean equations of the inverse proof gives these norms directly from its (3) and the added data. Thus the whole derivative, including the new scalar, is inverted on the current width by the same geometric series.

4. For ordinary derivatives the curl operator in (13) of pressure-inverse.md has bound $0.63+C\rho$ in time $L^2$, and $\sqrt2\,(0.63+C\rho)<1$ for sufficiently small $\rho$. Thus the annular inversion and interior absorption both hold. The other new terms are scalar controls with smooth coefficient columns, already bounded in §5.1 above, and do not enter the leading differential operators. In the comparison of boundary traces the equation for the tangential component still comes from the second bulk equation, with the same invertible $T$ on the mean-free difference. Omitting a scalar trace projection causes no change: the weak normal trace in the reference solve is still the trace of the solenoidal or prescribed-divergence solution, with its $(1,1)$ coefficient given by normalization instead. All the differentiated estimates consequently give (11) of that proof with the same derivative allowances. The chain rule estimates (14) also hold since the integral formulas use at most the previously counted orders in space. Parameter differentiation of the regular scaled formulas does not increase spatial order.

5. Apply the iteration of §6 of pressure-inverse.md starting at the limiting scaled solution of §4 here and with $N_0=\delta^{-1/1200}$; the initial error at each fixed order is $O(\delta)$. All inequalities (14)–(15) and the high-order recurrence there apply with this replacement, since the inverse constants are uniform and the number of scalar controls and equations is fixed. This produces a smooth exact solution on the closed disk with a remaining angular strip, $O(\delta)$ close in $C^4$ in the scaled unknowns. In particular $A$ stays nonzero, and §2 restores the missing trace exactly. Continue (1) through the circle by [pressure-collar.md](pressure-collar.md) §3, with the mean targets of §1 here.

## 6. Physical verification

The embedding, pressure and marking arguments of pressure.md §4 apply with $O(\delta)$ closeness. In detail, the physical azimuth satisfies $m(\phi-\tau)=O(u\delta)$ with the same bound on label derivatives and has positive $\tau$ derivative for $\phi$ itself. In any fixed physical azimuth slice the scaled meridional map, rotated back by $m\phi$, differs from the identity in $C^1$ by $O(\delta)$. This gives injectivity on the disk and then on an extended collar by compactness. The bounded planar and axial metric formulas ensure $h>0$, $e^\mu>0$, and $S=r^2/2+O(\delta)$ in $C^2$. Its strictly convex minimum gives one nondegenerate magnetic axis, and slightly extending the selected sublevel gives the final solid torus. The exact field and pressure of (2) of pressure.md satisfy the equations through this entire domain, and $a'>0$ ensures $\nabla p\ne0$ on every regular torus. The linking calculation is unchanged because the relative sections are uniformly close after rotation, so $\iota=m$ and (5) is in the stated preferred marking.

For the field-only symmetry test the stress wave is especially helpful. Any infinitesimal Euclidean symmetry must preserve $p$ (differentiate the force and use its critical point), hence preserves the selected torus. The discrete symmetry of order $m>2$ again leaves only the vertical rotation as a possible continuous group. Under this rotation each orbit on a surface of revolution in $R>0$ goes once around the preferred longitude with zero meridional degree. To see the marking directly, its planar circle at fixed meridional position has zero linking with the circular critical axis, also invariant under the same rotations. But a regular level of (5) has components of homology $(2m,1)$ up to sign since its phase is primitive. A rotation preserving the field preserves its strength on each orbit, contradicting that homology at a regular point. Thus the field itself is non-axisymmetric.

This branch has active pressure and transverse QH simultaneously. The use of one action circle through every label forces zero shear. No derivative of QS transverse to the selected leaf is used.

