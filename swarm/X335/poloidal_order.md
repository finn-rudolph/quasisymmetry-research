# A smooth cubic threshold at a poloidal pressure torus

**Theorem. CLAIM for review.** Let a smooth nowhere-zero MHS field, with smooth nested regular tori and leafwise pressure, be rotational up to an interior torus at $s=0$. Suppose $p'(0)\ne0$, its joining field is purely poloidal, and all field lines close on a short exterior collar. Impose the coercivity condition (2) below on the joining torus only. If rotation is lost arbitrarily near that torus, then
$$
                        D=D'=D''=0\qquad(s=0).                        \tag{1}
$$
This version of [the order test](order.md) requires **no analyticity in the line labels** and no reflection. The condition holds in particular at sufficiently small nonzero pressure gradient for fixed joining geometry and given field on the torus. Either sign of the pressure gradient and either leading sign of the degeneracy are allowed. The magnetic-time analyticity used for finitely many low frequencies is the accepted interior result [6102a54e](../../knowledge/graph/6102a54e.md).

Use the volume label $s$ increasing outward and normalized magnetic time $t$ of period $2\pi$. Let $\rho$ be cylindrical radius, $R=\rho^2$, $B=b X_t$, $g=X_t^2$ and $d=1/(gR)$ on the rotational joining torus. Take $n=(X_t\times X_\alpha)/|X_t\times X_\alpha|^2$, where $\alpha$ is the azimuth or its negative for positive orientation. Put $\zeta=p'/b^2$ and $\chi=2X_{tt}\cdot n/g$. An overbar and inner products in time use $dt/(2\pi)$. The condition when $D=0$ is
$$
     \overline{d\,|x_t|^2-\zeta\chi |x|^2}\ \ge c_0\|x\|_{H^1_t}^2
               \quad(\bar x=\overline{\chi x}=0).                    \tag{2}
$$
Here $c_0>0$. At $D\ne0$ replace (2) by positivity with the same bound on all mean-zero $x$ for the form
$$
      \overline{d\,|x_t|^2-\zeta\chi |x|^2}
                      -\frac{\zeta}{D}|\overline{\chi x}|^2 .         \tag{3}
$$
In the theorem $\zeta,\chi,d,D$ in (2)–(3) are evaluated at zero. The small-pressure assertion follows by Poincaré. Condition (2) still permits the singular direction itself to have negative sign.

## 1. Surface chart and errors

Near a point of the joining meridian where the height derivative along the line is nonzero, take a fixed horizontal section. Use its physical azimuth $\alpha$ to label the closed lines on each surface, and start $t$ there. A narrow annular patch of this section suffices. The common return period and the chart are smooth by the closed coframe argument in [periodic §1](periodic_beltrami.md#1-coordinates). Indeed the rational homology is constant, here one meridian and no longitude. The nonzero pressure gradient gives common period since field and curl commute and span the leaf. The section cuts each line once after shrinking. Normalize the label by
$$
              H=\det(X_s,X_t,X_\alpha),\qquad
              \langle H\rangle_\alpha=1.
$$
Here $H$ is independent of $t$ by divergence and $\langle\cdot\rangle_\alpha$ denotes line-label average. Rotational jets follow from the inner symmetry and the section construction. In the rotating frame let
$$
               Y=X-\langle X\rangle_\alpha .
$$
Thus $Y$ is flat. Assume for a contradiction that $D$ has order $p\in\{0,1,2\}$ at zero, using $p$ for the order when it is an exponent. As in [order §1](order.md) the jets of $D$ are rotational, and it has the same jets in the section gauge as in the zero-mean shift gauge. A rotation of the line-label origin or a common translation in time has no effect on $D$.

We record the error convention in detail. At each fixed $s$ set $e_Y=\|Y\|_{L^2(t,\alpha)}$. We may discard quadratic errors in the angular derivatives of $Y$, including a fixed finite number of radial derivatives, in all the identities below. More precisely they are bounded in any fixed angular Sobolev norm by $C_N s^N e_Y$ for every $N$. The same holds in a small positive strip in $t$, with no exponential weight in $\alpha$, if only finitely many estimates are requested. The functions included in such errors may be multiplied by fixed inverse powers of $s$.

Here is a justification, including radial derivatives. The exact surface equations [S](series_proof.md#1-surface-equations) read in the section gauge
$$
    H D=-\beta-\zeta Q,\qquad
    X_s=H G+\zeta A+c_1 T+c_2 U,\qquad \beta=b'/b .
$$
The two unconstrained shifts are constant in time along each line. They are determined algebraically by $X_s(0)$ being radial in the section plane at the given azimuth, where the argument 0 here denotes time. The projection of $T,U$ onto the height and azimuthal directions is invertible there. Because $|D|\ge c s^p$ by rotational jets, this expresses $X_s$ as an angular operator with at most polynomial losses in $s^{-1}$ and finitely many angular derivatives. The same is true after further fixed radial differentiation, by substitution. The nonzero harmonics of each such expression are bounded by $C s^{-j}\|Y\|_{H^m}$ for some fixed $j,m$ depending on the output norm. Indeed compare the operator to its value on the rotational average, where the nonzero harmonics vanish. All intervening denominators $D$ remain bounded below in modulus by $c s^p/2$ by flatness of $Y$. Products, time integrals and time evaluations cost only finitely many derivatives. In particular every required derivative of $Y$ is bounded by $C_\varepsilon s^{-j}e_Y^{1-\varepsilon}$ for arbitrarily small fixed $\varepsilon>0$, by interpolation with higher bounded real derivatives. This proves the claimed quadratic bound by flatness. The uniform time strip for $X$ follows from the interior magnetic-time analyticity theorem, since the period stays bounded above and below. A smaller strip for fixed derivatives follows by the interpolation of [periodic §6](periodic_beltrami.md#6-uniqueness-up-to-the-join). Interpolating again with the real estimates gives the asserted small-strip version, with the exponent still greater than $1/2$ on each factor. For example these interpolations can be made on absolute Fourier coefficients by Hölder's inequality after leaving extra polynomial decay. All the above estimates are homogeneous in the sense that the errors vanish when $e_Y=0$.

## 2. Linearized equations about a pure meridian

Write the rotating components of the mean as $(\rho,\epsilon,z)$, in radial, azimuthal and height directions. The mean azimuthal component $\epsilon$ is itself a quadratic error. Indeed $\partial_t(X_t\cdot X_\alpha)=\partial_\alpha g$ by the tangential force equation, with $g=X_t^2$ here. Hence the mean of $X_t\cdot X_\alpha$ is constant in $t$. Up to quadratic errors this mean is $\rho\epsilon_t-\rho_t\epsilon$ with a possible common sign from the orientation. Divide by $\rho^2$ and integrate in $t$ to see that the constant is a quadratic error too. Use $\epsilon(0)=0$ on the section and integrate once to recover $\epsilon$. This also controls each needed radial derivative by §1.

Use as comparison $X_0$ the rotational mean with that component set to zero. All its field and volume equations hold up to quadratic errors by averaging. From now on all unperturbed quantities are at $X_0$. Write
$$
     E=X_{0,s},\quad T=X_{0,t},\quad U=X_{0,\alpha},\quad
     g=T^2,\quad R=U^2=\rho^2,\quad
     \eta=T\cdot E/g,\quad d=|E-\eta T|^2 .
$$
In particular $E\cdot U=T\cdot U=0$, $\det(E,T,U)=1$ up to quadratic errors and
$$
  [T,E]=T_t\cdot E-T\cdot E_t=\beta g+\zeta
$$
to the same accuracy. Define
$$
           \chi=\beta+\zeta/g+\eta_t,\qquad
           D_0=-\beta-\zeta\,\overline{1/g}=-\bar\chi .              \tag{4}
$$
Then $D_0$ has the required order $p$, since $Q=\overline{1/g}$ for a pure meridian. Also $\chi=2T_t\cdot(E-\eta T)/g$ up to quadratic errors, hence (4) agrees with the geometric definition at zero.

For $k\ne0$ write the $k$th harmonic of $Y$ as
$$
                 w E+a T+v U .
$$
Below, derivative in $\alpha$ is $ik$ on scalar coefficients. All equations involving variations in this section are modulo the errors in §1. Define
$$
               r=g(a_t+\eta w_t)-(\beta g+\zeta)w .
$$
The variation of the pulled-back one-form $b X_t\cdot dX$, less the exact differential of $b T\cdot Y$ and divided by $b$, has components in the $t,\alpha,s$ directions
$$
                 r,\qquad R v_t,\qquad d w_t+\eta r+\zeta(a+\eta w).
$$
Indeed the $i$th component is $Y_t\cdot X_{0,i}-T_i\cdot Y-\beta\delta_{is}T\cdot Y$. Neither $b$ nor the pressure has any nonzero harmonic. Differentiate the one-form in the two force equations to obtain
$$
 \begin{split}
       (R v_t)_t&=ik r,\qquad \bar r=0,\\
       (\partial_s+\beta-\partial_t\circ\eta-\zeta/g) r
                    &=(d w_t)_t+\zeta\chi w .                       \tag{5}
 \end{split}
$$
Here $(a+\eta w)_t=r/g+\chi w$. For the determinant, moving the comparison by $Y$ gives its coordinate divergence $w_s+a_t+ikv$, since the original density is one. This is independent of $t$. These computations use only the nonzero harmonics of the original equations, with the products of two nonzero parts estimated in §1.

Let $\Pi$ project off the time mean, $P=-\partial_t R\partial_t$ on mean-zero functions, $c=\Pi\chi$ and $u=\Pi(1/g)$. The time scalar product is conjugate-linear in its first argument. In particular $\langle c,x\rangle=\overline{c x}$ for this real $c$. Introduce two mean-zero variables $x=b\Pi w,\ y=b\Pi r$. Integration of $(a+\eta w)_t$ and (5) gives
$$
   b\bar w=\frac{\langle c,x\rangle+\langle u,y\rangle}{D_0},
       \qquad ik\Pi v=k^2 P^{-1}\Pi r .                             \tag{6}
$$
The first denominator costs only a polynomial by hypothesis. Thus on the time mean-zero space
$$
 \begin{split}
 x_s&=A x-M y-\theta u(\langle c,x\rangle+\langle u,y\rangle),\\
 y_s&=-A^*y-Lx+\theta c(\langle c,x\rangle+\langle u,y\rangle),\\
 A&=\Pi(\eta\partial_t-\zeta/g),\qquad M=\Pi g^{-1}+k^2P^{-1},\\
 L&=\Pi(-\partial_t d\partial_t-\zeta\chi),\qquad
                              \theta=\zeta/D_0 .                     \tag{7}
 \end{split}
$$
The projection before a multiplier means multiplication followed by projection. For instance the first equation follows by substituting $a_t=r/g-\eta w_t+(\beta+\zeta/g)w$ in the determinant. This puts the high-frequency part of the system in symmetric form, with one rank-one singularity.


## 3. Regularizing changes for high $|k|$

All changes below operate on the time mean-zero space and preserve reality when opposite frequencies are paired. Write $c^*$ for the row $x\mapsto\langle c,x\rangle$. Use (7) for $|k|\ge k_0$ with $k_0$ sufficiently large.

If $p=0$, absorb the bounded rank-one terms directly in $A,M,L$, replacing them by $A-\theta u c^*, M+\theta u u^*, L-\theta c c^*$. Put $f=0$ below. If $p=1,2$ then $c(0)\ne0$, since $\bar\chi=0$ there and the meridian of a compact torus cannot have identically zero curvature. Take a smooth symmetric finite-rank operator $S$ sending $c$ to $u$. For example take
$$
          S=\frac{u c^*+c u^*}{\|c\|^2}
                      -\frac{\langle c,u\rangle}{\|c\|^4}c c^* .
$$
Changing $x$ to $x+S y$ transforms (7) into
$$
               x_s=A_1 x-M_1 y,\qquad
               y_s=-A_1^*y-(L+f c c^*)x,                            \tag{8}
$$
where $A_1=A-SL$, $M_1=M+AS+SA^*-SLS-S_s$ and $f=-\zeta/D_0$. For $p=0$ use (8) with the replacements above. Here and through subsequent changes the quadratic errors of §1 are still understood.

The regular part of $M_1$ differs from $\Pi g^{-1}$ by a symmetric operator with a smooth kernel. Consequently, uniformly for $|k|\ge k_0$,
$$
             M_1[y]\asymp\|y\|_{L^2}^2+k^2\|y\|_{H^{-1}}^2,
                   \qquad M_1[y]=\langle y,M_1 y\rangle .            \tag{9}
$$
Indeed the form of its kernel costs at most $C\|y\|_{H^{-1}}^2$ and $P^{-1}[y]\asymp\|y\|_{H^{-1}}^2$ by positivity and boundedness of $R$. Brackets with an operator and a single argument in this file denote quadratic forms.

When $p>0$, make a further symmetric shear, replacing the old $y$ in (8) by $y+B x$. Choose $B$ to satisfy
$$
              B M_1 c=c_s+A_1^*c .
$$
Use the same symmetric formula as for $S$ with the two new vectors. By (9), $M_1 c$ has size comparable with $k^2$ and has bounded smooth seminorms after division by $k^2$. Thus $B$ and all fixed derivatives of its kernel are $O(k^{-2})$. The new transport operator $A_2=A_1-M_1 B$ now satisfies $c_s+A_2^*c=0$. The new regular part of $L$ is
$$
                 L_2=L+A_1^* B+B A_1+B_s-B M_1 B ,
$$
differing from $L$ by $O(k^{-2})$ in smooth kernels. For $p=0$ take $B=0$.

Finally let $U_s=A_2 U$, $U(0)=1$, and substitute $x=U X,\ y=U^{-*}Y_b$. This is ordinary transport in $t$ with a bounded smooth zeroth-order coefficient and a smooth kernel. The time-mean projection on the first derivative adds only a smooth row by integration by parts. The transport and its inverse are uniformly bounded on every fixed Sobolev space on a common small interval. One way to see the needed details is to first solve the scalar transport by characteristics, then use variation of constants and the convergent time-ordered integral series for the conjugated smooth kernel. Extend the coefficients to the full circle space preserving the mean-zero subspace. The resulting operator is a smooth weighted change of time coordinate plus a smooth kernel, uniformly for the indicated $k$. In particular $U^*c$ is constant when $p>0$.

With new names for the forms, use $\tau=\log s$, dots for $\partial_\tau$. We have reduced the high frequencies to
$$
     \dot V=K V+e,\quad V=(X,Y_b),\quad
     K=-s\begin{pmatrix}0&M\\ L&0\end{pmatrix},\qquad
     G=\operatorname{diag}(L,M),                                    \tag{10}
$$
$$
     L=L_0+f c c^*,\qquad M=k^2 N,\qquad
      M[y]\asymp\|y\|^2+k^2\|y\|_{H^{-1}}^2 ,
$$
where $c$ in the singular term is now fixed, $M=U^{-1}M_1 U^{-*}$, and $L_0=U^*L_2U$ before a harmless rank-one adjustment. Hereafter $V,Y_b,K,G$ refer just to this linear system. For $p=0$, $L_0$ is coercive on $H^1$ by (3). For $p>0$ it is coercive on $c^\perp$ by (2), after choosing $k_0$ large and shrinking the collar. Add a sufficiently large fixed multiple of $c c^*$ to $L_0$ and subtract the same constant from $f$. Coercivity on the full space follows by writing $x$ as the sum of an element of $c^\perp$ and a multiple of $c$, and bounding the cross term. In particular
$$
       L_0[x]\asymp\|x\|_{H^1}^2,\qquad
                 f=s^{-p} f_0(s),\quad f_0(0)\ne0\quad(p>0).
$$

All ordinary $s$ derivatives up to any fixed order of the regular forms $M,L_0$ are bounded relative to their displayed norms, uniformly in $k$. For $L_0$ use change of variable in its first-derivative form. For $M$ use (9) and the representation as the sum of a multiplication and a smooth kernel plus the inverse of an elliptic divergence operator times $k^2$. Under the transported coordinate change, the multiplication stays a multiplication up to smooth kernels. The inverse term is the inverse of a transformed coercive form on $H^1$ with smooth coefficients, on the mean-zero space, so its derivatives are bounded from $H^{-1}$ to $H^1$ by the bounded inverse formula. The same description shows that $L_0,N$ and their fixed derivatives take families bounded in all smooth seminorms to such families. In particular $N[c]$ is bounded above and away from zero. The changes used here and their inverses cost at most fixed angular derivatives in the real error bounds of §1. The error $e$ in (10), summed over the frequencies, obeys those bounds.

## 4. Low modes and the size of the errors

For $0<|k|<k_0$ use a short argument in a fixed positive time strip. Linearize the surface equations in §1 away from the zero harmonic, using the comparison surface and $G_c$ the radial column $G$ adjusted by constant shifts to meet the section constraint at $t=0$. More explicitly, on velocity vectors apply the projection along $T,U$ with coefficients independent of $t$, making their height and azimuthal components zero at $t=0$. Apply it to $G$ and $A$ separately. Write $L_c$ for the derivative of the sum of these columns with weights $1,\zeta$, and $\ell=-d_X(D+\zeta Q)$ as in [order §2](order.md#2-a-scalar-and-one-function-of-magnetic-time-per-frequency). For $h=H-1$ we get
$$
               Y'=L_cY+G_c h+f_*,\qquad D_0 h=\ell Y+e_* .
$$
Replacing the comparison value of $D$ by $D_0$ costs just a quadratic error. At a double zero $\nu_k=(\ell G_c)_k$ vanishes at zero. In fact its degree in $ik$ is at most one, and reflection of the physical azimuth and simultaneous reversal of the label force the odd coefficient to vanish at the pure comparison. At $k=0$ the two shifts do not change $\ell G$ by phase invariance, and the derivative identity from [order §2](order.md) gives zero. Equivalently $\nu_0=-D_0'+\zeta Q D_0$ at the join.

Set $u_*=\int_0^s h\,ds$ at these frequencies, and $Y=G_c u_*+s Z_*$. As in [order (3)](order.md) the equations in $\tau$ for $(u_*,Z_*)$ have bounded coefficients except for a first time derivative multiplied by $s$. In detail the scalar row is $s\nu_k/D_0,s^2\ell_k/D_0$, the column in the second row is $L_c G_c-G_c'$, and its diagonal is $-1+s L_c$. All rows containing time evaluation are bounded at positive strip width, even on a time derivative by Cauchy with loss to the real circle. The other coefficients satisfy [order (5)](order.md). With time Fourier weights $\exp((\rho_0-C s)|l|)$ choose $\rho_0>0$ small and $C$ large. Their dotted derivatives absorb the order-one quadratic form multiplied by $s$. Thus the low-mode norm squared $E_l$ obeys
$$
               \dot E_l\le C E_l+C_N s^N e_Y \sqrt{E_l} .            \tag{11}
$$
Indeed all errors still obey §1 even after the bounded number of inverse powers of $s$.

For the high modes the energy below controls $\|X\|_{H^1}^2+M[Y_b]$. The inverse changes of §3 then control the corresponding norms of $(x,y)$ in (7). For example $S y$ costs the $L^2$ norm of $y$ in any fixed smooth norm, and $B x$ has $M$ norm bounded by $C\|x\|/|k|$. Formula (6) bounds $w$ in $H^1$ up to $C s^{-p}$ times these norms and an error. On the section, $v(0)=0$ and $a(0)=-E^z(0)w(0)/T^z(0)$ since the height and azimuthal components of $Y$ vanish there. Therefore integration of $(a+\eta w)_t$ and (5) controls $a,v$ in $L^2$. In particular $v$ costs at most $C|k|\|\Pi r\|_{H^{-1}}$ plus the errors, by the elliptic $P$ equation and the time trace on $H^1$. These bounds and (11) give, with total energy $E_{\rm tot}$ including the low modes,
$$
           e_Y\le C s^{-p} \sqrt{E_{\rm tot}}+C_N s^N e_Y .
$$
Absorb the last term. Thus errors below are bounded in all needed norms by $C_N s^N\sqrt{E_{\rm tot}}$ for every $N$. Conversely all energies decay faster than every power of $s$ by smooth flatness. This comparison accounts also for the freedom to shift the phase and the line label.


## 5. Positive singularity or order zero

Suppose $f>0$ on a short interval, or $f=0$ in order zero. Use the positive energy $G[V]$ in (10). The high-mode inner product below, denoted $(\ ,\ )_G$, sums the $G$ inner products over these $k$. The operator $K$ is symmetric in this metric. All differentiations of forms can first be done modewise on the actual smooth variables. Sums and their derivatives converge locally uniformly at positive $s$ by smoothness and polynomial bounds. Put
$$
          H_*=G^{-1}\dot G,\qquad
          \nabla=\partial_\tau+\tfrac12 H_*,\qquad A=K+H_*/2 .
$$
Thus $\nabla$ differentiates the varying inner product compatibly, and $\nabla V=A V+e$. The two diagonal entries of $H_*$ are $L^{-1}\dot L,M^{-1}\dot M$. As bounded operators in the form norms,
$$
          H_*=-p\,\mathcal P+O(s),\qquad \dot H_*=O(s),                \tag{12}
$$
where $\mathcal P$ is the orthogonal projection in the $X$ component, for the $L$ inner product, onto $L^{-1}c$ and is zero on $Y_b$. For $p=0$ take $\mathcal P=0$. Indeed $f^{-1}\dot f=-p+O(s)$ when $p>0$, and $f\langle c,L^{-1}c\rangle=1+O(s^p)$ by the rank-one inverse formula. The same calculation gives $G^{-1}\ddot G=p^2\mathcal P+O(s)$, so subtracting $H_*^2$ proves (12).

Use $E_{\rm tot}=(V,V)_G+E_l$ and
$$
               z=(V,A V)_G/E_{\rm tot}.
$$
The key cancellation is the identity
$$
       \nabla A:=\dot A+[H_*/2,A]
                  =K+(KH_*+H_*K)/2+\dot H_*/2,
$$
which follows from $\dot K=K+K H_*$. For clarity normalize $E_{\rm tot}=1$ at the point of differentiation and write
$$
          \mathcal V=\|(A-z)V\|_G^2+z^2 E_l .
$$
Differentiating $z$ with (11), for $z$ positive, gives
$$
 \dot z\ge 2\mathcal V+(V,(\nabla A)V)_G
                      -C z E_l-C_N s^N(1+z+\sqrt{\mathcal V}).       \tag{13}
$$
To bound the middle term, (12) gives
$$
 \begin{split}
 (V,(\nabla A)V)_G
   &=(1-p/2)(V,KV)_G\\
   &\quad +p\,\operatorname{Re}((1-\mathcal P)X,(KV)_X)_L
                              +O(s(1+z+\sqrt{\mathcal V})).
 \end{split}
$$
This uses the off-diagonal form of $K$, since the contribution of the full $X$ component to $(V,K V)_G$ has real part exactly half the whole. The first line is nonnegative up to $O(s)$ because $z>0$, $H_*=-p\mathcal P+O(s)$ and $p\le2$. The second inner product is bounded below by
$$
      z\|(1-\mathcal P)X\|_L^2
             -\sqrt{\mathcal V}\,\|(1-\mathcal P)X\|_L-O(s).
$$
In particular at $p=2$ the first line drops out **exactly**. For $z$ larger than a fixed constant the negative product is absorbed up to a small fraction of $\mathcal V$ by the positive square, and $Cz E_l$ is absorbed by $z^2 E_l$. Hence
$$
             \dot z\ge -Cs(1+z)\qquad(z\ge C_1).                     \tag{14}
$$
This proves the required high-mode estimate for this sign.

## 6. Negative singularity

Now $p>0$ and $L=L_0-F c c^*$ with $F=-f\asymp s^{-p}$. There is one negative direction. We separate it exactly to avoid an estimate growing with $|k|$. All statements in this section are uniform for $|k|\ge k_0$.

Write $\|y\|_N^2=N[y]$. There is a generalized eigenvector and dual row
$$
   L v=-\lambda N^{-1}v,\qquad
   \langle c,v\rangle=1,\qquad
   w=N^{-1}v/\mu,\qquad \mu=\langle v,N^{-1}v\rangle ,
$$
with the estimates
$$
 \begin{gathered}
   \lambda\asymp F,\quad |\dot\lambda|\le C\lambda,\qquad
   \mu\asymp1,\quad |\dot\mu|\le C s,\\
   \|v\|_{H^1}\le C,\quad \|\dot v\|_{H^1}\le C s,\qquad
        \|w-c\|_N+\|\dot w\|_N\le C/F .                              \tag{15}
 \end{gathered}
$$
Here $N^{-1}$ exists as a bounded positive operator for each fixed $k$ by (9), with the uniform estimate $\|N^{-1}x\|_N\le C\|x\|_{H^1}$. This estimate is dual to $\|y\|_N\ge c\|y\|_{H^{-1}}$.

To prove (15) solve the strictly decreasing scalar equation
$$
        F\langle c,(L_0+\lambda N^{-1})^{-1}c\rangle=1,\qquad
        v=F(L_0+\lambda N^{-1})^{-1}c .
$$
For $S=L_0+\lambda N^{-1}$ use
$$
 S^{-1}c=\lambda^{-1}N c
   -\lambda^{-2}N L_0 N c+\lambda^{-2} S^{-1} L_0 N L_0 N c .        \tag{16}
$$
All the inputs on the right before applying $S^{-1}$ are smooth with uniform bounds. By its coercive form, for $\lambda\ge1$ the inverse $S^{-1}$ takes such inputs into bounded $H^1$ sets, and in fact with norm $O(\lambda^{-1/2})$, since $N$ is uniformly bounded in $L^2$. The same estimates hold after $\lambda\partial_\lambda$ or ordinary $s$ derivatives at fixed $\lambda$. Indeed each differentiated form inserted between inverses is bounded in the form of $S$ uniformly, by §3 and the inverse rule for $N^{-1}$. Cauchy–Schwarz in that form proves the assertion. This argument also gives the indicated derivative bounds into the dual norm $x\mapsto\|N^{-1} x\|_N$ by the uniform $H^1$ estimate. Formula (16) therefore gives the unique positive root between $F N[c]/2$ and $2F N[c]$ for $s$ small, with
$$
            \lambda=F N[c]+O(1),\qquad
            v=N c/N[c]+O_{H^1}(1/F).
$$
The derivative of the left side in $\log\lambda$ is $-1+O(1/F)$ at the root. Implicit differentiation gives $|\dot\lambda|\le C\lambda$, and differentiating the expansions then preserves the displayed error orders in $\tau$. In particular $\mu=1/N[c]+O(1/F)$, $w=c+O_N(1/F)$, with the same errors after dotted differentiation. For the latter use $\|N^{-1}\dot N\|$ on the $N$ space bounded by $Cs$ from the form bound. Since $c$ is fixed, this proves (15).

For each such mode decompose
$$
              X=X_r+v a,\quad Y_b=Y_r+w b_*,\qquad
              a=\langle w,X\rangle,\quad b_*=\langle v,Y_b\rangle.
$$
This decomposition is $G$-orthogonal and both summands are invariant under $K$ at each $s$, since $N w=v/\mu$ and $L v=-\lambda\mu w$. On the regular summand $L[X_r]\asymp\|X_r\|_{H^1}^2$. Indeed $\langle w,X_r\rangle=0$, so $|\langle c,X_r\rangle|\le C\|X_r\|_{H^1}/F$ by (15). On it the differentiated form $\dot G$ costs only $O(s)$ relative to its positive norm, also for mixed arguments in that summand. This follows by the same estimate and $|\dot F|\le C F$. Use as total energy the sum of $G[V_r]$ on the regular components, $E_l$, and
$$
                 E_-=\sum_k \big(\lambda\mu |a|^2
                                      +k^2 |b_*|^2/\mu\big).
$$
This controls the norms required in §4 by (15) and $\|w\|_N^2=1/\mu$.

At fixed splitting the negative pair obeys
$$
          \dot a=-s k^2 b_*/\mu,\qquad
          \dot b_*=s\lambda\mu a ,
$$
which is skew for the displayed positive pair energy. Differentiating the projections adds $\langle\dot w,X\rangle,\langle\dot v,Y_b\rangle$ to these two equations. The scaled costs are bounded by $C F^{-1/2}\|X\|_{H^1}$ and $Cs\sqrt{M[Y_b]}$ respectively, by (15) and duality. In the regular equations the corresponding added terms are
$$
    -\dot v a-v\langle\dot w,X\rangle,\qquad
    -\dot w b_*-w\langle\dot v,Y_b\rangle .
$$
Their costs in the **unweighted by $F$** regular norms $H^1$ and $M$ are bounded by $C\sqrt{s}$ times the total mode norm. When paired with a regular vector in $G$ these bounds suffice even before projecting back, since $F|\langle c,X_r\rangle|\le C\|X_r\|_{H^1}$. The errors of §4 obey even stronger estimates. Thus
$$
             \dot E_-\le C E_-+C\sqrt{s}\sqrt{E_- E_{\rm tot}} .
$$

Set $z=(V_r,KV_r)_G/E_{\rm tot}$, normalized at the point of differentiation by $E_{\rm tot}=1$, and put $\mathcal V=\|(K-z)V_r\|_G^2+z^2(E_l+E_-)$. From (10) the dotted derivative of the numerator has leading terms
$$
 (V_r,K V_r)_G+2\|K V_r\|_G^2+
                2\operatorname{Re}\langle \dot G V_r,K V_r\rangle.
$$
Indeed $K$ is $-s$ times the component exchange followed on its right by $G$. Both arguments of $\dot G$ are regular. With the projection bounds this gives, for positive $z$,
$$
      \dot z\ge z+2\mathcal V-Cz(E_l+E_-)
                            -C\sqrt{s}(1+z+\sqrt{\mathcal V}).
$$
Absorbing as in §5 proves (14) with $\sqrt{s}$ in place of $s$.

## 7. Conclusion

In both cases integrate (14) backwards where $z\ge C_1$. Since $\sqrt{s}$ is integrable in $\tau$ at $-\infty$, $z$ is bounded above backwards on any component of $E_{\rm tot}>0$ from any given value there. In either energy,
$$
             \partial_\tau\log E_{\rm tot}\le 2z+C .
$$
Thus there can be neither a finite left zero nor flat decay at $\tau=-\infty$ for a nonzero solution near the join. The energy vanishes and §4 implies $Y=0$. Hence $X,b X_t$ remain equivariant. This proves (1).

In particular, at a constant-strength purely poloidal joining torus with nonzero pressure derivative satisfying (2) or (3) as appropriate, the nonzero or simple case is forced by [the period calculation](isodynamic.md#1-two-derivatives-of-the-period), and rotation continues. No assertion here is made for a zero or an arbitrary negative direction of the regular form on $c^\perp$, vanishing pressure gradient at the join, or a mixed joining field. The [angularly analytic theorem](order.md) treats those distinctions differently.

