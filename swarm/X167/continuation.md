# Continuation of a Euclidean rotation through sheared tori

**CLAIM.** This is a proof for actual smooth equilibria. All coefficients below come from the given field, including on the side where it may be three-dimensional. No small perturbation ansatz or finite Fourier cutoff on the solution is imposed.

## 1. Statements and geometry

Work on a smooth open collar of embedded compact connected regular magnetic tori in Euclidean three-space. Let $s$ label them, $B\ne0$, $\operatorname{div}B=0$, $J=\operatorname{curl}B$, $J\times B=\nabla p$, $p=p(s)$. All data are smooth. Use the Euclidean volume $\Omega$ and define
$$
 N=\frac{\nabla s}{|\nabla s|^2},\qquad
 \nu=(\iota_N\Omega)|_{S_s},\qquad \mu=\iota_B\nu,\qquad
 c=\Omega(N,B,[N,B]).
$$
The **local shear condition** at $S_0$ means $c$ has no zero there. The **transform shear condition** means the projective direction of the period vector of $\mu$ has nonzero derivative there, i.e. the rotational transform has nonzero derivative in a finite slope chart. Both conditions are independent of smooth regular relabeling. In fact $c$ scales by the inverse square of the relabeling derivative.

**Theorem 1.** Suppose a fixed Euclidean Killing field $R$ has $[R,B]=0$ for $s<0$ in the collar. Then $[R,B]=0$ on a neighbourhood of $S_0$ if either

1. the local shear condition holds, with arbitrary $p(s)$, or
2. the transform shear condition holds and $p$ is constant on a neighbourhood of $S_0$.

The same holds from the other side. The conclusion includes $R s=0$ on the smaller collar. The proof for case 2 on the unknown side only needs constant pressure there.

**Global consequence.** Given one rotational open interval, continue in either direction as long as every intervening regular torus satisfies one of the criteria. In particular they suffice on the whole regular interval to give one rotation preserving the field and all tori throughout a filling in the brief. This follows by the first endpoint argument on the regular interval, continuity at the axis and completeness of the rotation on each compact preserved leaf. There is no regularity requirement on the axial label. The theorem concerns extension given a rotation. It does not produce the initial rotation on an arbitrary QS shell.

Here are the geometric facts used in the proof. $B$ and $J$ are tangent since $B$ is nonzero and tangent and $J\times B$ is normal. The one-forms $\mu$ and $\beta=B^\flat|_{S_s}$ are closed on each leaf by divergence and the normal curl equation. They form a coframe since $\beta\wedge\mu=|B|^2\nu$. On a short interval take smooth angles given by their integrals normalized by the period matrix. Indeed the matrix is invertible by integration of the wedge product, and the developing map modulo the periods is a local diffeomorphism of degree one. In a fixed marking the integrals depend smoothly on $s$. Consequently
$$
 B=g(s,\theta)D,\qquad D=\partial_{\theta_2}+\iota(s)\partial_{\theta_1}
 \tag{1}
$$
after interchanging or reversing angles as needed, with $g$ nowhere zero. In these angles $\Omega=H\,ds\,d\theta_1\,d\theta_2$ with $H>0$ using positive orientation, and $Hg$ depends only on $s$ by the constant coefficients of $\mu$. The angle of $\ker\mu$ gives the projective direction equivalently to the period vector.

Differentiate $\mu$ identifying tori by the flow of $N$. Since $[N,B]$ is tangent,
$$
 \mathcal L_N\mu=(\operatorname{div}N)\mu+\iota_{[N,B]}\nu,\qquad
 \int_{S_s}\mu\wedge\mathcal L_N\mu=\int_{S_s}c\,\nu.
 \tag{2}
$$
The left side is the determinant of the periods and their derivatives. This proves the implication from local shear to transform shear. In both cases irrational tori are dense after shrinking. A divergence-free Euclidean Killing field has zero flux through each torus, hence $\int (R s)\nu=0$. Wherever $[R,B]=0$ on an interval, $B(R s)=0$ there. Density first on an irrational torus and then in the label proves $R s=0$ throughout that interval.

Set
$$
 b=[R,B],\qquad j=[R,J],\qquad u=R s.
$$
The identities
$$
 \operatorname{div} b=0,\qquad \operatorname{curl} b=j,\qquad b^s=-B u
 \tag{3}
$$
are exact by the isometry and the magnetic label. In particular the last equation may not be discarded in a linearized test.

## 2. A div-curl estimate

We give a proof to specify both the weight and the derivative it controls. Shrink the collar and use $\Phi(0)=0$, $A=\Phi'=\exp(-k s)$ for a fixed sufficiently large $k>0$, with $1/2\le A\le 2$. For compactly supported smooth vector fields $v$ write
$$
 L_\tau v=\left(\operatorname{div}v+\tau A\nabla s\cdot v,\
                \operatorname{curl}v+\tau A\nabla s\times v\right).
$$
Norms below are $L^2(\Omega)$ on the collar. For $\tau$ sufficiently large,
$$
 \|N v\|+\sqrt\tau\|v\|\le C\|L_\tau v\|,
 \qquad
 \|\nabla v\|\le \|L_\tau v\|+C\tau\|v\| .                 \tag{4}
$$
Here and below $N$ on Cartesian arrays is componentwise differentiation. The second estimate follows from integration by parts, $\|\nabla v\|^2=\|\operatorname{div}v\|^2+\|\operatorname{curl}v\|^2$.

For the first write $n=\nabla s/|\nabla s|$, $\rho=A|\nabla s|$, $v=v_n n+v_\top$. Keep the divergence and $-n\times$ the curl. In scalar plus tangent components this is, up to a bounded order-zero operator,
$$
 (D_n+\tau\rho+L)(v_n,v_\top),\qquad
 L(z,y)=(\operatorname{div}_{S_s} y,-\nabla_{S_s}z).
$$
Here $D_n$ is the metric derivative along $n$ on the scalar and projected tangent components. This formula follows by resolving the Cartesian derivatives in an orthonormal frame at each point. Derivatives of the frame only give order-zero terms. $D_n^*=-D_n-\operatorname{div} n$, and $L^*=L$ up to bounded order-zero terms since the leaf area in the volume disintegration has density $|\nabla s|^{-1}$. The commutator $[D_n,L]$ is first order because $D_n$ has scalar principal part. Expanding the square and integrating its cross terms with $D_n$ gives
$$
 \|L_\tau v\|^2+C\|v\|^2
 \ \ge\ C_0\bigg(\|D_n(v_n,v_\top)\|^2
 -\tau\int (n\rho+\rho\operatorname{div}n)|v|^2
 -C\|v\|(\|\nabla v\|+\|v\|)\bigg)
$$
for fixed $C_0>0$. Indeed the square of $\tau\rho+L$ is dropped, and the $D_n,L$ cross term is bounded by the commutator and the two adjoint errors. All geometric constants here can be fixed on a preliminary compact collar independently of $k$. Now $n\rho=-k A|\nabla s|^2+A n(|\nabla s|)$. Use the second estimate of (4), choose $k$ large, then the collar small and $\tau$ large. The positive $\tau$ term absorbs every $C\tau\|v\|^2$ error. The two normal derivatives differ by fixed smooth factors and order-zero terms. This proves (4).

## 3. Normalization and the force-free proof with transform shear

Assume for contradiction there are nonzero values of $b$ arbitrarily close to $S_0$ on the positive side. Choose a smooth compactly supported cutoff $\chi(s)$ equal to one near 0, with its positive-side transition contained in $s\ge d>0$. Put
$$
 M_\tau=\|\chi e^{-\tau\Phi} b\|,\qquad
 W=\chi e^{-\tau\Phi}/M_\tau,\qquad v=W b,\quad h=W u,\quad k_1=W j .
$$
Thus $\|v\|=1$. A fixed patch with $b\ne0$ in $0<s<d$ bounds $M_\tau$ below by a positive constant times $e^{-\tau\Phi(d')}$ for some $d'<d$. The terms with $\chi'$ times $b$ or $u$ vanish on the negative side by §1. On the positive side they and each fixed finite number of their derivatives are exponentially small after normalization. Write $\epsilon$ for any such error, allowing different occurrences. By (3)
$$
 L_\tau v=(\epsilon,k_1+\epsilon),\qquad B h=-v^s.       \tag{5}
$$

For case 2, $J=\lambda B$, $B\lambda=0$, so $\lambda=\lambda(s)$ is smooth by dense irrational tori and $k_1=\lambda v+\lambda' h B$. The same expression with a bounded smooth profile up to the join holds on the unknown side if just that side is force-free. We prove $\|h\|\le C$ under transform shear.

Use (1) and set $a=H v^s$, $b_t=H(v^{\theta_1},v^{\theta_2})$. These components refer to coordinates, with $\partial_s$ at fixed angles. For angular frequency $\ell=(\ell_1,\ell_2)$ we have
$$
 a_\ell=-i(Hg)(\ell_2+\iota\ell_1)h_\ell,\qquad
 (\partial_s+\tau A)a_\ell=-i\ell\cdot (b_t)_\ell+\epsilon_\ell .
$$
The mean of $h$ with density $H$ vanishes at each $s$ by zero flux, so its constant Fourier coefficient is controlled in $L^2(ds)$ by the other coefficients. For $\ell\ne0$, either $|\ell_1|\ll|\ell|$ with a sufficiently small fixed ratio, in which case $|\ell_2+\iota\ell_1|\gtrsim|\ell|$, or the derivative of the divisor has fixed sign and magnitude at least $C^{-1}|\ell|$. In the latter case, for $D_\ell=\ell_2+\iota\ell_1$, $f=(Hg)h_\ell$, use
$$
 2\operatorname{Re}\int \overline f\, (D_\ell f)'\,ds
 =\int D_\ell' |f|^2\,ds .
$$
Hence $\|h_\ell\|_{L^2(ds)}\le C|\ell|^{-1}(\|a_\ell\|_{L^2(ds)}+\|\partial_s a_\ell\|_{L^2(ds)})$ in either case. Since $A'<0$, expanding the square gives $\|\partial_s a_\ell\|\le\|(\partial_s+\tau A)a_\ell\|$ in $ds$. Summing proves the bound. This uses the weight **inside** the differentiated expression and works however many resonances the collar contains. Equations (4)–(5) now contradict $\|v\|=1$.

The rest of the proof covers case 1 without any condition on $p'$.

## 4. The equations with pressure

Use an orthogonal, positively oriented frame of volume one,
$$
 F=B\cdot B,\qquad T=\frac{\nabla s\times B}{F},\qquad
 (N,B,T),\qquad B\times T=\nabla s .
$$
Superscripts $N,B,T$ refer to the coefficients in this frame ($v^N=v^s$). Abbreviate
$$
 [N,B]=aB+cT,\qquad [N,T]=eB+fT,\qquad
 \delta=\operatorname{div}N,\qquad d_T=\operatorname{div}T.
$$
Then $[B,T]=d_T B$, by taking Lie derivatives of $\Omega(N,B,T)=1$ along $B,T$ and using tangency of the commutators. In particular $T$ need not preserve volume. Put
$$
 P=p'(s),\qquad \lambda=J\cdot B/F,\qquad J=\lambda B-P T,\qquad
 B\lambda=P d_T.
$$
The last identity follows from $\operatorname{div}J=0$.

Write $R=uN+r_0 T+q_0 B$, $r=W r_0$, $q=W q_0$ and
$$
 Q=Pq+\lambda r .
$$
No control of the mean tangential components of $R$ is required. Brackets in (3) have no derivatives of $W$ because $B,J$ are tangent. Directly,
$$
 v^N=-B h,\qquad v^T=c h-B r,\qquad
 v^B=a h-d_T r-B q,\qquad
 B Q=(P a+\lambda c)h-P v^B-\lambda v^T.                     \tag{6}
$$
The last combination eliminates the undifferentiated $r$. Using the third equation in the weighted divergence of $R$ gives
$$
 (N+\tau A)h+T r=v^B-(\delta+a)h+\epsilon.                  \tag{7}
$$
Finally $[R,J]=\lambda b+(R\lambda)B-P[R,T]-P' u T$ gives
$$
 \begin{split}
 k_1^N&=\lambda v^N+P T h,\\
 k_1^T&=\lambda v^T+P T r-(P f+P')h,\\
 k_1^B&=\lambda v^B+T Q-\lambda T r+(N\lambda-P e)h .
 \end{split}                                                \tag{8}
$$
For example the $q B\lambda$ and $-P q d_T$ terms cancel. The combination $Q$ is important even when $P=0$ at the join. No division by $P$ or a small-divisor choice of angles straightening $J$ has occurred.

## 5. A normal derivative bound

Shrink to a collar on which $\sigma c\ge c_*>0$ for a fixed sign $\sigma$. For real compactly supported $z$,
$$
 2\langle N B z,T z\rangle
 =\int c |Tz|^2+(a-\delta-f)(Bz)(Tz)-e|Bz|^2.              \tag{9}
$$
All integrals here use Euclidean volume. To check, move $N$ off $B z$, replace $NT$ by $TN+[N,T]$, then move $T$ off $N z$. The adjoint error $d_T B z$ cancels with $[B,T]z$ when $TB$ is replaced by $BT$. Moving $B$ back and using $BN=NB-[N,B]$ gives (9). In particular
$$
 \|Tz\|\le C(\|N B z\|+\|B z\|).                            \tag{10}
$$

We next prove the estimate that permits an arbitrary pressure gradient. Use
$$
 V_i=\|N^i v\|,\quad H_i=\|N^i h\|,\quad
 X_i(z)=\|N^i T z\|,\quad L_i=1+\sum_{l=0}^i V_l .
$$
For each fixed $i\ge0$, with $C$ independent of $i$ and $C_i$ allowed to depend on it, we claim for sufficiently large $\tau$ that
$$
 H_{i+1}+\tau H_i\le C V_{i+1}+C_i L_i,\qquad
 X_i(h)+X_i(r)+X_i(Q)\le \frac{C}{i+1} V_{i+1}+C_i L_i .
 \tag{11}
$$
In particular
$$
 \|N^i k_1\|\le \frac{C}{i+1} V_{i+1}+C_i L_i .             \tag{12}
$$
This last implication uses (8). When a derivative hits any fixed coefficient, all remaining derivatives are of lower order. None of the top-order constants grows with $i$.

Here are details of the induction for (11). Use $O_i(Y)$ for an array with norm bounded by $C_iY$. For $z=h,r,Q$, commute $N^i$ through $B,T$ using the brackets above. Every commutator differentiates $z$ tangentially with fewer $N$ derivatives. More explicitly
$$
 \begin{split}
 T N^i z&=N^i T z+O_i(L_i+H_i),\\
 B N^i z&=O_i(L_i+H_i),\\
 N B N^i z&=N^{i+1}B z-i c T N^i z+O_i(L_i+H_i).
 \end{split}                                                \tag{13}
$$
Indeed the first two use only (6) and estimates of orders $<i$. In the last line the $i$ terms with one $[N,B]$ and all remaining $N$ derivatives on $z$ give $-i(a B+c T)N^i z$. The $B$ term goes into the error. The others have at most $i-1$ normal derivatives of $Bz,Tz$. At $i=0$ (13) follows directly from (6) with no previous estimates.

Put $h_i=N^i h$, $X=T N^i r$, $Y=N h_i$, and $U=L_i+H_i$. From (7) and (13),
$$
 X=-Y-\tau A h_i+O_i(U),\qquad
 N^{i+1}B r=c Y-(N^{i+1}v)^T+O_i(U).
 \tag{14}
$$
Here derivatives falling on $\tau A$ cost at most $C_i\tau\sum_{l<i}H_l$, controlled by the induction hypothesis. Inserting (13) into (9) for $N^i r$ gives
$$
 (2i+1)\int |c| X^2
 \le 2\int |c| Y X
       +C V_{i+1}\|X\|+C_i U(\|X\|+U).
$$
By (14) the first term on the right is
$$
 -2\int |c|Y^2+\tau\int \operatorname{div}(|c|A N) h_i^2
 +O_i(U\|Y\|).
$$
Take $k$ in §2 large enough also to make $\operatorname{div}(|c|A N)\le0$. This choice is possible before the final shrinking. By Young's inequality
$$
 (i+1)\|X\|^2+\|Y\|^2
 \le \frac{C}{i+1} V_{i+1}^2 + C_i U^2 .
$$
Equation (14) now bounds $\tau H_i$ by $C V_{i+1}/\sqrt{i+1}+C_i(L_i+H_i)$. Absorb the last $C_i H_i$ for large $\tau$. In particular $H_i\le C_i L_i$ for $i\ge1$ already by induction, and for $i=0$ one can use $H_0\le (C V_1+C_0 L_0)/\tau$ in the preceding inequality. This proves the first part of (11) and the $r$ estimate. For $i=0$ the additional term $C_0 V_1/\tau$ is harmless after increasing the threshold for $\tau$.

Apply (9), (13) to $N^i z$ for $z=h,Q$. The same left side with $T N^i z$ in place of $X$ is bounded by
$$
 2\|N^{i+1}B z\|\|T N^i z\|+C_i U(\|T N^i z\|+U).
$$
By (6) the first norm is at most $C(V_{i+1}+H_{i+1})+C_i U$. Using the bounds just obtained gives the second part of (11), again treating $H_0$ as above. This completes the induction. All displayed bounds may use a common sufficiently large $\tau$ for any finite list of orders.

We use (12) at **one high but fixed order**. Commuting $N^m$ with (5) gives
$$
 \|L_\tau N^m v\|\le \|N^m k_1\|
   +C_m\sum_{l<m}\big(\|\nabla N^l v\|+\tau V_l\big)+\epsilon .
$$
This is the product rule for a first-order operator with smooth coefficients and a smooth order-zero part times $\tau$. The second estimate of (4), applied successively at $l<m$, and (12) bound the sum with its factor by $C_m(V_m+\tau L_{m-1})$. Thus (4) gives
$$
 V_{m+1}+\sqrt\tau V_m
 \le \frac{C}{m+1} V_{m+1}+C_m(V_m+\tau L_{m-1}).
$$
Choose $m\ge2$ large, then $\tau$ large. It follows that $V_{m+1}\le C_m\tau L_{m-1}$. In the flow coordinates of $N$ the volume density is bounded above and below, and $N=\partial_s$. Ordinary one-variable interpolation for compactly supported functions (Fourier transform in $s$ and Hölder) gives $V_l\le C_m V_{m+1}^{l/(m+1)}$ for $0<l<m+1$ since $V_0=1$. Consequently $V_{m+1}=O(\tau^{(m+1)/2})$. In particular we have proved
$$
 \begin{array}{ll}
 \|Nv\|=O(\sqrt\tau),\quad \|N^2 v\|=O(\tau),&
 \|\nabla v\|=O(\tau),\quad \|k_1\|=O(\sqrt\tau),\\
 \|h\|=O(\tau^{-1/2}),\quad \|Nh\|=O(1),&
 X_0(r)=O(\sqrt\tau),\quad X_1(r)=O(\tau).
 \end{array}                                                 \tag{15}
$$

## 6. Removing the leading pressure terms

The first bound on $\|k_1\|$ in (15) is too large to contradict (4). Define
$$
 w=v+P h B/F .
$$
Since $B h=-v^N$, its weighted divergence is $O(1)$ in norm. In the weighted curl the derivative of $h$ adds
$$
 \frac{P}{F}(\nabla h+\tau A h\nabla s)\times B
 =-P(T h)N +P((N+\tau A)h)T .
$$
The other added terms have size $O(\|h\|)$. By (7)–(8) the $N,T$ coefficients of the weighted curl of $w$ have norm $O(1)$. The $B$ coefficient is
$$
 T Q-\lambda T r+O(1).                                     \tag{16}
$$
We show that (16) is $O(\tau^{1/3})$.

Use the covariant components $v_B=v\cdot B=F v^B$ and $v_N=v\cdot N$. The tangential curl equation, obtained by evaluating the weighted exterior derivative of $v^\flat$ on $(N,B)$, reads
$$
 (N+\tau A)v_B=B v_N+v\cdot[N,B]+k_1^T+\epsilon .
$$
By (6), therefore,
$$
 B Q-\lambda B r=-\frac{P}{\tau A F} B v_N+E,\qquad
 E=P a h+\frac{P}{\tau A F}
          \left(N v_B-v\cdot[N,B]-k_1^T-\epsilon\right).
 \tag{17}
$$
Equations (8) and (15) give $\|E\|=O(\tau^{-1/2})$, $\|N E\|=O(1)$, using $X_1(r)=O(\tau)$. A direct application of (10) to $Q-\lambda r$ here would introduce $(B\lambda)N r$. We need a separate estimate for that term only at high angular frequencies.

Take the straight angles (1) and let $S$ be convolution there by a smooth unit-integral kernel at length $K^{-1}$, $K=\tau^{2/3}$ (periodize a compactly supported kernel on $\mathbb R^2$). For any fixed smooth coefficient array $M$,
$$
 \|S(Mv)\|=O(\tau^{-1/3}),\qquad
 \|N S(Mv)\|=O(\tau^{1/3}).                                \tag{18}
$$
For the first assertion the order-zero part of $L_\tau/\tau$ has a smooth left inverse since $\nabla s\ne0$. Express $\tau Mv$ as smooth coefficients times $L_\tau v$, $Nv$ and angular derivatives of $v$. In the angular terms move a derivative onto the kernel and coefficient, with cost $O(K)\|v\|$. Now use (5) and (15). For the second assertion, $N=\partial_s+V(s,\theta)\cdot\partial_\theta$ for smooth $V$. Both $[N,S]$ and $[N,[N,S]]$ are uniformly bounded in $L^2$. To see this, commuting the angular vector field through a kernel $K^2\kappa(K(\theta-\theta'))$ gives a differentiated kernel multiplied by $V(\theta)-V(\theta')$, plus the kernel times a bounded divergence. A second commutation gives at most two differentiated factors of scale $K$, each compensated by an angular difference of order $K^{-1}$. In detail the simultaneous derivative along $V(\theta),V(\theta')$ or $\partial_s$ of the first difference is again a difference of smooth functions. The kernels have bounded integrals in either variable, and the volume density is uniformly comparable to coordinate measure. Thus $\|N^2 S(Mv)\|=O(\tau)$ by (15). Integrating once by parts in $N$ and using the first assertion proves the second.

Write $z_<=S z$ and $z_>=z-S z$ for $z=r,Q$. The utility of the straight angles is the exact identity
$$
 B z_<=g\,S(g^{-1}Bz).
$$
Thus (6), (15), (18) and the bounded commutator with $N$ give
$$
 \|B z_<\|=O(1),\qquad \|N B z_<\|+\|T z_<\|=O(\tau^{1/3})      \tag{19}
$$
by (10). This estimate does not use any bound on $z$ itself.

For the high part of $r$, the two independent angular directions $B,T$ and (6), (15) give $\|\partial_\theta r\|=O(\sqrt\tau)$ and $\|\partial_\theta N r\|=O(\tau)$ by commuting $N$ once. The translation difference estimate for convolution gives
$$
 \|r_>\|=O(K^{-1}\sqrt\tau),\qquad \|N r_>\|=O(K^{-1}\tau).
 \tag{20}
$$
For the latter use $\|[N,S]r\|\le C K^{-1}\|\partial_\theta r\|$, obtained before moving the angular derivative off $r$.

Finally put
$$
 Z=Q_>-\lambda r_> +\frac{P}{\tau A F}v_N .
$$
By (17),
$$
 B Z=E-(B\lambda)r_> -B Q_<+\lambda B r_<
           + B\!\left(\frac{P}{\tau A F}\right)v_N .
$$
Its norm and that of its $N$ derivative are $O(\tau^{1/3})$ by (15), (17), (19), (20). Apply (10) once more. It gives $\|T Z\|=O(\tau^{1/3})$. Undoing the definition of $Z$ costs $O(\tau^{1/3})$ by (19)–(20) and $\|\nabla v\|=O(\tau)$. This proves the bound on (16). Hence $\|L_\tau w\|=O(\tau^{1/3})$, whereas $\|w\|=1+O(\tau^{-1/2})$. This contradicts (4) as $\tau\to\infty$, proving Theorem 1.

## 7. Scope of the two criteria

The proof is local at a whole compact leaf, applies in either radial direction, and uses all angular modes of the actual solution. It does not assert that ordinary transform shear makes $c$ pointwise nonzero. Formula (2) involves an integral. In the pressure proof the sign in (9) and the positive contribution of (7) at all normal orders need a pointwise lower bound. The force-free proof avoids that requirement. A zero of $c$ may merely be a failure of this sufficient criterion. The theorem makes no assertion of a bifurcation at such a zero.
