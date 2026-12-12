# A boundary layer excludes force-free shear of one sign and nearby pressures

**CLAIM.** In the first bending scheme considered here a regular force-free cylinder of small increasing pitch crossing 1 on the design torus, with $b=1+\epsilon(r^2-a^2)$, cannot meet the forced second order. This includes all sufficiently small $\epsilon>0$. The same obstruction applies to the pressure and pitch class below, even for negative pressure derivative at the selected leaf and for arbitrary bounded signed indicial ratios. It explains a feature of the pressure tuning in matching.md. It is a perturbative result, with no force-free assumption on a general curved equilibrium.

## 1. Hypotheses and radial coefficients

Use the normalization of [matching.md](matching.md), with the two first modes and any further harmonics as in [location.md](location.md). Require the design radius $a$ to approach $a_0$ with $E(a)=0$ and $b(a)=1$. Write
\[
       b=1+\epsilon s_\epsilon(r),\quad f(0)=1,\quad
       p'=\epsilon P_\epsilon(r),\quad \epsilon\downarrow0 .
\]
Take the cylindrical equilibrium pressure equation, or solve it for $f$ from $p'$. Assume $s_\epsilon,P_\epsilon$ even and odd respectively, real analytic with uniform convergence to $s,P$ on a common complex neighborhood of the disk in the radial variable. Require
\[
 \begin{gathered}
 s<0\text{ on }[0,a_0),\qquad s'(a_0)>0,\qquad
 p'(a)=O(\epsilon^2),\\
 L(r):=\frac{2P(r)}{A}-\frac{4 r f_0^2 s(r)}{A^2}
                  \ \ge c r(a_0-r)\quad(0\le r\le a_0)           \tag{39}
 \end{gathered}
\]
with $c>0$, $A=1+r^2$ and $f_0=1/A$. This includes any $P=0$ with the stated pitch assumptions. The cylinder pressure equation gives $f\to f_0$ analytically on a slightly smaller neighborhood, by the linear equation for $f^2$. For the force-free example $P_\epsilon=0$, $s_\epsilon=r^2-a^2$ the simple stress root persists by the implicit function theorem, so the first-order constraints indeed hold. The same is true if $p'$ is, for example, any fixed multiple of $\epsilon^2 r$. Condition (39) also allows gradients of order $\epsilon$ away from the design leaf.

For the mixed harmonic write $D=1+r^2 b^2$ and $\lambda=b-1$. By substituting $f'/f$ from the pressure equation into (4),
\[
 \frac{V_2}{f^2}=
 \lambda\left[\left(\frac4r-\frac{4rb^2}{A D}\right)\lambda
      -\frac{4rb}{A^2}+\frac{2(1+r^2 b)b'}{A D}\right]
           +\frac{2b(b-2\lambda/A)}{D f^2}p' .                 \tag{40}
\]
In particular $(V_2-4 f^2\lambda^2/r)/\epsilon$ is odd analytic and tends to $L$. Put $T_\epsilon=a f(a)^2 s_\epsilon'(a)^2/A(a)$, with positive limit $T$. The indicial ratio
\[
            \kappa_\epsilon=V_2(a)/(\epsilon^2 T_\epsilon)
                          =2p'(a)/(a f(a)^2 b'(a)^2)
\]
is bounded, and $L(a_0)=0$, $L'(a_0)<0$.

Take the mixed particular solution of matching.md §3 with one additional regular radial correction times $r$ proportional to $r^2$, setting $J_p(a)=0$. The multiplier on this correction at $a$ is $2/A(a)$, and the correction tends to zero because the limiting $J_p$ vanishes identically. The tangential elimination remains regular. With $v$ denoting $r$ times the remaining radial displacement the equation is
\[
    -(F v')'+V_2 v=\mathcal R,
   \qquad \mathcal R=f\lambda C_p-p'J_p,\qquad
             F=\epsilon^2 r f^2 s_\epsilon^2/A ,                \tag{41}
\]
where $C_p$ denotes $2i Z_m-U_m'$ for this particular solution and the first-mode products. As before $C_p\to C$ analytically and in particular $C(a_0)<0$. Here $C_p=O(r^3)$ as a polar coefficient of the two-form and $J_p=O(r^2)$. Consequently $\mathcal R/\epsilon\to f_0 s C$ with $\mathcal R(a)=0$ and $\mathcal R=O(\epsilon r^3)$ at the axis. The mixed Boozer trace at $a$ imposes
\[
                              v(a)=0                            \tag{42}
\]
by (21) and the Jacobian variation of location.md. At constant pressure this is a genuine input from QS.

## 2. A bound from the interior

There are fixed $K,B>0$ so that, for small $\epsilon$,
\[
      V_2>0,\qquad |\mathcal R|\le B V_2
                     \quad(0<r\le a-K\epsilon) .                \tag{43}
\]
Indeed use (39) on interior compact subsets and the positive derivative of $L$ at zero with the odd analytic convergence following (40). Near $a$, the regular term in $V_2/\epsilon$ has derivative bounded above by a negative constant and value $O(\epsilon)$ at $a$. The removed pole term is nonnegative. Hence $V_2\ge c_1\epsilon(a-r)$ there up to $a-K\epsilon$ with $K$ sufficiently large. The vanishing and derivative bounds on $\mathcal R$ then prove (43).

For any $r_1\le a-K\epsilon$ a regular solution of (41) cannot have
\[
                 |v(r_1)|>B,\qquad v(r_1)v'(r_1)<0 .           \tag{44}
\]
Take the real component after normalizing the nonzero product amplitude, if necessary. For $v(r_1)>B$ integrate (41) against $(v-B)_+$ on $[0,r_1]$. The energy and potential terms after subtracting the right side are nonnegative by (43), whereas the resulting boundary term $Fv'(r_1)(v(r_1)-B)$ is negative. The axis term is zero by regularity. Apply the same proof to $-v$ in the other case.

## 3. The crossing forces precisely the forbidden data

Suppose solutions exist on a sequence with $\epsilon\to0$. Pass to a subsequence with $\kappa_\epsilon\to\kappa$. Introduce $z=(a-r)/\epsilon$ and write $u(z)=v(a-\epsilon z)$. Divide (41) by $\epsilon^2 T_\epsilon$. The resulting problem has the form
\[
  -(z^2 G_\epsilon u_z)_z+D_\epsilon u=Q_\epsilon,
      \qquad u(0)=0 .
\]
Here $G_\epsilon(0)=1$, $D_\epsilon(0)=\kappa_\epsilon$ and $Q_\epsilon(0)=0$. On every bounded complex $z$ disk these coefficients converge uniformly to
\[
       1,\qquad \kappa+\gamma z,\qquad \alpha z,
 \qquad \gamma=-L'(a_0)/T>0,\qquad
 \alpha=-f_0(a_0)s'(a_0) C(a_0)/T>0 .
\]
For the first coefficient use $F/(\epsilon^4 T_\epsilon z^2)$ and the simple zero of $s_\epsilon$. For the other two use first derivatives of $V_2/\epsilon,\mathcal R/\epsilon$ near $a$ and their stated values at $a$. The limiting equation has an analytic solution at zero with coefficients
\[
 h_0=0,\qquad
       (\kappa-d(d+1))h_d=\alpha\,\mathbf1_{d=1}
                                             -\gamma h_{d-1},
                           \quad d\ge1 .                         \tag{45}
\]

If $\kappa$ is not $d(d+1)$ for a **positive** integer $d$, the smooth solutions converge on fixed compact real $z$ intervals with their first derivatives to (45). To justify this, the analytic series at zero have uniformly bounded input coefficients on a fixed disk, and the pivots are separated with quadratic growth. The Euler recurrence bound of matching.md §4 applies after dividing by $G_\epsilon$ and fixing the zero constant term. Smooth solutions coincide with these series by the flat homogeneous uniqueness argument there. The uniform positive radius, coefficient convergence and ordinary continuation away from zero give the assertion. This includes $\kappa=0$. The limiting series is entire by (45). Starting with a nonzero first coefficient, the tail has fixed nonzero sign since the multipliers $\gamma/(d(d+1)-\kappa)$ are eventually positive. Thus on the positive ray the solution eventually has arbitrarily large magnitude with derivative of the same sign. At a sufficiently large fixed $z>K$ the nearby solutions force (44), because radial differentiation reverses the sign. This is impossible.

If $\kappa=d_*(d_*+1)$ with $d_*\ge1$, the right side of (45) at $d_*$ is nonzero, including for $d_*=1$. The lower recursions converge, so exact equality $\kappa_\epsilon=\kappa$ eventually precludes a smooth solution at that row. Along a remaining subsequence multiply $u$ by $\kappa_\epsilon-\kappa$. The new coefficients up to degree $d_*-1$ converge to zero and the degree-$d_*$ coefficient tends to the nonzero incompatible right side. Higher pivots are uniformly separated and the same series and continuation proof yields convergence to a nonzero homogeneous limiting solution starting at $z^{d_*}$. Its subsequent coefficient ratios are positive by (45). At any fixed $z>K$ its value and derivative have the same strict sign. Undoing the multiplier makes the magnitude exceed $B$, again contradicting (44).

This proves the stated exclusion for all sufficiently small positive $\epsilon$. No insensitivity to the sign of $L$ is claimed. The successful branch in matching.md has $L\equiv0$, a different leading pressure balance. Decreasing force-free pitch, faster growth of the indicial ratio, different first wave content or a different leading cylinder require other arguments.
