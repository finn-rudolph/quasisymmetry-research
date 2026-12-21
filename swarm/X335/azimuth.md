# Finite harmonics in physical azimuth with a flat exponential scale

**CLAIM.** This obstruction uses the angle of the *physical rotation*, in contrast to the orbit degree in [finite time](finite_time.md). It allows infinitely many harmonics along the field and all values of the pressure gradient. It also covers isodynamic joins.

**Statement.** Use the smooth nonvanishing field, regular flux collar and rotational inner side of the brief. Suppose all the exterior lines close. In cylindrical components suppose $B$ has only finitely many Fourier modes in physical azimuth on a full exterior collar. In the rotational flux coordinate $s$ of its angular average, measured from the join as specified below, assume for some
$$
     f(s)=s^\beta\exp(-c/s^\nu),\qquad c,\nu>0,\quad\beta\in\mathbb R,
$$
that every positive mode $k$ has the form $f(s)^k$ times a smooth coefficient up to $s=0$, with at least one such coefficient nonzero on the join. Then these hypotheses are impossible.

Thus even choosing the poloidal waveform and all speeds freely, this kind of finite harmonic formula cannot work. In particular different flat exponential rates are allowed. For a finite sum of such terms one can take the least exponential rate per harmonic number, then the least power per harmonic number among ties, provided the resulting coefficients are smooth. Exponentially smaller terms are harmless. The theorem requires this regularity after factoring in a rotational chart. It does not exclude arbitrary smooth flat coefficients. A trigonometric polynomial *in a label of the deformed coordinates* need not have finite physical azimuthal degree.

## 1. Coordinates and leading coefficients

An azimuthal joining field is covered by [X167, ends Theorem 3](../X167/ends.md#2-a-plateau-of-azimuthal-homology). Otherwise the angular average $B_a$ has nowhere zero meridional velocity on a short collar. The average is solenoidal. Its meridional flux $s$ is given up to constant and sign by integrating $\rho(B_a^\rho\,dZ-B_a^Z\,d\rho)$ with $Z$ physical height. The form is closed with zero period by tangency on the joining meridian. Take $s=0$ there and choose positive sign outwards. A smooth regular relabeling can equally be used if the factored-coefficient hypothesis holds in that label.

Take $t$ of period $2\pi$ on the meridian, proportional to time along $B_a$, starting on a transverse curve. Let $\alpha$ be physical azimuth minus the azimuthal phase of $B_a$ from the initial section. On the resulting chart $X(s,t,\alpha)$,
$$
 B_a=b(s)\partial_t,\quad b>0,\qquad
 X_\alpha=\partial_\phi,\qquad
 \det(X_s,X_t,X_\alpha)=H(s)\ne0
$$
by solenoidality. All metric coefficients $g_{ij}$ are independent of $\alpha$. Work on a fixed interval of $t$ covering the needed number of circuits, irrespective of the azimuthal twist. On the join the tangential metric has entries
$$
                 \begin{pmatrix}F&m\\m&R\end{pmatrix},
                 \qquad R=\rho^2 ,
$$
where $m$ is constant by angular momentum conservation. Write $b=b(0)$ when working on this surface. Both $m$ and the derivative of $g_{t\alpha}$ in $s$ are independent of $t$ at zero, since the nonrotational modes are flat and the angular equation for $B_a$ holds to all orders there. Passing from physical cylindrical components to chart components just multiplies a $k$-th coefficient by a smooth matrix and a phase, preserving the hypothesis.

Let $B_k^i=f^k u_k^i(s,t)$ be a positive Fourier coefficient in $\alpha$, with $u_k^i$ smooth in the chart. Set
$$
        d=f/f'=\frac{s^{1+\nu}}{c\nu+\beta s}=o(s),\qquad D=z\partial_z .
$$
Here $z$ is a formal variable, and later a complex variable. Use $N$ for the largest positive index. For any expression, take the $k$-th positive mode divided by $f^k$, keeping the mean as the constant term. In products, on the finite degree ranges used here, any interaction involving a strictly negative index has a surplus factor at least $f^2$. Such errors are flat even after any fixed number of derivatives or divisions by powers of $d$. Thus the leading products are ordinary polynomial products of the nonnegative coefficients. For angular differentiation use $iD$. For radial differentiation an extra $D/d$ acts on factored coefficients.

Divergence reads
$$
             k u_k^s/d=-\partial_t u_k^t-ik u_k^\alpha
                              -\partial_s u_k^s-(H'/H)u_k^s .        \tag{1}
$$
In particular $u_k^s=O(d)$, so $u_k^s$ and its first $s$ derivative vanish at zero. In fact (1) shows $u_k^s/d$ is smooth as well. Let
$$
 P(s,t,z)=\sum_{k=1}^N u_k^t z^k/k,\quad U=b(s)+DP,\qquad
 V(s,t,z)=\sum_{k=1}^N u_k^\alpha z^k .
$$
For now suppress the argument $s$ for evaluation at zero. Then the polynomial of $B^s/d$ at zero is $-P_t-iV$. The effective operator for taking a derivative along $B$ on a factored smooth scalar at the endpoint is therefore
$$
                      {\cal L}=U\partial_t-P_t D .                \tag{2}
$$
Indeed the $iV D$ from the angular derivative cancels. Terms with an ordinary radial derivative carry the small factor $B^s$ after factoring.

For the total pressure $Q=p+|B|^2/2$ use
$$
       \partial_i Q=B\big(g_{ij}B^j\big)-\tfrac12 (\partial_i g_{j\ell})B^j B^\ell .
                                                                    \tag{3}
$$
The positive modes of this gradient have degree at most $2N$ in the factored convention, and are smooth after factoring by (1). For $Q$ itself use the $\alpha$ component divided by $ik$. Then the $s$ equation shows $Q_k/f^k=O(d)$ for every $k>0$, and $Q_k/(d f^k)$ is smooth by the equation. At the join $\bar Q=p(0)+b^2 F/2$, where the bar denotes the angular mean in $\alpha$. Also $\partial_s\bar p$ is independent of $t$ at zero, by $Bp=0$ and flatness. Consequently angular momentum $B\cdot X_\alpha$ and energy $|B|^2/2-Q$ give two polynomial invariants of (2),
$$
 I=m U+R V,\qquad
 E=\tfrac12\big[F(U^2-b^2)+2m U V+R V^2\big] .
                                                                    \tag{4}
$$
Indeed (3) for $i=\alpha$ says $B(B\cdot X_\alpha)=Q_\alpha$, with zero limiting right side, and $B p=0$ gives the other identity. The subtracted mean $p(0)$ is constant.

## 2. A polynomial constraint and the return map

The polynomial $P$ at zero is independent of $t$. To prove it, note that some invariant $A=I$ or $E$ must be nonconstant in $z$ at some $t_0$. Otherwise $I=b m$, $E=0$ give $(F-m^2/R)(U^2-b^2)=0$, then $U=b,V=0$ identically, contrary to the hypothesis. The coordinate
$$
                         \chi=z\exp(P/b)
$$
is also invariant by (2). It is invertible near $z=0$, with derivative one there. In $(t,\chi)$ the operator is $U\partial_t$ at fixed $\chi$, so $A$ depends only on $\chi$. For any $t$ compare with $t_0$ at the same $\chi$. Then $A(t,z)=A(t_0,z_0)$ makes $z_0$ algebraic over $\mathbb C(z)$. Thus $(P(t,z)-P(t_0,z_0))/b$ and its exponential $z_0/z$ are both algebraic. The first is constant. Otherwise algebraic dependence would give a nontrivial polynomial identity in $w,e^w$ on an open set, impossible by analytic continuation and positive real growth. It vanishes at zero. Therefore $z_0=z$, proving the assertion. It follows that $U,I,E$ are independent of $t$ and
$$
                         V(t,z)=\frac{I(z)-mU(z)}{R(t)} .
$$

By straightening the transverse flux measure as in [the return argument](shells.md#1-reduction-to-a-band-of-fixed-rational-slope), there is a fixed number $M$ of meridian turns after which the actual flow returns to the starting point. Indeed the supplied rotational inner leaves have meridional circulation at the join and the actual outer tori are small graphs over it, with $t$ increasing along the field. The first return on each transverse circle is a translation in the integrated density. Its continuous rational rotation number is constant. We use $0\le t\le T=2\pi M$. Because of this return, the final $\alpha$ equals the starting $\alpha$ up to a shift depending only on the initial $s$, allowing continuous lifts of phases. The shift is from the mean chart, and the final $s$ equals the initial $s$.

We justify extracting the leading positive harmonics of this return. The following detail also applies to the angular momentum integral below. Fix a small initial value $s_0>0$ with $d_0=d(s_0)$ and $f_0=f(s_0)$. Write
$$
                 s=s_0+d_0 x,\qquad \alpha=a+\eta .
$$
Use $t$ as independent variable with $x,\eta$ initially zero. Introduce a real auxiliary parameter $\epsilon$ by replacing every factor $f(s)^k e^{ik\alpha}$ with
$$
             \epsilon^k e^{ik a}
                    (f(s)/f_0)^k e^{ik\eta}
$$
and doing the conjugate replacement for negative modes. This recovers the actual system at $\epsilon=f_0$. In the ODE $x_t=B^s/(d_0 B^t)$, $\eta_t=B^\alpha/B^t$ all coefficients are uniformly smooth on bounded $x,\eta$ for small $s_0$. In fact $d(s_0+d_0 x)/d_0\to1$ and $f(s_0+d_0 x)/f_0\to e^x$ with every fixed number of derivatives in $x$, by the explicit formulas or integrating the logarithmic derivative. Equation (1) supplies the regular quotient for the first ODE. On a fixed small real parameter interval the orbits stay in a bounded box for $0\le t\le T$, since the right side is $O(\epsilon)$ there and the denominator stays away from zero. All fixed Taylor orders in $\epsilon$ and their remainders are then uniformly bounded by differentiating the ODE.

At order $j$ the Fourier index in $a$ is at most $j$ in absolute value, by multiplication and Taylor expansion in $x,\eta$. To find the index $+j$ at that order keep only positive input modes and write $z=\epsilon e^{ia}$. In taking the limit $s_0\to0$ this gives the formal ODE
$$
         x_t=-iV(t,Z)/U(Z),\qquad \eta_t=V(t,Z)/U(Z),
                         \quad Z=z e^{x+i\eta}.
$$
Here $P_t=0$ was proved above. Thus $Z=z$. At every index $j>0$, the actual terminal $\eta$ has zero Fourier coefficient. Divide by $f_0^j$ and let $s_0\to0$. Orders below $j$ cannot enter, and the Taylor remainder through $j$ tends to zero after division. This shows every positive coefficient of
$$
            \eta(T)=\frac{I-mU}{U}\int_0^T \frac{dt}{R(t)}
$$
vanishes. Its constant term is zero too. Hence $V=0$, $I=mU$ and $U$ is nonconstant in $z$. Now (4) requires $F$ to be constant along the joining orbit.

## 3. First variation and the final obstruction

In (1) the quotient $u_k^s/d$ now vanishes at zero by $P_t=V=0$. Thus $u_k^s=O(sd)=o(s^2)$ and $\partial_s u_k^s=o(s)$ by smoothness. It follows that (2) acts to **first order in $s$** with the corresponding $U(s),P(s)$ and an $o(s)$ error. Indeed the ordinary radial derivative terms are multiplied by $O(sd)$, and the last two terms on the right of (1) are $o(s)$. The angular derivative of $Q$ is $O(d)=o(s)$ after factoring. The two invariants (4) consequently hold to first order, with $F,m,R,b,U,V$ varying with $s$. For energy, the mean $\bar p$ has zero $t$ derivative to first order, and all positive coefficients of $Q$ are $o(s)$ in the factored convention.

Use subscripts 1 for the $s$ derivative at zero, and set $H_1(t)=\partial_s g_{tt}(0,t)$. With endpoint notation for $F,m,R,b,U$ as before,
$$
 \begin{split}
       U\partial_t I_1&=(P_1)_t\,m DU,\qquad
       U\partial_t E_1=(P_1)_t\,F U DU,\\
 I_1&=m_1 U+m U_1+R V_1,\\
 E_1&=H_1(U^2-b^2)/2+F(U U_1-b b_1)+m U V_1 .
 \end{split}
$$
For $m\ne0$, subtract $(F U/m)$ times the first equation from the second. This gives
$$
          \frac{U^2-b^2}{2U}\partial_t H_1
                      +\partial_t\big[(m-FR/m)V_1\big]=0 .
$$
The second term is polynomial in $z$ while the first factor has a pole at any root of the nonconstant $U$. Hence $H_1$ is constant. For $m=0$ the energy equation with $U_1=b_1+D P_1$ gives
$$
        D\big((P_1)_t/U\big)
           =-\frac{\partial_t H_1}{2F}\,(1-b^2/U^2).
$$
A logarithmic derivative operator $z\partial_z$ applied to a rational function has zero Laurent constant term at infinity. The parenthesis on the right has constant term one, again forcing $H_1$ constant.

Consequently $h=X_s\cdot X_{tt}$ is a nonzero constant on the join. In fact (3) at zero gives $b^2 h=\partial_s\bar p+b b_1 F+b^2 H_1/2$. If this vanished, the entire gradient of $Q$ would vanish on the join. A straight line with nonzero constant velocity cannot be contained in a compact torus.

Write $W$ for the polynomial of limiting positive coefficients $Q_k/(d f^k)$, with zero constant. Take the positive part of the radial equation (3) at the endpoint. The right side in the polynomial convention is
$$
              (U^2-b^2)(\partial_t g_{st}-\tfrac12\partial_s g_{tt})
                   =h(U^2-b^2)
$$
by $P_t=V=0$, so $D W=h(U^2-b^2)$. In particular $W$ is independent of $t$. Integrate the exact equation of angular momentum over the whole closed line,
$$
                          \int_0^T Q_\alpha/B^t\,dt=0 .
$$
Divide first by $d_0$ and use the extraction of §2 on this integral, valid with the same uniform bounds by smoothness of $Q_k/(df^k)$. The limiting positive-mode ODE now has $x=\eta=0$ identically. Hence every positive coefficient of
$$
                      iT h\, (U^2-b^2)/U
$$
vanishes. This contradicts nonconstancy of $U$. It completes the obstruction for all types of join in the statement.

**Limit of the argument.** The polynomial assumption entered in comparing invariants at two times, then in using a pole or a Laurent coefficient at infinity. A function with infinitely many physical harmonics can have a nontrivial reparametrization by the characteristic coordinate $\chi$. This proof does not treat the latter class or an exterior without closed return.
