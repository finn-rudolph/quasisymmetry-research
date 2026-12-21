# Verification of the two series

**CLAIM, written proof with internal checks.** See the [recipe and statement](series.md) and [constant certificate](constants.md). In this file angle brackets with a subscript on norms indicate a strip or weight. All angular coordinates are periodic modulo $2\pi$. This argument uses the surface evolution, analytic norms and line-average method of X167. The new steps are the Kepler fill, direct control of the scalar coefficient by one pulse, finite-winding rate calculation at this particular seed and the coefficient algorithm. For clarity all the estimates needed to use that algorithm are included below.

## 1. Surface equations

Let $H=\det(X_s,T,U)$, $g=E^tE$ and $\beta=b'/b$. On each surface define $[Y,Z]=Y_t\cdot Z-Y\cdot Z_t$. The one tangential constraint is $[T,U]=0$. Consider
$$
          X_s=H G+\zeta A,\qquad H D+\zeta Q+\beta=0,\qquad
          p'=b^2\zeta, \qquad B(X)=bX_t,                         \tag{S}
$$
where $b,p$ are radial, $H$ is independent of $t$, and $G,A,D,Q$ are the surface operators in the recipe. The first equation realizes the prescribed determinant since $\det(n,T,U)=1$. Thus $\operatorname{div} B=0$. Write $\eta,\xi$ for the two primitive columns of $G,A$, respectively, so $X_s=H n+E\gamma$ with $\gamma=H\eta+\zeta\xi$. For $m=\bar K_2/\bar L_2$,
$$
  [E_i,X_s]=\beta g_{i1}+\zeta\lambda_i-Hm\,\delta_{i2}
                  +\sum_j\gamma_j[E_i,E_j] .
$$
Indeed $[E_i,n]=2E_{it}\cdot n=-(gK)_i$ and $[E_i,E\gamma]$ contains $-(g\gamma_t)_i$. In particular on constrained surfaces
$$
  [E_i,G]=-D g_{i1}-m\delta_{i2},\qquad [E_i,A]=\lambda_i-Q g_{i1}.
$$
For the pulled-back one-form $\mathfrak b=b T\cdot dX$, its exterior derivative has entries
$$
 (d\mathfrak b)_{t\alpha}=b[T,U],\quad
 (d\mathfrak b)_{st}=-b(\zeta+\gamma_2[T,U]),\quad
 (d\mathfrak b)_{s\alpha}=b(Hm-\zeta\lambda_2+\gamma_1[T,U]).
$$
Since $d^2=0$, the first entry evolves by the two-angle divergence of itself times $\gamma$. Zero initial data propagate by smooth transport. Then contraction of $d\mathfrak b$ with $b\partial_t$ gives $dp$, which is precisely $(\operatorname{curl} B)\times B=\nabla p$. This argument also applies across smooth joins. Conversely the two bracket equations and zero mean shift determine (S) by taking means and primitives. In using this converse for a constrained equilibrium, the $s\alpha$ entry is independent of $t$ by $d^2=0$.

## 2. A nonvanishing analytic fill with $D=0$

Write $r_K=|X|$ and use physical cylindrical coordinates $(\rho,\phi,z)$. On the Kepler part
$$
 \psi=\tfrac12[(r_K-1)^2+z^2],\qquad I=\sqrt{1-4\psi},\qquad
 B=-\nabla\psi\times\nabla\phi+I\nabla\phi .
$$
Here $r_K=1+e\cos\theta>0$ and $\rho^2=(e+\cos\theta)^2+I^2\sin^2\theta>0$. The pair $(r_K-1,-z)$ gives polar coordinates $(e,\theta)$ off the axis. Physical azimuth minus the phase of $e+\cos\theta+iI\sin\theta$ gives $\alpha$. These facts give a solid torus with regular nested tori down to the circle $\rho=1,z=0$. The displayed formulas extend analytically to the circle and $B$ has unit magnitude there. Direct differentiation gives
$$
 \det((X_K)_s,(X_K)_t,(X_K)_\alpha)=1,\qquad
 B=(X_K)_t,\qquad |B|^2=2/r_K-1,\qquad
 \operatorname{curl} B=2B/I .
$$
For example $\Delta^*\psi=2$ and $I I_\psi=-2$. The azimuthal advance per meridian turn is $2\pi$ since the horizontal ellipse surrounds the origin. The mean shifts vanish by the half-turn about the horizontal $x$ axis together with $(t,\alpha)\mapsto(-t,-\alpha)$. Thus (S) gives $D=0$, $G=(X_K)_s$ along this whole family. In particular $GD=0$ there. This is the vertical reflection of the base in [kepler.md](kepler.md).

## 3. Analytic angular estimates

Here are details used for both series. Work in the basis rotated by $\alpha$. For a radial variable $s$ on an interval, strip width $\rho(s)$ between two strictly positive constants, and positive weight $P(s)$, use
$$
 \|u\|_{j,P}=\sum_{k,l}(1+|k|+|l|)^j
      \sup_s e^{\rho(s)(|k|+|l|)}|u_{kl}(s)|/P(s).                \tag{N}
$$
The indices belong to $\alpha,t$ in that order. Use continuous coefficients at interior points and one-sided continuity at the endpoints where the weight is positive. For $j=0$ multiplication respects products of weights by convolution. For $j=1$ the norm controls both first angular derivatives, including the bounded frame term. The spaces are complete. All surface maps used here, including derivatives at a rotational base, obey the corresponding analytic estimates, as follows.

The seed is analytic on some positive strip by the implicit equation for $\theta$ with positive real derivative. On a smaller strip its metric determinant and $\bar L_2$ stay away from zero. Their reciprocals belong to the Fourier algebra on a still smaller strip by contour shift. Thus matrix multiplication, inversion and the algebraic formulas involving the surface and its first derivatives act analytically on a fixed ball around this seed by the geometric series. The only higher derivative is of the form $a\partial_t u$ under a $t$ average or $\mathcal I$, with $a,u$ already in the algebra. Indeed $K$ occurs only under these operations. On input time frequencies $p,q$ the multiplier costs at most $|q|/\max(1,|p+q|)$. If $|q|>2|p+q|$, the excess $|p|+|q|-|p+q|$ is at least $|q|$, so the strip factor pays the entire cost uniformly. Otherwise the multiplier is bounded by two. This proves boundedness with the same strip and product weights. These arguments also prove the multilinear estimates for expansions and first differences, using the supremum **inside** the frequency sum. In particular $G,A,D,Q$ are analytic from one angular derivative to zero. At a rotational base their linearizations are diagonal in $k$ with at most one factor $ik$.

A scalar row with output independent of $t$ can spend a fixed amount of the $t$ strip. In particular the rotational functionals $GD,AD$ are analytic already on the same one-derivative ball, by first computing in a smaller $t$ strip. For the exterior notation of the recipe, at mode $k$ and $N=1+|k|$, the scalar rows $\ell_k,J_k$ applied to an input of norm $0$ cost at most $C N,C N^2$. For the latter bound spend part of the $t$ strip at each composition. The reference and its finitely many radial derivatives are bounded in a larger fixed strip. Multiplication by a reference column preserves $k$.

## 4. Prescribing a cubic zero with a pressure pulse

Use the rotational series (1). At its seed $C_a=AD\ne0$ by [the certificate](constants.md). For $s=\delta v$, both $F$ and $F'$ are polynomials in $\delta$ with smooth functions of $v$ as coefficients. Their orders are respectively two and one. The integrand in (1) is analytic from a one-derivative neighbourhood of the seed to the zero-derivative space. Here $k=0$. To see convergence take $\rho(v)=\rho_0-\kappa(v+1)$ with a fixed small $\kappa>0$ on $[-1,2]$. Integration from $-1$ to $v$ costs at most $3+1/\kappa$ from zero to one derivative in (N) with weight one, since frequency $l$ acquires $\exp[-\kappa|l|(v-w)]$. Thus the right side is a contraction in a fixed ball for all sufficiently small **complex** $|\delta|$, mapping the ball into itself. Its iterates converge uniformly there on smaller closed disks, proving holomorphy and the convergence of precisely the coefficient recursion (1). For real $\delta>0$ the sum is smooth, by differentiating the equation successively on smaller angular strips. It respects rotation and the half-turn by equivariance. In particular $D'=GD+\zeta AD=F'$, so $D=F$ by the initial data. With $H=1$ the profiles in the recipe enforce (S). At $-\delta$ the jets of $F$ vanish. Comparing the equation recursively with the Kepler solution for $F\equiv0$ gives all matching jets, including $b,p$.

We calculate the pressure derivative at the join. In this paragraph set $M_a=A/C_a$ and $F_0=G-(GD)M_a$. Then
$$
 X_0'=F_0(X_0)+F'M_a(X_0),\qquad
 [F_0,M_a]=(Z-(ZD)M_a)/C_a,\qquad Z=[G,A].
$$
The brackets now denote commutators as derivations on surfaces, so $Z=dA[G]-dG[A]$. Write $\Delta=X_0-X_K$. Uniformly for $-\delta\le s\le0$, $\Delta=O(\delta^2)$ and $\Delta=F M_a(X_K)+O(\delta^3)$, from (1) first at order one and then by integrating $F'M_a(X_K)$ by parts. These estimates, and the expansions below, can all be taken on strictly smaller strips by the convergent Taylor series just proved. Integrating once more to $s=0$, where $F=0$, gives
$$
 \begin{aligned}
 \Delta(0)&=\int_{-\delta}^0
    \big(F\,dF_0[M_a]+F'M_a\big)(X_K)\,ds+O(\delta^4)\\
 &=-\int_{-\delta}^0 F\, [F_0,M_a](X_K(0))\,ds+O(\delta^4)
   =a\delta^3 [F_0,M_a](X_K(0))+O(\delta^4).
 \end{aligned}
$$
In the first line $F'\Delta$ integrates to $O(\delta^4)$, and in the second $\int F=-a\delta^3+O(\delta^7)$. Since $F'(0)=0$ and $GD(X_K(0))=0$, this proves
$$
 \zeta(0)=-a\delta^3 R_c/C_a^2+O(\delta^4)<0,\qquad
 R_c=Z(GD)-A(GD)\,ZD/C_a,                                   \tag{P}
$$
with constants at the seed. Hence pressure is strictly decreasing on a neighbourhood of zero. It stays positive after shrinking $\delta$. No global monotonicity on the inner pulse is claimed.

## 5. The rates

Now fix such a $\delta$. The linearization of (S) at $X_0$ with $H=1$ and profiles fixed is $y'=L_0 y+G h$, $F h=\ell y$. The reference is fixed by the simultaneous angle reversal and horizontal half-turn. In the rotating basis this is constant multiplication by $\mathrm{diag}(1,-1,-1)$ together with reversal of the arguments. Both tangents pick up an extra minus sign, $n$ does not, and the primitive reverses sign, giving equivariance of $G,A$ and of the scalar maps. Thus the multipliers $\nu_k=(\ell G)_k$ and $\omega_k=(\ell C)_k$ are even in $k$. Their degrees in $ik$ are at most one and two, respectively. They are real by conjugacy. In particular for every $k$, by (5) of [constants](constants.md),
$$
              \nu_k=-GD-\zeta GQ=-F'+\zeta QF=O(s^2).
$$
At $k=0$, $C_0=\zeta Z$ by differentiating along the reference. At the join $\omega_0=-\zeta(ZD+\zeta ZQ)$ and the coefficient of $k^2$ in $\omega_k$ is $-\zeta r_2+O(\zeta^2)$ by (7) of [constants](constants.md). Consequently as $\delta\downarrow0$,
$$
        \frac{\omega_k(0)}{d}\longrightarrow
           \frac{a R_c}{c C_a^2}(ZD+r_2 k^2)
$$
coefficient by coefficient as a quadratic polynomial. The interval signs in (C) imply a negative constant, a positive value at one and a positive quadratic coefficient. For every sufficiently small fixed $\delta$, the zero mode of $M_*$ therefore has two nonzero imaginary eigenvalues. All nonzero modes have real rates
$$
        \pm\lambda_k=\pm\sqrt{\omega_k(0)/d},\qquad
        \lambda_k\asymp N,\qquad \lambda_k\ge\lambda_1>0 .
$$
The corresponding projectors $(1\pm M_*/\lambda_k)/2$ are uniformly bounded. The zero-mode exponential is bounded as well. This completes the rate check for all harmonics at once.

## 6. Exterior coordinates and the recursion

Use $X=X_0+y$, $H=1+h$. For the exact remainders $f,q$ of (2) in the recipe we need
$$
                 y'=L_0 y+G h+f,\qquad Fh=\ell y+q .                 \tag{8}
$$
Separate the leading radial displacement by $u'=h$, $y=G u+z$. Then
$$
                z'=L_0 z+C u+f,\qquad Fh=\nu u+\ell z+q .
$$
For each $k$ put $r=s^{3/2}$, $x_1=N u/r$, $x_2=\ell z/F$, and let a dot denote differentiation in $\tau=-2/\sqrt{s}$, i.e. $r\partial_s$. Since $F=d r^2$ on the exterior, the equations become
$$
 \begin{aligned}
 h&=x_2+\nu x_1/(Nrd)+q/F,\\
 \dot x_1&=N x_2+(\nu/(rd)-3\sqrt{s}/2)x_1+N q/F,\\
 \dot x_2&=\omega_k(s)x_1/(Nd)-3\sqrt{s}\,x_2+(Jz+\ell f)/(rd).
 \end{aligned}                                                      \tag{9}
$$
For the last equality use $(\ell z)'=Jz+\ell C u+\ell f$. These are exactly the equations integrated by (2). Conversely a flat fixed point satisfies $u'=h$ by the first row and $(Fx_2-\ell z)'=0$ by the second and the $z$ integral. The latter constant is zero at the join. This recovers (8) and hence (S). The updated $z^+$ in (2) is useful for convergence and does not change any fixed point.

## 7. Absolute convergence and smooth gluing

Choose $\lambda_1/2<\sigma<\lambda_1$ and write $b_+=s_+$ in this section. Take
$$
 W=s^4 e^{\sigma(\tau-\tau_+)},\qquad \rho(s)=\rho_0-K_0s\ge\rho_->0
$$
inside the available reference strip. Put the norm $\|\cdot\|_{0,W}$ on $x,h$ and $\|\cdot\|_{1,rW}$ on $z$, with the sum for triples $Y$. Constants may depend on the fixed rotational solution. They can be taken uniform for large $K_0$ and small $b_+$ subject to the given strip bounds. The variables $u,y$ have norm $1,rW$ controlled by the triple norm. In particular $C u$ has norm $0,rW$ bounded by a constant times $\|x\|_{0,W}$. The remainders have no constant or linear terms, and by §3 satisfy
$$
              \|f\|_{0,W^2}+\|q\|_{0,W^2}\le C_1\|Y\|^2
$$
with the corresponding Lipschitz bound $C_1(\|Y\|+\|\widetilde Y\|)\|Y-\widetilde Y\|$ on a small ball. We dropped harmless powers of $r$ in this bound.

For the integral from zero to $s$ the gain from norm $0,rW$ to $1,rW$ costs at most
$$
                        \gamma=K_0^{-1}+b_+^{3/2}/\sigma .
$$
Indeed at radius $v\le s$ the weighted kernel is bounded by
$\exp[-(K_0(|k|+|l|)+\sigma/s^{3/2})(s-v)]$.
Multiply the integral by $1+|k|+|l|$, then take the supremum and sum. Since $W/r$ is bounded, this gives
$$
             \|z^+\|_{1,rW}\le C_2\gamma(\|Y\|+\|Y\|^2).               \tag{10}
$$

For the Green operator $\mathcal K$ in (2), mode $k$ with no $t$ dependence has scalar weight $W_k=W e^{-\rho(s)|k|}$. For $k\ne0$ take $c_*=\inf(\lambda_k-\sigma)/N>0$, with the infimum over these modes. After shrinking $b_+$ for fixed $K_0$,
$$
        \sigma\le\partial_\tau\log W_k
           =\sigma+4\sqrt{s}+K_0|k|s^{3/2}\le\sigma+c_* N/2.
$$
For the backward integrals the gap in the weighted exponent is at least $c_* N/2$. For the forward integrals at nonzero modes it is at least $\lambda_k+\sigma$. At the zero mode the bounded exponential is integrated forward with decay at least $\sigma$. Thus $\mathcal K$ costs at most $C_3/N$ at each $k$ in norm $0,W$.

In the forcing for $x^+$ in (2), $M-M_*$ costs $O(s N)$, by the smooth coefficients of the polynomial in $k$. The other linear diagonal terms are $O(\sqrt s)$. The row $J$ costs $O(N^2)$ on norm zero, so $Jz^+/r$ costs $O(N)$ times the norm in (10). The terms containing $q$ and $f$ cost at most $O(N)$ times the quadratic bound since $W/F$ and $W/r$ are bounded. The Green gain therefore gives
$$
 \|x^+-B_{\rm in}\|_{0,W}+\|h^+-(B_{\rm in})_2\|_{0,W}
       \le C_4\big((\sqrt{b_+}+\gamma)\|Y\|+\|Y\|^2\big)
           +O(\sqrt{b_+})\|B_{\rm in}\|_{0,W}.                       \tag{11}
$$
All these estimates hold for first differences with the usual sum of the two radii replacing one factor in a quadratic bound. No constant input then appears. In particular (10) is used **before** estimating $Jz^+$, so there is no large off-diagonal linear term. First take $K_0$ large, then $b_+$ small, then a small fixed ball. The Lipschitz constant is less than $1/4$. For this fixed endpoint $\|B_{\rm in}\|_{0,W}=O(|\epsilon|)$, so for small $|\epsilon|$ the map $Y\mapsto w\mathcal T(Y)$ is a contraction into that ball for $|w|\le2$. All of its operations are analytic there. Uniform convergence of the iterates gives a holomorphic sum for $|w|<2$. The Taylor coefficients are exactly (3) and the series converges absolutely at $w=1$. At each order only finitely many $\alpha$ harmonics occur by the rotational base, single harmonic input and polynomial coefficient operations. Conjugacy gives a real solution. Its norm is $O(|\epsilon|)$ at the fixed endpoint.

This proves flatness in values and all angular derivatives on a smaller strip. The integral equations are differentiable for positive $s$ by (9) on smaller strips. For small inputs $D(X)$ has absolute value at least $d s^3/2$, since $D(X_0)=d s^3$ and the difference is bounded by $C|\epsilon| rW$. The quotient
$$
                   H=-(\beta+\zeta Q(X))/D(X)
$$
and (S) now give all higher radial derivatives at positive $s$. Inductively each derivative of a difference from the reference is bounded by $W$ times a fixed power of $s^{-1}$ on a smaller strip. Each use of a quotient costs only a polynomial factor, with at least one difference factor after subtraction. For any specified finite order one can apportion a fixed strip loss among the differentiations. Thus these derivatives match at zero to all orders. Section 1 applies with the initial constraint from the Kepler fill.

## 8. Every exterior torus has a nonzero waveform harmonic

It is important here to bound a nonlinear error **relative** to an exponentially small signal. Use the fixed mode $k=1$ and the eigenvectors with first component one. Denote the two corresponding scalar coefficients of $x$ by $a_+,a_-$, so $a_+(\tau_+)=\epsilon/2$. In this section $x,z,y$ without a subscript on the harmonic refer to that single mode. All quadratic errors still use the full solution. Let $\mathcal E$ be the remainder in $\dot x=M_*x+\mathcal E$. We will use the pointwise bound
$$
        |\mathcal E(s)|+|a_-(s)|
            \le C\sqrt{s}|a_+(s)|+C_+|\epsilon|^2 s^{-3} W(s)^2 .    \tag{12}
$$
Here $C$ is independent of the endpoint once it is small, whereas $C_+$ may depend on it.

To prove (12), repeat the integral estimates on $(0,s]$, writing $Z_s=\sup_{0<v\le s}|x(v)|/W_1(v)$. The $z$ integral and (10), absorbing its own linear term, give
$$
 \|z\|_{1,rW;(0,s]}\le C\gamma\big(Z_s+C_+|\epsilon|^2 W(s)/r(s)\big).
$$
This uses monotonicity of $W/r$ and the full quadratic bound for $f$. Estimating the same integral without the derivative factor gains $s^{3/2}/\sigma$ in place of $\gamma$, giving
$$
 \|z\|_{0,rW;(0,s]}\le C r(s)\big(Z_s+C_+|\epsilon|^2 W(s)/r(s)\big).
$$
Consequently the weighted supremum of $\mathcal E$ on this interval is bounded by $C\sqrt{s} Z_s+C_+|\epsilon|^2 s^{-3} W(s)$, using monotonicity of $W/s^3$ as well. The Green estimate with terminal positive coefficient $a_+(s)$ controls $Z_s$ by a constant times the sum of $|a_+(s)|/W_1(s)$ and this error bound. Absorb the $\sqrt{s}$ term. The negative component uses no terminal datum, proving (12). The estimate on $z$ at the endpoint of this shorter interval also yields
$$
          \|z(s)\|_{\rho(s)}\le C r(s)^2|a_+(s)|
                     + C_+ |\epsilon|^2 (1+s^{-3}) W(s)^2,          \tag{13}
$$
where the pointwise norm sums the weighted $t$ Fourier coefficients.

Choose $\eta>0$ with $\lambda_1+\eta<2\sigma$ and the endpoint sufficiently small that the coefficient of $|a_+|$ in the projected error in (12) is at most $\eta$. The absolute value of $a_+$ then satisfies almost everywhere
$$
      \partial_\tau |a_+|\le(\lambda_1+\eta)|a_+|
                   +C_+|\epsilon|^2s^{-3}W^2 .
$$
Integrate up to $\tau_+$. The integral of $s(v)^{-3}W(s(v))^2 e^{(\lambda_1+\eta)(\tau_+-v)}$ from $-\infty$ to $\tau_+$ is finite by the strict gap. Thus after fixing the endpoint and shrinking the nonzero amplitude,
$$
             |a_+(\tau)|\ge|\epsilon|\,e^{(\lambda_1+\eta)(\tau-\tau_+)}/4 .
$$
In (12) and (13) terms bounded by $C_+|\epsilon|^2 W^2$ times **any fixed** inverse power of $s$ are therefore $o(|a_+|)$ as $s\downarrow0$, and their ratio to $|a_+|$ is uniformly $O_+(|\epsilon|)$ on the whole interval. It follows using $y=G r(x_1/2)+z$ and $x_1=a_++a_-$ that
$$
       \frac{y(s)}{r(s)a_+(s)}=\tfrac12 G(0)
                       +O(\sqrt{b_+})+O_+(|\epsilon|)               \tag{14}
$$
in a smaller positive strip, also with a $t$ derivative. In particular there is no need to test a sequence of sample leaves.

On a Boozer torus $B/|B|^2$ has constant components, by contraction with the two constant leaf one-forms. If $|B|^2=f(\chi)$ is angular QS, with $\chi$ an integral angle combination, then in physical magnetic time $\dot\chi=c f(\chi)$ with $c$ constant on the torus. Either strength is constant along each line or every closed line has the same time average of $|B|^4$, namely $\int f/\int f^{-1}$ over a full angle. See also [X167, waveform §1](../X167/waveform.md#1-a-necessary-time-average-identity). Our strength varies between $t=0$ and $t=\pi$ uniformly on all these lines by comparison with the seed. The time average is
$$
                     \mathcal W=b^4\overline{(X_t\cdot X_t)^2}.
$$
At the Kepler seed its derivative at fixed $b=1$ along $G$ is
$$
   G\mathcal W=\frac{d}{ds}\left(\frac4{\sqrt{1-e^2}}-3\right)
                    =\frac4{(1-e^2)^{3/2}}>0 .
$$
Here $dt=(1+e\cos\theta)d\theta$ and $d(e^2)/ds=2$. This strict sign persists at the joining reference. The $k=1$ coefficient of $\mathcal W$ is its differential applied to the mode $y$ plus $O_+(|\epsilon|^2 W^2)$. Dividing by $r a_+$ and using (14) gives half the nonzero derivative at the join up to $O(\sqrt{b_+})+O_+(|\epsilon|)$. Choose the endpoint small and then the amplitude small, in that order. The coefficient is nonzero for **all** $0<s\le b_+$. This excludes every QS helicity on every exterior torus.

## 9. Global geometry and Euclidean symmetry

The rotational reference on the transition is $C^1$ close to $X_K$ for small $\delta$ by (1), including the derivative in $s$ since $F'=O(\delta)$. The flat exterior perturbation can be made arbitrarily small in $C^1$ for each such choice. Work in a fixed compact Kepler collar about zero away from the circular axis. A sufficiently small $C^1$ perturbation on any subinterval is injective there, by a uniform local lower bound for the derivative in small coordinate charts and positive separation of pairs off the chart neighbourhood of the diagonal. The compact inner part outside that collar is separated from the modified region and unchanged. Thus the whole fill remains a solid torus with the specified nested leaves. Alternatively the regular collar has positive determinant $1+h$ and is a small graph in the Kepler coordinates. The label is smooth including on the axis, where it is exactly the function in §2. Both the meridional projection and the positive toroidal component persist on the compact collar. On the Kepler region these assertions hold explicitly off the magnetic axis. The field is nowhere zero. The embedded line homologies are unchanged by this small deformation, with one meridian and one longitude turn in absolute value. Rotation on the inner tori preserves the two defining joint leaf forms, so has constant angular components in Boozer coordinates and makes these tori QA, including the join.

Finally, any infinitesimal Euclidean symmetry of the field preserves $|B|^2$, hence $r_K$ on the open Kepler part. This eliminates the translation component. Commutation with curl and the nonvanishing field also force it to preserve $2/I$, hence $z^2$ there. It must therefore be an axial rotation. Such a symmetry would give $d(Rp)=0$ by force balance for the physical rotation generator $R$. The constant is zero on the interior. By (P) and the choice of endpoint it would preserve $s$ throughout the exterior. It would then preserve the two Boozer leaf forms there and give QA, contradicting §8. This excludes every nonzero Euclidean Killing symmetry of the field itself, irrespective of how a boundary is cut.

The result fulfills conditions 1–5 of the [brief](BRIEF.md). It requires convergent series, excluded from its strict condition 6. The proof gives small-parameter existence for the printed recursions. It supplies no numerical lower bound on the allowed thicknesses or amplitude.
