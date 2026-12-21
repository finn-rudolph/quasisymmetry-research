# Flat rotation defect on a sheared torus

**CLAIM, internal proof.** Not refereed. Theorem F says that the continuation theorem of
[X167 continuation.md](../X167/continuation.md) (ACCEPTED there, [ff24018c](../../knowledge/graph/ff24018c.md))
holds when the rotation defect is only **flat** on the torus, with nothing assumed on either side. Two proofs:
(a) both cases, from X167's proof with a second cutoff; (b) the constant-pressure case again, self-contained, with
the weight $s^{-\tau}$.

## Setting

A smooth open collar of embedded compact regular magnetic tori $S_s$, $|s|<\delta$, in Euclidean space, $B\ne0$,
$\operatorname{div}B=0$, $J=\operatorname{curl}B$, $J\times B=\nabla p$, $p=p(s)$. $R$ is a Euclidean Killing field,
$$b=[R,B],\qquad j=[R,J],\qquad u=Rs .$$
**Transform shear** at $S_0$: the rotational transform has nonzero derivative at $s=0$ in a finite slope chart.
**Flat on $S_0$**: the field and all its derivatives vanish at every point of $S_0$.

## Theorem F

Let $b=[R,B]$ be flat on $S_0$. Then $b=0$ and $u=0$ on a one-sided neighbourhood $0\le s<\delta'$ of $S_0$ if
either

1. $\Omega(N,B,[N,B])$ has no zero on $S_0$, $N=\nabla s/|\nabla s|^2$ (local shear condition), with arbitrary
   $p(s)$, or
2. transform shear holds at $S_0$ and $p$ is constant for $0\le s<\delta$.

The same holds on the side $s\le0$. Compare ff24018c: there $b=0$ on $s<0$ is assumed. Here nothing is assumed
on the other side except smoothness; both sides may be non-symmetric a priori. Local shear implies transform shear
(X167 §1, (2)).

## Proof (a): X167's proof with a second cutoff

**$u$ is flat on $S_0$.** This is Step 1 of proof (b) below; it uses transform shear only.

X167 takes $W=\chi e^{-\tau\Phi}/M_\tau$, $\Phi'=A=e^{-ks}$, with $\chi=1$ near $s=0$, and uses $b=u=0$ on $s<0$
in one place only: the terms where a derivative falls on the negative-side transition of $\chi$ vanish (its §3,
"The terms with $\chi'$ times $b$ or $u$ vanish on the negative side"). Every other step is an identity or an
estimate for the compactly supported $v=Wb$, $h=Wu$, $k_1=Wj$, $r=Wr_0$, $q=Wq_0$: the exact relations (6)–(8)
contain no derivative of $W$ on $r_0,q_0$ (they come from brackets with the tangent $B,J$), and $r,q$ enter the
estimates only through $Br,Tr,BQ,TQ$, which (6)–(8) express by $v,h,k_1$.

Replace $\chi$ by $\chi_\sigma\chi$, where $\chi$ now equals one on $0\le s\le d$ and vanishes for $s\ge2d$, and
$\chi_\sigma(s)=\chi_0(s/\sigma)$ vanishes for $s\le\sigma$ and equals one for $s\ge2\sigma$. Assume $b\ne0$ at
points with $s>0$ arbitrarily near $S_0$; fix $d$ and a patch in $s\le d'<d$ with $|b|\ge c_0$, so
$M_{\tau,\sigma}\ge c\,e^{-\tau\Phi(d')}$ for all small $\sigma$. All quantities are supported in
$\sigma\le s\le2d$. The error terms are now of two kinds:

- upper cutoff: as in X167, $O(e^{-\tau(\Phi(d)-\Phi(d'))})$ with any fixed number of derivatives;
- lower cutoff: derivatives $\chi_\sigma^{(i)}=O(\sigma^{-i})$, $i\le m+2$ for the fixed order $m$ of X167 §5,
  times derivatives of $b,u$ on $\sigma\le s\le2\sigma$, which are $O_N(\sigma^N)$ by flatness, times
  $e^{-\tau\Phi}/M_{\tau,\sigma}\le C(\tau)$. For fixed $\tau$ they tend to zero as $\sigma\to0$.

X167's argument yields a contradiction for one sufficiently large $\tau$, given error terms of the size of its
upper-cutoff terms at that $\tau$. Fix such a $\tau$, then take $\sigma$ so small that the lower-cutoff terms are
smaller than the upper ones. The constants in X167's estimates (4), (9)–(20) are those of the fixed collar and do
not depend on $\sigma$. Contradiction; so $b=0$ on $0\le s<\delta'$, then $Bu=0$ and $u=0$. $\square$

## Proof (b): case 2 with the weight $s^{-\tau}$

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

**What is not proved.** A torus where $\Omega(N,B,[N,B])$ has a zero and $p$ is not constant on the side: this is
[ae364b1c](../../knowledge/graph/ae364b1c.md), in flat form. Proof (b) is not extended to pressure (X167 §§4–6
use a bounded $A$ in their powers of $\tau$); proof (a) covers pressure under the local shear condition.

## Corollary F2: sheared QS tori of revolution are rotational (smooth)

Let $(B,p)$ be a smooth filling, $S=S_{s_0}$ an interior regular torus whose underlying set is invariant under the
rotations about a line, with rotation field $R$, and $\iota'(s_0)\ne0$. Let $S$ be

- (T) transverse QA with finite transform, **not** in the exceptional case
  [rational transform, $dp\ne0$ on $S$, $\mathcal I=k(k+1)$ for an integer $k\ge2$] of
  [5b9fce30](../../knowledge/graph/5b9fce30.md), or
- (R) resonant QS (any helicity; then QA with $\iota(s_0)=0$, $dp=0$ on $S$ and $B=G\rho^{-2}\partial_\phi$ on
  $S$, [8115bb9a](../../knowledge/graph/8115bb9a.md)).

Then on each side of $S$ on which either $p$ is constant near $S$ or $\Omega(N,B,[N,B])$ has no zero on $S$,
$[R,B]=0$ and $Rs=0$ near $S$. In particular:

- **(F2a)** $p$ constant near $S$ (vacuum, or force-free with any smooth $\lambda(s)$): $B$ is rotational on a
  neighbourhood of $S$. The exception in (T) does not occur since $dp=0$.
- **(F2b)** any smooth pressure, $\Omega(N,B,[N,B])$ without zero on $S$: $B$ is rotational on a neighbourhood
  of $S$.

*Proof.* (T): by 5b9fce30 ([X170 indicial.md](../X170/indicial.md)) at nonzero shear the defect $[R,B]$ is flat on
$S$ outside the exception. (R): by 8115bb9a the defect is flat on $S$. Apply Theorem F on each side. $\square$

What stays open for a QS torus of revolution with shear, smooth field:

- the exception in (T), where the indicial argument of 5b9fce30 allows a defect of finite order $k\ge2$ on
  $S$;
- a side with nonconstant pressure where $\Omega(N,B,[N,B])$ has a zero on $S$ (ae364b1c).

A side on which all lines close does not occur here: with $\iota'(s_0)\ne0$, $\iota$ is strictly monotone near
$s_0$ on both sides. Helicities other than QA on a transverse torus of revolution are not covered by 8115bb9a: their trace
need not be rotation-invariant, and they belong to the general case.

Consequence for the brief's (S): the smooth one-sided version (rotation on one side of a sheared QS torus, lost
on the other) is excluded whenever the far side has constant pressure near $S$ or $\Omega\ne0$ on $S$
(ff24018c), and Theorem F excludes in the same cases a torus of revolution whose two sides are both
non-symmetric. The flexibility of smooth fields that produced [5a842a33](../../knowledge/graph/5a842a33.md) is
not available at such a torus.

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
neighbourhood, sheared or not, rational or not, smooth field. In a vacuum **filling** a rotational field with nested tori is $c\nabla\phi$, so a transverse QA torus of
revolution cannot lie in a connected vacuum region that reaches the axis. (In a vacuum collar around a
current-carrying core it can; the field is then rotational near it.)

On a collar with constant $\lambda$ the field is real analytic, so (S) and (A) differ there only through the
field elsewhere, and the field near $S$ is determined by the trace $(S,B|_S)$ (same argument with two fields).
