# A rotational Kepler core and a nonsymmetric pressure collar

**Paper statement. CLAIM, internally checked.** There is a smooth nonvanishing Euclidean magnetohydrostatic field on a solid torus, with a circular magnetic axis and nested regular flux tori off it, whose lines have one meridian turn per longitude in absolute value. The field and leaves are rotational up to and including a prescribed joining torus. Every exterior torus fails angular quasisymmetry of every helicity. The field alone has no nonzero Euclidean Killing symmetry. Pressure decreases outwards on a neighbourhood of the join. Both the meridional and toroidal velocities are nonzero off the magnetic axis, in the sense of the two projections in cylindrical coordinates. The joining meridian can be made arbitrarily close to
$$
                 (\sqrt{\rho^2+z^2}-1)^2+z^2=1/9 .
$$

Here is a two-series formula. It uses quadratures and coefficient extraction, with no free boundary or differential equation left to solve. The first series sets the pressure and the rotational geometry. The second adds a single specified outer mode, including all its nonlinear corrections. For convergence and verification see [proof](series_proof.md) and [certified constants](constants.md). The construction uses the closed-line mechanism of [X167](../X167/result.md), with a different filled base and a direct recursion.

## 1. Surface operators

Use angles $t,\alpha$ of period $2\pi$. A bar and $\mathcal I$ mean average in $t$ and periodic zero-mean primitive after subtracting the average. For a surface $X(t,\alpha)$ write
$$
 E=(T,U)=(X_t,X_\alpha),\quad
 n=\frac{T\times U}{|T\times U|^2},\quad S=(E^tE)^{-1},
 \quad L=S e_2,\quad K=-2S E_t^t n .
$$
Superscript $t$ on a matrix denotes transpose. Define
$$
 \lambda=(1,-\bar L_1/\bar L_2)^t,\quad
 V=S\lambda,\quad Q=\bar V_1,\quad D=\lambda^t\bar K,
$$
$$
 G=n+E\mathcal I(D e_1-K+\bar K_2 L/\bar L_2),\qquad
 A=E\mathcal I(Qe_1-V).
$$
For a surface functional $D$, $GD$ and $AD$ are its directional derivatives along the displayed vectors. All operations on angular harmonics of vectors use the frame rotated by $\alpha$ about $z$, including its derivative in $X_\alpha$.

## 2. First series

The volume label is $s$, the join at zero. Put $e=\sqrt{1/9+2s}$, $t=\theta+e\sin\theta$. The circular axis is $s=-1/18$. Up to $s=-\delta$ use
$$
 X_K=\mathcal R_\alpha(e+\cos\theta,\sqrt{1-2e^2}\sin\theta,-e\sin\theta),
 \qquad b=1,\qquad p=1
$$
with $\mathcal R_\alpha$ the physical rotation. Fix positive constants $a,c$ and take $\delta>0$ sufficiently small. Let $\chi(v)$ be a smooth step from zero to one on $[-1,-1/4]$, for instance $f(1+v)/(f(1+v)+f(-1/4-v))$ with $f(x)=e^{-1/x}$ for $x>0$ and zero otherwise. On $-\delta\le s\le 2\delta$ set
$$
 d=c\delta^3,\quad
 F(s)=d s^3\chi(s/\delta)-a\delta^2\chi'(s/\delta),\quad
 \zeta=\frac{F'-GD}{AD}.
$$
Compute $X_0$ as a power series in $\delta$ at fixed $v=s/\delta$ by matching coefficients in
$$
 X_0(\delta v)=X_K(-\delta)+\delta\int_{-1}^v(G+\zeta A)(X_0(\delta w))\,dw.       \tag{1}
$$
Inside the integral the radial argument is $\delta w$. The factor $\delta$ makes each coefficient explicit from lower orders. Use
$$
 b=\exp\left[-\int_{-\delta}^s(F+\zeta Q)\,dr\right],
 \qquad p=1+\int_{-\delta}^s b^2\zeta\,dr
$$
on this reference, keeping $b,p$ also for the second series. Use $X=X_0$ from $-\delta$ through zero.

## 3. Second series

Take a sufficiently small endpoint $0<s_+<2\delta$. All unmarked surface quantities below are at $X_0(s)$. For $s>0$ define
$$
 B_*=G+\zeta A,\quad D_*=D+\zeta Q,\qquad
 L_0=\partial_X B_*,\quad \ell=-\partial_X D_*,
 \quad C=L_0 G-G',\quad \nu=\ell G,\quad J=\ell'+\ell L_0 .
$$
Here primes on reference quantities take the full $s$ derivative. In a product such as $L_0G$, $G$ is the column operator $h\mapsto Gh$ and its input can depend on $\alpha$. Work mode by mode in $\alpha$, writing $N=1+|k|$, $r=s^{3/2}$, $\tau=-2/\sqrt s$. Define
$$
 M(s)=\begin{pmatrix}0&N\\ (\ell C)_k/(Nd)&0\end{pmatrix},\qquad M_*=M(0).
$$
For $k\ne0$ this constant matrix has real eigenvalues $\pm\lambda_k$ with $\lambda_k>0$. Let $\mathcal K$ integrate with kernel $\exp[M_*(\tau-v)]$ from $-\infty$ to $\tau$ on the negative eigenspace and from $\tau_+=\tau(s_+)$ to $\tau$ on the positive one. For $k=0$ integrate both components from $-\infty$. Use the input
$$
 B_{\rm in}=\epsilon e^{\lambda_1(\tau-\tau_+)}
             (1,\lambda_1/2)^t\cos\alpha .
$$

One substitution $\mathcal T$ takes $(x,z,h)$ to $(x^+,z^+,h^+)$ as follows, with $x$ a pair, $z$ an embedding variation and $h$ a scalar. Products in the angular variables are ordinary products before mode extraction.
$$
 \begin{aligned}
 u&=r x_1/N,\qquad y=G u+z,\\
 f&=B_*(X_0+y)-B_*(X_0)-L_0 y+h(G(X_0+y)-G),\\
 q&=D_*(X_0)-D_*(X_0+y)-\ell y-h(D(X_0+y)-D),\\
 z^+&=\int_0^s(L_0 z+C u+f)\,dr_0,\\
 x^+&=B_{\rm in}+\mathcal K\left[(M-M_*)x+
 \binom{(\nu/(rd)-3\sqrt{s}/2)x_1+Nq/F}
       {-3\sqrt{s}\,x_2+(Jz^++\ell f)/(rd)}\right],\\
 h^+&=x_2^++\nu x_1^+/(Nrd)+q/F .
 \end{aligned}                                                    \tag{2}
$$
The variable in the integral for $z^+$ is $r_0$ in place of $s$. For $Y=(x,z,h)$ take
$$
 Y=\sum_{j\ge1}Y_j,\qquad
 Y_{j+1}=[w^j]\mathcal T\left(\sum_{i=1}^{j}w^iY_i\right) \quad(j\ge0).           \tag{3}
$$
The empty sum is zero. For sufficiently small nonzero real $\epsilon$ the series in $w$ converges beyond $|w|=1$. Each coefficient has finite $\alpha$ support. Recover $X=X_0+G r x_1/N+z$ on $0<s\le s_+$. Finally on the whole solid set
$$
                     \boxed{\ B(X)=b(s)X_t,\qquad p(X)=p(s),\qquad
                        \psi(X)=s+1/18.\ }
$$
The inverse on the punctured solid is single valued in the angular torus. At the axis use the analytic Cartesian extension in the proof. Only the two series (1) and (3) and one-variable operations enter the recipe.
