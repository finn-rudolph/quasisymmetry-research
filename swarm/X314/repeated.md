# Real repeated eigenvalues

**CLAIM.** The standing case of [metric.md](metric.md) is impossible for a real matrix with a repeated eigenvalue.

## 1. Two eigenspaces, diagonalizable

Suppose first $M$ diagonalizable with two rates $a\ne c$, the horizontal one $a$ double. The orthogonal splitting is already uniaxial. For oblique eigenvector coordinates one can choose units and a basis in the double eigenspace so that
$$
     G^{-1}=\begin{pmatrix}1&0&b\\0&1&0\\ b&0&1\end{pmatrix},
                \qquad 0<|b|<1 .
$$
If $c=0$ use [quadratic-metric §3](quadratic-metric.md). Assume now $c\ne0$, shifting height to $K z=c z$. The real rank-one limit in the vertical coordinate follows by taking time in the direction where its metric exponent dominates.

We claim that the exponent of [metric (5)](metric.md) is one. On a transverse patch of $z=0$ where $g_z=0$ as there, $g_h$ cannot vanish identically, since the dual of $dz$ is not a right eigenvector. The inverse span contains the horizontal identity, the vertical unit and the symmetric $xz$ pair by separation of the three exponentials. In particular the direction of $g_h$ is independent of $z$, by the vertical unit in [metric (1)](metric.md). Thus $g_y$ cannot vanish identically on this patch either. Take a small box where $g_y\ne0$ and normalize the direction to $(v(x,y),1,w(x,y,z))$. The mixed term in [metric (1)](metric.md) reads
$$
                           w_z=v_x .
$$
Indeed $((v,1,w)\times\partial_z(v,1,w))_1=w_z$ and the third component for $\partial_x$ is $-v_x$. Hence $w$ is linear in $z$ with zero intercept here, and $g_z$ has exactly order one since it cannot vanish on an open set. This proves the claim.

Thus $\nu=g_z/z$ is an analytic first integral, a flux function with $d\nu=0$ on the axis by [metric §2](metric.md). It is nonzero throughout. On a dense set $\nu\le -(2\pi/T)^2$ by the scalar oscillation, and the periods are bounded near the axis. For the latter, use the angular projection onto the closed axis in a thin tube. Its derivative in the field direction has strict sign bounded away from zero there, and the primitive regular lines have one fixed finite longitude degree by [finite §1](finite.md).

Write $g=\nu(R_1,R_2,z)$, $R=(R_1,R_2)$. In the preceding box $R$ depends only on $x,y$ by the linear form of $w$ and independence of $v$ from $z$. This continues as $\partial_z R=0$ throughout. Also $\partial_y R_1=\partial_x R_2$ by the horizontal identity in the inverse span. Thus locally $R=\nabla_h U$. Since $K\nu=2u\nu$ we have $K R=a R$. The mixed equation is now
$$
              R_2(\partial_x R_1-1)-R_1\partial_x R_2=0 ,
       \qquad\text{equivalently}\qquad
                   d(R_1-x)\wedge dU=0 .                         \tag{1}
$$

If $a=0$, the horizontal translation $d_0$ gives $\partial_{d_0}R=0$ and $d_0\cdot R$ is constant by horizontal symmetry of the derivatives. Then $d_0\cdot g_h$ is a first integral, zero by periodicity. Full span gives $d_0=0$. Now $K$ vanishes on $z=0$, a plane crossed by a nonconstant height trajectory. A line through a zero of $K$ lies in its zero set in this case. Indeed on the regular part $[K,T B]=0$. This is a contradiction.

For $a\ne0$, center the horizontal coordinates at the fixed point of the horizontal flow. The homogeneous relation $K R=aR$ makes
$$
              U=(x R_1+y R_2)/2
$$
a global potential of $R$ in the auxiliary horizontal metric. Let $L=R_1-x$. Equation (1) and the degrees one and two of $L,U$ give $2U\,dL=L\,dU$. Unless $L$ is identically zero, $L^2=\lambda U$ for a nonzero constant $\lambda$, by working on a nonzero box and continuing.

To use the physical metric, set $Z=(R_1,R_2,z)^T$ and $\tau=1/(1-b^2)$. Then
$$
               dQ=\nu\,G Z,\qquad
        G Z=dU+\tau(z-b R_1)(dz-b\,dx),\qquad
                 d(G Z)=-\tau b\,dL\wedge(dz-b\,dx).
$$
Here $G Z$ denotes a covector. At the axis $d\nu=0$ and $\nu\ne0$, so $dL=0$ there since $L$ is vertically independent. If $\lambda\ne0$, differentiating $L^2=\lambda U$ gives $R=0$ along the axis. Its horizontal acceleration would vanish everywhere, making the closed axis wholly vertical, impossible. Thus $L=0$ identically. Then $d(G Z)=0$, so $d\nu\wedge dQ=0$. Since $D\nu=0$ and $D Q=DF/2\not\equiv0$, $\nu$ is constant. This contradicts nonconstant $u$.

## 2. A Jordan block of length two

Suppose first the remaining eigenvalue $c$ differs from the rate $a$ of the Jordan block. In block coordinates with $M_h=aI+N_0$, $N_0^2=0$, $N_0\ne0$, the inverse metric has three independent symmetric horizontal coefficients at the exponential $e^{-2at}$, of polynomial degrees zero through two. For instance take the horizontal nilpotent in position $12$; the top coefficient has only entry $11$ and the linear coefficient has nonzero $12$ entry and zero $22$ entry. The vertical diagonal coefficient is independent. A nonzero mixed block would contribute at least one more coefficient by the distinct exponential $e^{-(a+c)t}$. This is excluded in [metric §4](metric.md).

Thus the blocks are orthogonal. In orthonormal coordinates in the plane we may take $N_0$ in position $12$ with some nonzero entry. As in [complex §2](complex.md) the four inverse coefficients give $g$ proportional to $(x-x_0,y-y_0,Z(z))$, with fixed horizontal center. Indeed the constant vector $K_h(x_0,y_0)$ would have to be parallel to every horizontal radial direction and hence zero. If $a\ne0$, the real rank-one limit for $y-y_0$ is obtained at the horizontal-dominant end by the leading polynomial term in $H_t$. This forces the scalar factor constant by [metric §2](metric.md), and then $u=0$. If $a=0$, then $c\ne0$ and the centered vertical coordinate gives a rank-one limit. The horizontal covariance gives $K\mu=2u\mu$ for the scalar factor $\mu$, so $c z Z'=c Z$ in centered height. The vertical factor $Z$ is linear with nonzero slope. As in [diagonal §1](diagonal.md), the physical gradient direction is that of a quadratic whose restriction to $z=0$ varies. A higher-order zero in the vertical scalar oscillator would force the factor to vanish identically. Thus the rank-one exponent is one, forcing a first-integral factor and then a constant factor. Again $u=0$.

If the rates coincide then $M=aI+N_0$ on three-space with a rank-one square-zero nilpotent. In orthonormal axes, up to multiplying $K$ by a constant, this nilpotent is the $12$ matrix unit. The metric after removing the common exponential is polynomial with rank-one limit at infinity. If $a\ne0$, [period-metric §2](period-metric.md) applies. If $a=0$ use [quadratic-metric §4](quadratic-metric.md) including arbitrary translations.

## 3. A Jordan block of length three

In a real Jordan frame the inverse metric, after removal of its exponential factor, is
$$
       (I-t N_0+t^2 N_0^2/2)\,G^{-1}\,
                  (I-t N_0+t^2 N_0^2/2)^T
$$
with $N_0$ having ones on the superdiagonal. Its five coefficients are independent. In positions $33,23,13,12,11$ the degrees are respectively $0,1,2,3,4$ with nonzero leading terms from $G^{33}$. Thus [metric §4](metric.md) applies. The remaining scalar matrix is uniaxial. This finishes the real repeated-eigenvalue case.
