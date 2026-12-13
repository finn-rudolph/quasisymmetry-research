# The low modes from a second-order pressure row

**CLAIM, internally checked.** This is a replacement for the limiting strain calculation at a zero-Hessian core. It uses two bounded variation jets and the third jet of the scalar $u$. It allows the first descent to start at order three. The extra pressure row kills the radial value and its vertical derivative kills the vertical value. The quartic correction in the latter test is purely imaginary after normalizing the vertical value.

Throughout the endpoint proof unlettered equation numbers refer to X154. Use [the initial period bounds](orbits.md#1-period-input), [the Cartesian identities (2)–(7)](../../X154/continuation.md#1-the-two-variations), [the transverse system (48)–(59)](../../X154/flat_frame.md), and the finite core input of [the theorem](theorem.md). Write $M_j=\|\mathcal Y_j\|_2$ with normalized measure in $K$ time, $s=|\nabla\Psi|+|\nabla^2\Psi|$, $d=|\nabla\Psi|$, and $W=K-R_*$ for the fitted rotation held fixed in spatial derivatives. The frame of the fit is used in every cylindrical calculation.

## 1. Statement and reduction

On every sufficiently small orbit,
$$
                        M_3\le Cs M_4,\qquad M_2\le Cs M_3 .   \tag{P1}
$$
Take these estimates in order. In the first proof use $t=s+M_3$, in the second $t=s$. In both, $\|j^2 W\|_\infty\le C t$ by the period recovery (E0), using the first conclusion in the second proof. Thus in the fitted cylindrical frame the following estimates hold at the orbit.
$$
 \begin{split}
   &S=B_\rho,\quad Z=B_y,\qquad
       |S|+|Z|+|\nabla S|+|\nabla Z|\le Ct,\\
   &B-B_0,\quad \nabla B-\nabla B_0,\quad
            C-C_0,\quad \nabla C-\nabla C_0=O(t) .
 \end{split}                                                   \tag{P2}
$$
Here $C=\nabla H=DB$, $B_0=A(Q)e_\phi/\rho$ with $A(Q)$ frozen at the point and $C_0=D_0 B_0$. The list in the second line means a bound on each entry. Use the background calculation of [X154](../../X154/flat_frame.md#background-estimates), with fitted error $O(t)$ through two slots. In particular $D^2 H=O(t)$ and $\nabla(D^2 H)=O(t)$ by
$qD^2 H=-(gX+hY)(DH)$, since $|\nabla(g,h,DH)|\le Ct$. Here $q=A/F$, $K=qB+gN+hL$. No rate for higher jets is needed.

If a bound fails at $j=4$ or $3$, take $M_{j-1}>0$, $s M_j=o(M_{j-1})$. Then $t M_j=o(M_{j-1})$ as well, since $M_4=o(1)$. For $j=3,4$,
$$
           |u_j|\le C(t|\mathcal Y_j|+|\mathcal Y_{j-1}|).     \tag{P3}
$$
Indeed (51) and (55) apply in these degrees. In (52) the positive and negative pure harmonic outputs are independent even at degree one. On $u_j^\pm$ the coefficients tend to nonzero limits by [X154's quartic calculation](../../X154/zero_hessian.md#3-which-transverse-coefficients-must-agree-with-the-circular-model). The real columns (58) are $O(t)$ by (P2), and the particular lifts in (55) are $O(t)$ directly. This argument does not separate the real columns from the harmonic ones.

Divide by $M_{j-1}$, keeping coefficients unchanged. By (49) and (P3) the arrays through order $j-1$ are bounded in $H^1$ on the orbit, hence compact in $L^2$. Keep a strong limit, and a weak limit of $u_j$. Angular slots are time derivatives in distributions because the meridional drift in $D$ costs $O(t M_j/M_{j-1})=o(1)$ in the last slot, and $K-\partial_\phi$ has the same bound. All lower background jets in the following calculation tend to constant coefficients in cylindrical slots. In particular the zero mode of the array is absent by (E0), and the fit kills the meridional values in modes $\pm1$.

## 2. Jets of the background at the core

Below $O_b$ on a scalar coefficient means that its transverse Taylor coefficients of degrees less than $b$ are zero on the core, using only the degrees available. The core is the unit circle $\rho=1,y=0$, with $K=\partial_\phi$ there and the field normalized to one. We use $K-\partial_\phi=O_5$, $d\Psi=O_3$ and agreement of $B$ with the vacuum model through degree two.

One useful additional observation is
$$
                 p-p_0,\quad A-1,\quad F-\rho^{-2}=O_5.      \tag{P4}
$$
Indeed the scalar averaged current $J$ is $O_2$ by the vacuum agreement. On a leaf its slope $J_1$ in $x=(1/F-1)/2$ is a secant of $J(x,0)$ between the two opposite intersections on the disk, so $J_1=o(1)$ by the mean value theorem. At nonzero speed (43) gives $J=-A'-A p'/F$, hence $p'=o(1)$ and $A'=o(1)$ for derivatives with respect to $\Psi$. Thus $dp,dA=o(r_\perp^3)$, also on zero leaves by continuity. The core values and four derivatives give the assertion, using $B=(AK+K\times\nabla\Psi)/|K|^2$ for $F$. Only vanishing of jets through four is meant for $A$.

It follows that $B_\phi=\rho^{-1}+O_5$, $S,Z=O_3$, and the latter have real, angle-independent Taylor coefficients through degree four by $[R,B]$ vanishing through four. The same calculation in $C=DB$ gives $C=-\rho^{-3} e_\rho+O_5$. For instance $D Z$ has no terms through degree four since the angular derivatives of those coefficients vanish, and $S,Z$ times their transverse derivatives start at degree five. These orders do not assume the quartic of $\Psi$ vanishes.

## 3. A pressure calculation in scalar cylindrical components

For this cylindrical calculation put
$$
        a=-\rho^3 u,\qquad f=U_y,\qquad
        v=\rho^2 V_\rho,\qquad w=\rho^2 V_y,\qquad
        P=\rho^2 D
$$
on scalars, and $\sigma=(a,f,v,w)$. These are smooth invertible changes of the variation coordinates. We have $U_\rho=a+O_5\sigma$, $U_\phi=O_3\sigma$, and
$$
             V_\phi=a/\rho^2-(S v+Z w)/\rho+O_4\sigma
$$
by $B\cdot V=-UF/2$. Products such as $O_b\sigma$ denote linear rows with coefficients of the indicated orders. In particular $P=\partial_\phi+\rho^2(S\partial_\rho+Z\partial_y)+O_5\partial_\phi$. From (2), (3), in scalar physical components,
$$
\begin{split}
 Pa&=v+\rho^2(S_\rho a+S_y f)+O_4\sigma,\\
 Pf&=w+\rho^2(Z_\rho a+Z_y f)+O_4\sigma,\\
 Pv&=\rho a_\rho-a-\rho^2(S_\rho v+S_y w)-2\rho Z w+O_4\sigma,\\
 Pw&=\rho a_y-\rho^2(Z_\rho v+Z_y w)+2\rho S w+O_4\sigma .
\end{split}                                                    \tag{P5}
$$
For example $D V_\rho=-u_\rho+2(B_\phi/\rho)V_\phi-S_\rho V_\rho-S_y V_y-(\partial_\phi S)V_\phi/\rho$. The $S v$ terms from $V_\phi$ and differentiation of $\rho^2$ cancel. In $Pa$ the $3\rho S a$ from $\rho^3$ cancels the corresponding term from $U(DH)$ in (3). Applying $P$ once more,
$$
 P^2 a=\mathcal V a-a-2\rho Z w+O_4\sigma,\qquad
               \mathcal V=\rho\partial_\rho+O_4\partial_\perp . \tag{P6}
$$
Here $\partial_\perp=(\partial_\rho,\partial_y)$. Indeed $P$ acting on $\rho^2(S_\rho,S_y)$ gives $O_4$ by rotationality through four, and the resulting terms on $v,w$ from $Pa,Pf$ cancel those in $Pv$.

We describe **an exact reduced second-order equation** before taking its value and its $y$ derivative. This avoids applying three transverse derivatives to the first-order system in a limit that has only two controlled slots on $v,w,f$.

Let $\Delta_p=\partial_\rho^2+\partial_y^2$. In (4), $\Delta u+2\operatorname{tr}(\nabla B\nabla V)=0$, eliminate $\partial_\phi$ using $P$ and the exact transports (P5), including the lower terms. This gives
$$
  \mathcal L a=\mathcal E,\qquad
       \mathcal L=\Delta_p+O_6\partial_\perp^2,\qquad
  \mathcal E=O_2(v,w,\partial_\perp v,\partial_\perp w)
                             +O_3(\sigma,\partial_\perp\sigma).
                                                               \tag{P7}
$$
In $O_6$ here the actual coefficient is quadratic in $S,Z$, and only its first few jets are needed. To verify the order and the special order-two entry, the pure circular contribution to $\Delta u$ after substitution is
$-\rho^{-3}\Delta_p a+4\rho^{-4}a_\rho-8\rho^{-5}a$. The last two terms cancel with $2\operatorname{tr}(\nabla B\nabla V)$, using
$-\rho^{-2}((V_\phi)_\rho+(\partial_\phi V_\rho-V_\phi)/\rho)$ for the circular part of the trace. In $\partial_\phi^2 a$ the drift terms not in $P^2 a$ start in degree three on the lower slots, the two-drift term giving the displayed principal change. For the trace the transverse block of $\nabla B$ starts in degree two and multiplies just derivatives of $v,w$ there. The two other degree-two changes come from differentiating $-(S v+Z w)/\rho$ and from the degree-two part in $Pv$, both on $v,w$. This proves (P7).

Apply $P^2$ to (P7). In
$$
 \mathcal L(P^2 a)+2[P,\mathcal L]\,(Pa)+[P,[P,\mathcal L]]a
                                                -P^2\mathcal E=0
$$
commute $\mathcal L$ past $\mathcal V$ in (P6), replace $\mathcal L a$ by $\mathcal E$, and use the transports again to remove longitudinal slots. The equation now has order at most two. Through transverse degree one its only terms are
$$
       2a_{\rho\rho}+\rho\,\partial_\rho\mathcal E
        -2(\Delta_p Z)w
        -2\{(\Delta_p S)v_\rho+(\Delta_p Z)v_y\}=0.             \tag{P8}
$$
Here $\rho$ may be replaced by one on the term of degree one. Indeed $[\mathcal L,\rho\partial_\rho]$ contributes $2\partial_\rho^2$, $[P,\mathcal L]$ through degree one is $-(\Delta_p S)\partial_\rho-(\Delta_p Z)\partial_y$, and the double commutator vanishes to this accuracy by rotationality. Applying $P$ to a coefficient in $\mathcal E$ preserves its order through the degrees needed, so $P^2\mathcal E$ gives nothing through degree one. Twice differentiating $O_4$ in (P6) also gives nothing there.

For passage to a limiting jet it is important that the **second-order coefficients on $f,v,w$** in this reduced equation are $O(t)$ at the approaching points. Here is a direct check, independent of the rates of the Taylor remainders at the core.

* In (P7) the first-order coefficients on $f,v,w$ are $O(t)$ by (P2), (2) and the change to the scalar components. The exact $P^2a$ is first order on $a$ alone and its order-zero coefficients on $f,v,w$ are $O(t)$ by (3), (P2) and $\nabla D^2 H=O(t)$. In this use of (3) the projection of $2DC$ on the transverse plane is $O(t)$, with the longitudinal component of $V$ determined by $-UF/(2b)$, as in (49).
* The principal coefficients of $[P,\mathcal L]$ are $O(t)$ since the first derivatives of the scalar components of $P$ agree with those of the frozen circular model to $O(t)$ and the principal adjustment in $\mathcal L$ is quadratic in $S,Z$. A longitudinal differentiation of $a$ reduces to a transverse drift on $a$ plus order zero. Thus the double commutator on $a$ contributes second derivatives only of $a$.
* In $P^2\mathcal E$ the coefficients of first derivatives of $f,v,w$ that can generate second derivatives on these components are the undifferentiated ones just bounded. One $P$ raises order only on $a$. Two acting on a slot of $a$ can raise order only on $a$ by (P6). The same bounds apply to $\mathcal V\mathcal E$.

All remaining coefficients used in the row and its first derivative have ordinary bounded jets. The equations are scalar versions of the two magnetic differentiations of (4). Directly, the exact transports use at most two background derivatives of $B,p$, and zero of $K$ in the Cartesian form. In (P7) use (3) for $P^2a$, with at most three derivatives of $B,p$. In forming (P8) at most two further derivatives fall on any coefficient, plus one for the final meridional slot. The top bound on $K$ is three since it first occurs undifferentiated in $DU$ and in coefficients of (P5). Use (3) rather than differentiating $DU$ to form (P6). This fits $B,p\in C^6$, $K\in C^4$. Thus (P8) can be read through degree one on the normalized jets. The only uncontrolled third derivatives in a $j=3$ test have coefficients $O(t)$ and tend to zero after multiplication.

## 4. The kernel

Use an angular mode with $l=i n\ne0$ in the limit. Equations (P5) hold through degree two with $P$ acting as $l$. Indeed $P$ has exactly the circular scalar coefficients through degree two, and the top drift has already been controlled. Eliminate $v,w$ from the last two equations using the first two. All the terms with first derivatives of $S,Z$ cancel, giving
$$
           a_\rho=(1+l^2)a/\rho,\qquad a_y=l^2 f/\rho          \tag{P9}
$$
through degree two. Equation (P8) at degree zero gives $a_{\rho\rho}=0$, hence $l^2(1+l^2)a=0$ at the core. For $|n|>1$ the radial value vanishes.

Suppose the vertical value in such a mode is nonzero and normalize it to one. At the core $a_\rho=0$, $a_y=l^2$, $f_y=-a_\rho=0$ by the first divergence in (54), and $f_\rho=l^2+2$ by crossing (P9). Thus the values and first derivatives of $a,f$ are real. Those of $v,w$ are purely imaginary by (P5). In the $y$ derivative of (P8), all terms other than $2a_{\rho\rho y}$ are then purely imaginary by (P7). But (P9) gives
$$
                     2a_{\rho\rho y}=2l^4(1+l^2)\ne0,
$$
a real contradiction. In $|n|=1$ the two values vanish by the fit. This kills $u,z$ in value and then $v,w$ by (49), now reverting to the frame notation.

The leading induction of [X154 zero Hessian §4](../../X154/zero_hessian.md#4-bounded-fourier-frequencies-in-69) applies through degree $j-1$. Once all lower terms vanish, the circular leading transports and divergence give $u_i=0$, $z_i=\mathrm{const}\,\xi^i$, $v_i=0$, $w_i=l z_i$ and then $\partial_\xi u_{i+1}=0$, $\partial_\eta u_{i+1}=n^2 z_i$. Crossing gives $z_i=0$ for $i\ge1$. Consequently all nonzero modes of the strong limit vanish, contradicting its unit norm. This proves (P1).

**Exact algebra check.** [The cylindrical recursion](../checks/kernel.py) starts with (4) using the physical derivative matrices. In the limiting orders it gives
$$
 \mathcal E=2\big(S_\rho v_\rho+S_y w_\rho+Z_\rho v_y+Z_y w_y+
                                             (Z_\rho-S_y)w\big)
                                  +O_3(\sigma,\partial_\perp\sigma)
$$
through coefficient degree two. With vertical value one the tested left side in the last step is exactly
$$
                2(1+l^2)\{l^4+l(S_{\rho yy}-Z_{yyy})\}.
$$
The [output](../checks/kernel.txt) uses ordinary monomial coefficients $S_{12}=S_{\rho yy}/2$, $Z_{03}=Z_{yyy}/6$. It checks the signs for a symbolic meridional Taylor input, setting the unused corrections of order five to $B_\phi$ to zero. The limiting and regularity arguments above are separate.
