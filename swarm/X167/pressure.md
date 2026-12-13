# Flat outward modes with a pressure gradient

**CLAIM.** There are analytic filled axisymmetric Euclidean equilibria with a nonzero pressure gradient at a **quadratic** resonance and a smooth nonaxisymmetric flat first variation of the field and label, zero on the entire inner side. The perturbation equations with fixed pressure as a function of the moving label are solvable at each finite order as germs along the join. This has the same restriction on exterior widths as [the force-free construction](toroidal.md#4-each-finite-nonlinear-order-as-a-germ-along-the-join). It is not a nonlinear existence statement. The pressure result needs a two-component singular equation because the perturbed pressure produces a second angular inverse.

## 1. Exact reduction

Use analytic rotational coordinates and notation as in [toroidal §1](toroidal.md#1-local-setup-and-a-sufficient-test), normalizing the poloidal flux so $K=H B^\theta=1$. Write
$$
 B=H^{-1}(\partial_\theta+q\partial_\phi),\qquad
 J=I(s) B-P(s)\partial_\phi,\qquad P=p'(s)\ne0 .
$$
The formula for $J$ follows from tangency, force balance, axisymmetry and divergence. Take $q(0)=m/n$, $n>0$ and $\delta=q-m/n=s^d l(s)$ with $d\ge2$, $l(0)>0$. The analytic examples below use $d=2$. Again $s>0$ is the unknown side.

Consider a perturbation coefficient $(b,h)$ at order $i\ge1$ of $(B_\epsilon,S_\epsilon)$ in toroidal harmonic $n$ with $\partial_\phi=i_{\mathbb C} n=:k$. We also treat other harmonics below. To avoid confusing the imaginary unit with the order, $k$ denotes the whole derivative factor here. Write $D=\partial_\theta+k q$, $U=H b^s$, $V^a=H b^a$, $\beta=b^\flat$ as in [toroidal §2](toroidal.md#2-reduction-with-all-sidebands). Let $Y^a=H(\operatorname{curl}b)^a$ for all three components. Use the residual one-form
$$
 \mathcal F_\epsilon=\iota_{B_\epsilon}\iota_{\operatorname{curl}B_\epsilon}\Omega-dp(S_\epsilon).
$$
At orders below $i$ require this residual, $\operatorname{div} B_\epsilon$ and $B_\epsilon S_\epsilon$ to vanish. Use the superscript $*$ for the known order-$i$ part computed with the lower-order polynomial only. Put
$$
 G=-H(B_\epsilon S_\epsilon)^*,\qquad
 S=-H\mathcal F_\phi^*,\qquad R=H\mathcal F_s^* .
$$
All these sources vanish at first order. The equations of order $i$ are equivalent to
$$
 \begin{split}
 U'&=-\partial_\theta V^\theta-k V^\phi,\qquad D h=G-U,\\
 Y^s&=I U+k P H h+S,\\
 Y^\theta&=I V^\theta+W,\qquad
 Y^\phi=I V^\phi+qW+P H V^\theta-H(P h)'+R
 \end{split}                                                  \tag{1}
$$
for some scalar $W$. Indeed the last two lines impose the $\phi,s$ force components by expanding the triple products. The $\theta$ component follows from $\mathcal F_\epsilon(B_\epsilon)=-p'(S_\epsilon) B_\epsilon S_\epsilon$ since $B^\theta\ne0$ and all lower equations hold. The necessary divergence of $Y$ gives
$$
 D W=-I' U-k P(H' h+H V^\theta)-S'-kR .                     \tag{2}
$$
Conversely using (2) and the two equations for $Y^\theta,Y^\phi$ propagates the $Y^s$ constraint, because the true curl and the prescribed vector density both have zero coordinate divergence. The initial constraint is zero by flatness.

Set $\widehat\beta_\theta=\beta_\theta+P H h$, $X=(U,\widehat\beta_\theta,\beta_\phi)$. The two remaining curl equations are
$$
 \begin{split}
 \widehat\beta_\theta'&=\partial_\theta\beta_s+I V^\phi+q W
                              +P(H V^\theta+H'h)+R,\\
 \beta_\phi'&=k\beta_s-I V^\theta-W .
 \end{split}                                                  \tag{3}
$$
There is **no** radial derivative of $h$ on the right. Recover $V,\beta_s$ by the angular metric formula of [toroidal §2](toroidal.md#2-reduction-with-all-sidebands) with $\beta_\theta=\widehat\beta_\theta-P H h$.

## 2. The two singular variables

First assume $k=i_{\mathbb C}n\ne0$. Put $e_m=e^{-i_{\mathbb C}m\theta}$, $[Z]=\fint e_m^{-1} Z\,d\theta$, $r=(-q,1)^t$, $r_0=(-q(0),1)^t$. Define
$$
 a=[h],\qquad b_*=[\beta_\phi],\qquad
 h=e_m a+D_{\rm reg}^{-1}(G-U),\qquad
 X=e_m(0,r)^t b_*+X_\perp ,
$$
where the three-vector notation $(0,r)^t$ means first entry zero and last two entries $r$. Thus $[X_{\perp,\phi}]=0$. We must enforce $[U]=[G]-k\delta a$. Differentiate it using the divergence row:
$$
 \delta a'=[r_0^t V]-\delta'a+[G]'/k.                       \tag{4}
$$
The constraint follows back by flatness. In (2) use the regular inverse and the pole, eliminating $[U]$ in the pole by the constraint:
$$
 [W]= I'a-\frac{P}{\delta}[H'h+H V^\theta]
             +\frac{[-I' G-S'-k R]}{k\delta}.
$$
Since the singular term in (3) is $-e_m r[W]$, it disappears in the equation for $X_\perp$. In the equation for $\delta b_*'$ the order-one contribution at $s=0$ is $P[H'h+H V^\theta]$ in the homogeneous part.

It follows that $z=(a,b_*)^t$ and $X_\perp$ satisfy
$$
 \begin{split}
 \delta z'&=L(s)z+\ell(s)X_\perp+E_i,\\
 X_\perp'&=\mathcal A(s)X_\perp+F_1(s)z+G_i .
 \end{split}                                                  \tag{5}
$$
Here $E_i,G_i$ are known sources, $L$ is an analytic two by two matrix, $\ell$ is a bounded row system of angular functionals and $F_1$ has analytic angular columns. The regular operator $\mathcal A$ loses at most one angular derivative in the analytic strip norms of [toroidal §3](toroidal.md#3-a-smooth-flat-solution-of-the-coupled-problem). These assertions follow by substitution into (1)–(4): the only remaining angular differential terms are the divergence and $\partial_\theta\beta_s$, and the only inversions in the regular system are bounded regular Fourier multipliers. Removing the $s$-dependent angular column also contributes its ordinary derivative, which is regular. No infinite-dimensional inverse involving the singular divisor has been left in $X_\perp$.

At $s=0$ use $M=H G_\parallel^{-1}$, $e_\theta=(1,0)^t$ and the averages
$$
 A=\fint r_0^t M r_0,\quad D_0=\fint H r_0^t M e_\theta,\quad
 C=\fint H^2 e_\theta^t M e_\theta,\quad E=\fint H'.
$$
Indeed at $X_\perp=0$ with zero sources one has $U=0$ and $V=e_m M(r b_*-P H e_\theta a)$. Therefore
$$
 L(0)=
 \begin{pmatrix}-P D_0&A\\ P E-P^2 C&P D_0\end{pmatrix},
 \qquad \chi^2=P A E-P^2(AC-D_0^2).                         \tag{6}
$$
In (6) all profiles are evaluated at zero. We require $\chi^2>0$, so the eigenvalues are $\chi,-\chi$ with $\chi>0$. They are independent of the positive or negative multiple of $(m,n)$.

## 3. Solving the irregular system

Use $t=\int_b^s du/\delta(u)$, $-\infty<t\le0$, on a small interval $0<s\le b$. In $t$ the first equation has regular limiting matrix $L(0)$ and the second can be eliminated by the regular evolution $\mathcal U$ of $\mathcal A$ in $s$:
$$
 X_\perp(s)=\int_0^s\mathcal U(s,u)(F_1(u)z(u)+G_i(u))\,du.     \tag{7}
$$
For the analytic norm estimate and proof of convergence of the ordered integral series see [toroidal §3](toroidal.md#3-a-smooth-flat-solution-of-the-coupled-problem). Use a smaller angular radius for the output, on which $\ell$ is bounded. For $z$ use the finite-dimensional weighted sup norm $\sup_{t\le0} e^{-\alpha t}|z(t)|$ with $\chi/2<\alpha<\chi$. The operator from $z$ to (7) has norm at most $C b$ in this weight, since $t(u)\le t(s)$ for $u\le s$. Thus the map from $z$ to $(L(s)-L(0))z+\ell X_\perp$ at first order has norm tending to zero as $b\to0$.

In the two eigenspaces, the inverse of $\partial_t-L(0)$ on a source $f$ can be taken to be
$$
 \int_0^t e^{\chi(t-u)} f_+(u)\,du
 \;+\;\int_{-\infty}^t e^{-\chi(t-u)} f_-(u)\,du.
$$
It is bounded in this weight by a fixed multiple of $1/(\chi-\alpha)+1/(\chi+\alpha)$. Add $e^{\chi t}z_+$ for a nonzero positive eigenvector. The resulting fixed point map is a contraction for small $b$ and has nonzero positive projection at $t=0$. Restricting this solution to any smaller collar cannot give the identically zero germ. Indeed $X_\perp=0$ up to an interior point where $z$ has so far vanished. From there the integral equation for $z$ is a regular linear Volterra equation with bounded kernel up to $s=b$, unique by Gronwall. Equations (1)–(5) imply that identically zero field perturbation would give $h=0$ from the force equation and $P\ne0$, hence $z=0$ as well.

Since $d\ge2$, $t\sim -c_0 s^{1-d}$ with $c_0>0$. Equations (5), (7) and reconstruction give all fixed derivatives bounded by $C s^{-M}\exp(\alpha t)$ on a smaller angular strip, by differentiating the equations and losing a little radius as needed. Thus the extension by zero is smooth. Real parts restore real fields.

At higher finite order the sources in (1) are products of at least two lower perturbations and their derivatives, times analytic coefficients. Hence each fixed derivative of the sources in (5) is bounded by $C s^{-M}\exp(2\alpha t)$, allowing powers for the reconstruction. With the same $\alpha$ and a fixed common choice of additive constant in $t$ for estimating all lower orders, the sources belong to the same weighted space. On shortening the collar, shifting the origin of $t$ changes the norms only by constant factors. The same contraction works with zero positive endpoint datum at these orders. For negative frequencies take conjugates. This proves the induction at nonzero harmonics, after shrinking so that all regular inverses used at that order are bounded.

For $k=0$ the only needed mean conditions are $\fint G=\fint S=0$ in the full angular average. The first follows by integrating the divergence of $\Xi(S_\epsilon)B_\epsilon$ as in [toroidal §4](toroidal.md#4-each-finite-nonlinear-order-as-a-germ-along-the-join). For the second, put $J_\epsilon=\operatorname{curl}B_\epsilon$ for the lower-order input. The identities
$$
 \mathcal F_\epsilon(B_\epsilon)=-p'(S_\epsilon) B_\epsilon S_\epsilon,\qquad
 \mathcal F_\epsilon(J_\epsilon)=-p'(S_\epsilon) J_\epsilon S_\epsilon
$$
give tangency through order $i-1$ for both divergence-free fields since $P\ne0$. Apply the same divergence integration to each one. It gives zero mean with density $H$ for $\mathcal F^*(B)$ and $\mathcal F^*(J)$. Since $J=I B-P\partial_\phi$, the required mean of $S$ vanishes. The mean of $U$ stays zero by the divergence row. Thus (1), (2) use only zero-mean $\partial_\theta^{-1}$ with both free means set to zero. The remaining system is regular and solved by evolution from zero. This proves finite-order solvability including the angular mean. Initial data at each order can be fixed once and the resulting germs restricted at subsequent orders.

## 4. Realization with nonconstant pressure

Use the filled torus construction of [toroidal §5](toroidal.md#5-a-filled-analytic-base-satisfying-the-sign-test), with the following changes. Fix $p(\Psi)=p_*\Psi$ with $p_*>0$. Use $d=2$ or any larger integer. In the cylindrical limit prescribe
$$
 (1+2t\mu^2)(Z_0)_t=-2\mu(\mu+t\mu_t)Z_0-p_*\mu,\qquad
 (\Psi_0)_t=\mu Z_0.
$$
The equation in the tube is now
$$
 \Delta\Psi-\eta\Psi_x/H_*=-Z(\Psi)Z'(\Psi)-p_* H_*^2 .
$$
The same curl calculation gives $J=-Z' B-p_*\partial_\zeta$. The same analytic Cauchy data and jet adjustment work: $Q=1/\mu$ at $\eta=0$ regardless of $p_*$, the Jacobian for the jets is unchanged, and the axis remains elliptic. In the toroidal coordinates take $s=(\Psi-\Psi_0(t_*))/\eta$ so $K=1$, $P=\eta p_*$ and $I=-Z'$. Indeed $\Omega(N,B,\partial_\phi)=R_* d\Psi(N)$ for any meridional $N$, and $d\Psi/ds=\eta$. Condition $l(0)>0$ persists under this increasing relabeling.

To verify (6), in the following limits let $t=t_*$ in the radial construction and $z=Z_0(t)>0$ at $\eta=0$. At the join $\mu=1$, $\mu_t=0$ in that limit. The straight poloidal angle tends to the ordinary polar angle, $H=1/(B\theta)\to1/z$, and the angular metric tends in the scaled angular frame $(\partial_\theta,\eta\partial_\phi)$ to $\operatorname{diag}(2t,1)$. Its off-diagonal term vanishes identically since the meridional graph and angular reparametrization are independent of $\phi$. Thus
$$
 \frac A{\eta^2}\to\frac{1+1/(2t)}{z},\qquad
 \frac{D_0}{\eta}\to-\frac1{2t z^2},\qquad C\to\frac1{2t z^3},\qquad
 \frac E\eta\to\frac{2z+p_*}{(1+2t) z^3}.
$$
The last limit differentiates $1/(\mu Z_0)$ in $\Psi$ at the join. Inserting these values gives
$$
 \lim_{\eta\downarrow0}\chi^2/\eta^4=p_* /(t z^3)>0 .
$$
Choose $\eta=1/n$ as before. The same midplane comparison gives nonconstant QS strength on the unchanged shell. Nonzero $P$ now makes pressure itself a regular label there and supplies the uniqueness of the rotation axis used in the first-order symmetry check. The perturbation has constant nonzero pressure derivative with respect to its moving label on each fixed base. Neither the higher-order construction nor its label estimates are uniform on a fixed exterior interval.

[Exact coordinate checks](torus_check.txt) from [torus_check.py](torus_check.py) include the two force components, curl divergence, the limiting sign, both cylindrical singular coefficients and the curved Grad–Shafranov signs. Reproduce from the root with

    SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X167 swarm/X167/torus_check.py
