# Two transverse degrees suffice

**CLAIM, internally checked.** In the [angular filling setting of X165](../X165/REVIEW.md#scope-and-evidence), given a circular core with zero Hessian of the canonical primitive, **$B$ and the regular punctured label in $C^{16}$ suffice for actual local rotation**. The [pointwise proof](rotation.md) gives a separate version with a higher count. Here a short curve of critical points replaces the second differentiated calculation at one point.

The mechanism is that period and strain estimates leave a single complex amplitude in a high transverse derivative of the departure. The pressure equations determine its gradient. Crossing those three gradient rows controls the shear derivative when shear is large, and a corrected trace derivative even when shear is tiny. In the latter case one can follow the critical curve until the slope vanishes. Its Hessian would still have rank two there.

## 1. One derivative in reserve

Use [orbit.md](orbit.md) through (O7), with $m=10$. The reductions and support selection are [§1 of the pointwise proof](rotation.md#1-inputs-and-choice-of-orbit) with this $m$. Thus we may assume no rotational shell in the tube. Write $X=N$, $Y=L$, $e=N+iL$, $P=g+ih=-i e\Psi/b$, $\lambda=e\cdot\nabla_e B$, $s=d+|\nabla^2\Psi|$, $d=|\nabla\Psi|$. Use $s$ only for the pointwise size. At critical points $DH=0$ equivalently $g=0$. The selected sequence has $0<d=o(s)$, $|\nabla J|/s\to\infty$ and $M_m>0$ for the fitted rotation. Here $J$ is the scalar averaged current and $M_j$ the $L^2$ norm of the transverse variation array through $j$.

For the next estimates consider **any** sequence of critical orbits with $0<d=o(s)$ and $M_m>0$ tending to the core. Put $a=\max|\lambda|$ on one orbit. Then $0<a\le Cs$ by the gain at $m$ in [orbit.md](orbit.md#consequences). We need only
$$
 M_{m-1}\le C a^2 M_m,\qquad |\lambda|\asymp a .
 \tag{S1}
$$
For the latter, $\|j^2(K-R_*)\|_\infty\le C M_3\le C a^2 M_m$ by (O3) and the first inequality. This bounds the oscillation of $\lambda$ by $O(a^2)$ by rigid covariance. We also have $\|j^5(K-R_*)\|_\infty\le C s^2$ and $\|j^8(K-R_*)\|_\infty\le C s$ by (O3), (O5) at orders up to ten.

Use the following **two-degree version** of [the amplitude calculation](amplitude.md). Equation (A1) holds for $m=10$ with $S_0,S_1$ rows on $\mathcal Y_{m-1}$, and we need just one derivative of the coefficients. To verify it, start at degree $m$ with (55), using (57) to discard its lift modulo these rows. Thus the two width rows for degrees $m,m+1$ are the first two rows of the table in [amplitude.md](amplitude.md#three-types-and-one-functional). For (52) at $m+1$ use (A3) with widths $3,4$ in degree $m-1=9$. For (53) at index $m$ use widths $2,2$ in degree $m-2=8$ since only $u_{m+1}$ enters at top degree. For (52) at $m$ the same widths suffice. Use $3,4$ on $v_m$ and on its differentiated equation. The first solve now consists of just (52) at $m$, giving $U_m$ a smooth multiple of $\lambda V_m$ modulo the lower rows. Equations (A4), (A5) and the factorization of $S$ follow unchanged, with this larger class of lower rows. All coefficients of $\omega$ use at most **one** plane coefficient derivative beyond the unprolonged rows. In particular they are natural functions of the background through order at most seven, as counted below.

## 2. Crossing the gradient rows

At some point of each such orbit, by harmonic dominance in (O6) and (S1),
$$
  t=|\chi|>0,\qquad |\mathcal Y_m|\le C t,\qquad
                           |\mathcal Y_{m-1}|\le C a^2 t.
$$
Indeed integrate $|\mathcal Y_m|^2+a^{-4}|\mathcal Y_{m-1}|^2$ and compare with the integral of $|\chi|^2$. Use
$$
      \lambda^2 d\chi=\omega\chi+S,\quad
      \omega=B_*e^\flat+\lambda\beta,\quad
      S=e^\flat S_0+\lambda S_1,\quad
      A_*=\beta(K)\to 1/2,\qquad B_*\to-1/4.
$$
At the chosen point
$$
   |S|\le C a^2 t,\quad |dS|\le Ct,\qquad
   |S(K)|\le C s a^2 t,\quad |\iota_K dS|\le C s t .        \tag{S2}
$$
For the last bound, $S(K)=P S_0+\lambda S_1(K)$ gives $|d(S(K))|\le C(a^2+s)t$. Equation (O2) gives $|\mathcal L_K S|\le C(a^2+s)t$ by acting on its lower array. Also $K\lambda=O(s^2)$ and $\mathcal L_K\omega=O(s)$ by the fitted bounds and covariance, as in (R4) but with no additional derivative.

Apply the exterior derivative to the gradient equation, multiply by $\lambda^2$ and substitute for $\lambda^2 d\chi$. This gives
$$
  2\lambda\,d\lambda\wedge\omega-\lambda^2 d\omega
  =\big(\lambda^2 dS-\omega\wedge S-2\lambda\,d\lambda\wedge S\big)/\chi .
                                                                  \tag{S3}
$$
The right side is $O(a^2)$, and its contraction with $K$ is $O(s a^2)$ by (S2) and $\omega(K)=O(s)$. There are two consequences.

1. Evaluate on $N,L$. Since $d\omega$ and $d\lambda$ are bounded and $\omega=B_*e^\flat+O(a)$, we get $|e\lambda|\le Ca$.
2. Suppose $|\lambda|\ge c_0 s$ with $c_0>0$ fixed. Contract (S3) with $K$, divide by $\lambda^2$, and use $\iota_K d\omega=\mathcal L_K\omega-d(\omega(K))$. Since $|dP|\le Cs$,
   $$
     \left(2\frac{\omega(K)}{\lambda}-A_*\right)d\lambda=O_{c_0}(s).
   $$
   The scalar multiplier is $A_*+2B_*P/\lambda\to 1/2$. Thus $|\nabla\lambda|\le C_{c_0}s$.

The fitted estimate through five makes the oscillations of $e\lambda$, $\lambda$ and of $\nabla\lambda$ in rotating slots $O(s^2)$ on the orbit. For example $R_*\lambda$ is a row on $j^2(K-R_*)$ by rigid covariance, and the corresponding statement for its gradient uses one more derivative. We have proved, at **every** point of the indicated sequences,
$$
 |e\lambda|\le C s,\qquad
 |\lambda|\ge c_0 s\quad\Longrightarrow\quad
                  |\nabla\lambda|\le C_{c_0} s .             \tag{S4}
$$
For the second assertion one can decrease $c_0$ by a fixed factor when passing around the orbit. All sequence estimates mean uniform bounds sufficiently near the core for sufficiently small $d/s$. Equivalently unbounded ratios would admit a violating sequence, with subsequences in one of the two cases of (O7).

The selected sequence must therefore have $|\lambda|=o(s)$, by $|\nabla J|\le C(s+|\nabla\lambda|)$ from [X154 (73)–(75)](../X154/flat.md#transverse-derivative-facts). We will exclude any such sequence at critical points.

## 3. A corrected trace and the critical curve

Write $\mu=(K\cdot T)/|K|^2$, and put
$$
                    Q=A J-2\,\operatorname{Im}\lambda/\mu.
$$
At critical points with $d>0$, $YJ=0$. Indeed $d\Psi$ annihilates $Y$, so the regular label differential does too, and $YH=0$ then gives $YF=0$. Use the affine current law (43). For the transverse cubic $\nabla^3\Psi$ write $a_3,b_3,c_3,d_3$ for its entries in the order $NNN,NNL,NLL,LLL$. The first-derivative formulas of [X154 (74)](../X154/flat.md#transverse-derivative-facts) give
$$
 \begin{split}
 X\lambda &= i\mu(a_3-c_3+2i b_3)+O(s),\quad
 Y\lambda = i\mu(b_3-d_3+2i c_3)+O(s),\\
 A XJ &=a_3+c_3+O(s),\qquad A YJ=b_3+d_3+O(s).
 \end{split}
$$
Thus (S4) gives $a_3-3c_3=O(s)$, $3b_3-d_3=O(s)$. Since $b_3+d_3=O(s)$ as well, we obtain
$$
                            |X Q|+|Y Q|\le C s .              \tag{S5}
$$
This combination matters when $XJ$ itself is large.

If $d+|\lambda|\le\delta s$ for sufficiently small fixed $\delta$ and $s>0$, the transverse Hessian is within $O(\delta s+s^2)$ of a scalar matrix with scalar comparable in modulus to $s$. Indeed (73) measures the traceless part and longitudinal slots cost $O(d)$. As in (O7), $|k|\gtrsim s$. In particular $Y(DH)=ck\ne0$ at critical points there, and $|X(DH)|\le Cs$ by $DH=-cg/q$ and $|\nabla P|\le Cs$. The critical set is a smooth surface there. On its part where $d>0$, the points with $M_m>0$ are dense. Otherwise $M_m$ vanishes on a relatively open piece. Flowing by $K$ preserves both criticality and the vanishing condition, since shifting the fit in time preserves the four zero harmonics. Alternatively use a small cross-section and its fitted orbits. The sheet is transverse to $B$ since $qD(DH)=-hY(DH)\ne0$. The same argument as in [the shell reduction](rotation.md#1-inputs-and-choice-of-orbit) gives a rotational shell. Hence in this region we can use (S4)–(S5) even if a particular fitted variation vanishes. For a sequence one may approximate each point with errors $o(s)$ in the displayed quantities and preserve $d>0$.

Suppose $P_i$ are critical with $s_i>0$, $d_i>0$, $d_i+|\lambda_i|=o(s_i)$, tending to the core. Define $\ell_i=Q(P_i)/2$. By (44)–(45), (73), and the fitted estimates,
$$
    |\ell_i|\asymp s_i,\qquad
              \nabla^2_\perp\Psi(P_i)=\ell_i I+o(s_i).
$$
On $DH=0$ follow the bounded vector field
$$
                       Z_c=X-\frac{X(DH)}{Y(DH)}Y .
$$
It is tangent to this surface. Use either sign of time. Continue while
$$
   s_i/2<s<2s_i,\quad 0<d,\quad d+|\lambda|<\delta s .
$$
For each fixed large $C_0$ consider time of absolute value at most $C_0 d_i/s_i=o(1)$ in this region. We show that none of the stopping conditions can occur.

* Since $|\nabla^2\Psi|\le 2s_i$, $d=O(d_i)=o(s_i)$ throughout. By (S5), $Q=2\ell_i+o(s_i)$.
* Also $|\lambda|=o(s_i)$ throughout. For any sufficiently small fixed $\epsilon>0$, a rise from $\epsilon s_i$ to $2\epsilon s_i$ would require a positive time bounded away from zero, by the second part of (S4) with $c_0=\epsilon/2$ on that segment and the uniform speed bound. This applies to each fixed $\epsilon$.
* It follows that $\nabla^2_\perp\Psi=\ell_i I+o(s_i)$ and the longitudinal slots are $o(s_i)$. Hence $s/s_i\to1$ uniformly. At an endpoint with $d=0$ this Hessian is impossible. On the core it is zero. Off the core $\Psi$ is locally a function of a regular label, so its Hessian at a zero gradient has rank at most one.

These bounds apply up to any first exit by continuity. The curve remains in the tube because its length tends to zero. For each fixed $i$ the denominator stays bounded away from zero on the indicated segment, so ordinary continuation gives the full time on both sides.

Finally, on this curve $|X\Psi|=d$, and
$$
           Z_c(X\Psi)=\nabla^2\Psi(Z_c,X)+O(d)=\ell_i+o(s_i).
$$
Choose the time direction decreasing $|X\Psi|$ and $C_0$ larger than twice a uniform upper bound for $s_i/|\ell_i|$. Then the signed slope must cross zero, the contradiction just obtained. This excludes the selected sequence. The known-side continuation for $A\ne0$ now gives $K=R$ near the core.

## 4. Count for the two-degree proof

Use $B,p\in C^{16}$ and the $C^{16}$ regular label. Thus $K,A\in C^{14}$ and $\Psi\in C^{15}$ by [X165 fields §2](../X165/fields.md#2-the-core-strength-is-constant-even-in-the-literal-c1-version). The induction [X154 (80)–(83)](../X154/circle.md) through twelve uses at most $C^{15}$ fields and $C^{14}$ action by [X165 singular §2](../X165/singular.md#2-the-zero-hessian-proof-to-use). We need no further core jets.

For the background count charge a derivative of order $i$ on $B,p$ as $i$, on $K,A$ as $i+1$. The leading coefficients of (49) have cost at most one, since the frame and $c$ use only first derivatives of $B,p$. The zero-order coefficients have cost at most two, including $\nabla K$ in the defect. Thus the unprolonged plane rows cost at most six by the same product rule as [the longer ledger](rotation.md#4-derivative-ledger). In detail, after $i$ applications of $D$ to the last divergence of (49), a term with $j$ derivatives on the variation uses coefficients of cost at most $2+i-j$. Replacing $D$ on a differentiated variation by the transports preserves this count at the next step, and eliminating the derivative of the trace in (52)–(53) with (79) fits it. The reduced plane rows have order at most three. Eliminating longitudinal slots in them needs at most two derivatives of the first-order system. Hence the coefficient bound six remains sufficient. The two-degree construction uses at most one more derivative for $\omega$, so $j^8(K-R_*)$ suffices to control $\mathcal L_K\omega$.

For the full lower rows at degree at most eleven, (53) takes at most eight plane slots beyond cost six, (52) at most nine beyond cost five, (51) at most nine beyond cost four for the order-two rows and ten beyond cost two for the divergences. One more spatial derivative for (S3) raises the maximum to fifteen. This uses $K,A$ through fourteen and $B,p$ through fifteen. The raw variation count is at most $5+8+1=14$ for (53), $4+9+1=14$ for (52), and lower for the others. The variations are at least $C^{14}$. The trace transports in (O7) are used through $j=10$ and their first line through $j+1=11$. For $Y E_{11}$ one only needs the first divergence and $\Delta u$ at order twelve, since the top $Yz_{12}$ is a multiple of $Xu_{12}$ and $\Delta u_{12}$ is lower. No order-twelve use of (52)–(53) is required. Means through order eleven, the strain kernel and the fit are within these counts.

The selection and magnetic-time argument use the same low orders as [§1](rotation.md#1-inputs-and-choice-of-orbit). Equations (73)–(75) use only the first derivatives shown above, with the fitted estimate through five. The curve uses one more derivative of $DH$ for local existence. Regular continuation uses $r=9$. As before, $r=64$ suffices including the circle step and $r=520$ including the regular $A=0$ joins by the reviewed X165 inputs.
