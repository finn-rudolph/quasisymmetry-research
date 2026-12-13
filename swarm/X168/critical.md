# The descent at degree four

**CLAIM, internally checked.** This is the orbit lemma for [the degree-four proof](four.md). We need only the first five jets of the fitted variation. Use [orbit.md](orbit.md) for notation, the period identities and (O5)–(O7), [X154 (48)–(59)](../X154/flat_frame.md), [the zero-Hessian calculation](../X154/zero_hessian.md#3-which-transverse-coefficients-must-agree-with-the-circular-model) and [X154 (65)–(67)](../X154/flat_modes.md#2-the-real-streams-and-a-polynomial-frequency-bound). The order count is in [four.md](four.md). All norms below are on a single period. In particular $M_j=\|\mathcal Y_j\|_2$, with the rotation $R_*$ fixed in every derivative. To avoid confusion, $W=K-R_*$ is a vector while $W_j$ for $j\ge3$ denotes the second scalar trace (56).

The main estimate on critical orbits $g=0$, $0<d=o(s)$, $M_4>0$ approaching the core is
$$
 \begin{split}
 &0<a:=\max|\lambda|\le Cs,\qquad |\lambda|\asymp a,\qquad
                     M_4\le C a^2 M_5,\\
 &M_4\le C\|v_4^+\|_2,\qquad
       M_3+\|k(E_4,W_4)\|_2\le C s a M_4 .                  \tag{T1}
 \end{split}
$$
In particular the last estimate is effective even when $a$ is much smaller than $s$.

## 1. Preliminary estimates and degrees

For clarity we specify the start of each estimate in [orbit.md](orbit.md).

* The period argument (O3) applies through order five, the means (O4) through order four. In fact
  $$
        |\langle\mathcal Y_4\rangle|\le C M_3 .               \tag{T2}
  $$
  Indeed the top terms of the fourth derivatives of the two period integrals use only the first variational matrix, the rigid rotation matrix and the values of $\nabla B$. By (O3), $j^2 W$ is bounded in supremum by $C M_3$, so the first variational matrix is within $C M_3$ of the rigid one and $\nabla B$ is constant in rotating slots to $O(M_3)$ by rigid covariance and $[R_*,B]=[B,W]$. All terms with fewer variation derivatives have norm $O(M_3)$ by (O3). Thus the rotated top means cost $O(M_3 M_4+M_3)$. The same holds for projection to $U$, change of frame and the top transverse slots, since their zero-order matrices vary in rotating slots by $O(M_3)$ as well. For $N$ use $R_*H=-u$. In particular (T2) holds for the two traces.
* Use (O5) at five by [six §2](six.md#2-descent-through-degree-five). This gives $M_4\le CsM_5$ and $j^2W=O(s)$ in supremum. Hence $|\lambda|+|k|+|M_{\perp\perp}|\le Cs$, where $M_{\perp\perp}$ is the transverse block of $\nabla B$. The argument of [five §1](five.md#1-orbit-estimates-one-step-lower) gives (O5) at four. That argument needs only the preceding $O(s)$ for its start. In particular the bound on $Y(D^2H)$ follows from $qD^2H=-gX(DH)-hY(DH)$ and $|\nabla(g,h,DH)|=O(s)$.
* For $i=3,4$, (O2) gives $\|\mathcal Y_i\|_\infty\le C(M_i+sM_{i+1})$, using the bound for $u_4$ from (52) as in [five §1](five.md#1-orbit-estimates-one-step-lower). Use the recovery of $f$ in $W=U+fK$ from (O3). Thus
  $$
   \|j^3W\|_\infty\le Cs^2,\qquad \|j^4W\|_\infty\le Cs .
                                                               \tag{T3}
  $$
  In particular the selection (45) and all background estimates through first derivatives in [X154 (73)–(75)](../X154/flat.md#transverse-derivative-facts) have the required fitted precision. Here $R_*\lambda$ uses the first jet of $V$ and of $u$, and $R_*k$ uses at most one further derivative. The centered defect through order two costs at most $C M_3$ by integrating $K\lambda_p$ as in (O5).

Now apply (O7) and (O6) at **four**. The upper index of (O1) and of the first row of (O7) required here is five. The weighted estimate (67) in the case $a\gtrsim s$ uses (59) at five, including both real coefficients, and the mean of $E_5$. For that mean only the top-coefficient argument preceding (T2) is needed at order five, giving $C(s^2 M_5+M_4)$ with bounded fifth derivatives of the flow. The small-shear case has $|k|\gtrsim s$ throughout. The quadratic output in (53) at index four has distinct harmonic columns, as required for the gain in (O6). This gives all of (T1) except the last estimate. For comparability use $|K\lambda|\le C M_3\le C M_4\le C a^2 M_5$.

## 2. The real traces at four

Write $\equiv$ for equality modulo smooth rows on $\mathcal Y_3$. Equations (55) and (57) still hold at four. The latter uses the two independent linear harmonic outputs of (53) at index three. In the quadratic output of (52) the $\xi\eta$ column is harmonic. Taking the Laplacian still detects the $\xi^2$ column. Thus (58) and the harmonic part give
$$
  2ck W_4+R E_4\equiv0,\qquad
  U_4\equiv b_1\lambda V_4+b_2 k^2 E_4,\qquad
  \lambda U_4\equiv0.                                       \tag{T4}
$$
Here $U_4,V_4$ are positive harmonic coefficients of $u_4,v_4$ and $b_1,b_2$ are smooth bounded scalars. We use no estimate of $k^2 E_4$ from this single quadratic. In particular
$$
       \|u_4\|_2\le C(M_3+a M_4+\|k^2E_4\|_2).               \tag{T5}
$$

Put $Q_j=k(E_j,W_j)$. We claim
$$
 \begin{array}{ll}
 a\gtrsim s:\ &\|(E_4,W_4)\|_2\le C(M_3+s M_4),\quad
                       \|Q_5\|_2\le C M_4,\\
 a=o(s):\ &\|Q_4\|_2\le C(M_3+s^2 a M_4),\quad
                       \|Q_5\|_2\le C M_4/s .
 \end{array}                                                 \tag{T6}
$$
These two cases suffice after passing to subsequences. For $Q_5$ use (67) with its simultaneous $W_5$ estimate in the first case, and (59) at five with $|k|\gtrsim s$, $|R|\le Cs$ in the second.

In the first case the $o(1)|\mathcal Y_4|$ error of the second line of (O7) can be bounded by $Cs|\mathcal Y_4|+C|\mathcal Y_3|$. Indeed in $D W_4$ the extra derivative of $u$ is traced. By (79) its order-four contribution uses $u_4$ with bounded coefficients and the other inputs with $O(s)$ coefficients. The longitudinal parts of commutators cost at most $u_4$ at that order, the transverse ones have $O(s)$ coefficients, and in $Dw$ the zero-order coefficients on $v,w$ are $O(s)$ by the exact transports before (79). Use $|u_4|\le Cs|\mathcal Y_4|+C|\mathcal Y_3|$ from (52). The $h k E_5$ term in $K W_4$ costs $O(d M_4)$ in norm. Hence (T2), Poincaré first for $W_4$ and then for $E_4$, and (O7) give the assertion.

In the second case we need a sharper first line of (O7). Namely,
$$
  |K E_4-q W_4|
    \le C|\mathcal Y_3|+Cs\big(|u_4|+a|\mathcal Y_4|+|E_4|+|W_4|\big).
                                                               \tag{T7}
$$
For $D E_4$ the transverse commutators act only on $z_4$, and the transport contributes $W_4$ plus $O(s)$ on $u_4,z_4$. By (55) these are allowed. In $Y E_4$ use the first divergence in (49) to replace $Yz$ and commute slots. The order-four terms on $u,z$ are allowed since $|h|\le Cs$. The zero-order row $C_3 Z$ in that divergence is acted on at the top by $X^2\Delta_0$ with $\Delta_0=X^2+Y^2$, which kills the pure harmonics of $v_4,w_4$. The remaining term is the trace of $u_5$ with three extra derivatives. In (79) the braces on either harmonic pair of $v_4,w_4$ give the shear of that sign. The lift in (55) is already a lower row by (57). This proves (T7).

At criticality $R=Y(D^2H)+O(s)|k|$. Put $b_*=Y(D^2H)/(2Y(DH))$, a real constant on the orbit by the disk projection used in (67). Here it is bounded since $Y(DH)=ck$ and $|k|\gtrsim s$. By (T4),
$$
                  \|W_4+b_* E_4\|_2\le C M_3/s+Cs\|E_4\|_2 .
$$
Use (T5), (T7), (T2), and skewness of $K$ against the real constant $q b_*$. Controlling $K E_4$ and then $E_4$ modulo its mean gives, upon absorption,
$$
           \|(E_4,W_4)\|_2\le C(M_3/s+s a M_4).
$$
This proves (T6) and also
$$
       \|Q_4\|_2\le C(M_3+s a M_4),\qquad
                     \|u_4\|_2\le C(M_3+a M_4)               \tag{T8}
$$
in both cases.

## 3. Descent from four to three

Suppose $s a M_4=o(M_3)$, $M_3>0$. Then (T6)–(T8), $d=o(s)$ and (55) give
$$
       d\big(\|u_4\|_2+\|z_4\|_2+\|(E_4,W_4)\|_2\big)=o(M_3).
                                                               \tag{T9}
$$
The whole $d M_4$ need not be small. Two cancellations allow the strain limit anyway.

1. In the fitted cylindrical components let $W_\perp=(W_\rho,W_y)$. Then $d\|j^4 W_\perp\|_2=o(M_3)$. Indeed $U$ uses $u,z$ alone, whose fourth derivatives with a longitudinal slot reduce to lower order by (49). The order-four derivative of $f$ in $fK$ costs $C M_4$ but is multiplied in meridional components by $O(\|W\|_\infty)=O(M_3)$.
2. Also $d\|j^3 n_0\|_\infty=o(M_3)$, with $n_0=J-\lambda_p$, $\lambda_p=B\cdot\operatorname{curl} B/F$. In $K\lambda_p=R_*\lambda_p+W\lambda_p$ the only possible fourth variation derivative after three slots comes from $B\cdot\operatorname{curl}V/F$. A longitudinal slot reduces at the top to $u_4$ by (49). For the purely transverse slots the symbol is a multiple of $X w_4-Y v_4$. This kills **both** harmonic pairs $(1,\pm i)\zeta_\pm^4$. Apply (55), (57), (T9) and integrate the centered scalar as in (O3). The terms through two derivatives of $n_0$ have the previous $C M_{i+1}$ bounds at derivative $i$, and its value is $O(d M_2)$ by $B n_0=0$. Thus $\|j^3(n_0\,d\Psi)\|_\infty=o(M_3)$ by $\nabla^3\Psi=o(1)$.

Divide the variations by $M_3$. Through order two the array is compact in $L^2$ by (49) and circle Sobolev, since the third slots are bounded in $L^2$. Use weak limits for third slots. Apply [the limiting strain test](orbit.md#descent-before-any-support-selection) through three meridional slots, in the form detailed in [five §1](five.md#1-orbit-estimates-one-step-lower). In fact all occurrences of fourth derivatives in the right sides $T_1,T_2$ and the double-ratio expression of [X154 (26)–(27)](../X154/angular_jet.md#5-fourier-calculation-at-the-circle) are on $W_\perp$, with at least one factor $O(d+M_1)$. They vanish in the normalized limit by item 1 and $M_4=o(1)$. The angular fourth derivatives are read in distributions, with the error from replacing $\partial_\phi$ by $K$ bounded before normalization by $C M_1 M_4=o(M_3)$. Item 2 disposes of the defect. Thus the cubic correction remains a real constant times the off-diagonal strain divided by $i n$, just as in (27). All nonzero-mode values vanish by that test and the fit. The induction of (O5) through degree two now applies using the bounded third jet of $u$. The zero mode is absent by (O4), so strong convergence gives $M_2=o(M_3)$.

Finally the trace argument is available at degree three in this limit. In (52) at three the output is linear. The positive and negative harmonic coefficients on $u_3$ are still independent. The real contributions are $O(s)|\mathcal Y_3|$ by (58), and the harmonic lifts in (55) are $O(s)|\mathcal Y_3|$ directly, without (57) at three. Thus $\|u_3\|_2=o(M_3)$. For (O7) at three the second line now has an $o(M_3)$ error in norm, by (79) as above. For $Y W_3$ use (55), (57) at four. The term $h k E_4$ costs $o(M_3)$ by (T9). The means are $o(M_3)$ by (O4), so both real coefficients are $o(M_3)$ in norm. This leaves only the two conjugate harmonics carrying $M_3$.

Project (53) at index three onto the positive linear harmonic. The coefficient on $v_3^+$ tends to $2\cdot3\cdot2$ by (54) and the zero-Hessian calculation. The order-four term on $u_4$ costs $C a\|u_4\|_2+CsM_3$ by splitting off the Laplacian lift. Consequently
$$
              M_3\le C a\|u_4\|_2+o(M_3)
                    \le C a^2 M_4+o(M_3)=o(M_3),
$$
a contradiction. This proves $M_3\le C s a M_4$. With (T8) this completes (T1).
