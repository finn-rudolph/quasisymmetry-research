# The pressure bifurcation, inverse and convergence

This is part of the **CLAIM** in [pressure.md](pressure.md). Throughout use the full mean and oscillating equations there, with (1) and the difference in (6) divided by $u$. We establish an inverse of the scaled derivative near the indicated limiting solution. Several features of the analytic scale and the smoothing method come from [X144's spin estimates](../X144/spin-inverse.md). The new terms include a pressure contribution to the principal spatial symbol, a scalar profile control, and a derivative of the actual flux spacing. They are included below.

## 1. The critical profile

Write $x=\log r\le0$, denote $\partial_x$ by a dot in this section, put $a_2=a(r^2/2)^2$ and let $\lambda=\dot a_2/a_2$. For $j,n\ne0$ set $C_0=j(j-2n)/n^2$. The homogeneous radial equation and zero trace in §3 of pressure.md have the Hermitian form
\[
 \mathcal L(H,H)=
 \int_{-\infty}^0 a_2\left(|\dot H|^2+(j^2-C_0\lambda)|H|^2\right)dx
                   +a_2(1) C_0|H(1)|^2,                         \tag{1}
\]
where $H(1)$ denotes the value at $r=1$. The form domain is $H^1(-\infty,0]$. The finite-energy endpoint selects the regular solution, which is unique up to scale by the homogeneous ODE. In fact its convergent series starts at $r^{|j|}$, and reduction of order gives a second solution growing like $r^{-|j|}$. The form is Fredholm from this domain to its dual. It is a coercive form plus a compact perturbation, since $\lambda$ decays at the infinite end and the boundary term has finite rank.

If $C_0<0$ integration by parts rewrites (1) as
\[
             \int a_2\big(|\dot H+C_0 H|^2+(j^2-C_0^2)|H|^2\big)dx .
\]
Here $C_0\ge-1$, so its only kernel occurs at $j=n=\pm1$ and is $H=r$. For $C_0\ge0$, $0\le\lambda\le9/20$, we have $j^2-C_0\lambda\ge j^2/10$ except possibly $j=-n=\pm1$. Indeed $C_0/j^2=1/n^2-2/(jn)\le2$ outside this exception. Only the exception needs tuning.

For $(j,n)=(-1,1)$ we have $C_0=3$. At $\gamma=0$ the form is strictly positive. At $\gamma=9/20$ choose a function $H=a_2^{-1/2}w$ with $w$ supported in a long interval well inside $d\ll r\le1$. After integrating the cross term the potential for $w$ is $1-3\lambda+\lambda^2/4+\dot\lambda/2$, close to $1-27/20+81/1600<0$ there. For instance use $d=e^{-40}$, $-30\le x\le-1$, and the first Dirichlet sine on that interval, extended by zero. Here $|\lambda-9/20|+|\dot\lambda|<4e^{-20}$, and the squared sine frequency is $\pi^2/29^2$. Thus the form is negative on that trial. Take the first loss of strict positivity, $\gamma_*\in(0,9/20)$, by continuity in operator norm and the Fredholm property. A nonzero kernel exists there and is simple. Its generator may be chosen positive: taking absolute value preserves the form on a real ground state, and a nonnegative solution cannot have an interior zero by uniqueness for the ODE. Its Robin condition prevents a zero at the right endpoint.

Normalize $H(1)=1$. Write $W=\dot H+3H$. By (10) of pressure.md,
\[
                  \dot W=(3-\lambda)W-8H .
\]
It starts positive near $r=0$ and vanishes at $1$, so is strictly positive in between by the sign of its derivative at any zero. For $h_0=\partial_\gamma\log a_2$, differentiating (1) on the kernel and subtracting $\mathcal L(H,h_0 H)=0$ gives
\[
 \partial_\gamma\mathcal L(H,H)
           =-\int a_2\,(\partial_\gamma\lambda)H(\dot H+3H)\,dx<0.   \tag{2}
\]
In particular the boundary residual for the regular solution normalized to $H(1)=1$ has nonzero derivative. The solution depends smoothly on $\gamma$ by its regular series and ordinary continuation. Equivalently the column obtained by varying $\gamma$ in the inhomogeneous solve pairs nontrivially with this kernel. These facts explain both scalar controls in the derivative. All constants below may depend on this fixed profile, however large.

## 2. Common width norms

Use the polar frame for the Fourier indices of label vectors, equivalently rotate vector components back under the disk rotation action. The bulk $L^2$ norm $\|\cdot\|$ includes $r\,dr$ and the angular Fourier weight $\exp(w(|j|+|n|))$ on the coefficients, with $0<w\le w_0$ small and fixed at a given solve. On the circle use $\|\cdot\|_b$. These norms are equivalent to sums of $L^2$ norms on the four edges of the angular shifts. Derivatives of scalars into vectors, divergence and curl commute with the rotation action. For time frequency $n\ne0$ put
\[
 N=|n|,\qquad R=(1+|j|/N^2)^{1/2},\qquad W_*=\frac{N}{1+\sqrt u N},
\]
using $N=1$ at zero when needed. Multiplication by a smooth strip coefficient is bounded at the same width in the norms below for each individual weight. The ratio under a shift $(j,n)\mapsto(j+l,n+h)$ is bounded by $C(1+|l|+|h|)^5$ for the indicated weights. Convolution and angular integration by parts through order 12 on the edges suffice, allowing the fixed shifts of the polar frame.

For oscillating unknowns $z,v$ (a label vector and a scalar) use
\[
 \mathcal X=\|R\nabla v\|+\|RN z\|+\|R(1+\sqrt u N)v\|
                   +\|N R^2 v\|_b+\|z\|_b .                    \tag{3}
\]
The data norm for bulk equations $f,p$ and trace $k$ is
\[
 \mathcal Y=\|R W_* f\|+\|R p\|+\|N^{-1}p\|_b+\|k\|_b .        \tag{4}
\]
Here $p,k$ denote data, unrelated to physical pressure or volume. Add $\|\delta q\|_b+|\delta A|+|\delta\gamma|$ on the unknown side. On the data side include absolute values for the two scalar normalizations and $\|R d_i\|+\|d_i\|_b$ for the two time mean equations of (5) of pressure.md. The mean vector $d_1$ has two components. In particular $y\mathcal H\delta q$ obeys those same mean bounds with cost $C\|\delta q\|_b$ by integrating $r^{2|j|}r\,dr$ on each angular frequency. This is why we use harmonic extension for the radial gauge.

## 3. Reference solve

Take the derivative of the limiting system (9),(5) of pressure.md at the limiting solution, retaining one extra term $-u_{\rm hi} T v$ in the first equation at $|n|\ge n_0$. Here $u_{\rm hi}=u$ in that range, zero elsewhere, and $n_0$ is a sufficiently large **fixed** integer. In this section $z,v$ stand for variations. Solve
\[
 \begin{split}
 \operatorname{div}z-u_{\rm hi}Tv &= f,\\
 \nabla v+Tz+2Jz+\Lambda (v+T^{-1}y\cdot z)
                +\delta\gamma\,p_* &=p,\\
 Tv+y\cdot z+\delta q+y\cdot d_1-\delta A\cos(s+t)&=k\quad(r=1),   \tag{5}
 \end{split}
\]
where $p_*=(\partial_\gamma\Lambda)T^{-1}(Tv_*+y\cdot z_*+e)$ is smooth and supported in the two exceptional pairs and their conjugates (in the polar frame). The two scalar rows are $[y\cdot z]_{\pm1,1}$ with the prescribed variations as data. The mean rows in the original variables give $\Pi\delta Y=d_1+y\mathcal H\delta q$, $\Pi\delta Z_1=d_2$. Thus $\delta q$ follows at once from averaging the trace. We prove a bound by the data norm of §2, uniformly in $u$ and $w$.

### Large time frequencies

Write $b_0=a_2^{-1}$ and $v'=a_2 v$. In one time mode (5) gives
\[
 z=(i/n)\mathcal M_n(b_0\nabla v'-p),\qquad
 \mathcal M_n=\left[I+(2/(in))J-\Lambda\otimes y/n^2\right]^{-1}.
\]
The matrix inside the inverse is Hermitian since $\Lambda$ is radial, and is uniformly positive for $N\ge n_0$ since $|\Lambda\otimes y|=\lambda<1$. It preserves rotations in the sense of equivariance. The weak equation has left side at test function $\varphi$
\[
 \int b_0\mathcal M_n\nabla v'\cdot\overline{\nabla\varphi}
       +u n^2\int b_0 v'\bar\varphi+n^2\int_{\partial}b_0 v'\bar\varphi
\]
and right side
\[
 \int\mathcal M_n p\cdot\overline{\nabla\varphi}
                       +in\int f\bar\varphi-in\int_{\partial} k\bar\varphi .
\]
Indeed the conormal of $\mathcal M_n(b_0\nabla v'-p)$ is $-i n k-n^2 b_0 v'$. On a single angular frequency the energy square root controls
$\|\nabla v'\|_2+(1+\sqrt u N)\|v'\|_2+N R\|v'\|_{2,b}$ by disk Poincaré with boundary term and the minimum energy $|j|$ times the squared boundary norm of a harmonic extension. Variational solution and multiplication by $R$ give (3) with right side (4), using $R/(1+\sqrt u N)$ times $N$ on the divergence data. For the boundary components use $z_r=k-in v$ and $in z_s=p_s-\partial_s v-2z_r$ on $r=1$. Here and below $p_s,z_s$ are unit tangential components. This proves the large time estimate after square summation.

### Bounded time frequencies

Now $0<N<n_0$ and $R\asymp\sqrt{1+|j|}$. Lift $f$ by $z=\nabla P_0$ with $\Delta P_0=f$ and zero Dirichlet data. Energy and Poincaré give the $R$-weighted bulk bound and the boundary gradient is bounded in $L^2$ by testing against the harmonic extension of each angular mode in Green's formula. Subtract the contributions in all remaining equations. They obey (4) by the previous bounds. Write $p,k$ for the remaining oscillating data and temporarily suppress both scalar columns.

When $j=0$ a solenoidal radial component vanishes. Take $z_s=p_s/(in)$, and solve $\partial_r v+(\lambda/r)v=p_r+2z_s$ with $in v(1)=k$. The integrating factor $a_2$ and Poincaré with boundary term give the required bound. For $j\ne0$ use the solenoidal representation of §3 in pressure.md. The tangential equation and the radial weak equation give
\[
 v=(i/j)(2H-(n/j)\dot H-r p_s),\quad
 \mathcal L(H,K)=
 \int a_2\left[\frac{j^2}{in} r p_r\bar K-\frac jn r p_s\dot{\bar K}\right]dx
                     + a_2(1)\frac{j^2}{n^2}k\bar K(1).           \tag{6}
\]
Indeed the strong radial right side includes $(j/n)\partial_x(a_2 r p_s)$, and the boundary equation has $(n^2/j^2)(\dot H+C_0 H)+(n/j)p_s=k$, cancelling its endpoint contribution. No derivative of the data is used in the estimate.

For large $|j|=J_0$ at these bounded times, $C_0\asymp J_0^2$ and (1) controls
\[
 E_i^2=\int(|\dot H|^2+J_0^2|H|^2)dx,\qquad J_0^2|H(1)|^2 .
\]
For $k=0$ the right side costs $C J_0\|p\|_2 E_i$, hence $\|z\|_2=E_i/J_0\le C\|p\|_2$ and $|H(1)|\le C\|p\|_2$. For $p=0$, testing against $H$ gives $|H(1)|\le C|k|$. The solution minimizes the interior form at this endpoint, so comparison with $r^{J_0}H(1)$ gives $E_i^2\le C J_0 |k|^2$. Thus $\sqrt{J_0}\|z\|_2\le C|k|$ for this part. Formula (6) gives $J_0\|v/r\|_2\le C(\|z\|_2+\|p\|_2)$, and the radial equation bounds $\|\partial_r v\|_2$ by the same right side. The constant is allowed to depend on $d$. To control the boundary at high $j$ we give details because the angular derivative of $v$ occurs in the tangential component. Disk harmonic minimality gives
\[
 J_0 |v(1)|\le C\sqrt{J_0}\|\nabla v\|_2 .
\]
Now use the same boundary tangential equation as above. This proves (3) with (4) for these modes.

There remain just finitely many modes. Use (1) and Fredholm solvability. At $(-1,1)$ first choose $\delta\gamma$ to annihilate the one compatibility condition in (6). It pairs nontrivially by (2), since the column is precisely the change of the radial equation on the normalized solution with its boundary operator fixed. At $(1,1)$ the cosine coefficient of $\delta A$ pairs nontrivially with $H=r$ at the boundary, so choose it after including the effect of $\delta\gamma$. Reflection gives the real scalar conditions, and the conjugates follow at once. In each kernel add the homogeneous solution to match the corresponding scalar normalization using $H(1)=1$. The bounded inverses on the orthogonal complements, (6), and the same boundary identities give the finite-mode bound. This completes (5).


## 4. Perturbing the inverse on the current width

Write $\mathfrak y=(Y,Z_1,q,A,\gamma)$ for the scaled unknowns, $\mathfrak y_*$ for their limiting values, and $|\cdot|_{j,w}$ for the supremum through $j$ ordinary derivatives on every shift in the width $w$ (Cartesian disk derivatives, in the rotated frame). Assume
\[
                  \rho=u+|\mathfrak y-\mathfrak y_*|_{80,w}
\]
is sufficiently small. We now use the **exact** derivative of the equations. Variation of geometry in this section means variation of $(U,Z)$ by $(\mathcal R(t)\delta Y,\delta Z_1)$, removing the common factor $u$ against the denominator in the bulk and strength residuals. The variation of the phase in the cosine still includes the small factor $u$.

Use the notation
\[
 W_i=X_i-m\epsilon^2 b_i V,\qquad g_{ij}=W_i\cdot W_j/(\epsilon^2 h),
 \qquad D_i=\partial_i-u b_i T,\qquad G_0=\log h/(2u).
\]
All are used via their regular scaled formulas. Decompose a variation by
\[
 \delta X=m\epsilon^2 v_0 V+W_i\eta_i,\qquad
 \begin{split}
 \mathcal R(t)\delta Y &= (\partial_y U)\eta+u D(v_0-b\cdot\eta),\\
 \delta Z_1&=(\partial_y Z)\eta+L(v_0-b\cdot\eta).
 \end{split}                                                     \tag{7}
\]
Here $D,L$ are the vector and scalar in (3) of pressure.md. The identities obtained by varying the metric and volume (cf. [X144, (7)](../X144/transverse.md)) are
\[
 \begin{split}
 \delta\mu &= D_i\eta_i-u T v_0+(D_i\mu+u T b_i)\eta_i+u v_0 T\mu,\\
 \delta b_i&= D_i v_0+g_{ij}T\eta_j+(D_j b_i-D_i b_j)\eta_j+u v_0 T b_i,\\
 \delta F &= h[T v_0+(D_i G_0-T b_i)\eta_i+u v_0 T G_0].          \tag{8}
 \end{split}
\]
For the last one differentiate the squared speed, using $[T,D_i]=-u(Tb_i)T$. For the volume use divergence in density $h e^\mu$ and subtract $\delta\log h$. For $b_i$ take the variation of $V^\flat/h$ on the vectors $D_i$; Lie transport of the covector gives all terms except $g_{ij}T\eta_j$, which comes from varying the time direction. These identities hold without requiring any equation.

The derivative of the second bulk residual is
\[
 Q\delta b+c P\,\nabla\delta S+\nabla S(c\,\delta P+c' P\,\delta S)
                     +(\partial_\gamma c)(P/u)\nabla S\,\delta\gamma ,
 \qquad \delta S=\Pi\delta F,\quad \delta P=T^{-1}Q\delta F.       \tag{9}
\]
In (9) $c'$ is the $S$ derivative. The unscaled numerator $P=O(u)$ because the seed is time independent in $F$, and $P/u$ is a regular difference quotient in the scaled variables. The same holds through every fixed derivative order. Make the crucial change of unknowns
\[
                 z=Q\eta,\qquad v=Qv_0+c P\,\delta S .            \tag{10}
\]
Then the spatial derivative of (9) on the variations occurs only as $\nabla v$; the additional term is $-\nabla(cP)\delta S$. In particular no derivative of an unknown mean is required.

Here are details of stability of this change and of the estimates. In $\delta S$ integrate the $h T v_0$ term by parts. In $\delta P$ use
\[
 T^{-1}Q(h T v_0)=Q(h v_0)-T^{-1}Q((T h)v_0).
\]
Thus both are operators of order zero in time, using only smooth factors, time projections and a primitive. In (10),(7) and the two mean equations solve for $\Pi\eta,\Pi v_0,\delta S$ given $z,v,\delta q$ and the mean data. Substitute $v_0=\Pi v_0+v-cP\delta S$, $\eta=\Pi\eta+z$. This gives a finite matrix at each label point. At the seed,
\[
 \Pi\eta=d_1+y\mathcal H\delta q,\quad \Pi v_0=d_2+Jy\cdot\Pi\eta,
 \quad \delta S=y\cdot\Pi\eta,\quad \delta P=v+T^{-1}y\cdot z .
\]
The matrix stays invertible and its solution differs from these expressions by coefficients of size $O(\rho)$. These bounds apply on common shifted strips. In particular the mean quantities have bulk $R$ bounds (at $n=0$) and unweighted boundary bounds by (3) and the mean data and $\delta q$ norms. The maps to means retain the $R$ weight by the multiplier estimate in §2. From a mean back to a time-dependent field through smooth coefficients one may also put any fixed small power of $N$ on the output, here at most two, by differentiating those coefficients. These observations apply to $Qv_0-v$ with factor $O(u)$. The spatial factors from $\mathcal H$ have the stated half derivative gain in the bulk.

Compare now to (5).
* In the first row $Q\partial_i\eta_i=\operatorname{div}z$. The term $-uQ(b_i T z_i)$ costs $C\sqrt u\|RN z\|$ after applying $R W_*$, by $u W_*\le\sqrt u$ and the multiplier estimate. The omitted low part of $-u T v$, the replacement of $Qv_0$ by $v$, and $u v_0 T\mu$ have bounds $C(\sqrt u+\rho)$ times the unknown and mean data norms. The drift has $O(u)$ coefficients since $\mu=0$ at the seed and $T b_i=0$ there. Use $W_*\le N$ for $z$ and the mean estimates just given.
* In the second row after (10), $Q(g Tz)-Tz$ is bounded with factor $O(u)$ both in $\|R\cdot\|$ and $\|N^{-1}\cdot\|_b$, since $g=I+O(u)$. The change from $2Jz$ has the same bounds, using $b=Jy+O(u)$. The tilt $-u Q(b_i T v_0)$ in $D_i v_0$ costs $C\sqrt u$ by $\sqrt u N v$ in (3) and the boundary bound. The remaining terms of (9) have order zero. The terms with $P,\nabla P$ on $\delta S$ cost $O(u)$ and $c\nabla S\,\delta P$ differs from $\Lambda(v+T^{-1}y\cdot z)$ by $O(\rho)$. The scalar column differs from $p_*$ by $O(\rho)$ by the expansion at (9) of pressure.md. All these bounds use ordinary derivatives through at most order 30 of the coefficients.
* On the boundary use the third equation of (8) and the mean solve. The principal term is $T v+y\cdot z+y\cdot d_1+\delta q$. Errors are bounded by $C\rho$ with (3), since one time derivative of $v$ is controlled there and the change from $v$ to $Qv_0$ is a smooth coefficient times a mean. In differentiating $A\cos(t+\chi)$ the difference in the amplitude column is $O(u)$ and the phase contribution costs $C u$ by [the phase estimate](pressure-collar.md#2-definition-of-the-phase-functional), (7) and (3). The two normalizations use (7) directly with the same small difference.
  
It follows that the difference composed with the reference inverse has norm $<1/2$ on the full data space (4) with the extra rows. A geometric series proves the same bound as in §3 up to a constant for the actual inverse. All operations preserve reflection and reality. This construction may initially use separate boundary traces for $p$ and for $z$ in the completed norms. The next section shows that genuine smooth data give actual traces.

## 5. Regularity of the inverse

For smooth data with the prescribed strip derivatives let $e_j$ denote their $|\cdot|_{j,w}$ norm and $B_j=1+|\mathfrak y|_{j,w}$. We claim, with $j\ge80$, $0<\delta<w\le w_0$,
\[
 |\Delta\mathfrak y|_{j,w-\delta}
 \le C_j\delta^{-q_j}(e_{j+60}+ B_{j+60} e_{80}),              \tag{11}
\]
for finite exponents $q_j$. This is a tame estimate, in that at most one factor needs the high norm. We detail the derivative recovery since an invertible finite matrix of boundary harmonics alone would not suffice.

The bound of §4 gives every angular derivative in bulk and on the boundary on a strictly smaller strip, at a cost of powers of $\delta^{-1}$ times $e_{80}$. In Cartesian tensor notation the angular derivative on the disk is the rotation action. The harmonic extension of $\delta q$ has arbitrary ordinary derivatives there with the same costs by its series in $(y_1\pm i y_2)^{|j|}$. This gives the analogous control of all spatial derivatives of the mean gauge input.

In the disk the two equations have the structure
\[
 \begin{split}
 \operatorname{div}z&=f+\mathcal B_1(z,v,d),\\
 \nabla v+Q(g Tz)+2Jz+\Lambda(v+T^{-1}y\cdot z)
                              +\mathcal B_2(z,v,d)&=p .          \tag{12}
 \end{split}
\]
Here $d$ collects the known means $d_1+y\mathcal H\delta q,d_2$ and scalar controls. The operators in $\mathcal B_i$ are the rows of (8),(9) after (10) and the finite mean solve. In $\mathcal B_1$ there are at most first time derivatives and no spatial derivatives on the displayed arguments. In $\mathcal B_2$ the only remaining positive time derivative on $z,v$ is a smooth multiple of $T v$ followed by projection, from $D_i v_0$. In particular its coefficient on $z$ is a time operator of order zero of size $O(\rho)$. The $2Jz$ and $\Lambda T^{-1}y\cdot z$ terms displayed explicitly are essential for these assertions.

Take spatial curl of the second row and apply $T^{-1}Q$. Replace $\operatorname{curl}J z$ by $\operatorname{div}z$ from the first row. Put on the left every differentiated term in $z$ other than that divergence. The result has the form
\[
 \operatorname{curl}[(I+\mathcal K)z]=p_1,\qquad
 \mathcal K=\Lambda\otimes y\, T^{-2}
      +T^{-1}Q(g-I)T + T^{-1}Q\,\mathcal B_{2,z},                \tag{13}
\]
where $\mathcal B_{2,z}$ is the part of $\mathcal B_2$ acting on $z$. In $p_1$ all spatial derivatives of $v$ can be replaced by (12), commuting through the finite sums of time operators with derivatives falling on smooth coefficients as needed. Thus $p_1$ uses no spatial derivatives on $z,v$, at most a fixed number (two suffice) of time derivatives, and at most one spatial derivative of data and gauge inputs. These identities hold distributionally.

At each point the operator norm of $\mathcal K$ on time $L^2$ is bounded by $9/20+C\rho<1$, uniformly on the shifted disks. The leading term has norm at most $\lambda$ since the radial tensor is unchanged after rotating back. For the second term write $T^{-1}Q(g-I)Tz=Q((g-I)z)-T^{-1}Q((Tg)z)$, and the last term is small by §4. All spatial derivatives of $\mathcal K$ have bounds from the corresponding coefficient derivatives. The same argument holds on any real time period at a fixed complex time shift.

On an annulus $r>1/3$ the divergence and gradient in (12) give $\partial_r z_r,\partial_r v$ by already controlled angular derivatives and terms of order zero in space. Equation (13) recovers the radial derivative of the tangential component of $(I+\mathcal K)z$. The scalar time operator $I+\mathcal K_{ss}$ is invertible with uniform bound by the preceding estimate. This first recovers one weak derivative by applying the differentiable inverse to the product, then higher orders inductively. The argument reaches the boundary. In the interior, use the identity
$\|\nabla z'\|_2^2=\|\operatorname{div}z'\|_2^2+\|\operatorname{curl}z'\|_2^2$ for a compactly supported plane vector. In estimating $\operatorname{curl}(\mathcal K z')$ one needs a bound without any dimensional loss on the leading term. At principal order
\[
 \|\partial_1(\mathcal K z')_2-\partial_2(\mathcal K z')_1\|_2
       \le \sqrt2(9/20+C\rho)\|\nabla z'\|_2
                        +C\|z'\|_2 ,
\]
by Cauchy–Schwarz, and the coefficient is still strictly smaller than one. Absorb this term after cutoff. For weak data use spatial mollification of the compactly supported equations. The differentiated commutator kernel contains the difference of $\mathcal K$ at the two points, bounded in operator norm by their distance times a fixed derivative bound. The kernel times this distance has uniformly bounded integral. The remaining undifferentiated convolution with a coefficient derivative is bounded as well. Extend the coefficients by a cutoff inside the disk to keep the small norm. This proves the first derivative by weak compactness. The same estimates for spatial derivatives with nested interior cutoffs recover arbitrary derivatives. Use (12) for the scalar throughout.

The scalar has its actual boundary trace from $H^1$ already in (3). The weak normal trace of $z$ agrees with the assigned normal value by integration by parts in the reference solve and its limits, since (12) gives its divergence in $L^2$ after angular shrink. For the tangential trace, the reference tangential equation passes to limits as a relation of the assigned traces (smooth data with independently prescribed $p$ trace are dense by thin layers and finite angular truncation). After recovery the actual traces satisfy the same full tangential equation from (12). In the difference the known scalar and normal component cancel. At the seed, the tangential component of $2Jz$ uses only the normal component, and $\Lambda$ is purely radial. Thus on the zero-mean difference $z_s^{\rm diff}$ the leading equation is $T z_s^{\rm diff}=0$. All additional terms after applying $T^{-1}Q$ are small bounded time operators, including the mean solve of §4, by the same estimates as (13). This forces the difference to be zero. The reconstructed means and (7) therefore give the true boundary values.

We spell out the counts for (11). At each step work on smaller angular strips, dividing the available loss into finitely many fractions depending on $j$. Angular or time derivatives of a previous spatial order then cost only a power of the inverse loss. This applies also to the rotation derivatives needed on the annulus, since ordinary spatial derivatives were recovered on a slightly larger strip at the preceding step. In the differentiated leading terms of (13), $h\ge1$ derivatives falling on $\mathcal K$ leave at least $h$ fewer derivatives on the unknown. The cost is $C_h B_{h+12}$ by (7)–(10) and the mean solve, using time integration by parts as above. Coefficients of terms in $p_1$ or in (12) without spatial derivatives on the unknown have the same bound, counting any one derivative moved to a coefficient in forming the curl against the spatial order. The inverse $I+\mathcal K_{ss}$ used to recover a highest derivative needs only its low norm, since the differentiated products can first be expanded. For $j+4$ recovered orders the products ending at a data derivative of order $l$ consequently use factors $B_{h+12}$ with $\sum h\le j+10-l$, allowing data norm $e_{l+8}$ or $e_{80}$ (including the harmonic extension cost). This follows inductively by expanding the equations in decreasing order of spatial derivatives; coefficients with no differentiated order cost only a bounded constant. Interpolate on each shift between orders $12,j+60$ for coefficients and $80,j+60$ for data. The total exponent is at most
\[
 \frac{j+10-l}{j+48}+\frac{\max(0,l+8-80)}{j+60-80}\le1
                  \qquad(0\le l\le j+10).
\]
The elementary interpolation bound follows by extension on the fixed disk, difference quotients and optimizing their length. Angular losses also control time derivatives through Sobolev embedding. Disk Sobolev embedding and reconstructing (7) give (11). The costs for any fixed order are uniform in small $u$. This argument uses only shifted data compatible with the Fourier construction, since all solves up to the angular shrink are performed on one weighted Fourier space.


## 6. Nonlinear convergence

Let $\mathcal F$ consist of the scaled bulk and strength residuals and (5) of pressure.md, incorporating (7) there by the off-solution formula. These equations are regular analytic expressions in the scaled variables near $u=0$, including the primitive $P$ and the integral formulas in pressure-collar.md. In particular every division by $u$ has a numerator zero for all scaled inputs at $u=0$ and can be interpreted by integrating its parameter derivative. No inverse powers of $u$ occur in estimates. With $e_j=|\mathcal F(\mathfrak y)|_{j,w}$ we have for $j\ge80$
\[
 e_j\le C_j B_{j+6},\qquad
 |\mathcal F(\mathfrak y+\Delta)-\mathcal F(\mathfrak y)
                 -D\mathcal F(\mathfrak y)\Delta|_{80,w}
           \le C|\Delta|_{86,w}^2 .                              \tag{14}
\]
Here the low Taylor estimate and the bounded first derivative at those orders use bounded through order 90 and suitably small increments. For the first estimate, all geometric formulas use at most three derivatives, with projections and centered primitives bounded after shifting the angles. Harmonic extension has sup norm derivative estimates through order $j$ with $j+2$ derivatives on the circle by its Fourier series. Apply the chain rule on each shifted set and ordinary derivative interpolation between the low and high norms. This proves (14).

Use the rotation and time equivariant smoothing $S_N$ of [X144, (28)](../X144/iteration.md#3-smoothing-and-iteration) componentwise, ordinary periodic smoothing for $q$ and identity on scalars, preserving the reflection. It acts on each angular strip with
\[
 |S_N g|_j\le C_j N^{j-l}|g|_l,\quad
 |(1-S_N)g|_l\le C_j N^{l-j}|g|_j\quad(0\le l\le j).
\]
For clarity, one can extend through $r=1$ by a sum of reflected, rescaled copies at $1-2^i(r-1)$ with a cutoff near the boundary. Use coefficients $\prod_{k\ge0,k\ne i}(1+2^k)/(2^k-2^i)$. Finite Lagrange interpolation and the bound $C2^{-i(i+1)/2}$ give matching of all derivatives in the limit and bounded extension at each order. Convolve with a dilated radial Schwartz kernel with compactly supported Fourier transform identically one near zero, periodizing in time. Kernel derivative bounds and vanishing moments give the estimates. The extension and convolution commute with the angular actions, hence the same estimates apply on the shifted families.

Take $w_i=W(1+2^{-i})$, $2W\le w_0$, $\delta_i=w_i-w_{i+1}$. Start from the limiting solution. At each step take the inverse above on the current width for data $-\mathcal F$, obtaining $\Delta_i$ on width $w_{i+1}$. Update by $S_{N_i}\Delta_i$ there, with
\[
 N_0=u^{-1/1200},\qquad N_{i+1}=N_i^{3/2}.
\]
We verify
\[
 e_{80}\le N_i^{-1000},\qquad B_{30000}\le N_i^{200},
 \qquad |\mathfrak y_i-\mathfrak y_*|_{240,w_i}\text{ small}.      \tag{15}
\]
At the first step the error is $O_j(u)$ by the limiting solve and regularity in $u$. Any fixed finite list of constants times powers of $\delta_i^{-1}$ is bounded by $N_i$ for all $i$ by decreasing $u$. From (14) $e_{29994}\le N_i^{201}$, so by interpolation $e_{300}\le N_i^{-980}$, $B_{300}\le N_i^5$. Applying (11) at 240 and the smoothing bound gives
\[
 |\Delta_i|_{240,w_{i+1}}\le N_i^{-970},\qquad
 |S_{N_i}\Delta_i|_{240,w_{i+1}}\le N_i^{-965}.
\]
At order 29934 we obtain $|\Delta_i|_{29934,w_{i+1}}\le N_i^{205}$, giving a tail smaller than $N_i^{-3000}$ at order 86. The exact derivative cancels the old residual on the full increment. By (14) the smoothing tail and Taylor error give new residual $\le N_i^{-1800}$ through order 80. Summability preserves the low neighborhood. For each $j\ge146$ smoothing the bound (11) at $j-66$, using (14), gives
\[
                  B_j^{\rm next}\le C_j\delta_i^{-q'_j} N_i^{66}B_j .
\]
At $30000$ this is at most $N_i^{300}=N_{i+1}^{200}$, completing the induction. At any higher fixed order the same inequality gives $B_j\le C_{j,u} N_i^{200}$ since the coefficient preceding $N_i^{66}$ is eventually at most $N_i$. Interpolation of increments with these bounds proves convergence at all orders on the fixed remaining strip of width $W$. The solution is real, smooth on the closed disk and analytic in the angles. Finally the first correction is $O(u)$ through order 240 by (11) on the fixed limiting solution, and the remaining sum is $O(N_1^{-965})=o(u)$. This proves the asserted $O(u)$ closeness, with all geometric conclusions as in pressure.md.

