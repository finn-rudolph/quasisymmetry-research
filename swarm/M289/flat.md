# Flat rotation defect on a sheared torus with constant pressure

**CLAIM, internal proof.** Not refereed. It reuses §§1–3 of [X167 continuation.md](../X167/continuation.md)
(ACCEPTED there for a defect that vanishes on one side) with a singular weight, so that a defect which is only
**flat** on the torus is enough. The pressure case of that proof (its §§4–6) is not redone here.

## Setting

A smooth open collar of embedded compact regular magnetic tori $S_s$, $|s|<\delta$, in Euclidean space, $B\ne0$,
$\operatorname{div}B=0$, $J=\operatorname{curl}B$, $J\times B=\nabla p$, $p=p(s)$. $R$ is a Euclidean Killing field,
$$b=[R,B],\qquad j=[R,J],\qquad u=Rs .$$
**Transform shear** at $S_0$: the rotational transform has nonzero derivative at $s=0$ in a finite slope chart.
**Flat on $S_0$**: the field and all its derivatives vanish at every point of $S_0$.

## Theorem F1

Let $b$ be flat on $S_0$, let transform shear hold at $S_0$, and let $p$ be constant for $0\le s<\delta$. Then
$b=0$ and $u=0$ on $0\le s<\delta'$ for some $\delta'>0$. The same holds on the other side when $p$ is constant
there.

Compare [ff24018c](../../knowledge/graph/ff24018c.md), case 2: there $b=0$ on $s<0$ is assumed. Here nothing is
assumed on $s<0$ except smoothness; both sides may be non-symmetric a priori.

## Proof

**Step 0, coordinates and exact identities (X167 §1).** On the collar there are smooth angles with
$B=g(s,\theta)D$, $D=\partial_{\theta_2}+\iota(s)\partial_{\theta_1}$, volume $H\,ds\,d\theta_1d\theta_2$, and
$Hg$ a function of $s$. Exactly,
$$\operatorname{div}b=0,\qquad \operatorname{curl}b=j,\qquad b^s=-Bu,\qquad \int_{S_s}Hu\,d\theta=0. \tag{1}$$
The last is zero flux of the divergence-free $R$ through each torus. On $s\ge0$, $J=\lambda B$ and
$B\lambda=0$; irrational tori are dense by shear, so $\lambda=\lambda(s)$ is smooth and
$$j=\lambda b+\lambda'(s)\,u\,B\qquad(s\ge0). \tag{2}$$

**Step 1, $u$ is flat on $S_0$.** By (1), $Du=-b^s/g$ is flat. In Fourier modes in $\theta$,
$iD_\ell(s)u_\ell(s)$ is flat at $s=0$ for each $\ell\ne0$, $D_\ell=\ell_2+\iota(s)\ell_1$. If $D_\ell(0)\ne0$,
$u_\ell$ is flat. If $D_\ell(0)=0$ then $\ell_1\ne0$ and $D_\ell(s)=\ell_1 s\,(\iota'(0)+O(s))$, so $u_\ell$ is a
flat function divided by $s$ times a nonvanishing smooth function, again flat. Hence
$\partial_s^m u(0,\cdot)$ is constant in $\theta$ for every $m$. Differentiating $\int Hu\,d\theta=0$ $m$ times
at $s=0$ and inducting on $m$ gives $\partial_s^mu(0,\cdot)=0$.

**Step 2, a div–curl estimate with weight $s^{-\tau}$.** Work in $0<s<2d$. Put $A=1/s$ and, for vector fields
$v$ smooth on $s\ge0$, flat on $S_0$ and supported in $s<2d$,
$$L_\tau v=\big(\operatorname{div}v+\tau A\,\nabla s\cdot v,\ \operatorname{curl}v+\tau A\,\nabla s\times v\big).$$
Claim: for $d$ small and all $\tau\ge1$,
$$\sqrt\tau\,\|v/s\|\le C\|L_\tau v\| \tag{3}$$
in $L^2$ of the Euclidean volume, $C$ independent of $\tau$.

With $n=\nabla s/|\nabla s|$, $\rho=A|\nabla s|$ and $v=v_nn+v_\top$, the divergence and $-n\times$ the curl
are $(D_n+\tau\rho+L+Z)(v_n,v_\top)$, where $D_n$ is the metric normal derivative,
$L(z,y)=(\operatorname{div}_{S_s}y,-\nabla_{S_s}z)$ and $Z$ is bounded of order zero (X167 §2; the weight enters
only through the scalar $\tau\rho$ on both components). $D_n^*=-D_n-\operatorname{div}n$, $L^*=L$ up to order
zero, $[D_n,L]$ is first order. Expanding the square and dropping $\|(\tau\rho+L)w\|^2\ge0$,
$$2\|L_\tau v\|^2+C\|v\|^2\ \ge\ \|D_nv\|^2-\tau\!\int(n\rho+\rho\operatorname{div}n)|v|^2-C\|v\|(\|\nabla v\|+\|v\|).$$
There are no boundary terms: $v$ is flat on $S_0$ and vanishes for $s\ge2d$. Now
$n\rho=-|\nabla s|^2/s^2+n(|\nabla s|)/s$, so $-(n\rho+\rho\operatorname{div}n)\ge c/s^2-C/s\ge c/(2s^2)$ for
$s<2d$ small. Extending $v$ by zero across $S_0$ gives a compactly supported smooth field, so
$\|\nabla v\|^2=\|\operatorname{div}v\|^2+\|\operatorname{curl}v\|^2$ and
$\|\nabla v\|\le\|L_\tau v\|+C\tau\|v/s\|$. With $\|v\|\le2d\|v/s\|$,
$$\tfrac c2\tau\|v/s\|^2\le 3\|L_\tau v\|^2+C\tau d\,\|v/s\|^2+Cd^2\|v/s\|^2 ,$$
and (3) follows after fixing $d$ small. The pseudo-convexity that X167 obtains from a large constant $k$ in
$A=e^{-ks}$ comes here from $A'/A=-1/s$.

**Step 3, normalisation.** Suppose $b\ne0$ at points with $s>0$ arbitrarily close to $S_0$. Fix $d$ as in Step 2
with $b\not\equiv0$ on $0<s<d$, a cutoff $\chi(s)$ equal to one on $s\le d$ and zero for $s\ge2d$, and
$$M_\tau=\|\chi s^{-\tau}b\|,\qquad W=\chi s^{-\tau}/M_\tau,\qquad v=Wb,\quad h=Wu,\quad k_1=Wj .$$
$M_\tau<\infty$ and $v,h$ are smooth and flat on $S_0$ because $b,u$ are (Step 1). $\|v\|=1$. A patch with
$|b|\ge c_0$ inside $s\le d''<d$ gives $M_\tau\ge c\,d''^{-\tau}$, so every term containing $\chi'$ (supported in
$d\le s\le2d$) is $O((d''/d)^\tau)$ after normalisation, with any fixed number of derivatives; call such terms
$\epsilon$. By (1), (2),
$$L_\tau v=(\epsilon,\ k_1+\epsilon),\qquad k_1=\lambda v+\lambda' hB,\qquad Bh=-v^s . \tag{4}$$

**Step 4, $\|h\|\le C(\|v\|+\epsilon)$ (X167 §3).** Put $a=Hv^s$, $b_t=H(v^{\theta_1},v^{\theta_2})$. Then
$a_\ell=-i(Hg)D_\ell h_\ell$ and the weighted divergence reads
$(\partial_s+\tau A)a_\ell=-i\ell\cdot(b_t)_\ell+\epsilon_\ell$. If $|\ell_1|\le c_1|\ell|$ with $c_1$ small,
$|D_\ell|\ge|\ell|/C$ and $\|h_\ell\|\le C|\ell|^{-1}\|a_\ell\|$ in $L^2(ds)$. Otherwise
$|D_\ell'|=|\iota'\ell_1|\ge|\ell|/C$ with a fixed sign, and for $f=(Hg)h_\ell$
$$\int D_\ell'|f|^2ds=2\operatorname{Re}\int\bar f\,(D_\ell f)'ds=2\operatorname{Re}\int\bar f\,(ia_\ell)'ds ,$$
with no boundary terms ($f$ flat at $0$, zero for $s\ge2d$). So
$\|h_\ell\|\le C|\ell|^{-1}\|\partial_sa_\ell\|$. Since $A'=-1/s^2<0$,
$\|(\partial_s+\tau A)a_\ell\|^2=\|\partial_sa_\ell\|^2+\tau^2\|Aa_\ell\|^2-\tau\!\int A'|a_\ell|^2\ge\|\partial_sa_\ell\|^2$.
Summing over $\ell\ne0$, and controlling $h_0$ by the others through $\int Hh\,d\theta=0$, gives the bound. It
holds whatever number of rational tori the collar contains.

**Step 5.** By (3), (4) and Step 4, $\sqrt\tau\|v/s\|\le C(\|v\|+\|h\|)+\epsilon\le C'$, so
$1=\|v\|\le2d\|v/s\|\le2dC'/\sqrt\tau$, false for large $\tau$. Hence $b=0$ on some $0\le s<\delta'$, and then
$Bu=0$, so $u$ is constant on the dense irrational tori with zero mean: $u=0$. $\square$

**What is used.** Killing: (1). Constant pressure on the side: (2). Shear: Steps 1 and 4. Flatness: no boundary
terms at $S_0$ and finiteness of $M_\tau$. Nothing is assumed about local shear $\Omega(N,B,[N,B])$.

**What is not proved.** The same statement with $p'\ne0$ on the side. X167 §§4–6 would have to be redone with
$A=1/s$; the scalings in $\tau$ there use a bounded $A$. I expect it to hold under the local shear condition and
did not check it.

## Corollary F2: sheared QS tori of revolution in constant pressure are rotational (smooth)

Let $(B,p)$ be a smooth filling, $S=S_{s_0}$ an interior regular torus whose underlying set is invariant under the
rotations about a line, with rotation field $R$, and $\iota'(s_0)\ne0$. Let $p$ be constant on a neighbourhood of
$S$ (vacuum, or force-free with any smooth $\lambda(s)$). If $S$ is

- transverse QA with finite transform, or
- resonant QS (any helicity; then necessarily QA with $\iota(s_0)=0$),

then $[R,B]=0$ and $Rs=0$ on a neighbourhood of $S$.

*Proof.* Transverse QA: by [5b9fce30](../../knowledge/graph/5b9fce30.md)
([X170 indicial.md](../X170/indicial.md)) at nonzero shear the defect $[R,B]$ is flat on $S$ unless the transform
is rational, $dp\ne0$ on $S$ and $\mathcal I=k(k+1)$; $dp=0$ excludes the exception. Resonant: by
[8115bb9a](../../knowledge/graph/8115bb9a.md) the defect is flat on $S$. Apply F1 on both sides. $\square$

If $p$ is constant on one side only (so $dp=0$ on $S$), the field is rotational on that side; the other side
follows from ff24018c case 1 when $\Omega(N,B,[N,B])$ has no zero on $S$.

Consequence for the brief's (S): with constant pressure near $S$ and $\iota'(s_0)\ne0$, a QS torus of revolution
(transverse QA or resonant) always has a rotational neighbourhood. In this class neither the strict nor the
one-sided smooth version has an example, and the smooth answer equals the analytic one.

## Theorem V: constant $\lambda$ (no shear hypothesis)

Let $J=\lambda B$ with a **constant** $\lambda$ (vacuum included) on a connected open set $W\supset S$, $S$ a
smooth compact surface tangent to $B$. Let $g$ be an orientation-preserving Euclidean isometry with $g(S)=S$ and
$g_*B=B$ at the points of $S$. Then $g_*B=B$ on the component of $W\cap g(W)$ containing $S$. In particular if $S$
is a torus of revolution whose trace $B|_S$ is invariant under the rotations, $B$ commutes with the rotation on a
neighbourhood of $S$.

*Proof.* $w=g_*B-B$ satisfies $\operatorname{curl}w=\lambda w$, $\operatorname{div}w=0$, hence
$\Delta w=-\lambda^2w$, and $w=0$ on $S$. The first-order system is elliptic, so the normal derivative of $w$ on
$S$ is a linear expression in $w$ and its tangential derivatives there: $\partial_nw=0$ on $S$. Unique
continuation for $\Delta+\lambda^2$ from zero Cauchy data on a $C^2$ hypersurface gives $w=0$ near $S$, and
analyticity of $w$ on the connected set finishes. $\square$

With 8115bb9a (a transverse QA torus of revolution, and a resonant QS torus of revolution, have rotation-invariant
traces) this gives: for constant $\lambda$ near $S$, every such QS torus of revolution has a rotational
neighbourhood, sheared or not, rational or not, smooth field. In vacuum a rotational neighbourhood with nested
tori is $c\nabla\phi$, so a **transverse** QA torus of revolution does not exist in a vacuum collar at all.

On a collar with constant $\lambda$ the field is real analytic, so (S) and (A) differ there only through the
field elsewhere, and the field near $S$ is determined by the trace $(S,B|_S)$ (same argument with two fields).
