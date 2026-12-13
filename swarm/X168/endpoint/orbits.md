# Fitted periods and the real traces at the endpoint

**CLAIM, internally checked.** Use [the theorem's core and regularity input](theorem.md), [the low-mode lemma](kernel.md), and notation of [orbit.md](../orbit.md#notation-and-inputs). The indices in this proof are small, but the two real traces $E_j,W_j$ of (56) must both be kept. This is the kernel issue identified in [M184's review](../../M184/REVIEW.md#errors-and-overstatements). We will not bound the fifth jet of the action uniformly.

## 1. Period input

The recovery (O3) and the period means (O4) in [orbit.md](../orbit.md#recovery-and-means) apply through degree four for bounds and through three for the qualitative means. For the initial point derivatives use the order-zero divergence
$$
         A\operatorname{div}U=K\cdot V-((\operatorname{curl}B)\times K)\cdot U
                                                               \tag{E1}
$$
by (N1). We have $M_4=o(1)$ by core agreement at this order. The two conclusions (P1) of [kernel.md](kernel.md) give
$$
            M_2\le CsM_3,\qquad M_3\le CsM_4 .                 \tag{E2}
$$
Thus all frame estimates in [X154 (48)–(50)](../../X154/flat_frame.md#background-estimates) hold with fitted error $O(s^2)$ through two slots of $W$, in supremum. Indeed the bound through one slot follows already from (O3) and $M_2$. For two slots apply circle Sobolev to $\mathcal Y_2$ with $|K\mathcal Y_2|\le C(|\mathcal Y_2|+s|\mathcal Y_3|)$ from (P3) at three and (49), then recover the scalar $f$ in $W=U+fK$. In the same way the bound through three slots is $O(s)$ at this stage. The centered defect through one derivative costs $C M_2$ by integrating $K\lambda_p$ as in [orbit.md](../orbit.md#descent-before-any-support-selection). These bounds suffice for the support selection and the first-derivative formulas (73)–(75).

We give the slightly stronger period estimates that will be needed. For $j=3,4,5$,
$$
 \|j^j W\|_2\le C M_j,\qquad
        |\langle\mathcal Y_j\rangle|\le C(M_{j-1}+M_2 M_j).   \tag{E3}
$$
For $j=5$ only take derivatives in the punctured tube. All fifth jets exist there. The fifth derivative of the flow with respect to the initial point is bounded on a period by $C(1+\|j^5 W\|_2)$ by the fifth variational equation and bounded derivatives through four. Here the fifth derivative of the rigid rotation field is zero. Differentiate the integral for $f$ in (O3) five times. In (E1) the only unbounded coefficient jets could be the fifth ones of $K,A$. They multiply a zero-order variation, of supremum $O(M_2)$. The highest flow derivative multiplies a first derivative of an integrand of size $O(M_2)$ in that first jet. The same rule applies to the winding identity, including the factor $K\phi$ with $\phi$ the fitted longitude, where a fifth derivative multiplies $f=O(M_2)$. More explicitly the initial $f$ is obtained by inserting the integral of $-\operatorname{div}U$ in the weighted mean, whose denominator is exactly $\langle K\phi\rangle=1$. Thus
$$
   \|j^5 f\|_\infty\le C M_5+C M_2\|j^5 W\|_2.
$$
The fifth jets of $U,V$ are controlled by $M_5$ using (49) with at most four coefficient derivatives, and the algebraic frame conversion with five. In $W=U+fK$ absorb the same small multiple of $\|j^5 W\|_2$. This proves the first estimate.

For the means, differentiate the two exact period integrals with integrands $W$ and $V+(\nabla B)W$ in (O4). The top terms involve only the first flow variation and background values including $\nabla B$ and the frame. In rotating slots these are constant to $O(M_2)$ by (O3) through one and the supremum bound through one on $U,V$. For example $R_*H=-u$ and $[R_*,B]=V$. Every other integrand costs $O(M_{j-1})$ in norm except for a fifth flow derivative, or a fifth jet of $K$ in the projection to $U$. Those cost $O(M_2(1+M_5))$ as above. This proves (E3), also for the scalar traces and for rectangular transverse slots. No sixth flow variation occurs.

## 2. Targets on a critical orbit

For the rest of this proof take a sequence tending to the core with
$$
        g=0,\qquad 0<d=o(s),\qquad M=M_4>0,\qquad
        a=\max|\lambda|.
$$
We use $a$ exclusively for this maximum. The coefficient denoted by $a$ in (49) equals $k$ exactly. The targets are
$$
 \begin{split}
 &0<a\le Cs,\qquad |\lambda|\asymp a,\qquad M\le C a^2,
       \qquad M\le C\|v_4^+\|_2,\\
 &\|Q_5\|_2\le C M,\qquad
       M_3+\|Q_4\|_2\le C s a M,\qquad
                    \|(E_4,W_4)\|_2\le Cs M,\qquad Q_j=k(E_j,W_j),\\
 &\|j^3 W\|_\infty\le Cs^2,\qquad
       \|j^4 W\|_\infty+\|\mathcal Y_4\|_\infty\le Cs.
 \end{split}                                                   \tag{E4}
$$
In particular $a$ can approach zero faster than any prescribed power of $s$. In the case $a\gtrsim s$ we will additionally use
$$
 \begin{split}
       M_2+\|(E_3,W_3)\|_2+\|K(E_3,W_3)\|_2 &\le Cs^3 M,\\
       \|\nabla(E_3,W_3)\|_2 &\le Cs M,\qquad
       \|\nabla Q_4\|_2\le C M .
 \end{split}                                                   \tag{E5}
$$
The notation for the maximum and all comparison constants have their sequential meanings as in [short §2](../short.md#2-crossing-the-gradient-rows). Take a subsequence with $a\gtrsim s$ or $a=o(s)$. In the first case $|\lambda|\gtrsim s$ throughout since $|K\lambda|\le C M_2$ by rigid covariance. In the second $|k|\gtrsim s$ by (73) and the transverse Hessian calculation in [orbit.md](../orbit.md#a-second-descent-at-critical-circles).

## 3. The fifth trace without a sixth action derivative

The ordinary transport and transverse trace rules [X154 (65)](../../X154/flat_modes.md#2-the-real-streams-and-a-polynomial-frequency-bound) can be used at three and four as below. At five only the first transport of $E_5$ is needed. Here the action need only be $C^5$ off core. The following correction also improves the estimate when $a\ll s$.

There is a scalar $\widehat E_5$ differing from $E_5$ by a bounded row on $\mathcal Y_4$, with
$$
 \|K\widehat E_5-q W_5\|_2
           \le C(M+M_2 M_5)+C s\|(E_5,W_5)\|_2 .              \tag{E6}
$$
A derivative along the orbit in this assertion may be taken weakly. Start with the Cartesian representative
$$
         E^c_5=L\cdot\nabla^3(\Delta U)(N,N,N)/5! ,
$$
with $\Delta$ the **ambient** Euclidean Laplacian. Its difference from $E_5$ has order at most four. A longitudinal slot on $U$ reduces by (2), and differentiation of the frame in the change of components uses at most five background derivatives of $L$.

Here are details of the two differentiations of this representative. In all lower bounds allow $C(M+M_2 M_5)$ in $L^2$. The only potentially unbounded coefficient jets are fifth ones of $K,A$ against undifferentiated variations, covered by (E3).
   
* Apply $D$ by commuting through the three slots and using
  $D\Delta U=\Delta(DU)-2\nabla B:\nabla^2U-(\Delta B)\cdot\nabla U$ componentwise. In $\Delta(DU)$ the $\Delta V$ term gives $W_5$ up to lower rows, the term traced on $u$ is lower by (4), and the term on $U$ has transverse coefficient $O(s)$ on $E_5$. Commutators on the three slots and derivatives of the frame slots contribute $O(s)E_5$ or lower. Indeed transverse commutators are $O(s)$, longitudinal ones reduce on $U$, and the trace kills its pure harmonics. For the untraced contraction on $U$ the top contribution on either harmonic is a multiple of $\lambda_\pm u_5^\pm$, lower by (57). The real contribution is $O(s) E_5$. Thus $D E^c_5=W_5+O(s) E_5$ up to the allowed lower terms.
* For $Y E^c_5$, use fixed Cartesian slots at the evaluation point and
  $$
     L\cdot\partial_L\Delta U
          =\Delta\operatorname{div}U-N\cdot\partial_N\Delta U
                                   -T\cdot\partial_T\Delta U .
  $$
  Take the three further $N$ slots with all outside vectors frozen. Derivatives of the moving slots in $E^c_5$ itself have order five with a trace and are lower or bounded multiples of $E_5$. In the divergence term use (E1), whose fifth coefficients besides $K,A$ use at most six derivatives of $B$. Traces on $V$ give just the real traces and lower terms by (55), (57). In the two last terms the projections on $T$ reduce by differentiating $B\cdot U=0$ through six, leaving at most the fifth slots of $U$. For the normal projection use $cN=C-(TH)T$, $C=DB=\nabla H$, and take four derivatives of
  $$
     C\cdot\Delta U=-2\operatorname{tr}(\nabla B\nabla V)
           -2\sum_i\partial_i C\cdot\partial_i U-(\Delta C)\cdot U,
     \qquad \Delta C=\nabla\operatorname{tr}((\nabla B)^2).
  $$
  The last coefficient is $C^4$ even at $r=6$. In $\operatorname{tr}(\nabla B\nabla V)$ the harmonic pair of $V_5$ carries the shear of its sign, hence reduces to $u_5^\pm$ plus lower by (59). A longitudinal slot of $V$ gives just $u_5$ at the top. All remaining fifth slots of $U$ reduce by (55) to $u_5^\pm,E_5$ and lower. Thus the only terms besides the allowed lower ones and bounded multiples of $E_5,W_5$ are smooth coefficients on $u_5^\pm$.

Subtract from $E^c_5$ a smooth row on the two harmonic coefficients of $u_4$ to cancel the last terms in its $Y$ derivative. Indeed $Y$ on the corresponding degree-four coefficient gives $\pm 5i\,u_5^\pm$ modulo lower, since $\Delta u_5$ is lower. A $D$ derivative of the correction is lower by (49). Its multipliers are principal coefficients in the preceding reductions and have bounded first derivatives. This defines $\widehat E_5$. As $K=qD+hY$, (E6) follows.

For the weak derivative justification, the calculations give $D E^c_5,Y E^c_5$ as continuous functions on the punctured tube in distributions. All sixth derivatives have been removed using the displayed identities. One can restrict to the critical orbit as follows. On a small open set define the smooth direction $qD+hY$ using the actual coefficients there. It has the same direction and speed as $K$ on the whole critical orbit. A continuous scalar with continuous distributional derivative in a nonvanishing $C^1$ direction has that derivative classically along each trajectory, by a flow box and the one-variable fundamental theorem. This uses no trace of a general distribution on a curve.

## 4. Weighted real coefficients

On a critical orbit $ck=Y(DH)$, so $k$ either vanishes identically or is comparable in absolute value to its initial value $k_0$. In the nonzero case $b_*=Y(D^2H)/(2Y(DH))$ is real and constant there, by the disk projection of $Y$ in [X154 (67)](../../X154/flat_modes.md#2-the-real-streams-and-a-polynomial-frequency-bound). This constant need not be bounded. By (58)–(59),
$$
          \|k_0(W_5+b_* E_5)\|_2\le CM+Cs\|k_0 E_5\|_2 .
$$
We may replace $E_5$ by $\widehat E_5$ even in this row since $|k_0 b_*|\le Cs$ by (P2). For $K(k_0\widehat E_5)$ use (E6), and for its mean use (E3). Exactly as in (67), skewness of $K$ against the real constant $q b_*$ and Poincaré control both traces after absorption. Explicitly, $(K+q b_*)$ controls $K$ and multiplication by $q b_*$ separately in norm, so the first gives the centered $\widehat E_5$ and the second gives $W_5$ by the displayed bound. We obtain, including the case $k_0=0$ for the products,
$$
                \|Q_5\|_2\le C(M+|k_0|M_2 M_5).               \tag{E7}
$$
If $|\lambda|\asymp a>0$, (55), (57), (59) give
$M_5\le C(a^{-2}M+\|(E_5,W_5)\|_2)$. Hence (E7) gives $\|Q_5\|_2\le CM$ whenever $s M_2/a^2$ is bounded. This is already true for $a\gtrsim s$ by (E2). For $a=o(s)$, use first the weaker $\|Q_5\|_2\le CM/s$ directly from (59) since $|k|\gtrsim s$ and $|R|\le Cs$ in (58).

## 5. The fourth harmonic and the actual shear

At $j=4$ use (65) with (P3). The second transport in fact has bound $C(s|\mathcal Y_4|+|\mathcal Y_3|)$ for $D W_4$, by [the check using (79)](../critical.md#2-the-real-traces-at-four). Thus
$$
 \|K E_4-q W_4\|_2+\|K W_4\|_2
                      \le C(s M+M_3+d\|Q_5\|_2).
$$
The last term is $o(M)$ with either preliminary bound. By (E3), Poincaré and (E2), both real traces have norm $o(M)$. Equation (P3) gives $\|u_4\|_2=O(s M)$. Thus (55) gives $M\le C\|v_4^+\|_2$.

Project (53) at index four onto the positive quadratic as in (O6). Its limiting coefficient on $v_4^+$ is $2\cdot4\cdot3$. The only fifth input is $u_5$, whose nonharmonic part costs $CM$ in norm with the multiplier $O(s)$. Use (59) at five **on the harmonic coefficient of $v_5$**:
$$
      M\le C a\|u_5\|_2+o(M)
          \le C a^2(\|v_5\|_2+M)+o(M).
$$
Here the homogeneous polynomial $v_5$ in the plane has bounded norm since $V=[R_*,B]$ and $N$ are $C^5$ through the core. Its positive free coefficient is bounded by that norm plus $CM$: in (55) the real pure column $-kE_5\xi^5$ can be killed by a fixed projection, and the lift is lower by (57). This proves $a>0$ and $M\le C a^2$. Consequently $|\lambda|\asymp a$ even for $a=o(s)$ by $|K\lambda|\le C M_2$. Now (E7) gives $\|Q_5\|_2\le CM$ in both cases. The previous trace transports then give $\|(E_4,W_4)\|_2\le Cs M$.

For the last line of (E4), through three slots apply (O2), (P3), (E2) and $M\le Cs^2$, as in §1. At four use $K=qD+hY$. The $D$ part needs only $u_5$ at top order, bounded in norm by $C(a+M)$ from the preceding calculation. In the $Y$ part the free real pure powers of degree five vanish. The remaining real input uses $Q_5$, the harmonics of $v_5$ are bounded, and all others are controlled by (55), (57). Hence $\|K\mathcal Y_4\|_2\le Cs$. Apply circle Sobolev and (O3)'s integral for $f$ through four. This proves the asserted supremum bounds without a uniform bound on $M_5$.

## 6. Reuse the correction at four

In fact there is a stronger bound than the remaining part of (E4):
$$
                    \|Q_4\|_2\le C M_3,\qquad M_3\le C a^2 M . \tag{E8}
$$
At four use (T4) of [the quadratic calculation](../critical.md#2-the-real-traces-at-four). In the output of (52) the Laplacian kills the two harmonic powers and $\xi\eta$, leaving the real relation $2ck W_4+R E_4$ lower. Its harmonic projection then gives
$$
       U_4=b_1\lambda V_4+b_2 k^2 E_4+O(|\mathcal Y_3|),
               \qquad \lambda U_4=O(|\mathcal Y_3|),          \tag{E9}
$$
where $U_4,V_4$ are positive harmonic coefficients, $b_1$ tends to a nonzero constant, and the last bound is (57) at four. Repeat the correction of §3 at four. There is no unbounded coefficient now. In the $Y$ derivative the replacement of $\lambda V_4$ by $U_4$ up to a smooth factor also gives a bounded multiple of $E_4$ by (E9), which is allowed. The resulting row is
$$
 \|K\widehat E_4-q W_4\|_2\le C M_3+Cs\|(E_4,W_4)\|_2,\qquad
                         \|\widehat E_4-E_4\|_2\le C M_3.
$$
Use the real relation just proved, (E3) for the mean and the same skew estimate as in §4. The term $M_2 M$ in the mean is bounded by $C M_3$. This proves the first assertion of (E8).

At three use the trace transports (65). For $D W_3$ use (79) and (P3) as at four. For $Y W_3$ the only extra term is $4k E_4$ by (55), (57) at four. Thus (E2), (E3), (E8)'s first estimate and periodic integration give
$$
       \|(E_3,W_3)\|_2+\|K(E_3,W_3)\|_2+\|u_3\|_2
                                                       \le Cs M_3 .
$$
Again the conjugate harmonic pair of $v_3,w_3$ carries $M_3$. The lift of (55) at three is $O(s)|\mathcal Y_3|$ directly. Project (53) at index three onto the positive linear harmonic as in (O6). The limiting diagonal is $2\cdot3\cdot2$. The fourth slot is on $u$ and its harmonic part carries $\lambda$. Consequently by (E9),
$$
           M_3\le C a\|u_4\|_2+o(M_3)
                  \le C a^2 M+C a M_3+o(M_3).
$$
This proves (E8), also if $M_3=0$, and completes (E4). For the last two gradient bounds of (E5) use (65), including $X E_j,X W_j$, with the now established bounds on $(E_4,W_4)$ and $Q_5$. This completes the orbit estimates.
