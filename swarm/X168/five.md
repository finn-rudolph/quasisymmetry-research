# A fifth-degree variant, with the real terms retained

**CLAIM, internally checked.** Under the same zero-Hessian angular hypotheses as [the material count](nine.md), **$r=8$ suffices for circularity and actual local rotation**. This saves one derivative by retaining small real terms in the gradient identity. The $C^9$ proof does not use this refinement.

Use [the orbit and pressure notation](orbit.md) and the [two-degree argument](short.md) with $m=5$. We give the exact changes from [the degree-six projection](six.md). In particular we do not assume a one-dimensional real kernel or a nonzero $k$.

## 1. Orbit estimates one step lower

First apply (O5) for $j=5,6$ as in [six §2](six.md#2-descent-through-degree-five). In addition to (O3), the time derivative bound (O2), circle Sobolev and the integral estimate of the scalar $f$ in $W=U+fK$ give
$$
  \|j^i W\|_\infty\le C(M_i+s M_{i+1}),\qquad i=4,5.         \tag{F1}
$$
Indeed $|\lambda|=O(s)$ now, since (O3) bounds $j^1 W$ by $C M_2\le C M_4=O(s^2)$. Thus $j^4 W=O(s^2)$ and $j^5 W=O(s)$ even in supremum. This also gives $Kk=O(s^2)$ by rigid covariance since $k$ uses at most two derivatives.

Equation (O5) holds at $j=4$ with the following modifications.

* For (O1) at four use $C(s|\mathcal Y_4|+|\mathcal Y_3|)$ as the bound. In (52) the two real columns need no separate inversion for this. They are $O(s)$, including $Y(D^2 H)$ since $q D^2H=-(gX+hY)(DH)$, $|\nabla(g,h,DH)|=O(s)$, and second derivatives of $DH$ are bounded. The positive and negative harmonic quadratics are independent, and their $u_4$ coefficients tend to nonzero constants. The lifts in (55) cost $O(s)$ as well. This proves the bound, and hence (O2) with $s$.
* On a violating sequence normalize through order three. Before division, $\|j^i n_0\|_\infty\le C M_{i+1}$ for $0\le i\le3$ for the scalar defect. This follows by integrating $K\lambda_p$ as after (O5), where $\lambda_p=(\operatorname{curl}B)\cdot B/F$. Also $\|n_0\|_\infty\le C d M_2$ by $K n_0=(K-qB)n_0$ and zero mean. Since $\nabla^3\Psi=o(1)$,
  $$
  \|j^3(n_0\,d\Psi)\|_\infty
     \le C\big(d M_4+s M_3+o(1) M_2+d M_2\big)=o(M_3).
  $$
  Thus the limiting strain equations through three meridional slots hold directly. Their fourth variation derivative occurs in the angular/mixed or gradient slots. For precision, (26)–(27) need the azimuthal equation through degree three, the other equations through degree two, and the crossed equation (82) through degree two. Fourth derivatives in the azimuthal slot are distributional time derivatives of bounded third jets as in (O5), since $\|W\|_\infty M_4/M_3\le C M_4=o(1)$ before division of the fields. In the mixed right sides the fourth derivatives multiply a direction ratio $O(d+M_1)$, and $(d+M_1)M_4=o(M_3)$. First derivatives of the ratios are $O(s+M_2)$ and all second derivatives tend to zero. The only third-ratio terms remaining are the real cubic correction in (27). The double-ratio right side in the azimuthal equation vanishes through degree three by these same bounds. This justifies the limiting calculation with three bounded lower slots, including the case that the full fourth jet divided by $M_3$ is unbounded.

The argument of (O7) works at four. It uses the just established bound on $u_4$, then (55), (57)–(59) at five. In particular the top trace of $w$ after applying $D$ still uses (4) and the limiting coefficient only on $u_4$. This gives harmonic dominance at four and five. For (O6) at four the output of (53) is quadratic with two independent harmonic columns and nonzero limiting diagonal, and the extra $u_5$ is controlled by (O1) at five. The proof of (O6) at five uses (O1) at six. Hence if $M_5>0$ on the critical orbits under test and $a=\max|\lambda|$,
$$
                 0<a\le Cs,\qquad |\lambda|\asymp a,\qquad
                        M_4\le C a^2 M_5 .                    \tag{F2}
$$
For comparability use $\|j^2 W\|_\infty\le C M_3\le C M_4$ as in (S1).

## 2. Precise form of the extra real contributions

All congruences here are modulo smooth rows on $\mathcal Y_4$. In [six §1](six.md#1-the-two-degrees-are-six-and-seven) replace six and seven by five and six, respectively. The base identities (D1), (D2) hold since (52) on degree five has four independent cubic columns. The same width table and the two cancellations using (D1) work at these degrees. In particular at degree six:

* real width one of $u_6$ is a multiple of $k E_5$ by (79), since only $w_5$ in (D2) has positive real width and the principal Laplacian has no linear variation,
* real width two of $z_6$ is a multiple of $E_5$, and the corresponding part of $v_6$ is $-k$ times that of $z_6$,
* real width three of $w_6$ is a multiple of $k E_5$.

Use (A3) with the following derivative counts, normalized on the positive pure power.

| application | degree | $\partial_\zeta$ | $\partial_\eta$ |
|---|---:|---:|---:|
| (52) at five | 3 | 1 | 2 |
| (53) at index five | 3 | 2 | 1 |
| (52) at six | 4 | 2 | 2 |
| $\chi$ and its gradient | 5 | 3 | 2 |

Thus all negative terms are killed, but three real contributions from the degree-five inputs can remain. No free real term at degree six survives in (52), (53) or the gradient. In (52) at six the remaining real width two is a smooth combination of $k E_5,k W_5$. Indeed the width-two part from $z_6,v_6$ has the multiplier $R$ in (58), so use $R E_5\equiv-2c k W_5$. The width-two part of $w_6$ has multiplier $2c k$, its width-three part has already the factor $kE_5$, and linear coefficient variations make width two only from the $kE_5$ term of $w_5$. For the gradient, width two costs just $k E_5$ by the statement on $v_6$ and the derivative formula of (A5).

In (53) at index five the remaining real width one is $b_* k E_5$, with $b_*$ a smooth coefficient which is **$O(s)$ on critical orbits**. This $b_*$ has no relation to the possibly unbounded quotient in the orbit estimate. To check the size, the top term on $u_6$ has the transverse block of $\nabla B=O(s)$ as multiplier. Its first coefficient variation has no real input from $u_5$. In the order-two row on degree five, only the coefficient of $X^2w$ needs checking since only $w_5$ has width one. Differentiate the exact (52) row by $D$, as in (53).
 
1. The old coefficient on $X^2w$ is $2c k$. Its derivative is $O(s)$ by $q Dk=Kk-hYk$ and (F1).
2. Transverse parts of the $D$ commutators cost $O(s)$. Their longitudinal parts on $v,w$ can keep second order only on $u$. In the transports the coefficients of $w$ in $Dv,Dw$ are $O(s)$ and $Du$ has none. The coefficient one in $Dz$ multiplies the old $X^2 z$ coefficient, which is $O(s)$ by (58) and $Y(D^2H)=O(s)$ (or subtract the $-k X^2v$ column).
3. Differentiating a first-order term by $D$ raises order only on $u$. Eliminating a derivative of its trace by (79) adds a $w$ coefficient of size $O(s)$. Reducing longitudinal derivatives of the order-three term gives no order-two $w$ from $Du$. 

This proves the claimed size without differentiating a small bound. The coefficients above are smooth in a neighborhood before evaluation on critical points.

Now use (A4)–(A5) as before. In the first equation of (A4) the additional row is $O(s)$ times $k E_5$ with smooth multiplier, in the second it is a bounded smooth row on $k E_5,k W_5$. Hence the **exact** (A1) still holds with
$$
 \begin{split}
  S_0&=R_0(\mathcal Y_4)+b_0 k E_5,\\
 S_1&=R_1(\mathcal Y_4)+b_1 k E_5+b_2 k W_5,
 \end{split}                                                   \tag{F3}
$$
where $b_0=O(s)$ on the critical set and the other coefficients are bounded. Indeed the only extra term entering $S_0$ is the first one of (A4) through the leading $e^\flat V'$ in (A5). All others bear a factor $\lambda$. All coefficient derivatives through one are bounded.

## 3. Crossing with (F3)

Set $Q_j=(k E_j,k W_j)$. In the case $a\gtrsim s$ we have $\|Q_j\|_2\le C M_{j-1}$ at $j=5,6$ by the weighted argument of (O7). In the case $a=o(s)$ we have $|k|\gtrsim s$ throughout and $|R|\le Cs$ in (58), so (59) gives $\|Q_j\|_2\le C M_{j-1}/s$ at both orders. By the transverse and magnetic trace rows (65) at five,
$$
       |\nabla Q_5|\le C(|\mathcal Y_5|+|Q_6|),\qquad
       |K Q_5|\le C(s|\mathcal Y_5|+s |Q_6|).
$$
In the second bound use $Kk=O(s^2)$, (O7), $|k|\le Cs$ and the unweighted $W_5$ bounded by $C|\mathcal Y_5|$.

Choose the point in [short §2](short.md#2-crossing-the-gradient-rows) also testing the squared norms of $Q_5,Q_6$, with weights as below. With $t=|\chi|$ there,
$$
 |\mathcal Y_4|+a^2|\mathcal Y_5|\le C a^2 t,\qquad
 |Q_5|+a^2|Q_6|\le C a^2 t
 \begin{cases}1 & a\gtrsim s,\\ 1/s & a=o(s).\end{cases}
$$
In the first case all of (S2) follows immediately from (F3) and the displayed trace estimates. In the second case only $|S|\le C a^2 t$ and $|dS|\le Ct$ are required for the transverse part of (S3). They hold since $S=e^\flat S_0+\lambda S_1$ has an $O(s)$ coefficient on every $Q_5$. When differentiated the coefficient is bounded and $a^2/s\le C$. Thus the transverse estimate of (S4) holds in both cases, and the large-shear estimate holds in its stated case. The same corrected-trace curve in [short §3](short.md#3-a-corrected-trace-and-the-critical-curve) finishes the proof.

## 4. Count

Use [nine.md](nine.md) with each input one lower. At $r=8$, $K,A$ are $C^6$ through the core and $C^7$ off it. Use the ordinary formal induction through four, then the last two weak steps there at degrees five and six. The bounds for the reduced rows become $6,5,5,5,4$ in the order of the table in nine §3, by exactly the same interior div–curl and trace identities. Degree six plus one derivative requires just those bounds. The limiting core agreement of the low coefficients and the moment argument in nine §5 fit unchanged. For the top trace $E_6$ the seventh slot is used off-core, eliminated by the same rows as for $E_7$ there. In (F3) the extra rows come from principal and first lower coefficients and the numerical lifts, with no singular quotient. They satisfy the same derivative budget. The natural order of $\omega$ is at most four, covered by (F1). For continuation and an open zero-speed shell use [M184 review §4](../M184/REVIEW.md#4-regular-continuation), which allows $r=6$ on $A\ne0$ independently of the core rank. This proves the claimed sufficient count.
