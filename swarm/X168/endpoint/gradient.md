# One cubic amplitude

**CLAIM, internally checked.** This is the replacement for the transverse band and frequency test (60)–(71). Use [the endpoint orbit estimates](orbits.md) under [the theorem's assumptions](theorem.md). In particular, on the critical orbits $g=0$, $0<d=o(s)$, $M_4>0$, let
$$
   a=\max|\lambda|,\quad m=M_3,\quad M=M_4,\quad
      e=N+iL,\quad p_e=e^\flat,\quad \alpha=B^\flat/F,\quad P=p_e(K).
$$
A subscript on $M_j$ indicates the order of the norm, whereas the plain $M$ here is a number. Denote the magnetic derivative matrix in this file by $\nabla B$. We will prove on these orbits
$$
   \boxed{|e\lambda|\le Cs,\qquad
     |\lambda|\ge c_0 s\ \Longrightarrow\ |\nabla\lambda|\le C_{c_0}s
               \quad(c_0>0).}                                \tag{G1}
$$
There is no assumption of a power lower bound on the shear.

## 1. Sizes and projections

From (E2)–(E9) and (65),
$$
 \begin{split}
  &0<a\le Cs,\quad |\lambda|\asymp a,\quad M\le Ca^2,
                               \qquad m\asymp a^2 M,\\
  &M_2+\|(E_3,W_3)\|_2+\|K(E_3,W_3)\|_2\le Cs m,\\
  &\|(E_4,W_4)\|_2+\|\nabla(E_3,W_3)\|_2\le C\min(s M,m/s),\\
  &\|k(E_4,W_4)\|_2\le C m,\quad
              \|\nabla(k(E_4,W_4))\|_2\le C M .             \tag{G2}
 \end{split}
$$
Indeed the lower bound on $m$ follows from (E9), $|\lambda|\asymp a$ and the dominance of $v_4^+$. For the $m/s$ bound on the real pair at four, use $|k|\gtrsim s$ if $a=o(s)$ and $m/s\asymp s M$ otherwise after subselection. Finally $\|k(E_5,W_5)\|_2\le C M$ controls the last gradient by (65). These estimates handle two separate real coefficients.

Use factorial Taylor polynomials in the rectangular plane with coordinates $\xi,\eta$ along $N,L$ at the evaluation point. Put $\zeta=\xi+i\eta$, $\partial_\zeta=(\partial_\xi-i\partial_\eta)/2$. Define the complex scalar $\psi$ by applying $\partial_\zeta^2\partial_\eta$ to $v_3$ and normalizing to take value one on $\zeta^3$. The frame moves with the point and the fitted rotation stays fixed. Then
$$
                  \|\psi\|_2\asymp m,\qquad
                  |\langle\psi\rangle|=o(m) .                \tag{G3}
$$
Indeed the pure negative and real powers vanish under the projector. The degree-three lifts of (55) are $O(s)|\mathcal Y_3|$ modulo $\mathcal Y_2$, and the two harmonic powers carry $m$ by the last section of [orbits.md](orbits.md#6-reuse-the-correction-at-four). For the mean use (E3), also in rectangular slots.

We give the algebra in detail because at these small degrees one cannot project away all the unwanted terms. In the plane use (51) in order to solve for $\Delta u_j,\partial_\eta z_j,\Delta v_j,\partial_\eta w_j$ in degrees three and four. Here $\Delta$ denotes the plane Laplacian. In each equation keep the lower rows, with no division by a vanishing coefficient. Use the lifts (55) on free inputs. Denote by $U',V'$ the free positive harmonic coefficients of $u_4,v_4$ in this solve. They can differ from other representatives by smooth rows through order three.

## 2. The three exact rows

With smooth coefficient functions of the background, the required equations are
$$
 \begin{split}
 \lambda U'&=A_0\psi+\widetilde A_0\bar\psi+R_0,\\
 \lambda V'&=B_0 U'+B_1\psi+\widetilde B_1\bar\psi+R_1,\\
 d\psi&=4(p_e V'-\alpha U')+\theta\psi+\widetilde\theta\bar\psi+R_2 .
 \end{split}                                                   \tag{G4}
$$
Use tildes to distinguish coefficients of the opposite sign, without assuming they are conjugates of the untilded ones. The following assertions are part of (G4):
$$
 \begin{split}
   &A_0\to-1/8,\qquad B_0\to1/2,\qquad \widetilde B_1=o(1),\\
   &\widetilde A_0=\lambda c_++\bar\lambda c_-,
           \qquad |c_+|+|c_-|\le C(|e\lambda|+s),\qquad
                            |\widetilde\theta|\le Cs .       \tag{G5}
 \end{split}
$$
The $R_i$ are smooth linear rows on the following inputs:

* $R_0$ on $\mathcal Y_2,E_3,W_3$, with coefficients on $E_3,W_3$ of size $O(s)$,
* $R_1$ on $\mathcal Y_2,E_3,W_3,k^2 E_4$,
* $R_2$ on $\mathcal Y_2,E_3,W_3$.

Here a smooth row at the finite endpoint means a classical identity with bounded coefficients and bounded first derivatives. A small-coefficient bound is asserted on the critical orbits only. The principal and first lower coefficients, including the ones in (G5), are natural functions of at most four jets of $B,p$ and three of $K,A$, as counted in §5.

### The bottom degree

Use congruences in this paragraph modulo smooth rows on $\mathcal Y_2$. Equations (51), (55) at three give the two harmonic powers in $u_3$, the corresponding pair and $E_3\xi^3$ in $z_3$, and the two pairs, lifts and streams in $v_3,w_3$. The traces can be used directly, adjusting the pure $\xi^3$ term of $w_3$ by smooth multiples of the lifts. Write $U_3,V_3$ for the positive harmonic inputs. The projector defining $\psi$ kills the negative lift and the real column in $v_3$, so $V_3\equiv\psi+C_1\lambda U_3$ with smooth $C_1$.

Read (52) at three, with $\partial_\zeta$ on its linear output and the conjugate projector in the other sign. The principal diagonal on $U_3$ tends to $2\cdot3\cdot2$ by (54) and [X154 zero Hessian §3](../../X154/zero_hessian.md#3-which-transverse-coefficients-must-agree-with-the-circular-model). The $V_3$ coefficient is $-4c\cdot3\cdot2\,\lambda$, with no opposite pure column. The lifts have their own factors $\lambda_\pm U_3^\pm$. The remaining real columns have $O(s)$ coefficients by (58). The system on $U_3,\bar U_3$ is thus smoothly invertible and gives
$$
       U_3\equiv b\lambda\psi+\widetilde b\,\bar\psi
                                     +O(s)(E_3,W_3) .
$$
Here and below $O(s)$ in a row denotes smooth coefficients with that bound. The opposite coefficient $\widetilde b$ is a sum of products of **two** shear factors times smooth coefficients: the opposite pure $V_3$ was killed, so the off-diagonal entry uses a lift before solving for $U_3,\bar U_3$. Consequently, on a negative-sign input $\bar\psi$ the degree-three data up to terms with two shear factors are a pure negative pair $(1,-i)\bar\zeta^3$ for $v,w$ and pure negative powers with factor $\bar\lambda$ for $u,z$. The other sign follows by conjugation. On a real input use
$$
 u_3=0,\quad z_3=E_3\xi^3,\quad
 v_3=-k E_3\xi^3,\quad w_3=W_3\xi^3+3k E_3\xi^2\eta
$$
up to $O(s)$ coefficients on the same inputs. In these formulae the omitted terms are retained in the exact linear rows.

### One higher degree

We record the projection rules for the solve at four. These follow by the elementary polynomial lifts of [amplitude.md](../amplitude.md#three-types-and-one-functional). A negative term of width at most $b$ in degree $j$ is divisible by $\bar\zeta^{j-b}$. Constant derivatives do not increase width, a linear multiplier adds at most one, and a particular inverse of $\Delta=4\partial_\zeta\partial_{\bar\zeta}$ adds one. Inverting $\partial_\eta$ adds no width in this type. These statements follow by integrating monomials in $\zeta,\bar\zeta$ and by finite integration by parts for $\partial_\eta$. Free powers can always be added separately.

In reducing longitudinal slots near the plane, the projected transverse fields are $X-\frac{X\cdot T_0}{B\cdot T_0}D$, $Y-\frac{Y\cdot T_0}{B\cdot T_0}D$, with $T_0$ the central normal to the plane. They are orthonormal through first order in its coordinates. Indeed the subtracted longitudinal component vanishes at the center, as does the tangential projection of $B$. Thus the principal symbol of $X^2+Y^2$ on a single input has zero linear variation. There can be extra second-order terms on $u$ when acting on $v,w$ since only their transports introduce derivatives, and these derivatives are on $u$. Two $D$ slots lower the order. We eliminate by (49) before taking the plane jets.

For the contributions of $\bar\psi$ alone to the particular degree-four solution we use just these facts:

1. The entire particular $u_4$ carries a shear factor. In (79) the first-order braces on the pure pair give $\bar\lambda$, and the other first-order inputs $u_3,z_3$ already carry shear. The linear variation of the principal Laplacian on $u$ vanishes.
2. In $z_4$ the terms without a shear factor can be taken pure negative. Indeed the linear variation of the principal first divergence acts only on $u_3,z_3$, and its zero-order row on a pure pair gives a pure power before inverting $\partial_\eta$.
3. In $v_4$ the terms without a shear factor have width at most one. The second trace in (51) solves for $\Delta(c v+A_1 u+c k z)$. The degree-four $z$ enters $v_4$ as $-k z_4$, while the known $u_4$ has the factor already. For the variation of the principal coefficients on $v_3$ use the projected-frame property: a scalar times $\Delta v_3$ on the pure pair is zero. The remaining first-order inputs from $v_3,w_3$ are pure negative and gain at most one width from the inverse Laplacian. The divergence then gives the same width bound in $w_4$ for the terms without shear. The terms with shear need only bounded smooth coefficients.

These particular solutions are linear choices made separately on each input. Residuals from expanding the lower-degree coefficients are linear in $\mathcal Y_2$. No uniqueness of a splitting between real and complex polynomial types is assumed.

### Projection of (53)

Take $\partial_\zeta$ on the linear output at index three. The leading coefficient on $U'$ is $4c\cdot4\cdot3\cdot2\,\lambda$ with the negative free power killed. The coefficient on the degree-three positive pair tends to $2\cdot3\cdot2$ by (54). This proves the first limit in (G5).

On the negative input the constant order-two coefficients kill pure negative outputs after projection. The particular $u_4$ has a shear factor and is acted on by $4c X S$ with $S=(\nabla B)_{\perp\perp}:\partial^2=O(s)\partial^2$. In the first variation of this third-order principal symbol on the pure negative $u_3$, only the $\zeta$ coefficient of the linear variation survives. At the covector $(1,-i)$ the symbol through first order is $4c\bar\lambda$ times a smooth scalar equal to one at the center: the two projected derivative fields on that covector are a common scalar times $(1,-i)$ to this accuracy. Thus the variation costs $O(|e\lambda|+s)$ since $\partial_\zeta\bar\lambda=\overline{e\lambda}/2$. It acts on an input with a shear factor. All corrections with two shear factors have the asserted form as well. This proves the decomposition and bound of $\widetilde A_0$ in (G5).

For the real inputs the particular $u_4$ has multiplier $O(s)$ from $S$. The linear variation of the third-order term uses $u_3$, already $O(s)$ on these inputs. In the order-two row only the $X^2 z$ and $X^2 w$ coefficients require attention. **Both are $O(s)$ at critical points.** One way to check is to take $D$ of the exact (52) equation before prolongation, as in (53).

* The two old coefficients are $O(s)$ by (58), $Y(D^2H)=O(s)$ and $p_2=0$. Their magnetic derivatives are $O(s)$ since their rigid variations are $O(s)$ by (E4) and the principal coefficient count. Use $qD=K-hY$.
* The transverse commutators are $O(s)$. The longitudinal parts on $v,w$ preserve the order only on $u$. In the transports of (49) the only coefficient on $z,w$ which need not be small is the one on $w$ in $Dz$. It multiplies the old small $X^2 z$ coefficient. In particular $Du$ contributes $ck$ on $z$.
* Differentiating a first-order term raises order only on $u$. When eliminating a derivative of its trace by (79), the coefficients on $z,w$ from its braces are $O(s)$. Longitudinal slots on $u$ in the top term reduce by $Du$ and the same bounds.

This gives exactly the stated form of $R_0$, including for a nonzero quartic of $\Psi$.

### Projection of (52) at four

Apply $\partial_\zeta\partial_\eta$ on the quadratic output, normalized on $\zeta^2$. This kills pure negative and pure real powers. On the free real columns (58) only the multiple of $k^2 E_4$ can remain. If the free constant for $z_4$ differs from the trace by a lower row, include $k^2$ times that row in the coefficients on degree three and below. The free positive columns on $V',U'$ have multipliers $-4c\cdot4\cdot3\,\lambda$ and one tending to $2\cdot4\cdot3$. The lift from $U'$ has factor $\lambda U'$ and can be included in its coefficient. The negative free lift from $\bar U'$ has the factor $\bar\lambda\bar U'$. In order to survive the projector both derivatives in the principal operator must avoid its single positive factor. Its pair is then acted on as a pure negative pair, with a second factor $\bar\lambda$ by (52). Substitute the conjugate of the first equation in (G4).

The residual on $\bar\psi$ tends to zero. Indeed in the degree-four particular solutions the $u$ terms have a shear factor, the $z$ terms contribute at the limit only pure negative powers, and the order-two coefficients on $v,w$ vanish at the core ($Q_N,Q_L$ and the transverse block in (52)). The linear variation of the principal symbol on the pure negative degree-three pair at the core also vanishes: at the negative covector it is the variation of $-4c\bar\lambda$ times a projected-frame scalar, and $\nabla\lambda=0$ on the core by vacuum agreement through two. The first-order terms at degree three give just pure negative powers in the limit. This proves the second row of (G4).

### Differentiation of the cubic

For a direction $t$ at the base point, differentiate the polynomial for $v$ in the moving plane. This applies the cubic projector to the degree-three term of
$$
     (t+\xi\nabla_t N+\eta\nabla_t L)\cdot\nabla v
$$
evaluated on that plane. By (49) the top part is the transverse derivative on $v_4$ and $-\alpha(t)X$ on $u_4$. This gives the displayed free positive terms. The pure real contribution of $v_4$ is killed by $\partial_\eta$. The negative free powers and the negative lift are killed by $\partial_\zeta^2$. Substitute the first row in (G4) on the positive lift, proportional to $\lambda U'$. For a negative degree-three input, every particular term without a shear factor had width at most one in $v_4$, and a linear variation from motion of the slots or longitudinal elimination can likewise add at most one to a pure negative power. They vanish under the projector. This gives $\widetilde\theta=O(s)$, proving the last row and completing (G4)–(G5).

## 3. The angular equation separates the two signs

Put
$$
 \begin{array}{ll}
 H_*=4B_0 p_e-4\lambda\alpha,&
   \omega=A_0 H_*+4\lambda B_1 p_e+\lambda^2\theta,\\
 \nu=\widetilde A_0 H_*+4\lambda\widetilde B_1 p_e
                                   +\lambda^2\widetilde\theta,&
   R=H_* R_0+4\lambda p_e R_1+\lambda^2 R_2 .
 \end{array}
$$
The exact result of the two substitutions in (G4) is
$$
   \lambda^2 d\psi=\omega\psi+\nu\bar\psi+R,\qquad
   \omega=B_* p_e+\lambda\beta,\qquad \nu=C_* p_e+\nu_r,        \tag{G6}
$$
where
$$
 \begin{split}
  B_*&=4B_0 A_0+4\lambda B_1\to-1/4,\qquad
  A_*:=\beta(K)=(-4 A_0\alpha+\lambda\theta)(K)\to1/2,\\
  C_*&=4B_0\widetilde A_0+4\lambda\widetilde B_1=o(a),\\
  \nu_r&=-4\lambda\alpha\widetilde A_0+\lambda^2\widetilde\theta,
                    \qquad |\nu_r|\le C a^2(|e\lambda|+s).
 \end{split}                                                   \tag{G7}
$$
Here $e\lambda=o(1)$ by agreement through two. From the listed inputs of the rows and (G2) we have
$$
 \begin{array}{ll}
    \|R_i\|_2\le Cs m\quad(0\le i\le2),&
                \|dR_0\|_2\le C m,\\
    \|\nabla R_1\|_2+\|\nabla R_2\|_2\le Cs M,&
       \|K R_0\|_2+\|K R_1\|_2\le Cs m\quad\text{if }a\gtrsim s .
 \end{array}                                                   \tag{G8}
$$
For the spatial estimates use the $m/s$ bound on derivatives of $E_3,W_3$ in $R_0$ and the $s M$ bound in the other two rows. For $k^2 E_4$, one derivative costs $C(m+s M)$ by the last line of (G2). When $a\gtrsim s$ its $K$ derivative costs $Cs m$ since (65) gives $K E_4=q W_4+O(s)|\mathcal Y_4|+O(|\mathcal Y_3|)$, $m\asymp s^2 M$ and $Kk=O(s)$ by rigid covariance. For the other terms use $\|K\mathcal Y_2\|_2\le C(M_2+s M_3)$ by (P3), (G2) on $E_3,W_3$, and bounded derivatives of row coefficients. No $K R_i$ estimate is needed in the small-shear case.

The natural coefficients in (G5)–(G7) and their constituent principal and first lower coefficients have angular derivatives bounded by $CM$ in $L^2$ and by $Cs$ in supremum, in rigidly rotating slots. Indeed the rigid Lie derivatives replace $B,p,K$ by $V,-Up,[R_*,W]$ respectively, including when differentiating their jets. Apply (E3)–(E4) and the order count in §5. The comparison of $K$ with $R_*$ costs at most $j^1 W$ with bounded background jets. In particular $|\mathcal L_K\omega|\le Cs$. For the lower-cost scalars
$$
                    |K\lambda|+|KP|\le C M_2 .                \tag{G9}
$$
It follows that the oscillations of both $\lambda/a$ and $C_*/a$ are $O(s)$, using the signed factorization of $\widetilde A_0$.

We claim
$$
                         |\langle\psi^2\rangle|=o(m^2).        \tag{G10}
$$
Contract (G6) with $K$, and write $\Lambda=(A_*\lambda+B_*P)/\lambda^2$. The important point near cancellation is that $H_*$ is shared by the first coefficients and the error $R_0$. Precisely
$$
  \frac{H_*(K)}{\lambda^2}
       =\frac{1}{A_0}\left(\Lambda-4B_1 P/\lambda-\theta(K)\right).
$$
Hence
$$
   K\psi=\Lambda\psi+\delta,\qquad
        \|\delta\|_2=o(1)(\|\Lambda\|_\infty+1+d/a)m .         \tag{G11}
$$
Use (G5), (G8) and $|P|=d/b$. This estimate holds however small the numerator of $\Lambda$.

If $d/a\to\infty$, $\Lambda$ has size comparable to $d/a^2$ with oscillation $o(d/a^2)$ by the angular estimates. Then $\int\psi K\psi=0$, with $\Lambda$ replaced by its value at a point in (G11), proves (G10). Otherwise pass to $d=O(a)$. Its oscillation now costs at most
$$
                   C(M/a+M_2/a^2)=o(1)
$$
by the $L^2$ coefficient derivative estimates and (G2). Thus $K\psi=\Lambda_0\psi+o(1)(|\Lambda_0|+1)m$ for a constant $\Lambda_0$ on the orbit. By Poincaré and (G3), $|\Lambda_0|\gtrsim1$. Again integrate $\psi K\psi$ to get (G10). There is no choice of an angular frequency or of a phase for the amplitude.

## 4. The two crossings

Set $T_*=\nu\bar\psi+R$. Take one exterior derivative of the exact gradient identity (G6), multiply by $\lambda^2$ and substitute (G6) again. This gives
$$
 (2\lambda\,d\lambda\wedge\omega-\lambda^2 d\omega)\psi
       =\lambda^2 dT_*-\omega\wedge T_*
                                  -2\lambda\,d\lambda\wedge T_* . \tag{G12}
$$
All operations are classical on the punctured tube. The error $R$ has
$$
    \|R\|_2\le Cs m,\qquad \|dR\|_2\le C(m+a s M),\qquad
                         \|\omega\wedge R\|_2\le C a^2 s m .   \tag{G13}
$$
The last estimate uses the **same** $H_*$ in both rows. Its wedge with itself is zero and $H_*\wedge p_e=O(a)$. All other terms have at least two shear factors.

First evaluate on $N,L$. The contribution of $R$ is bounded in norm by $C a s m$ by (G2), (G13). All terms of $\nu\bar\psi$ cost $C a^2 m$ except $\lambda^2 d\bar\psi\wedge\nu$, since the derivatives of $\nu$ are bounded and $\omega\wedge\nu=O(a^2)$. In that term substitute the conjugate of (G6). To within $C a s m$ only
$$
             (\lambda/\bar\lambda)^2\bar B_* C_*
                            (\bar p_e\wedge p_e)\bar\psi
$$
remains. Thus, using $(d\lambda\wedge p_e)(N,L)=i e\lambda$,
$$
     \left\|\frac{\lambda}{a} B_*(e\lambda)\psi
      -(\lambda/\bar\lambda)^2\bar B_*\frac{C_*}{a}\bar\psi
                                          \right\|_2\le Cs m. \tag{G14}
$$
The coefficients vary by $O(s)$ on this orbit by §3, with the same bound for $e\lambda$ using (E4). Freeze them at any one point. The smaller eigenvalue of the Gram matrix of $\psi,\bar\psi$ is $\|\psi\|_2^2-|\langle\psi^2\rangle|\gtrsim m^2$ by (G10). This proves
$$
                       |e\lambda|\le Cs,\qquad |C_*|\le Cs a. \tag{G15}
$$
In particular $|\nu_r|\le Cs a^2$.

Now suppose $a\gtrsim s$. Then $m\asymp s^2 M$. For the part involving $R$ use (G8), (G13) and
$$
             \|R(K)\|_2\le Cs^2 m,\qquad
                          \|\iota_K dR\|_2\le Cs m .           \tag{G16}
$$
Indeed $H_*(K)=O(s)$, $|P|\le Cs$, and a derivative of $R_0$ costs $C m$ with its $K$ derivative costing $Cs m$. In $d(\lambda p_e R_1)$ the potentially large $dR_1$ has coefficient $\lambda P$ upon contraction or is replaced by $K R_1$. In $d(\lambda^2 R_2)$ use $s^2\|\nabla R_2\|_2\le Cs m$. Derivatives of the other factors are bounded, and $K\lambda=O(s^2)$ by (G9).

For the conjugate error, $|\nu|\le Cs^2$, $|\nu(K)|\le Cs^3$, and $|\iota_K d\nu|\le Cs$. The last follows from $\mathcal L_K\nu=O(s)$ and differentiation of $P C_*+\nu_r(K)$ using (G5), (G7), (G15). Furthermore $\|d\psi\|_2\le C m/s^2$ and $\|K\psi\|_2\le C m/s$ by (G6). Thus $\|\iota_K d(\nu\bar\psi)\|_2\le Cs m$. Also the contraction of $\omega\wedge\nu$ costs $O(s^3)$ since $\omega(K)=O(s)$.

Contract (G12) with $K$ and divide by $\lambda^2$. These estimates, (G13) and (G16) bound its right side in norm by $Cs m$. On the left use $\iota_K d\omega=\mathcal L_K\omega-d(\omega(K))$, $|dP|\le Cs$ and $|K\lambda|\le Cs^2$. It follows that
$$
              \|(A_*+2B_*P/\lambda)\,\psi\,d\lambda\|_2
                                                          \le Cs m .
$$
The scalar multiplier in parentheses tends uniformly to $1/2$. By (G3) the gradient is $O(s)$ somewhere and hence everywhere on this orbit since it varies by $O(s)$ in rigidly rotating slots, using (E4). This proves (G1).

## 5. Coefficient ledger

The [endpoint regularity ledger](theorem.md) gives the bounded coefficient derivatives of the full reduced rows. Degree four in (51)–(53) followed by a single gradient costs the same orders as degree five without that gradient. The moving plane in the third line of (G4) takes the first frame derivative and differentiating its coefficients once takes at most one more.

For clarity about the lower cost of the coefficients in (G5)–(G7), assign cost $i$ to an $i$th derivative of $B,p$ and $i+1$ to one of $K,A$. The principal transport coefficients have cost at most one and the zero-order rows at most two. In differentiating the last divergence by $D$ a total of $i$ times, a coefficient on a variation with $j$ slots costs at most $2+i-j$. Indeed differentiating a coefficient adds one, and in replacing a differentiated transport the coefficient uses at most two plus the number of derivatives landing on it. The derivative of the trace eliminated in (52)–(53) has the same bound by (79). Thus the principal and next coefficients of (53) have costs at most three and four, respectively, and those of (52) at most three and four. The other equations cost no more. When reducing $b$ longitudinal or transverse slots to $b'$ by the transports, the new coefficients have cost at most $1+b-b'$, within the same bounds for $b\le3$. Only the principal and one-lower coefficients and first derivatives of principal coefficients enter the multipliers of the degree-three free data. The signed factors in (G5) were obtained by direct multiplication and elimination of a matrix with nonzero limiting determinant, without dividing by $\lambda$. Thus cost four suffices for all angular coefficient comparisons in §3. The rows on $\mathcal Y_2$ need bounded first derivatives only.
