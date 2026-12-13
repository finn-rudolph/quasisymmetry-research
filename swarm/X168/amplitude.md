# Three degrees give a scalar first-order equation

**CLAIM, internally checked.** This is the local algebra in [the rotation proof](rotation.md). Use the notation of [orbit.md](orbit.md), $m=16$ and $e^\flat=N^\flat+iL^\flat$. All identities act on the actual variations for a **fixed** rotation. The calculation adapts [X154's harmonic elimination](../X154/flat_dispersion.md) in three ways. It works on just degrees $m-1,m,m+1$, it needs a single functional killing two unwanted spaces, and it gives the full differential of an amplitude. There is no frequency parameter.

## The equation

There is a scalar complex linear differential expression $\chi$ in $Z$ of order $m$, equal to $v_m^+$ of (55) modulo smooth rows of order at most $m-1$, satisfying
$$
 \boxed{\lambda^2 d\chi=\omega\chi+S,\qquad
 \omega=B_* e^\flat+\lambda\beta,\qquad
 S=e^\flat S_0+\lambda S_1.}                                 \tag{A1}
$$
Here $S_0,S_1$ are scalar and one-form linear rows on $\mathcal Y_{m-2}$ with bounded coefficients and bounded derivatives through two. The scalar $B_*$ and one-form $\beta$ are smooth functions of finite jets of the background, equivariant under orientation-preserving rigid motions, with
$$
 B_*\longrightarrow -1/4,\qquad A_*:=\beta(K)\longrightarrow 1/2 .
 \tag{A2}
$$
Thus $\omega(K)=A_*\lambda+B_*P$. The rows multiplying the lower jets and their indicated coefficient derivatives have no inverse shear or inverse real-stream coefficient. In this file $S$ in (A1) denotes a one-form, distinct from the principal operator $M_{\perp\perp}:\partial^2$ in (51)–(53).

## Three types and one functional

Use Taylor polynomials with factorial denominators in the fixed plane $Q+\xi N(Q)+\eta L(Q)$ at the evaluation point $Q$. All degrees below are degrees in this plane. To read the differential equations there, first solve the four transports of (49) for derivatives of $(u,z,v,w)$ in the fixed longitudinal direction $T(Q)$ on a neighborhood. Their matrix there is invertible, since at $Q$ the derivatives $X,Y$ in the right sides are transverse. Substitute for the bounded number of longitudinal derivatives in the equations before prolonging in the fixed plane. This keeps differential order and the principal rows (51)–(53), as in [X154's plane reduction](../X154/flat_dispersion.md#why-the-two-signs-decouple-to-arbitrary-fixed-depth). In particular the top term in (53) acts on $u$ alone. In an order-$r$ equation read at degree $j-r$, a term with $r'\le r$ slots on the degree-$h$ input uses a coefficient of degree $j-h-r+r'\le j-h$.

Write $\zeta=\xi+i\eta$. For $l=\zeta,\bar\zeta,\xi$ say that a degree-$j$ contribution has width at most $b$ in that type if it is divisible by $l^{j-b}$. A constant derivative does not increase width, and a degree-$k$ multiplier costs at most $k$. A right inverse of $\partial_\eta$ adds no width on either complex type and at most one on the real type. For example integrate powers of $\zeta$ times a polynomial of degree $b$ by parts until the polynomial vanishes, and integrate $\xi^{j-a}\eta^a$ directly. A right inverse of $\Delta=4\partial_\zeta\partial_{\bar\zeta}$ costs one on a complex type and none on the real type. In the latter case integrate twice in $\xi$ and correct by iterating $-\partial_\xi^{-2}\partial_\eta^2$, which terminates. Each lift is a fixed linear operation on the separate source contribution. The remaining freedom is a kernel element. No uniqueness of a decomposition of a general polynomial into three types is needed.

For a degree $p$ output, to kill the negative type through width $b_-$ and the real type through width $b_0$, apply
$$
 \partial_\zeta^{b_-+1}\partial_\eta^{b_0+1}
 \partial_\xi^{p-b_--b_0-2},
 \qquad \partial_\zeta=(\partial_\xi-i\partial_\eta)/2,         \tag{A3}
$$
and normalize to take value one on $\zeta^p$. Here $p\ge b_-+b_0+2$. This kills the indicated powers because $\partial_\zeta\bar\zeta=\partial_\eta\xi=0$. It may see mixed terms of the positive type. We keep them.

Here is the complete width count modulo smooth rows on $\mathcal Y_{m-2}$. At $j=m-1$ use (55). The lift proportional to $\lambda u_{m-1}^+$ and its conjugate are already lower rows by (57). Thus the complex types each have width zero and the real type has width at most one. For $j=m,m+1$ solve (51) in the order $\Delta u_j$, $\partial_\eta z_j$, $\Delta v_j$, $\partial_\eta w_j$, retaining the terms from lower degrees. For the third solve use $d_j=c v_j+A_1 u_j+c k z_j$ in (51), moving known terms to the right. At each degree the free inputs are the two harmonic coefficients each of $u_j,v_j$ and the real integration constants for $z_j,w_j$ as in (55). The table entries are upper bounds (either complex width, real width).

| degree | sources from lower degrees | $u_j$ | $z_j$ | $v_j$ | $w_j$ |
|---|---|---|---|---|---|
| $m-1$ | — | $(0,0)$ | $(0,0)$ | $(0,0)$ | $(0,1)$ |
| $m$ | $(1,2)$ | $(2,2)$ | $(2,3)$ | $(3,3)$ | $(3,4)$ |
| $m+1$ | $(4,5)$ | $(5,5)$ | $(5,6)$ | $(6,6)$ | $(6,7)$ |

For example the last source bound is the maximum of $(3,4)+(1,1)$ and $(0,1)+(2,2)$. The inverse steps give the four entries to its right. All contributions can be carried separately according to the type of the free input from which they originated. In (52) at $m+1$ the worst bounds are $(6,7)$ in degree $m-1=15$. For (53) at index $m$ they are $(5,5)$ in degree $m-2=14$, since only $u_{m+1}$ enters at the top. At the lower degrees $m,m-1$ the bounds $(3,4)$ suffice even at the least output degree $m-3=13$. Hence (A3) exists for each of these equations. Use widths $(6,7)$ also for the functional $\Pi_m$ on degree $m$, and put
$$
                             \chi(Q)=\Pi_m v_m(Q).
$$
This agrees with $v_m^+$ modulo lower rows by (55), (57). The functional is fixed in numerical plane coordinates, with the plane moving in the frame.

## The nonzero diagonal and the last two eliminations

Keep just the rows from (A3). Write $U_j,V_j$ for the positive **free** scalar coefficients added when solving (51), as distinguished from the vector fields $U,V$. Particular solutions from the same degree may be taken as in (55), so the $v$ component of the lift is proportional to $\lambda U_j$. Below, equalities modulo rows on $\mathcal Y_{m-2}$ are denoted by $\equiv$.

Take (52) at $m-1,m$ and (53) at index $m-1$. They solve for
$$
                 U_{m-1},\quad V_{m-1},\quad U_m
$$
with $V_m$ as data. Indeed no opposite or real input survives. At the unit core, in the order (52) at $m-1$, (53) at index $m-1$, (52) at $m$, these rows are triangular with diagonal
$$
             2(m-1)(m-2),\qquad 2(m-1)(m-2),\qquad 2m(m-1).
$$
These are exactly the two checked coefficients after (54), with [X154's zero-Hessian reading](../X154/zero_hessian.md#3-which-transverse-coefficients-must-agree-with-the-circular-model). For (53) the top coefficient on $u_m$ vanishes at the core, and after $U_{m-1}=0$ the surviving positive input there is the harmonic pair from $V_{m-1}$. This does not assume higher background jets equal to the vacuum model. In (52) the pure $V_j$ column is $-4c j(j-1)\lambda$ as in (59). Mixed positive terms from the same degree can alter the $U_j$ column only by a multiple of $\lambda$, or occur in a strictly lower degree input. In (53) the only top variable is from $u$. It follows that the inverse is smooth, and all three solved coefficients are smooth multiples of $\lambda V_m$ modulo the discarded rows. By the same reasoning $\chi\equiv (1+O(\lambda))V_m$ with a smooth multiplier equal to one at the core, so we can use $\chi$ as the datum.

Let $U'=U_{m+1}, V'=V_{m+1}$. Now take (53) at index $m$ and (52) at $m+1$. They give
$$
          \lambda U'\equiv a_0\chi,\qquad
          \lambda V'\equiv a_1 U'+a_2\chi,\qquad
          a_0\to-\frac{1}{2(m+1)},\quad a_1\to\frac12.       \tag{A4}
$$
In the first row the top coefficient is $4c(m+1)m(m-1)\lambda$, and the limiting next coefficient is $2m(m-1)$. In the second the top two coefficients on $V',U'$ are $-4c(m+1)m\lambda$ and one tending to $2(m+1)m$. All other inputs in these rows reduce to smooth multiples of $\chi$ by the three solves. This establishes (A4) without any division by $\lambda$.

## All directions of the gradient

For a vector $t$ at $Q$, differentiate the definition of $\chi$ in the base point. This gives $\Pi_m$ applied to the degree-$m$ term of
$$
      (t+\xi\nabla_t N+\eta\nabla_t L)\cdot
      \nabla v(Q+\xi N+\eta L).
$$
The moving-slot correction has coefficient degree one and hence fits the same width rule. After longitudinal elimination, the constant top operator is the transverse derivative in the $N,L$ components of $t$, together with $-(B\cdot t/F)X$ on $u$ by (49). All terms meet the $(6,7)$ bound in degree $m$. Consequently for $\alpha=B^\flat/F$ and smooth one-forms $\gamma_1,\gamma_2$,
$$
 d\chi\equiv(m+1)(-\alpha U'+e^\flat V')
                +\gamma_1\lambda U'+\gamma_2\chi.             \tag{A5}
$$
The $\lambda U'$ term comes from the particular lift in (55). Multiply (A5) by $\lambda^2$ and insert (A4). The coefficient on $\chi$ is
$$
 B_*=(m+1)(a_1 a_0+\lambda a_2),\quad
 \beta=-(m+1)a_0\alpha+\lambda(\gamma_1 a_0+\gamma_2),
 \qquad \omega=B_*e^\flat+\lambda\beta .
$$
Since $\alpha(K)=q\to1$ this proves (A2). The only lower row that can enter without a factor $\lambda$ is the one from $\lambda U'$ in the substitution for $\lambda^2 V'$, and it multiplies $e^\flat$. This proves the asserted structure of $S$.

The whole construction uses Euclidean derivatives, the oriented frame, and fixed numerical linear maps in that frame. In particular $\omega$ has rigid covariance with no dependence on the fitted rotation. Only the coefficients from the three displayed degrees enter $\omega$, so at most two coefficient derivatives beyond the unprolonged plane equations enter it. The longer prolongations contribute to the discarded rows, which were retained as exact lower-order linear expressions throughout.
