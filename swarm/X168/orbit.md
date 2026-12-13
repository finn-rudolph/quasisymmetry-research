# Descent on one fitted orbit

**CLAIM, internally checked.** This is the first part of [the local rotation proof](rotation.md). The numerical derivative budget is there. We use [X154, (2)–(7)](../X154/continuation.md#1-the-two-variations) and the transverse identities [X154, (48)–(59)](../X154/flat_frame.md) with [the quartic correction §3](../X154/zero_hessian.md#3-which-transverse-coefficients-must-agree-with-the-circular-model). Equation numbers without a letter refer to X154. We do **not** assume (39).

## Notation and inputs

Use unit core radius and field strength, with $B$ in the direction of the period-$2\pi$ action $K$ there. Write $H=p+F/2$, $D=B\cdot\nabla$, $b=|B|$, $T=B/b$, $X=N$ the Frenet normal, $Y=L=T\times N$, $c=|\nabla H-(TH)T|$. Both $b,c$ stay positive. Put
$$
 q=A/F,\quad K=qB+gN+hL,\quad P=g+ih,\quad e=N+iL,\quad
 \lambda=e\cdot\nabla_e B,\qquad k=N\cdot\nabla_L B+b\tau ,
$$
where $A=B\cdot K$, $\tau$ is the Frenet torsion and contractions extend complex bilinearly. In particular
$$
 cg=-q DH,\qquad P=-i e\Psi/b,\qquad
 d=|\nabla\Psi|,\qquad s=d+|\nabla^2\Psi|.
$$
Use $s$ for this size only. On one orbit take $s,d$ at the initial point. Their values anywhere on it are comparable by invariance of $\Psi$ and bounded first and second flow derivatives, including for inverse times.

For the orbit through a point near the core fit a rigid unit rotation $R_*$ by killing the two real first harmonics of each radial and vertical component of $W=K-R_*$. The fit is [X154's four-variable implicit function theorem](../X154/cylindrical.md#the-defect-and-the-reference-rotation). The two horizontal displacements of the rotation line and its two tilts give the four independent harmonics at the core. Take $R_*$ **fixed** for every spatial differentiation. Put
$$
 U=\frac{B\cdot R_*}{A}K-R_*,\quad V=[R_*,B]=[B,W],
 \quad Z=(u,z,v,w)=(UH,U\cdot L,V\cdot N,V\cdot L).
$$
Let $\mathcal Y_j$ collect the ordered transverse derivatives of $Z$ through order $j$ as in (49), and let $M_j=\|\mathcal Y_j\|_2$ with normalized Lebesgue measure in $K$ time on the orbit. Here and below all coefficient norms are positive norms. By (2), (49), the full $j$-jets of $U,V$ and of $Z$ are equivalent in norm to $\mathcal Y_j$. In fact $D(u,z)$ costs no derivative, and $D(v,w)=-(Xu,Yu)$ plus order zero. Commutators preserve the count. One may equally use rectangular Taylor polynomials on the transverse plane, since the change has bounded lower terms.

By the assumed finite core agreement and $R_*\to R$ we have $M_j=o(1)$ for the orders used. Indeed $[B,K-R]$ vanishes through the same order on the core since $B$ is tangent. The core agreement also gives rotational background jets there. Since the cubic of $\Psi$ vanishes by opposite rays, $\nabla\Psi=O(r_\perp^3)$ for distance $r_\perp$. The squeeze $|dA|+|dp|\le C|d\Psi|$ and
$$
 B=(AK+K\times\nabla\Psi)/|K|^2
$$
give agreement through order two with the toroidal vacuum field. We use no such agreement through order three.

Two consequences of the reviewed algebra matter for the order of this proof.

* Equations (51)–(59) with smooth lower rows hold before any quantitative comparison with a fitted rotation. They use (2)–(7), (49), bounded coefficients, and the nonzero limiting coefficient in (52). The latter, and the nonzero coefficient in (53) on the next lower harmonic, follow at a zero Hessian from [X154, §3](../X154/zero_hessian.md#3-which-transverse-coefficients-must-agree-with-the-circular-model), using the core jets just described. In particular for the degree-$j$ polynomial $u_j$ and $j\ge 7$,
  $$
    |u_j|\le C(|\lambda|\,|\mathcal Y_j|+|\mathcal Y_{j-1}|).
    \tag{O1}
  $$
  This is (59) before replacing $|\lambda|$ by $O(s)$. The elimination of the lift proportional to $\lambda u_j^+$ in (55) uses (57), an identity with a smooth lower row.
* In particular, commuting $K=qD+gX+hY$ through the array by (49) gives
  $$
    |K\mathcal Y_{j-1}|\le C\big(|\mathcal Y_{j-1}|+
         (|\lambda|+d)|\mathcal Y_j|\big).
    \tag{O2}
  $$
  A commutator here uses at most $j-1$ derivatives. Only $D(v,w)$ could cost the extra slot without $g,h$, and (O1) applies. The coefficients in this reduction are smooth. The same estimate on each derivative array applies to smooth linear rows of that order, allowing bounded derivatives of the coefficients.

## Recovery and means

Write $W=U+fK$. With $\Phi_t$ the $K$ flow and $\phi$ the fitted longitude,
$$
 K f=-\operatorname{div}U,\qquad \langle f K\phi+U\phi\rangle=0.
$$
The latter follows by winding once for each nearby starting point. The divergence is order zero in $U,V$ by (2). Integrate the first equation from the starting point to $t$ and use the second to determine the initial value, since $\langle K\phi\rangle=1$. Differentiating this integral in the starting point bounds $\|j^j f\|_\infty$ by $C M_j$ as in [X154 (17)](../X154/rank_one.md#periodicity-and-a-level-of-total-pressure). Here $j^i$ denotes the full ambient jet through degree $i$. Thus
$$
 \|j^j W\|_2\le C M_j,\qquad \|j^j W\|_\infty\le C M_{j+1},
 \tag{O3}
$$
the second by the circle Sobolev inequality.

Let $P_t^*$ denote the rigid flow of $R_*$. For every nearby starting point the mean of $(dP^*_{-t})W(\Phi_t)$ vanishes by integrating the time derivative of $P^*_{-t}\Phi_t$. A starting derivative along $B$ gives the same identity with $V+(\nabla B)W$ in the integrand, since $d\Phi_t B=B\circ\Phi_t$. Differentiate both identities through order $j$ in the starting point. The flow derivatives approach the rigid ones by the core agreement. Coefficients and frame jets in rotating slots approach constants in $t$ by the rotational core jets. Consequently the mean of each rotated derivative of $W$, then of $V$, through order $j$ is $o(M_j)$ by (O3). Projecting $W$ to $U$ along $K$ and taking the frame components gives
$$
                     |\langle\mathcal Y_j\rangle|=o(M_j).
                     \tag{O4}
$$
Here the error is relative, with no rate in $s$ needed. In particular no extra derivative of $W$ is charged for the means of $V$.

## Descent before any support selection

On **every** small orbit, for $7\le j\le m$ with $m$ fixed as in the main proof, we have
$$
                         M_{j-1}\le C_j s M_j.                \tag{O5}
$$
Suppose otherwise along a sequence, so $M_{j-1}>0$ and $s M_j=o(M_{j-1})$. Before division,
$$
                  \|\lambda\|_\infty\le C(s+M_2).
$$
Indeed use the formula for $B$ above and (O3). Its direction differs from the fitted azimuth by $O(d+M_2)$, and the transverse block of the fitted skew matrix in that plane has this size as well. The term from differentiation of $1/|K|^2$ has a transverse factor $O(d)$, and the $dA$ term is bounded by the squeeze. Thus $\|\lambda\|_\infty M_j=o(M_{j-1})$, since $M_2\le M_{j-1}$ and $M_j=o(1)$.

Divide the variations, including $W$, by $M_{j-1}$. Keep the original coefficients and frame. By (O1)–(O2) the lower array through $j-1$ is bounded in $H^1$ in orbit time and $u_j$ is bounded in $L^2$. Pass to strong $L^2$ limits for the lower array and a weak limit for $u_j$. All lower ambient jets of $W$ through $j-1$ are bounded in $L^2$ by (O3), and admit weak limits. In rotating cylindrical coordinates angular slots on these limits are time derivatives in distributions. Indeed along the orbit the difference between $K$ and the fitted $\partial_\phi$ costs $\|W_{\rm original}\|_\infty M_j/M_{j-1}=o(1)$ even when the next derivative is used. The same statement follows for $Z$. Equivalently one may commute $D$ through the transverse slots in (49) and use $qD=K-gX-hY$, with the final drift bounded by $C d M_j/M_{j-1}=o(1)$.

Here are details excluding a limiting kernel, to specify exactly the role of strain. The one-form
$$
 \eta=(\mathcal L_W g_{\rm Euc})(B,\cdot)
$$
annihilates $B$ and satisfies $\mathcal L_B\eta=0$ by [X154 (80)](../X154/circle.md#setup) and continuity, also after division. Hence $\mathcal L_K\eta=\mathcal L_{K-qB}\eta$ exactly. The vector $K-qB=\nabla\Psi\times B/F$ is $O(d)$ with first derivatives $O(s)$ and bounded higher derivatives. In every nonzero angular mode the limiting jets of $\eta$ through degree three vanish. To see this, use the identity in rotating cylindrical coordinates, taking successive meridional derivatives of orders zero to three. On the left $K$ tends in jets to $\partial_\phi$ with constant coordinate components. On the right the top and next terms have small coefficients multiplying bounded normalized jets (at most five on $W$). All others use strictly lower jets of $\eta$ with limiting angle-independent coefficients. Induct in the derivative order and invert the nonzero time mode. This uses transport of the strain, without setting the angular defect to zero.

For clarity, the limiting homogeneous strain and divergence equations kill the two meridional values as follows. Use the notation $(a,b_0,Z_0)$ for cylindrical components of the divided $W$ in a mode with $l=i n$, $n\ne0$. The two direction ratios of $B$ vanish through degree two and their cubic meridional jets are real and independent of angle. As in [X154 (26)–(27)](../X154/angular_jet.md#5-fourier-calculation-at-the-circle), with $\rho,y$ radial and vertical coordinates,
$$
 a_\rho=(1+l^2)a/\rho,\qquad a_y=l^2 Z_0/\rho,\qquad
 (Z_0)_y=-a_\rho,\qquad
 (Z_0)_\rho=(l^2+2)Z_0/\rho+C/l
$$
through degree two. Here $C$ is the curl expression in (26), zero through degree one. These use only the three meridional slots on the strain just obtained. Crossing the last two rows gives $2(1+l^2)a/\rho^2=C_y/l$ through degree one. At the core $(1+l^2)a=0$, so both diagonal transverse strains vanish. The half off-diagonal strain is $w_*=(1+l^2)Z_0$ there. Hence $C_{yy}$ is a real constant times $w_*$, only the cubic ratios times the value strains contributing. Differentiating the crossed row in $y$ gives $2l^2 w_*=C_{yy}/l$. The imaginary multiplier cannot cancel the nonzero real one, so $w_*=0$. This kills both values for $|n|>1$, and the fit kills them for $|n|=1$.

Thus $u,z$ vanish in value for each nonzero mode, and $v,w$ then vanish by (49). Suppose lower terms vanish through degree $a-1$ with $1\le a\le j-1$. Read $Dv,Dw$ at degree $a-1$ and the first divergence there. They give $u_a=0$, $z_a=\mathrm{const}\,\xi^a$ in transverse variables $\xi,\eta_0$ along $N,L$. At degree $a$ the first two transports give $v_a=0$, $w_a=l z_a$. The other two give
$$
            \partial_\xi u_{a+1}=0,\qquad
            \partial_{\eta_0} u_{a+1}=n^2 z_a .
$$
Crossing forces $z_a=0$. Indeed the surviving degree-$a$ equations are the circular (54), since lower terms are zero, $K-qB$ vanishes to first order at the core, and the last drift was controlled above. The last $u_j$ is only needed weakly. This is the limiting induction of [X154 zero Hessian §4](../X154/zero_hessian.md#4-bounded-fourier-frequencies-in-69). The zero mode is absent by (O4). This contradicts the strong limit of norm one, proving (O5).

In particular $M_6\le C s^2 M_8$, so $W$ through order five is $O(s^2)$ in supremum. The scalar defect $n_0=\langle\lambda_p\rangle-\lambda_p$, $\lambda_p=(\operatorname{curl}B)\cdot B/F$, has the same bound through order two. Indeed $R_*\lambda_p$ is a smooth linear row on $j^1V$ by rigid covariance, and $K\lambda_p=R_*\lambda_p+W\lambda_p$. Integrate the latter derivative to recover the centered scalar and differentiate the integral as in (O3). This proves all the fitted estimates needed for the support selection and for (73)–(75).

## A second descent at critical circles

Take a sequence satisfying
$$
                 g=0,\qquad d=o(s),\qquad s>0,
$$
and put $a=\max_{\rm orbit}|\lambda|$. The first condition holds on the whole orbit, since $K(DH)=0$. By the estimates just proved, the background estimates through first derivatives in [X154 flat frame](../X154/flat_frame.md#background-estimates) hold with $O(s^2)$ for the fitted error. In particular $a+\|k\|_\infty=O(s)$. For $7\le j\le m$ let $v_j^+$ be the positive harmonic coefficient of (55) for the real solution. We claim
$$
 M_j\le C\|v_j^+\|_2,\qquad
 M_j\le C a^2 M_{j+1}\quad (7\le j<m).
 \tag{O6}
$$
The first assertion also holds at $m$. Any change of $v_j^+$ by smooth lower rows is harmless by (O5).

First we remove the two real coefficients $E_j,W_j$ of (56). Both are needed, in agreement with [M184's kernel correction](../M184/REVIEW.md#errors-and-overstatements). We give the estimates to include arbitrarily small $k$. The trace transports [X154 (65)](../X154/flat_modes.md#2-the-real-streams-and-a-polynomial-frequency-bound) give
$$
 \begin{split}
 K E_j&=q W_j+o(1)|\mathcal Y_j|+O(|\mathcal Y_{j-1}|),\\
 K W_j&=(j+1)h k E_{j+1}
                   +o(1)|\mathcal Y_j|+O(|\mathcal Y_{j-1}|).
 \end{split}                                                   \tag{O7}
$$
In the first row the small coefficient is $O(s)$. Indeed $D E_j=W_j+O(s)|\mathcal Y_j|+O(|\mathcal Y_{j-1}|)$, $Y E_j=O(|\mathcal Y_j|)$, and $g=0$. For $D W_j$ the trace of the apparent extra derivative of $u$ reduces by (4), and the surviving top row tends to zero using (O1) and (54), as checked in [X154 zero Hessian §3](../X154/zero_hessian.md#3-which-transverse-coefficients-must-agree-with-the-circular-model). No comparison of higher jets with the vacuum field is used.

Pass to a subsequence on which either $a=o(s)$ or $a\gtrsim s$. In the first case the transverse Hessian is scalar up to $o(s)$ and $|k|\gtrsim s$ on the whole orbit. This follows directly from (73) with error $O(d+s^2)$ and the frame calculation following (77) in [X154 flat](../X154/flat.md#first-derivative-of-the-frequency). Explicitly the transverse block of $\nabla B$ is the quarter turn times the transverse Hessian times $(K\cdot T)/|K|^2$, modulo $O(d+s^2)$. Longitudinal Hessian slots cost $O(d)$ by $B\Psi=0$. Also $b\tau=O(d+s^2)$ by differentiating $N$ along $qB=K-hL$ and using the fitted estimate and rigid covariance of $N$. Then (59) gives $|k|^2 |E_{j+1}|\le C|\mathcal Y_j|$, so the first term of the second row of (O7) is $o(1)|\mathcal Y_j|$.

In the other case $|\lambda|\gtrsim s$ throughout, since its oscillation is $O(s^2)$ by (O3), (O5) and rotational covariance. We recall the weighted estimate of [X154 (67)](../X154/flat_modes.md#2-the-real-streams-and-a-polynomial-frequency-bound). Here $ck=Y(DH)$, and $Y$ projects to the same disk line $H=\mathrm{const}$ with speed bounded above and below. Thus $k$ either vanishes identically on this orbit or is comparable in modulus to its initial value $k_0$. In the latter case $b_*=Y(D^2H)/(2Y(DH))$ is real and constant along it, since both differentiated functions descend. Set $E=k_0 E_{j+1}$, $W'=k_0 W_{j+1}$. By (58)–(59) with $DH=0$,
$$
 \|W'+b_* E\|_2\le C M_j+Cs\|E\|_2.
$$
The first row of (O7) at $j+1$ gives
$$
 \|K E-q W'\|_2\le C M_j+Cs(\|E\|_2+\|W'\|_2).
$$
Indeed (55), (57), (59) give $|k_0| M_{j+1}\le C(s^{-1} M_j+\|E\|_2+\|W'\|_2)$. For the mean use the period argument (O4) with the following small refinement. The terms involving the **top** ambient jets at order $j+1$ use only the first variational matrix, the frame values and zero-order conversion matrices for $U,V$. These differ in rotating slots by $O(s^2)$ from constants by the fitted bound through five, commutation, and invariance. All remaining terms use at most $j$ derivatives of the variations, with bounded coefficients and bounded flow derivatives. Thus
$$
 |\langle E\rangle|\le C|k_0|\big(s^2 M_{j+1}+M_j\big).
$$
In particular we need no high-order version of (39) here. The operator $K+qb_*$ controls both $K$ and multiplication by $qb_*$ in $L^2$ by skewness since $q$ is constant on the orbit. Use Poincaré for $E$ modulo its mean, then the first inequality for $W'$, and absorb the small terms. This gives $\|k E_{j+1}\|_2\le C M_j$ also when $k_0=0$, where the product vanishes. This proof charges no inverse power of $k_0$.

Now (O4), (O5), (O7) and periodic integration give $\|W_j\|_2+\|E_j\|_2=o(M_j)$ in both cases. By (O1), $\|u_j\|_2=o(M_j)$. Equation (55) leaves just the conjugate harmonic pair of $v_j,w_j$, proving the first assertion of (O6).

For the gain of **two powers of the actual shear**, project (53) at index $j$ onto $\zeta^{j-2}$ with $\zeta=\xi+i\eta_0$. The only order $j+1$ input is $4c X S u_{j+1}$. The nonharmonic part of $u_{j+1}$ is a bounded row on $\mathcal Y_j$ by (51), and its contribution is $O(s)|\mathcal Y_j|$ because the transverse block of $\nabla B$ is $O(s)$. The harmonic part contributes at most $C|\lambda|\,|u_{j+1}|$ in coefficient norm. The order-$j$ row on the two surviving harmonics tends to $2j(j-1)v_j^+$ by (54) and [X154 zero Hessian §3](../X154/zero_hessian.md#3-which-transverse-coefficients-must-agree-with-the-circular-model). The conjugate gives no contribution in the limit. All other terms are $o(M_j)$ in $L^2$ by the preceding estimates. Thus (O1) at $j+1$ yields
$$
 M_j\le C a\|u_{j+1}\|_2+o(M_j)
       \le C a^2 M_{j+1}+o(M_j).
$$
This proves (O6), without dividing by the shear. The estimates apply also when an indicated norm vanishes, by the undivided inequalities.

## Consequences

If $M_m>0$, the shear cannot be identically zero provided $M_{m-1}>0$. Even if $M_{m-1}=0$, the same proof of the gain at $j=m$ applies, using the available $M_{m+1}$ and the first assertion at $m$. Thus $a>0$. By (O3), (O6) and the boundedness of $M_m$,
$$
 \|j^{m-3}W\|_\infty\le C M_{m-2}\le C a^4 M_m.
 \tag{O8}
$$
Consequently $|\lambda|\asymp a$ everywhere on this orbit. Indeed $R_*\lambda$ is a bounded row on the first jets of $V$ and the corresponding variation of $p$, since $\lambda$ is a natural scalar of first order and $R_*p=-Up$. Equivalently use $[B,W]=V$ to bound the latter jets by those of $W$. Thus $|K\lambda|\le C\|j^2 W\|_\infty=O(a^4)$ and the oscillation is $O(a^4)$. Nothing here assumes a power lower bound on $a$ in terms of $s$.
