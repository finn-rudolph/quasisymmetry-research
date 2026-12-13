# A real-analytic filled equilibrium with an angular shell is rotational

Evidence level of everything here: **CLAIM** (complete written proof, internally checked, not refereed). The proof
uses three accepted results as black boxes: the angular action [5a3f3149], the resonant band [b018fce0] and the
angular filling theorem [9bf982ee].

## 0. Statement

**Setting.** $U\subset\mathbb R^3$ is a connected open set, $B$ is a real-analytic vector field on $U$ with $B\ne0$,
$\operatorname{div}B=0$, $J=\operatorname{curl}B$ and $J\times B=\nabla p$. (Then $p$ is real-analytic.) $\Gamma\subset U$
is an embedded closed field line. A smooth function $s$ on $U\setminus\Gamma$ with $B(s)=0$ and $ds\ne0$ has as levels
compact embedded tori $S_s$, $0<s<s_*$, which are nested, fill $U\setminus\Gamma$ and shrink to $\Gamma$; $p$ is constant
on each. Write $V_s=\Gamma\cup\bigcup_{\sigma<s}S_\sigma$ (an open solid torus) and $\bar V_s=V_s\cup S_s$ (compact for
$s<s_*$). The foliation is only assumed smooth, and $s$ may be degenerate at $\Gamma$.

**Shell.** For some $0<s_1<s_2<s_*$ and one primitive $(M,N)$, every $S_s$ with $s_1<s<s_2$ has nonconstant
$|B|=b_s(M\vartheta_B-N\varphi_B)$ in the joint Boozer angles of [X145 §1](../X145/surface.md#L17).

**Theorem A.** In this setting there is a line $\ell$ such that the rotation field $R$ about $\ell$ satisfies
$[R,B]=0$ on all of $U$. On the shell the generator of the quasisymmetry is $\pm R$, so the shell tori are tori of
revolution.

There is no exceptional case. In particular Question 2.a has the answer "no" for every real-analytic filled
equilibrium, with any pressure and any current, including all linear force-free fillings
$\operatorname{curl}B=\lambda_0B$.

**Notation.** $F=|B|^2$, $\alpha=B^\flat$, $\Omega$ the Euclidean volume, $\tilde B=B/F$ with flow $\Phi_\tau$ (complete,
because every point lies on a compact invariant torus or on $\Gamma$). $\alpha(\tilde B)=1$. For a family of invariant
tori with label $t$ write $\Omega=dt\wedge\nu$ and $\mu=\iota_B\nu$ restricted to a leaf. If $p$ is constant on the
leaf $S$, then $J$ is tangent to $S$ and $\alpha|_S,\mu$ are closed with $\alpha\wedge\mu=F\nu\neq0$; the Boozer angles
are the angles in which both have constant coefficients, and $\tilde B$ is a constant vector field in them
($\alpha(\tilde B)=1$, $\mu(\tilde B)=0$). A tangent field $Y$ on $S$ has constant Boozer components iff $\alpha(Y)$
and $\mu(Y)$ are constant.

Put $\tilde F_0=F$, $\tilde F_{k+1}=\tilde B(\tilde F_k)$. The **waveform** of $x$ is the function
$\mathcal W_x(\tau)=F(\Phi_\tau x)$; it is real-analytic in $\tau\in\mathbb R$ with Taylor coefficients
$\tilde F_k(x)/k!$ at $0$. Let $\mathcal D_x=\operatorname{span}\{d\tilde F_k(x):k\ge0\}\subset T_x^*U$,
$r(x)=\dim\mathcal D_x$, and where $r=2$ let $N_x=\ker\mathcal D_x$ (a line). With $F_k=B^k(F)$ one has
$\operatorname{span}\{dF_k\}=\mathcal D$, because $F_k$ is a polynomial in $\tilde F_0,\dots,\tilde F_k$ with leading
term $F^k\tilde F_k$. Put
$$
X_{ij}=\nabla\tilde F_i\times\nabla\tilde F_j,\qquad a_{ij}=B\cdot X_{ij},\qquad
\beta_{ij}=\iota_{X_{ij}}\iota_B\Omega .
$$
$Z_1=\{r\le1\}=\{X_{ij}=0\ \forall i,j\}$ and $Z_\parallel=\{\tilde F_k=0\ \forall k\ge1\}$ (the points whose waveform
is constant) are analytic subsets of $U$, invariant under $\Phi_\tau$. Where $r=2$, $N\parallel B$ iff the point is
in $Z_\parallel$.

## 1. The shell

By [5a3f3149] the shell $\Sigma=\bigcup_{s_1<s<s_2}S_s$ carries a smooth vector field $K$, tangent to the tori, generating
a free action of least period $2\pi$, with $[K,B]=0$, $\operatorname{div}K=0$, $K(F)=0$, and
$$
A=\alpha(K),\qquad \iota_K\iota_B\Omega=w_s\,ds \tag{1.1}
$$
with $A$ and $w_s$ constant on each torus. $w_s=0$ iff $K\parallel B$ on $S_s$ iff $M\iota=N$ there. Since $K(F)=0$
and $[K,B]=0$,
$$
[K,\tilde B]=0,\qquad K(\tilde F_k)=0\ \ (k\ge0),\qquad K(p)=0 . \tag{1.2}
$$
So $K\in\ker\mathcal D$ on $\Sigma$, hence $r\le2$ on $\Sigma$. In Boozer angles $F=f_s(\chi)$, $\chi=M\vartheta_B-N\varphi_B$,
and $\tilde B(\chi)=c(s)$ is constant on $S_s$, with $c(s)=0$ iff $w_s=0$. Thus on the shell
$$
\mathcal W_x(\tau)=f_s(\chi(x)+c(s)\tau). \tag{1.3}
$$

**Resonant band.** If $w_s=0$ on an open subinterval of $(s_1,s_2)$, then $B=c\nabla\phi$ about a fixed line there by
[b018fce0], so $[R,B]=0$ on an open set, hence on $U$ by the identity theorem. *From now on $w_s\ne0$ on a dense open
subset of $(s_1,s_2)$.* Fix $s_b$ in it. By (1.3) the waveform of every point of $S_{s_b}$ is periodic and nonconstant,
so $Z_\parallel\ne U$.

## 2. Waveforms on a smooth equilibrium

This section uses no analyticity of $B$ in space. It uses that $\tau\mapsto\Phi_\tau x$ and its first variation
are analytic in $\tau$, which holds for every smooth equilibrium by [6102a54e]: then $F(\phi_tx)=|\partial_t\phi_tx|^2$
and $d_x(F\circ\phi_t)$ are analytic in the magnetic time $t$, and so are $\tau=\int_0^tF(\phi_{t'}x)\,dt'$ and its
first variation in $x$. Where the rank $r$ is used on a neighbourhood of a torus (Lemma 2.4, Proposition 2.5) it is
assumed to be at most two there.

**Lemma 2.1 (invariance).** $\Phi_\tau^*\mathcal D_{\Phi_\tau x}=\mathcal D_x$ for all $x,\tau$. Hence $r$ is constant
on field lines, $\{r\ge k\}$ is open and invariant, $N$ is $\Phi_\tau$-invariant on $\{r=2\}$, and for
$v\in\ker\mathcal D_x$ the first variation of the whole waveform vanishes: $d_x(\tilde F_k\circ\Phi_\tau)(v)=0$ for all
$k,\tau$. If $r\le2$ on an open invariant set, then $\{r=2\}$ is open in it and $N$ is a smooth line field there.

*Proof.* $\omega(\tau)=d_x(F\circ\Phi_\tau)$ is an analytic curve in the three-dimensional space $T_x^*U$ with Taylor
coefficients $d\tilde F_k(x)/k!$ at $0$. So it lies in $\mathcal D_x$ near $0$, hence for all $\tau$, with all its
$\tau$-derivatives $\Phi_\tau^*d\tilde F_k=d_x(\tilde F_k\circ\Phi_\tau)$. This gives
$\Phi_\tau^*\mathcal D_{\Phi_\tau x}\subseteq\mathcal D_x$; apply it at $\Phi_\tau x$ with $-\tau$. $\square$

The flow $\phi_t$ of $B$ preserves $\mathcal D$ and $N$ as well: the same proof with $F_k=B^k(F)$ and the magnetic
time, since $\operatorname{span}\{dF_k\}=\mathcal D$. (Then $d_x\tau(t,x)$ vanishes on $\ker\mathcal D_x$, where
$\phi_t(x)=\Phi_{\tau(t,x)}(x)$, so the two flows move $N$ in the same way.)

**Lemma 2.2 (irrational tori).** Let every field line of $S_s$ be dense in $S_s$. Then $r$ is constant on $S_s$;
$Z_\parallel\cap S_s$ is empty or $S_s$; and if $r=2$ on $S_s$ the set $\{x\in S_s:N_x\subset T_xS_s\}$ is empty or $S_s$.

*Proof.* $\{r\ge k\}$ is open and invariant, so if it meets $S_s$ it contains a dense line of every point. The other two
sets are closed in $S_s$ and invariant. $\square$

**Lemma 2.3 (tangent implies Boozer).** Let $S=S_s$ have dense lines, $r=2$ on $S$, $N$ tangent to $S$ and
$S\not\subset Z_\parallel$. Then $F|_S=f(M'\vartheta_B-N'\varphi_B)$ with coprime $(M',N')$ and nonconstant $f$.

*Proof.* By Lemma 2.2, $N\nparallel B$ on $S$. Let $K_1$ be the section of $N$ with $\mu(K_1)=1$. $N$ and $S$ are
invariant, so $[\tilde B,K_1]=cK_1$, and $0=d\mu(\tilde B,K_1)=\tilde B\mu(K_1)-K_1\mu(\tilde B)-\mu([\tilde B,K_1])=-c$.
Then $0=d\alpha(\tilde B,K_1)=\tilde B(\alpha(K_1))-K_1(1)$, so $\alpha(K_1)$ is constant on lines, hence on $S$.
So $K_1$ has constant Boozer components and $K_1(F)=0$. $F$ is nonconstant on $S$ (else $S\subset Z_\parallel$), so the
direction of $K_1$ is rational. $\square$

**Lemma 2.4 (no transverse irrational torus).** Let $0<s_0\le s_*$ and suppose $r\le2$ on $V_{s_0}$. There is no
$s\in(0,s_0)$ such that $S_s$ has dense lines, $r=2$ on $S_s$ and $N$ is transverse to $S_s$.

*Proof.* Let $\mathcal T$ be the set of $s\in(0,s_0)$ such that $r=2$ and $N\not\subset TS_s$ at every point of $S_s$. It
is open, because $r\le2$ on $V_{s_0}$ makes $\{r=2\}$ open.
On $\bigcup_{s\in\mathcal T}S_s$ let $N_s$ be the section of $N$ with $ds(N_s)=1$. The flow of $B$ preserves $N$ and $s$,
so $[B,N_s]=0$; and $N_s(\tilde F_k)=0$. Thus $\exp(\sigma N_s)$ maps $S_s$ onto $S_{s+\sigma}$, conjugates the field-line
flows with their markings, and preserves every $\tilde F_k$. So on each component $(a,b)$ of $\mathcal T$ the
transform $\iota$ is constant and the sets $(\tilde F_i,\tilde F_j)(S_s)\subset\mathbb R^2$ do not depend on $s$.

Suppose a component $(a,b)$ of $\mathcal T$ has irrational $\iota$. Choose $s'\in(a,b)$, $x\in S_{s'}$ and $i,j$ with
$d\tilde F_i\wedge d\tilde F_j\ne0$ at $x$. Since $N_x\not\subset T_xS_{s'}$, the map $(\tilde F_i,\tilde F_j)|_{S_{s'}}$
is a local diffeomorphism at $x$. Let $O\ne\emptyset$ be an open set in its image. Then
$O\subset(\tilde F_i,\tilde F_j)(S_s)$ for all $s\in(a,b)$.

If $a>0$: by compactness $O\subset(\tilde F_i,\tilde F_j)(S_a)$. By Sard some point of $O$ is a regular value of
$(\tilde F_i,\tilde F_j)|_{S_a}$, and it is attained at some $y\in S_a$. There $r=2$ and $N_y\not\subset T_yS_a$.
$\iota(a)$ is the same irrational number by continuity, so by Lemma 2.2 $a\in\mathcal T$, a contradiction.

If $a=0$: the tori shrink to $\Gamma$, so $O\subset(\tilde F_i,\tilde F_j)(\Gamma)$, the image of a smooth closed
curve, which has measure zero. Contradiction. $\square$

**Proposition 2.5 (smooth core criterion).** Let $(B,p)$ be a smooth equilibrium with the filling of §0, and
$0<s_0\le s_*$. Suppose on $V_{s_0}$: (i) $r\le2$, that is $\det(\nabla F_i,\nabla F_j,\nabla F_k)=0$ for all $i,j,k$;
(ii) the $s$ with irrational $\iota(s)$ are dense in $(0,s_0)$; (iii) no torus $S_s$, $0<s<s_0$, lies in
$Z_1\cup Z_\parallel$. Then every $S_s$, $0<s<s_0$, is angular quasisymmetric with nonconstant strength, and one
rotation preserves $B$ on $V_{s_0}$.

*Proof.* Let $S_s$ be irrational, $s<s_0$. By (iii) and Lemma 2.2, $r=2$ on $S_s$ and $S_s\cap Z_\parallel=\emptyset$.
By Lemmas 2.2 and 2.4, $N$ is tangent to $S_s$; by Lemma 2.3, $S_s$ is angular quasisymmetric with some primitive
helicity. Let $S_r$ be rational, $r<s_0$. $F$ is nonconstant on $S_r$: if it were constant, then $\tilde F_k=0$
($k\ge1$) on $S_r$ and $S_r\subset Z_\parallel$. So some nonzero Boozer–Fourier coefficient $\hat F_k(r)$, $k\ne0$, is
nonzero, and stays nonzero for nearby $s$ (Boozer angles depend smoothly on $s$ at fixed marking). All nearby
irrational tori therefore have the one helicity on the line $\mathbb Rk$; their coefficients off that line vanish,
hence so do those of $S_r$ by density. So all tori are angular quasisymmetric with nonconstant strength, and
[9bf982ee] applies to $V_{s_0}$. $\square$

## 3. What analyticity adds

**Lemma 3.1 (identities).** On all of $U$, for all $i,j,k$:
$$
\det(\nabla\tilde F_i,\nabla\tilde F_j,\nabla\tilde F_k)=0,\qquad dp(X_{ij})=0,\qquad
a_{ij}\,d\beta_{ij}-da_{ij}\wedge\beta_{ij}=0. \tag{E}
$$

*Proof.* Each left side is real-analytic on the connected set $U$, so it suffices to check it on the shell. The first
two hold by (1.2). For the third, at shell points with $X_{ij}\ne0$ we have $X_{ij}=gK$ with a smooth $g$, so by (1.1)
$a_{ij}=gA$, $\beta_{ij}=g\,w_sds$ and
$a\,d\beta-da\wedge\beta=gA\,dg\wedge w_sds-(A\,dg+g\,dA)\wedge g\,w_sds=-g^2w_s\,dA\wedge ds=0$. Shell points with
$X_{ij}=0$ are limits of such points or lie in an open set where $X_{ij}\equiv0$. $\square$

So $r\le2$ on $U$. The third identity is the analytic form of "$A$ is a flux function": where $a_{ij}\neq0$ it says
that $\eta=\beta_{ij}/a_{ij}$, which depends only on the line $N$ and equals $w_sds/A$ on the shell, is closed.

**Lemma 3.2 (dichotomy).** Either (I) the set of $s$ with $\iota(s)$ irrational is dense in $(0,s_*)$, or (II)
$\iota\equiv p_0/q_0$ is a rational constant on $(0,s_*)$ and every field line in $U$ is closed.

*Proof.* If (I) fails, $\iota$ is rational on an interval, hence constant $p_0/q_0$ there. Let $E$ be the set of $s$
near which $\iota\equiv p_0/q_0$; it is open. Let $a\in\bar E\cap(0,s_*)$ and $x\in S_a$. The line through $x$ is closed:
by continuity $\iota(a)=p_0/q_0$, and on a regular torus the lines are the level curves of a primitive of the closed
nonvanishing form $\mu$, so they are all closed or all dense. On a small analytic disk $D$ through $x$ transverse to $B$ the return map $P_x$
after the time in which that line closes is analytic near $x$, and $P_x=\mathrm{id}$ on $D\cap\bigcup_{s\in E}S_s$,
which has interior in $D$ because $ds|_{TD}\neq0$. So $P_x=\mathrm{id}$ near $x$, the tori near $S_a$ carry closed
lines of the same class, and $a\in E$. Hence $E=(0,s_*)$. $\square$

**Lemma 3.3 (finiteness).** Let $Z\subsetneq U$ be an analytic subset and $C\subset U$ compact. Let $\{S_t\}$ be
pairwise disjoint compact connected topological surfaces. Only finitely many of the $S_t$ with $S_t\subset C$ are
contained in $Z$.

*Proof.* Cover $C$ by finitely many open balls $\mathbb B$ with $\bar{\mathbb B}\subset U$. $Z$ has empty interior, and
$Z\cap\mathbb B$ is a relatively compact
semianalytic set of dimension at most two, so it is a finite disjoint union of connected analytic submanifolds
(strata) satisfying the frontier condition (Łojasiewicz). If $S_t\subset Z$ meets $\mathbb B$, then $S_t\cap\mathbb B$
is a surface, so it is not contained in the strata of dimension $\le1$, and it meets a two-dimensional stratum $R$.
By the frontier condition no other stratum accumulates at a point of $R$, so near each point of $R\cap S_t$ we have
$S_t\subset R$, and $R\cap S_t$ is open in $R$ by invariance of domain. It is closed in $R$, so $R\subset S_t$. Disjoint
surfaces use different strata. $\square$

**Lemma 3.4 (analytic tori tangent to $N$).** Let $m$ be a real-analytic function on an open $W\subset U$ with
$B(m)=0$, $dm(X_{ij})=0$ for all $i,j$ and $dp\wedge dm=0$. Let $S'\subset W$ be a compact torus which is a component
of a regular level of $m$, with $S'\not\subset Z_1\cup Z_\parallel$. Then $F|_{S'}=f(M'\vartheta_B-N'\varphi_B)$ with
coprime $(M',N')$ and nonconstant $f$, in the Boozer angles of the foliation by levels of $m$.

*Proof.* $S'$ is a connected analytic surface and $p$ is constant on it. Near $S'$, $p=P(m)$ with $P$ analytic, so
$J\times B=P'(m)\nabla m$ and $J$ is tangent to the levels of $m$ (where $P'\ne0$ directly, where $P'\equiv0$ because
$J\parallel B$, and at an isolated zero of $P'$ by continuity). So $\alpha|_{S'}$ and $\mu$ are closed and the Boozer
angles of $S'$ are analytic coordinates.
$G=S'\setminus(Z_1\cup Z_\parallel)$ is open and dense in $S'$. On $G$ the line $N$ is tangent to $S'$ and
$N\nparallel B$. Let $K_1$ be the section of $N$ over $G$ with $\mu(K_1)=1$. As in Lemma 2.3, $[\tilde B,K_1]=0$.
With $t=m$ and a local section $X=X_{ij}\ne0$ we get $\beta_{ij}=\iota_X\iota_B(dt\wedge\nu)=\mu(X)\,dt$ and
$A_1:=\alpha(K_1)=a_{ij}/\mu(X)$. Where $a_{ij}\ne0$, (E) gives $d(\mu(X)dt/a_{ij})=0$, that is $dA_1\wedge dt=0$. On
the interior of $\{a_{ij}=0\}$, $A_1=0$. These two sets are dense in the part of $W$ over $G$, so $dA_1\wedge dt=0$
there by continuity, and $A_1$ is constant on each component $C$ of $G$. On $C$ the field $K_1$ has constant Boozer
components $(a_C,b_C)$ and $K_1(F)=0$. The function $(a_C\partial_\vartheta+b_C\partial_\varphi)F$ is analytic on $S'$
and vanishes on $C$, hence on $S'$. $F$ is nonconstant on $S'$ because $S'\not\subset Z_\parallel$. So $(a_C,b_C)$ has
rational direction. $\square$

## 4. Rank one cannot occur

Suppose $r\le1$ on $U$ (and, as fixed in §1, $w_{s_b}\ne0$). Let $\phi$ be the waveform of a point of $S_{s_b}$:
periodic, nonconstant, with least period $T_\phi$.

**Lemma 4.1.** Every waveform is a translate of $\phi$. There is a real-analytic map
$\theta:U\to\mathbb R/T_\phi\mathbb Z$ with
$$
F=\phi(\theta),\qquad \tilde B(\theta)=1 . \tag{4.1}
$$

*Proof.* Let $U'$ be the set of $x$ whose waveform is a translate of $\phi$. It is closed, invariant and nonempty. Let
$x_0\in U'$ with $\mathcal W_{x_0}=\phi(\cdot+a_0)$. Choose $\tau$ with $\phi'(a_0+\tau)\ne0$ and put
$y_0=\Phi_\tau x_0$. Then $\tilde F_1(y_0)\neq0$, so $dF(y_0)\ne0$, and since $r\le1$ every $\tilde F_k$ is a function
$g_k(F)$ near $y_0$. For $y$ near $y_0$ there is a small $\sigma$ with $F(y)=F(\Phi_\sigma y_0)$, hence
$\tilde F_k(y)=\tilde F_k(\Phi_\sigma y_0)$ for all $k$ and $\mathcal W_y=\phi(\cdot+a_0+\tau+\sigma)$. So $U'$ is open,
and $U'=U$. The translation $\theta(x)$ is unique modulo $T_\phi$; it is analytic near $y_0$ by the implicit function
theorem applied to $F(y)=\phi(\theta)$, and everywhere by $\theta\circ\Phi_\tau=\theta+\tau$. $\square$

On the shell $K(\theta)=0$ by (1.2).

**4.2 Constant pressure.** Then $J=\lambda B$. Put $\gamma=\alpha-d\theta$, a real-analytic one-form on $U$. By (4.1)
$\gamma(B)=0$, and
$$
\mathcal L_{\tilde B}\gamma=\iota_{\tilde B}d\alpha+d(\alpha(\tilde B))-d(\tilde B\theta)=\lambda\,\iota_{\tilde B}\iota_B\Omega=0 .
$$
So the zero set of $\gamma$ is a union of field lines. Force balance gives $(B\cdot\nabla)B=\nabla F/2$, so the
curvature vector of a field line is
$$
\kappa=\frac{\nabla_\perp F}{2F}=\frac{\phi'(\theta)}{2\phi(\theta)}\nabla_\perp\theta=-\frac{\phi'(\theta)}{2\phi(\theta)}\,\gamma^\sharp . \tag{4.2}
$$
If $\gamma$ vanished at one point, it would vanish along that field line, which would be straight. But every field line
is complete, has speed $|B|\ge c>0$ and stays in a compact set. Hence **$\gamma$ has no zero in $U$.**

Now look at $\bar V=\bar V_{s_b}$. By (4.1), $\theta:\bar V\to\mathbb R/T_\phi\mathbb Z$ and its restriction to
$\partial\bar V=S_{s_b}$ are submersions, and $\Phi_\tau$ maps the level $\Sigma_\vartheta=\{\theta=\vartheta\}\cap\bar V$
onto $\Sigma_{\vartheta+\tau}$. So $\bar V$ is the mapping torus of $\Phi_{T_\phi}|_{\Sigma_0}$, where $\Sigma_0$ is a
compact surface with boundary on $S_{s_b}$. Let $\Delta$ be a component of $\Sigma_0$ and $k$ the number of components.
Then $\bar V$ is the mapping torus of $\Phi_{kT_\phi}|_\Delta$, so $\pi_1(\Delta)$ is a normal subgroup of
$\pi_1(\bar V)=\mathbb Z$ with quotient $\mathbb Z$. Hence $\pi_1(\Delta)=1$. The boundary of $\Delta$ is not empty,
because $\partial\bar V$ is the mapping torus of $\partial\Sigma_0$. So $\Delta$ is a closed disk.

On $\Delta$ we have $d\theta=0$, so $\alpha|_{T\Delta}=\gamma|_{T\Delta}$. It is nowhere zero: $\gamma\ne0$, $\gamma(B)=0$
and $B$ is transverse to $\Delta$. Let $Y$ be the vector field on $\Delta$ dual to $\alpha|_{T\Delta}$ in the induced
metric; $Y$ has no zero on the closed disk. The boundary circle $\partial\Delta\subset S_{s_b}$ is an orbit of $K$,
because $K$ is tangent to $S_{s_b}$ and $K(\theta)=0$. Along it $\langle Y,K\rangle=\alpha(K)=A(s_b)$ is constant by
(1.1). If $A(s_b)\ne0$, then $Y$ is homotopic to $\pm K$ through nonvanishing fields along $\partial\Delta$. If
$A(s_b)=0$, then $Y$ is a nonvanishing normal field along $\partial\Delta$. In both cases $Y$ has winding number
$\pm1$ along $\partial\Delta$, so $Y$ has a zero in $\Delta$. Contradiction.

**4.3 Nonconstant pressure.** Use Lemma 3.2.

*Case (II).* The $\tilde B$-period of a closed line on $S_s$ is $T(s)=\oint\alpha$. By (4.1) it lies in
$T_\phi\mathbb Z$, so it is constant on $(0,s_*)$. Join closed lines on $S_s$ and $S_{s'}$ by a cylinder
$(\epsilon,t)\mapsto\phi_t(c(\epsilon))$ of closed lines. Stokes with $d\alpha=\iota_J\Omega$ and
$\iota_J\Omega(\partial_\epsilon,B)=\partial_\epsilon\cdot(B\times J)=-P'(s)\,\partial_\epsilon s$ gives
$T(s')-T(s)=-\int P'(s)\,\mathcal T(\epsilon)\,ds$ with $\mathcal T>0$ the $B$-time period. Hence $P'\equiv0$ and $p$ is
constant. Contradiction.

*Case (I).* Let $S_s$ be irrational. $d\theta|_{S_s}$ is a closed form with $d\theta(\tilde B)=1$. Write it as
$a\,d\vartheta_B+b\,d\varphi_B+dg$ with constants $a,b$. Then $\tilde B(g)$ is a constant with zero mean, so $g$ is
constant on the dense lines, hence constant. The periods of $\theta$ lie in $T_\phi\mathbb Z$, so
$\theta=(T_\phi/2\pi)(m_1\vartheta_B+m_2\varphi_B)+\text{const}$ with integers $(m_1,m_2)\ne0$, and
$F|_{S_s}=\phi(\theta)$ is a nonconstant function of an integral phase. The integers are locally constant in $s$, and
$g$ depends continuously on $s$ modulo constants, so the same holds on the rational tori. Thus every $S_s$,
$0<s<s_*$, is angular quasisymmetric with nonconstant strength. By [5a3f3149] (constant strength on the core of an
angular filling) $F$ is constant on $\Gamma$. But $F(\Phi_\tau x)=\phi(\theta(x)+\tau)$ is nonconstant on $\Gamma$.
Contradiction. $\square$

So $r=2$ on the dense open set $U\setminus Z_1$, and $Z:=Z_1\cup Z_\parallel$ is a proper analytic subset of $U$.

## 5. Rank two

**5.1 Irrational tori dense (case (I)).** By Lemma 3.3 with $C=\bar V_{s_b}$ only finitely many $S_s$, $s<s_b$, lie in
$Z$. Choose $s_0$ below all of them. Then Proposition 2.5 applies on $V_{s_0}$ (its (i) is Lemma 3.1), and one rotation
preserves $B$ on $V_{s_0}$.

**5.2 Nonconstant pressure.** The tori $S_s$ with $P'(s)=0$ lie in the proper analytic set $\{dp=0\}$. By Lemma 3.3
choose $s_0$ such that for $0<s<s_0$ we have $P'(s)\ne0$ and $S_s\not\subset Z$. On $V_{s_0}\setminus\Gamma$ the function
$m=p$ satisfies the hypotheses of Lemma 3.4 (Lemma 3.1 gives $dp(X_{ij})=0$), and its regular levels are the $S_s$. So
every $S_s$, $0<s<s_0$, is angular quasisymmetric with nonconstant strength, and [9bf982ee] applies to $V_{s_0}$.
(The label $p$ instead of $s$ changes $\mu$ by a constant factor on each torus, so the Boozer angles are the same.
Lemma 3.4 gives each torus its own helicity; [9bf982ee] allows the phases to be supplied separately, and in any case
the helicity is locally constant by the Fourier argument in the proof of Proposition 2.5.)

**5.3 Constant pressure, all lines closed (case (II)).** $\iota\equiv p_0/q_0$ in lowest terms. If $Mp_0=Nq_0$ the whole
shell is resonant, which §1 settled. So $w_s\ne0$ on the whole shell.

*Circle action.* The lines on $S_s$ close with $\tilde B$-period $T(s)=\oint\alpha$. For constant pressure
$d\alpha=\lambda\iota_B\Omega$ vanishes on surfaces swept by field lines, so by Stokes $T$ is a constant. Hence
$\Phi_T=\mathrm{id}$ on $U$: $\Phi$ is an analytic action of $\mathbb R/T\mathbb Z$, free on $U\setminus\Gamma$, with
stabilizer $\mathbb Z_{q_0}$ on $\Gamma$. The orbit space $Q=U/S^1$ is an open topological disk; it is an analytic
surface off the point $o=\Gamma/S^1$, and near $o$ it is the quotient of an analytic disk $D_0$ transverse to $\Gamma$
by the return map $P$, an analytic map of order $q_0$ (analytically conjugate to a rotation). Each $S_s/S^1$ is a
Jordan curve $\gamma_s$ around $o$.

*A first integral.* Let $c_n(x)=\frac1T\int_0^T F(\Phi_\tau x)e^{-2\pi in\tau/T}d\tau$. These are analytic on $U$ and
$c_n\circ\Phi_a=e^{2\pi ina/T}c_n$. Let $m$ be a real invariant polynomial in finitely many $c_n,\bar c_n$. Then $m$ is
analytic on $U$, $B(m)=0$, and $dm(X_{ij})=0$ on $U$ by Lemma 2.1. By (1.2) $m$ is invariant under $K$ and $B$ on the
shell, which span the tori there, so $m$ is constant on each shell torus.
Some such $m$ is nonconstant on $U$. Otherwise, since invariant polynomials separate the orbits of a compact group,
for all $x,y$ and every $n_0$ the set of $a\in\mathbb R/T\mathbb Z$ with $c_n(y)=e^{2\pi ina/T}c_n(x)$ for $|n|\le n_0$
would be nonempty and compact; a common $a$ makes $\mathcal W_y$ a translate of $\mathcal W_x$; then every
$(\tilde F_i,\tilde F_j)(U)$ lies on a closed curve and $r\le1$, against §4. Fix a nonconstant $m$, and write $\bar m$
for the induced function on $Q$.

*An elliptic closed line.* Call a Jordan curve $C\subset Q$ *admissible* if $\bar m$ is constant on it; $D_C$ is the
closed disk it bounds. $C_0=\gamma_{s_b}$ is admissible. Given an admissible $C$ with $\bar m|_C=v$: $\bar m$ is not
constant on $D_C$ (else $m$ is constant on an open set), so it has an extreme value $v'\ne v$ on $D_C$, attained on a
compact set $E\subset\operatorname{int}D_C$ which is an analytic subset of $\operatorname{int}D_C$ (near $o$: of $D_0$,
$P$-invariant) of dimension at most one.

- If $E$ has an isolated point $o'$, stop.
- Otherwise $E$ is a finite graph: its non-manifold points are isolated, and at each point it has finitely many
  half-branches. At a point other than $o$ that number is even, because a real-analytic curve germ is a finite union
  of branches, each the injective analytic image of an open interval (Puiseux). The sum of the degrees of a finite
  graph is even, so the degree at $o$ is even too, and it is not zero if $o\in E$. A finite graph with all degrees
  at least two contains a cycle. So $E$ contains a Jordan curve $C'$, admissible, with
  $D_{C'}\subset\operatorname{int}D_C$ and value $v'\neq v$. Continue with $C'$.

The procedure stops. Indeed every curve $C_i$, $i\ge1$, it produces consists of critical points of $m$, so its preimage
lies in one connected component $Y_i$ of the analytic set $\operatorname{Crit}(m)\subset U$, on which $m$ is constant.
If $Y_i=Y_j$ with $i<j$, then $v_i=v_j$, so $j\ge i+2$, and the connected set $Y_i/S^1$ joins $C_i$ to $C_j$ and must
cross $C_{i+1}$, where $\bar m=v_{i+1}\ne v_i$. So the $Y_i$ are distinct. Only finitely many components of
$\operatorname{Crit}(m)$ meet the compact set $\bar V_{s_b}$.

So there is a point $o'$ in the interior of $Q_b=\bar V_{s_b}/S^1$ at which $\bar m$ has a strict local extremum.
Critical points of $m$ cannot accumulate at the orbit $\Gamma'$ over $o'$ (they would lie on a component of
$\operatorname{Crit}(m)$ through $\Gamma'$, where $m=\bar m(o')$). Hence, on a small disk about $o'$ (on $D_0$ if
$o'=o$), $\bar m$ has a strict extremum at the centre and no other critical point, and its levels are Jordan curves
around $o'$ shrinking to $o'$. Their preimages are nested compact tori $S'_t$, regular levels of the analytic first
integral $m$, filling a punctured solid-torus neighbourhood $V'$ of the closed field line $\Gamma'$ and shrinking to
it. The pressure is constant.

*Quasisymmetry around $\Gamma'$.* By Lemma 3.3 shrink $V'$ so that no $S'_t$ lies in $Z$. By Lemma 3.4 every $S'_t$ is
angular quasisymmetric with nonconstant strength, in the Boozer angles of the foliation by levels of $m$, which is
the smooth first integral required by [9bf982ee]. That theorem allows closed lines on every torus (a rational
plateau), constant pressure, and phases supplied separately. Applied to the filled tube $V'$ around $\Gamma'$ it
gives one rotation that preserves $B$ on $V'$.

## 6. End of the proof

By §1 either a rotation field satisfies $[R,B]=0$ on an open set, or $w_s\ne0$ on a dense set of shell tori. In the
second case $r\le2$ on $U$ (Lemma 3.1), $r\le1$ is impossible (§4), and for $r=2$ the three cases 5.1 (constant
pressure, irrational tori dense), 5.2 (nonconstant pressure) and 5.3 (constant pressure, closed lines) are exhaustive
by Lemma 3.2. Each gives a rotation field $R$ with $[R,B]=0$ on a nonempty open set. $[R,B]$ is real-analytic on the
connected set $U$, so $[R,B]=0$ on $U$.

On the shell, $R(F)=0$ (as $R$ is Killing and commutes with $B$) and $[R,B]=0$ give $R(\tilde F_k)=0$, so
$R\in N=\mathbb RK$ at the points with $r=2$, which are dense in the shell. Thus $R\wedge K=0$ on the shell and $R=gK$
with a smooth $g$; $\operatorname{div}R=0=\operatorname{div}K$ and $[R,B]=0=[K,B]$ give $K(g)=B(g)=0$, so $g$ is constant
on each torus with $w_s\neq0$, hence on every shell torus. Both fields have least period $2\pi$ on their orbits, so
$g=\pm1$ and $K=\pm R$ on the shell. $\blacksquare$

## 7. Checks

**Vacuum.** A vacuum field is harmonic, hence real-analytic. Theorem A gives $[R,B]=0$ and $K=\pm R$ on the shell. The
solid bounded by a shell torus is a solid of revolution disjoint from $\ell$; on it $B^\flat-c\,d\phi$ is exact and
harmonic with zero Neumann data for the right $c$, so $B=c\nabla\phi$ ([X164, Vacuum, direct ending](../X164/REVIEW.md#vacuum)).
Then $B(F)=0$ and the shell is resonant. This is the filled case of [ff4c5d30], obtained without Hopf's lemma, (N),
potential sections or waveforms on the axis. For vacuum fields rank one is also excluded directly, as in X140:
$F=\phi(\theta)$ attains its maximum in the interior and $F$ is subharmonic. The index argument of §4.2 is what
replaces this when there is current.

**Linear force-free fields.** $\operatorname{curl}B=\lambda_0B$ gives $\Delta B=-\lambda_0^2B$, so $B$ is real-analytic
and Theorem A applies with $p$ constant: cases 5.1 and 5.3, and §4.2 for rank one.

**The brief's hand checks.** Rank invariance: Lemma 2.1. Tangency all-or-nothing on irrational tori: Lemma 2.2.
$K=N/\omega(N,B)$ with constant Boozer components: Lemma 2.3 on irrational tori; on closed-line tori it needs (E)
(Lemma 3.4).

**The brief's stopping points.**

1. *Rational plateau at the core.* All lines close (Lemma 3.2). The weak symmetry is Boozer on every analytic torus
   tangent to $N$, because the flux-function property of $A$ continues analytically as identity (E). The given core
   tori are irrelevant at constant pressure; the proof replaces $\Gamma$ by an elliptic closed line $\Gamma'$ of an
   analytic first integral built from the waveform (§5.3).
2. *Transverse tori.* Impossible on irrational tori (Lemma 2.4): the conjugacy carries a two-parameter family of
   waveforms down to the axis, which has a one-parameter family.
3. *Degenerate loci.* A proper analytic set contains only finitely many of the nested tori (Lemma 3.3). A shell of rank
   one is impossible by the index argument of §4.2, which replaces Hopf's lemma and works with current.

## 8. Where real-analyticity in space is used

1. Lemma 3.1: the identity theorem carries $r\le2$, $dp(X_{ij})=0$ and (E) from the shell to the core. This is the
   seed step: it crosses flux surfaces.
2. Lemma 3.2: a rational plateau spreads to $U$.
3. Lemma 3.3 and the descent in §5.3: finiteness of exceptional tori, and of critical components.
4. Lemma 4.1 and §4.2: the phase $\theta$ and the form $\gamma$ exist on the whole enclosed solid.
5. §6: the identity theorem carries $[R,B]=0$ from a core tube to $U$. This is the extension step.

Section 2, including Proposition 2.5, is smooth.

## 9. Corollary: accumulating quasisymmetric tori (towards 2.b)

Evidence level: **CLAIM**, same status as Theorem A; the proof is the list of changes below.

**Theorem A′.** Let $(B,p)$ be a real-analytic filled equilibrium as in §0 (no shell is assumed), and suppose not all
field lines are closed (case (I) of Lemma 3.2). If infinitely many of the tori $S_s$, $0<s\le s'<s_*$, are angular
quasisymmetric with nonconstant strength, with any helicities, then one rotation field satisfies $[R,B]=0$ on $U$.
So a non-axisymmetric such equilibrium has only finitely many angular quasisymmetric tori in each compact sub-solid
$\bar V_{s'}$.

*Proof.* Let $S_{s_n}$ be the tori, $s_n\to a\in[0,s']$, with generators $K_n$ on $S_{s_n}$.

1. *Rank.* On one quasisymmetric torus $S$ the generator is tangent, commutes with $\tilde B|_S$ and annihilates
   $F|_S$, so it annihilates every $\tilde F_k|_S$. Hence at the points of $S$ all three-by-three minors of
   $(d\tilde F_k)$ vanish. A real-analytic function $g$ that vanishes on all $S_{s_n}$ vanishes on $U$: if $a>0$, on
   each short straight segment through a point near $S_a$ in the direction of $\nabla s$ the zeros of $g$ accumulate;
   if $a=0$, the same holds on every straight segment issuing from a point of $\Gamma$, because the segment leaves
   $V_{s_n}$ for large $n$. So $r\le2$ on $U$.
2. *Resonant tori.* If infinitely many $S_{s_n}$ are resonant, then $\tilde F_1=0$ on them, hence on $U$, so $F$ is
   constant on every field line, hence on every irrational torus, hence (density) on every torus. This contradicts
   the nonconstant strength. So some $S_{s_b}$ is non-resonant, and its waveforms are periodic and nonconstant.
3. *Rank one.* Lemma 4.1 uses only $r\le1$ and one periodic nonconstant waveform. §4.2 uses only the single torus
   $S_{s_b}$: $K_b$ is tangent to it, $K_b(\theta)=0$ on it and $\alpha(K_b)$ is constant on it. §4.3 uses no shell.
4. *Rank two.* §5.1 uses only $r\le2$ on $U$, Lemma 3.3 and Proposition 2.5. $\square$

**Closed lines.** When all field lines are closed the following cases also go through (CLAIM, in outline).

- *Infinitely many resonant tori.* Then $\tilde F_1=0$ on $U$, so $F$ is constant on every line. On a closed-line
  torus the lines are the level curves of the resonant phase, so every given torus near a resonant quasisymmetric
  torus $S_{s_n}$ on which $F$ is nonconstant is itself resonant angular quasisymmetric. That is an open resonant
  band, and [b018fce0] gives $B=c\nabla\phi$ there, hence on $U$.
- *Pressure gradient, infinitely many non-resonant tori.* The tori are pressure levels. With
  $D_{ij}=\det(\nabla p,B,X_{ij})$ the function $A_1=a_{ij}|\nabla p|^2/D_{ij}$ is the pairing $\alpha(K_1)$ of
  Lemma 3.4, and $dA_1\wedge dp$ has only mixed components. So the analytic form
  $D_{ij}\,d(a_{ij}|\nabla p|^2)\wedge dp-a_{ij}|\nabla p|^2\,dD_{ij}\wedge dp$ vanishes at every point of every
  quasisymmetric torus, hence on $U$, and replaces (E) in Lemma 3.4 and §5.2. Likewise $dp(X_{ij})=0$ on $U$.
- *Constant pressure, non-resonant tori accumulating at a regular torus $S_a\not\subset Z$.* All components of (E)
  are flat at $S_a$ in the normal direction (the tangency defect $ds(X_{ij})$ and the tangential derivative of
  $a_{ij}/\mu(X_{ij})$ vanish on every $S_{s_n}$), so (E) holds on $U$, and §5.3 applies with $C_0=S_{s_n}/S^1$.

**Not covered.** Constant pressure, all lines closed, non-resonant quasisymmetric tori accumulating only at the axis
or at a torus inside $Z$. The obstacle is real: on a closed-line torus the form $\mu$, and with it the Boozer angles
and the notion of angular quasisymmetry, depend on $|\nabla s|$ along the torus, so the first integral $m$ of §5.3
cannot replace the given label on a single torus.

## 10. Remarks

- Theorem A only uses $B$ on $V_{s_2}$, the shell and the solid it encloses. Real-analyticity is needed there only;
  the conclusion is then $[R,B]=0$ on $V_{s_2}$.
- **Theorem A with a smooth outer part.** Let $B$ be smooth on $U$ and real-analytic only on $V_{s_c}$ for some
  $s_c>s_1$ (the core and a thin inner part of the shell). The proof runs on $V_{s_c}$ and gives $[R,B]=0$ there. On
  the rest of the shell $K=\pm R$ by the smooth propagation theorem [22ddbfcd], so $[R,B]=0$ on $V_{s_2}$. Nothing
  follows outside $S_{s_2}$. So for the seed step analyticity is needed exactly on the solid between an elliptic
  closed line and the inner edge of the shell.
- The quasisymmetry found in §5.3 around $\Gamma'$ is relative to the foliation by levels of $m$, not to the given
  core tori. At constant pressure with closed lines the given core tori play no role in the proof.
- Identity (E) was checked in exact rational arithmetic at sample points on a Beltrami field with a translation
  symmetry (holds), on a symmetric divergence-free field that is not an equilibrium (rank condition holds, (E)
  fails) and on a Beltrami field without symmetry (both fail): [checks/check_E.txt](checks/check_E.txt). This tests
  the formula and its independence of the rank condition, not the theorem.

## 11. With a pressure gradient no interior foliation is needed

Evidence level: **CLAIM, in outline.** The steps are complete as far as I can see, but this section was written last
and has had one pass only. It cites one more standard fact (the separation property below).

**Theorem A‴.** Let $\bar V\subset\mathbb R^3$ be a compact solid torus and $B$ a real-analytic equilibrium on a
connected open neighbourhood $U$ of $\bar V$, with $B\ne0$ on $\bar V$, $B$ tangent to $\partial\bar V$ and $p$
nonconstant. Suppose a collar of $\partial\bar V$ in $\bar V$ is an angular shell: nested regular tori on which $p$ is
constant, each angular quasisymmetric with one primitive helicity and nonconstant strength. Nothing is assumed about
field lines or surfaces inside the collar. Then one rotation field satisfies $[R,B]=0$ on $U$.

*Proof.* Field lines in $\bar V$ are complete. Lemma 3.1 holds on $U$ with the same proof. Fix a shell torus $S_b$
with $w\neq0$ and $dp\ne0$ on it, and let $\bar V_b$ be the solid it bounds.

*Step 1: regular tori.* A compact connected component $\tau\subset\bar V_b$ of a regular level of $p$ is an invariant
torus (an orientable closed surface with the nonvanishing tangent field $B$), and bounds a compact invariant region
$W_\tau\subset\bar V_b$. $\operatorname{Crit}(p)\cap\bar V_b$ has finitely many connected components, $p$ is constant on
each, and none crosses a regular torus. Let $n(\tau)\ge1$ be the number of them inside $W_\tau$ (there is one, since
$p$ is not constant on $W_\tau$ and is constant on $\tau$). Choose $\tau_0$ with $n(\tau_0)$ minimal and let
$v_0=p(\tau_0)$. Every regular torus inside $W_{\tau_0}$ then encloses all critical components of
$\operatorname{int}W_{\tau_0}$; call their union $C_0$.

*Step 2: one nested family.* Let $v'\ne v_0$ be an extreme value of $p$ on $W_{\tau_0}$, say the maximum, attained on
$E\subset C_0$. Let $v_-<v'$ be the largest of $v_0$ and the critical values below $v'$. For $v\in(v_-,v')$ the level
$L_v=\{p=v\}\cap\operatorname{int}W_{\tau_0}$ is a nonempty compact regular surface, hence a finite union of regular
tori, nested because all enclose $C_0$. Between two of them there is no critical point, so $p$ would be constant
there. So $L_v$ is one torus $\tau_v$. The open set $\{p>v\}\cap\operatorname{int}W_{\tau_0}$ has boundary in $\tau_v$ and
does not reach $\tau_0$, so it equals $\operatorname{int}W_{\tau_v}$. Hence the $W_{\tau_v}$ decrease as $v\uparrow v'$,
and $\bigcap_vW_{\tau_v}=\{p=v'\}\cap W_{\tau_0}=E$.

*Step 3: $E$ is one closed field line.* $E$ is a compact, connected, invariant analytic set with empty interior. If
its two-dimensional part were nonempty, $E$ would separate $\mathbb R^3$ (the two-dimensional part of a compact
real-analytic set is a cycle modulo two, by the parity of the number of sheets along each one-dimensional stratum,
as in §5.3; Borel–Haefliger, Sullivan; then Alexander duality). A bounded
component of the complement lies inside every $\tau_v$, hence in $E$. So $E$ is one-dimensional. Through each of its
points it contains the orbit, and every local branch is invariant, so $E$ is a compact connected one-manifold: one
closed field line $\Gamma'$. The tori $\tau_v$, $v\uparrow v'$, are nested regular levels of $p$ that fill a punctured
neighbourhood of $\Gamma'$ and shrink to it. For $v$ near $v'$ the solid $W_{\tau_v}$ is a solid torus with core
$\Gamma'$: $W_{\tau_v}\setminus\Gamma'$ is a product $\tau_v\times[v,v')$, so $\tau_v$ is incompressible in the
complement of $\Gamma'$ in a tubular neighbourhood, hence isotopic there to the boundary of a smaller tube.

*Step 4: rank two.* If $r=2$ somewhere, Lemma 3.3 and Lemma 3.4 with $m=p$ make every $\tau_v$ with $v$ near $v'$
angular quasisymmetric with nonconstant strength, and [9bf982ee] applies around $\Gamma'$.

*Step 5: rank one.* Lemma 4.1 holds on the interior of $\bar V$ (connected, invariant, with complete field lines). If the transform of the $\tau_v$ is rational on an
interval, the argument of Lemma 3.2 closes all lines near $\Gamma'$; their periods lie in $T_\phi\mathbb Z$, so are
constant, against $dT=-\mathcal T\,dp$ on regular levels (§4.3). Otherwise irrational $\tau_v$ are dense, every
$\tau_v$ is angular quasisymmetric by the argument of §4.3, case (I), and $F$ would be constant on $\Gamma'$ by
[5a3f3149], against $F=\phi(\theta)$. $\square$

**Constant pressure, all lines closed, no interior foliation (CLAIM, in outline).** Let $B$ be real-analytic with
$J=\lambda B$ on a neighbourhood of the compact solid torus $\bar V$ bounded by a shell torus $S_b$ of an angular
collar with $w\ne0$, and suppose every field line in $\bar V$ is closed. Then one rotation preserves $B$. Nothing is
assumed about invariant tori inside the collar. Proof: by Epstein's theorem on periodic flows of compact
three-manifolds the periods are bounded and the orbits are the fibres of a Seifert fibration of $\bar V$, whose
orbit space $Q$ is a disk with at most one cone point. The $\tilde B$-period $\oint\alpha$ is locally constant on
regular fibres by Stokes, as in §5.3, so $\tilde B$ generates an analytic circle action. Lemma 3.1 holds. §4 uses
no interior tori at constant pressure: Lemma 4.1 needs a connected invariant set with complete lines, and §4.2 the
solid $\bar V$ and the single torus $S_b$. The first integral $m$, the descent in $Q$ from $C_0=S_b/S^1$, Lemma 3.3
with the tori $S'_t$, Lemma 3.4 and [9bf982ee] around $\Gamma'$ are as in §5.3.

**Still open without interior tori:** constant pressure with a field line that is not closed. The plane field
spanned by $B$ and $N$ is integrable on $U\setminus Z$ (the identity $\beta_{ij}\wedge d\beta_{ij}=0$ continues from the
collar), and $\eta=\beta_{ij}/a_{ij}$ is a closed form defining it, so $B$ has local analytic first integrals off an
analytic set. Whether the toral leaves of the collar continue to an elliptic closed line (through the singular
leaves in $Z$, for example separatrices of hyperbolic closed lines) is a question about singular analytic
foliations that I did not settle.
