# A complex orbit test for closed formulas

**Theorem. CLAIM for review.** On a closed-line exterior retaining enough complex continuation **along the orbits**, there can be no smooth loss of rotation at a nonazimuthal join under the following hypotheses. The test only uses the position and normalized time on a single rotational orbit and a domain of analyticity. There is no assumption of radial analyticity. It applies to many rational formulas after a nonlinear change of phase. It also detects an obstruction to continuing the Kepler or oscillator chart directly into a nonrotational collar.

Use the smooth section chart of [the periodic argument](periodic_beltrami.md#1-coordinates) on $0\le r\le d$. Write $y=(r,\alpha)$, $t$ the normalized magnetic time of period $2\pi$, $X(y,0)=\Sigma(y)$ an equivariant section, $B=b(y)X_t$, $p=p(y)$. The label $\alpha$ rotates the section, $r$ is transverse to the join, $b>0$. Work on a cover if necessary. Let
$$
      T=X_t,\quad U=X_\alpha,\quad E_r=X_r,\qquad
      g=T^2,\quad R=U^2,\quad I=T\cdot U,\quad H=g R-I^2 .
$$
Here and below squares and dots use the complex bilinear extension of the Euclidean metric. A subscript 0 denotes the joining orbit at $r=0$. There $U$ is the physical rotation generator, $R_0$ is squared cylindrical radius and $I_0$ is a real constant including possibly zero. Constancy follows by the azimuthal component of the tension equation. Write bars for **real time** averages and put
$$
                       g_\sharp=\frac{\overline{g_0/H_0}}
                                             {\overline{1/H_0}}>0 .
$$
All these joining scalars are independent of $\alpha$.

We allow an arbitrary increasing real orbital phase $\theta$ with $t=t(y,\theta)$, $t(y,0)=0$ and $t-\theta$ periodic. Use hats for functions evaluated at this argument. Assume the phase at zero is independent of $\alpha$. Assume $\widehat X,t-\theta$ are holomorphic in $\theta,\alpha$ on a common connected neighbourhood $D$ of the real $\theta$ circle in its complex cylinder and a positive $\alpha$ strip. Require smooth dependence up to $r=0$ locally uniformly there, and the same $\alpha$ condition for $p,b$. Suppose $W=t_\theta\ne0$ there. It suffices to have these conditions on a path of neighbourhoods after shrinking $d$ and the strip.

The test is that $D$ contains one point $\theta_*$ with
$$
                     \widehat H_0(\theta_*)=0,\qquad
               \widehat g_0(\theta_*)\ne g_\sharp .                    \tag{1}
$$
Under these assumptions the physical field retains the vertical rotation on a positive subcollar. The pressure profile is unrestricted. In particular at a purely meridional join it suffices to find a complex zero of $g_0$ in this domain. The statement concerns the field, since an assigned system of flux surfaces in a constant-pressure region can be nonunique.

## 1. Why a complex zero matters

Take the infinitesimal rotation defect
$$
    Y=U-\mathscr R X,\quad \sigma=b_\alpha,\quad \pi=p_\alpha,
$$
where $\mathscr R$ is the infinitesimal rotation matrix in physical coordinates. All coordinate partials until otherwise indicated are at fixed other **magnetic** coordinates $r,t,\alpha$. Thus $Y(y,0)=0$. Use the coordinates and the linearized system of [planar §1](planar.md#1-periodic-chart-and-equations), **omitting the planarity equation**. To recall them, use the basis $E=(E_r,T,U)$, $Y=E z$ and
$$
 \begin{split}
      V&=bY_t+\sigma T-\nabla_Y B=E v,\qquad
      \Omega=d(b T\cdot dX),\qquad \rho_i=E_i\cdot V+z^j\Omega_{ji},\\
      v^a&=b z^a_t,\qquad v^t=b z^t_t+\sigma-z^a b_a,\qquad
      \bar v^a=0,\quad a\in\{r,\alpha\},\\
      \operatorname{div} V&=0,\quad
      (d\rho)_{ta}=\pi_a/b-p_a\sigma/b^2,\qquad
      (d\rho)_{r\alpha}=\Lambda(y).
 \end{split}                                                         \tag{2}
$$
The last row has an unknown constant in time by closedness and periodicity. The relation $\Omega_{ta}=p_a/b$ holds on the actual solution. The determinant of $E$ is independent of $t$ by divergence and is nonzero also after complexification on a smaller strip. The functions in (2) therefore have the required angular continuations, with $\partial_t=W^{-1}\partial_\theta$ and a label derivative at fixed $t$ given by $\partial_a-(t_a/W)\partial_\theta$ on hatted functions. In that rule $t_a$ differentiates the change of phase at fixed $\theta$.

Let $w=\partial_r v,\ q=\partial_r\pi$. For any input $w$ with zero transverse means recover $z[w],\sigma[w]$ by (2), integrating from $t=0$ and setting
$\sigma[w]=\overline{w^t+z^a[w] b_a}$. Write $\rho[w]$ for the resulting linear expression with components $w$. The three equations with radial derivatives in (2) take the form
$$
 w^r=f_1,\qquad \rho_t[w]+q/b=f_2,\qquad
               \rho_\alpha[w]-\Lambda=f_3,\qquad \bar w^a=0 .        \tag{3}
$$
Each right side costs at most one angular derivative of $v,\pi$. Indeed the first uses the coordinate divergence. In the next two, move the derivatives $\partial_t\rho_r$ and $\partial_\alpha\rho_r$ to the right, and when differentiating $z[v]$ radially put the known derivatives of coefficients on the right as well. Radial differentiation commutes with the time integrals in the original coordinates.

Freeze the coefficients in (3) at $r=0$. If $w^r$ is given, $z^r[w]$ is given by integration. Because $\Omega_{t\alpha}=p_\alpha/b=0$ at zero, after moving these terms to the right only the **algebraic** system remains
$$
  \begin{pmatrix}g_0&I_0\\ I_0&R_0\end{pmatrix}
  \binom{w^t}{w^\alpha}=
  \binom{-q/b_0}{\Lambda}+\binom{F_2}{F_3}.                       \tag{4}
$$
For zero right-hand errors, the real mean condition on $w^\alpha$ gives
$$
       I_0 q/b_0+g_\sharp\Lambda=0 .
$$
The second row of the adjugate at $\theta_*$ gives
$$
       I_0 q/b_0+\widehat g_0(\theta_*)\Lambda=0 .
$$
If $I_0\ne0$ these determine $q,\Lambda$. If $I_0=0$ the real mean gives $\Lambda=0$. In this case the horizontal position is a scalar times a fixed real unit vector on the meridian, also under analytic continuation. Thus $\widehat R_0=0$ would imply $\widehat U_0=0$, contradicting the nonzero determinant of $E$. Hence $\widehat g_0(\theta_*)=0$ and the first row in (4) gives $q=0$. This is the only use of a complex degeneracy.

## 2. Uniform inversion and the normal estimate

Choose nested compact domains $D_\lambda\subset D$ for $0\le\lambda\le1$ with $D_0$ containing the real circle and $\theta_*$ in its interior, and boundaries all a positive distance from the zeros of $\widehat H_0$. Concretely thicken the real circle and a simple joining arc to the point, round the boundary avoiding the discrete zeros, then take parallel outward offsets through a small distance. Paths from zero to any point inside each such domain can be taken of uniformly bounded length. Take sup norms $\|\cdot\|_\lambda$ of the hatted functions there and on closed $\alpha$ strips of linearly increasing positive width. Leave room inside the domain of the coefficients. Constants below are uniform in $\lambda$ and in $r$ close to zero. A first angular derivative from $\lambda$ to $\lambda-h$ costs $C/h$ for $0<h\le\lambda$.

The operator recovering $z[w]$ has uniform norm, by replacing $dt$ by $W\,d\theta$ in its integrals. Use actual holomorphic inputs and identities on the domain. No single-valued primitive is needed for arbitrary sources, since estimates along any bounded path to each point suffice. Freeze just the left sides of (3) in hatted variables. In recovering $z^r$ at zero integrate along the same paths. All changes of coefficients, of the paths' integration densities and of the real mean functional cost at most
$Cr(\|w\|_\lambda+\|q\|_\lambda)$. Thus in (4), for the actual inputs,
$$
  \|F_2\|_\lambda+\|F_3\|_\lambda+
       \left\|\frac1{2\pi}\int_0^{2\pi}\widehat w^\alpha W_0\,d\theta\right\|_\lambda
  \le C\bigg(\sum_j\|f_j\|_\lambda+
               r(\|w\|_\lambda+\|q\|_\lambda)\bigg).
$$
The two tests of §1 bound $\|q\|_\lambda+\|\Lambda\|_\lambda$ by this right side. Invert (4) on the **boundary** of $D_\lambda$, where $|\widehat H_0|$ is uniformly positive. The maximum modulus principle gives the same estimate throughout for $\widehat w$. Shrink $d$ to absorb the error. This bounds $(w,q)$ by $C\sum_j\|f_j\|_\lambda$ without a derivative loss in the inverse.

Return to (3) and pass from $\widehat{\partial_r v}$ to $\partial_r\widehat v$, adding one known angular derivative. We get
$$
     \|\partial_r(\widehat v,\pi)\|_{\lambda-h}
                          \le (C/h)\|(\widehat v,\pi)\|_\lambda .
$$
There is zero data at $r=0$ on the angular domains by rotational matching and holomorphic uniqueness. Integrating from zero $n$ times in $n$ equal shares of the width gives the upper bound $C_0(Cnr)^n/n!$ in the smallest domain, tending to zero for small $r$. Consequently $v=\pi=0$, so $Y=\sigma=0$ and rotation persists. This proves the theorem.

## 3. Application to rational and polynomial phases

If the orbit map in the section chart is a trigonometric polynomial of bounded degree in $\theta$, the divergence condition fixes $W$:
$$
 W=\frac{\det(\widehat X_r,\widehat X_\theta,\widehat X_\alpha)}
           {\langle\det(\widehat X_r,\widehat X_\theta,\widehat X_\alpha)
                                                    \rangle_\theta}.
$$
Indeed the unnormalized expression is the constant volume determinant in true time multiplied by $W$. Therefore $W$ and $t-\theta$ are also trigonometric polynomials. Assume the coefficients and $b,p$ have the stated $\alpha$ regularity, and the equivariant and section conventions of the theorem. Complexify in $u=e^{i\theta}$. For any finite, nonzero $u_*$ where $W_0$ does not vanish, one can take $D$ to include it and avoid the zeros of $W_0$, retaining $W\ne0$ by continuity. The same applies to a rational map whose denominator is nonzero along the chosen path and at $u_*$ at the join. In that case take $D$ retracting to the real circle and a simple arc. The mean-one winding of $W$ gives the single-valued primitive of $W-1$ there.

For a mixed orbit, $I_0\ne0$, the obstruction is easy to check by factoring Laurent polynomials. At the join, let $Z$ be the physical height and write $R,W$ for the functions of $\theta$. Then
$$
      W^2 \widehat H_0=R_\theta^2/4+R Z_\theta^2 .                 \tag{5}
$$
This follows by resolving the horizontal velocity into its meridional and azimuthal parts. **Two distinct values of $R$ at roots in the regular complex domain suffice**, since at any such zero $\widehat g_0=I_0^2/R$. The excluded value $R=I_0^2/g_\sharp$ is also real positive, so a single nonreal radius squared suffices. If the numerator in (5) has a higher order zero than $R-I_0^2/g_\sharp$, the first nonvanishing jet in the adjugate test works as well. For this variant take a fixed disk around the point inside $D_0$ and use Cauchy's bound on the derivatives of the right-hand errors there.

### Kepler join

In the [elliptic core](quartic.md) set $k=k_0$, $C=\cos\theta$, $0<e<1/\sqrt{1+k^2}$. Then
$$
  W=1+e C,\qquad \widehat g_0=(1-e C)/W,\qquad
  W\widehat H_0=e^2\{1+(1+2k^2)e C+(k^2-1)C^2-(1+k^2)e C^3\}.
$$
The cubic is nonzero at $C=-1/e$ and has at least two distinct roots. Its leading and linear coefficients have opposite signs, impossible in a real cube of a real linear polynomial. The Möbius map to $\widehat g_0$ is injective. Thus a polynomial exterior in any smooth geometric phase agreeing with the eccentric angle at zero cannot work with this direct join, subject to the angular label assumption. The exterior need not be planar.

### Oscillator join

Take the oscillator joining orbit of [the finite-time proof](finite_time.md#2-classification-of-the-rotational-jets) with
$$
 X_x+i X_y=c e^{it}+d e^{-it},\quad Z=Z_*+e\cos2t+f\sin2t,
 \qquad c>d>0,\quad f\ne0 .
$$
Here the joining phase is $t$ itself. Put $C=\cos 2t,\ S=\sin 2t,\ R=a+b_1C$, with $a=c^2+d^2,\ b_1=2cd$. Then
$$
                H_0=b_1^2 S^2+4R(-e S+f C)^2 .
$$
As a Laurent polynomial in $e^{2it}$ it has degrees $\pm3$. If all its roots map to the exceptional value of $R$, they lie over one real $C$ outside $[-1,1]$. They must be an inverse real pair of equal multiplicities by conjugate reciprocity. Therefore $H_0$ is a scalar times the cube of a linear polynomial in $C$. Evenness forces $e=0$ and then the polynomial has nonzero constant and cubic coefficients and no linear term, impossible. Thus arbitrary bounded-degree trigonometric deformations in a nonlinear phase reducing to $t$ at this join also fail under the same angular assumption.

**Limits of the test.** A positive angular strip alone does not ensure the continuation to (1). For example the [single-series proof](quartic_proof.md) stays on a sufficiently small strip avoiding the complex zeros. Its reference itself changes before the join, and no global meromorphic continuation of an orbit is used. Conversely, for a rational deformation a denominator that becomes singular at all candidate points at zero can obstruct the test. The uniform angular condition also leaves open rapidly oscillating label dependence. The conclusion for a time-polynomial band in [finite_time](finite_time.md) did not require angular label analyticity.

