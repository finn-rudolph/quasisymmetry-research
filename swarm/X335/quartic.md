# One power series for a smooth symmetry break

**Paper statement. CLAIM, internally checked.** There is a smooth Euclidean magnetohydrostatic field on a solid torus, nonzero even on its circular magnetic axis, with nested regular flux tori off it. Both field and leaves have axial rotation symmetry up to and including a joining torus. Inside are a force-free core and a sheared QA interval. Pressure decreases strictly from the end of the force-free core to the outer boundary. The magnitude of the rotational transform is one except on the shear pulse, where it is slightly larger. Both the meridional and toroidal projections of the field are nonzero off the axis. **Every** exterior torus fails Boozer quasisymmetry of **every** helicity. The field has no nonzero Euclidean Killing symmetry. The joining meridian can be arbitrarily close to
$$
                     (|x|-1)^2+4z^2/9=1/9,\qquad \rho>0 .
$$
Here $z$ is height and $\rho$ is cylindrical radius.

Below is the formula. Its only infinite operation beyond quadratures and elementary functions is one convergent power series in $\delta$. Each order uses finitely many azimuthal modes and a constant two-by-two matrix exponential. The fourth-order zero in the prescription for $D$ gives a particularly simple flat leading term. See [verification](quartic_proof.md). This uses the closed-line surface mechanism of [X167](../X167/result.md). It is a partial answer under the strict definition of closed form.

## Surface notation

Take angles $t,\alpha$ of period $2\pi$. Use the frame rotated by $\alpha$ about $z$ for Fourier analysis, differentiating the frame too in $X_\alpha$. A bar and $\mathcal I$ denote time average and periodic zero-mean primitive in $t$, removing the mean first. For a surface $X$ put
$$
 E=(T,U)=(X_t,X_\alpha),\quad n=\frac{T\times U}{|T\times U|^2},\quad
 S=(E^t E)^{-1},\quad K=-2S E_t^t n,\quad L=S e_2 ,
$$
$$
 \lambda=(1,-\bar L_1/\bar L_2)^t,\quad V=S\lambda,\quad
 D=\lambda^t\bar K,\quad Q=\bar V_1,\qquad
 \mathcal P w=\mathcal I(w-\bar w_2 L/\bar L_2).
$$
Superscript $t$ means transpose. Use
$$
 \eta=\mathcal P(-K),\quad \xi=\mathcal P(-S e_1),\quad
 G=n+E\eta,\quad A=E\xi,\qquad GD=dD[G]
$$
and similarly for other directional derivatives.

## Core and rotational coefficients

Fix $a,c,A_b>0$, integer $m\ge1$ and $\kappa\in\mathbb R$. Take $\delta>0$ sufficiently small. The volume coordinate is $r=\delta v$, with the join at zero. The flux label $s$ equals $r$ through the join. Put
$$
 k_0=3/2,\quad e^2=1/9+2r/k_0,\quad t=\theta+e\sin\theta,\quad
 X_K=\mathcal R_\alpha(e+\cos\theta,\sqrt{1-(1+k_0^2)e^2}\sin\theta,-k_0 e\sin\theta),
$$
with $\mathcal R_\alpha$ rotation about $z$. From the axis $r=-1/12$ through $r=-\delta$ take $X=X_K,\ b=p=1,\ B=T$.

On $-1\le v\le 2$ compute the rotational reference $X_0$ as follows. Use
$$
 R=|U|^2,\quad M=\overline{1/R},\quad \Theta=\bar L_2/M,\quad
 B_m=\overline{|n|^2},\quad H=\frac M{2\Theta} E\mathcal I(L-\Theta e_2/R).
$$
Put $f(u)=e^{-1/u}$ for $u>0$ and zero otherwise. Define
$$
 \chi(v)=\frac{f(1+v)}{f(1+v)+f(-1/4-v)},\quad
 Y=-a\delta^2\chi'(v),\quad
 D_T=c\delta r^4\chi(v)+Y(HD)(X_K(r))+\kappa Y^2 .
$$
Primes below are $r$ derivatives. Match powers of $\delta$ at fixed $v$:
$$
 X_0(\delta v)=X_K(-\delta)+\delta\int_{-1}^v
           (G+\zeta A+\sigma H)(X_0(\delta w))\,dw .                 \tag{1}
$$
In the integrand at $r=\delta w$ use the two scalar linear equations
$$
 (AD)\zeta+(HD)\sigma=D_T'-GD,\qquad
 2YQ\zeta+(1+YB_m/\Theta)\sigma=Y'-2YD .
$$
All surface quantities here are at $X_0$. The factor $\delta$ in (1) makes each coefficient explicit from lower orders. Set
$$
 \beta=-D-\zeta Q-\sigma B_m/(2\Theta),\qquad
 b=\exp\int_{-\delta}^r\beta,\qquad p=1+\int_{-\delta}^r b^2\zeta .
$$
Use $X=X_0$ for $-1\le v\le0$ and there put
$$
                 B=b\left(T+(\sqrt{M^{-2}+Y}-M^{-1})\,U/R\right).
$$

## Exterior coefficients

On $0<v\le1$ let $P=(\zeta A)(X_0(\delta v))/\delta^3$, with $\zeta$ evaluated at $\delta v$. Use the three series $u,h,z$ in the same variable $\delta$ to form
$$
       s=\delta v+\delta^3u(v,\alpha),\qquad
       X=X_0(\delta v)+\delta^6 P u+\delta^7 z(v,t,\alpha).
$$
For coefficient extraction only, evaluate $\beta,\zeta$ at $s$ and the surface operators at $X$. Put $J(q_1,q_2)^t=(q_2,-q_1)^t$ and compute by substitution
$$
 \gamma=\eta+\zeta(1+\delta^2h)\xi+
              \delta^3 u_\alpha\mathcal P(\beta e_1\gamma_2+\zeta S J\gamma).
$$
Define two expressions with removable singularities
$$
 \begin{split}
 \Phi&=\delta^{-7}\{\delta(n+E\gamma)-\partial_v X_0(\delta v)
                                      -\delta^6(P_vu+P h)\},\\
 \Psi&=\delta^{-7}\{D+(\beta+\zeta Q)(1+\delta^2h)
                           -\delta^3 u_\alpha\zeta\,\overline{V^t J\gamma}\}.
 \end{split}                                                       \tag{2}
$$
Their constant terms at fixed inputs are $\mathcal C u$ and $\mathcal L z-c(4v^3u+v^4h)$, respectively, defining the constant column and row operators $\mathcal C,\mathcal L$.

For $j=0,1,\ldots$ evaluate $(f_j,g_j)=[\delta^j](\Phi,\Psi)$ with $u,h,z$ truncated **below** order $j$. For Fourier mode $k\in m\mathbb Z$ put $N=1+|k|$, $\tau=-1/v$ and
$$
 \mathsf M_k=\begin{pmatrix}0&N\\(\mathcal L\mathcal C)_k/(cN)&0\end{pmatrix},
 \qquad d_j=\frac1c\binom{N v g_j}{v^3\mathcal L f_j-v^2g_j}.
$$
Compute $(x,w)^t$ by integrating $e^{\mathsf M_k(\tau-q)}d_j(q)\,dq$ from $-\infty$ to $\tau$ on the negative eigenspace and from $-1$ to $\tau$ on the positive eigenspace. Add a multiple of the positive homogeneous solution $e^{\lambda_k(\tau+1)}(1,\lambda_k/N)^t$ to set
$$
                  x(-1)=\tfrac12 N A_b\,{\bf1}_{j=0,\ |k|=m}.
$$
Here $\lambda_k>0$ is the positive eigenvalue. For $k=0$ integrate both components from $-\infty$ with no endpoint adjustment. Finally
$$
 u_j=x/(Nv^3),\quad h_j=(w+v g_j/c-3vx/N)/v^5,\quad
 z_j=\int_0^v(\mathcal C u_j+f_j)\,dw_0
$$
with dummy radial argument $w_0$. In particular
$$
          \boxed{\,u_0=A_b v^{-3}e^{\lambda_m(1-1/v)}\cos(m\alpha).\,}
$$

Take the solid through $s=\delta/2$, or any positive constant below $\min_\alpha s(1,\alpha)$. At $X$ use $\psi=s+1/12$, pressure $p(s)$ and on the exterior $B=b(s)X_t$. The angles and radial coordinate are uniquely determined off the axis. The axis values are the continuous extensions.

