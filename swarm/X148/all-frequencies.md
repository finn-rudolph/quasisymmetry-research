# One thickness for the entire linear obstruction

**Strengthening of [one-sheet.md](one-sheet.md), CLAIM.** Fix an interior fraction of the EPT disk as in that file. For each sufficiently small fixed $\sigma$ (independent of frequency) there is a **countable** set $E_{\sigma,s}$ so that for $K>1$ irrational outside the set every smooth full-trace kernel direction on the one-sheet EPT solid is axisymmetric up to a rigid motion. Here $s$ is the chosen positive radius. This is a statement about the linearization, at fixed source field and volume, with no QS derivative normal to the surface. No quantitative inverse is asserted at the real slopes.

We use the notation and system (1)–(2) of one-sheet.md. The only point still needed after its analytic Fredholm argument is one auxiliary invertible value of $K$ per $m\ge2$ with a thickness bound independent of $m$. We give three ranges. Take $m$ positive, set $a=m^2s$ and $\nu=ms$. In the first two ranges use the fixed Sobolev spaces of that proof, with $l\ge3$ fixed. Constants may depend on the compact interval of allowed fractions $s/\sigma$.

## 1. Small $a$

Take $K=\delta=\sqrt{s}/2$, $\mu=m\delta$, so $\delta\le\mu$ and $s=4\delta^2$, $\nu=4\mu\delta$. The argument of §4 of one-sheet.md gives the two remaining rows
\[
                (\delta^2-\mu^2) A\cdot x+O(\mu^3)|A|             \tag{1}
\]
**uniformly** for $m\ge2$ and small $\mu$. We give the estimates with both scales.

The norm in its (1) for the bracket inverse is at most $C/\mu$ since $\mu<1/2$ and $s/\mu^2\le4$. The bulk inverse with normal data is a perturbation of size $O(\delta)$, since $\nu/\mu=4\delta$. For bounded normal data and mean $\alpha=\delta B$, first $Y-Y_0=O(\delta)$ and $\alpha=O(\delta)$, so $\xi=O(1)$ as $Y_0$ has no zero weight. This gives $Y-Y_0=O(s+\nu)$ and $\alpha-\delta B=O(s+\nu)$. Thus $\xi^y=Q_0^\perp Y_0+O(\mu)$ by $(s+\nu)/\mu=O(\delta)$ and the smooth changes off the zero weight. In the boundary map also $\delta(s+\nu)/s=O(\mu)$. The complementary inverse of (5) there persists uniformly.

In its trial (6), $p_0=O(m)$, and
\[
 \xi^y=A+s C_0 x+O(s^2),\qquad
 w^Z=\delta A_1+2i\mu\delta A_2+
             \text{linear in }x\text{ of size }O(\nu)+O(s\nu).
\]
For the first assertion use that in $Q_\mu^2(y\cdot Y)$ only the quadratic term $O(s^2)$ can have weight zero. The second assertion follows by expanding $R^{-2}\alpha-K\nabla_y u\cdot Y$ through its linear part. The linear part has no zero weight. Hence
\[
                  im\xi^Z=-A_1-2i\mu A_2+O(\mu^2).
\]
Indeed $m\nu=4\mu^2$, $ms\nu/\mu=O(\mu^2)$, and the radial correction in the bracket inverse contributes at most $C m\delta(s+s^2/\mu^2)=O(\mu^2)$. Thus the divergence and curl residuals in one-sheet.md §4 are $O(s\mu^2)$ with the same cancellations as there, using $\delta (p_0)_1=O(\mu)$ and the $O(s)$ bound on $L-W$. The gradient residual is $O(s\nu)=O(s\mu^2)$. The term $s\beta'(y\cdot\xi^y)$ is $O(s^2)$ as required. In the trace expansion the omitted terms cost $O(s\mu+s^2)$, including $K s p_0=O(s\mu)$ and $\omega-1=O(s^2)$. Correcting the bulk residual costs $O(s\mu^2)$, hence $O(\mu^3)$ at the boundary since the trace operator has norm $O(1/\delta+1/\mu)$. The complementary rows cost at most another bounded factor. This proves (1). Since $\mu^2-\delta^2\ge3\mu^2/4$, this treats $0<a\le a_0$ for some fixed $a_0>0$.

## 2. A compact range of $a$

Fix $a_0\le a\le a_1<\infty$ and take $\mu=1/2$, $K=\mu/m$. Now $\nu,K=O(\sqrt{s})$, $K^2/s=\mu^2/a$ and $Q_\mu$ is uniformly bounded. The bulk equations with mean-free normal data $f$ and $\langle\alpha\rangle=K B$ are a small perturbation of the triangular inverse as above. In operator norm
\[
 \begin{split}
 Y&=Y_0+O(\sqrt s),\qquad \xi^y=Q_\mu Y_0+O(\sqrt s),\\
 \alpha&=K B+i\nu\mathcal P(Y_0+2J Q_\mu Y_0)+O(s) .
 \end{split}                                                     \tag{2}
\]
Indeed the perturbation estimate first gives $\alpha=O(\sqrt s)$ and $Y-Y_0=O(\sqrt s)$, and the projected gradient equation then gives the second line. This extra order is needed because of $K/s$ in the trace.

For $n\ne0$ let $Y_{0n}$ be the gradient of $r^{|n|}e^{in\Theta}f_n/|n|$ on the unit disk. Then $J Y_{0n}=-i\operatorname{sign}(n)Y_{0n}$. Substitution of (2) into the trace gives the following limit with error $O(\sqrt s)$ uniformly on the compact $a$ range. Each input $f_n$ has an unshifted output
\[
 i\left[\operatorname{sign}(n)-\frac1{n-\mu}
      -\frac{\mu}{|n|}\left(1-\frac{2\operatorname{sign}(n)}{n-\mu}\right)\right] f_n
 =
 \frac{i\big[(n-\mu-\operatorname{sign}(n))^2+|n|-1\big]}
                 {|n|(n-\mu)} f_n .                             \tag{3}
\]
Its only other output is at $n-\operatorname{sign}(n)$ with multiplier $-\mu^2/[a i(n-\mu)]$. The mean input contributes just $-\mu^2 B/a$ to the constant. In particular the diagonal is bounded away from zero at this $\mu$. After division by the diagonal, the strictly lowering shift has $k$-th power norm at most $C^k/k!$, since the successive factors cost at most $C/|n|$ and the output Sobolev weight does not increase. It stops at the constant. This proves a uniformly bounded inverse in this range, and hence invertibility for sufficiently small $s$.

## 3. Large $a$

For this part evaluate the analytic family at
\[
            \mu=iL,\quad K=iL/m,\quad L=C_0(1+\sqrt{\nu}).
\]
Take the fixed constant $C_0$ large and $a_1$ then sufficiently large. For $a\ge a_1$ and small $s$ we have $|K|^2/s=L^2/a\le1$, since $(1+\nu)/a=1/a+1/m$. In particular $|K|$ is small. We prove injectivity by energy and a boundary estimate. These use complex conjugates in the norms but the equations themselves are the holomorphic continuation in $K$.

Define $P=\alpha/(im s)$. The gradient identity in (2) of one-sheet.md and its definition of $L$ there (we write $L_y$ for that covector here) give
\[
       \nabla_x P=L_y+\beta J\xi^y,\qquad i\nu P=\alpha.
\]
In intrinsic terms $d(sP)=w^\flat+\iota_\xi d b^\flat$ since $d b^\flat=\beta\,dy_1\wedge dy_2$. Evaluating on $b$, the zero-trace condition becomes
\[
        (\partial_\Theta+L) P=
             -\frac{\nabla_y(F+2p)}{2s\omega}\cdot\xi^y
                       \quad\text{on the circle},               \tag{4}
\]
where $p'=-\beta\omega$ in EPT's radial label. This uses $b(sP)=G_0(b,w)+\beta\omega y\cdot\xi^y$. The coefficient in (4) is bounded with all fixed angular derivatives uniformly in this range by $|K|^2/s\le1$.

The real part of $\int w^\flat\cdot\overline w$ dominates $c\|w\|_2^2$ on the unit disk because $M$ is close to $I$, $R$ to one and the longitudinal shear $K\nabla_y u$ is small. The bracket inverse gives $\|\xi^y\|_2\le C L^{-1}\|w\|_2$ by rotation invariance. Integrate the gradient equation against $\overline Y$ and the scalar equation against $\overline{w^Z}$, using $\operatorname{div}_x Y=-i\nu w^Z$. This gives, absorbing the current term for large $C_0$,
\[
             c'\|w\|_2^2\le\left|\int_{\partial}P\overline{Y_r}\right|
                       \le\|P\|_+\|Y_r\|_- .                     \tag{5}
\]
Here the boundary norms have squared weights $(1+|n|+\nu)^{\pm1}$ in the polar frame. All fixed smooth boundary multipliers with uniform angular bounds act boundedly in either norm, by the Fourier weight ratio. The normal trace satisfies
\[
                    \|Y_r\|_-\le C\|w\|_2 .                      \tag{6}
\]
Indeed extend a scalar boundary test mode by $r^{|n|}e^{-\nu(1-r)}e^{in\Theta}$. Its gradient and $\nu$ times its disk norm are bounded by $C\sqrt{1+|n|+\nu}$; for the radial power part of the gradient one may drop the exponential and integrate directly. Orthogonality, the divergence equation and integration by parts prove (6).

In the unit tangential equation $\partial_\Theta P=(M Y)_s+K(\nabla_y u)_s i\nu P+\beta(\xi^y)_r$ the coefficient of $Y_s$ is bounded away from zero. In the polar frame the bracket inverse for $\xi^y$ divides components by $L+in$ up to radial coefficients and the correction with two such divisions times $s^2$. Thus
\[
 \|Y\|_-\le C(\|P\|_++\|w\|_2)+C L^{-1}\|Y\|_- .
\]
In this line $\nu\|P\|_-\le\|P\|_+$ and (6) were used. Finally (4) and (1) of one-sheet.md give
\[
 \|P\|_+\le C\sup_n\frac{1+|n|+\nu}{(L+|n|)^2}\,\|Y\|_-
                     \le C(1/L+\nu/L^2)\|Y\|_- .                \tag{7}
\]
To see the two factors of $(L+|n|)^{-1}$ with multiplication between them, commute one frequency weight across the coefficient by convolution. The ratio under shift $h$ of $L+|n|$ and of $1+\nu+|n|$ is bounded by $1+|h|$ in either direction. Four bounded angular derivatives of the coefficient suffice for summation. The constants can be chosen independent of $C_0$ once $|K|^2/s\le1$ and $L\ge1$. Now $1/L+\nu/L^2\le C_0^{-1}+C_0^{-2}$. Taking $C_0$ large gives $\|P\|_+\le o_{C_0}(1)\|w\|_2$; (5),(6) force $w=0$. This proves injectivity and, by the index, invertibility.

## 4. Consequence and quantifiers

Choose first the threshold of §1, then the constants in §3 and the resulting compact range in §2. The common geometric estimates involve only finitely many fixed derivatives of the planar EPT seed. Thus one small thickness suffices for all $|m|\ge2$, and we can include $|m|=1$ by reducing it once more as in one-sheet.md. The Fredholm operator there is analytic off the excluded real resonances for each $m$. Taking the union of the discrete exceptional slope sets and the resonances over the countably many $m$ proves the claim. The annular uniqueness in §5 there handles extensions. No simultaneous bounded inverse at the real slope is required to conclude that each Fourier coefficient vanishes. The axisymmetric sector is allowed. Changing only source profiles adds no forcing in the nonzero longitudinal sectors at this reference.

This argument allows one fixed irrational slope outside a countable set for **any prescribed countable list** of sufficiently thin references and interior fractions in a fixed compact subinterval. It does not exchange this quantifier with every positive radius. In particular a radius or slope selected by an additional bifurcation condition might still be exceptional.


## 5. Consequence for analytic branches at fixed irrational source slope

At a good irrational $K$ the same argument excludes even a branch analytic in deformation amplitude with a first nontrivial physical mode at higher order. In fact consider a smooth deformation through the reference solving EPT's volume and projected current equations at fixed $b$. Suppose it has a QS leaf tending to $s$ along a sequence of nonzero amplitudes tending to zero. Remove translations transverse to the reference axis and tilts by four real normalizations on the axis: set the two first Fourier coefficients (sine and cosine) of the radial and vertical axis deviations from the reference circle to zero, evaluating in the unperturbed frame at the original source parameter. Horizontal translations span the first pair and horizontal infinitesimal rotations span the second, since the axis circle has positive radius (a possible constant vertical offset just adds a radial contribution). The finite-dimensional implicit function theorem fixes these motions smoothly, analytically for analytic data, near identity.

After this normalization every Taylor coefficient of the immersion is rotation equivariant. Inductively suppose this holds through order $k-1$. In the nonzero sectors the order-$k$ volume and current equations are exactly their first variations at the reference on the order-$k$ displacement; terms containing only lower coefficients are axisymmetric by equivariance. The same is true of the nonzero longitudinal part of the squared strength. The persistent meridional coefficient forces QA and the fixed irrational slope allows the volume-angle test. Divide the nonzero longitudinal part by the $k$-th power of amplitude along the selected leaves. Its limit is its order-$k$ coefficient at radius $s$ since the preceding terms vanish at **all** radii. No differentiability of the leaf choice is needed. The linear result and the four normalizations kill the remaining nonzero sectors, proving the induction. Thus a convergent amplitude Taylor series of immersions (for example analytic into $C^1$ with smooth jets) gives only axisymmetric equilibria up to these rigid motions. For merely smooth branches the non-axisymmetric part can at most be flat in amplitude. This does not exclude such flat deformations.

