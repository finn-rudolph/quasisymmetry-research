# Force-free uniqueness from $|\mathbf B|$ on one torus and the transform profile

**Evidence.** Theorems 1–3, Corollary 4: CLAIM, a complete internal proof, not refereed. The case-3
leading-order equations are checked exactly on two models of a different kind ([slab_xi.py](slab_xi.py),
[cyl_kernel.py](cyl_kernel.py); §7). Proposition 5 (§7.1) is exact computation to finite order. For all orders
(formally) it has a proof sketch, CLAIM; for convergence there are numerical growth data and a heuristic.

## 0. Statements

**Hypotheses.** $S\subset\mathbb R^3$ is a smooth embedded torus.

- **(H1)** $\mathbf B,\tilde{\mathbf B}$ are smooth (in Theorems 1–3 (a): real-analytic) nowhere-zero fields on a
  neighbourhood of $S$, with $\operatorname{div}=0$, $\operatorname{curl}\mathbf B=\lambda\mathbf B$ and
  $\operatorname{curl}\tilde{\mathbf B}=\tilde\lambda\tilde{\mathbf B}$.
- **(H2)** Collars. There is a smooth $x$ on a one-sided collar $0\le x<\delta$ of $S$ with $dx\ne0$, $S=\{x=0\}$,
  $\mathbf B\cdot\nabla x=0$ and compact level tori $S_c=\{x=c\}$. Likewise $\tilde x$ for $\tilde{\mathbf B}$ on
  the same side, with $S=\{\tilde x=0\}$ and $\tilde x>0$ where $x>0$. Everything below is one-sided; a two-sided
  collar is two applications.
- **(H3)** $\lambda=\Lambda(x)$ and $\tilde\lambda=\tilde\Lambda(\tilde x)$ for smooth functions of one variable.
  This is automatic if every torus of the collar is a limit of tori with dense lines (then $\mathbf B\cdot\nabla\lambda=0$
  makes $\lambda$ constant on each torus). That covers cases 2 and 3 always, and case 1 for analytic fields and
  whenever $\iota-\iota(S)$ is not flat.
- **(H4)** $|\mathbf B|=|\tilde{\mathbf B}|$ on $S$, as functions of the point.
- **(H5)** Same transform on $S$ with the same orientation: positively proportional asymptotic cycles (irrational),
  or the same oriented primitive closed-orbit class (rational).
- **(H6)** Same profile. Fix a basis $(a,b)$ of $H_1(S)$ with $a$ not the class of a closed line. With the fluxes
  $\psi,\chi$ (toroidal, through $a$-annuli; poloidal, through $b$-annuli) between $S$ and the torus through a
  point, normalised as in §1, there is one smooth $G$ with $\chi=G(\psi)$ and $\tilde\chi=G(\tilde\psi)$. That is,
  $\tilde\iota(\tilde\psi)=\iota(\tilde\psi)$ with $\iota=G'$.

Write $\iota_0=\iota(S)$. Case 2 and case 3: $\iota_0=n/m$ in lowest terms, and $\iota-\iota_0$ has exact order
$j$ in $x$ (equivalently in $\psi$), with $j=1$ in case 2 and $j\ge2$ in case 3. Put
$\iota(x)-\iota_0=\iota_jx^j+O(x^{j+1})$ and $\Lambda(x)=\sum_i\Lambda_ix^i$.

**Theorem 1 (cases 1 and 2).** Assume (H1)–(H6) and either $\iota_0$ irrational, or $\iota_0$ rational and
$\iota'(S)\ne0$.
- (a) In the analytic case $\mathbf B=\tilde{\mathbf B}$ on the connected common domain.
- (b) In the smooth case $\mathbf B-\tilde{\mathbf B}$ is flat on $S$.

**Theorem 2 (case 3).** Assume (H1)–(H6), $\iota_0$ rational and $j\ge2$. If $\mathbf B-\tilde{\mathbf B}$ is not
flat on $S$, let $k$ be its order. Then:
- $k\ge j$;
- $\Lambda_1=\dots=\Lambda_{j-2}=0\ne\Lambda_{j-1}$;
- one of the following holds, with $\bar q$ the positive function on the circle of closed lines of $S$ defined in
  §2 (A4):
  - **(E$_j$)** if $k=j$: there is a nonconstant smooth $W>0$ on that circle with $\langle W^{-1}\rangle=1$ and
    $$j\iota_j\,(1-W^{j+1})=\Lambda_{j-1}\,\bar q\,(1-W^{j-1});$$
  - **(E$_k$)** if $k\ge j+1$: $k(k+1)\,\iota_j=(j-1)\Lambda_{j-1}\,\bar q$ on an open arc of the circle (on the
    whole circle if the fields are analytic). In particular $\bar q$ is constant there.

All of these are conditions on $\mathbf B$ alone, and the same conditions hold for $\tilde{\mathbf B}$. So if the
data of $\mathbf B$ avoid (E$_j$) and every (E$_k$), the conclusions (a) and (b) of Theorem 1 hold.

**Theorem 3 (MHS, case 1).** Replace (H1) and (H3) by: $\mathbf J\times\mathbf B=\nabla p$, $\tilde{\mathbf J}\times\tilde{\mathbf B}=\nabla\tilde p$
with $p=P(\psi)$ and $\tilde p=P(\tilde\psi)$ for one smooth $P$ (the same pressure profile). If $\iota_0$ is
irrational, (a) and (b) hold. No condition on $P'$ is needed.

**Corollary 4 (symmetry).** Let $\mathbf B$ be as in Theorem 1, or as in Theorem 2 with its data off the
exceptional sets. Let $g$ be an orientation-preserving Euclidean isometry with $g(S)=S$, acting trivially on $H_1(S)$ (for
instance a rotation preserving $S$), and $|\mathbf B|\circ g=|\mathbf B|$ on $S$. Then $g_*\mathbf B=\mathbf B$ near $S$ (analytic), or
$g_*\mathbf B-\mathbf B$ is flat on $S$ (smooth). Indeed $g_*\mathbf B$ satisfies (H1)–(H6) with $\mathbf B$.

## 1. Coordinates, fluxes, averages

**Straight-field-line coordinates.** On the collar there are smooth angle functions $\theta,\varphi$. They are
multivalued, with single-valued differentials and periods $2\pi$ along $a$ and $b$. In the coordinates
$(x,\theta,\varphi)$, with volume $J\,dx\,d\theta\,d\varphi$, $J>0$,
$$\mathbf B=B^\varphi(\partial_\varphi+\iota(x)\partial_\theta),\qquad J B^\varphi=\psi'(x). \tag{1.1}$$
*Proof.* Let $\sigma$ be the 2-form with $\mathrm{vol}=dx\wedge\sigma$ (well defined on each $S_c$). Since
$\mathcal L_{\mathbf B}\mathrm{vol}=0$ and $\mathcal L_{\mathbf B}dx=0$, $\omega_c:=i_{\mathbf B}\sigma|_{S_c}$ is a
closed, nowhere-zero 1-form on $S_c$ with kernel $\mathbf B$. Take any smooth angles $(\theta_0,\varphi_0)$. Then
$\omega_c-(p_a\,d\theta_0+p_b\,d\varphi_0)/2\pi=dh_c$, where $p_{a,b}(c)=\oint_{a,b}\omega_c$ and $h_c$ has zero
mean. $h_c$ depends smoothly (analytically) on $c$: solve $\Delta_{S_c}h_c=\delta_{S_c}(\dots)$. $p_a\ne0$
because $a$ is not the line class. Put $\theta=\theta_0+2\pi h_c/p_a$, $\varphi=\varphi_0$. Then
$\omega_c=(p_a/2\pi)(d\theta-\iota\,d\varphi)$ with $\iota=-p_b/p_a$. Comparing with
$i_{\mathbf B}(J\,d\theta\wedge d\varphi)=-JB^\varphi(d\theta-(B^\theta/B^\varphi)d\varphi)$ gives (1.1), with
$\psi'=-p_a/2\pi$. There are no small divisors: only a Hodge decomposition on each torus. $\square$

$B^\varphi\ne0$ everywhere, since $B^\varphi=0$ would force $\mathbf B=0$. On $S$ put
$\alpha=\theta-\iota_0\varphi$, $\psi_1=\psi'(0)\ne0$, $J_0=J|_S$, and $\omega:=\omega_0=-\psi_1\,d\alpha|_S$.

**Fluxes.** For a field $\mathbf Y$ with $\operatorname{div}\mathbf Y=0$, tangent to $S$ and to a torus $T$ near $S$,
and the region $V$ between them, put
$$\psi_{\mathbf Y}(V)=\frac1{4\pi^2}\int_V\mathbf Y\cdot\nabla\varphi\,dV,\qquad
  \chi_{\mathbf Y}(V)=\frac1{4\pi^2}\int_V\mathbf Y\cdot\nabla\theta\,dV .$$
$2\pi\psi_{\mathbf Y}$ is the flux of $\mathbf Y$ through any section $\{\varphi=s\}\cap V$. That flux does not
depend on $s$ (divergence theorem: $\mathbf Y$ is tangent to $S$ and $T$), so the coarea formula gives the
integral. It is also the flux through any annulus in $V$ bounded by $a$-cycles in $S$ and $T$, so it does not
depend on the choice of angles. The same holds for $\chi$ with $b$. We write $\psi(c),\chi(c)$ for $\mathbf B$ and
$V(S,S_c)$, and $\tilde\psi(c),\tilde\chi(c)$ for $\tilde{\mathbf B}$ and $V(S,\tilde S_c)$, where
$\tilde S_c=\{\tilde x=c\}$. By (1.1), $\psi(c)$ is the primitive of $\psi'$ with $\psi(0)=0$, and $\chi'=\iota\psi'$.
Hypothesis (H6) refers to these $\psi,\chi$; a common constant factor is irrelevant.

**Averages.** $\langle f\rangle=(4\pi^2)^{-1}\iint f\,d\theta\,d\varphi$ on $S$. For rational $\iota_0=n/m$, the
lines of $S$ are $L_\alpha=\{\theta=\alpha+\iota_0\varphi\}$, closed after $\varphi$ advances $2\pi m$, and
$\alpha\in\mathbb R/(2\pi/m)$ labels them. The line average is
$\langle f\rangle_{\rm line}(\alpha)=(2\pi m)^{-1}\int_0^{2\pi m}f(\alpha+\iota_0\varphi,\varphi)\,d\varphi$, and
$\langle\cdot\rangle_\alpha$ is the mean over $\alpha$. Then $\langle f\rangle=\langle\langle f\rangle_{\rm line}\rangle_\alpha$,
$$\langle(\partial_\varphi+\iota_0\partial_\theta)g\rangle_{\rm line}=0,\qquad
  \langle\partial_\theta g\rangle_{\rm line}=\partial_\alpha\langle g\rangle_{\rm line},\qquad
  \langle\partial_\varphi g\rangle_{\rm line}=-\iota_0\partial_\alpha\langle g\rangle_{\rm line}. \tag{1.2}$$
A function on $S$ killed by $\partial_\varphi+\iota_0\partial_\theta$ is a function $Y(\alpha)$ of the line.

**Expansions.** All expansions are Taylor expansions in $x$ at fixed $(\theta,\varphi)$, with smooth coefficients
on $S$. "$O(x^N)$" means divisible by $x^N$ with a smooth quotient. Put $\mathbf D=\mathbf B-\tilde{\mathbf B}$ and,
when $\mathbf D$ is not flat on $S$, let $k\ge1$ be its order. $k\ge1$ because the traces agree:

**Lemma 0 (trace).** $\mathbf B=\tilde{\mathbf B}$ on $S$. This is [X314 trace.md](../X314/trace.md) §1 (rational
case: same oriented class) and the X314 referee's lemma (irrational case: positively proportional asymptotic
cycles), both from (H4)–(H5). Both need $\mathbf B^\flat|_S$ and $\tilde{\mathbf B}^\flat|_S$ closed, which holds because
the currents are tangent to $S$. $\square$

## 2. Lemma A: the leading coefficient is fixed by one scalar

By Taylor's theorem $\mathbf D=x^k\mathbf C+x^{k+1}\mathbf R$, where the coordinate components of $\mathbf C$
depend on $(\theta,\varphi)$ only, $\mathbf R$ is smooth, and $\mathbf C|_S\not\equiv0$.

**Lemma A.**
1. (A1) $\mathbf C$ is tangent to $S$, and $J\mathbf D^x=x^{k+1}\hat d+O(x^{k+2})$ with
   $(k+1)\hat d=-\partial_\theta(J_0C^\theta)-\partial_\varphi(J_0C^\varphi)$.
2. (A2) $\lambda-\tilde\lambda=x^{k-1}\mu+O(x^k)$ for a smooth $\mu$ on $S$, and on $S$
   $$\mathbf C=\frac{\mu}{k}\,\frac{\mathbf B\times\nabla x}{|\nabla x|^2}.$$
3. (A3) $\mathbf B\cdot\nabla\mu=0$ on $S$.
4. (A4) On $S$, $C^\alpha:=\mathbf C\cdot\nabla\alpha=\mu|\mathbf B|^2/(k\psi_1|\nabla x|^2)$, so
   $J_0C^\alpha=\psi_1\mu q/k$ with $q:=J_0|\mathbf B|^2/(\psi_1^2|\nabla x|^2)>0$. Define
   $\bar q=\langle q\rangle_{\rm line}$ (rational case). Intrinsically, with $dt$ magnetic time,
   $\bar q(\alpha)=(2\pi m\psi_1)^{-1}\oint_{L_\alpha}|\mathbf B|^2|\nabla x|^{-2}dt$.

*Proof.* (A1) In coordinates,
$0=\operatorname{div}\mathbf D=J^{-1}[\partial_x(JD^x)+\partial_\theta(JD^\theta)+\partial_\varphi(JD^\varphi)]$.
$D^x=0$ on $S$ (both fields are tangent) and $D^\theta,D^\varphi=O(x^k)$, so $\partial_x(JD^x)=O(x^k)$ and
$JD^x=O(x^{k+1})$. In particular $C^x=0$ on $S$, and the $x^{k+1}$ coefficient is as stated.

(A2) $\operatorname{curl}\mathbf D=\lambda\mathbf B-\tilde\lambda\tilde{\mathbf B}=(\lambda-\tilde\lambda)\tilde{\mathbf B}+\lambda\mathbf D$
and
$\operatorname{curl}\mathbf D=kx^{k-1}\nabla x\times\mathbf C+x^k(\operatorname{curl}\mathbf C+(k+1)\nabla x\times\mathbf R)+x^{k+1}\operatorname{curl}\mathbf R$.
Hence $(\lambda-\tilde\lambda)\tilde{\mathbf B}=kx^{k-1}\nabla x\times\mathbf C+O(x^k)$. Dotting with
$\tilde{\mathbf B}\ne0$ gives $\lambda-\tilde\lambda=O(x^{k-1})$; call its $x^{k-1}$ coefficient $\mu$. Then
$\mu\mathbf B=k\nabla x\times\mathbf C$ on $S$. Cross with $\nabla x$ and use $\mathbf C\cdot\nabla x=0$:
$-|\nabla x|^2\mathbf C=(\mu/k)\nabla x\times\mathbf B$.

(A3) $\nabla x\cdot\operatorname{curl}\mathbf D=(\lambda-\tilde\lambda)\nabla x\cdot\tilde{\mathbf B}+\lambda D^x$, and
$\nabla x\cdot\tilde{\mathbf B}=-D^x=O(x^{k+1})$, so $\nabla x\cdot\operatorname{curl}\mathbf D=O(x^{k+1})$. Since
$\nabla x\cdot(\nabla x\times\cdot)=0$, the $x^k$ coefficient of the left side is $\nabla x\cdot\operatorname{curl}\mathbf C$.
So $d(\mathbf C^\flat|_S)=0$. On $S$,
$(\mathbf B\times\nabla x)\cdot V=|\nabla x|\,dA(V,\mathbf B)$ for tangent $V$. So
$\mathbf C^\flat|_S=-(\mu/k)|\nabla x|^{-1}i_{\mathbf B}dA=-(\mu/k)\,\omega$, and $0=d\mu\wedge\omega$ gives
$d\mu(\mathbf B)=0$.

(A4) With $e_\theta,e_\varphi$ the coordinate vectors, $\nabla x\times\nabla\theta=e_\varphi/J$ and
$\nabla x\times\nabla\varphi=-e_\theta/J$. So
$(\mathbf B\times\nabla x)\cdot\nabla\alpha=\mathbf B\cdot(e_\varphi+\iota_0e_\theta)/J$. On $S$,
$\mathbf B=B^\varphi(e_\varphi+\iota_0e_\theta)$, so this is $|\mathbf B|^2/(JB^\varphi)=|\mathbf B|^2/\psi_1$.
Along $L_\alpha$, $d\varphi=B^\varphi dt$ and $J_0B^\varphi=\psi_1$, which gives the intrinsic form. $\square$

*Remark.* This replaces X314 trace.md §2 at constant pressure: there $\eta=\mathbf C^\flat|_{TS}$ is only known to be
closed and invariant with $\eta(\mathbf B)=0$. Here the curl equation fixes $\mathbf C$ up to one function $\mu$
that is constant on lines. Note that $q$ depends on the normalisation of $x$ through $|\nabla x|$. Under
$x\mapsto f(x)$ the combinations in Theorem 2 are invariant.

Write $U(\alpha):=\langle J_0C^\alpha\rangle_{\rm line}=\psi_1\mu\bar q/k$ (rational case; $\mu$ is a function of
$\alpha$ by (A3)). By (A1) and (1.2),
$$\langle\hat d\rangle_{\rm line}=-\frac{1}{k+1}\,U'(\alpha). \tag{2.1}$$

## 3. Lemma B: how far the tori of $\tilde{\mathbf B}$ can tilt

Write $\tilde x=x+y$. Then $\tilde{\mathbf B}\cdot\nabla\tilde x=0$ reads
$\mathbf B\cdot\nabla y=D^x+\mathbf D\cdot\nabla y$, that is, by (1.1),
$$\psi'(x)\,(\partial_\varphi+\iota(x)\partial_\theta)\,y=JD^x+J\mathbf D\cdot\nabla y. \tag{3.1}$$
The right side is $O(x^{k+1})$: $JD^x=O(x^{k+1})$, $\partial_xy=O(1)$, $D^\theta,D^\varphi=O(x^k)$ and
$\partial_\theta y,\partial_\varphi y=O(x)$. Relabelling means replacing $\tilde x$ by $f(\tilde x)$ with $f(0)=0$,
$f'(0)>0$, and $\tilde\Lambda$ by $\tilde\Lambda\circ f^{-1}$. It changes neither $\tilde{\mathbf B}$ nor
$\tilde\lambda$, $\tilde S_c$ (as a family), $\mu$ or (H6).

**Lemma B.** After a relabelling:
1. (B1) Case 1: $y=O(x^{k+1})$.
2. (B2) Cases 2, 3: $y=O(x^{j_0})$ with $j_0:=\max(1,k+1-j)$, and $y=\sum_{i=j_0}^{k}x^iY_i(\alpha)+O(x^{k+1})$.
   Put $Z:=1+Y_1$ if $j_0=1$; $Z>0$ since $\partial_x\tilde x>0$.
3. (B3) Cases 2, 3, the line average of (3.1) at order $x^{k+1}$:
   - $k\ge j+1$: $\psi_1\iota_jY_{j_0}'=-U'/(k+1)$;
   - $k=j$: $\psi_1\iota_jZ'=-U'Z/(k+1)+UZ'$;
   - $k<j$: $0=-U'Z/(k+1)+UZ'$.

*Proof.* (B1) Suppose $y=O(x^m)$ with $1\le m\le k$. At order $x^m$, (3.1) gives
$\psi_1(\partial_\varphi+\iota_0\partial_\theta)y_m=0$. Here $y_m$ is a smooth function on $S$ invariant under a linear
flow of irrational slope, so it is constant. Relabel by $f(s)=s-y_ms^m$ ($m\ge2$) or $f(s)=s/(1+y_1)$ ($m=1$;
$1+y_1>0$). Now $y=O(x^{m+1})$. Induct up to $m=k+1$.

(B2) Suppose $y=O(x^m)$ with $m+j\le k$. The term $\psi'(\iota-\iota_0)\partial_\theta y$ in (3.1) is
$O(x^{m+j})$, and the right side vanishes through order $k$. By induction on $i=m,\dots,m+j-1$:
$\sum_{a+b=i}\psi'_a(\partial_\varphi+\iota_0\partial_\theta)y_b=0$ gives
$(\partial_\varphi+\iota_0\partial_\theta)y_i=0$. At order $m+j$:
$\psi_1(\partial_\varphi+\iota_0\partial_\theta)y_{m+j}+\psi_1\iota_j\partial_\theta y_m=0$. Its line average, by
(1.2), is $\psi_1\iota_jY_m'=0$, so $Y_m$ is constant. Relabel as in (B1); then $y=O(x^{m+1})$. This runs while
$m\le k-j$, so finally $y=O(x^{j_0})$. The same induction, with $m=j_0$, now gives
$(\partial_\varphi+\iota_0\partial_\theta)y_i=0$ for $j_0\le i\le\min(k,j_0+j-1)=k$. This holds because
$j_0+j\ge k+1$ and the right side vanishes through order $k$.

(B3) At order $k+1$ the left side of (3.1) is
$\psi_1(\partial_\varphi+\iota_0\partial_\theta)y_{k+1}+\psi_1\iota_j\partial_\theta y_{k+1-j}$. The second term is
present only if $k+1-j\ge j_0$, that is $k\ge j$, and then it involves $y_{j_0}$. The terms
$\psi'_a(\partial_\varphi+\iota_0\partial_\theta)y_b$ with $b\le k$ vanish by (B2). On the right,
$[x^{k+1}](JD^x)=\hat d$. Also $[x^{k+1}](J\mathbf D\cdot\nabla y)=\hat dY_1+J_0C^\alpha Y_1'$ if $j_0=1$ and $0$ if
$j_0\ge2$, because $D^x\partial_xy=O(x^{k+j_0})$ and
$D^\theta\partial_\theta y+D^\varphi\partial_\varphi y=x^k(C^\theta-\iota_0C^\varphi)x^{j_0}Y_{j_0}'+\dots$.
Take line averages with (1.2), (2.1), and the fact that $Y_i$ depends on $\alpha$ only. $\square$

## 4. Lemma C: the profile identity

By (B1)/(B2), $\tilde S_c$ is the graph $x=\tilde X(c,\theta,\varphi)$ with
$\tilde X=c-c^{j_0}Y_{j_0}(\alpha)+O(c^{j_0+1})$ if $j_0\ge2$, $\tilde X=c/Z(\alpha)+O(c^2)$ if $j_0=1$, and
$\tilde X=c+O(c^{k+1})$ in case 1. In the coordinates of $\mathbf B$, $J\tilde B^\varphi=\psi'(x)-JD^\varphi$ and
$J\tilde{\mathbf B}\cdot\nabla\alpha=\psi'(x)(\iota(x)-\iota_0)-JD^\alpha$. So, by §1,
$$\tilde\psi(c)=\langle\psi(\tilde X)\rangle-\delta,\qquad
  \tilde\chi(c)-\iota_0\tilde\psi(c)=\langle F(\psi(\tilde X))\rangle-\varepsilon,$$
$$\delta=\Big\langle\int_0^{\tilde X}\!JD^\varphi dx\Big\rangle=O(c^{k+1}),\qquad
  \varepsilon=\Big\langle\int_0^{\tilde X}\!JD^\alpha dx\Big\rangle=\frac{\langle\tilde X^{k+1}J_0C^\alpha\rangle}{k+1}+O(c^{k+2}),$$
with $F(s):=G(s)-\iota_0s$, since $\chi-\iota_0\psi=F(\psi)$. (H6) says
$\tilde\chi-\iota_0\tilde\psi=F(\tilde\psi)$. Since $F'=\iota-\iota_0$, $F(s-\delta)-F(s)=O(c^{j}\cdot c^{k+1})$
(case 1: $O(c\cdot c^{k+1})$). Hence
$$\langle F(\psi(\tilde X))\rangle-F(\langle\psi(\tilde X)\rangle)=\frac{\langle\tilde X^{k+1}J_0C^\alpha\rangle}{k+1}+o(c^{k+1}). \tag{4.1}$$

**Lemma C.**
1. (C1) If $j_0\ge2$ (and in case 1): $\langle J_0C^\alpha\rangle=0$.
2. (C2) If $j_0=1$ and $k<j$: $\langle Z^{-(k+1)}U\rangle_\alpha=0$.
3. (C3) If $j_0=1$ and $k=j$: $\psi_1\iota_j\big[\langle Z^{-(j+1)}\rangle_\alpha-\langle Z^{-1}\rangle_\alpha^{j+1}\big]=\langle Z^{-(j+1)}U\rangle_\alpha$.

*Proof.* (C1) Put $s=\psi(c)$ and $u=\psi(\tilde X)-s=O(c^{j_0})$. The left side of (4.1) is
$\langle F(s+u)-F(s)-F'(s)u\rangle-[F(s+\langle u\rangle)-F(s)-F'(s)\langle u\rangle]=O(\sup|F''|\,u^2)$. In
cases 2–3, $F''=O(c^{j-1})$ near $s$, so this is $O(c^{j-1+2j_0})$, and $j-1+2j_0\ge k+j_0\ge k+2$. In case 1,
$j_0\ge k+1$ and $F''=O(1)$, so it is $O(c^{2k+2})$. The right side is
$c^{k+1}\langle J_0C^\alpha\rangle/(k+1)+o(c^{k+1})$.

(C2), (C3) Now $\psi(\tilde X)=\psi_1c/Z+O(c^2)$ and $F(s)=\iota_j\psi_1^{-j}s^{j+1}/(j+1)+O(s^{j+2})$. So the left
side of (4.1) is $\psi_1\iota_jc^{j+1}[\langle Z^{-(j+1)}\rangle-\langle Z^{-1}\rangle^{j+1}]/(j+1)+O(c^{j+2})$. The
right side is $c^{k+1}\langle Z^{-(k+1)}U\rangle_\alpha/(k+1)+o(c^{k+1})$. Compare the coefficients of $c^{k+1}$.
$\square$

## 5. Proof of Theorem 1

Suppose $\mathbf D$ is not flat on $S$. We take $k,\mathbf C,\mu$ from Lemma A and show $\mu=0$. Then
$\mathbf C|_S=0$ by (A2), a contradiction. In the analytic case, flatness on $S$ in the smooth coordinates is
flatness in Cartesian ones, and then $\mathbf D=0$ on the connected domain.

**Case 1.** By (B1), $\tilde\lambda=\tilde\Lambda(x+y)=\tilde\Lambda(x)+O(x^{k+1})$. So
$\mu=[x^{k-1}](\Lambda-\tilde\Lambda)$ is a constant. By (C1) and (A4),
$0=\langle J_0C^\alpha\rangle=\psi_1\mu\langle q\rangle/k$, and $\langle q\rangle>0$.

**Case 2, $k\ge2$.** Here $j=1$, $j_0=k$, so $y=O(x^k)$ and $\mu=[x^{k-1}](\Lambda-\tilde\Lambda)$ is constant
again. (C1) applies since $j_0\ge2$, and gives $\mu=0$.

**Case 2, $k=1$.** Here $\mu=\Lambda(0)-\tilde\Lambda(0)$ is constant and $U=\psi_1\mu\bar q$. (B3) with $k=j=1$
is $(\psi_1\iota_1-U)Z'=-\tfrac12U'Z$, so $(\psi_1\iota_1-U)Z^{-2}=\kappa$ is constant. (C3) with $j=1$ is
$\langle(\psi_1\iota_1-U)Z^{-2}\rangle=\psi_1\iota_1\langle Z^{-1}\rangle^2$, so
$\kappa=\psi_1\iota_1\langle Z^{-1}\rangle^2$. With $W=Z\langle Z^{-1}\rangle$ this says
$$1-\mu\bar q/\iota_1=W^2,\qquad\langle W^{-1}\rangle=1,\qquad\text{hence}\quad
  \Big\langle\big(1-\mu\bar q/\iota_1\big)^{-1/2}\Big\rangle_\alpha=1 .$$
The map $m\mapsto\langle(1-m\bar q/\iota_1)^{-1/2}\rangle$ is strictly monotone on the interval where
$1-m\bar q/\iota_1>0$: its derivative is $\langle\tfrac{\bar q}{2\iota_1}(\cdots)^{-3/2}\rangle$, of one sign. It
equals $1$ at $m=0$. So $\mu=0$. $\square$

*Remark (what the shear does).* At $k\ge2$ the shear bounds the tilt of $\tilde S_c$ by $O(c^k)$. So the tilt cannot
feed $\lambda$ at order $k-1$, and the flux identity is linear in $\mu$. At $k=1$ the tilt is $O(1)$ relative,
the flux identity is nonlinear, and monotonicity replaces linearity.

## 6. Proof of Theorem 2 (case 3)

Again suppose $\mathbf D$ is not flat. Let $r\in\{1,2,\dots,\infty\}$ be the order of $\tilde\Lambda-\tilde\Lambda(0)$,
and $T:=\tilde\Lambda(x+y)-\tilde\Lambda(x)$, so that $\lambda-\tilde\lambda=(\Lambda-\tilde\Lambda)(x)-T$. Its
part $(\Lambda-\tilde\Lambda)(x)$ has constant coefficients. Recall $j_0=\max(1,k+1-j)$ and
$U=\psi_1\mu\bar q/k$. We show $\mu=0$ except in the stated cases.

**(i) $k<j$.** Then $j_0=1$, and (B3) gives $UZ^{-(k+1)}=\kappa$ constant (differentiate:
$(UZ^{-(k+1)})'=Z^{-(k+1)}(U'-(k+1)UZ'/Z)=0$). (C2) gives $\kappa=0$. So $U=0$ and $\mu=0$. This uses nothing about
$\Lambda$.

**(ii) $k\ge j+1$**, so $j_0=k+1-j\ge2$. (B3) gives $\iota_jY_{j_0}=-\mu\bar q/K+c_0$ with $K=k(k+1)$ and $c_0$
constant. (C1) gives $\langle\mu\bar q\rangle_\alpha=0$. The lowest term of $T$ is
$r\tilde\Lambda_rx^{r-1}\cdot x^{j_0}Y_{j_0}$, of order $r+k-j$. Terms with $y^2$ are of order
$\ge\max(r-2,0)+2j_0>r-1+j_0$.
- $r\ge j$ (including $r=\infty$): $T=O(x^k)$, so $\mu$ is constant, and $\langle\mu\bar q\rangle=0$ gives $\mu=0$.
- $r\le j-2$: $r+k-j<k-1$, and $\lambda-\tilde\lambda=O(x^{k-1})$ forces $r\tilde\Lambda_rY_{j_0}$ to be constant.
  Then $(\mu\bar q)'=0$, and $\langle\mu\bar q\rangle=0$ gives $\mu=0$.
- $r=j-1$: $\mu=m_0-(j-1)\tilde\Lambda_{j-1}Y_{j_0}$ with $m_0$ constant. Eliminating $Y_{j_0}$:
  $$\mu\,P=\text{const},\qquad P(\alpha):=k(k+1)\iota_j-(j-1)\tilde\Lambda_{j-1}\bar q(\alpha).$$
  If $P$ has no zero, then $\mu=\text{const}/P$ and $\langle\mu\bar q\rangle=\text{const}\cdot\langle\bar q/P\rangle$
  with $\langle\bar q/P\rangle\ne0$, so $\mu=0$. If $P$ has a zero, the constant is $0$, so $\mu=0$ wherever
  $P\ne0$; so $\mu\equiv0$ unless $P$ vanishes on an open arc. Finally
  $[x^{j-1}](\lambda-\tilde\lambda)=\Lambda_{j-1}-\tilde\Lambda_{j-1}=0$ (as $T=O(x^{k-1})$ and $j-1<k-1$), and
  likewise $\Lambda_i=\tilde\Lambda_i=0$ for $1\le i<j-1$. This is (E$_k$).

**(iii) $k=j$**, so $j_0=1$. By (B3), $(\psi_1\iota_j-U)Z'=-U'Z/(j+1)$, so $(\psi_1\iota_j-U)Z^{-(j+1)}=\kappa$.
Here $\kappa\ne0$: if $\kappa=0$ then $U\equiv\psi_1\iota_j$, and (C3) would give $\langle Z^{-1}\rangle=0$. Then
(C3) gives $\kappa=\psi_1\iota_j\langle Z^{-1}\rangle^{j+1}$. With $W=Z\langle Z^{-1}\rangle$:
$$1-\frac{\mu\bar q}{j\iota_j}=W^{j+1},\qquad\langle W^{-1}\rangle=1. \tag{6.1}$$
If $W\equiv1$ then $\mu=0$. Otherwise $W$ is nonconstant, and $W(\alpha_*)=1$ somewhere because
$\langle W^{-1}\rangle=1$; there $\mu(\alpha_*)=0$. With $\tilde x=xZ+O(x^2)$,
$[x^i]\tilde\Lambda(\tilde x)=\tilde\Lambda_iZ^i$ for $i\le r$.
- $r<j-1$: $[x^r](\lambda-\tilde\lambda)=\Lambda_r-\tilde\Lambda_rZ^r=0$, so $Z$ is constant and $W\equiv1$.
- $r>j-1$: $\mu=[x^{j-1}](\Lambda-\tilde\Lambda)$ is constant and vanishes at $\alpha_*$.
- $r=j-1$: $\Lambda_i=0$ for $1\le i<j-1$ (lower orders of $\lambda-\tilde\lambda$), and
  $\mu=\Lambda_{j-1}-\ell W^{j-1}$ with $\ell=\tilde\Lambda_{j-1}\langle Z^{-1}\rangle^{1-j}$. Then
  $\mu(\alpha_*)=0$ gives $\ell=\Lambda_{j-1}$, so $\mu=\Lambda_{j-1}(1-W^{j-1})$. Now (6.1) is
  $j\iota_j(1-W^{j+1})=\Lambda_{j-1}\bar q(1-W^{j-1})$. If $\Lambda_{j-1}=0$ this forces $W\equiv1$. So
  $\Lambda_{j-1}\ne0$: this is (E$_j$).

In every non-exceptional case $\mu=0$, a contradiction. $\square$

**Reading of the exceptions.**
- (E$_k$), $k\ge j+1$, needs $\bar q$ constant on an arc. On a symmetric torus (for example a torus of revolution
  with rotational trace, or a straight helical torus) $\bar q$ is constant automatically, because the symmetry moves
  the lines transitively. Then (E$_k$) is one scalar resonance between the shear order, $\lambda^{(j-1)}(S)$ and an
  integer: the analogue of the indicial exception $\mathcal I=k(k+1)$ of
  [5b9fce30](../../knowledge/graph/5b9fce30.md). At most one $k$ satisfies it. Write
  $\rho:=(j-1)\Lambda_{j-1}\bar q/\iota_j$. Then (E$_k$) is $\rho=k(k+1)$, and the tilt order is $j_0=k+1-j$. For
  $j=2$ this is $\rho=(j_0+1)(j_0+2)$.
- (E$_j$) needs $\bar q$ nonconstant. Given $(\iota_j,\Lambda_{j-1},\bar q)$, it determines $W$ pointwise on a
  branch of the curve $j\iota_jP_j(W)=\Lambda_{j-1}\bar qP_{j-2}(W)$, with $P_n=1+W+\dots+W^n$, and then asks for
  $\langle W^{-1}\rangle=1$: one scalar condition. For $j=2$ the branch is unique:
  $W=w(\Lambda_1\bar q/2\iota_2)$ with $w^2+w+1=t$. The condition is: $\Lambda_1\bar q/\iota_2$ takes values on both
  sides of $6$, and $\langle 1/w(\Lambda_1\bar q/2\iota_2)\rangle=1$.
- In a symmetric background, (E$_j$) fails. **The linearisation of (E$_j$) at $W=1$ is $\rho=j(j+1)$**, which
  can hold. So there a linear mode exists that does not persist: (6.1) has the double root $W=1$ and no other
  continuous solution (§7).

## 7. The two tests

**The brief's slab test** ([brief/slab_kernel.py](brief/slab_kernel.py)). Its shearless $b=O(x)$ mode has
$[x^2]b_x\ne0$, so $\xi_x(0)=b_x/(iF)|_0\ne0$ with $F=\mathbf k\cdot\mathbf B\sim x^2$
([slab_xi.py](slab_xi.py), [slab_xi.txt](slab_xi.txt), exact: $\xi_x(0)=-612615150\,z_7/1460513$). The perturbed
label $\tilde x=x+\varepsilon\,\delta x$ has $\delta x|_S=-\xi_x(0)e^{i\mathbf k\cdot\mathbf r}$, which is
nonconstant on $S$. So $S$ stays invariant at first order but is not a torus of the perturbed family: the mode does
not give two fields sharing the torus $S$. Nonlinearly that is impossible anyway. If $S$ were invariant for
$\tilde{\mathbf B}$ and not one of its tori, it would meet tori $\tilde S_c$ with $c\ne0$ in closed lines of the
class of $S$, and $\tilde\iota(c)\ne\iota_0$ for small $c\ne0$ when $j<\infty$. In the language of §6 the slab
has $\rho=2$ (there $\iota'=\lambda\bar q$ exactly, so $\iota_2=\Lambda_1\bar q/2$), and $(j_0+1)(j_0+2)=2$ gives
$j_0\in\{0,-3\}$. That is the brief's indicial pair $\{2,-1\}$ for $b_x\sim x^2\xi_x$. The admissible tilts
$j_0\ge1$ never resonate in the slab: its "case 3 mode" is the excluded $j_0=0$.

**The cylinder** ([cyl_kernel.py](cyl_kernel.py), [cyl_kernel.txt](cyl_kernel.txt) and
[cyl_kernel_ell2.txt](cyl_kernel_ell2.txt), exact over $\mathbb Q$, series to order 11).
- *Setup.* A force-free cylinder with $B_\theta=1/2$, $B_z=1$ at $r=1$, $\lambda=4/5+\lambda_1x$, resonant and
  shearless for $(m,k_z)=\ell(1,-1/2)$. It is linearised with the same $\lambda$ profile, as in the brief.
- *Prediction.* The (linearised) §6 equations predict a mode with $\xi_r\sim x^{j_0}$ exactly when
  $\rho=2\lambda_1A/(\lambda_1A+G)$ (here $A=5/4$, $G=2/5$) equals $(j_0+1)(j_0+2)$.
- *Result.* Modes exist at $\lambda_1=-12/25$ ($\rho=6$: $b=O(x^2)$, $b_r\sim x^3$), $\lambda_1=-48/125$
  ($\rho=12$: $b=O(x^3)$, $b_r\sim x^4$) and $\lambda_1=-16/45$ ($\rho=20$: $b=O(x^4)$, $b_r\sim x^5$). There is
  no mode with $b=O(x)$ at the generic $\lambda_1=-1/3,\ 1/7$. The result is the same for $\ell=1$ and $\ell=2$: the
  exponent does not depend on the harmonic, as the $\alpha$-local form of (B3) says.
- *Reading.* This checks Lemma A, Lemma B (B3) and the linear part of §6 in a geometry where the shear has a
  curvature part ($G\ne0$), against a direct ODE computation.
- *Nonlinear status of the three modes.*
  - $\rho=6$ ($k=j=2$): the linear mode exists, but $\bar q$ is constant in the cylinder, so (E$_2$) fails. The
    nonlinear leading-order equation is $-(1-W)^2(W+2)=0$, which forces $W\equiv1$. **The linear mode is
    obstructed at second order in its amplitude.**
  - $\rho=12,20$ ($k=3,4$): (E$_3$), (E$_4$) hold, the leading-order equations are linear, and a zero-mean
    $\mu(\alpha)$ is free at that order. It persists formally: §7.1.

### 7.1 Nonlinear persistence at (E$_3$), (E$_4$): a helical family

**Proposition 5 (formal, exact to the orders stated).** In the cylinder above, at $\rho=12$ ($k=3$) and at $\rho=20$
($k=4$), there is a formal series $\tilde{\mathbf B}(\varepsilon)=\mathbf B+\sum_{p\ge1}\varepsilon^p\mathbf b_p$.
Each $\mathbf b_p$ is helically symmetric (harmonics $e^{i\ell u}$, $u=\theta+\kappa z$, $\ell\equiv p\bmod 2$,
$|\ell|\le p$) and $\mathbf b_1\ne0$ is the (E$_k$) mode at $\ell=\pm1$. Through the order computed, it satisfies
(H1)–(H6) as formal identities in $\varepsilon$. The Taylor coefficients in $x$ are exact through $x^6$ in the
default-gauge runs, and through $x^{N-5}$ in the canonical runs ($x^{18}$ at $N=23$). The orders are $\varepsilon^{12}$ for $k=3$ (harmonics up to $\pm12$) and $\varepsilon^7$ for $k=4$ (canonical gauge
below; $\varepsilon^4$ in the default gauge). In detail:
- $\operatorname{curl}\tilde{\mathbf B}=\tilde\lambda\tilde{\mathbf B}$ and $\operatorname{div}\tilde{\mathbf B}=0$;
- $\tilde\lambda=\tilde\Lambda(\tilde x)$ with $\tilde x=\chi_h^{-1}(\tilde\chi_h)$, $\tilde\chi_h$ the helical flux of
  $\tilde{\mathbf B}$ and $\tilde\Lambda=\Lambda+\varepsilon^2\delta\Lambda_2+\varepsilon^4\delta\Lambda_4+\dots$;
- $\tilde{\mathbf B}=\mathbf B$ on $S$ (so (H4), (H5));
- every $x_p=O(x^{k-1})$, so $S=\{\tilde x=0\}$ is a regular level of $\tilde{\mathbf B}$'s collar, with tilt order
  $j_0=k-1$ as in Lemma B;
- the profile $\tilde\psi(\tilde S_c)=\psi(c)$, which together with $\tilde\chi_h(\tilde S_c)=\chi_h(c)$ is (H6).

The construction is not unique: at every order the (E$_k$) mode of every harmonic can be added. $\tilde{\mathbf B}\ne\mathbf B$,
and it is not an isometric image of $\mathbf B$: it breaks the rotational symmetry of $\mathbf B$ and keeps only the
helical one.

*Evidence.*
- [helical_formal.py](helical_formal.py) → [helical_formal.txt](helical_formal.txt): $k=3$ to $\varepsilon^3$, with
  hand-derived inversion terms and profile formula.
- [helical_order.py](helical_order.py) is an independent generic implementation. At every order it does the Taylor
  inversion of $\chi_h$, expands $\tilde\Lambda(\tilde x)$, and evaluates the full flux functional
  $\tilde\psi(c)=\langle\int_0^{\tilde X(c,u)}(1+x)\tilde B_z\,dx\rangle_u$. Outputs:
  [helical_order_P4.txt](helical_order_P4.txt) ($k=3$, $\varepsilon^4$), [helical_order_P6.txt](helical_order_P6.txt)
  ($k=3$, $\varepsilon^6$, $N=17$), [helical_order_P10.txt](helical_order_P10.txt) ($k=3$, $\varepsilon^{10}$,
  $N=17$, harmonics up to $\pm10$), [helical_order_P12.txt](helical_order_P12.txt) ($k=3$, $\varepsilon^{12}$, $N=19$)
  and [helical_order_rho20.txt](helical_order_rho20.txt) ($k=4$, $\varepsilon^4$). In the canonical gauge below:
  [helical_order_P12c_N21.txt](helical_order_P12c_N21.txt) and [helical_order_P12c_N23.txt](helical_order_P12c_N23.txt)
  ($\varepsilon^{12}$, residual zero through $x^{16}$ resp. $x^{18}$).
- The two implementations agree where they overlap ($\delta\Lambda_2$, $\nu_2$, $x_1$).
- *Negative control* ([helical_order_rho6.txt](helical_order_rho6.txt)): at $\rho=6$ ($k=j=2$) the same code finds
  the $\varepsilon^2$ system at $\ell=2$ inconsistent. This is the obstruction predicted in §7 from
  $-(1-W)^2(W+2)=0$.

*Why it persists (overview, heuristic; the solvability at $\ell\ne0$ below is a CLAIM with a proof sketch).* The
linearised operator at a harmonic $\ell\ne0$ is of Euler type when
$b_r$ is given weight one more than $b_\theta,b_z$. In the admissible range it has the single indicial exponent
$k$, the (E$_k$) resonance. This is the linearisation of §6: a linear perturbation of order $n$ at a harmonic
$\ell\ne0$ needs $\rho=n(n+1)$ ($n\ge2$), and $n=1$ never occurs. The argument is local in $\alpha$, so it does not
depend on $\ell$. [indicial_ell.py](indicial_ell.py) → [indicial_ell.txt](indicial_ell.txt) confirms exactly, at
$\rho=12$, that the only exponent in $1\le n\le6$ is $n=3$, for each $\ell=1,\dots,6$.

In the cylinder the indicial equation can be read off directly. Take the equation as multiplied by $r^2F_1$ in
helical_order.py, with $F_1=f_2x^2+\dots$, and put $b_r=\beta_rx^{n+1}$, $b_\theta=\beta_\theta x^n$,
$b_z=\beta_zx^n$. The leading terms are:
- $r$: $\beta_z=\kappa\beta_\theta$;
- $\theta$: $-nf_2\beta_z+\lambda_1B_{\theta0}\beta_r/(i\ell)=0$;
- $z$: $nf_2\beta_\theta+\lambda_1B_{z0}\beta_r/(i\ell)=0$;
- div: $(n+1)\beta_r+i\ell(1+\kappa^2)\beta_\theta=0$.

The resonance $B_{\theta0}+\kappa B_{z0}=0$ makes $\theta$ and $z$ dependent given $r$. Hence
$$n(n+1)=\lambda_1B_{z0}(1+\kappa^2)/f_2,$$
which is independent of $\ell$. With $f_2=-1/25,-1/45,-1/10$ at $\lambda_1=-48/125,-16/45,-12/25$, the right side is
$12,20,6$: the three $\rho$ values of cyl_kernel. Suppose inductively that
$\mathbf b_q=O(x^k)$, $x_q=O(x^{k-1})$ and $\delta\Lambda_q=O(x^{2k-3})$ for $q<p$. Then the order-$p$ forcing is
$O(x^{2k-3})$:
- the inversion terms $\chi_h^{(n)}[\delta^n]_p/\chi_h'$ are $O(x^{1+n(k-2)})$ with $n\ge2$;
- the products $\nu_a\mathbf b_{p-a}$ are $O(x^{2k-1})$;
- the $\delta\Lambda$ terms are $O(x^{3k-5})$.

Resonance would need forcing at $x^{k-1}$, and $2k-3>k-1$ exactly when $k>2$. The runs show the forcing starting at
$x^{2k-3}$ (at $x^3$ for $k=3$, $x^5$ for $k=4$, $x^1$ for the control $k=2$). Two further facts close each order:
- The $\ell=0$ radial constraint $\langle\nu\,b_r\rangle_u=0$ holds identically, because
  $\tilde\lambda\tilde B_r=-r^{-1}\partial_u\mathcal F(\tilde\chi_h)$ with $\mathcal F'=\tilde\Lambda\circ\chi_h^{-1}$.
- The mean $\delta\Lambda_p$ (a free function at $\ell=0$) is then fixed by the profile at even $p$. At odd $p$ the
  profile holds by parity. At $\ell=0$ the $\theta,z$ equations are two first-order ODEs. For each mean
  $\nu_{p,0}=n_0(x)$ they have one solution with $\mathbf b=O(x)$. A term $n_0=x^m$ gives
  $b_\theta\approx B_{z0}x^{m+1}/(m+1)$, $b_z\approx-B_{\theta0}x^{m+1}/(m+1)$, and hence
  $x_{p,0}\approx(B_{z0}-\kappa B_{\theta0})x^m/((m+1)(m+2)f_2)$. The profile then changes at $c^m$ by
  $-B_{z0}x_{p,0}$, whose coefficient is nonzero ($B_{z0}-\kappa B_{\theta0}=5/4$). So the profile equation is
  triangular with nonzero diagonal and fixes $n_0$ order by order.

*Solvability at $\ell\ne0$, every order (CLAIM, proof sketch).*
- *Levels.* Order the unknowns of $\mathbf b_p$ at harmonic $\ell$ by level $n$:
  $(b_r[n+1],b_\theta[n],b_z[n])$. In the equations multiplied by $r^2F_1$, the rows of level $n$ are
  $\theta$ and $z$ at $x^{n+1}$, $r$ at $x^{n+2}$, and div at $x^n$. Inspection of the terms
  ($F_1=f_2x^2+\dots$, $r=1+x$, $\lambda=\lambda_0+\lambda_1x$) shows that these rows involve the level-$n$
  unknowns only through the matrix $M(n)$ above, and otherwise only unknowns of lower levels. So the recursion is
  triangular by level. [level_check.py](level_check.py) → [level_check.txt](level_check.txt) verifies exactly, for
  $\ell=1..4$ and $n=1..10$, the triangularity, the block $M(n)$, the minor below and the row dependency.
- *Rank.* The minor of $M(n)$ on the rows $\{z,r,\mathrm{div}\}$ is
  $(\ell f_2/i)\,(\lambda_1B_{z0}(1+\kappa^2)-n(n+1)f_2)$, nonzero for $n\ne k$. The rows of $M(n)$ have exactly one
  dependency, $\theta+\kappa z+(n/i\ell)\,r=0$.
- *Compatibility.* The same combination of the full rows is, at leading order, $(f_2/i\ell)\,(\operatorname{div}\mathbf E)[n-1]$,
  where $\mathbf E=\operatorname{curl}\mathbf b_p-[\tilde\lambda\tilde{\mathbf B}]_p$. Now
  $\operatorname{div}\mathbf E=-[\tilde{\mathbf B}\cdot\nabla\tilde\lambda]_p$ up to terms in
  $\operatorname{div}\mathbf b_q$. That vanishes identically: $\tilde\lambda=\tilde\Lambda(\tilde x)$, $\tilde x$ is a
  function of the helical flux, and $\tilde{\mathbf B}\cdot\nabla\tilde\chi_h=0$ once the div rows hold. So the
  compatibility condition at level $n$ follows from the div rows of lower levels.
- *No resonance.* Hence each level $n\ne k$ is uniquely solvable. Level $k$ has a one-dimensional kernel (the free
  mode) and one extra solvability condition. That condition is met if no forcing reaches level $k$. The $\theta,z$
  forcing is $O(x^{2k-3})$ and enters at levels $\ge2k-2>k$. The $r$-forcing is $\sum_a\nu_ab_{p-a,r}=O(x^{2k})$,
  because $B_r=0$, and enters at levels $\ge2k$. This is the inductive bound above.

What is missing for a proof:
- *Bookkeeping.* The level structure should be shown for every $\ell$ and $n$ (it is checked exactly for
  $\ell\le4$, $n\le10$), and the order bounds of the induction ($\mathbf b_q=O(x^k)$, $x_q=O(x^{k-1})$, $\delta\Lambda_q=O(x^{2k-3})$) should be verified at $\ell=0$
  through the profile recursion at every even order. Exact through $\varepsilon^{12}$ ($k=3$) and $\varepsilon^7$
  ($k=4$).
- *Convergence.* In $x$ at each order, a regular-singular system should give it. In $\varepsilon$ it is open: the
  helical Grad–Shafranov problem is Fuchsian at $S$, because $\tilde\lambda$ is not a smooth function of
  $\tilde\chi_h\sim x^3$. Cauchy–Kovalevskaya does not apply, and a Baouendi–Goulaouic / Gérard–Tahara-type theorem
  would be needed. See the growth data below.

*Gauge, structure and growth.*
- *The gauge.* At every order the (E$_k$) mode of every harmonic can be added. The default runs add it with a
  coefficient that depends on the truncation (linsolve's top-order symbol is set to $0$). Every such choice is a
  formal solution, but the sizes of the coefficients then mean nothing. The growth lines printed in
  helical_order_P10.txt are of that kind and are **not** evidence. Option `canon` fixes the gauge: $[x^k]b_\theta=1$
  at $\varepsilon^1$, and $[x^k]b_\theta=0$ at every harmonic for $p\ge2$. It also imposes the profile through
  $c^{N-4}$.
- *Structure (exact to $\varepsilon^{12}$).* In this gauge $\mathbf b_p=O(x^{p+2})$, $x_p=O(x^{p+1})$ and
  $\delta\Lambda_{2q}=O(x^{2q+1})$. So the family is a double series in $\varepsilon x$ and $x$:
  $\tilde{\mathbf B}-\mathbf B=x^2\Phi(\varepsilon x,x,u)$ and $\tilde\Lambda(s)-\Lambda(s)=s\,\Psi(\varepsilon^2s^2,s)$.
  For $k=4$ ([helical_order_rho20_P8c_N21.txt](helical_order_rho20_P8c_N21.txt), all checks pass):
  $\mathbf b_p=O(x^{2p+2})$, $x_p=O(x^{2p+1})$ and $\delta\Lambda_{2q}=O(x^{4q+1})$, a series in $\varepsilon x^2$.
  This is nontrivial through $\varepsilon^7$; $\mathbf b_8$ starts at $x^{18}$, beyond the truncation. In general the
  family is a series in $\varepsilon x^{k-2}$. That is the mechanism behind the dichotomy:
  - for $k=2$ there is no gain in $x$ per order, and the quadratic forcing lands on the resonance;
  - for $k\ge3$ every order gains $k-2$ powers of $x$. The $x$-orders $n\ge(k-2)p+2$ of $\mathbf b_p$ have indicial
    factor $(n-k)(n+k+1)\ne0$ for $p\ge2$.
- *Independence of $N$.* Every reported coefficient agrees exactly for $N=19$ and $N=21$ through $\varepsilon^8$
  ([helical_order_P8c_N19.txt](helical_order_P8c_N19.txt), [helical_order_P8c_N21.txt](helical_order_P8c_N21.txt)),
  and for $N=21$ and $N=23$ through $\varepsilon^{12}$
  ([helical_order_P12c_N21.txt](helical_order_P12c_N21.txt), [helical_order_P12c_N23.txt](helical_order_P12c_N23.txt);
  all checks pass in all four).
- *Growth (numerical, floats of exact values).* Put $c_p(i)=\max|[x^{p+2+i}]\mathbf b_p|$ and
  $d_{2q}=|[x^{2q+1}]\delta\Lambda_{2q}|$. For $p=1..12$:
  - $c_p(0)$: $1$, $58.6$, $854$, $1.86\cdot10^5$, $4.82\cdot10^6$, $9.03\cdot10^8$, $3.23\cdot10^{10}$,
    $5.35\cdot10^{12}$, $2.31\cdot10^{14}$, $3.55\cdot10^{16}$, $1.74\cdot10^{18}$, $2.52\cdot10^{20}$.
  - Two-step increments of $\log_{10}$: for $c_p(0)$, $2.93,3.50,3.75,3.69,3.83,3.77,3.86,3.82,3.88,3.85$; for
    $c_p(1)$, $3.56,3.86,3.98,3.88,3.97,3.91,3.96,3.93,3.96,3.94$; for $d_{2q}$ ($q=1..6$),
    $3.709,3.767,3.791,3.804,3.813$.

  They level off: geometric growth at roughly $85$–$95$ per order. Factorial (Gevrey-1) growth would add
  $\log_{10}\frac{(p+1)(p+2)}{p(p-1)}$-type terms, about $+0.64$ to the increment between $p=4$ and $p=10$. The
  observed change is $+0.05$ for $d_{2q}$. If this persists, the double series converges for
  $|\varepsilon x|\lesssim1/90$ (in this normalisation) and $|x|$ below the $x$-radius. So for each $\varepsilon$,
  $\tilde{\mathbf B}$ would be defined on a collar of width $\sim\min(R_x,1/(90\varepsilon))$.
- *Structural reason (heuristic).* In this gauge $\mathbf b_p$ lives at $x$-orders $n\ge p+2$. There the indicial
  factor $n(n+1)-\rho=(n-3)(n+4)$ is nonzero and grows like $n^2$. The nonlinear terms are products with at most one
  derivative ($\partial_x$, or $\partial_u$ giving factors $|\ell|\le p$). So the recursion is of Briot–Bouquet
  (Fuchsian) type, the setting in which majorant arguments (Gérard–Tahara) give convergence. I did not carry it out.

If the series converges, the exceptions (E$_k$), $k\ge3$, of Theorem 2 are realised: two distinct analytic force-free
fields (in a periodic cylinder) share $S$, $|\mathbf B|_S$, $\iota(S)$ and the profile.

## 8. Smooth regularity

Every step in §§1–6 is a finite-order Taylor computation on one side of $S$. The relabellings are polynomial and
(4.1) compares Taylor coefficients of smooth functions of $c$. So Theorems 1–3 (b) hold for smooth fields with
smooth $\Lambda,\tilde\Lambda$. Analyticity is used only in the last line (flat $\Rightarrow$ equal).

Beyond flatness I have no proof and no counterexample. The flat difference satisfies the elliptic system
$\operatorname{div}\mathbf D=0$, $\operatorname{curl}\mathbf D-\lambda\mathbf D=(\lambda-\tilde\lambda)\tilde{\mathbf B}$.
Here $\lambda-\tilde\lambda=(\Lambda-\tilde\Lambda)(x)-\tilde\Lambda'(x)\,y+O(y^2)$, with $y$ solving (3.1) and
$\Lambda-\tilde\Lambda$ tied to $\mathbf D$ by the flux identity (4.1) at every $c$. Both are nonlocal in
$\mathbf D$:
- $y$ through the magnetic differential equation (3.1);
- $\Lambda-\tilde\Lambda$ through torus averages.

This is the Carleman problem of [M289 NOTES](../M289/NOTES.md) "What failed" item 3, plus one unknown function of
one variable. The bound of [M289 flat.md](../M289/flat.md) proof (b) Step 4 controls $y$ by
$\partial_x$ of the normal component when $\iota'\ne0$. The quadratic term $\mathbf D\cdot\nabla y$ in (3.1) is the
term M289 could not absorb. I did not try to close it.

## 9. Proof of Theorem 3 (MHS, irrational $S$)

$\mathbf J$ is tangent to the tori: $\mathbf J\cdot\nabla\psi=0$ where $P'\ne0$, and $\mathbf J\parallel\mathbf B$
where $P'=0$. So Lemma 0 applies. Lemmas B (B1) and C (C1) use only $\operatorname{div}=0$, tangency and (H6), so
they hold. In particular $\tilde\psi(c)=\psi(c)+O(c^{k+1})$, so as functions of the point
$\tilde\psi(\tilde x)=\psi(x)+O(x^{k+1})$ and $p-\tilde p=O(x^{k+1})$.

Following X314 trace.md §2: with $Q=p+|\mathbf B|^2/2$, $\nabla_{\mathbf B}\mathbf B=\nabla Q$, so
$\nabla(Q-\tilde Q)=x^k(\nabla_{\mathbf B}\mathbf C+\nabla_{\mathbf C}\mathbf B)+O(x^{k+1})$. Also $Q=\tilde Q$ on
$S$, so $Q-\tilde Q=O(x^{k+1})$, and therefore $p-\tilde p=-x^k\,\mathbf B\cdot\mathbf C+O(x^{k+1})$. Hence
$\eta:=\mathbf C^\flat|_{TS}$ has $\eta(\mathbf B)=0$. It is closed, as in (A3):
$\nabla x\cdot\operatorname{curl}\mathbf D=-\tilde J^x$, and $\tilde{\mathbf J}\cdot\nabla\tilde x=0$ with
$y=O(x^{k+1})$ gives $\tilde J^x=O(x^{k+1})$. On a torus with dense lines a closed $\eta$ with $\eta(\mathbf B)=0$ is
$a\,\omega$ with $a$ constant ($\eta=g\omega$, $dg\wedge\omega=0$, $\mathbf Bg=0$). Then $\mathbf C=\eta^\sharp$ and
$J_0C^\alpha=-a\psi_1J_0|d\alpha|^2$, which has one sign. So (C1) gives $a=0$. $\square$

The rational MHS cases are not treated here. There
$p-\tilde p=-P'(0)\psi_1x^k(Y_k-\langle Y_k\rangle)+\dots$, so $\eta(\mathbf B)$ is a nonconstant line function, and
$d\eta=P'(0)Y_k'\,\sigma$ (note $\mathbf J\cdot\nabla\alpha=P'(0)$ on $S$). The leading coefficient is no longer
fixed by one scalar, and this is where 5b9fce30's exception lives.

**What the leading order gives (case 2, $P'(0)\ne0$, $k\ge2$; a computation, not a theorem).**
- *Data.* Write $\eta=\eta_\alpha d\alpha+\eta_\varphi d\varphi$ on $S$ and $\hat Y=Y_k-\langle Y_k\rangle$. Then
  $\eta(\mathbf B)=P'\psi_1\hat Y$ gives $\eta_\varphi=P'J_0\hat Y$. The closedness defect comes from
  $\nabla x\cdot\operatorname{curl}\mathbf D=-\tilde J^x=\tilde{\mathbf J}\cdot\nabla y=x^kJ^\alpha Y_k'+O(x^{k+1})$, with
  $J^\alpha=P'(0)$ on $S$. It gives $\partial_\alpha\eta_\varphi-\partial_\varphi\eta_\alpha=J_0P'Y_k'$.
  Hence $\partial_\varphi\eta_\alpha=P'\hat Y\,\partial_\alpha J_0$.
- *Single-valuedness.* On each closed line this needs $\hat Y\,\partial_\alpha\langle J_0\rangle_{\rm line}=0$. That holds
  automatically: $\langle J_0\rangle_{\rm line}\propto\oint dl/|\mathbf B|$ is constant on a rational surface of an
  MHS equilibrium with $P'\ne0$ (the Newcomb/Hamada condition for a regular Pfirsch–Schlüter current). So
  $\eta_\alpha=P'\hat Y\int^\varphi\partial_\alpha J_0+\Gamma(\alpha)$, with $\Gamma$ a free line function.
- *Count.* The unknowns are the line functions $Y_k$ and $\Gamma$. The constraints are (B3)
  ($\psi_1\iota_1Y_k'=-U'/(k+1)$, with $U$ linear in $Y_k$ and $\Gamma$) and the scalar (C1). The curl equation at
  order $x^{k-1}$, which fixed everything in the force-free case, is an identity in MHS:
  $(\nabla x\times\mathbf C)\times\mathbf B=-(\mathbf B\cdot\mathbf C)\nabla x$ matches $\nabla(p-\tilde p)$
  exactly.

So the leading order leaves one free line function, and rational MHS needs the next order (as in 5b9fce30). I did
not do it.
