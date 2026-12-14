# Real-analytic fields: from a circular axis to one rotation

Evidence level of everything here: **CLAIM** (complete written proof, internally checked, exact checks of the
identities of §3 in [checks/check_formal.py](checks/check_formal.py),
[checks/check_generic.py](checks/check_generic.py) and [checks/check_system.py](checks/check_system.py); not
refereed).

## 0. Statements

**Setting.** As in [9bf982ee](../../knowledge/graph/9bf982ee.md), with the field real analytic. $U\subset\mathbb R^3$
is an open solid torus, $B$ a **real-analytic** nowhere vanishing field on $U$, $\operatorname{div}B=0$,
$J=\operatorname{curl}B$, $J\times B=\nabla p$ (so $p$ is analytic). $\Gamma\subset U$ is an embedded closed field
line. A smooth submersion $s$ on $U\setminus\Gamma$ with $Bs=0$ has as levels compact connected embedded tori $S_s$,
$0<s<s_*$, nested, filling $U\setminus\Gamma$ and shrinking to $\Gamma$. The foliation is only smooth, and $s$ may be
arbitrarily degenerate at $\Gamma$. $p$ is constant on each $S_s$; it may be constant on bands or everywhere. On every
$S_s$ the strength is a nonconstant function of one primitive phase $M\vartheta_B-N\varphi_B$ in joint Boozer
angles, in the marking by the linking meridian and the zero-linking longitude.

Notation: $F=|B|^2$, $G=B\cdot\nabla F$, $\alpha=B^\flat$, $\Omega$ the Euclidean volume, $\lambda=J\cdot B/F$.
"Flat on $\Gamma$" means that all partial derivatives vanish at every point of $\Gamma$.

**Theorem A (circle to rotation).** In this setting let $\Gamma$ be a Euclidean circle, $\ell$ the line through its
centre perpendicular to its plane and $R$ the generator of the rotations about $\ell$ with period $2\pi$. Then

1. $[R,B]=0$ on $U$, and $Rp=0$;
2. $\ell\cap U=\emptyset$, and the quasisymmetry generator is $K=\pm R$ on all of $U$;
3. every supplied torus $S_s$ is a torus of revolution about $\ell$;
4. $(M,N)=\pm(1,0)$, the angular defect $h$ of §1 vanishes, and at constant pressure $\lambda$ is constant on each
   torus.

This covers every rank of the transverse Hessian of the primitive, flat labels, resonance on any set of tori,
closed field lines and constant pressure.

**Theorem B (resonant branch, no circle assumed).** In the same setting, without assuming that $\Gamma$ is a circle,
the following are equivalent: (i) $M\iota=N$ on some open interval of tori; (ii) $G\equiv0$ on $U$; (iii)
$M\iota=N$ on every torus; (iv) $dF\wedge dG\equiv0$ on $U$. If they hold, then $B=c\,\nabla\phi$ about one line,
$\Gamma$ is a circle about it and all conclusions of Theorem A hold.

**Corollary C (the analytic form of Question 1).** In the setting above, with no assumption on $\Gamma$: the axis is
a circle and one rotation group preserves $B$ and every supplied torus. Proof: Theorem B, or else circularity from
[X162 links 2–11](../X162/REVIEW.md#L17) (with [X164](../X164/REVIEW.md) for constant pressure) followed by
Theorem A. Links 12–13 of X162 are not used. If some field line of $U$ is not closed, links 7–11 are not used
either (§5.2).

**Corollary E (filling near the axis, tori anywhere).** Let $B$ be a real-analytic nowhere vanishing equilibrium on
a connected open set $U'$ that contains a filling $U$ as in the setting above. Then $[R,B]=0$ on $U'$ for the
rotation $R$ of Corollary C, and every compact embedded exactly quasisymmetric torus in $U'$ with constant pressure
on it, of any helicity and with no foliation assumed, is a torus of revolution about the same line. Proof:
Corollary C on $U$, the identity theorem for $[R,B]$, then Corollary D; in the azimuthal branch $B=c\,\nabla\phi$
on $U'$ and every compact invariant torus is a union of circles about the line.

**Corollary D (one torus in a symmetric field).** Let $B$ be a real-analytic equilibrium on a connected open set
$U'$, nowhere zero, with $[R,B]=0$ for a rotation field $R$ and with $dF\wedge dG\not\equiv0$. Let $S\subset U'$
be a compact embedded invariant torus on which $p$ is constant and the strength is a nonconstant function of a
primitive Boozer phase, with generator $K$. No foliation is assumed. Then $S$ is a torus of revolution about the
axis of $R$. If the field lines on $S$ are dense, or if $\{dF\wedge dG\ne0\}\cap S$ is dense in $S$ and
$B\cdot K\ne0$, then $K=\pm R$ on $S$.

So a real-analytic axisymmetric field with two independent invariants $F,G$ carries no exactly quasisymmetric torus
other than tori of revolution. This removes the "non-symmetric choice of tori" from
[Question 2](../../OPEN_QUESTIONS.md#L33) for such fields, one torus at a time.

## 1. Inputs and four short identities

**Input 1** ([5a3f3149](../../knowledge/graph/5a3f3149.md); [X162 REVIEW](../X162/REVIEW.md#L17) link 1 for the
action on the regular tori, link 2 for the free smooth extension through the axis and positive curvature; for
constant pressure [X164](../X164/REVIEW.md)). There is a smooth vector field $K$ on
$U$, nowhere zero, generating a free action of $\mathbb R/2\pi\mathbb Z$ on $U$, tangent to every $S_s$, with
$$
 [K,B]=0,\qquad \operatorname{div}K=0,\qquad KF=0,
$$
and with $A=B\cdot K$ and $a$ constant on each torus, where $B\times K=a\,\nabla s$ on $U\setminus\Gamma$. On $S_s$,
$a=0$ iff $K\parallel B$ iff $M\iota=N$. In the marking, $K=N\partial_{\vartheta_B}+M\partial_{\varphi_B}$. The
curvature of $\Gamma$ is positive everywhere.

**Input 2** ([b018fce0](../../knowledge/graph/b018fce0.md)). If $a=0$ on a connected open interval of tori, then on
that interval $B=c\,\nabla\phi$ for the azimuth $\phi$ about one fixed line and a constant $c\ne0$, and each of
those tori is a torus of revolution about that line.

Nothing else is taken from outside. In particular no part of [X154](../X154/REVIEW.md), [X155](../X155/REVIEW.md),
[M180](../M180/REVIEW.md), [22ddbfcd](../../knowledge/graph/22ddbfcd.md) or
[6102a54e](../../knowledge/graph/6102a54e.md) is used. Positive curvature in Input 1 is used only in Theorem B; for
a circle it is evident.

Write $\eta=(B\times K)^\flat=\iota_K\iota_B\Omega$, a smooth one-form on $U$ with $\eta=a\,ds$ off $\Gamma$.

**(D1) The axis.** Expanding $(B\times K)\times B$ gives
$$
 FK=AB+\eta^\sharp\times B\quad\text{on }U, \tag{1.0}
$$
so $A$ and $a$ never vanish together. The flow of $K$ preserves each $S_s$, hence $\Gamma$. As $K\ne0$, $\Gamma$ is
one $K$-orbit and $K\parallel B$ on $\Gamma$. So $\eta=0$ and $A\ne0$ on $\Gamma$, and $F$ and $A$ are constant on
$\Gamma$ because $KF=KA=0$.
Also $dp=0$ on $\Gamma$: a straight segment through a point of $\Gamma$ meets every small torus on both sides of the
point, so $p$ takes equal values on both sides arbitrarily close to it, and its derivative along the segment
vanishes. Hence $\nabla_BB=\nabla(p+F/2)$ gives
$$
 \nabla F=2Fk\,\mathbf n\ne0\quad\text{on }\Gamma, \tag{1.1}
$$
with $k>0$ the curvature and $\mathbf n$ the principal normal.

**(D2) Cartan.** From $B\times(J\times B)=B\times\nabla p$ we get $J=(B\times\nabla p)/F+\lambda B$. Since
$K\cdot\nabla p=0$,
$J\times K=(A/F)\nabla p+\lambda\,B\times K$. With $d\alpha=\iota_J\Omega$,
$$
 \mathcal L_K\alpha=d(\alpha(K))+\iota_K\iota_J\Omega=dA+\frac AF\,dp+\lambda\,\eta . \tag{1.2}
$$

**(D3) The defect.** Let $\Phi_t$ be the flow of $K$ and $\langle\omega\rangle=(2\pi)^{-1}\int_0^{2\pi}\Phi_t^*\omega\,dt$.
Then $\langle\mathcal L_K\alpha\rangle=(2\pi)^{-1}(\Phi_{2\pi}^*\alpha-\alpha)=0$. The forms $dA$, $dp$, $\eta$ and
the function $F$ are $K$-invariant ($\mathcal L_K\eta=\iota_K\iota_{[K,B]}\Omega+\iota_K\iota_B\mathcal L_K\Omega=0$).
Averaging (1.2) and subtracting,
$$
 dA+\frac AF\,dp+\bar\lambda\,\eta=0,\qquad \mathcal L_K\alpha=-h\,\eta,\qquad
 h=\bar\lambda-\lambda,\quad \bar\lambda=\langle\lambda\rangle. \tag{1.3}
$$
$h$ is smooth on $U$ and $\langle h\rangle=0$. Since $[K,B]=0$, for every Killing field $R$
$$
 (\mathcal L_{K-R}\,g)(B,\cdot)=(\mathcal L_Kg)(B,\cdot)=\mathcal L_K\alpha=-h\,\eta . \tag{1.4}
$$

**(D4) Transport.** On the open set $\{a\ne0\}$ write $dp=f\,\eta$, $dA=D_0\,\eta$ with $f,D_0$ constant on tori.
Then $B\times\nabla p=f(AB-FK)$ and (1.3) give $J=-fK-(D_0+h)B$, and $\operatorname{div}J=0$ gives
$Bh=0$ there. On the interior of $\{a=0\}$, a union of tori, $\eta=0$ and (1.3) reads $A'+(A/F)p'=0$ in the
label; $F$ takes two values on each torus and $A\ne0$, so $p'=A'=0$. Then $J=\lambda B$, $B\lambda=0$ by
divergence, $K\lambda=0$ because $K\parallel B$, and $h=0$ there. The two open sets are dense together, so
$$
 Bh=0 \quad\text{on }U. \tag{1.5}
$$
Hence $h$ is constant on the field line $\Gamma$, which is also a $K$-orbit, so $h=\langle h\rangle=0$ on
$\Gamma$.

## 2. The resonant branch: proof of Theorem B

(i)⇒(ii). On such an interval $B=(F/A)K$ by (1.0), so $G=BF=(F/A)\,KF=0$ on an open set. $G$ is analytic and $U$
is connected.

(ii)⇒(iii). If $a\ne0$ on some $S_s$, then $B$ and $K$ span its tangent planes and $BF=KF=0$, so $F$ is constant on
$S_s$, against the hypothesis.

(iii)⇒(i) and (ii)⇒(iv) are trivial.

(iv)⇒(ii). By (1.1) and Input 1, $dF\ne0$ on a neighbourhood $T$ of $\Gamma$, which we take to be a solid torus
$\Gamma\cup\bigcup_{s<s_0}S_s$. Let $\gamma$ be a field line on a torus $S_s\subset T$ and $\varphi(t)=F(\gamma(t))$,
so $\varphi'=G\circ\gamma$. Near any point of $T$, $F$ is a coordinate and $dG\wedge dF=0$, so $G=g(F)$ with $g$
analytic. If $\varphi'(t_0)=0$, then $g(\varphi(t_0))=0$ and, by uniqueness for $\varphi'=g(\varphi)$, $\varphi$ is
constant near $t_0$. So $\{\varphi'=0\}$ is open and closed: $\varphi$ is constant or strictly monotone. The flow of
$B$ on the compact torus $S_s$ preserves the area form $\nu_s$ ($\Omega=ds\wedge\nu_s$, $\operatorname{div}B=0$,
$Bs=0$). By Poincaré recurrence almost every point of $S_s$ returns arbitrarily close to itself at arbitrarily large
times, which a strictly monotone $\varphi$ forbids. So $G=0$ almost everywhere on $S_s$, hence on $S_s$, hence on
$T$, hence on $U$.

**Conclusion.** Under (iii), Input 2 on the whole interval $(0,s_*)$ gives $B=c\,\nabla\phi$ on $U\setminus\Gamma$
about a line $\ell'$, with all $S_s$ tori of revolution about $\ell'$. Then $\Gamma=\bigcap_s\overline{V_s}$
($V_s$ the solid inside $S_s$) is invariant under these rotations, so it is a circle about $\ell'$ or lies in
$\ell'$; it is a closed curve, so it is a circle. Let $R'$ be the rotation generator about $\ell'$ and $\varrho$ the
distance to $\ell'$. Then $B=cR'/\varrho^2$, $[R',B]=0$, $F=c^2/\varrho^2$ is unbounded near $\ell'$ so
$\ell'\cap U=\emptyset$, and $K=(A/F)B=(A/c)R'$. The least period $2\pi$ of both fields gives $K=\pm R'$. A
$K$-orbit on $S_s$ is a circle coaxial with $\Gamma$, so its linking number with $\Gamma$ is zero. This number is
$N$, because the orbit has class $N[\text{meridian}]+M[\text{longitude}]$. So $N=0$ and $M=\pm1$. Finally $J=0$,
$dp=0$ and $h=0$. $\square$

## 3. Lemma F: formal rotation at a circular axis

**Lemma F.** In the setting of §0 with $B$ only smooth, let $\Gamma$ be a circle and orient $R$ as below. Then
$K-R$ and $h$ are flat on $\Gamma$.

This is [X154 item 1](../X154/circle.md), proved again here from (1.4), (1.5) and Input 1 alone, with a shorter
ending. It uses no analyticity.

**Normalization.** Scale lengths so that $\Gamma$ has radius one, and scale $B$ so that $F=1$ on $\Gamma$. By (D1),
$K$ is tangent to $\Gamma$ with constant length and least period $2\pi$, so $K=\pm R$ on $\Gamma$; orient $\ell$ so
that $K=R$ on $\Gamma$. Replace $B$ by $-B$ if necessary (this keeps $p$, $K$ and all hypotheses) so that $B=R$ on
$\Gamma$. Use cylindrical coordinates $(\rho,\phi,y)$ about $\ell$, $R=\partial_\phi$, $x=\rho-1$,
$\Gamma=\{x=y=0\}$, and physical components in the frame $(e_\rho,e_\phi,e_y)$, $e_\rho\times e_\phi=e_y$.
$O_j$ means: vanishing with all transverse derivatives of order below $j$ on $\Gamma$. A lower index $j$ on a
function denotes its homogeneous part of degree $j$ in $(x,y)$, with coefficients depending on $\phi$. Put
$$
 W=K-R=u\,e_\rho+b\,e_\phi+Z\,e_y,\qquad B=B_\phi\,(s\,e_\rho+e_\phi-q\,e_y),
$$
so $B_\phi=1$, $s=q=0$ on $\Gamma$, $W=O_1$, $\eta=O_1$ and $h=O_1$ by (D1), (D4). (In this section $s$ is this
ratio, not the label.) Write $s_1=a x+\beta y$, $q_1=c x+a' y$ with coefficients depending on $\phi$.
$\operatorname{div}B=0$ on $\Gamma$ reads $\partial_xB_\rho+\partial_\phi B_\phi+\partial_yB_y=0$ with $B_\phi\equiv1$
there, so $a'=a$. (In this section $a,c$ are these coefficients.) Further $B\times R=B_\phi\rho\,(q\,e_\rho+s\,e_y)$,
so
$$
 \eta_\rho=q_1+O_2,\quad \eta_y=s_1+O_2\ \ (\text{if }W=O_2),\qquad \rho\,\eta_\phi=\eta(R)=-\eta(W). \tag{3.1}
$$

**The equations.** With $S_{\rho\phi}=b_x-b/\rho+u_\phi/\rho$, $S_{\phi y}=b_y+Z_\phi/\rho$, $S_{\rho y}=u_y+Z_x$
(subscripts $x,y,\phi$ on $u,b,Z$ are partial derivatives), the three components of (1.4) are
$$
\begin{aligned}
 S_{\rho\phi}&=T_1:=q\,S_{\rho y}-2s\,u_x-h\,\eta_\rho/B_\phi,\\
 S_{\phi y}&=T_2:=-s\,S_{\rho y}+2q\,Z_y-h\,\eta_y/B_\phi,
\end{aligned}\tag{F1}
$$
$$
 2(b_\phi+u)/\rho=-s\,S_{\rho\phi}+q\,S_{\phi y}-h\,\eta_\phi/B_\phi. \tag{F2}
$$
Eliminating $b$ from (F1) by $\partial_y\partial_x(b/\rho)=\partial_x\partial_y(b/\rho)$:
$$
 \partial_\phi\big(Z_x-u_y-2Z/\rho\big)=\rho^2\big\{\partial_x(T_2/\rho)-\partial_y(T_1/\rho)\big\}. \tag{F3}
$$
Also $\operatorname{div}W=u_x+u/\rho+b_\phi/\rho+Z_y=0$ and, by (1.5), $s\,h_x+h_\phi/\rho-q\,h_y=0$.

**Induction.** Claim $H(m)$, $m\ge1$: $W=O_m$ and $h=O_{\max(m-1,1)}$. $H(1)$ holds. Assume $H(m)$.

*Step 1.* $T_1,T_2=O_m$: each term is a product of an $O_1$ factor with an $O_{m-1}$ factor, and
$h\eta=O_{\max(m-1,1)}O_1$. Degree $m-1$ of (F1) is $\partial_xb_m=\partial_yb_m=0$, so $b_m=0$.

*Step 2.* In (F2) the right side is $O_{m+1}$: $S_{\rho\phi}=T_1$ and $S_{\phi y}=T_2$ are $O_m$, and
$\eta_\phi=O_{m+1}$ by (3.1). Degree $m$ gives $u_m=-\partial_\phi b_m=0$.

*Step 3.* Degree $m-1$ of $\operatorname{div}W=0$ is $\partial_yZ_m=0$. So $W_m=f(\phi)\,x^m e_y$.

*Step 4, zero mean.* Along the flow of $K$, $\dot x=u$, $\dot\phi=1+b/\rho$, $\dot y=Z$. For initial data at
distance $\varepsilon$ from $\Gamma$ and $0\le t\le2\pi$: $x=x_0+O(\varepsilon^{m+1})$,
$\phi=\phi_0+t+O(\varepsilon^{m+1})$, and $y(2\pi)-y(0)=2\pi\langle f\rangle x_0^m+O(\varepsilon^{m+1})$. The flow
has period $2\pi$, so $\langle f\rangle=0$.

*Step 5, the transport identity.* Degree $m-1$ of (F3). On the left, $m f'x^{m-1}$. On the right only the degree $m$
parts of $T_1,T_2$ enter. Since $u_m=0$ and $\partial_yZ_m=0$, they are $q_1\,mfx^{m-1}-P q_1$ and
$-s_1\,mfx^{m-1}-P s_1$, where $P=h_{m-1}$ for $m\ge2$ and $P=0$ for $m=1$ (for $m\ge2$ use (3.1) with $W=O_2$).
With $\mathcal L=s_1\partial_x-q_1\partial_y$ and $\partial_xs_1=\partial_yq_1=a$,
$$
 m\,f'x^{m-1}=-m f\big\{(m+1)a\,x^{m-1}+(m-1)\beta\,x^{m-2}y\big\}-\mathcal LP . \tag{F4}
$$

*Step 6, $m=1$.* (F4) is $f'=-2a(\phi)f$. A solution is zero or has a strict sign, and $\langle f\rangle=0$. So
$f=0$, $W=O_2$, and $H(2)$ holds.

*Step 7, $m\ge2$.* Now $[R,B]=-[W,B]=O_2$, because $W=O_2$ and $B$ is tangent to $\Gamma$. So the first jet of $B$
on $\Gamma$ is rotation invariant: $a,\beta,c$ are constants, and $\mathcal L$ commutes with $\partial_\phi$.
Degree $m-1$ of the transport equation is $(\partial_\phi+\mathcal L)P=0$. Also $\langle P\rangle_\phi=0$: the
$K$-orbit of a point at distance $\varepsilon$ stays within $O(\varepsilon^2)$ of its $R$-orbit, so
$0=\langle h\rangle=\langle P\rangle_\phi+O(\varepsilon^m)$.
Apply $\partial_\phi+\mathcal L$ to (F4); the term $\mathcal LP$ drops out. On the Fourier mode $e^{ik\phi}$,
$k\ne0$, with $l=ik$ and coefficient $\hat f$:
$$
 \hat f\,(l+\mathcal L)\big\{(l+(m+1)a)x^{m-1}+(m-1)\beta x^{m-2}y\big\}
 =\hat f\,\big\{c_0x^{m-1}+c_1x^{m-2}y+c_2x^{m-3}y^2\big\}=0, \tag{F5}
$$
$$
 c_0=(l+(m+1)a)(l+(m-1)a)-(m-1)\beta c,\quad c_1=2(m-1)\beta\,(l+(m-1)a),\quad c_2=(m-1)(m-2)\beta^2 .
$$
If $\beta\ne0$ and $m\ge3$, $c_2\ne0$. If $\beta\ne0$ and $m=2$, $c_1=2\beta(ik+a)\ne0$. If $\beta=0$,
$c_0=(ik+(m+1)a)(ik+(m-1)a)\ne0$. So $\hat f=0$ for every $k\ne0$, and $f=0$ by Step 4. Then (F4) gives
$\mathcal LP=0$, the transport equation gives $\partial_\phi P=0$, and $P=\langle P\rangle_\phi=0$. This is
$H(m+1)$. $\square$

**Exact check.** [checks/check_formal.py](checks/check_formal.py) rebuilds (F1), (F2) and the divergence from the
Lie derivative of $\operatorname{diag}(1,\rho^2,1)$ with unspecified functions, verifies (F3) as an identity,
extracts (F4) for $m=1,\dots,8$ and verifies (F5) with its three coefficients for $m=2,\dots,8$.
[Output](checks/check_formal.txt): 23 identities, PASS.
[checks/check_generic.py](checks/check_generic.py) repeats the extraction of (F4) for $m=1,\dots,6$ with one
further generic homogeneous term in every series (background, $W$, $h$, $\eta$, and the first-order part of
$B\times W$ for $m=1$) and confirms that none of them reaches degree $m-1$ of (F3) and that all lower degrees
vanish. [Output](checks/check_generic.txt): 12 identities, PASS.
[checks/check_system.py](checks/check_system.py) uses no reduction at all: for $m=2,\dots,5$ it writes every
monomial coefficient of the three rows of (1.4), of $\operatorname{div}W=0$ and of $Bh=0$ in the relevant degrees
as one linear system in all coefficients of $W_m,W_{m+1},h_{m-1},h_m$ on a mode $e^{ik\phi}$, and verifies by exact
row reduction over $\mathbb Q(i)$ that every solution has $W_m=0$ and $h_{m-1}=0$; for $m=1$ it verifies Steps 1–3.
This is at sample parameters (three random rational triples $(a,\beta,c)$ and the loci $\beta=0$, $a=0$,
$a=\beta=0$, $a=\beta=c=0$, $c=0$; $k=1,2,3,-1$), so it supports the hand proof and does not replace it.
[Output](checks/check_system.txt): PASS. For general $m$ the two computations behind (F4) and (F5)
are the one-line expansions
$\partial_x(s_1x^{m-1})+\partial_y(q_1x^{m-1})=(m+1)a\,x^{m-1}+(m-1)\beta\,x^{m-2}y$ and
$\mathcal Lx^{m-1}=(m-1)x^{m-2}s_1$, $\mathcal L(x^{m-2}y)=(m-2)x^{m-3}y\,s_1-x^{m-2}q_1$.

## 4. Proof of Theorem A

If $G\equiv0$, Theorem B gives everything, with $\ell'=\ell$ because $\Gamma$ is a circle about both lines. Assume
$G\not\equiv0$. By Theorem B, $a$ vanishes on no open interval, so the tori with $a\ne0$ are dense in $U$, and
$dF\wedge dG\not\equiv0$.

**Step 1, the field.** By Lemma F, $W=K-R$ is flat on $\Gamma$. Hence $V:=[R,B]=-[W,B]$ is flat on $\Gamma$. $V$ is
real analytic on the connected set $U$, because $R$ and $B$ are. So $V\equiv0$. Then $\mathcal L_RJ=0$, so
$d(Rp)=\mathcal L_R(J\times B)^\flat=0$ and $Rp$ is constant; its integral over the closed $R$-orbit $\Gamma$ is
zero, so $Rp=0$.

**Step 2, a dense set where two invariants are independent.** $RF=(\mathcal L_Rg)(B,B)+2g([R,B],B)=0$ and
$RG=B(RF)+[R,B]F=0$. Likewise $KF=0$ and $KG=B(KF)+[K,B]F=0$. The two-form $dF\wedge dG$ has analytic
coefficients and is not identically zero, so $D=\{dF\wedge dG\ne0\}$ is open and dense in $U$. On $D$ both $K$ and
$R$ lie in the line $\ker dF\cap\ker dG$. So $K\times R=0$ on $D$, hence on $U$.

**Step 3, $K=\pm R$.** As $K\ne0$, $R=\chi K$ with $\chi=R\cdot K/|K|^2$ smooth on $U$. From
$\operatorname{div}R=\operatorname{div}K=0$, $K\chi=0$. If $\chi$ vanished at a point, $R$ would vanish on the
whole closed $K$-orbit through it, which would then lie in the line $\ell$. So $\chi\ne0$ and $\ell\cap U=\emptyset$.
Every $K$-orbit is an $R$-orbit, a circle about $\ell$, and on it $R=\chi K$ with $\chi$ constant. Both fields have
least period $2\pi$ on it, so $|\chi|=1$. $U$ is connected, so $K=\pm R$ on $U$ (with the orientation of §3, $K=R$).

**Step 4, the tori and the helicity.** $R=\pm K$ is tangent to each compact $S_s$, so each $S_s$ is invariant under
the rotations about $\ell$. A $K$-orbit on $S_s$ is a circle coaxial with $\Gamma$ and distinct from it, so it does
not link $\Gamma$; as in §2, $N=0$ and $M=\pm1$.

**Step 5, the defect and the current.** $\mathcal L_K\alpha=\pm\mathcal L_R\alpha=\pm g([R,B],\cdot)=0$, so
$h\eta=0$ and $h=0$ on the dense set $\{a\ne0\}$, hence on $U$. At constant pressure $J=\lambda B$,
$B\lambda=0$ by divergence and $K\lambda=-Kh=0$; where $a\ne0$, $B$ and $K$ span the torus, so $\lambda$ is constant
on it, and by density and continuity on every torus. $\square$

**Proof of Corollary D.** $RF=RG=0$ as in Step 2. On $S$ the generator $K$ is tangent and has no zero, $KF=0$ and
$[K,B]=0$ as fields on $S$, so $KG=K(B(F|_S))=0$ on $S$. Let $Z=\{dF\wedge dG=0\}$, a proper analytic subset of
$U'$.

*On $S\setminus Z$.* $K\in\ker dF\cap\ker dG=\operatorname{span}R$, so $R$ is tangent to $S$ there.

*On the interior $S_0$ of $S\cap Z$ in $S$.* The points of $S_0$ on the axis of $R$ are nowhere dense in $S_0$,
and $R=0$ is trivially tangent there. Near a point of $S_0$ off the axis, $F$ and $G$ are functions of
$(\rho,z)$ and $Z=\pi^{-1}(C)$, where $\pi$ is the projection to the $(\rho,z)$ half-plane and $C$ is the zero
set of an analytic function of two variables that is not identically zero. $C$ consists of analytic arcs and
isolated points, with isolated singular points. The preimage of a point is an arc of an $R$-orbit, which contains no
open piece of the surface $S_0$. So a dense set of points of $S_0$ lies over regular arcs of $C$. Near such a point
$\pi^{-1}(C)$ is a smooth surface containing the surface $S_0$, so the two coincide locally and $R$ is tangent to
$S$ there.

The two sets are dense in $S$ together, so $R$ is tangent to $S$ everywhere. $S$ is compact, so it is invariant
under the rotations. $R$ has no zero on $S$: at a point of $S$ on the axis the tangent plane would be perpendicular
to the axis and $B$ would be a rotation-invariant vector in it, so $B=0$.

*The generator.* If the lines on $S$ are dense: $R|_S$ commutes with $B/F$, which has constant components in the
Boozer angles, so the components of $R|_S$ are constant along dense lines, hence constant. $RF=0$ and the
nonconstant dependence of $F$ on $M\vartheta_B-N\varphi_B$ alone give $R=\chi K$ with $\chi$ constant, and the
least periods give $\chi=\pm1$. If instead $S\setminus Z$ is dense in $S$, then $R=\chi K$ on $S$ with $\chi$
continuous. $A=B\cdot K$ is constant on $S$ (the covariant Boozer form has constant coefficients) and $B\cdot R$ is
constant on $R$-orbits, which are the $K$-orbits. If $A\ne0$, $\chi=B\cdot R/A$ is constant on each orbit and the
two least periods $2\pi$ give $|\chi|=1$. $\square$

**Scope of Corollary D.**

- *$B\cdot K=0$ on $S$.* Then $K\parallel R$ still holds when $S\setminus Z$ is dense, the lines on $S$ are closed
  meridians, and $K=\pm R$ can fail: the contravariant Boozer form depends on the normal density of the chosen
  label near $S$, and for a density that is not rotation invariant the toroidal Boozer angle is a nonlinear function
  of the geometric one, so $K=R/g$ with $g$ a nonconstant function of the toroidal angle. With a rotation-invariant
  density $K=\pm R$.
- *$dF\wedge dG\equiv0$.* For the azimuthal field the conclusion holds for a different reason (every invariant
  torus is a union of circles). In general the hypothesis looks necessary (**heuristic**, no example checked): on a
  band of closed lines of an axisymmetric field whose strength is constant on its flux surfaces, a non-symmetric
  union of closed lines across the band would be a resonant quasisymmetric torus.

## 5. What analyticity gives toward circularity

Theorem A needs the circle. The circle itself comes from X162 links 2–11, and the finite calculation at level six in
the definite case is a statement about Taylor coefficients on the axis, which analyticity does not change. What
analyticity does change is the list of cases. Each item below is a CLAIM with its proof. The largest effect is
§5.2: the transport cases disappear unless every field line closes. None of the items shortens the level-six
test with zero remainder.

**5.1 The resonant branch needs no circle.** Theorem B. In particular zeros of $a$ are never an interval unless the
field is azimuthal, and the smooth proof's propagation across resonant bands
([22ddbfcd](../../knowledge/graph/22ddbfcd.md), X155) has no analytic counterpart to prove.

**5.2 The defect is all or nothing, and the transport cases need every line closed.** If $h\not\equiv0$, then
every field line in $U$ is closed and the transform is one rational constant.

*Proof.* On a torus with $a\ne0$ and dense lines, $h$ is constant by (1.5) and has zero mean on $K$-orbits, so
$h=0$ there. If $h\ne0$ at a point, then on a whole interval of tori the lines are closed, the transform is
constant on it, and the analytic return map continues the closing of lines to every torus
([M180 Lemma 3.2](../M180/proof.md#L163), whose proof uses only analyticity of the flow). $\square$

Consequences.

(a) **If one field line of $U$ is not closed, then $h\equiv0$**, so the smooth potential $r_h$ (the zero-mean
solution of $Kr_h=-h$) and the remainder $H=w\,r_h$ of the overview's §4 vanish identically. In the table of
[X162 step 3](../X162/proof.md) only the last row ("four, later or none") can occur, with no transported term at
all. Circularity then needs [X162 links 2–6](../X162/REVIEW.md#L17) only, closure included. Links
7–11 (cubic-first X152, quadratic-first X159, linear-first X160, X161, X165 and the optional X158) are not needed.
In the overview's page table this is group 4 except X87's zeros.md and poles.md, which X151 (link 6) cites: about
77 of the 82 pages. The quartic extension [X151 quartic.md](../X151/quartic.md) of group 3 also drops, two pages.

(b) Group 4 is needed for an analytic field only if every field line of $U$ closes and
$\iota-N=w$ is one constant in $\mathbb Z\cup\tfrac12\mathbb Z\cup\tfrac13\mathbb Z$, $w\ne0$ (the
denominators allowed in degrees one to three). In the smooth theorem the same cases arise from a rational plateau
near the axis only.

(c) **In ranks zero and one, $h\equiv0$.** On the quotient of a tube by the free action of $K$, a smooth disk with
centre $o$, the field $Y=B/F$ projects to the Hamiltonian field $Y_Q$ of $\Psi$ for the area form induced by
$\iota_K(F\Omega)$, and the tori project to closed curves around $o$. On a torus with $a\ne0$ write
$\alpha|_S=I\,d\vartheta_B+G_c\,d\varphi_B$ and $w=M\iota-N$. Then
$Y=(\iota\partial_{\vartheta_B}+\partial_{\varphi_B})/(\iota I+G_c)$, $A=NI+MG_c$, and the coordinate
$M\vartheta_B-N\varphi_B$ on the projected curve advances at the rate $Mw/(A+wI)$. So the projected curve is a
closed orbit of $Y_Q$ of period
$$
 T_Q=\frac{2\pi\,|A+wI|}{|M|\,|w|},
$$
with $A$ and $I$ bounded near the axis. At rank at most one the linearization $L$ of $Y_Q$ at $o$ is nilpotent
(trace zero by area preservation, determinant zero by the rank), and then $T_Q\to\infty$ at the axis: if orbits
shrinking to $o$ had bounded periods, rescale them to unit size; the rescaled fields converge to
$\zeta\mapsto L\zeta$, whose only periodic solutions are rest points, so a subsequence of the rescaled closed
curves would converge uniformly to one point at distance one from the origin while encircling the origin. By the
formula for $T_Q$, $w\to0$ at the axis. A constant transform would then have $M\iota=N$, the resonant branch,
where $h=0$ as well.

So the flatness estimates for $h$ and $r_h$ at singular ranks in
[a2d18233](../../knowledge/graph/a2d18233.md) are replaced by $h=r_h=0$, and the slice estimate of
[X157 constant.md §2](../X157/constant.md#L176) loses its error terms $\rho\,dH$. I did not rewrite X156 or X157
with this simplification; the saving there is bookkeeping, not structure.

**5.3 Near a nondegenerate axis the action is analytic.** Let $\mathbf b$ be the binormal of $\Gamma$ and $\Psi$ a
local primitive of the closed form $\eta$. If $\operatorname{Hess}\Psi(\mathbf b,\mathbf b)\ne0$ at one point of
$\Gamma$ (in particular whenever the transverse Hessian is definite), then $dF\wedge dG\ne0$ on $\Gamma$, and $K$,
$A$, $\eta$, $\Psi$ and $h$ are real analytic near $\Gamma$.

*Proof.* From (1.0) and $KF=0$: $A\,G=-\eta(B\times\nabla F)$ on $U$. Differentiate on
$\Gamma$, where $\eta=0$, $G=0$ and $B\times\nabla F=2F^{3/2}k\,\mathbf b$ by (1.1):
$A\,dG=-2F^{3/2}k\operatorname{Hess}\Psi(\mathbf b,\cdot)$, while $dF=2Fk\,\mathbf n^\flat$. So $dF\wedge dG\ne0$
there iff $\operatorname{Hess}\Psi(\mathbf b,\mathbf b)\ne0$; by $K$-invariance this holds on all of $\Gamma$ or
nowhere. Then $X=\nabla F\times\nabla G$ is analytic and nonvanishing near $\Gamma$, and $K=\chi X$ with
$X\chi=0$ (both are divergence free). The orbits of $X$ are the $K$-orbits, closed curves crossing an analytic
transverse disk once, so their $X$-period $T$ is the first-return time, analytic by the implicit function theorem
for the analytic flow of $X$. Hence $K=\pm(T/2\pi)X$ is analytic. $A=B\cdot K$, $\eta$, the average $\bar\lambda$
over the analytic flow, and $h$ follow. $\square$

Consequences. (a) In the definite case the remainder $H$ of the overview's §4 is analytic: it is zero or has a
first nonzero Taylor term, and the "flat remainder" alternative of X151/X153 is empty. (b) The condition is exactly
the nondegeneracy condition of [X154 continuation.md](../X154/continuation.md), which thus reads "$F$ and $G$ are
independent on the axis". (c) Under it, Lemma F gives $K=R$ near $\Gamma$ at once, since $K-R$ is analytic there.

**5.4 The primitive is never flat.** If $\eta$ is flat on $\Gamma$, then $G\equiv0$ (the resonant branch).
Equivalently, outside the azimuthal case the primitive has finite order on the axis.

*Proof.* Near $\Gamma$, $A\ne0$ and $K/A=Y+E$ with $Y=B/F$ and $E=(\nabla\Psi\times B)/(AF)$ flat on $\Gamma$. Let
$\Sigma$ be an analytic disk transverse to $\Gamma$ at $x_0$. The first-return map of $K/A$ on $\Sigma$ is the
identity. The Taylor series at $x_0$ of a first-return map is determined by the Taylor series of the field along
the closed orbit, so the first-return map $P$ of $Y$, which is that of $B$ and is analytic, has $P-\mathrm{id}$
flat at $x_0$. So $P=\mathrm{id}$ near $x_0$: every field line near $\Gamma$ closes after one turn. For $x$ near
$x_0$ the closed $B$-line and the closed $K$-orbit through $x$ differ by $O(|x-x_0|^j)$ for every $j$, while both
stay at distance at least $c|x-x_0|$ from $\Gamma$. So they are homotopic in $U\setminus\Gamma$ and have the same
class on their torus. If $a\ne0$ on that torus, $B$ and $K$ are transverse on it and all crossings of the two
closed curves have the same sign, so their intersection number is not zero; but homologous curves on a torus have
intersection number zero. So $a=0$ on all small tori, and Theorem B applies. $\square$

Consequence: the flat-primitive branches of the smooth proof (X154 flat.md and its five supports, the flat case in
X162 link 3) concern only the azimuthal field when $B$ is analytic.

**5.5 The primitive is not flat along any curve through the axis.** Let $D_K$ be the quotient of a tube by the
action of $K$, a smooth disk with centre $o$, and $Y_Q$ the projection of $Y=B/F$ as in §5.2(c);
$|Y_Q|\le C|\eta|$. Let $c:[0,\epsilon)\to D_K$ be a smooth curve with $c(0)=o$, $c'(0)\ne0$. If
$|Y_Q(c(t))|=O(t^j)$ for every $j$, then $G\equiv0$ (the resonant branch). §5.4 is the special case of a field
$\eta$ flat on $\Gamma$, with a proof that avoids the inequality used here.

*Proof.* Let $\Sigma$ be an analytic disk transverse to $\Gamma$ at $x_0$, identified with $D_K$ by the projection,
and $P$ the analytic first-return map of $B$ on $\Sigma$.

(1) *$P-\mathrm{id}$ is flat along $c$.* With $E$ as in §5.4, $Y=K/A-E$. The fields $K/A$ and $E$ commute
($[K,Y]=0$ and $A$ is constant on tori), and $K/A$ projects to zero, so $-E$ projects to $Y_Q$ and the flow of $Y$
covers the flow of $Y_Q$. So the projection of the $Y$-orbit of
$z\in\Sigma$ is the $Y_Q$-orbit of its projection, and $P(z)$ is the point of $\Sigma$ over
$\Phi^{Y_Q}_{\tau(z)}(z)$ for a bounded return time $\tau(z)$. If $L$ is a Lipschitz constant of $Y_Q$,
$$
 |\Phi^{Y_Q}_\tau(z)-z|\le |Y_Q(z)|\,(e^{L\tau}-1)/L . \tag{5.1}
$$
Hence $|P(c(t))-c(t)|=O(t^j)$ for every $j$.

(2) *A curve of fixed points.* $|P(z)-z|^2$ is real analytic. If $x_0$ were an isolated zero, the Łojasiewicz
inequality would give $|P(z)-z|\ge c_1|z-x_0|^m$ near $x_0$, against (1) and $|c(t)-x_0|\ge c_2t$. So the analytic
set of fixed points of $P$ has positive dimension at $x_0$ and contains an analytic arc ending at $x_0$ (curve
selection).

(3) *An interval of tori with integer transform.* Along the arc the label takes every value in some $(0,s_1)$. A
torus containing a fixed point of $P$ carries a line that closes after one toroidal turn; then all its lines do, in
one class (the lines are straight in the Boozer angles). So $\iota$ is an integer on $(0,s_1)$, hence a constant by
continuity, and $w=M\iota-N$ is a constant integer there.

(4) *$w=0$.* If $w\ne0$, the projected tori are closed orbits of $Y_Q$ around $o$ of period
$T_Q=2\pi|A+wI|/(|M||w|)\le T_0$ (§5.2(c)). By (5.1) with $\tau\le T_0$ the whole orbit through $c(t)$ lies in a
ball about $c(t)$ whose radius is $O(t^j)$ for every $j$, so for small $t$ it does not encircle $o$. Contradiction.
So $M\iota=N$ on $(0,s_1)$ and Theorem B(i) applies. $\square$

Consequence: **for analytic fields the "flat residual minimum" of rank one is empty.** At rank one the primitive
splits near the centre of the disk as a nondegenerate square in one coordinate plus a function $m$ of the other,
and $m$ is the primitive along the smooth curve $\{H_x=0\}$ through the centre, in the notation of
[X157 constant.md §2](../X157/constant.md#L176) ($H$ there is the primitive, $H_{xx}\ne0$). Along that curve
$dH=m'\,dy$, and $|Y_Q|$ is comparable to $|dH|$. If $m$ were flat, §5.5 would give $G\equiv0$, the azimuthal
field, where the primitive is constant and the rank is zero. So at rank one $m$ has finite order. The same applies
to any branch of the smooth proof defined by infinite-order vanishing of $d\Psi$ along a curve through the axis.

This removes a case from the statements, not pages from the proof: X157's slice argument does not split on the
order of the minimum ([its referee](../X157/REVIEW.md#L107): "Neither an order of the residual minimum nor
monotonicity of angular advance is used"). I read X157's set-up in constant.md §§1–2 and the referee's summary, not
the whole lane.

**5.6 What is untouched.** Ranks zero and one at finite order (X156, X157). In the definite case: the ten
level-six rows and the quartic case (overview group 3) always, and transport in degrees one to three (group 4) when
every line closes. I found no argument, analytic or otherwise, that removes the level-six algebra, and no soft
argument against a nonzero defect on a field with all lines closed: at the level of the forms $(B,B^\flat,\Omega)$
such a defect is consistent ([M180 REVIEW, "Rational band"](../M180/REVIEW.md#L57)), so flatness of the metric
must enter.

**5.7 Length.** Rough count in the overview's 11-point pages, by source bytes. Smooth theorem: 246. Analytic, all
lines closed: $246-46+5\approx205$. Analytic, some line not closed: a further $77+2$ less, about $126$. I checked
by a text search that the files of link 6 (X151, X153) cite none of X152, X159, X160, X161, X165, X158 apart from
one "compare" in quartic.md; they cite X87. I did not re-read those proofs for hidden dependence.

## 6. Source map

| Step | Uses | Replaces in the smooth proof |
|---|---|---|
| (D1)–(D4) | Input 1; force balance; Cartan's formula | restated from [X162 proof step 1](../X162/proof.md), [a2d18233](../../knowledge/graph/a2d18233.md) |
| Theorem B | Input 1, Input 2, identity theorem, Poincaré recurrence | Q5 §3b with propagation §5c; M180 proof §4 (rank one) |
| Lemma F | (1.4), (1.5), Input 1, periodicity of $K$ | same content as [X154 item 1](../X154/circle.md); new ending (F5) |
| Theorem A, Step 1 | Lemma F, identity theorem | X154 items 2–7 (continuation.md, rank_one.md, flat*.md, zero_hessian.md), about 40 pages |
| Theorem A, Steps 2–4 | Theorem B (iv), analyticity of $F,G$ | X155 §§5–6, Q5 §§5c–d, [22ddbfcd](../../knowledge/graph/22ddbfcd.md), [6102a54e](../../knowledge/graph/6102a54e.md) |
| Circularity, some line not closed | [X162 links 2–6](../X162/REVIEW.md#L17) and §5.2(a) | links 7–11 (overview group 4) are not needed |
| Circularity, all lines closed | [X162 links 2–11](../X162/REVIEW.md#L17), unchanged | nothing |
