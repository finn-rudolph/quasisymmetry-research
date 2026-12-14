# A non-QA first harmonic at a shrinking pressure level costs flat bending

**CLAIM for review.** This strengthens the gradient test in
[inner §2](inner.md). In the smooth pressure chart of
[pressure §1](pressure.md) suppose there is even **one** angular
QS level of line $D_1=(-1,1)$ whose normalized radius tends to zero.
Assume smooth convergence to the seed, $\sigma,\kappa\to0$.
No angular condition on the outer circle, expansions in a parameter,
analyticity, rate of approach, or sign or size condition on the
limiting logarithmic profile slope is needed. Use the actual
pressure spacing as throughout the pressure results here.

Use true-angle labels $y$ with $S=S_c+|y|^2/2$ as specified below,
and put $R=\sqrt{2(S_{\rm inner}-S_c)}$. Define $G$ to be the
absolute value of the coefficient of $\bar z e^{it}$ in the
spatial Taylor polynomial of degree one of $F$ at zero,
$z=y_1+i y_2$. Then
$$
         R=O(G),\qquad \boxed{\ \sigma=o(G^N)
                    \quad\text{for every fixed }N>0.\ }            \tag{1}
$$
Here $G$ tends to zero. In particular a sequence of pairs with this
shrinking inner line is impossible if the original geometric deviation
in a sufficiently high fixed norm (say $C^{20}$) is $O(\sigma^\alpha)$
for **any** fixed $\alpha>0$. Indeed
$G=O(\sigma+\|U-R(t)y,Z\|_{C^{20}})$ in terms of the original
variables by the smooth changes of coordinates below. The observed
first harmonic of the waveform in $F$ has magnitude $R(G+o(R^2))$
by Taylor subtraction.

Together with [pair.md](pair.md) and [inner.md](inner.md) this
eliminates shrinking inner radii from the asymmetric-pair alternatives
under any such power bound. In the slope range $0\le\lambda\le1/2$
without monotonicity it gives **actual rotation for every pair**
under that power bound, without parameter regularity. This uses
smooth convergence as here, strengthening the size range of
[pressure.md](pressure.md). Bending flat compared to the observed
gradient remains open.

## 1. Working in true angles

Do the smooth Cartesian centering and angle changes of pressure §4
on a small fixed disk, using radius $\sqrt{2(S-S_c)}$. In particular
the section density is made radial and time is changed to
$t_B=t+\zeta$ with centered primitive
$\partial_\alpha\zeta=\kappa(\Pi b_\alpha-\overline{\Pi b_\alpha})$
after section normalization. Bars here are section means.
Express $X$ again in the frame at $\tau_{\rm new}$, using
$\tau_{\rm old}=\tau_{\rm new}-\zeta/m$. This is the change in
[spin §2](spin.md) with $d=-\zeta/\kappa$. It preserves smooth
convergence since $d$ is small and smooth through the centre and
vanishes there. Start with $\Pi Z=0$ as in pressure.md, so still
$\Pi Z(0)=0$. Call the new time $t$ and the new polar angle $\theta$.

The bulk formulas do not change. In particular $\mu$ changes by a
stationary log Jacobian and $b$ by pullback and addition of a
stationary gradient $-d_y\zeta/\kappa$. We have exactly
$$
   S=S_c+|y|^2/2,\qquad \mu=\mu(|y|),\qquad
   \Pi b_\theta=\Pi b_\theta(|y|),\qquad
   b_\theta=b\cdot Jy.                                               \tag{2}
$$
For $\mu$ use $Q\mu=0$ and normalized pressure spacing. These
identities fix just what is needed of the stationary modes. Also
$\Pi b(0)=0$ since the linear term of $\Pi b\cdot Jy$ vanishes.
Then $b(0,t)=0$ by the bulk equation.

The angular condition at $R$ kills the zero angular coefficient
of $QF$ and all first angular harmonics except $(-1,1)$ and its
conjugate. Taylor's formula and absence of a first harmonic in a
quadratic form imply
$$
 QF(0,t)=o(R^2),\qquad
 \nabla F(0,t)=\nabla(g\bar z e^{it}+\bar g z e^{-it})+o(R^2),
 \qquad |g|=G .                                                       \tag{3}
$$
All estimates here hold with arbitrarily many fixed time derivatives.
If $G=o(R)$ on a subsequence, [inner §2](inner.md) already excludes
the torus. The gradient condition is unchanged in the original
coordinates since the extra correction involves only $TF(0,t)=o(R^2)$.
The rescaled profile in that proof tends to a constant independently
of the original slope. This proves $R=O(G)$ and $G>0$ eventually.

The centre equations of inner §2 now give, with $d=\Pi U(0)$,
$$
 \sigma=O(G),\quad U(0)-d=O(G),\quad
                  Z(0)=O(G^2),\quad \nabla Z(0)=O(G).              \tag{4}
$$
Indeed $A=TD-\sigma L e_1$ and $H=T(\sigma U_1+TZ)+\sigma D_1$
are $O(G)$ at zero by (3), the uniform matrix inverse and
$Tb(0)=0$. Averaging $A$ gives $\sigma=O(G)$ and then
$T^2U(0)=O(G)$ by $D=TU-\sigma\kappa Z e_1$. The formula for $F$
as in inner §2 gives $TZ(0)=O(G^2)$ and hence the bound on $Z(0)$.
Use $b(0)=0$ directly in $h b=U_y^t D+L Z_y^t$ for the gradient.
These checks also explain why the changed mean gauge away from
the centre does not affect (4).


## 2. The intermediate scale

Let $s=\sqrt G$ and $\ell=1+\epsilon d_1$. Apply the similarity
of inner §2 about $d$ with scale $s$ instead of $R$:
$$
 \epsilon'=\epsilon s/\ell,\quad
 \kappa'=\kappa s^2/\ell^2,\quad \beta=\sigma'=\ell\sigma/s,\quad
 U'(y)=(U(sy)-d)/s,\quad Z'(y)=\ell Z(sy)/s^2 .
$$
Then $S',F'$ are $(S-S_d)/s^2,(F-S_d)/s^2$ with
$S_d=(\ell^2-1)/(2\kappa)$, evaluated at $sy$.
Thus (2) holds in scaled labels. The coefficient $c$ in the scaled
pressure row is $O(s^2)$ smoothly since the new profile is
$a(S_d+s^2 S')$. Also $\kappa'=O(s^2)$, $\beta=O(s)$ and the
actual selected radius is $r_*=R/s=O(s)$.
On a fixed unit disk the scaled data approach the seed smoothly
by (4), the convergence of the first spatial derivatives of $U$
and the second ones of $Z$. Omit primes on the unknowns henceforth,
retaining $\kappa',\beta$ as parameters.

Write
$$
       U=R(t)(y+Y),\qquad v=Z+Jy\cdot Y,\qquad T=\partial_t .
$$
The translation normalization is $\Pi[R(t)Y(0,t)]=0$.
Superscript $\perp$ removes the line $D_1$, retaining all indices
with $j+n\ne0$ in polar vector components or scalar components.
This projection commutes with spatial Taylor truncation at zero.
At zero bending all formulas are equivariant under simultaneous
shifts $(\theta,t)\mapsto(\theta+a,t+a)$ with the natural rotation
of label vectors. Bending first enters the limiting strength as
$\beta e$, $e=\Re(ze^{it})$.

Fix an arbitrary integer $L\ge4$. Take the Taylor polynomials at
zero through degree $L-1$ of $Y$ and $L$ of $v$. Denote their
off-line parts by $u,w$ respectively. For polynomial coefficients
use the sum of absolute values in $z,\bar z,e^{it}$ with time
Fourier index $n$. Write $\|\cdot\|$ for that norm and $N_t$ for
the multiplier $1+|n|$. For vectors use the two fixed complex
components or real Cartesian ones with equivalent norms. Put
$$
                         E=\|N_t u\|+\|w\| .
$$
Constants may depend on $L$. The full scaled jets are small
in every fixed time norm, by smooth convergence. The spatial
remainders of $Y,v$ in $C^0$ are bounded in every such time norm by
$O(s^{L-1})|y|^L,O(s^{L-1})|y|^{L+1}$ respectively, by scaling
the original derivatives and using $v=Z+Jy\cdot Y$. Similarly
the remainder after degree $L$ of the actual $F$ is
$O(s^{L-1})|y|^{L+1}$ by its exact scaling.

## 3. Uniform inverse for the finite spatial polynomials

For a scalar polynomial let $\mathcal H$ retain only the pure
powers $z^j,\bar z^j$ and the constant, i.e. take the quotient
modulo $z\bar z$ with this choice of representatives. For $u,w$
as above we have
$$
\begin{split}
 E+|\beta|\le C_L\big(&\|N_t\operatorname{div}u\|
       +\|Q(\nabla w+Tu+2Ju)\|\\
       &+\|\Pi(y\cdot u)\|+\|\Pi[(\nabla w+2Ju)\cdot Jy]\|\\
       &+\|\mathcal H Q(Tw+y\cdot u+\beta e)\|\big).                \tag{5}
\end{split}
$$
Only finite-dimensional linear algebra in space is involved.
For a stationary element of the kernel $y\cdot u=0$ makes it
tangential and divergence then removes it since no stationary
radial-in-angle components are present. The last stationary
condition removes $w$ by angular differentiation.
For $n\ne0$ curl of the gradient row gives $\operatorname{curl}u=0$
by divergence. Thus $u$ is a gradient of a harmonic polynomial,
and $w$ is harmonic too. The last row is then the entire oscillatory
signal. The multipliers are precisely [spin (2)](spin.md) on
each homogeneous harmonic potential, with $in$ on the spatial
constant of $w$. The only zeros are translations, removed by
$\Pi[R(t)u(0,t)]=0$. In their indices $\pm(1,1)$ the same row
forces $\beta=0$. This proves injectivity for finitely many time
indices including zero.

For uniformity as $|n|\to\infty$, a normalized contrary sequence
would have $n u_n,w_n$ bounded and converging in the fixed polynomial
spaces. The limiting gradient row gives $i\lim n u_n=-\nabla\lim w_n$.
The weighted divergence makes $\lim w_n$ harmonic. The last row
divided by $n$ gives $\mathcal H\lim w_n=0$. Both limits therefore
vanish, a contradiction. Summing over the time modes gives (5).


## 4. The actual errors are absorbable

Write $\mathcal R=o(1)(E+|\beta|)+O(s^{L-1})$ as a bound, with
constants allowed to vary from row to row. Every norm on the
right of (5) is at most $\mathcal R$. We detail the estimates.

First, for $j=1,2$ we have
$$
       \|T^j u\|+\|T^j w\|\le C s^{-j/2} E+O(s^L).                 \tag{6}
$$
Split the time Fourier coefficients at $|n|=s^{-1/2}$ and bound
the higher ones by uniform higher time norms of the full scaled
jets. Smooth convergence allows any fixed power on the error.
This bound will only be used with extra small powers of $s$.

Use the Taylor polynomial of $\mu$ through degree $L-2$, that of
$b+cP\,dS$ through degree $L-1$, and that of $F$ through degree $L$.
Replacing $Y,v$ by their indicated polynomials when computing these
jets costs at most $O(s^{L-1})$ with fixed time derivatives. Indeed
the only additional spatial order of $Y$ that can be used is $L$,
which is bounded by that amount. For the pressure row one may use
the exact radial $S$ as a fixed input. All operations on jets are
bounded products, time averages and primitives, spatial derivatives
between fixed finite orders, and smooth functions of fixed inputs.
In particular scalar divisions and logarithms of the geometric
factors near one have bounded derivatives here, also by their
convergent series in the coefficient algebra. Products involving
only on-line inputs at zero bending remain on the line. Thus
off-line terms can be estimated by differences from those inputs
and zero bending.

* By (2) the off-line part of $\mu$ vanishes. At $\kappa'=0$
  it is the projection of $\log\det(I+Y_y)$, whose linear term
  is $\operatorname{div}u$. The nonlinear terms have norm
  $o(1) E$ even with one time derivative by the product rule,
  since $N_t u$ is included. Every other term carries $\kappa'$
  and involves at most two time derivatives after this weighting.
  Its difference costs at most $C\kappa'(s^{-1}E+|\beta|)+O(s^{L-1})$
  by (6). This proves the first bound.
* For $b$ the differential at the seed with $\kappa'=0$ is
  $\nabla v+TY+2JY$ for **all** frequencies. The nonlinear
  remainder at zero $\kappa'$ has no $Tv$, using
  $b=U_y^t TU+\nabla Z$. Hence its off-line part costs
  $o(1)E+O(s^{L-1})$. Every other term carries $\kappa'$ or $c$
  and uses at most one time derivative. These differences again
  satisfy the bound by (6). Apply $Q$ and the bulk equation for
  the second row. Apply $\Pi$ and pair with $Jy$ for the fourth,
  using (2) and $\Pi P=0$.
* For $F$ write $F_{[L]}$ for its actual degree-$L$ jet. Then
  $$
    \|F_{[L]}^\perp-(Tw+y\cdot u+\beta e)\|\le\mathcal R .        \tag{7}
  $$
  Indeed the nonlinear terms at $\kappa'=0$ are the square
  $|(T+J)Y|^2/2$ and the bending correction $\beta(R(t)Y)_1$,
  both obeying the bound, and the other terms have $\kappa'$
  and at most one time derivative. Taking $\Pi$ in (7) proves
  the third bound by (2).
* For the last row take the actual oscillatory off-line Fourier
  coefficients in $\theta$ at $r_*$ for $|j|\le L$. These vanish
  exactly. Divide by $r_*^{|j|}$. The Taylor remainder is bounded
  by $O(s^{L-1})$ even in summed time norm, as seen in §2. Terms
  of the jet outside $\mathcal H$ in this index still have a factor
  $r_*^2$ or higher after division. By (6),(7) these terms cost
  at most $C r_*^2(s^{-1/2} E+|\beta|)+O(s^{L-1})$.
  Since $r_*=O(s)$ this proves the last bound.

Now (5) gives $E+|\beta|=O(s^{L-1})$. Recalling $\sigma=\beta s/\ell$
we have $\sigma=O(G^{L/2})$ for every fixed $L$. This proves (1).
It also shows that the off-line jets of the scaled solution at
the centre have this arbitrary-order smallness for every fixed
jet order, on taking $L$ larger. No time Fourier truncation is
imposed on a solution.

