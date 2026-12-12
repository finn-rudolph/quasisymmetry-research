# A single compact torus in the López class

**Theorem (CLAIM, internally checked).** Let $g$ be holomorphic on a circular annulus $0\le r_-<|z|<r_+\le\infty$. On a Euclidean open set suppose there is a single-valued nonzero simple root $z=z(X)$ in that annulus of
$$
 N(z)\cdot X=g(z),\qquad N(z)=(1-z^2,i(1+z^2),2z),\qquad
 \mathbf B=\nabla\arg z .
$$
Take any smooth compact connected embedded invariant torus $S$ in this set. Put $F=|\mathbf B|^2$, $G=\mathbf B F$. If
$$
                        d_S F\wedge d_S G=0                     \tag{1}
$$
everywhere on just this torus, then on the annulus
$$
           g(z)=c_0+c_1 z-\bar c_0 z^2,\qquad c_1\in\mathbb R .   \tag{2}
$$
The field is the ordinary azimuthal vacuum about a translated line. Its compact invariant tori have nonconstant resonant angular profiles and the field itself has continuous rotational symmetry. Thus **no member qualifies for Question 2**, regardless of choice of axis, foliation, helicity or radius. This statement includes polynomial $g$ of every degree, including zero.

The root formulation covers the [López construction](../../refs/vacuum_closed_line_field.tex#L137) and its [polynomial variants](../../refs/vacuum_closed_line_field.tex#L919). The calculation starts from the root itself, with notation close to [X72 §3](../X72/lane/result.md#L126). Whereas [C7](../C7/harmonic_morphism_class.md) and X72 use an open set of line labels, here the only label set is a single closed curve. The large-frequency argument uses the suggestion in [BRIEF_NOTES.md](BRIEF_NOTES.md). Selected identities have [exact symbolic checks](check.py) with [output](check.txt).

## 1. Vacuum, drift and global line labels on the torus

With complex bilinear dot product, $N\cdot N=N'\cdot N=0$. For $D=g'-N'\cdot X\ne0$ we have $\nabla z=N/D$, so $\nabla z\cdot\nabla z=0$. Also $\nabla D=(g''-N''\cdot X)\nabla z-N'$, whence $\Delta z=0$ by taking the divergence of $N/D$. Therefore $\Delta\log z=0$ locally. The field is curl free, solenoidal and nonzero. In $z=\rho e^{it}$, $\nabla\log\rho$ and $\mathbf B=\nabla t$ are orthogonal and have the same positive length since $N$ never vanishes.

Let $e_R,e_\phi$ be horizontal unit vectors at the parameter angle $t$ and let $e_3$ be vertical. Set
$$
 a=\frac{1-\rho^2}{1+\rho^2},\quad b=\frac{2\rho}{1+\rho^2},\qquad
 m=a e_R+b e_3,\qquad n=b e_R-a e_3 .
$$
Then $a^2+b^2=1$ and $N=(1+\rho^2)e^{it}(m+i e_\phi)$. The full real fibre is parametrized by
$$
 X=U m+V e_\phi+\xi n,\qquad
 U+iV=\frac{e^{-it}g(\rho e^{it})}{1+\rho^2},\qquad \xi=n\cdot X.       \tag{3}
$$
The potential-time field $Y=\mathbf B/F$ satisfies $Yt=1$, $Y\rho=0$ and $Y\cdot n=0$. Since $m_t=a e_\phi$, $n_t=b e_\phi$, $(e_\phi)_t=-a m-b n$ at fixed $\rho$, (3) gives $\xi_t=bV$ along the line.

Write the Laurent expansion $g(z)=\sum_{l\in\mathbb Z}c_l z^l$. Then
$$
 U+iV=\sum_{k\in\mathbb Z} K_k e^{ikt},\qquad
 K_k=\frac{c_{k+1}\rho^{k+1}}{1+\rho^2},\qquad U_k+iV_k=K_k e^{ikt}
$$
with $U_k,V_k$ real. Convergence with the required derivatives holds on compact subannuli. The flow of $Y$ on $S$ is complete, and $\xi$ is bounded there. The drift in $\xi$ per turn is $2\pi b\operatorname{Im}K_0$, so $\operatorname{Im}c_1=0$. In particular a nonreal $c_1$ precludes **any** compact invariant torus.

We may now translate the physical origin by $X_*=(\operatorname{Re}c_0,\operatorname{Im}c_0,c_1/2)$. This subtracts $N(z)\cdot X_*=c_0+c_1z-\bar c_0z^2$ from $g$. In the remaining calculation reuse $X,g,c_l$ for the translated quantities. Thus $c_0=c_1=0$ and the new $c_2$ is the old $c_2+\bar c_0$. This removes the sole exceptional pair of low modes.

Define the second real line label
$$
                     \beta=\xi+b\sum_{k\ne0} U_k/k.
$$
Since $(U_k)_t=-k V_k$, $Y\beta=0$. The coordinates $(\rho,\beta,t)$ are regular locally, as $d\rho,dt$ are independent and $n\cdot\nabla\beta=1$. They are injective on the chosen branch since (3) reconstructs the physical point uniquely. Every line on $S$ closes after exactly one turn in $t$. In particular, there is no finite-cover ambiguity in comparing two profiles.

The section $t=0$ on $S$ is a compact smooth one-dimensional manifold without boundary by $Yt=1$. Sweeping by $Y$ gives its product with the time circle, hence the section is connected. The two labels embed it as a circle $\mathcal C$ in $(r_-,r_+)\times\mathbb R$, since they are local coordinates on the ambient section and separate points. The range of $\rho$ on $\mathcal C$ is a nontrivial interval $[\rho_-,\rho_+]$ since a circle cannot embed in a line. For **every** strictly interior $\rho$ there are at least two distinct $\beta$ on $\mathcal C$. Take arcs in the circle between a minimum and a maximum of $\rho$ and apply continuity on each. No convexity or analyticity of the torus enters here.

## 2. The mean and the difference of two waveforms

At fixed labels, substitute $\xi=\beta-b\sum U_k/k$ into (3) and differentiate. This gives
$$
 \begin{aligned}
 X_t&=-m\sum_{k\ne0} A_k V_k+
       e_\phi\left(b\beta+\sum_{k\ne0}D_k U_k\right),\\
 A_k&=k+a,\qquad D_k=k+a-b^2/k .
 \end{aligned}                                                     \tag{4}
$$
Indeed the two components are $U_t-aV$ and $V_t+aU+b\xi$, and the $n$ component vanishes. In potential time $X_t=Y$, so $H=|X_t|^2=1/F$. For $\widehat H_j=(2\pi)^{-1}\int_0^{2\pi}H e^{-ijt}\,dt$, squaring (4) gives
$$
 \widehat H_0=b^2\beta^2+V_*(\rho),\qquad
 \widehat H_j=b\beta L_j(\rho)+W_j(\rho),\qquad
 L_j=D_jK_j+D_{-j}\overline{K_{-j}}\quad(j\ge1).                  \tag{5}
$$
The remainders are independent of $\beta$. In particular, no interchange of a Laurent tail with a limit outside the annulus will be needed.

For $x=\rho^2$ direct multiplication gives
$$
 \begin{aligned}
 j(1+x)^3\rho^{j-1} L_j
   &= c_{j+1}x^j p_j(x)-\overline{c_{1-j}}p_{-j}(x),\\
 p_l(x)&=l(l+1)+(2l^2-4)x+l(l-1)x^2 .
 \end{aligned}                                                     \tag{6}
$$
In fact $k(1+x)^2 D_k=p_k(x)$. For $j\ge2$ the extreme coefficients of the polynomial in (6) exclude identical vanishing unless **both** $c_{j+1}$ and $c_{1-j}$ vanish. For $j=1$,
$L_1=2x(1-x)c_2/(1+x)^3$ after translation. Thus $L_j\equiv0$ for all $j\ge1$ is exactly $g=0$ in translated coordinates. Also, any $L_j$ which is not identically zero has at most **five distinct positive zeros**. A nonzero real or imaginary part of the polynomial has at most six monomials, so Descartes' rule gives the bound. It also follows by factoring the smallest power and applying Rolle's theorem inductively to the derivative. The map $\rho\mapsto x$ is injective for $\rho>0$.

Suppose (1) holds. By [surface.md §3](surface.md#3-closed-lines-with-a-common-time-coordinate) either all profiles of $H$ are constant in $t$ or they are translates of one nonconstant profile. In the first case every $j\ge1$ coefficient vanishes on both lines at each interior $\rho$. Subtracting the two instances of (5) forces $L_j=0$ on that interval, hence identically by (6). Thus (2) holds. This handles resonance, including the case where the constant on each line varies across $S$.

## 3. Translated profiles force finite Laurent support

In the second case let $f$ be the common nonconstant $2\pi$-periodic profile. Its mean $M$ is fixed. By (5), at any given $\rho$ there are at most two values of $\beta$. Therefore at every interior $\rho$ there are exactly two,
$$
                 \beta_\pm(\rho)=\pm\sqrt{M-V_*(\rho)}/b,
                 \qquad \beta_+>0 .
$$
These are continuous and coalesce at both ends. In fact at any extremum of $\rho$ along the embedded circle, $d\rho=0$ and $d\beta\ne0$ on its tangent. Differentiating $b^2\beta^2+V_*(\rho)=M$ there gives $2b^2\beta\,d\beta=0$. Hence $\beta=0$ and both limits in the displayed formula are zero.

Write $H_\pm(\rho,t)=H(\rho,\beta_\pm(\rho),t)$. On the closed radial interval we can choose a continuous real relative shift $\theta$ such that
$$
 H_+(\rho,t)=H_-(\rho,t+\theta(\rho)),\qquad \theta(\rho_-)=0 .
$$
Indeed the shifts preserving $f$ are a finite subgroup of the circle by nonconstancy (or by any one nonzero harmonic). The quotient circle maps continuously and bijectively onto the orbit of $f$ in the uniform norm, hence homeomorphically. Both profiles vary continuously up to the endpoints. Their phase difference in that quotient therefore lifts on an interval starting at zero because the profiles agree at the first endpoint.

For every $j\ge1$ we have
$$
 b(\beta_+-\beta_-) L_j
               =(e^{ij\theta}-1)\widehat H_{-,j}.                 \tag{7}
$$
If $\theta$ is constant, it is zero and all $L_j$ vanish identically. If it varies, its values on some closed subinterval of the interior contain an interval of positive length. For every sufficiently large $j$ this contains at least six distinct multiples of $2\pi/j$. Each yields a distinct interior zero of $L_j$ by (7). The bound in (6) then gives $L_j\equiv0$ for every sufficiently large $j$. Consequently the translated $g$ is a Laurent polynomial. This argument does not assume that harmonics of $f$ are nonzero at all high indices.

## 4. Finite Laurent support including cancellations

Suppose the translated Laurent polynomial is nonzero. Let $j\ge1$ be the largest $|k|$ with $K_k\ne0$. Use $K=K_j$ and $Q=\overline{K_{-j}}$. In the two scalar components of (4) the coefficients at $j$ are $i(A_j K-A_{-j} Q)/2$ and $(D_j K+D_{-j} Q)/2$. The moving orthonormal frame causes no extra terms in the squared norm. Consequently
$$
 4\widehat H_{2j}=(D_j K+D_{-j} Q)^2-(A_j K-A_{-j} Q)^2.           \tag{8}
$$
This is independent of $\beta$. It is **not identically zero** as a rational function of $\rho$ for any choice of the top coefficients.

- For $Q=0$, the multiplier of $K^2/4$ is
  $D_j^2-A_j^2=-(b^2/j)(2(j+a)-b^2/j)$.
  Its leading term is $-8(j+1)\rho^2/j$ at zero. This also covers $j=1$, since the translation removed $c_0$. In that case (8) gives $\widehat H_2=-4c_2^2\rho^6/(1+\rho^2)^6$.
- For $Q\ne0$ we have $j\ge2$. Then $D_{-j}^2-A_{-j}^2$ has leading term $-8(j-1)\rho^2/j$. In $\widehat H_{2j}$ the pure $Q^2$ contribution starts at
  $-2(j-1)\overline{c_{1-j}}^{\,2}\rho^{4-2j}/j$.
  The mixed contribution is $O(\rho^2)$ since $KQ=O(\rho^2)$, and the pure $K^2$ term is $O(\rho^{2j+4})$. This proves noncancellation even at $j=2$, where the leading term has order zero.

The expansion at zero is only a test of the rational function (8). For ordinary polynomials the first case gives the proposed [S5 coefficient](../../rounds/R21/strategy/strategy.tex#L338) and by itself disproves constancy of its modulus on any interval. Indeed the squared modulus is rational on the positive axis and tends to zero without vanishing identically. For general Laurent polynomials we use just nonvanishing somewhere, avoiding any inference about the modulus from a nonzero constant leading term.

Now (8) is the same on the two lines. It is nonzero on a dense subset of the interior radial interval. Thus $e^{2ij\theta}=1$ there, and by continuity everywhere. The continuous real lift $\theta$ starting at zero must be zero everywhere. Equation (7) forces all $L_l$ to vanish identically, contradicting the choice of $j$. This disposes of the translated-profile alternative for any nonzero translated $g$.

## 5. The exceptional field and the angular condition

In the translated coordinates $g=0$ means, with $w=X_1+iX_2$,
$$
                \bar w z^2-2X_3 z-w=0 .
$$
At $w=0$ there is no simple nonzero root. Otherwise both roots are
$$
                z=\frac{X_3\pm\sqrt{X_3^2+|w|^2}}{\bar w}.
$$
Each is a nonzero real factor times $w$, so $\mathbf B=\nabla\arg w=e_\phi/|w|$ in physical cylindrical coordinates. This also shows that a constant or linear $g$ with nonzero constant term does **not** automatically represent a translation. The quadratic coefficient must be $-\bar c_0$ in the original coordinates. In degrees at most one, (2) permits only a real multiple of $z$, including zero.

Every complete line is a circle, so any compact invariant torus is a surface of revolution about this line. Its meridian at $\arg w=0$ is an embedded circle in $(|w|,X_3)$, and $|w|$ varies because a circle cannot embed in a line. Thus $F=1/|w|^2$ is nonconstant across the torus and $G=0$. In Boozer angles the field direction is rational and constant up to speed, so the primitive integer covector annihilating it gives a one-angle profile. Equivalently, take the azimuth as toroidal angle and the meridian label as poloidal angle, normalized by the transverse flux form $c$ of [surface.md §1](surface.md#1-the-angular-condition-implies-a-rank-condition) for any regular invariant foliation. The latter form annihilates the circles and is closed, hence is a nowhere-zero density in the meridian label alone. In this marking the transform is zero and $(M,N)=(1,0)$. No transverse finite two-term condition can hold since $F$ varies and $G=0$. The field itself is rotationally invariant, and every domain filled by complete circular orbits is as well. In the original coordinates the line is horizontal position $c_0$ parallel to $e_3$.

This classification used only a branch on a neighborhood of $S$. If a vacuum defined on a larger connected domain agrees there, the azimuthal identity extends by harmonic analyticity away from the line. Removing a straight line from an open connected three-dimensional domain leaves it path connected, by perturbing an interior polygonal path. Smoothness then prevents the domain from containing any point of the singular line.

## 6. Extension to a finite covering of the root angle

The proof also controls the variant $N(z^d)\cdot X=g(z)$, $\mathbf B=\nabla\arg z$ for any positive integer $d$, with the same annular and nonzero simple global branch hypotheses on $z$. This variant permits different values of $g$ on different sheets over $z^d$. For $d>1$ there is **no** such torus satisfying (1).

Here are the changes. Rotate the frame through $dt$ (the product $d\,t$), use $R=\rho^d$ in place of $\rho$ in $a,b$ and set $K_k=c_{d+k}\rho^{d+k}/(1+R^2)$. The vacuum proof uses the null vector $N(z^d)$ and its derivative unchanged in form. Now $\xi_t=dbV$, so $c_d$ is real by boundedness. Translate to remove $c_0,c_d$ and shift $c_{2d}$ by $\bar c_0$. Put $\beta=\xi+db\sum_{k\ne0} U_k/k$. The frame derivatives in (4) acquire a factor of $d$ and yield
$$
       A_k=k+da,\qquad D_k=A_k-d^2 b^2/k,\qquad b\beta\ \longmapsto\ db\beta .
$$
In products such as $db$ the letter $d$ is the integer. Equations (5) and (7) use $db$ in place of the prefactor $b$, and the mean uses $(db)^2$. With $x=R^2$ the sparse identity becomes
$$
 j(1+x)^3\rho^{j-d}L_j
 =c_{d+j}\rho^{2j}p_j(x)-\overline{c_{d-j}}p_{-j}(x),\qquad
 p_l(x)=l(l+d)+(2l^2-4d^2)x+l(l-d)x^2.
$$
As a polynomial in $\rho$ this has at most six terms. For $j\ne d$ the extreme coefficients again detect both inputs, and at $j=d$ the result after translation is $L_d=2d x(1-x)c_{2d}/(1+x)^3$. Thus §§2–3 apply.

For (8) the following are the leading terms of the three contributions to $\widehat H_{2j}$ at zero for $j\ne d$, omitting any with zero input. Put $u=c_{d+j}$ and $v=\overline{c_{d-j}}$.
$$
 -\frac{2d^2(j+d)}{j}u^2\rho^{4d+2j},\qquad
 \frac{2d^2(d-j)}{j}v^2\rho^{4d-2j},\qquad
 (d^2-j^2)uv\,\rho^{2d}.
$$
These follow by expanding $D_{\pm j}^2-A_{\pm j}^2$ and the mixed factor $(D_jD_{-j}+A_j A_{-j})/2$. The powers are distinct for $j\ne d$, so the lowest present term survives. At $j=d$, $v=0$ and $\widehat H_{2d}=-4d^2u^2R^6/(1+R^2)^6$. Hence the same phase argument forces translated $g=0$. This would give $\mathbf B=d^{-1}\nabla\arg w$. On each complete physical circle, $\arg z$ would then increment by $2\pi/d$, impossible for the single-valued nonzero $z$ if $d>1$. The case $d=1$ is precisely the theorem.
