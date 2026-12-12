# An analytic vacuum with one resonant quasi-axisymmetric torus

X141, 12 Dec 2026. Evidence level **CLAIM**, a proof submitted for independent review. The entry point is the theorem here. The [auxiliary estimates](elliptic.md) are part of the proof.

**Theorem.** Fix $0<a<1$. Let $\Omega_0$ be the round solid torus obtained by revolving the disk $(R-1)^2+z^2\le a^2$ about the $z$ axis. There exist arbitrarily close real analytic embedded solid tori $\Omega_\epsilon$, for every sufficiently small nonzero real $\epsilon$, invariant under $\phi\mapsto-\phi$, $\phi\mapsto\phi+\pi$ and $z\mapsto-z$, with these properties.

* Their tangent vacuum fields $B=\nabla\chi$ of period $2\pi$ satisfy $G=B\cdot\nabla F=0$ on the boundary, where $F=|B|^2$ is nonconstant there.
* No nonzero Euclidean Killing field preserves $B$, even locally. The first variation on a common inner solid is the gradient of a nonzero mode $h_2(R,z)\sin 2\phi$.
* $B$ extends to a slightly larger solid filled by nested flux tori about a closed axis. All lines close. The selected boundary is an interior regular leaf, with exact angular quasi-axisymmetry of helicity $(1,0)$ and zero transform.

This answers the resonant version of Question 2 in [OPEN_QUESTIONS.md](../../OPEN_QUESTIONS.md). The finite two-term equation fails on that leaf. The assertion of analyticity here concerns space. Only a first variation at zero in the parameter is needed. Section 9 gives an additional isolation conclusion for thin tori.

The starting point is the one-surface oblique problem of [Plunk and Helander, §3.2 and Appendix F](https://arxiv.org/pdf/1801.02990), and the Neumann formulation in [S5, § on the reflection class](../../rounds/R21/strategy/strategy.tex). We use an exact recurrence for fixed toroidal frequencies, then solve the coupled linearized problem on each analytic strip. The key choices are a meridional Möbius coordinate and a time parametrization determined at **one complex meridional point**. They permit a bounded right inverse whose choice may vary with the strip width. All error estimates used to perturb the inverse hold at the current width. Width is spent in the nonlinear updates.

## 1. Reference coordinates and norms

Put $d=\sqrt{1-a^2}$, $b=a/(1+d)$ and $q_0=\operatorname{arctanh}a$. Use the hyperbolic disk coordinates

$$
 R=\frac{d}{\cosh q-\sinh q\cos s},\qquad
 z=R\sinh q\sin s,\qquad \phi=t,\qquad
 \tanh(q/2)=b r,\quad 0\le r\le 1.
$$

Write $Y_0=(R\cos t,R\sin t,z)$ and $X_0=Y_0|_{r=1}$. In the half-plane $(R,z)$ the map to $(R+iz)/d$ is $(1+b r e^{is})/(1-b r e^{is})$. Thus it is regular in disk Cartesian coordinates, including the center. The meridional metric is $R^2(dq^2+\sinh^2 q\,ds^2)$ and the outward radial speed at $r=1$ is $H_0=aR/d$. On this boundary $q=q_0$, and writing $R=1+a\cos\alpha$, $z=a\sin\alpha$ gives

$$
 e^{i\alpha}=\frac{e^{is}-b}{1-b e^{is}},\qquad R=\frac{d^2}{1-a\cos s},\qquad
 \alpha'=R/d. \tag{1}
$$

Use the strip norms $|\cdot|_{j,w}$ (supremum through $j$ derivatives), $\|\cdot\|_w$ (Fourier $\ell^2$ with weight $e^{w(|m|+|n|)}$) and $K=20$ of [elliptic.md](elliptic.md). Fix a small $W>0$ depending on $a$, so the elliptic estimates apply for $w\le 3W$ and $b e^{3W}<1$. We may reduce $W$ finitely many times at setup. All inverse estimates below are uniform for $W\le w\le 2W$. Constants depend on $a,W$. Fourier indices $m,n$ refer respectively to $s,t$. A real function even in $s$, odd in $t$, and $\pi$ periodic in $t$ is expanded as $\sum h_{mn}\cos(ms)\sin(nt)$ with $m\ge0$ and $n=2,4,\ldots$. Its norm is equivalent to the weighted square sum of these coefficients, including $m=0$ without a half factor. Subscripts on geometric quantities will denote derivatives unless otherwise specified.

For general nearby boundary embeddings $X$ keep the three symmetries in the parameters. The changes $s\mapsto-s$, $t\mapsto-t$, $t\mapsto t+\pi$ act on $X$ by reflection in $z=0$, reflection in the Cartesian plane $y=0$, and rotation through $\pi$ about $z$, respectively. In the equivariant extension from elliptic.md the single-valued correction to the potential $t$ is even in $s$, odd and $\pi$ periodic in $t$ by uniqueness. The same parity holds for $G$ on the boundary. In particular it has no $n=0$ term.

## 2. Moving-boundary derivative and choice of time

For the inverse assume that the chart is orthogonal and aligned with the field,

$$
 X_s\cdot X_t=0,\qquad \chi(X(s,t))=p(t),\qquad
 B=\beta X_t,\qquad \beta=p'/|X_t|^2>0. \tag{2}
$$

The last identities follow from the first two and tangency. Here $p-t$ is odd and $\pi$ periodic. We will maintain (2) through a change of parameters in §6. Write $L=|X_s|$, $J=L|X_t|$, $\nu$ for the exterior unit normal. Norms and unit vectors of geometric quantities continue bilinearly from the real chart. For a normal motion $\rho\nu$, let $h$ denote both the Eulerian potential variation and, in boundary operators, its trace. The period is fixed. Differentiating tangency gives

$$
 \Delta h=0,\qquad \partial_\nu h=\operatorname{div}_S(\rho B).
$$

Indeed the normal variation is $-\nabla_S\rho$ and $\partial_{\nu\nu}\chi=-\operatorname{div}_S B$ on the tangent surface. These differentiations follow from the chart estimates in elliptic.md by subtracting the material transport from the pulled-back derivative. Conversely choose $h$ on the boundary with the parity of $G$, extend it harmonically, and put

$$
 \rho=\frac{1}{J\beta}\,\partial_t^{-1}(J\Lambda_X h). \tag{3}
$$

The input to the zero-mean primitive is odd in $t$. Thus $\rho$ is even in both variables and $\pi$ periodic in $t$. By (2) this gives exactly the required Neumann data. Uniqueness and odd parity identify the Eulerian variation.

Write $\mathcal G(X)=G\circ X$. Differentiating the ambient expression and adding the normal evaluation term gives

$$
 D\mathcal G(X)[\rho\nu]=\nabla h\cdot\nabla F+2B\cdot\nabla(B\cdot\nabla h)+\rho\,\partial_\nu G.
$$

Since $\nabla F=2\nabla_B B$ in vacuum, scaling gives the boundary equation

$$
 \begin{aligned}
 \mathcal P_X h &= \frac{a}{2\beta^2}D\mathcal G(X)[\rho\nu] \\
 &=a h_{tt}+A|D_s|h+C h_s
 + a (X_{tt}\cdot\nu)(\Lambda_X-L^{-1}|D_s|)h
 + U h_t+V\rho,\\
 A &= \frac{a}{L}X_{tt}\cdot\nu,\qquad C=\frac{a}{L^2} X_{tt}\cdot X_s,\\
 U &=a\left(2\beta_t/\beta+X_{tt}\cdot X_t/|X_t|^2\right),\qquad
 V=\frac{a}{2\beta^2}\partial_\nu G . \tag{4}
 \end{aligned}
$$

Here $|D_s|$ has multiplier $|m|$. To check the first-order terms, $\nabla_B B=\beta\beta_t X_t+\beta^2 X_{tt}$ and $B\cdot\nabla(B\cdot\nabla h)=\beta\beta_t h_t+\beta^2 h_{tt}$. At $X_0$, $\beta=R^{-2}$, $U=V=0$ and

$$
 D:=A+iC,\qquad D_0=-d e^{-i\alpha}=-d\frac{e^{-is}-b}{1-b e^{-is}}. \tag{5}
$$

We use $D$ without a functional argument for this complex coefficient. At width $w$, put $s_w=\pi-iw$, $r_w=e^{-w}$. Since $A$ is even and $C$ odd in $s$, both real on the real torus, $D(s_w,t)$ is real for real $t$, also even and $\pi$ periodic in $t$. At the reference it is $d(r_w+b)/(1+b r_w)>0$. Impose the time normalization

$$
 D(s_w,t)=k D_0(s_w)\quad\text{independent of }t,\qquad k>0. \tag{6}
$$

Indeed under $X(s,t)\mapsto X(s,q(t))$ the new coefficient is $q'^2 D(s,q(t))$. The $q''$ term drops out by (2). Integrating the positive square root of $D(s_w,t)$ and normalizing the period therefore gives the inverse change of variable. This time choice is compatible with the symmetries. Equality (6) extends to complex $t$ in the strip.

For the ensuing linear proof suppose
$|X-X_0|_{K,w}+|p-t|_{K,w}\le\eta$
with (2), (6), and $\eta$ sufficiently small. In particular $|k-1|\le C\eta$, $|U|_{0,w}+|V|_{0,w}\le C\eta$ by elliptic.md and (4). We will solve $\mathcal P_X h=f$ for arbitrary $f$ of the parity of $G$ with finite $\|f\|_w$, obtaining

$$
 \|h\|_w+\|\rho\|_w\le C\|f\|_w. \tag{7}
$$

All equations for analytic data with a finite edge norm can be read on every smaller open strip. We need no assertion of boundedness of each second derivative separately at the edges.

## 3. Fixed toroidal modes at the reference

For every fixed $n=2,4,\ldots$ we show that $\mathcal P_{X_0}$ on that mode has a right inverse into one meridional derivative in strip norm and a one-dimensional kernel (even $z$ parity). Constants may depend on $n$ here. This supplies the low-frequency inverse and the seed.

In the solid let the potential variation be $h(R,z)\sin(nt)$, so
$h_{RR}+h_R/R+h_{zz}-n^2h/R^2=0$.
The reference operator on this mode is $-a(R h_R+n^2 h)$ on the circle. This follows directly from $F_0=R^{-2}$ and $B_0\cdot\nabla=R^{-2}\partial_t$. Put $u=\sqrt R\,h$, $\ell=n^2-1/4$, $P=n^2-1/2$. Then

$$
 R^2(u_{RR}+u_{zz})=\ell u .
$$

The left side is the hyperbolic Laplacian. Separating $\cos(ms)$, the boundary value of $u_q$ equals $\kappa_m$ times that of $u$. In the unit disk variable $r$, the regular radial function $y_m$ normalized by $y_m(1)=1$ solves

$$
 (r y_m')'=\left(m^2/r+r V_0(r)\right)y_m,\qquad
 V_0(r)=\ell\left(\frac{2b}{1-b^2r^2}\right)^2,\qquad
 \kappa_m=\frac d a y_m'(1).
$$

In particular $\kappa_m$ is strictly increasing and
$\kappa_m=dm/a+O_n((m+1)^{-1})$.
For details, $y_m'(1)$ is the minimum of
$\int_0^1 (r y'^2+(m^2/r+r V_0)y^2)\,dr$
with value one prescribed at the outer end and finite energy. This follows by Dirichlet minimization for the disk equation, separation, and integration by parts on its regular solution. The higher-mode minimizer is admissible at a lower mode and decreases its energy strictly upon that change. Removing $V_0$ gives the lower bound $m$, and using $r^m$ gives the upper bound $m+\|V_0\|_\infty/(2m+2)$.

The normalized trace equation, multiplying $R h_R+n^2 h$ by $\sqrt R(1-a\cos s)$, is

$$
 (\cos s-a)u_q-\frac{d^2}{a}\sin s\,u_s+P(1-a\cos s)u=g. \tag{8}
$$

Indeed $R\partial_R=\cos\alpha\,\partial_q-\sin\alpha\,(\sinh q_0)^{-1}\partial_s$ on the circle. The chart factors used here and their inverses are bounded analytic multipliers for $w\le 3W$ after choosing $W$ small enough.

For input $u_m\cos(ms)$ the diagonal and the two off-diagonal coefficients, the latter to $m-1$ and $m+1$ respectively, are

$$
 H_m=P-a\kappa_m,\qquad
 B_m=\tfrac12(\kappa_m+d^2m/a-aP),\qquad
 C_m=\tfrac12(\kappa_m-d^2m/a-aP).
$$

At $m=0$ combine the off-diagonal entries into $B_0+C_0$ to row 1. For $m\ge1$, $B_m$ is strictly increasing to infinity. If none vanish, choose $u_0$ freely and solve row $m$ for $u_{m+1}$ for all $m\ge0$. If $B_j=0$ for $j\ge1$, rows $0,\ldots,j-1$ involve only columns $0,\ldots,j-1$. In those columns both off-diagonal entries are negative before any removal of rows, because $B_m<0$ and $C_m\le B_m$. The sum of each full column is $(1-a)(\kappa_m+P)>0$ by evaluating (8) at $s=0$. Thus this square block has a positive diagonal and is strictly column diagonally dominant. Invert the block, choose $u_j$ freely and continue the forward solve from row $j$.

To check the strip bound, the tail recurrence for $(u_{m+1},u_m)$ in terms of $(u_m,u_{m-1})$ has limiting characteristic polynomial proportional to
$(1+d)z^2-2az+1-d$, with double root $b$. For the state weighted at index $m$ by $(m+1)e^{wm}$ (the same weight on both entries), the limiting matrix acquires a factor $e^w$. Use a fixed equivalent matrix norm with the unweighted limiting matrix of norm strictly less than $e^{-3W}$. Such a norm follows by scaling the off-diagonal of its Jordan form. For all large $m$ the weighted transition is a uniform strict contraction for $w\le3W$. Its weighted forcing is bounded by $C_n e^{wm}|g_m|$ since $B_{m+1}$ grows linearly. Geometric convolution in $\ell^2$ proves the estimate with one meridional derivative for the tail. The finite part is bounded by the preceding recursion upon setting the free scalar to zero. Taking it nonzero for $g=0$ gives the kernel. This also proves that no other even solutions occur.

We thus have an analytic nonzero mode-two kernel trace, with a harmonic filling. Its Neumann data cannot vanish identically by energy uniqueness, so (3) gives a genuine shape variation.

## 4. High frequencies and a bidiagonal model

We next give uniform bounds even when $n$ is unbounded. Fix $w$ and abbreviate $r=r_w$, so $1>r>b$. For each $n$ pass to signed weighted coefficients

$$
 v_m=(-1)^m e^{w(m+n)}h_{mn},\qquad m\ge0.
$$

On sequences on the half-line write $M v_m=m v_m$ (diagonal action) and $(Sv)_m=v_{m+1}$. Put $\lambda=a n^2$, $D_*=k d$. The model for the high input modes is

$$
 Q v= D_*\frac{rS+b}{1+brS} M v -\lambda v . \tag{9}
$$

The inverse in the fraction is the norm-convergent geometric series. To see the origin of (9), replace $D$ in the first-order terms of (4) by $kD_0$ and expand $D_0=\sum_{j\ge0} d_j e^{-ijs}$ with real coefficients. Acting on $\cos(ms)$ those first-order terms give $k m\sum_{j\ge0}d_j\cos((m-j)s)$. Keeping $j\le m$ gives exactly the first term of (9). The omitted terms fold back to positive frequencies. They have norm at most $C\|v\|_2$, because $|d_j|\le C b^j$ and in weighted coefficients the absolute entry from $m$ to $l>0$ is bounded by $C m (b e^{-w})^m (b e^w)^l$. This has finite square sum uniformly. The time term is exactly $-\lambda v$.

The frequency at which the two parts can cancel and the norm we will control are

$$
 \mu=\frac{(1+br)\lambda}{D_*(r+b)},\qquad
 Z_n(v)=(1+n)\|v\|_2+\|(M-\mu)v\|_2+\|(I-S)Mv\|_2 . \tag{10}
$$

In particular $c n^2\le\mu\le C n^2$ uniformly when $k$ is close to 1. We show for all sufficiently large $n$ that (9) has a linear right inverse with $Z_n(v)\le C\|Qv\|_2$ on its image.

Multiply (9) on the left by $1+brS$. The result is

$$
 (T v)_m=p_{m+1}v_{m+1}-q_m v_m,\qquad
 p_m=r(D_* m-b\lambda),\qquad q_m=\lambda-bD_* m .
$$

Thus $p_m-q_m=D_*(r+b)(m-\mu)$, whereas
$p_m+q_m=D_*(r-b)m+(1-rb)\lambda\ge c(m+\lambda)$.
The constants below are uniform on the compact ranges of $r,k$.

For a finitely supported sequence $u$ use the formal adjoint
$(T^*u)_m=p_m u_{m-1}-q_m u_m$, $u_{-1}=0$. Expanding the square and bounding the cross terms by $2|xy|\le |x|^2+|y|^2$ gives

$$
 \|T^*u\|_2^2\ \ge\sum_{m\ge0}
 \left(p_{m+1}^2+q_m^2-|p_m q_m|-|p_{m+1}q_{m+1}|\right)|u_m|^2 . \tag{11}
$$

At $m=0$ the subtracted $|p_0 q_0|$ is harmless. At the real index $\mu$ the two affine functions agree at $r(1-b^2)\lambda/(r+b)>0$. So for $|m-\mu|\le c_1\lambda$ with sufficiently small fixed $c_1$, all four $p,q$ values are positive and at least $c_2\lambda$ for large $\lambda$. There the bracket is exactly

$$
 (p_{m+1}-q_m)^2+rD_* q_m+bD_* p_{m+1}.
$$

This dominates $c((m-\mu)^2+\lambda)$ for large $\lambda$. Elsewhere the bracket is
$(|p_m|-|q_m|)^2+O(m+\lambda+1)$. The absolute difference in that square is the smaller of $|p_m-q_m|,|p_m+q_m|$, hence at least $c(m+\lambda)$ in this region. This proves, in particular,

$$
 \|T^*u\|_2\ge c \sqrt\lambda\,\|u\|_2 . \tag{12}
$$

For each right hand side $g\in\ell^2$ represent the bounded functional $T^*u\mapsto\langle u,g\rangle$ on the closure of the range from finite tests by Riesz representation. This gives a linear choice of $v$ with $Tv=g$ componentwise and $\|v\|_2\le C\lambda^{-1/2}\|g\|_2$.

For clarity, $Mv$ is then in $\ell^2$ for each fixed $n$. On the far tail the recurrence for $(m+1)v_{m+1}$ from $m v_m$ has multiplier tending to $-b/r$, of modulus less than one, and a bounded multiplier of $g_m$. Thus finite truncations converge in the graph norm for fixed $n$. The same square expansion for $T$ yields

$$
 \|Tv\|_2^2\ge c\|(M-\mu)v\|_2^2-C\lambda\|v\|_2^2. \tag{13}
$$

Indeed for $m\ge1$ the bracket now is
$p_m^2+q_m^2-|p_m q_{m-1}|-|p_{m+1}q_m|$,
at least $(|p_m|-|q_m|)^2-C(m+\lambda+1)$. The smaller of $|p_m-q_m|,|p_m+q_m|$ always dominates $c|m-\mu|$. Absorb the term linear in $|m-\mu|$ into half the square. At $m=0$ use $q_0^2-|p_1 q_0|\ge c\lambda^2$ for large $\lambda$. This proves (13).

Finally with $P(z)=D_*(rz+b)/(1+brz)$,
$P(1)\mu=\lambda$ and

$$
 P(S)-P(1)=\frac{D_* r(1-b^2)}{1+br}\,(S-I)(1+brS)^{-1}.
$$

Consequently $(I-S)Mv$ is bounded in norm by $C(\|Qv\|_2+\|(M-\mu)v\|_2)$. Apply (12), (13) with $g=(1+brS)Qv$ to get the claimed estimate (10) for the chosen inverse. Conversely,
$Qv=P(1)(M-\mu)v+(P(S)-P(1))Mv$
is bounded by $C Z_n(v)$ uniformly.

## 5. The right inverse at a moving surface

Take a cutoff $N$ large enough for §4. For $n\ge N$ use (10), and for $n<N$ use $\|(1+M)v\|_2$. Denote the square sum of these norms, followed by the square root, by $\|h\|_Z$. The parameters $w,k$ in $Z$ are those of the current problem. Define a block operator $\mathcal Q$ by (9) on the high modes and by $\mathcal P_{X_0}$ on the low modes. Sections 3 and 4 give a right inverse $R$ of $\mathcal Q$, bounded from $\|\cdot\|_w$ into $Z$. Its high block has a bound independent of $N$. The finite low block may depend on $N$.

We compare $\mathcal P_X$ with this operator on the two **input** bands. All output frequencies are retained. This distinction allows the estimates to handle mode coupling.

First, (3) satisfies
$\|\rho\|_w\le C_N\|h\|_Z$
with a bound independent of $N$ on high inputs. To see this, use (E4) from elliptic.md for the remainder after subtracting $L^{-1}|D_s|$. Its contribution costs at most $C\|(1+|n|)h_{mn}\|_{\ell^2_w}$. For the leading term one needs

$$
 \|\partial_t^{-1}(c f)\|_w\le C\big(|c|_{0,w}+|c_t|_{0,w}\big)
 \|\partial_t^{-1} f\|_w
$$

for $f$ odd in $t$, $c=J/L$ even, by writing $cf=\partial_t(c\partial_t^{-1}f)-c_t\partial_t^{-1}f$ and projecting away the mean when taking primitives. Here $f=|D_s|h$. The multiplier $m/n$ is bounded by $C n+|m-\mu|/n$ on high modes, and the low band has one $s$ derivative available. The outer factor $(J\beta)^{-1}$ is bounded. This proves the assertion.

For high inputs consider first the principal difference from replacing $D$ by $k D_0$. Set $E=D-kD_0$, $\widetilde E=A-iC-k(A_0-iC_0)$. Both have $|\cdot|_{1,w}$ norm $O(\eta)$, and by (6) $E(\pi-iw,t)=0$. On the edge $s=x-iw$ this gives

$$
 |E(x-iw,t)|\le C\eta\,|1+e^{-ix}| \qquad (|\Im t|\le w). \tag{14}
$$

For positive meridional Fourier modes the difference acts by $E|D_s|$ and for negative modes by $\widetilde E |D_s|$. On this edge the latter modes cost at most $C\eta\|h\|_w$ because $m e^{-2wm}$ is bounded for $m\ge1$. On the positive modes (14) reduces the estimate to multiplying $|D_s|h_+(x-iw,t)$ by $1+e^{-ix}$, where $h_+$ retains just the positive meridional frequencies. For each sine mode in $t$ the resulting Fourier sequence, with the toroidal weight and up to signs and a factor $1/2$, is

$$
 m v_m-(m+1)v_{m+1},\quad m\ge0.
$$

This is precisely the last term of (10). Taking $L^2$ on the two $t$ edges bounds the principal difference there by $C\eta\|h\|_Z$. The output is even in $s$, so the opposite $s$ edge gives the same bound. This uses neither a frozen toroidal variable nor a differentiability estimate in the width.

The folding error in §4 is at most $C\|h\|_w$. By (E4) the remaining Dirichlet-to-Neumann term in (4) costs at most $C N^{-1}\|h\|_Z$ on high inputs. Indeed

$$
 \frac{n^2}{m+n}\le C\left(1+\frac{|m-\mu|}{n}\right),\qquad m\ge0,
$$

by splitting at $m=\mu/2$ and using $\mu\asymp n^2$. Also $\|h\|_w\le N^{-1}\|h\|_Z$ on this band. Finally $U h_t$ and $V\rho$ cost at most $C\eta\|h\|_Z$. Thus

$$
 \|(\mathcal P_X-\mathcal Q)h_{\rm high}\|_w
 \le C(\eta+N^{-1})\|h_{\rm high}\|_Z. \tag{15}
$$

For low inputs use (4), the last estimate of elliptic.md and the bound for $\rho$ to get
$\|(\mathcal P_X-\mathcal Q)h_{\rm low}\|_w\le C_N\eta\|h_{\rm low}\|_Z$.
All these inequalities follow first on polynomials. The space $Z$ is complete, since at each fixed $n$ the norm is equivalent to $\|(1+M)v\|_2$ with constants allowed to depend on $n$, and we take their square sum. Finite sequences are dense by truncating in $n$ first and then in $m$. The maps so defined agree on narrower strips with the geometric operators, by convergence there with derivatives.

Choose $N$ first so that the high $N^{-1}$ error composed with the high right inverse costs less than $1/4$. Then choose $\eta$ small enough for all the remaining errors, including those on the finite low band, so that $\|(\mathcal P_X-\mathcal Q)R\|<1/2$. The operator

$$
 R\big[I+(\mathcal P_X-\mathcal Q)R\big]^{-1}
$$

is a right inverse into $Z$, proving (7). The construction preserves reality and the required parities. This step uses the freedom to choose the right inverse again at each width. For example, a fixed prescription of the free coefficient in every high-mode forward recurrence would require its own estimates.

## 6. Restoring the chart on a smaller strip

A width change affects (6) even if the physical domain stays fixed. We give the estimates because an uncontrolled reparametrization at this point could exhaust the analytic width.

In addition to $X,p$ track **one mixed derivative norm** of the coefficient $D$,

$$
 \mathcal M_w(X,p)=|X-X_0|_{K,w}+|p-t|_{K,w}
 +\sum_{j=0}^{K-1}|\partial_t^j\partial_s(D-D_0)|_{0,w}. \tag{16}
$$

Assume it is at most a small constant $\eta_0\le\eta$ and that (2), (6) hold at $w$. Let $0<\delta<1$ and $w'=w-\delta\ge W$. Let $Z$ be an equivariant embedding with
$|Z-X|_{K,w-\delta/8}\le l$.
There are fixed constants $C,B_1$ such that, if $l\delta^{-B_1}$ is sufficiently small compared with $\delta$, then $Z$ can be reparametrized to give a new pair $(X^{\rm new},p^{\rm new})$ satisfying (2), (6) at $w'$. The reparametrization maps the strip of width $w'$ into the strip of width $w-\delta/8$. With $M_0=\mathcal M_w(X,p)$ we have

$$
 \begin{aligned}
 \mathcal M_{w'}(X^{\rm new},p^{\rm new})
 &\le (1+C\delta) M_0+C l\delta^{-B_1},\\
 |X^{\rm new}-X|_{K-1,w'}+|p^{\rm new}-p|_{K-1,w'}
 &\le C(\delta M_0+l\delta^{-B_1}). \tag{17}
 \end{aligned}
$$

**First align the potential.** Write $P_Z(s,t)=\chi_Z(Z(s,t))$ with the fixed gauge of elliptic.md. Then $|P_Z-p|_{4,w-\delta/8}\le C l$, and $|\partial_t P_Z-1|<1/2$. Solve
$P_Z(s,T(s,t))=p(t)$ on width $w-\delta/4$. The iteration $T\mapsto T+p(t)-P_Z(s,T)$ is a contraction on a complex disk about $t$ of radius $C l$, uniformly in the parameters. Thus $T-t=O(l)$ there. It is even in $s$, odd and $\pi$ periodic in $t$ as a correction to $t$. The surface $Y(s,t)=Z(s,T(s,t))$ has $|Y-X|_{0,w-\delta/4}\le C l$.

**Then follow the field.** In these variables solve

$$
 S_t=f(S,t),\qquad S(s,0)=s,\qquad
 f=-\frac{Y_s\cdot Y_t}{Y_s\cdot Y_s}.
$$

By (2) and Cauchy's estimate $|f|_{0,w-3\delta/8}\le C l/\delta$. The denominator stays bounded away from zero. There is a holomorphic solution at width $w-\delta/2$ with $|S-s|\le C l/\delta$. For instance on the rectangle $|\Re t|\le 2\pi$, $|\Im t|\le w-\delta/2$, Picard iteration along the segment from 0 to $t$ stays in a ball of this radius. In that ball $|f_s|\le C l/\delta^2$ by the unused margin, so the iteration contracts. Uniqueness extends the result periodically. Indeed $f$ is odd in $t$ and $\pi$ periodic, hence $f(s,\pi-t)=-f(s,t)$. Reflecting the solution about $\pi/2$ gives $S(s,\pi)=s$. Also $S$ is even in $t$ and odd in $s$ by the corresponding parities of $f$ (odd in $s$). It is a diffeomorphism of the real meridional circle for each time by ODE uniqueness and the variational equation.

Put $\widehat X(s,t)=Y(S(s,t),t)$. This surface satisfies (2) with the old $p$. Indeed its $t$ derivative is orthogonal to its $s$ derivative by the equation for $S$, and the potential was already independent of $s$. We have $|\widehat X-X|_{0,w-\delta/2}\le C l/\delta$. On width $w-5\delta/8$ we consequently have
$|\widehat X-X|_{K}+|D_{\widehat X}-D_X|_{K}\le C l\delta^{-B_1}$,
where $D_X$ denotes the coefficient in (5) for $X$. For this and subsequent estimates $B_1=K+5$ suffices. In detail, use two derivatives of the embedding difference on width $w-9\delta/16$ to bound the difference of $D$ by $C l\delta^{-3}$ there, then Cauchy's estimate through order $K$. The individual second derivatives are uniformly bounded there by closeness to $X$. This controls the third term of (16) for the difference too.

**Finally change the time.** On the $t$ strip of width $w-5\delta/8$ the function $D_{\widehat X}(s_{w'},t)$ differs from the positive constant $k D_0(s_{w'})$ by at most

$$
 C(\delta M_0+l\delta^{-B_1})=:E
 \quad\text{through }K-1\text{ derivatives in }t . \tag{18}
$$

The new physical motion has just been bounded. For the old coefficient use $D_X-kD_0=0$ at $s_w$ and integrate $\partial_s(D_X-kD_0)$ over the segment from $s_w$ to $s_{w'}$. Its $t$ derivatives through order $K-1$ are bounded by $C M_0$ by (16) and $|k-1|\le C M_0$. This is the reason for carrying the extra norm in (16).

Let $u(t)$ be the integral from zero of $\sqrt{D_{\widehat X}(s_{w'},t)}$ divided by the mean of this square root, and $q$ its inverse. The correction $u-t$ is odd and $\pi$ periodic, of size $O(E)$ in $C^K$ by (18) and integration over bounded rectangles. For small enough $\eta_0$ and $l\delta^{-B_1}/\delta$, its inverse exists on width $w'$ and takes values in width $w-5\delta/8$. Indeed the inverse equation is a contraction near the identity as for $T$. Differentiating $u(q(t))=t$ gives $|q-t|_{K,w'}\le C E$ since $u'$ is near 1. The new pair is

$$
 X^{\rm new}(s,t)=\widehat X(s,q(t)),\qquad p^{\rm new}(t)=p(q(t)).
$$

It obeys (2), (6) at $w'$ with the stated symmetries. In particular $q'^2 D_{\widehat X}(s_{w'},q(t))$ is the square of the mean used to normalize $u$.

To check (17), composition in $t$ by $q$ costs at most $1+C E$ in the sup derivative norms through order $K$, from the larger strip to $w'$ by the chain rule. For each derivative the top term has factor $q'^j$ and every other term has a higher derivative of $q$ of size $O(E)$. Composing the fixed reference quantities and subtracting their original values costs $C E$. The extra term in (16) has the same bound because

$$
 \partial_s D_{X^{\rm new}}(s,t)=q'(t)^2 (\partial_s D_{\widehat X})(s,q(t)),
$$

and only $K-1$ derivatives of this expression in $t$ are taken. This proves the first inequality of (17). For the second, estimate the difference of composing the old $X,p$ with $q$ and leaving them unchanged through order $K-1$, using the available $K$ derivatives and the integral formula for differences. This costs $C E$. The difference between $\widehat X$ and $X$ before composition has already been bounded. The loss of one derivative in this difference estimate is harmless since the first inequality propagates the full norms.

## 7. Newton iteration and first variation

We work with (2), (6) at every stage. For an aligned surface at width $w$ let $e=\|\mathcal G(X)\|_w$. Solve

$$
 \mathcal P_X h=-\frac{a}{2\beta^2}\mathcal G(X)
$$

by (7) and set $Z=X+\rho\nu$ with (3). For the update of §6 we have, by strip embedding and Cauchy estimates on $\nu$,

$$
 l=|Z-X|_{K,w-\delta/8}\le C\delta^{-K-2} e.
$$

The last power includes one derivative for the normal. The first variation cancels the whole residual before changing parameters. Section 2 of elliptic.md therefore gives
$|\mathcal G(Z)|_{0,w-\delta/8}\le C l^2$.
Under reparametrization, $\mathcal G$ composes exactly because it is the trace of a physical scalar and the Neumann field is unique. The same is true of the potential trace with our fixed gauge since the parameter changes preserve $t=0$ where the odd correction vanishes. The strip inclusion in §6 and the edge norm equivalence give the estimates below, where $M_0=\mathcal M_w(X,p)$ and $M_{\rm new}=\mathcal M_{w-\delta}(X^{\rm new},p^{\rm new})$,

$$
 e_{\rm new}\le C\delta^{-B_2} e^2,\qquad
 M_{\rm new}\le (1+C\delta)M_0+C\delta^{-B_2}e. \tag{19}
$$

Here one may take $B_2=2K+10$, with the smallness condition $M_0\le\eta_0$ and $C\delta^{-B_2}e$ sufficiently small. This implies the condition $l\delta^{-B_1}\ll\delta$ of §6.

**Start.** Take the nonzero kernel trace in §3 for $n=2$ at width $3W$, and call its harmonic extension $h^*$. Set $\rho^*$ by (3) there at $X_0$. It is analytic with bounded $K$ derivatives at width $2W$. Use

$$
 Z_\epsilon=X_0+\epsilon\rho^*\nu_0 .
$$

Its residual is $O(\epsilon^2)$ in sup at width $2W$ by (4), (8) and the Taylor estimate of elliptic.md. Apply §6 to the reference chart with $p(t)=t$, $w=2W$, $\delta=W/2$ and this $Z_\epsilon$. The initial aligned pair has $M_{\rm init}=O(|\epsilon|)$ and $e_{\rm init}=O(\epsilon^2)$ at width $3W/2$.

**Convergence.** Take $w_j=W+W 2^{-j-1}$ for $j\ge0$, $\delta_j=w_j-w_{j+1}=W 2^{-j-2}$. Increase a constant $A_1$ so that $C\delta_j^{-B_2}\le A_1 L_1^j$, $L_1=2^{B_2}$, for all the factors in (19) and the smallness test. Then $y_j=A_1 L_1^{j+1}e_j$ satisfies $y_{j+1}\le y_j^2$ at every permitted step. For small $|\epsilon|$ the sum of $A_1 L_1^j e_j$ is $O(\epsilon^2)$, using $y_j\le y_0^{2^j}$. Also $\prod(1+C\delta_j)\le\exp(CW)$. The same bounds on finite partial sums prove inductively that every step is permitted and all $\mathcal M_{w_j}$ are $O(|\epsilon|)$. By the second estimate of (17) the charts and potentials converge uniformly on width $W$, with all derivatives on smaller strips, to a real analytic chart and potential trace. The limit is still an embedding for small $|\epsilon|$. Continuity in elliptic.md and (19) imply $\mathcal G=0$ exactly on the limiting boundary.

**Effect on the physical field.** On a fixed common core the field at $Z_\epsilon$ is
$\nabla\phi+\epsilon\nabla h^*+O(\epsilon^2)$ in $C^1$ by §2 and elliptic.md. Subsequent normal variations change it by a total $O(\epsilon^2)$ there, since their real $C^K$ sizes are bounded by the summable $C\delta_j^{-K-2}e_j$. The reparametrizations alone change no physical field. This proves the asserted first variation for the limit. On the whole parametrized solid, the field and chart converge to the reference as $\epsilon\to0$ in $C^1$ by the same elliptic estimates. In particular $B\cdot\nabla\phi>0$ and the boundary variation of $F$ persists from $R^{-2}$.

## 8. Intrinsic symmetry, filling and the Boozer condition

**Field alone.** Suppose a sequence of nonzero parameters tending to zero admitted nonzero Euclidean Killing fields $K_\epsilon(x)=v_\epsilon+\omega_\epsilon\times x$ with $[K_\epsilon,B_\epsilon]=0$. A local equality continues to the common core by interior analyticity. Normalize the six coefficients and take a unit limit $K_0$. It preserves $\nabla\phi$, hence its norm, so $K_0 R=0$. The Euclidean Killing formula forces $K_0=c\partial_\phi+f\partial_z$. For any such general Euclidean generator $K$, the identity $[K,\nabla\chi]=\nabla(K\chi)$ holds locally. In particular $[K,\nabla\phi]$ has only frequencies 0 and 1 in cylindrical components by the affine formula for $K$. Project the bracket equation on the common circular inner solid to frequency 2, divide by $\epsilon$ and pass to the limit using §7. This gives

$$
 \nabla\left(2c\,h_2\cos(2\phi)+f\,\partial_z h_2\sin(2\phi)\right)=0,
 \qquad h^*=h_2(R,z)\sin(2\phi).
$$

Both coefficients vanish individually. The nonzero $h_2$ cannot vanish on an open set, so $c=0$. If $f\ne0$, $h_2$ is independent of $z$ on the entire reference solid by analytic continuation. Its boundary condition $R\partial_R h_2+4h_2=0$ then holds throughout the radial interval, giving $h_2=\mathrm{const}\,R^{-4}$. The equation $h_{2,RR}+R^{-1}h_{2,R}-4R^{-2}h_2=0$ forces that constant to vanish. This contradicts §3, hence the normalized unit limit cannot exist. The conclusion holds for all sufficiently small nonzero parameters.

**Continuation and return.** The limiting real analytic boundary has analytic Dirichlet trace $p(t)$ and zero normal derivative. In local analytic normal coordinates the Laplace equation is noncharacteristic for this data surface. The analytic Cauchy theorem gives a harmonic extension to both sides. It agrees with the old interior solution because their difference on the interior side has zero value and zero normal derivative, so extending the difference by zero across the patch gives a distributional harmonic function vanishing on an open set. Uniqueness also patches the local gradients, preserving the period and symmetries. Compactness gives an open collar and $B\cdot\nabla\phi>0$ persists after reducing it.

Reflection in $\phi=0$ reverses the field, by uniqueness and the change of sign of the period. It fixes the two meridional sections at $\phi=0,\pi$ pointwise. Every line from the closed first section disk reaches the other section and retraces its $(R,z)$ path during the second half-turn by reflection and ODE uniqueness. The same holds starting from a slightly larger disk by compactness and continuous dependence in the extended neighborhood. Thus the one-turn return is the identity. This uses the mechanism of [X72 §5](../X72/lane/result.md).

On $\phi=0$ the selected boundary cuts out a small analytic deformation of the round disk. Indeed the symmetry fixes $t=0$ there and the physical azimuth of $X$ has positive $t$ derivative close to 1. One can map a round disk and a small collar to this section by a smooth diffeomorphism extending the boundary displacement with a radial cutoff. For instance use the ordinary polar angle around $(1,0)$ and add the change in boundary radius times a cutoff supported away from the center. The radial derivative is positive for small deformation. Sweep these concentric levels in the chosen chart by $B$, using $\phi$ as time. The identity return and periodic ODE give a smooth product chart up to the center, with embedded disk sections by uniqueness. Squared reference radius is a smooth first integral, with regular tori except at the single closed center line. The original boundary is an interior torus since the collar was included. The field is vacuum with constant pressure throughout.

**Boozer angles.** On the initial disk the magnetic flux form $\iota_B\,d\mathrm{Vol}$ restricts to a nonvanishing area form. Use polar coordinates $(r_*,\alpha_*)$ of this section chart with orientation chosen to write that form as $j(r_*,\alpha_*)\,dr_*\wedge d\alpha_*$, $j>0$ off the center. Set $\psi$ equal to enclosed flux divided by $2\pi$, and set

$$
 \vartheta_B(r_*,\alpha_*)=
 \frac{2\pi\int_0^{\alpha_*} j(r_*,v)\,dv}
 {\int_0^{2\pi} j(r_*,v)\,dv}.
$$

Then $d\psi\wedge d\vartheta_B$ equals the magnetic flux form there. The label $\psi$ is smooth at the core since the circular average of the smooth Cartesian density is smooth and even in radius, and the area integral includes the factor of radius. Extend both variables as line labels. The equality of forms persists everywhere off the axis, since both annihilate $B$ and are preserved by its flow by closedness. Thus $B=\nabla\psi\times\nabla\vartheta_B$. Set $\varphi_B=\chi\pmod{2\pi}$. It increases strictly along each line, with increment $2\pi$ in one turn. The covariant form is $B^\flat=d\varphi_B$, so these are Boozer angles with zero transform. The condition $G=0$ is constancy of $F$ on each line of the chosen leaf. Hence $|B|=b_{\rm leaf}(\vartheta_B)$ there, with nonconstant profile by §7.

The symmetry direction is parallel to $B$. Since the profile varies, $(B\times\nabla\psi)\cdot\nabla F$ is nonzero somewhere on that leaf whereas $G$ vanishes everywhere. No finite two-term coefficient or transverse vector $u$ satisfying $B\times u=\nabla\psi$ and $uF=0$ can work there. No interval of good flux values has been used.

## 9. Optional isolation result for thin tori

**Corollary.** For every sufficiently small fixed $a>0$, the construction can be taken to have precisely one quasisymmetric flux torus in the enlarged solid, even allowing a different choice of nested labels. This statement addresses the particular small examples constructed here. It places no general restriction on the existence of pairs in Question 2.b.

Use the following sign mechanism, related to [S5's small-disk calculation](../../rounds/R21/strategy/strategy.tex). For $n=2$ take the kernel from §3 normalized by $u_0=1$. As $a\to0$, the radial energy bounds give
$\kappa_m=dm/a+O(a/(m+1))$ uniformly in $m$, since $V_0=O(a^2)$. Consequently $B_m\ge c m/a$ for $m\ge1$, $|H_m|\le C(m+1)$ and $|C_m|\le C a(m+1)$, with $|B_0+C_0|\le C a$. In particular this normalization is available. The forward solve gives $|u_1|\le C a$ and
$|u_{m+1}|\le C a|u_m|+C a^2|u_{m-1}|$ for $m\ge1$. Thus $|u_m|\le (C_1 a)^m$ with fixed sufficiently large $C_1$. The boundary value of $h_2=u/\sqrt R$ is positive for small $a$, so $h_2>0$ throughout the disk by its equation.

Set $W_2=R\partial_R h_2+4h_2$. Differentiating that equation gives

$$
 (\partial_{RR}-R^{-1}\partial_R+\partial_{zz}+4/R^2)W_2=24 h_2/R^2>0,
 \qquad W_2|_{\partial\mathbb D_a}=0 ,
$$

where $\mathbb D_a$ is the physical meridional disk centered at $(1,0)$. The positive function $1-3((R-1)^2+z^2)$ has strictly negative image under the displayed operator for small $a$. Dividing $W_2$ by that function therefore gives an equation with negative zeroth-order coefficient and positive right hand side. The maximum principle and boundary point lemma imply $W_2<0$ in the interior and $\partial_\nu W_2>0$ everywhere on its boundary.

We need the first variation on the **closed** solid. With $X_\epsilon$ the limiting surface chart and $Y_{X_\epsilon}$ the solid extension of elliptic.md, it is

$$
 \epsilon^{-1} G_\epsilon\circ Y_{X_\epsilon}
 \ \longrightarrow\ -2 R^{-4} W_2(R,z)\sin(2t)\qquad\text{in }C^1(M), \tag{20}
$$

where $R,z$ on the right are the reference chart functions. To verify this, take any sequence tending to zero. By the uniform $O(|\epsilon|)$ strip bound of §7 and Cauchy estimates, a subsequence of $(X_\epsilon-X_0)/\epsilon$ converges in real $C^K$ to a deformation. By the same solid Sobolev estimates as in elliptic.md §2, the map $X\mapsto G_X\circ Y_X$ is differentiable into $C^1(M)$. Its derivative has zero transport term since $G_0=0$ throughout. The Eulerian field derivative in the interior is a harmonic gradient, determined on the common core by §7, hence equals $\nabla h^*$ throughout by unique continuation. Differentiating $G$ as in §2 gives (20) there, and continuity gives the closed-solid assertion. Every subsequential limit is the same.

On the chart section $t=\pi/4$ the limit is positive inside with strictly negative outer radial derivative at $r=1$. The exact $G_\epsilon$ vanishes on $r=1$. Compactness away from that circle and (20) in a boundary layer show there is no other zero on the section for sufficiently small nonzero $\epsilon$. Extend the solid chart a little beyond the boundary using the same radial formula, and shrink the harmonic collar of §8 if needed. The nonzero radial derivative still excludes other zeros just outside. The field has positive $t$ velocity by closeness, so we can choose the slightly larger swept solid of §8 inside this collar together with the original solid. Every resonant torus would meet $t=\pi/4$ only in the original circle. Its entire sweep must then be the original torus.

For completeness, transverse angular symmetry on any regular torus would make the least magnetic time period constant there. In Boozer angles the field is $F$ times a constant vector on the torus up to a surface constant. The constant angle direction preserving the profile commutes with it. When transverse, the two flows together act transitively and the commuting flow preserves the period. But the period on the $\phi=0$ section is $C^1$ close to $2\pi R^2$ on the closed first disk and has no critical points. This follows by solving the field-line equations in $\phi$ and integrating $(B\cdot\nabla\phi)^{-1}$, using the $C^1$ bounds of §7 and the variational equation for the trajectories. By continuity the same submersion property holds on a slightly larger disk. An invariant compact torus cuts this section transversely in closed curves. A constant period on any such curve would give an interior critical point on the disk it bounds, also in the case that the enclosed period is constant. This is the period obstruction of [X72 §5](../X72/lane/result.md). It finishes the isolation claim.
