# Verification of the fourth-order prescription

**CLAIM.** This is a proof of the [one-parameter recipe](quartic.md) for all sufficiently small positive $\delta$. It uses the surface identities, angular estimates and ball signs already documented in this lane. None of the numerical grids is needed for convergence. We do not give a numerical lower bound on the radius.

## 1. Reference and surface equations

Write $K_*=X_K(0)$ and use a star for evaluation there. Equations (1) and the two scalar equations in the recipe are exactly [the shear construction](shear.md), with
$$
                  F(r)=c\delta r^4\chi(r/\delta)
$$
in place of $c\delta^3r^3\chi(r/\delta)$. The sign proof there works unchanged with the following order adjustment. In the estimate for (5s) replace $\delta^5\chi$ in the residual by $\delta^4\chi$, since $F'=O(\delta^4(\chi+\chi'))$. After integration this is $O(\delta^5\chi)$, smaller than the $O(\delta^3\chi)$ needed in (5s). In (7s) the term $F'$ is still within the stated $O(\delta^3\chi'+\delta^4\chi)$ error. In particular
$$
 D(X_0)=D_T,\qquad
 \zeta(\delta v)=\delta^3 Z_0(v,\delta),\qquad
 Z_0(v,\delta)=\zeta_*+O(\delta),\qquad
 \zeta_*=-a(R_h/AD)_*<0                                             \tag{3}
$$
where the last three relations are for $0\le v\le 1$. Here $R_h$ is defined in [shear §2](shear.md#2-a-sign-estimate-uniform-through-the-flat-entrance). The pressure decreases strictly on the entire active interval. The rotational solution, including the shear correction in $B$, matches the Kepler fill smoothly and satisfies both equilibrium equations by [shear §1](shear.md#1-interpretation-of-the-pulse). In its inner part $s=r$ and
$$
 \psi=s+1/12=\tfrac12\left(k_0(|x|-1)^2+z_{\rm phys}^2/k_0\right),\quad
 B=-\nabla\psi\times\nabla\phi+I_K\nabla\phi,\quad
 I_K^2=1-2(k_0+1/k_0)\psi.
$$
This gives an analytic extension through the circular axis with $|B|=1$ there.

For clarity about analyticity, [the angular estimate and radial contraction](series_proof.md#3-analytic-angular-estimates) apply at fixed $-1\le v\le2$. The scalar solve has determinant $(AD)_*\ne0$ at $\delta=0$, the explicit $D_T',Y'$ have no pole and (1) has the prefactor $\delta$. Consequently $X_0(\delta v)$ and the profiles are holomorphic in $\delta$ in a disk of positive radius. They are also jointly holomorphic in $v,\delta$ for $v$ on a complex neighbourhood of $[0,1]$. On this part the cutoff has value one, so integrate from $0$ in (1) with these analytic coefficients, starting at the computed $X_0(0)$. Integrate on straight rays in a disk $|v|<3/2$, using the Fourier strip of §4 there decreasing linearly in $|v|$. The same contraction holds uniformly on the disk for small $|\delta|$, and its iterates are holomorphic in a common smaller angular strip. Real uniqueness identifies the extension. Equation (3) and its constant coefficient in $v$ therefore hold on a smaller complex neighbourhood, by uniqueness of the Taylor coefficients. In particular $Z_{0v}=O(\delta)$. Write $Q_0(r)=Q(X_0(r))$. We will use $\partial_v Q_0(\delta v)=O(\delta)$, $\partial_v^2 Q_0(\delta v)=O(\delta^2)$, from (1), and
$$
                  \beta=-F-\zeta Q_0
$$
there. All bounds hold also on fixed smaller positive angular strips with any fixed finite number of angular derivatives.

In the exterior $r$ is the volume coordinate. Let $u,h,z$ be independent for now. If $h=u_v$, the desired equations are
$$
                   z_v=\Phi,\qquad 0=\Psi .                        \tag{4}
$$
Indeed $X_r=n+E\gamma$ and the scalar equation in (2) are precisely [the volume equations (V)](volume.md), with $s_r=1+\delta^2h,\ s_\alpha=\delta^3u_\alpha$. The determinant in $r,t,\alpha$ is one. The tangential constraint is initially satisfied. Its homogeneous propagation, divergence and force follow from the calculation there once smoothness has been verified.

## 2. Two cancellations

All unmarked coefficients in this section are on $X_0(r)$ with profiles at $r=\delta v$. Put $B_0=G+\zeta A,\ L_0=d_X B_0$ with $\zeta$ held fixed, and $\gamma_0=\eta+\zeta\xi$. Use
$$
 W_0=E\mathcal P(\beta e_1\gamma_{0,2}+\zeta S J\gamma_0),\qquad
 C_{\rm vol}u=L_0(\zeta A u)-\zeta\,dA[B_0]u+W_0 u_\alpha .
$$
Linearizing the numerator of $\Phi$ gives $\delta^8L_0 z+\delta^4 C_{\rm vol}u$. In particular the shift $\zeta'(r)\delta^3u$ in the pressure factor cancels the corresponding derivative in $P_v u$, and the terms proportional to $h$ cancel exactly. Thus
$$
 \begin{split}
 \Phi_{\rm lin}&=\delta L_0 z+\delta^{-3} C_{\rm vol}u,\qquad
 \delta^{-3}C_{\rm vol}=\mathcal C+O(\delta),\\
 \mathcal C u&=\zeta_*\big\{dG[A u]-dA[G]u+
             E\mathcal P(-Q e_1\eta_2+S J\eta)u_\alpha\big\}_* .        \tag{5}
 \end{split}
$$
There is an important distinction between $dG[A u]$ and $dG[A]u$ since $u$ depends on $\alpha$.

To check the scalar cancellation, rewrite the braces in $\Psi$ exactly as
$$
 D(X)-F(s)(1+\delta^2h)+
 \zeta(s)\big\{(Q(X)-Q_0(s))(1+\delta^2h)
                 -\delta^3u_\alpha\overline{V^t J\gamma}\big\}.       \tag{6}
$$
The simultaneous reversal of $t,\alpha$ and horizontal half-turn of the reference make the last average zero there. They also give $dD[A u]=(AD)u$ and $dQ[A u]=(AQ)u$ there, since each multiplier is even and of degree at most one in the frequency. Now $Q_0'=GQ+\zeta AQ$ and $AD-GQ=DQ$ by [(5) of the scalar identities](constants.md#1-scalar-derivatives-in-a-chart-without-primitives). This cancels the apparent order-six term. The exact linear part is
$$
 \Psi_{\rm lin}=(dD+\zeta dQ)z-c(4v^3u+v^4h)
                         +c\delta^4 v^4 Z_0 Q u,\qquad
 \mathcal L=dD_* .                                                  \tag{7}
$$
In particular $\delta^{-7}$ in both expressions is harmless on the linear terms.

Here and below the nonlinear parts have degree at least two in the inputs. They are analytic and $O(\delta)$ after division by $\delta^7$. To see this in the angular algebras used below, the surface perturbation is $O(\delta^6)$, the multiplier of the shift operator on $\gamma$ is $O(\delta^6)$, and
$$
 \begin{split}
 \zeta(s)-\zeta(r)&=\delta^5 Z_{0v}u+O(\delta^8 u^2),\\
 Q_0(s)-Q_0(r)&=\delta^3 Q_0' u+O(\delta^6u^2),\\
 F(s)-F(r)&=4c\delta^7v^3u+O(\delta^9 u^2).
 \end{split}
$$
These are analytic Taylor bounds from §1, with $s/\delta=v+\delta^2u$. In $\Phi$ the explicit $h$ term in the velocity is of order five, so products involving it or the shifts have sufficient powers. In (6) the smallest possible nonlinear product before division is of order eight, from $\zeta(s)\delta^2h(Q_0(s)-Q_0(r))$. The last average vanishes on the reference, so it causes no loss. The inverse for $\gamma$ is a convergent geometric expansion on any fixed bounded input ball for sufficiently small $|\delta|$. This proves removability, with the exact constant terms asserted in the recipe.

At each mode $k$ one has
$$
            \omega_k=(\mathcal L\mathcal C)_k
                   =-\zeta_*(ZD+r_2 k^2)_*,\qquad Z=[G,A].          \tag{8}
$$
For example this follows by evaluating $(dD+\zeta dQ)C_{\rm vol}$ at $r=0$, dividing by $\delta^3$ and taking the limit. The equality of this row-column product at $D=0$ with the one in the flux chart is shown in [volume](volume.md) after (10). Its constant term is $-\zeta(ZD+\zeta ZQ)$ and its quadratic coefficient is $-\zeta r_2+O(\zeta^2)$ by [the rate calculation](constants.md#2-coefficient-of-the-square-of-the-frequency). Odd terms vanish by the same reflection. Strict [interval signs](shear_signs.txt) give $ZD<0,\ r_2>0,\ ZD+r_2>0$. Hence $\mathsf M_0$ has imaginary nonzero eigenvalues, all the other matrices have real eigenvalues $\pm\lambda_k$ with $\lambda_k=\sqrt{\omega_k/c}\asymp 1+|k|$, and all their spectral projections are uniformly bounded. In particular $\lambda_k\ge (|k|/m)\lambda_m$ for $|k|\ge m$.

## 3. Constant Green kernel

Let $f=\Phi-\mathcal C u$ and $g=\Psi-\mathcal L z+c(4v^3u+v^4h)$. By §§1–2 both are $O(\delta)$ including their input derivatives. For now regard them as prescribed sources. The linear equations are
$$
                z_v=\mathcal C u+f,\qquad c(v^4u)_v=\mathcal L z+g.
$$
At frequency $k$ take $x=Nv^3u,\ w=v\mathcal L z/c-vx/N$ and use a dot for $v^2\partial_v$. Direct differentiation gives
$$
  \binom{\dot x}{\dot w}
       =\mathsf M_k\binom{x}{w}+
                  \frac1c\binom{Nvg}{v^3\mathcal L f-v^2g}.          \tag{9}
$$
Conversely integrate (9) as in the recipe and recover $u,h,z$ there. The first equation gives $h=u_v$ and the second implies
$$
      \partial_v\{(w+vx/N)/v\}=\mathcal L(\mathcal C u+f)/c.
$$
For flat data the integration constant is zero, giving the required definition of $w$ and the two linear equations. This argument uses no derivative of a source. The chosen terminal value imposes
$$
              u(1,\alpha)-\langle u(1,\cdot)\rangle_\alpha
                                   =A_b\cos(m\alpha).
$$
At $\delta=0$ both sources vanish. Thus $u_0$ has exactly the displayed form in the recipe and $z_0$ is also elementary in $v$, using the primitive
$e^{\lambda_m(1-1/v)}(1/(\lambda_m v)+1/\lambda_m^2)$ for $v^{-3}e^{\lambda_m(1-1/v)}$.

## 4. Convergence

Let $\sigma_k=\lambda_m(3/5+3|k|/(20m))$, $W_k=e^{\sigma_k(\tau+1)}$ on $0<v\le1$. Work in modes $k\in m\mathbb Z$. Use a positive strip $\rho(v)=\rho_0-\mu v$ within the available reference strip. Take the positive slope parameter $\mu$ so small that
$$
          \inf_{k\ne0}(\lambda_k-\sigma_k-\mu|k|)/N>0.
$$
This is possible by (8). For time modes $l$ and positive weights $P_k(v)$ set
$$
 \|q\|_{d,P}=\sum_{k,l}(1+|k|+|l|)^d
         \sup_{0<v\le1}\frac{e^{\rho(v)(|k|+|l|)}|q_{kl}(v)|}{P_k(v)} .
$$
Use continuous coefficients on this interval. Write $\|Nq\|$ for the norm after multiplying each mode by $1+|k|$. Give the input triple the norm
$$
 \|u\|_{1,W/v^3}+\|h\|_{0,W/v^5}
              +\|Nz\|_{0,W/v}+\|z\|_{1,W/v^3}.                      \tag{10}
$$
In this notation $u,h$ have no time modes. All spaces are complete. A useful reserve in products is
$$
          W_i W_j\le W_{i+j}e^{\sigma_0(\tau+1)}.
$$
The extra exponential pays **any fixed inverse power** of $v$. Positive strip width and the location of the supremum inside the sum give the ordinary convolution and analytic bounds of [§3 of the angular proof](series_proof.md#3-analytic-angular-estimates), including the multiplier bound on the time primitive of a differentiated product. In particular $G,A,D,Q$ cost at most one angular derivative. A time-independent scalar row at the rotational reference, such as $dD$, applied to a time-dependent input of order zero costs at most $C N$ at mode $k$, by spending a fixed part of the positive time strip. This loses no $\alpha$ strip. The rotating basis is used throughout.

On a ball of any fixed finite radius $R_0$ in (10), for $|\delta|$ small enough,
$$
               \|f\|_{0,W/v^3}+\|g\|_{0,W/v}\le C_{R_0}|\delta|,       \tag{11}
$$
with the same constant order for the Lipschitz bound. Indeed in (5) the terms $\delta L_0 z$ and $(\delta^{-3}C_{\rm vol}-\mathcal C)u$ use the two order-one norms. In (7) the difference $dD+\zeta dQ-\mathcal L$ is $O(\delta)$ with row cost $N$, using $\|Nz\|_{0,W/v}$. The factor $v^4$ controls the last term there. For terms with at least two inputs use the reserve in products. More formally each input or first derivative actually used is bounded with weight $W/v^5$ in order zero, by (10). For two inputs the product weight embeds into $W/v$ even after any further fixed power loss. For a convergent expansion with more inputs use the first two weights and bound all further inputs by the unweighted norm. The series operations in §2 converge on a larger ball for sufficiently small $|\delta|$, giving the first-difference bound as well. This argument also bounds the degree-two and higher parts, restricted to mode $m$ and $0<v\le v_0$, by the right side of (11) times
$$
                      e^{\sigma'(\tau_0+1)},\qquad
                   \sigma'=\lambda_m/2,\quad \tau_0=-1/v_0,           \tag{12}
$$
because $\sigma'<\sigma_0$ leaves room for the power losses. Bounds hold uniformly in $v_0$.

For the scalar pair in (9) use the weight $W_k e^{-\rho(v)|k|}$. Its logarithmic derivative in $\tau$ is $\sigma_k+\mu |k| v^2$. The positive backward and negative forward integrals therefore cost at most $C/N$ at each $k\ne0$. At zero frequency the matrix exponential is bounded and the forward gain is $1/\sigma_0$. The endpoint correction has at most a fixed multiple of the same bound, since $e^{\lambda_k(\tau+1)}$ satisfies the weight inequality. This controls $(x,w)$ in norm $0,W$ by the source norm in (11) and the finite terminal datum. In fact both $Nvg$ and $v^3\mathcal L f$ cost at most $C N$ times their source norms before integration. The result gives $u,h$ in (10) directly.

For the remaining integral from zero to $v$, the map from $0,W/v^3$ to both $z$ norms in (10) is bounded. For the first bound discard the angular strip gain and use
$$
 \int_0^v w^{-3}e^{\sigma_k(1/v-1/w)}\,dw
                       =\frac1{\sigma_k v}+\frac1{\sigma_k^2}
                       \le \frac C{Nv}.
$$
For the second, half the exponent pays $(v/w)^3$ uniformly, and the factor $e^{-\mu(|k|+|l|)(v-w)}$ pays the first angular derivative after integration. The column $\mathcal C u$ costs at most $C N$ at mode $k$ so has the required input norm.

These estimates give a single map on triples. Compute $f,g$ on the old triple, solve (9) with the prescribed data, then recover $u,h,z$, using the **new** $u$ in the $z$ integral. At $\delta=0$ this is a constant map. On a ball of radius larger than twice the norm of that constant, (11) and the integral estimates give a contraction into the ball for all complex $|\delta|$ in a sufficiently small disk. All operations are analytic there. Uniform convergence of the iterates on smaller closed disks proves holomorphy. The Taylor coefficients are precisely the recipe, since $f,g$ have a vanishing zeroth-order operator, so at order $j$ they use only inputs of order below $j$. Extraction of $\Phi,\Psi$ on these same truncated inputs gives those identical sources. Conjugacy gives a real solution. This proves positive convergence radius in one parameter.

More precisely the line-label harmonics of coefficient $j$ satisfy $|k|\le (j+1)m$. Indeed a monomial of degree $l\ge2$ in the inputs of (2) costs at least $l-1$ powers of $\delta$ after division. To check this, count each factor in an input shift $s/\delta-v$ or $\delta^2 h$ at cost two, the surface perturbation at six, and each factor from the shifted primitive at six. In $\Phi$ the velocity has the prefactor $\delta$, and the profile $\zeta$ or $\beta$ costs three before shifts. In (6) the $F$ term costs five before shifts. For the remaining product of $\zeta$ and the $Q$ difference, the first profile shift in $Q_0$ costs three since $\partial_v Q_0=O(\delta)$. The final mean is zero at the reference and the first perturbation of $\gamma$ costs at least five. These bounds give the stated count, also for the geometric inverse. Thus the product of $l$ inputs at coefficient indices $j_i$ has $\sum j_i+l-1\le j$ and maximal harmonic at most $m\sum (j_i+1)$ by induction. Linear terms and the Green solve preserve harmonics in the rotating basis. This explains the finite angular cutoff used in [the coefficient calculation](coefficients.md).

The weights imply flatness in values and every angular derivative. Equation (9) and the integral give $u_v=h,\ z_v=\Phi$ for $v>0$ on smaller strips. The scalar equation $\Psi=0$ is affine in $h$, because the geometric inverse in $\gamma$ is independent of it. Its coefficient is
$$
              -cv^4+O(\delta v^{-q}W_0(v))
$$
for some fixed $q$, by (7), the nonlinear estimates and (10). The error is at most $cv^4/2$ for small $\delta>0$. Solving for $h$ gives smoothness and all higher radial derivatives at positive $v$. Inductively each derivative of $u,h,z$ costs only a fixed additional power of $v^{-1}$ times $W_0(v)$ in a smaller angular strip. Indeed the quotient has only polynomial losses, the numerator vanishes at zero inputs, and every derivative of a difference from the reference still has at least one difference factor. Any specified finite number of differentiations can share the available strip loss. Thus all jets glue at zero. Section 1 proves force, divergence and tangency on the whole construction.

## 5. A nonzero harmonic even at exponentially small scales

Absolute convergence alone would not ensure the required strict statement on every exterior leaf. Consider the selected frequency $m$, using eigenvectors $(1,\pm\lambda_m/N)^t$. Let $a_+,a_-$ be the corresponding coefficients of $(x,w)$ and $\mathcal E$ the forcing in (9) at this mode. We prove uniformly
$$
        |a_-|+|\mathcal E|
           \le C\delta\left(|a_+|+e^{(\sigma_m+\sigma')(\tau+1)}\right).
                                                                        \tag{13}
$$
Restrict to $0<v\le v_0$, taking the single-mode norms of (10) there. Let $A_0$ be the norm $0,W$ of this pair over the restricted interval, and $B_0'$ the corresponding triple norm. The linear part of the sources is diagonal in the mode, so (11)–(12) give the restricted source bound
$$
               C\delta(B_0'+e^{\sigma'(\tau_0+1)}).
$$
The formulas for $u,h$ and the $z$ integral now bound $B_0'$ by $C A_0$ plus a constant times this source bound. Absorb the $C\delta B_0'$ term. Apply (9) on this shorter interval with **positive projection** $a_+(\tau_0)$ as terminal datum. The same Green bounds hold, giving
$$
            A_0+B_0'\le C\left(
                    |a_+(\tau_0)|/W_m(v_0)+\delta e^{\sigma'(\tau_0+1)}
                                  \right)
$$
after a second absorption. The angular exponential at this fixed frequency is uniformly bounded. The negative component has no terminal term. Evaluating it and the source at the endpoint proves (13). This argument also gives
$$
         \|z_m(v)\|_{\rho(v),t}\le
               C v^{-1}\left(|a_+|+\delta e^{(\sigma_m+\sigma')(\tau+1)}\right),
                                                                        \tag{14}
$$
where the pointwise norm sums the weighted time coefficients.

The endpoint condition and (13) give $|a_+(-1)|\ge N A_b/3$ for small $\delta$. Choose $\eta_0>0$ with
$$
            \lambda_m+\eta_0<\min(2\sigma_0,\sigma_m+\sigma').
$$
The a.e. derivative of $|a_+|$ is bounded above by
$(\lambda_m+\eta_0)|a_+|+C\delta e^{(\sigma_m+\sigma')(\tau+1)}$
for small $\delta$. Integrating to $-1$ and using the strict gap yields
$$
                    |a_+(\tau)|\ge \tfrac14 N A_b
                                      e^{(\lambda_m+\eta_0)(\tau+1)}.  \tag{15}
$$
In particular $x_m=a_+(1+O(\delta))$ uniformly and (14) is $O(v^{-1}|a_+|)$. Also $v^{-j}W_0^2/|a_+|$ is uniformly bounded for every fixed $j$.

A magnetic torus is at fixed $s$, so put $v=s/\delta$ for the evaluation below and let $\widehat v$ solve $\widehat v+\delta^2u(\widehat v,\alpha)=v$. We have $1+\delta^2h>1/2$ and $|\widehat v-v|\le2\delta^2|u(v,\alpha)|$. Along this displacement the weight $W_0$ changes by at most a constant factor since $(\log W_0)'=\sigma_0/v^2$ and the displacement is exponentially small at zero. Hence the actual embedding on that leaf is
$$
 X(\widehat v,t,\alpha)=X_0(s)-\delta^3G(X_0(s))u(v,\alpha)
              +\delta^7z(v,t,\alpha)+O(\delta^5 v^{-q}W_0^2) .       \tag{16}
$$
Here and below $q$ may be a larger fixed power. This follows by Taylor expansion of $X_0$, the bounds on $h,z_v$ and cancellation of the $\zeta A$ term in $X_0'$. The estimates hold also after a time derivative in a smaller strip. The order-$m$ coefficient of the difference from $X_0(s)$ divided by $\delta^3 v^{-3}a_+$ is therefore $-G(K_*)/N+O(\delta)$ by (13)–(15).

On a Boozer torus $B/|B|^2$ has constant components. If $|B|^2=F_B(\chi_B)$ with $\chi_B$ a single integral angle combination, magnetic time gives $\dot\chi_B=C F_B(\chi_B)$. Either strength is constant along each line or all lines have the same time average of $|B|^4$, by integrating over full turns. In our example the values at $t=0,\pi$ are distinct uniformly by the Kepler seed. The time average is $\mathcal W=b(s)^4\overline{(X_t\cdot X_t)^2}$. Its seed derivative along $G$ at fixed $b=1$ is
$$
 \frac{d}{dr}\left(\frac4{\sqrt{1-e^2}}-3\right)
                    =\frac4{k_0(1-e^2)^{3/2}}>0 .
$$
Taking its mode $m$ by (16) and dividing by $\delta^3v^{-3}a_+$ gives $-1/N$ times this derivative at $K_*$ up to $O(\delta)$ uniformly. The quadratic remainder is controlled by (15). Thus on **every** true exterior torus the average varies with $\alpha$. This rules out every Boozer helicity.

## 6. Geometry and Killing fields

Use the compact collar and separation argument of [the geometric proof](series_proof.md#9-global-geometry-and-euclidean-symmetry). In the physical variable $r$ the reference differs in $C^1$ from the Kepler embedding by $O(\delta)$ on the modified collar. This follows from (1), $Y'=O(\delta)$ and the bounded scalar solve. The exterior change in the embedding is $O(\delta^5)$ in that same norm by (10) and (4), and $s_r>1/2$. Smallness is uniform even though the collar shrinks. Thus the embedding is injective, the true label has nested regular compact leaves off the one circular axis, and both field projections persist away from the axis. The chosen upper leaf $s=\delta/2$ lies strictly inside the chart for small $\delta$. The azimuthal advance per meridian turn on the pulse is $\sqrt{1+M^2Y}$ in turns by [shear §1](shear.md#1-interpretation-of-the-pulse). Elsewhere the line homologies give one of each turn in magnitude. The rotational leaves are QA as the rotation preserves both Boozer leaf forms.

Any Euclidean Killing field commuting with $B$ preserves $|B|^2=2/|x|-1$ on the open Kepler part. It is therefore a rotation about the origin. Preservation of $\operatorname{curl} B=(k_0+1/k_0)B/I_K$ then forces preservation of $z_{\rm phys}^2$, hence only rotation about the vertical axis remains possible. Force balance implies $d(Rp)=0$ for such a symmetry generator $R$. The constant vanishes on the interior, so the strict pressure gradient forces preservation of the exterior tori. These would then be QA as well, contradicting §5. This proves the field-only assertion and completes conditions 1–5 of the brief.

