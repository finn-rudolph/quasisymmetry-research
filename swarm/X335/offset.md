# A sheared core and a flat loss of rotation in one power series

**Paper statement. CLAIM for review.** There is a smooth nowhere-zero Euclidean MHS field on a solid torus, with a circular magnetic axis and nested regular flux tori off it. The field and tori have axial symmetry up to and including a joining torus. All these inner tori are QA. The force-free innermost region has nonconstant rotational transform. A region with both shear and strictly decreasing pressure follows, then a band with one turn in each direction and still strictly decreasing pressure. In this last band the symmetry is lost to infinite order. **Every torus beyond the join fails Boozer quasisymmetry of every helicity.** The field has no infinitesimal Euclidean symmetry. Both meridional and toroidal projections of the field are nonzero off the axis.

The formula below has one small parameter $\delta>0$. It works for all sufficiently small $\delta$. Its only infinite operation beyond elementary functions and quadratures is a convergent power series in $\delta$. The mechanism is the closed-line surface evolution of [X167](../X167/result.md). See [proof](offset_proof.md). This is a partial answer under the strict definition of closed form.

## Notation

Both angles $t,\alpha$ have period $2\pi$. Use the frame rotated by $\alpha$ about $z$ for Fourier analysis and differentiate the frame in $X_\alpha$. A bar and $\mathcal I$ mean time average and zero-mean primitive in $t$, removing the mean first. For a surface $X$ put
$$
 E=(T,U)=(X_t,X_\alpha),\quad n=\frac{T\times U}{|T\times U|^2},\quad
 S=(E^tE)^{-1},\quad K=-2S E_t^t n,\quad L=S e_2 ,
$$
$$
 \lambda=(1,-\bar L_1/\bar L_2)^t,\quad V=S\lambda,\quad
 D=\lambda^t\bar K,\quad Q=\bar V_1,\qquad
 \mathcal P w=\mathcal I(w-\bar w_2 L/\bar L_2).
$$
Superscript $t$ denotes transpose. Set
$$
 \eta=\mathcal P(-K),\quad \xi=\mathcal P(-S e_1),\quad
 G=n+E\eta,\quad A=E\xi,\qquad GD=dD[G]
$$
and similarly for other directional derivatives.

## Rotation

Use a radial coordinate $r=\delta v$, with the join at zero. Put
$$
 e=\sqrt{1/4+2r},\qquad t=\theta+e\sin\theta,\qquad
 X_K=\mathcal R_\alpha(e+\cos\theta,\sqrt{1-2e^2}\sin\theta,-e\sin\theta)
$$
with vertical rotation $\mathcal R_\alpha$. From the axis $r=-1/8$ through $r=-\delta$ take $X=X_K,\ b=p=1$.

For $-1\le v\le 2$ set $f(u)=e^{-1/u}$ at $u>0$ and zero otherwise. Use
$$
       \chi(v)=\frac{f(1+v)}{f(1+v)+f(-1/4-v)},\qquad
       \sigma=\chi'(v),\qquad F=16\delta^3 v^4\chi(v).
$$
Match powers of $\delta$ in
$$
 X_0(\delta v)=X_K(-\delta)+\delta\int_{-1}^v
                   (G+\zeta A+\sigma H)(X_0(\delta w))\,dw ,          \tag{1}
$$
where, at each integrand,
$$
 R=|U|^2,\quad M=\overline{1/R},\quad \Theta=\bar L_2/M,\quad
 H=\frac M{2\Theta} E\mathcal I(L-\Theta e_2/R),
$$
$$
       \zeta=\frac{\partial_r F-GD-\sigma HD}{AD},\qquad
       \beta=-F-\zeta Q-\frac{\sigma}{2\Theta}\overline{|n|^2}.
$$
The factor $\delta$ in (1) makes each coefficient explicit from lower orders. Set
$$
   b=\exp\int_{-\delta}^r\beta,\qquad p=1+\int_{-\delta}^r b^2\zeta,
   \qquad C(r)=-\int_{\max(r,-\delta)}^0 b^2\sigma\quad(r\le0).
$$
Use $X=X_0$ for $-1\le v\le0$. Throughout the rotational region, including the Kepler part, take $s=r$ and
$$
        B=b T+\left(\sqrt{b^2/M^2+C(r)}-b/M\right) U/R .
$$

## Exterior

On $0<v\le1$ let $P=(\zeta A)(X_0(\delta v))/\delta$, with $\zeta$ evaluated at $\delta v$. Use the three series $u,h,z$ in the same variable $\delta$ to form
$$
       s=\delta v+\delta^3u(v,\alpha),\qquad
       X=X_0(\delta v)+\delta^4 P u+\delta^5 z(v,t,\alpha).
$$
In the following substitutions use surface operators at $X$ and $\beta,\zeta$ at $s$. For $J(q_1,q_2)^t=(q_2,-q_1)^t$ compute by substitution
$$
 \gamma=\eta+\zeta(1+\delta^2 h)\xi+
              \delta^3 u_\alpha\mathcal P(\beta e_1\gamma_2+\zeta S J\gamma).
$$
Form
$$
 \begin{split}
 \Phi&=\delta^{-5}\{\delta(n+E\gamma)-\partial_v X_0(\delta v)
                                      -\delta^4(P_vu+P h)\},\\
 \Psi&=\delta^{-5}\{D+(\beta+\zeta Q)(1+\delta^2h)
                           -\delta^3 u_\alpha\zeta\,\overline{V^t J\gamma}\}.
 \end{split}                                                       \tag{2}
$$
At fixed inputs the singularities are removable. The constant terms are $\mathcal C u$ and $\mathcal L z-16(4v^3u+v^4h)$, defining the constant column and row operators $\mathcal C,\mathcal L$.

For $j=0,1,\ldots$ evaluate $(f_j,g_j)=[\delta^j](\Phi,\Psi)$ with $u,h,z$ truncated **below** order $j$. For Fourier mode $k\in 4\mathbb Z$ put $N=1+|k|$, $\tau=-1/v$ and
$$
 \mathsf M_k=\begin{pmatrix}0&N\\(\mathcal L\mathcal C)_k/(16N)&0\end{pmatrix},
 \qquad d_j=\tfrac1{16}\binom{N v g_j}{v^3\mathcal L f_j-v^2g_j}.
$$
Obtain $(x,w)^t$ by integrating $e^{\mathsf M_k(\tau-q)}d_j(q)\,dq$ from $-\infty$ to $\tau$ on the negative eigenspace and from $-1$ to $\tau$ on the positive eigenspace. Add a multiple of the positive solution $e^{\lambda_k(\tau+1)}(1,\lambda_k/N)^t$ to set $x(-1)=48N\,{\bf1}_{j=0,\ |k|=4}$. Here $\lambda_k$ is the positive eigenvalue. For $k=0$ integrate both components from $-\infty$ with no endpoint adjustment. Finally
$$
 u_j=x/(N v^3),\qquad h_j=(w+v g_j/16-3vx/N)/v^5,\qquad
 z_j=\int_0^v(\mathcal C u_j+f_j)\,dv .
$$
In particular
$$
              \boxed{\,u_0=96v^{-3}e^{\lambda_4(1-1/v)}\cos(4\alpha).\,}
$$

Take the solid through $s=9\delta/10$. The label is $\psi=s+1/8$, the pressure is $p(s)$ and on the exterior $B=b(s)X_t$. The coordinates at a given point are unique off the axis. The axis values are the continuous extensions.

