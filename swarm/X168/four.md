# Degree four and a $C^7$ sufficient order

**CLAIM, internally checked.** Under [X165's finite angular conventions](../X165/REVIEW.md#scope-and-evidence), **$r=7$ suffices for actual rotation near a zero-Hessian core**, including the circle test at that rank. The [simpler $C^9$ proof](nine.md) and [the $C^8$ variant](five.md) are independent of this sharpening.

The point of this option is to allow the two signs of a harmonic to overlap in the pressure calculation. The angular equation makes the signs asymptotically orthogonal in the integral on a fitted orbit. Thus the crossed gradient equations separate them even when a polynomial projector cannot. This costs one elementary integration by parts.

Use [rotation §1](rotation.md#1-inputs-and-choice-of-orbit) for the reductions and [short §§2–3](short.md#2-crossing-the-gradient-rows) for the background contradiction, with $m=4$ throughout. The [orbit lemma](critical.md) gives (T1)–(T3) and (T6). Thus on any sequence of critical orbits, $0<d=o(s)$, $M_4>0$, put
$$
  a=\max|\lambda|,\quad M=M_4,\qquad Q_j=k(E_j,W_j).
$$
In particular $0<a\le Cs$, $|\lambda|\asymp a$, $M\le C a^2 M_5$, $M_3+\|Q_4\|_2\le Cs a M$. As in the other proofs $e=N+iL$, $P=e^\flat(K)$, $|P|=d/b$, and $K$ is the time derivative on the orbit. Only the rotations being fitted, never their dependence on the orbit, enter any derivative below.

## 1. With the conjugate retained

Use [the rectangular plane and numerical projectors](amplitude.md#three-types-and-one-functional), the width calculation in [six §1](six.md#1-the-two-degrees-are-six-and-seven), and the real-column calculation in [five §2](five.md#2-precise-form-of-the-extra-real-contributions). We detail the changes, in particular every term from the other sign which can survive. Normalize each operator in the table to give one on the positive pure power of the corresponding degree, $\zeta=\xi+i\eta$.

| row | output degree | operator up to normalization |
|---|---:|---|
| (53) at index four | 2 | $\partial_\zeta\partial_\eta$ |
| (52) at five | 3 | $\partial_\zeta\partial_\eta^2$ |
| $\chi$ and its gradient | 4 | $\partial_\zeta^2\partial_\eta^2$ |

Define $\chi$ by the last projector on $v_4$. Thus $\chi$ differs from $v_4^+$ by a smooth row on $\mathcal Y_3$, and $\|\chi\|_2\asymp M$, $\langle\chi\rangle=o(M)$. These follow from (55), (57) at four, (T1), and the mean calculation (T2) applied in rectangular slots.

Use congruences modulo smooth rows on $\mathcal Y_3$. At degree four (T4) gives
$$
       U_4\equiv b_1\lambda\chi+b_2 k^2 E_4,\qquad
                      \lambda U_4\equiv0 .
$$
The negative coefficient is the conjugate. The lift in $v_4,w_4$ is therefore lower. The real inputs of (55) remain (D2). The extra harmonic input from $k^2 E_4$ can be kept throughout as a residual with smooth coefficients. No small multiplier is ever inverted in forming a row. The four solves in (51) at degree five have the same widths as in six §1, with this convention on the extra input. For the harmonic of either sign from degree four, the widths of $u_5,z_5,v_5,w_5$ are $1,1,2,2$, respectively. Width one in $u_5$ and width two in $v_5,w_5$ carry the shear of that sign. For the real inputs the widths are $1,2,2,3$, with the factors explained in five §2. All these are upper bounds obtained by carrying each source separately.

Write $U',V'$ for the free positive inputs of $u_5,v_5$. The exact three projected equations have the form
$$
 \begin{split}
 \lambda U' &=a_0\chi+\bar\lambda a'_0\bar\chi+R_0,\\
 \lambda V' &=a_1U'+a_2\chi+a'_2\bar\chi+R_1,\\
 d\chi &=5(-\alpha U'+e^\flat V')+
          \gamma_1\lambda U'+\gamma_2\chi+
          \bar\lambda\gamma'_2\bar\chi+R_2 ,
 \qquad \alpha=B^\flat/F .                                  \tag{L1}
 \end{split}
$$
Primes on the lower-case coefficients distinguish the opposite sign. Here $a_0\to-1/10$, $a_1\to1/2$, $a'_2=o(1)$, and
$$
              |a'_0|\le C(|e\lambda|+s)                     \tag{L2}
$$
at the critical orbits. The $R_i$ are smooth rows on $\mathcal Y_3,Q_4$. The coefficient on $Q_4$ in $R_0$ is $O(s)$. All other coefficients and first derivatives in (L1) are bounded. Here and in what follows an exact row is formed on a neighborhood before using a bound on its coefficients.

To verify these assertions, the diagonal terms and limits are those of (A4)–(A5). The particular lift from $U'$ can alter the coefficient on $U'$ in (52) by a smooth multiple of $\lambda$. The real columns obey the following rules, which use only the first relation of (T4) for $R E_4$.

* In (53) the width-one real contribution from $u_5$ carries $k E_4$ and a factor from $M_{\perp\perp}=O(s)$. The only other such term comes from $X^2 w_4$, with $O(s)$ coefficient as in five §2. That calculation uses $Kk=O(s^2)$, available from (T3). The extra $k^2 E_4$ is allowed in $R_0$ as well.
* In (52) at five the free real constant and linear-in-$\eta$ columns vanish under the projector. The surviving terms of real width at least two carry $k E_4,k W_4$. Indeed the width-two combination from $z_5,v_5$ has multiplier $R$ on an $E_4$ input, replaced by $-2ck W_4$ via (T4). The $X^2 w_5$ coefficient is $2ck$, the real width-three term in $w_5$ already carries $k E_4$, and linear coefficient variations can reach width two only from the $k E_4$ term of $w_4$.
* The gradient sees the real width two of $v_5$, which carries $k E_4$. The moving slots satisfy the same width bound.

Here is the check for the opposite sign.

1. The first projector kills all pure negative outputs. In (53), acting on the mixed width-one term of $u_5$ can keep width one only by differentiating just the negative factors. This supplies $\bar\lambda$ from $S=M_{\perp\perp}:\partial^2$, times the $\bar\lambda\bar\chi$ already in the mixed input. The second-order row at degree four has constant coefficients there, so it gives pure powers. The remaining term is the linear variation of the third-order coefficient on the pure negative $u_4$. In the projected plane the transverse frame is orthonormal through first order. Consequently at the negative covector $(1,-i)$ the principal symbol $4c X S$ is $4c\bar\lambda$ times a smooth scalar equal to one at the center, modulo terms vanishing through first order. Indeed the two projected derivative slots on that covector are a common scalar times $(1,-i)$ to this accuracy. The mixed output keeps the $\zeta$ coefficient of the linear variation, hence uses $\partial_\zeta\bar\lambda=\overline{e\lambda}/2$. Other differentiated factors cost $O(s)$. Multiplication by the negative $U_4$ gives (L2) and the allowed residual. The free negative $u_5$ is killed.
2. In (52) the free negative $V'$ and the pure negative parts from $U'$ are killed. The negative lift of (55) from $\bar U'$ carries $\bar\lambda\bar U'$. To keep width one the derivatives avoid its positive factor, so the pair has multiplier $-4c\bar\lambda$ apart from numerical derivative factors. Substitute the conjugate of the first line of (L1), leaving an $O(a)$ multiplier, with bounded derivatives, on the resulting terms. Of the degree-four negative input, all mixed terms of $u_5,z_5$ from it vanish in the core limit since $u_4,z_4$ in that type carry $\bar\lambda$, and the first-derivative braces of (79) on the pair carry $\bar\lambda$. A lower term of the first divergence acting on the pure pair can give width zero in $z_5$, killed by the projector. For $v_5,w_5$ the coefficient of the order-two row on the pair tends to zero, including $Q_N,Q_L$ of (52). The linear variation of the principal row on the pure degree-four pair tends to zero as well. In fact in the projected plane its symbol on that pair is $-4c\bar\lambda$ times the square of the same scalar as above through first order. Here $\nabla\lambda$ vanishes at the core since $B$ agrees through two with the toroidal model. First-order terms at the degree-four input produce pure negative powers. Thus $a'_2=o(1)$.
3. In the gradient the projector kills negative widths zero and one. The only possible width two is that of the degree-five $v$ solve, carrying $\bar\lambda\bar\chi$. In particular the free negative lift is killed. The longitudinal top part uses only $u_5$.

This proves (L1)–(L2). Multiplying its last equation by $\lambda^2$ and substituting gives
$$
 \begin{split}
   \lambda^2 d\chi &=\omega\chi+\nu\bar\chi+S,\\
   \omega&=B_* e^\flat+\lambda\beta,\qquad
       A_*=\beta(K)\to1/2,\quad B_*\to-1/4,\\
   \nu&=C_* e^\flat+|\lambda|^2\gamma,\qquad
       C_*=5(a_1\bar\lambda a'_0+\lambda a'_2),\\
   S&=e^\flat S_0+\lambda S_1 .                              \tag{L3}
 \end{split}
$$
Specifically $\gamma=-5\alpha a'_0+\lambda(\gamma_1 a'_0+\gamma'_2)$, so $|\gamma|\le C(|e\lambda|+s)$. The $S_i$ are smooth rows on $\mathcal Y_3,Q_4$, with the coefficient on $Q_4$ in $S_0$ of size $O(s)$ at critical points. In particular
$$
 \|S_0\|_2+\|S_1\|_2\le C s a M,\qquad \|dS\|_2\le C M .
                                                               \tag{L4}
$$
For the derivative use $|\nabla Q_4|\le C(|\mathcal Y_4|+|Q_5|)$ by (65), with (T6). Every occurrence of $\nabla Q_4$ in $dS$ has an $O(s)$ multiplier. This differentiates no small inequality.

## 2. Angular separation, including the stationary case

Every coefficient in $\omega$ and the displayed coefficients $a_i,a'_i,\gamma_i,\gamma'_2$ is natural under rigid motions. It uses through order four of $B,p$ and at most three of $K,A$ by the weighted principal and one-lower count of [six §3](six.md#3-count). For such a scalar or in rigidly rotating slots, the time derivative has norm $O(M)$ in $L^2$ and $O(s)$ in supremum. Indeed the rigid derivatives replace $B$ by $V$, $p$ by $-Up$, $K$ by $[R_*,W]$ and $A=B\cdot K$ by the corresponding product variation. Use (O3), (T3) and $\|\mathcal Y_4\|_\infty\le C(M+s M_5)$. The remaining derivative along $W$ costs its first jet with bounded background derivatives. The same estimates apply to $\mathcal L_K\omega$. In addition
$$
             \|K\lambda\|_\infty+\|KP\|_\infty\le C M_3
$$
by the lower cost of these scalars. In particular $\lambda/a$ and its conjugate vary by at most $O(s)$ around the orbit by (T1).

We claim
$$
                         \langle\chi^2\rangle=o(M^2).         \tag{L5}
$$
Contract (L3) with $K$. Write
$$
 K\chi=\Lambda\chi+\delta,\qquad
 \Lambda=\frac{A_*\lambda+B_*P}{\lambda^2},\qquad
                  \|\delta\|_2=o\big((1+d/a)M\big).
$$
Indeed $C_*=o(a)$, $\gamma=o(1)$, $S(K)=P S_0+\lambda S_1(K)$, and (L4) applies. If $d/a\to\infty$, $\Lambda$ has size comparable to $d/a^2$ and oscillation $o(d/a^2)$ by the coefficient bounds and the bounds on $K\lambda,KP$. Integrate $\chi K\chi$ over the period. Its integral is zero, so replacing $\Lambda$ by its value at one point gives (L5).

Otherwise take $d=O(a)$. The oscillation of $\Lambda$ is now at most
$$
           C(M/a+M_3/a^2)=o(1)
$$
by the $L^2$ derivative bounds, (T1) and bounded $M_5$. Thus $K\chi=\Lambda_0\chi+o(M)$ in $L^2$ for a constant $\Lambda_0$ on this orbit. Since $\langle\chi\rangle=o(M)$ and $\|\chi\|_2\asymp M$, Poincaré forces $|\Lambda_0|\gtrsim1$, even when the numerator is near cancellation. Integrating $\chi K\chi$ gives (L5) again. We need no approximation of $\Lambda_0$ by an integer.

## 3. Crossing with both signs

Put $T_*=\nu\bar\chi+S$. As in [short §2](short.md#2-crossing-the-gradient-rows) one exterior derivative gives
$$
 (2\lambda\,d\lambda\wedge\omega-\lambda^2 d\omega)\chi
    =\lambda^2 dT_*-\omega\wedge T_*-2\lambda\,d\lambda\wedge T_* .
                                                               \tag{L6}
$$
First evaluate on $N,L$. All terms involving $S$ on the right cost $O(a s M)$ in $L^2$ by (L4). Those from $\nu$ cost $O(a^2 M)$ except for $\lambda^2 d\bar\chi\wedge\nu$, since $\omega$ and $\nu$ are both multiples of $e^\flat$ modulo $O(a)$ and $O(a^2)$ respectively, and $d\nu$ is bounded. Substitute the conjugate of (L3) in this exceptional term. Its only part needed to within $O(a s M)$ is
$$
       (\lambda/\bar\lambda)^2\,\bar B_* C_*
                       (\bar e^\flat\wedge e^\flat)\bar\chi .
$$
Since $(d\lambda\wedge e^\flat)(N,L)=i e\lambda$, we obtain
$$
   \left\|\frac{\lambda}{a} B_* (e\lambda)\chi
        -(\lambda/\bar\lambda)^2\bar B_*\frac{C_*}{a}\bar\chi
   \right\|_2\le C s M .                                    \tag{L7}
$$
The two coefficients vary by $O(s)$ on this orbit. For $C_*/a$ use its explicit formula in (L3) and the angular bounds in §2. For $e\lambda$ the rigid comparison needs through three jets of $W$. Thus we can freeze both coefficients at **any** point of the orbit with the same estimate. By (L5) the Gram matrix of $\chi,\bar\chi$ has smaller eigenvalue $\|\chi\|_2^2-|\langle\chi^2\rangle|\gtrsim M^2$. This proves
$$
                 |e\lambda|\le Cs,\qquad |C_*|\le Cs a .     \tag{L8}
$$
It follows that $|\gamma|\le Cs$ by (L2)–(L3), and hence
$$
             |\nu|\le C s a,\qquad |\nu(K)|\le Cs a (d+a).
$$

For the second part of (S4) assume $a\gtrsim s$. Then
$$
 \|T_*\|_2\le C a^2 M,\quad \|T_*(K)\|_2\le C s a^2 M,\quad
                            \|\iota_K dT_*\|_2\le C s M.       \tag{L9}
$$
For the last assertion, $\nabla Q_4$ costs $O(M)$ in norm by (T6), and
$|K Q_4|\le Cs(|\mathcal Y_4|+|Q_5|)$ by (65), (O7), and $Kk=O(s^2)$. Thus $d(S(K))$ and $\mathcal L_K S$ cost $O(s M)$ by (O2), exactly as in (S2). Also $|\iota_K d\nu|\le Cs$ since $\mathcal L_K\nu=O(s)$ by §2, $C_*=O(sa)$, and $d(\nu(K))=d(P C_*+|\lambda|^2\gamma(K))=O(s)$. Finally (L3) gives $\|d\chi\|_2\le C M/a^2$ and $\|K\chi\|_2\le C s M/a^2$. This proves (L9) for the full error.

Contract (L6) with $K$ and divide by $\lambda^2$. The right side has norm at most $Cs M$ by (L9), $K\lambda=O(s^2)$ and $\omega(K)=O(s)$. Use $\mathcal L_K\omega=O(s)$ and $dP=O(s)$ on the left as in (S3). Thus
$$
            \|(A_*+2B_*P/\lambda)\,\chi\, d\lambda\|_2
                      \le Cs M .
$$
The multiplier in parentheses tends uniformly to $1/2$. Since $\|\chi\|_2\asymp M$, the gradient is $O(s)$ somewhere and hence everywhere on the orbit by the fitted comparison through three jets. Together with (L8) this proves precisely (S4).

The rest is [short §3](short.md#3-a-corrected-trace-and-the-critical-curve). The selected current gradient prevents large shear. In the remaining case the corrected trace $A J-2\operatorname{Im}\lambda/\mu$ stays comparable to its initial value along the short critical curve, forcing zero gradient with full transverse Hessian. This contradiction yields a rotational shell and hence actual rotation.

## 4. Order ledger

Here are the endpoint counts with $r=7$. They specialize the [material ledger](nine.md). The hypotheses give $B,p\in C^7$, $K,A\in C^5$ through the core and $C^6$ off it, and $\Psi\in C^6$ through it. Use [nine §5](nine.md#5-including-the-circle-test-at-rank-zero) for the circle, which uses at most five derivatives of $B$ and five of $\Psi$ in the finite identities. Use [X165 singular §2](../X165/singular.md#2-the-zero-hessian-proof-to-use) through degree three and [nine §1](nine.md#1-core-and-angular-estimates-at-the-endpoint) at degrees four and five. In those last steps the bound $O(r_\perp^9)$ for $n_0\,d\Psi$ suffices with room to spare. This gives $M_5=o(1)$. Fifth derivatives in (O3) use (N1) and the flow through five. (T2) and the fifth mean in §1 of the orbit lemma need only those same derivatives.

With the two-unit shift in [nine §§2–3](nine.md#2-magnetic-differentiation-and-the-trace), material derivatives of $B$ are locally $C^{6,\alpha}$, $G_1$ is $C^6$, $G_2$ is $C^5$, and $\Delta G_2$ is $C^4$. The reduced rows have the following bounded counts.

| row | order | available coefficient derivatives | used at degree five plus crossing |
|---|---:|---:|---:|
| (49), both divergences and transports | 1 | 5 | 5 |
| (4), pressure trace | 2 | 4 | 4 |
| (5), second pressure trace | 2 | 4 | 4 |
| (6), giving (52) | 2 | 4 | 4 |
| (7), giving (53) | 3 | 3 | 3 |

The pressure identities are first reduced at their original orders and then differentiated. All four scalar variations are at least $C^5$ and are $C^6$ in the punctured tube. The sixth slot of $z$ in the trace step is used only through $D E_5,Y E_5$ off core, eliminated via (49) at five slots and (4) at four. The one-form $S$ is differentiated once, requiring at most fifth variation slots, and $\chi$ is $C^2$. The coefficient order used in §2 is the principal and one-lower count of six §3. The mean refinement there uses $R_* B= [R_*,B]$ in the Lie derivative sense, so costs four variation derivatives even for an order-four background jet of $B$. The support selection, transverse sheet and corrected trace curve use the same lower orders as in [short.md](short.md). For regular continuation and open zero-speed shells use the $r=6$ input [M184 review §4](../M184/REVIEW.md#4-regular-continuation). This completes the count.
