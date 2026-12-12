# Uniform right inverse for the rapidly rotating section

We solve (8) of [transverse.md](transverse.md). The independent variables are the unit disk and $2\pi$-periodic fast time. Take a small fixed angular strip of width $w$ in disk rotations and time, with $0<w\le w_0$ so that (2) there is analytic on a larger strip. Let $|\cdot|_{j,w}$ denote the supremum of ordinary derivatives through $j$ on the real disk times time for all these complex angular shifts. On the boundary use angular derivatives. Vector components in the plane of labels are rotated back when shifting, so $\nabla_y,\operatorname{div}_y,\operatorname{curl}_y$ commute with the shifts on their respective spaces. Equivalently, use the polar frame in measuring angular Fourier indices of a disk vector. The polar frame need only be defined almost everywhere.

Suppose the unknowns $Y=(U,Z,d,A)$ differ from the seed by sufficiently little in $|\cdot|_{60,w}$ and $0\le\sigma,\kappa$ are sufficiently small. All estimates below are uniform in those parameters, **including the zero limit**. We will only apply the result to smooth approximants with angular analyticity.

## 1. Norms and mean equations

For $n\ne0$ the time frequency and $j\in\mathbb Z$ the angular disk frequency use
\[
 N=|n|,\qquad R_*=(1+|j|/N^2)^{1/2},\qquad
 W_*=\frac{N}{1+\sqrt\kappa N}.
\]
Use $\|\cdot\|$ for the square-summed Fourier $L^2$ norm with weights $\exp(w(|j|+|n|))$, using $r\,dr$ also in the bulk. It is equivalent to the maximum of the four $L^2$ edge norms. The subscript $b$ on a norm means boundary measure. All time multipliers on zero-mean data can use $N=1$ at zero for multiplication estimates. For $u=Qv,\ z=Q\eta$ use the sum
\[
 \mathcal X=
 \|R_*\nabla u\|+\|R_*N z\|+\|R_*(1+\sqrt\kappa N)u\|
      +\|N R_*^2 u\|_b+\|z\|_b .
\]
Unknown boundary traces are included in this norm. The corresponding norm for the bulk and boundary data $(f,p,k)$ of (8) is
\[
 \mathcal Y=\|R_* W_* f\|+\|R_*p\|
                       +\|N^{-1}p\|_b+\|k\|_b.                 \tag{12}
\]
Here $k$ may include time frequency zero. Multiplication by smooth strip coefficients is bounded for each of these individual weights, at cost $C|\cdot|_{12,w}$. Indeed the ratio of weights under a shift $(j,n)\mapsto(j+l,n+h)$ is bounded by $C(1+|l|+|h|)^4$ by the displayed formulas, with a bounded extra shift on changing frame. Integrate by parts on the two angles on each edge and sum the resulting convolution using radial suprema for the coefficients. The Fourier projections and the time primitive on $Q$ are bounded as well.

First eliminate the means of $(v,\eta)$ in (8) by the last two equations there. This is a pointwise matrix solve on the disk using (6) and $\dot d$ as a parameter. At the seed at zero parameters the result is
\[
 \Pi\eta=d_1+\zeta y\dot d,\qquad
 \Pi v=d_2+(Jy)\cdot\Pi\eta.
\]
The matrix stays uniformly invertible by closeness. On the boundary the actual means differ from these by at most
\[
 C\delta_0\left(\mathcal X+\|\dot d\|_b+
                               \|(d_1,d_2)\|_b\right)            \tag{13}
\]
in boundary norm, where $\delta_0=\sigma+\kappa+|Y-Y^0|_{60,w}$. This follows from (6), since at the seed the coefficients after multiplication by $R(-t)$ in the first equation have no time dependence. No derivative of the means enters the projected bulk equations. Thus the gauge in the interior is recovered only after the boundary solve.

## 2. Reference system

Use the following reference operator for $(z,u,\dot d,\dot A)$:
\[
\begin{split}
 \operatorname{div} z-\kappa_{\rm hi} T u&=f,\qquad
 \nabla u+Tz+2J z=p,\\
 z_r+T u+\dot d-\operatorname{Re}(\dot A e^{it} E(s))&=k
                                            \quad (r=1).
\end{split}                                                     \tag{14}
\]
Here $z_r$ is the normal component, and $\kappa_{\rm hi}$ is $\kappa$ at $|n|\ge3$, zero at lower frequencies. In using (14) subtract $y\cdot d_1$ from the right side of the actual boundary equation. We will prove that (14) has a linear right inverse with
\[
 \mathcal X+\|\dot d\|_b+|\dot A|\le C\mathcal Y.                \tag{15}
\]

### High time frequencies

Take $|n|\ge3$. Put
\[
 H_n=\frac{I_2+(2i/n)J}{1-4/n^2},\qquad
 z=\frac{i}{n} H_n(\nabla u-p).
\]
The matrix is Hermitian positive definite with eigenvalues uniformly between $3/5$ and $3$. For each angular mode $j$ the scalar problem is
\[
\begin{split}
 \int_D H_n\nabla u\cdot\overline{\nabla v}
       +\kappa n^2\int_D u\bar v+n^2\int_{\partial D}u\bar v
  = \int_D H_n p\cdot\overline{\nabla v}
                  +i n\int_D f\bar v-i n\int_{\partial D}k\bar v .
\end{split}                                                     \tag{16}
\]
Indeed the prescribed conormal of $H_n(\nabla u-p)$ is $-i n k-n^2 u$. The form respects the circular modes by rotational covariance. Its energy norm $\mathcal E$ controls
\[
 \|\nabla u\|_2+(1+\sqrt\kappa N)\|u\|_2+
                                     N R_* \|u\|_{2,b}.
\]
Use disk Poincaré with boundary term for the scalar, and
$|j|\|u\|_{2,b}^2\le\|\nabla u\|_2^2$ by the energy-minimizing harmonic extension $r^{|j|}$ for that mode. Thus (16) has a unique variational solution and
\[
 R_* \mathcal E\le C\left(R_*\|p\|_2+R_*W_*\|f\|_2+\|k\|_{2,b}\right).
\]
All norms on this line are for this single mode. The boundary normal of $z$ is $k-i n u$. Its tangential component follows from
\[
 i n z_s=p_s-\partial_s u-2 z_r
\]
at $r=1$, where $p_s$ denotes the tangential component. These two estimates give $\|z\|_{2,b}$ since $|j|/N\le N R_*^2$. The formula for $z$ gives the bulk estimate. Square summation proves (15) on these frequencies.

### Low time frequencies

Take $n=\pm1,\pm2$. In particular no inversion of $i n I_2+2J$ is required at its singular frequencies. Here $R_*$ is comparable to $(1+|j|)^{1/2}$ and $W_*$ to one. First construct a particular solution of the two bulk equations:
\[
 \Delta P_1=f,\qquad \Delta P_2=(\operatorname{curl}p-2 f)/(i n),
 \qquad P_1=P_2=0\ \text{on }\partial D,
 \qquad z=\nabla P_1+J\nabla P_2.
\]
The vector $p-i n z-2Jz$ is curl-free by $\operatorname{curl}Jz=\operatorname{div}z$ and therefore equals $\nabla u$ on the disk. Set the disk mean of $u$ to zero. Energy and Poincaré for the two Poisson problems bound $\|R_* z\|$ and $\|R_* \nabla u\|$ by the bulk data terms in (12), mode by mode. The harmonic extension bound and Poincaré with zero mean control $\|R_*^2 u\|_b$ as well, including $j=0$ by the ordinary trace inequality. For the normal derivatives of $P_i$, test Green's identity with the harmonic extension of an angular boundary mode. Its gradient norm is $\sqrt{|j|}$ times the boundary norm and its scalar norm is bounded by a constant times that norm. The volume term with $\operatorname{curl}p$ integrates to a gradient pairing plus a boundary term with $p_s$. This proves the estimate on $\|z\|_b$. In particular the particular solution's trace in (14) has the required bound.

For the remaining homogeneous bulk solve use (10) in transverse.md. For $j\ne0$ the factor
$|j|+n(n-2\operatorname{sign}j)$ dominates $c|j|$ except at the two pairs $(j,n)=(1,1),(-1,-1)$ where it is zero. For all other nonzero $j$ solve by dividing by this factor. The corresponding harmonic gradient has $L^2$ norm proportional to $\sqrt{|j|}$ times the scalar boundary coefficient, so all parts of (15) are controlled. At $j=0$ simply use a constant $u$ and $z=0$ for the homogeneous solve.

At the two exceptional pairs use $\dot A$ to fit the residual there **before** solving the other rows, setting the free homogeneous harmonic gradient to zero there. The coefficients in the real part in (14) are $a\dot A/2$ and its conjugate by (2) of transverse.md. The remaining trace generated by this choice has bounded norm proportional to $|\dot A|$, since $E$ is analytic on a larger strip. Finally set $\dot d=\Pi k$ for the zero time mode. This proves (15). The operations respect real data.

## 3. Stability

Eliminate means as in §1. In the first equation of (8) the differences from (14) are the tilt $-\kappa(\Pi b)\cdot T z$, the drift $(\nabla\log M_0)\cdot z$ and the omitted low-frequency $-\kappa T u$. Their $\|R_*W_*\,\cdot\,\|$ norm is bounded by
$C(\sqrt\kappa+\delta_0)\mathcal X$ since $W_*\le N$, $\kappa W_*\le\sqrt\kappa$, and $\nabla\log M_0=O(\delta_0)$. In the second equation the differences are
\[
 Q[(g-I_2)T z]+(\lambda-2)Jz-\kappa(\Pi b) T u.
\]
The same bound holds in both required norms since $\lambda-2,g-I_2=O(\delta_0)$ and $\kappa N\le\sqrt\kappa(1+\sqrt\kappa N)$. On the boundary the $N^{-1}$ weight on this equation is essential. For the scalar boundary equation use $L=y+O(\delta_0)$ on the circle, (13) and the explicit last term $\kappa v T F$ in (8). The difference from (14) costs at most
$C\delta_0(\mathcal X+\|\dot d\|_b+\|(d_1,d_2)\|_b)$. All coefficient estimates follow in the needed derivative norms from (1). The portion independent of the unknowns is moved to the data.

The perturbation composed with the reference right inverse has norm less than $1/2$ for sufficiently small parameters and neighborhood. Invert identity plus this composition by a geometric series in the data norm (12). This proves (15) for (8) with the extra boundary norm of $(d_1,d_2)$ on the right. The boundary and bulk components of $p$ can initially be treated as separate elements of the completed norm. For actual smooth data the solution has ordinary boundary values, as detailed next.

## 4. Recovery of ordinary derivatives and traces

Let $e_j$ be the sum of $|\cdot|_{j,w}$ norms of the right sides of (8), with $\Pi f=\Pi p=0$. Write $B_j=1+|Y|_{j,w}$. For $0<\delta<w$ and $j\ge60$ the solution $\Delta=(\dot U,\dot Z,\dot d,\dot A)$ satisfies
\[
 |\Delta|_{j,w-\delta}+|(v,\eta)|_{j,w-\delta}
       \le C_j\delta^{-q_j}\big(e_{j+40}+B_{j+40}e_{60}\big).    \tag{17}
\]
The constants and powers here are independent of $\sigma,\kappa$. We give the regularity argument since loss of a power of the small aspect ratio per derivative would not suffice in this limit.

Start with (15) and the mean formulas. All $s,t$ derivatives of the solution in bulk $L^2$ and on the boundary in $L^2$ are available on any strictly smaller strip, with costs of powers of $\delta^{-1}$ times $e_{60}$ by exponential Fourier weights. This statement about $s$ in the disk means the generator of rotations. To get full Cartesian derivatives, use the two bulk identities
\[
 \operatorname{div}z=f+\kappa(\Pi b)\cdot Tz+\kappa T u
                         -\nabla\log M_0\cdot z=:f_*,
 \qquad
 \nabla u=p+\kappa(\Pi b)T u-Qg T z-\lambda J z.               \tag{18}
\]
Taking spatial curl of the second identity and applying $T^{-1}$ on zero-mean time functions gives
\[
 \operatorname{curl}(z+\mathcal B z)=
 T^{-1}\operatorname{curl}p+
 \kappa\operatorname{curl}((\Pi b)u)-
 T^{-1}(\lambda f_*+\nabla\lambda\cdot z)=:p_*,
 \qquad
 \mathcal B=T^{-1}Q(g-I_2)T .                                  \tag{19}
\]
Use (18) to replace $\nabla u$ on the right, so there are no spatial derivatives of the unknown fields there. As a time operator at each spatial point $\mathcal B$ is small on $L^2_t$. Integrate by parts, writing it as $Q(g-I_2)$ acting by projected multiplication minus $T^{-1}Q(Tg)$ acting on $z$. Its spatial derivatives are bounded by the corresponding coefficient norms including one time derivative. This also holds after angular shifts.

Here are details justifying the estimates on weak solutions.

* On an annulus $r>1/3$, (18) gives $\partial_r z_r$ and $\partial_r u$ using at most angular derivatives. Equation (19) gives the radial derivative of the tangential component of $(I_2+\mathcal B)z$. Recover $\partial_r z_s$ by the invertible time operator $I+\mathcal B_{ss}$, since the other normal derivative is already known. This is valid distributionally by first recovering the derivative of the product and using its time-operator inverse depending smoothly on $r$. It gives ordinary $H^1$ up to the boundary after an angular shrink. Iterating recovers the higher normal derivatives.
* In the interior use that on compactly supported vectors in the plane the sum of squares of divergence and curl equals the gradient norm squared after integration. The additional curl of $\mathcal B z$ costs at most a small constant times $\|\nabla_y z\|_2$ plus $C\|z\|_2$ after a cutoff, so can be absorbed. For weak data this step follows by convolution of the cut-off equations in the two disk variables. In the commutator between convolution and multiplication by $\mathcal B$, a differentiated convolution kernel is multiplied by the operator difference between the two spatial points. Its norm is bounded by $C|y-y'|$ times the kernel derivative, with bounded integral uniformly in the smoothing radius. The other term uses the derivative of the coefficient. This proves the first derivative bound by a weak limit. Extend the coefficient off the cutoff support with another cutoff preserving its small norm. Higher orders follow by applying this argument to derivatives on nested interior disks, with all additional commutators hitting coefficients. Equation (18) recovers $\nabla u$ directly.
* For precision about the boundary in (15), the weak reference solve passes to limits with its normal trace from the divergence equation and the boundary equation of (14). The tangential component at first is a separate trace variable from the reference tangential equation. After $H^1$ recovery the normal trace is the actual one by integration by parts. The gradient of $u$ also has an ordinary trace by (18) and another small angular shrink. The tangential component of $\nabla u$ there is $\partial_s u$. For smooth original data, compare the tangential equation of (8) for the actual trace with the equation for the separate trace variable obtained in the geometric series. In the difference the normal component is zero, so $J$ contributes nothing tangentially. The equation is $Q(g_{ss} T w)=0$ for the difference $w$ with $\Pi w=0$. Invert $Q g_{ss} Q$ on zero-mean functions to get $w=0$. The reference tangential equation indeed persists for arbitrary completed reference data since for each smooth input it holds with the supplied trace of $p$ and all its trace operations are continuous after a strip shrink. Smooth data are dense in the norm with separate trace by adjusting the boundary in arbitrarily thin layers, first for finite angular sums.

To spell out the count in (17), recover through $j+3$ spatial derivatives in $L^2$ on successively smaller strips, leaving a fixed fraction of $\delta$ for Sobolev embedding and any final time derivatives. At a given step the derivatives $T$ on the unknowns in (18) cost only an inverse width loss at the **preceding** spatial order, as do angular derivatives used in the annulus. This uses the rotation action on derivative tensors, which commutes with the spatial gradient. The coefficient of the unknown highest spatial derivative in the curl estimate is always the same small $\mathcal B$. Each positive number $h$ of spatial derivatives landing on a coefficient of (18),(19) or of the recovery inverse costs at most $C_h B_{h+8}$ and leaves at least $h$ fewer derivatives of the solution, counting the one already taken in the differentiated product on the left of (19). In (19) the first derivative of $p$ is included among the data. Thus on expanding the induction to data, the numbers $h$ add to at most the available derivative order minus the derivatives remaining on data, allowing a fixed four extra data derivatives. Undifferentiated coefficients are uniformly bounded. The same count holds for the final algebraic mean solve and (6) by the product rule. Interpolate coefficient norms from order 8 to $j+40$ and data norms from 60 to $j+40$ on each shift. In detail a term at total derivative budget $J'=j+10$ with $q$ derivatives on data and $\sum h\le J'-q$ costs interpolation exponent at most
\[
 \frac{J'-q}{j+32}+\frac{\max(0,q+4-60)}{j+40-60}\le 1
 \quad(0\le q\le J').
\]
The bound follows at the endpoints of the two linear intervals. Products with $e_{60}$ from (15) use only the first exponent. Ordinary interpolation here follows by a bounded extension for any finite order and difference quotients. Dividing the width loss into finitely many equal parts depending on $j$ costs $C_j\delta^{-q_j}$. Sobolev embedding, or angular Fourier summation followed by disk Sobolev embedding, gives (17). This proof permits large constants depending on the derivative order but it has no division by $\kappa$ or $\sigma$.
