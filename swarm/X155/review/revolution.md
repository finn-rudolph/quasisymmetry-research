# Can one drop the Clairaut zero at zero pairing?

**Referee proposal, CLAIM.** This is new work prompted by [X155's last question](../result.md#L38). It needs a separate reader. No X155 verdict depends on it. The [internal calculation](second.py) checks the second variation, the curvature identities and the leading polynomial coefficient with [this output](second.txt).

Suppose the real smooth angular equations of [the brief](../BRIEF.md) hold on a regular collar. On a torus of revolution in that collar assume $A=B\cdot K=0$. Then the magnetic lines on it must be meridians. In particular no strength invariance under the physical rotation, homology condition or pointwise Clairaut zero has to be imposed on this torus. If verified, this and [one_leaf.md](../one_leaf.md) give the same rotation on the entire connected angular interval. Nothing here treats the case $A\ne0$ without rotational strength.

## A pair of commuting coordinates

Use $x=\Psi$ with zero value on the torus and $B\times K=\nabla x$, possible since $A=0$ implies $w\ne0$. Write $b=|B|$, $T=B/b$, $p=\mathcal P(x)$. On the collar $[T,K]=0$, $Kb=0$, $(\mathcal L_K g_{\rm Eucl})(B,\cdot)=-h\,dx$, $Th=0$, and the mean of $h$ on each $K$ circle in action time is zero. The equations on and off the torus will both be used.

On the chosen torus $T$ is a unit geodesic field by force balance and $Kb=0$. Its intrinsic dual one-form $\theta$ is closed since $d\theta(T,\cdot)=0$ in dimension two. Let $R=\partial_\phi$ generate the physical rotation. Decompose $R=cT+\delta K$ there. The intrinsic Killing equation gives
$$
 dc=\mathcal L_R\theta=[R,T]^\flat,\qquad Tc=0,\qquad Kc=-|K|^2 T\delta .
$$
Since $T(Kc)=0$ and $\delta,|K|$ are bounded along complete trajectories, $Kc=0$. Thus $c$ is constant and $[R,T]=0$.

Use meridian arclength $s$, radius $\rho(s)>0$, meridian tangent $M$ and unit azimuth $E=R/\rho$. Write $T=v(s)M+(c/\rho)E$. If $v$ vanished somewhere, the $T$ orbit there would be a latitude circle. Its return time would return every point since the two commuting fields $K,T$ span the torus and act transitively. A nonzero solution speed between zeros of $ds/dt=v(s)$ cannot return, so $v$ would vanish everywhere. This would give constant $\rho=|c|$, impossible on a closed plane meridian. Orient $s$ so $v>0$.

Assume for contradiction $c\ne0$. Put
$$
 C=R-cT,\quad q=|C|=\rho v=\sqrt{\rho^2-c^2},\quad K=f C.
$$
Orient $R$ so $f>0$. Use the commuting flows $T=\partial_t$, $C=\partial_u$ on the covering plane. They span the tangent bundle, so the orbit map from $\mathbb R^2$ covers the torus with a discrete period lattice. We have $f=f(u)$, $b=b(t)$ and $h|_0=h_0(u)$ by commutation, strength invariance and transport. The strength is periodic in $t$ and nonconstant. Indeed the $K$ orbits are closed, so the lattice contains a nonzero pure $u$ period and a period with nonzero $t$ component. We need no rectangular marking. The metric on this torus is $dt^2+q^2du^2$. All rotational geometry is periodic in
$$
 \sigma=t-cu,\qquad ds/d\sigma=v(s)
$$
because $Ts=v$ and $Cs=-cv$. A prime on functions of $\sigma$ below means this derivative.

## First transverse variation

Extend the coordinates by the normal flow $\partial_x=\ell N$ where $N=\nabla x/|\nabla x|$ and $\ell=1/|\nabla x|$. Subscripts $x$ on vectors refer to derivatives of their **coordinate coefficients**. Let $G$ be the leaf metric, with second fundamental form $I(V,W)=\langle\nabla_V W,N\rangle$ and $\kappa=I(T,T)$. Throughout the collar,
$$
 G_x=-2\ell I,\qquad
 b_x=(\ell b)\kappa-\mathcal P_x/b,\qquad
 \alpha(K_x)=-h,\qquad \alpha=G(B,\cdot).
 \tag{a}
$$
The second formula is the normal component of $\nabla_B B=\nabla(p+b^2/2)$. In the third one use the $x$ slot of the strain and $G_{xi}=0$ for the ambient mixed components. Both $B,K$ are tangent on all leaves.

On the torus $\ell b=1/(fq)$ and $b K_x^t=-h_0$. Set $H=\kappa/q$, $g=b_t/b$. Differentiating $Kb=0$ in $x$ gives
$$
 -c H'-(f_u/f)H=h_0 g.                                             \tag{b}
$$
There exists a value of $u$ with $h_0=0$ by the action mean. At this fixed $u$ and for all $t$, (b) is a scalar constant-coefficient equation for the real periodic $H$. Hence $H$ is constant.

For the geometric consequence, $N=M\times E$ on the torus. Put $n=N\rho$, $k=I(M,M)$, so $I(E,E)=-n/\rho$, $I(M,E)=0$ and $n_s=-k\rho_s$. Then
$$
 \kappa=v^2 k-c^2 n/\rho^3,\qquad
 (nv)_s=-H\rho\rho_s,\qquad
 nv=d_0+d\rho^2,\quad d=-H/2 .                                      \tag{c}
$$
At the two radial extremes $n$ takes opposite signs, as the normal to a simple closed plane curve with a fixed orientation. Thus $H\ne0$. Also $e=d_0+d c^2\ne0$, since the linear function in (c) changes sign at a squared radius strictly greater than $c^2$. Take $t$ with $g=0$ in (b). It follows that $f$ is constant. As $g$ is not identically zero, $h_0=0$ as well.

## Second transverse variation

All the following data are evaluated on the torus. Put
$$
 Q=1/q,\quad W=Q^2,\quad F=1/(fb),\quad a=A_x(0),\qquad
 \mu=I(T,C/q),\quad \nu=I(C/q,C/q).
$$
Thus $\ell=FQ$. Write $K_x=jK$ since $K_x^t=0$, and $h_x=h_1(u)$ since $Th=0$ and $h_0=0$. Differentiating $G(T,T)=1$, $G(T,K)=A/b$ and $[T,K]=0$, respectively, gives
$$
 T_x^t=\ell\kappa,\qquad T_x^u=F Y,\quad Y=(a+2\mu)W,\qquad
 j_t=-c F Y'.                                                      \tag{d}
$$
For the last identity the $u$ component gives $f j_t=f\partial_u T_x^u$. From $(\ell b)^{-2}=G(K,K)-(A/b)^2$ we get $(\ell b)_x/(\ell b)=-j+\ell\nu$.

The normal variation of the second fundamental form at fixed coordinates is
$$
 I_x=\operatorname{Hess}_S\ell-\ell I G^{-1} I .
$$
Indeed differentiate the dot product of the surface second derivatives with $N$, using $\partial_x N=-\nabla_S\ell$ for the ambient vector derivative. Since $T$ is geodesic on the torus, its $tt$ entry uses $\ell_{tt}$. Adding $2 I(T_x,T)$ from (d) yields
$$
 \kappa_x=\ell_{tt}+\ell(\kappa^2+3\mu^2+2a\mu).
$$
As $F_t=-gF$, differentiating (a) now gives
$$
 \begin{aligned}
 f b_{xx}&=-H j+F\{U-g W'+(g^2-g_t)W\}+D(t),\\
 U&=H Q\nu+Q Q''+W(\kappa^2+3\mu^2+2a\mu),
 \end{aligned}                                                     \tag{e}
$$
where $D(t)=f(-\mathcal P_{xx}/b+\mathcal P_x b_x/b^2)$ depends only on $t$ by (a).

Since $\alpha(K)=A$ and $\alpha(K_x)=0$ on the torus, $\alpha_x(K)=a$. Differentiating the last equation in (a) gives $b K_{xx}^t=-h_1-a j$. The equation $(Kb)_{xx}=0$ has no $K_x b_x$ contribution as $K_x=jK$ and $K b_x=0$ there. Hence $f\partial_u b_{xx}=g(h_1+a j)$. By (e),
$$
 H j_u+g(h_1+a j)=-c F L,\qquad
 L=U'-g W''+(g^2-g_t)W'.                                           \tag{f}
$$

## An incompatible polynomial degree

Set $r=\rho^2$. Equation (c) gives $(r')^2=4(r-c^2-r(d_0+d r)^2)$. Equivalently
$$
 (W')^2=P(W),\qquad P(W)=4\{W^3-(1+c^2 W)W(e W+d)^2\}.
$$
The leading coefficient $p_4=-4c^2 e^2$ is nonzero. Work at regular values of $W$, where $W''=P'(W)/2$ with polynomial derivative on the right. From $C/q=-(c/\rho)M+v E$, $k=-dn/d\rho$ and (c),
$$
 \mu=cd-ce W,\qquad Q\nu=-d-(e+dc^2)W+c^2 e W^2 .
$$
For instance $k=-2d\rho/v+(d_0+d r)c^2/(v^3\rho^3)$ and $\nu=k-n/\rho-\kappa$. Thus $Y$ has degree at most two in $W$. So does $U$, since $W\kappa^2=H^2$ and the cubic term of
$Q Q''=(P'(W)-P(W)/W)/4$ is $-3c^2e^2 W^3$, canceling $3\mu^2 W$ at this order.

Choose $t$ with $g g_t\ne0$, possible for the derivative of a nonconstant periodic log strength. Apply the operator
$$
 \partial_t^2-(g_{tt}/g_t)\partial_t
$$
to (f) before fixing this $t$. This annihilates the coefficient of $h_1+a j$ without derivatives on that factor. All remaining derivatives of $j$ are eliminated by (d), including derivatives of $j_u$ by commuting $t,u$. In particular $(j_u)_t=c^2 F Y''$. At fixed $t$ we obtain a constant linear combination of derivatives in $\sigma$ of $U,Y$ through order three and $W$ through order four. **Only** $-g W''$ in $L$ produces $W''''$, with coefficient $c F g$ on the right.

As $u$ varies, $\sigma=t-cu$ covers a whole period. Each regular value of the nonconstant periodic $W$ occurs with both signs of $W'$. There is an interval of such values since the critical values are among the finitely many roots of $P$. Average the identities at opposite signs for the same $W$. Odd derivatives of polynomials in $W$ cancel. Even derivatives of $U,Y$ through order two have degree at most four by the chain rule. But
$$
 W''''=\tfrac12 P'''(W)P(W)+\tfrac14 P''(W)P'(W)
$$
has degree five with leading coefficient $24p_4^2$. The resulting polynomial cannot vanish on an interval. This contradicts $c\ne0$.

Thus $c=0$ and all trajectories on the torus are meridians. The remaining continuation, including the angular speed on the torus, is exactly the accepted X155 implication. The new argument uses neighboring angular equations through two normal derivatives, so is inapplicable when only one torus is assumed quasisymmetric.
