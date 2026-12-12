# Inverting the projected equations and the trace

Use (7) in [construction.md](construction.md) and the coordinates and estimates of [bulk.md](bulk.md). The action chart makes $P$ commute with horizontal differentiation. The auxiliary time $t$ normalizes one complex coefficient on each of two opposite edges.

## 1. Interior reduction

Write $u=Qv$, $\xi=T\eta$. The zero-mean part of (7) in the bulk is equivalent to
\[
 \xi=H(l-Du),\qquad
 {\cal L}u=M^{-1}D_i(M(H l)_i)-T f,\qquad Q\eta=T^{-1}\xi.        \tag{15}
\]
Indeed apply $T$ to the divergence equation, recover it using zero mean, and invert the second equation on $Q$. Arbitrary $Q$ Dirichlet data for $u$ are allowed. The mean variables $P\eta,Pv$ are determined by the linearization of (2), pointwise on the disk. In variables $(\eta,\epsilon v)$ the matrix for this mean system, after division of the right side by $\epsilon$, is
\[
 P[R(\tau)^t(W_1/\epsilon,W_2/\epsilon,V)]=I+O(\epsilon).
\]
When $d_0=0$ the solution satisfies on the boundary
\[
 \|P\eta\|_w+\|\epsilon P v\|_w\le C\epsilon(\|T^{-1}\xi\|_w+\epsilon\|u\|_w).
                                                               \tag{16}
\]
This follows by subtracting the identity inside the projection of the zero-mean unknowns.

Solve first with zero boundary value of $u$ for the given bulk data and $d_0$, moving its contribution to the boundary right side. It remains to solve with $l=f=d_0=0$. Let $P_0$ be ordinary $t$ average and $Q_0=1-P_0$. Use $z=Q_0z$ as the free boundary variable and prescribe $u|_{\partial D}=Qz$. This parametrizes all $Q$ data. Apply $Q_0 a^2 T$ to the scalar boundary equation of (7), including its right side. This is equivalent since $a^2 T w$ constant implies $\partial_t w=\mathrm{const}/a$, with zero integral only for constant zero on the real chart. The desired operator on $z$ is
\[
 {\cal P}z=Q_0 a^2 [\epsilon T^2 u+ L\cdot\xi+
                              (T L)\cdot(T^{-1}\xi+P\eta)] .     \tag{17}
\]
All unmarked expressions in the trace calculations are evaluated on $r=1$.

## 2. Boundary coefficients

Use components $r,s$ in the outward and increasing angular directions. We have $L=(\cos s,-\sin s)+O(\epsilon)$, $g=I+O(\epsilon)$ and $T L=O(\epsilon)$ with many derivatives. Set
\[
 A=-a^2\left(L_r-L_s g_{sr}/g_{ss}\right)\sqrt{\det G},
 \qquad C=-a^2 L_s/g_{ss},\qquad {\cal D}=A+i C.                 \tag{18}
\]
Then $\mathcal D=-e^{-is}+O(\epsilon)$, and
\[
 \|{\cal P}z-Q_0(\epsilon\partial_t^2 z+A|D_s|z+C\partial_s z)\|_w
    \le C_1\epsilon(\|U z\|_w+\|J_s U^{-1}z\|_w).                \tag{19}
\]
To see this, $\xi_r=-\Lambda Qz$, so (9) applies. Replacing $Qz$ by $z$ in the leading term costs $C\epsilon\|J_s U^{-1}z\|_w$ since $P z=\langle(a-1)z\rangle_t$. The same replacement is allowed in the tangential derivative. In the tangential equation
\[
 g_{ss}\xi_s+g_{sr}\xi_r=-\partial_s Qz+c_s T Qz+
                    (P[(g-I)\xi])_s-\lambda (J T^{-1}\xi)_s
\]
the last two terms cost $C\epsilon\|U^{-1}\xi\|_w$ by the time-weight gain in [bulk.md §2](bulk.md). Multiplication by bounded smooth coefficients in these strip norms, also with weights $U^{\pm1}$, follows by applying the shift estimate there on each edge. In particular $\|U^{-1}\xi_r\|_w$ is bounded by $C(\|J_s U^{-1}z\|_w+\epsilon\|U z\|_w)$ using (9), and the tangential equation gives the analogous estimate for $\xi_s$ by absorption. Also $\|T^{-1}\xi\|_w\le C\|U^{-1}\xi\|_w$. These bounds handle (16) and the $T L$ term. Finally $a^2 T^2 z=\partial_t^2 z-a_t Tz$. This proves (19).

Impose the normalization, with a real $x=\pi+O(\epsilon)$,
\[
 {\cal D}(x-iw,t)=d>0\quad\text{independent of }t,\qquad
 d=e^{-w}+O(\epsilon).                                        \tag{20}
\]
The conjugate condition holds for $A-iC$ on $s=x+iw$. A time change in [iteration.md](iteration.md) achieves both. All principal coefficients except the $a^2$ factor in (18) are intrinsic to the action chart. In particular the derivative in $L$ is at fixed action with the indicated mean horizontal correction. Under $\tilde t=t+\rho(y,t)$ the new coefficient at $\tilde t$ is the old one divided by $(1+\rho_t)^2$. The phase choice $x$ ensures a positive real number. Just obtaining a constant complex value would move the center of the following estimate.

## 3. A two-sided shift model

Translate $s$ by $x-\pi$ to bring the normalization to $\pi-iw$. The coefficient remains within $O(\epsilon)$ of $-e^{-is}$. Replace $\mathcal D$ on positive $s$ modes by $-d e^w e^{-is}$ and $A-iC$ on negative modes by its real-chart conjugate. At $j=0$ only the time term acts. The model shifts either sign of $j$ by one toward zero. On $t$ frequency $n\ne0$, split the output at zero equally between two half-lines and solve separately. On the positive half-line, putting $v_j=(-1)^j e^{w(j+|n|)} z_{jn}$, the equation becomes
\[
 d(j+1)v_{j+1}-\epsilon n^2 v_j=g_j,\quad j\ge0 .                \tag{21}
\]
Use the same convention with $|j|$ on the other half-line. Add the two resulting $v_0$ values. This is valid since the constant angular input has no shifting term.

Here is the estimate, a simplified variant of [X141 §§4–5](../X141/proof.md). Let $\gamma=\epsilon n^2/d$, $S v_j=v_{j+1}$, $J_0 v_j=j v_j$. Divide by $d$. On finitely supported sequences the adjoint of $D_0=S J_0-\gamma$ satisfies
\[
 \|D_0^* v\|^2\ge\sum_{j\ge0}[(j+1-\gamma)^2+\gamma]|v_j|^2.
\]
Expand the square and use $2|v_j v_{j+1}|\le |v_j|^2+|v_{j+1}|^2$. This dominates $c(1+\gamma)\|v\|^2$. Represent the functional $D_0^*v\mapsto\langle v,g\rangle$ on the closure of the range of the finite tests. This gives a linear solution with $\sqrt{1+\gamma}\|v\|\le C\|g\|$. Its $J_0 v$ is square summable by the equation at fixed $\gamma$. The forward square expansion gives
\[
 \|D_0 v\|^2\ge\|(J_0-\gamma)v\|^2-\gamma\|v\|^2 .
\]
Thus $(J_0-\gamma)v$ and $(S-I)J_0 v=D_0 v-(J_0-\gamma)v$ are controlled as well.

Define $\|z\|_Z$ by taking the square sum over the nonzero $n$ and the two weighted half-lines of
\[
 (1+\sqrt\gamma)\|v\|,\qquad
 \|(J_0-\gamma)v\|,\qquad
 \|(S-I)J_0 v\| .                                             \tag{22}
\]
Include the actual zero angular coefficient in both halves. Combining $v_0$ after the solve is bounded in this norm, since its contribution to $(S-I)J_0$ is zero. This gives a right inverse of the model into $Z$, uniformly in all small $\epsilon$ and all indicated widths. In particular
\[
 \sqrt\epsilon\|U z\|_w+\|J_s U^{-1}z\|_w\le C\|z\|_Z
\]
by $j/(1+|n|)\le |j-\gamma|+C\epsilon |n|$ on a half-line.

## 4. Perturbation and solution

In the translated convention $E=\mathcal D+d e^w e^{-is}$ vanishes at $\pi-iw$ and is $O(\epsilon)$ through one derivative. On the lower $s$ edge its modulus is bounded by $C\epsilon |1+e^{-i\operatorname{Re}s}|$, uniformly on either $t$ edge. Multiplication of $|D_s|z_+$ by that last angular factor in $L^2$ is controlled by the last term of (22) by Parseval, where $z_+$ denotes the positive modes. On the opposite edge these modes with one derivative cost $C_W\|z\|_w$ by exponential suppression. The conjugate argument works for negative modes. Hence the principal perturbation has norm $O_W(\epsilon)$ from $Z$ into the output strip. The remainder of (19) costs $O(\sqrt\epsilon)$. For sufficiently small $\epsilon$ the right inverse composed on the right of the full operator gives identity plus a contraction error. Invert by a geometric series. All constructions can be chosen real by conjugate symmetrization. The estimates first apply to finite sums, which are dense in (22) by cutting time first and then space. The interpreted equations hold on every smaller strip.

This solves (7) including its mean gauge. Bounds for ordinary derivatives of the correction with loss of strip width are given in [iteration.md](iteration.md).
