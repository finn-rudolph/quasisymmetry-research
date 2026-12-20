# Distinct real eigenvalues of an affine generator

**CLAIM.** The standing case of [metric.md](metric.md) is impossible for three distinct real eigenvalues of $M$, including nonorthogonal eigenspaces.

Take real eigenvector coordinates with $K_i=m_i x_i+b_i$ and $m_1>m_2>m_3$. Use $G^{ij}$ for entries of $G^{-1}$. The $(i,j)$ entry of $C_t$ is $G^{ij} e^{-(m_i+m_j)t}$. Both extreme coordinates have real rank-one limits in [metric §2](metric.md), by taking $t\to\pm\infty$ in $H_t$ and dividing by its leading exponential. The inverse span $\mathcal W$ contains the first and third diagonal matrix units. We begin when it also contains the second.

## 1. Three diagonal units

By [metric (1)](metric.md),
$$
          \partial_i\log|g_j|=\partial_i\log|g_k|
                    \quad(\{i,j,k\}=\{1,2,3\}).
$$
All three components are nonzero on a generic box by span. The three common derivatives give a closed form, using the remaining index for each pair of mixed derivatives. Take a primitive $h$ there. Thus
$$
      g=e^h Z,\qquad Z_i=Z_i(x_i),\qquad
      K_i Z_i'/Z_i=m_i+\alpha,\qquad K h=2u-\alpha .               \tag{1}
$$
Indeed the three ratios less $m_i$ equal $2u-K h$ by acceleration covariance, hence are constant by separation of variables.

If any $G^{ij}$ with $i\ne j$ is nonzero, its corresponding symmetric pair of matrix units belongs to the inverse span by separation of exponentials and subtraction of available diagonals. Equation (1) of metric.md then gives $Z_i'=Z_j'$, a constant. It is nonzero by span. Thus $\alpha=0$, and $Z_i,Z_j$ are the same nonzero slope times centered coordinates, with each center fixed by its respective affine component. Additional cross terms give the same slope on the third component, the excluded central case. Otherwise the two-dimensional block is orthogonal to the remaining real axis and its radial property holds in orthonormal coordinates in the block. Locally $Z$ is a physical gradient, so $d h$ is proportional to $G Z$ by $dQ=e^h GZ$.

If the pair includes an extreme with nonzero rate, [metric §2](metric.md) gives $D h=0$ and hence constant $h$, contradicting (1). If it does not, the remaining isolated axis is an extreme with nonzero rate. By (1) its component too is a constant nonzero slope times its centered coordinate, possibly with a different slope. So in physical orthonormal coordinates $Z=\nabla U$ for a quadratic $U$, with nonzero slope in the horizontal block. The equality $g=\mu Z$ continues with analytic $\mu$ off the center by taking the scalar ratio. The isolated-axis rank-one limit has exponent one. Indeed a higher order would force $\mu=0$ on an open patch of its zero-coordinate plane by [metric (5)](metric.md). There $dU$ is nonzero even on the plane off the center, so $d\mu\wedge dU=0$ would force $\mu=0$ in a volume. Now $D\mu=0$ and again $\mu$ is constant. This finishes the oblique case with all three diagonal units.

## 2. Three orthogonal directions

We may now take $G=I$. Let $U=\sum U_i(x_i)$ with $U_i'=Z_i$. By (1), $d h\wedge d U=0$, and $h$ is nonconstant since $u$ is. Write $U=R(h)$ locally where $dh\ne0$ and $R'\ne0$. Also $D h\ne0$ generically by $DF\not\equiv0$. Put
$$
        k_i=2m_i+\alpha,\qquad q_i=K_i Z_i,\qquad
        q_i'=k_i Z_i,\qquad K q_i=k_i q_i .
$$
Thus $K U=\sum q_i$. Write $\prod_i(t-k_i)=t^3-a t^2-b t-c$. Then
$$
                   K^3 U=a K^2 U+b K U+cU+d                       \tag{2}
$$
for a constant $d$, as is seen by spatial differentiation. The three functions $U,K U,K^2 U$ are independent by the Vandermonde determinant on the distinct $k_i$. Equivalently $h,y=K h,z=K^2h$ give coordinates. Both $y$ and $z$ are first integrals by (1), $Du=0$ and $[K,B]=uB$. So is $K z$. Equation (2) reads
$$
     K z=a z+b y+\frac{cR+d}{R'}
                +\frac{R''}{R'}(a y^2-3y z)-\frac{R'''}{R'}y^3 .
$$
The right side is independent of $h$ in these coordinates. Hence $R''/R'=r$ and $(cR+d)/R'$ are constant.

If $r=0$, then $c=0$ and $K U,K^2 U$ are first integrals. Applying $D$ gives two equations $\sum k_i Z_i B_i=\sum k_i^2 Z_i B_i=0$. One $k_i$ is zero and the other two are distinct and nonzero. This forces two zero velocity components, impossible.

If $r\ne0$, $R$ is a constant plus an exponential with exponent $r$. Each of $K U,K^2U,K^3U$ is therefore $e^{rh}$ times a first integral. By another Vandermonde inversion on the $q_i$, $D q_i=r(Dh)q_i$ for each $i$. Thus
$$
                         k_i B_i=r(Dh) K_i .
$$
A zero $k_i$ forces $K_i$ identically zero and hence $\alpha=0$. The two remaining components give a radial horizontal velocity about a fixed line, excluded by [metric §3](metric.md) after continuing the direction identity. If none are zero, $B$ is parallel on an open set to the affine vector with components $K_i/k_i$ and hence everywhere by analyticity. Its components cannot vanish identically, since any identically zero $K_i$ would imply $\alpha=0$ and $k_i=0$. Its possible common zero is at most one point. Choose a closed magnetic trajectory avoiding that point. On this trajectory the proportionality factor has strict sign. A nonconstant coordinate would solve a scalar affine flow under a strictly monotone change of time, impossible by periodicity. This finishes the orthogonal case.

## 3. Coincident exponents in the inverse metric

It remains that $m_1+m_3=2m_2$ and $G^{13}\ne0$. Write the three coordinates as $x,y,z$ and normalize the direction of $g$ to $(v,1,w)$. The extreme diagonal units give $v=v(x,y)$, $w=w(y,z)$. Neither $v_x$ nor $w_z$ vanishes identically by [the plane test of metric §2](metric.md). Indeed the direction would be independent of that extreme coordinate, but its dual is not a right eigenvector by $G^{13}\ne0$.

The coefficient at $2m_2$ in [metric (1)](metric.md) gives
$$
          w v_y-v w_y+h(w_z-v_x)=0,\qquad h=G^{13}/G^{22}\ne0 .   \tag{3}
$$
Differentiate in $x,z$ to get $v_{xy}/v_x=w_{zy}/w_z$. On a generic box write
$$
      v=a(y)(V(x)+P(y)),\qquad w=a(y)(W(z)+R(y)).
$$
Dividing (3) by $a$ gives
$$
        a\{P'(W+R)-R'(V+P)\}+h(W'-V')=0 .
$$
Consequently $V''/V'=p_1$ and $W''/W'=p_3$ are constants, with $a R'=-h p_1$ and $a P'=-h p_3$. Since $K\log|v_x|=K\log|w_z|=-m_2$, we have $p_1 K_1=p_3 K_3$. The two sides are independent of each other's variables and at least one of $m_1,m_3$ is nonzero. Thus both sides vanish.

If $p_1\ne0$, $K_1\equiv0$, $m_3=2m_2\ne0$ and $p_3=0$. Shift the centers of $y,z$. Then $a=A/y$, $W$ is affine of nonzero slope, and $a R'=-h p_1$ makes $R$ quadratic with nonzero leading term. Thus on clearing $y$ the direction is
$$
           \big(V(x)+P,\ y/A,\ W(z)+R(y)\big)
$$
with $P$ constant. This real analytic direction relation continues over the solid since $V''=p_1 V'$ has entire solutions. On the patch of $z=0$ supplied by the rank-one limit for $z$ the component $g_3$ vanishes, but the third component of the displayed direction is generically nonzero there. Thus all of $g$ vanishes on a plane patch. This is impossible by [metric §2](metric.md) and $G^{13}\ne0$. Interchanging the extreme indices excludes $p_3\ne0$.

Now $P,R$ are constant and $V,W$ affine with the same nonzero slope by (3). Thus $g$ is proportional to
$$
                          (x-x_0,\ Y(y),\ z-z_0)
$$
with the two extreme centers fixed by $K$, using $K v=(m_1-m_2)v$ and $K w=(m_3-m_2)w$. If there is a cross term $G^{12}\ne0$ or $G^{23}\ne0$, the corresponding separate coefficient of [metric (1)](metric.md) forces $Y'=1$. This gives the excluded central case. Otherwise the horizontal extreme plane is orthogonal to the middle coordinate. The displayed vector is a physical gradient with radial horizontal component, and one extreme has nonzero rate. The last consequence of [metric §2](metric.md) gives a constant proportionality factor. The covariance of either extreme component now gives $u=0$, a contradiction.
