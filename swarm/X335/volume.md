# A fixed-volume form for computation

This is a variant of the [two series](series.md) with the same core, pressure and mechanism. In the first formula the label $s$ is a coordinate. Here it is an unknown function of volume coordinate $v$ and line label $\alpha$. This removes a large apparent motion of the field near the Kepler solution. At zero pressure gradient on that solution the physical field is unchanged by an arbitrary change of flux label along the closed lines. A numerical subtraction at fixed label can then obscure a much smaller true change of the field.

Use [the notation of the proof](series_proof.md), except that $v$ is now the independent radial variable and $H=1$. Seek
$$
 s=v+u(v,\alpha),\quad h=u_v,\quad a=u_\alpha,\quad
 X_v=Y=n+E\gamma,\quad B=b(s)T,\quad p=p(s).
$$
All surface quantities are computed at fixed $v$. Define
$$
 {\cal P}w=\mathcal I(w-\bar w_2 L/\bar L_2),\qquad
 \eta=\mathcal P(-K),\quad \xi=\mathcal P(-S e_1),\qquad
 J_0\gamma=(\gamma_2,-\gamma_1)^t.
$$
The equations are
$$
 \begin{aligned}
 \gamma&=\eta+\zeta(1+h)\xi+a{\cal P}(\beta e_1\gamma_2+\zeta S J_0\gamma),\\
 0&=D+(\beta+\zeta Q)(1+h)-a\zeta\,\overline{V^t J_0\gamma}.
 \end{aligned}                                                    \tag{V}
$$
In this formula $\beta=b'/b,\zeta=p'/b^2$ are evaluated at $s$. All shifts have mean zero. The first equation is a geometric series in the linear operator multiplied by $a$. Equivalently include it directly in coefficient matching.

To check (V), the tangential constraint is now $[T,U]=(\zeta+\beta g_{11})a$. The two other bracket equations require $[T,Y]=(\zeta+\beta g_{11})(1+h)$ and $[U,Y]=\beta((1+h)g_{21}-a T\cdot Y)+C$ with $C$ independent of $t$. Substituting $Y=n+E\gamma$ and using the tangential constraint gives
$$
 \gamma_t=-K-(1+h)(\beta e_1+\zeta S e_1)-C L+
                      a(\beta e_1\gamma_2+\zeta S J_0\gamma).
$$
Eliminate $C$ by the second mean, then take the primitive and the first mean. This gives exactly (V), using $\bar\gamma=0$. With a discrepancy $R=[T,U]-(\zeta+\beta g_{11})a$, the three components of $d\mathfrak b$ from the proof are
$$
 b(\zeta a+R),\qquad -b(\zeta(1+h)+\gamma_2 R),\qquad b(-C+\gamma_1 R).
$$
Because $b\zeta\,ds$ is exact, $bR$ satisfies the same homogeneous transport as in that proof. Thus the initial constraint propagates, and divergence and force hold.

## The same two-series theorem in this gauge

The reference data $X_0,\zeta,\beta$ are those of (1). They are analytic in $v$ on a neighbourhood of zero. Indeed on a smaller interval where the cutoff is one, complexify the radial variable in the integral equation starting at zero. Use the same strip estimate as in §4 of the proof with endpoint on each radial complex ray and a fixed strip loss proportional to the distance from zero. The contraction is uniform on a disk, and the iterates are holomorphic there in the smaller strip. Real uniqueness by the same estimate identifies the continuation. Thus composing the profiles with $s=v+u$ is analytic on a small ball of (N).

Here and in this section all unmarked linear operators are taken on the reference at $v$. Let $P=\zeta A$, $\gamma_0=\eta+\zeta\xi$ and
$$
 W_0=E\mathcal P(\beta e_1\gamma_{0,2}+\zeta S J_0\gamma_0),\qquad
 C_v u=L_0(Pu)+\zeta' A u+W_0 u_\alpha-P' u .
$$
Here $C_v$ names an operator, with the subscript distinguishing the volume gauge. Set $X=X_0+y$, $y=P u+z$. Writing $f$ for the nonlinear remainder of $n+E\gamma$ and $q$ for that of the right side of the zero equation in (V), we get
$$
       z'=L_0 z+C_v u+f,\qquad Fh=-\ell z+\nu u+q,\qquad u'=h.         \tag{10}
$$
In detail the two linear parts subtracted in forming $f,q$ are
$$
 L_0y+P h+\zeta'A u+W_0 u_\alpha,\qquad
 -\ell y-Fh+(\beta'+\zeta'Q)u.
$$
The mean multiplying $a$ in (V) is zero on the reference by oddness. The coefficient of $u$ after replacing $y$ in the second expression is $\nu$ by (5) in [constants](constants.md).

In (10) the squared rates at the join are the same as in §5 of the proof. To see this, $C_v$ at mode zero is $-\zeta Z$, the opposite of the old $C$ at mode zero. Its coefficient of $ik$ plus that of the old $C$ equals
$$
 W_0+\partial_U[X_0'](G+\zeta A).
$$
This vector is a linear combination of $T,U$ with coefficients independent of $t$. Indeed the second summand is tangent by determinant variation. Write it as $E q_0$. Under the column variation by $X_0'$, the derivative of $-D-\zeta Q$ vanishes by reflection, while that of $[T,U]$ is $\zeta+\beta g_{11}$. Differentiating the bracket formula of §1 of the proof **including** the constraint term gives
$$
      (q_0)_t=-\beta e_1\gamma_{0,2}-\zeta S J_0\gamma_0+c L
$$
for a constant $c$. This proves the assertion by taking zero-mean primitives. The row $\ell_0$ kills both constant tangent shifts by phase invariance. The coefficient of $ik$ in $\ell$ also kills them when $D=0$, by the constant basis change in §2 of [constants](constants.md). Therefore $(-\ell C_v)_k=(\ell C)_k$ at zero for every $k$.

For a coefficient recursion use (2)–(3) of [series](series.md) with $s$ replaced by $v$ in the independent variable, $C$ by $C_v$, the row $\ell$ by $-\ell$ (also in $J$), the same $\nu$, and with $y,f,q$ as just defined. The pair is now $x=(Nu/r,-\ell z/F)$. For clarity choose an integer $m\ge1$ and use only harmonics in $m\mathbb Z$. Prescribe
$$
          u(b_+,\alpha)-\overline{u(b_+,\cdot)}^{\,\alpha}
                =U_b \cos(m\alpha)                                  \tag{11}
$$
where the bar with superscript $\alpha$ is the line-label average. This choice replaces the positive terminal projection in (2). For $k\ne0$, first form the Green term $g_k=\mathcal K[\cdots]_k$ there, then use
$$
 x_k^+=g_k+e^{\lambda_k(\tau-\tau_+)}
       \binom{1}{\lambda_k/N}
         \left(\frac{N U_b}{2r(b_+)}\,\mathbf 1_{|k|=m}
                         -(g_k)_1(\tau_+)\right).
$$
At zero frequency retain just the Green term. Equation (11) also explains the boundary choice in the code.

All estimates in §§6–7 of the proof hold unchanged with $\lambda_m/2<\sigma<\lambda_m$. Indeed $u_\alpha$ still costs at most one angular derivative of $u$, and the geometric inverse in (V) is bounded in the algebra on a small ball since it is multiplied by $u_\alpha$. The new Green correction has the same bound as $g_k$ by the endpoint weight inequality. Thus the series has radius at least two in the auxiliary variable for small inputs. At the selected mode in §8 the scalar positive terminal datum is now $N U_b/(2r(b_+))-a_-(\tau_+)$. The local estimate (12) for the negative component, applied at the endpoint, bounds $a_-$ by $C\sqrt{b_+}|a_+|+O_+(U_b^2)$. This gives the same positive lower bound up to a constant and hence the same estimate for $u/(r a_+)$ with limit $1/N$ at this mode. Formula (13) controls $z$ as before.

An actual flux leaf has $s$ constant. Invert $s=v+u$ at each line label, possible since $1+h>0$. On a common interval
$$
        X(v(s,\alpha),t,\alpha)=X_0(s,t,\alpha)-G(s)u(s,\alpha)
                                    +z(s,t,\alpha)+O_+(U_b^2 W(s)^2).
$$
To justify the substitution, $u=O_+(|U_b|rW)$, $u_v=O_+(|U_b| W)$ and $z_v=O_+(|U_b| rW)$ on a smaller angular strip. Throughout the displacement the weight ratios are bounded since $(\log W)'=O_+(1/r)$ and the displacement is at most twice $|u(s,\alpha)|$ by the inverse derivative bound. These estimates also hold after a $t$ derivative. The leading waveform coefficient thus changes sign and its factor $1/2$ becomes $1/N$. The nonvanishing conclusion of §8 still holds. Take the domain up to any positive constant $s$ below $\min_\alpha s(b_+,\alpha)$. All geometric conclusions of §9 apply. This proof asserts no numerical lower bound on $b_+$ or $U_b$.
