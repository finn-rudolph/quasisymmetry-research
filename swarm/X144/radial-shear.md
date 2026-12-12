# At fixed nonzero shear, all radial jets at a QS torus

**Additional CLAIM, internally checked.** With an arbitrarily small *negative* slope of the transform as in [formal-shear.md](formal-shear.md), the MHD equations and the QS trace can be solved to infinite order in distance from the design surface. The solution can simultaneously match the full-disk shear expansion of that file to every order in shear. This file proves the radial recursion. [surface-shear.md](surface-shear.md) proves the initial surface solve, and [flat.md](flat.md) gives smooth realization and exact scope. There is no claim that the radial series converges.

## 1. Coordinates and equations

Keep $m$ fixed sufficiently large and odd. Near the design torus use $x=s(y)$ of formal-shear.md and the ordinary polar angle $\theta$ of $y$ as coordinates. The surface is $x=0$. The letter $s$ will not denote an angle here. Take
\[
 \Omega=k(x,\theta)\,dx\wedge d\theta,\quad
 \omega(x)=\gamma\rho(x)/R(x),\qquad w=\omega/k,\qquad
 D=\partial_\tau+w\partial_\theta,\qquad p=\gamma x .
\]
Here $k>0$, $\rho$ is the profile in (5) of formal-shear.md, with $\rho(0)=0$, $\rho'(0)=1/C$, and $R(0)=1, RR'=-\gamma H$. The constants $C>0,H(0),H'(0)$ will be fixed by the initial surface problem. The higher derivatives of the profiles can be freely specified subject to these relations. At $x=0$ put $a_0=\omega'(0)=\gamma/C$.

Use an orientation with $\det(X_\tau,X_x,X_\theta)>0$. Write
\[
 V=X_\tau,\quad U=X_\theta,\quad W=V+wU,\quad
 h=W\cdot V,\qquad b=W\cdot U/h,\qquad v=W\cdot X_x/h .
\]
Here $b$ is the **unscaled** coefficient of $d\theta$. We require
\[
 \det(V,X_x,U)=k h/R,\qquad
 B=R W/h,\qquad B^\flat=R(d\tau+b\,d\theta+v\,dx).
\]
The flux two-form is closed since $kw=\omega(x)$. Equation (2) of formal-shear.md becomes
\[
 \partial_\tau b=0,\qquad
 D(Rv)=R'+w(R b)_x+\gamma h/R .                               \tag{1}
\]
Write $\Pi$ for time average and $Q=1-\Pi$. Prescribe the mean $\bar v=\Pi v$ as arbitrary radial jets. The oscillatory equation
\[
    (\partial_\tau+w\partial_\theta)Qv=\gamma Qh/R^2          \tag{2}
\]
is triangular in powers of $x$ because $w(0,\theta)=0$. At each order invert $\partial_\tau$ on zero-mean functions. The remaining scalar equation is
\[
 \mathcal M=\Pi h-H+\frac{\rho}{k}
                         \left[(R b)_x-R\partial_\theta\bar v\right]=0 .
                                                                    \tag{3}
\]
It is regular even at $\gamma=0$ and is equivalent to the time mean of (1) when $\gamma\ne0$. It is also the mean equation imposed in the formal construction.

## 2. Solving for the radial derivative given the density

Define
\[
 E_0=\partial_\theta-b\partial_\tau,\quad A=U-b V,\quad
 \ell=A\cdot A,\qquad d=1+wb,\qquad G=\ell/h,\qquad
 N=\frac{U\times V}{|U\times V|}.
\]
Here $A$ is a vector, unrelated to the trace amplitude. With one more scalar $\eta$ write
\[
 X_x=v V+\eta A+q N,\qquad q=\frac{k h}{R|U\times V|}.
\]
This enforces the determinant and radial covector equations. Prescribe $\bar\eta=\Pi\eta$ arbitrarily. The derivative of $b$ obeys
\[
 b_x=E_0 v+G\left[D\eta+\frac{w^2 b_\theta-w_\theta}{d}\eta
                      -\frac w d Dv+\frac{w_x}{d}\right]
                         -\frac{2q}{h}N\cdot DA .              \tag{4}
\]
To check this, multiply by $h$ and differentiate $W\cdot U/h$. This gives
$A\cdot(D X_x+w_x U)+W\cdot E_0 X_x$.
Use $A\cdot V=-w\ell/d$, $A\cdot U=\ell/d$, $W\cdot A=0$ and
$DA-E_0W=-w b_\theta V-w_\theta U$ from $\partial_\tau b=0$. The $v$ terms with no derivative on $v$ cancel by differentiating $W\cdot A=0$ in time. The formula follows. In the induction these identities need only hold up to the order already solved for $b$.

Given $k$ through degree $n$ in $x$, and $X,b$ through degree $n$, we know $w$ through degree $n+1$, including its coefficient from $k_n$. Subscripts $n$ here and below mean coefficients of $x^n$, without a factorial in the expansion. Use (2) to find $v_n$. In (4) divide by $G$, require $b_x$ to be time independent, and take the time mean to solve for $(b_x)_n$ with multiplier
$\Pi(1/G)|_{x=0}>0$. Indeed only $\partial_\tau\eta_n$ occurs at the new order on the right among the $\eta_n$ terms, and its mean vanishes. Take a centered primitive to obtain $Q\eta_n$ from the remaining equation. Then obtain $X_{n+1}$ by division by $n+1$ in the formula for $X_x$. Equation (4) ensures that $b$ evaluated from this embedding is the solved coefficient through degree $n+1$. This is because the insertion of $\partial_\tau b=0$ in deriving (4) used only the coefficients through degree $n$.

## 3. Compatibility at the first step

In this section all symbols in expressions without arguments are evaluated at $x=0$. Here $h=|V|^2$, $d=1$, $q=k q_0$, $q_0=\sqrt{h/\ell}$. Let $k=k_0$ equal the positive required angular density
\[
 k=\frac{\chi'(\theta)+m b}{4+m I},\qquad I=\langle b\rangle_\theta,
 \qquad\chi=4\theta-z(\theta).                                 \tag{5}
\]
We impose $\partial_\tau b=0$ and the full strength trace of phase.md on this surface. In particular $\Pi h=H(0)$ is constant, so (3) holds at order zero. Define, with centered primitives in **physical** $\tau$,
\[
 \begin{split}
 K&=\Pi(1/G),\qquad v_1^*=\partial_\tau^{-1} Qh,\\
 L&=-2\Pi(q_0 N\cdot\partial_\tau A/\ell)/K,
 & T_1&=\Pi(G^{-1} E_0 v_1^*)/K,\\
 Z&=\partial_\tau^{-1}\left[L/G+2q_0 N\cdot\partial_\tau A/\ell\right],
 & Y&=\partial_\tau^{-1}\left[1/(K G)-1\right],\\
 P_1&=\partial_\tau^{-1}\left[(T_1-E_0 v_1^*)/G\right].
 \end{split}                                                    \tag{6}
\]
Equations (2),(4) at degree zero give
\[
 \begin{split}
 v&=\bar v+\gamma v_1^*,\\
 b_x&=\partial_\theta\bar v+k L+a_0/(k K)+\gamma T_1,\\
 \eta&=\bar\eta+k Z+(a_0/k)Y+\gamma P_1.
 \end{split}                                                     \tag{7}
\]
The mean derivative of $h$ is
\[
 (\Pi h)_x=-2\Pi[(\partial_\tau V)\cdot X_x]+(a_0/k)b H(0).
\]
The coefficients of $\bar v,\bar\eta$ are zero by periodicity, $\partial_\tau b=0$ and $\partial_\theta\Pi h=0$. Put
\[
 \begin{split}
 D_0&=-2\Pi[(\partial_\tau V)\cdot(Z A+q_0 N)],\\
 D_Y&=-2\Pi[(\partial_\tau V)\cdot Y A]+b H(0),\\
 D_1&=-2\Pi[(\partial_\tau V)\cdot(v_1^* V+P_1 A)] .
 \end{split}
\]
The condition $\mathcal M_1=0$ is therefore
\[
 H'(0)=
 kD_0+\frac{a_0}{k}D_Y+\gamma D_1+
 \frac1C\left[L+\frac{a_0}{k^2 K}
                 +\frac{\gamma}{k}(T_1-H(0)b)\right].          \tag{8}
\]
At zero shear $L$ and $kD_0$ are exactly the current and period derivative $L,D$ of phase.md on the selected torus. In fact its $\mathfrak L=L/m$ and $\mathfrak D=\epsilon^2 kD_0/(2u)$ identically by the tangential formulas. In particular $D_0$ is strictly positive for that solution at fixed sufficiently large $m$. The value of $C$ is from formal-shear.md, so (8) at zero shear holds by phase.md. The new initial surface solve for (8) at small finite $\gamma$ is given in [surface-shear.md](surface-shear.md).

## 4. Higher coefficients of the mean equation

Suppose now $n\ge1$. All quantities on the right in the next displays, except the varied coefficient, use the initial circle values. Vary just $k_n$ by $\delta k_n$, keeping all earlier coefficients fixed, including $X_n,b_n$. The variation in $w$ starts at degree $n+1$, with coefficient $-a_0\delta k_n/k^2$. Thus $v_n$ does not change. From (4) or (7), the only terms changed in the degree-$n$ equation for $(b_x)_n,\eta_n$ arise from $q_n$ and $(w_x)_n$. Consequently
\[
 \begin{split}
 \delta (b_x)_n&=\left(L-\frac{(n+1)a_0}{k^2 K}\right)\delta k_n,\\
 \delta X_{n+1}&=\left[\frac{Z A+q_0N}{n+1}
                              -\frac{a_0}{k^2}Y A\right]\delta k_n,\\
 \delta(\Pi h)_{n+1}&=\left[\frac{D_0}{n+1}
                              -\frac{a_0}{k^2}D_Y\right]\delta k_n .
 \end{split}                                                      \tag{9}
\]
For the last line use $h=|V|^2+w U\cdot V$ with $w_0=0$. In particular no derivative of $\delta k_n$ in the meridian direction enters. Inserting (7),(9) into (3), the $L$ terms cancel. The coefficient of $\delta k_n$ in $\mathcal M_{n+1}$ is
\[
 \boxed{\displaystyle
 \frac{D_0}{n+1}
 -\frac{a_0}{k^2}D_Y
 -\frac{(n+2)a_0}{C k^3 K}
 -\frac{\gamma}{C k^2}(T_1-H(0)b).}                           \tag{10}
\]
There are no higher powers of $k_n$ in this equation since $n\ge1$ and $\rho_0=0$. For $\gamma<0$ the term linear in $n+2$ is **positive**. The other two terms proportional to $\gamma$ are bounded in absolute value by $c_1|\gamma|$ with a uniform constant on the surface neighborhood at fixed $m$. In that neighborhood the sum of the first and third terms is bounded below by
$c_2/(n+1)+c_3(n+2)|\gamma|$ with $c_2,c_3>0$. For large enough $n$ the third term absorbs the errors. On the finitely many remaining orders the first term suffices for all sufficiently small $|\gamma|$. This proves strict positivity simultaneously at all orders. Even the reciprocal bound $O(n+1)$ holds uniformly as $\gamma\uparrow0$.

Hence each further scalar equation (3) uniquely determines $k_n$ pointwise, then §2 completes the next step. All the solutions are smooth in the angular variables. At each fixed order the solution operations, with $\bar v,\bar\eta$ and the profiles prescribed, are smooth in the initial data and parameters down to $\gamma=0$, using finitely many angular derivatives. One can equally compare Taylor coefficients of a family asymptotic in $\gamma$ by ordinary multiplication, division and differentiation in space. This property will identify the two expansions in [flat.md](flat.md).

No assumption is made on a common radius of convergence in $x$. In particular solving (2) by a power series at $w=0$ does not solve it on an interval of irrational and rational slopes.

