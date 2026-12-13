# Pilot for X154 · a weighted transverse estimate

**CLAIM, internally checked by hand.** The oscillator calculation below
uses the angular defect equation. It suggests a relative estimate in
the actual curved tube. The missing step is a bound for the scalar
$u$ in [S6 Appendix A](../../../rounds/R22/strategy/strategy.tex#L560).
This is an optional lead.

## Oscillator

Use Cartesian Boozer disk variables $(x,y)=r(\cos\theta,\sin\theta)$,
longitude $\phi$, $D=\partial_\phi+w(r)\partial_\theta$, $w(0)\ne0$,
and $\partial=(\partial_x,\partial_y)$. Take the norm with measure
$r^{-2t}dx\,dy\,d\phi$, $t\ge2$. Functions have compact support in a
small punctured tube or are flat at zero with an outer cutoff.
Constants are independent of $t$. Write $P$ for the angular Fourier
projection onto $|n+w(r)k|\ge\delta$, with modes $e^{i(k\theta+n\phi)}$
and $0<4\delta<\inf|w|$. Then
$$
 \|\partial z\|\lesssim \|z_y\|+\|P z_x\|. \tag{1}
$$

First take constant $w$. At fixed $n$ write $v_m$ for the $m$-th
coefficient of $z$. The coefficients at $k=m\pm1$ of $z_x\pm i z_y$
are $V_{\pm,m}=v_m'\mp m v_m/r$. Integration by parts gives
$$
 \|V_{+,m}\|^2-\|V_{-,m}\|^2=-4mt\|v_m/r\|^2,
 \qquad t\|v_m/r\|\le\|v_m'\|.
$$
For a missing output $k\ge1$, $V_{+,k-1}$ costs at most
$V_{-,k-1}$ in norm, and the latter is at $k-2$ in $P$.
For $k\le-1$ interchange signs and use $k+2$. For $k=0$ the same
comparison through $m=-1$ costs at most three by the second inequality.
Recover $z_x$ using $z_y$ and sum squares. There is no division by a
small magnetic frequency.

For smooth radial $w$, put a smooth cutoff $\chi(n+w k)$ equal to one
on the missing frequencies, supported in $|n+wk|\le2\delta$, on both
members of each comparison. The shifted output is still in $P$ wherever
the cutoff is supported. The integration by parts adds
$4m\int r^{-2t-1}r\chi\partial_r\chi\,|v_m|^2\,dr$ to the difference
of squared norms, with the previous right side weighted by $\chi^2$.
For $k=0$ the cutoff is constant. Otherwise $|mk|\le2m^2$ for the chosen
neighbor $m$. The total error is bounded by
$C\sup|rw'|\,\|\partial z\|^2$, absorbed by shrinking the tube.

## Why the missing frequencies are the relevant ones

Use [S6's disk](../../../rounds/R22/strategy/strategy.tex#L797)
with $\psi=r^2/2$, $K=\partial_\phi$, $D=\mathcal J B$ as operators,
$F=|B|^2$, $g=\mathcal J(0)>0$.
Assume a circular core, constant first jet parameters $a,d=1/a,\sigma$
as in S6 line 826, and unit axial strength. Let
$\mathcal L_K\alpha=-h_\psi\,d\psi$, so $D h_\psi=0$. This subscript
denotes the coefficient in flux units. In S6 lines 560–578 use
$v=K-R$, $f=\alpha(v)/A$, $U=v-fK$, $u=U(p+F/2)$, and
$\xi=A\,df+(1-f)h_\psi\,d\psi$. Define
$$
 z=d\,U\cdot L,\qquad G=(\mathrm d U^\flat)_{xy},\qquad
 H=\partial_\theta h_\psi,\qquad D H=0 .
$$
Here $d$ in $z$ is the constant shape coefficient, $L$ the field-line
binormal. In this section $G$ denotes a disk curl. The leading relations
to check are
$$
 |z_y|+|G-z_x|+
 |(D+2w\sigma)G-\mathcal J(1-f)H|
 \le C\big(|\partial u|+|U|+|DU|+r|\partial z|\big). \tag{2}
$$

Indeed $U=uN_f/(F\kappa)+zL/d$. At the core
$X_x=aN_f+d\sigma L$, $X_y=dL$, $X_\phi=gT$. Thus the leading
components of $U$ in the disk basis are
$u/(a F\kappa)$ and $z/d^2-\sigma u/(a F\kappa)$.
In the divergence formula, $\partial_\phi=D-w\partial_\theta$
costs $O(|DU|+|U|+r|\partial U|)$ and S6 bounds $\operatorname{div}U$.
This gives the $z_y$ bound. The leading covariant disk pair is
$(a u/(F\kappa)+\sigma z,z)$, giving the $G$ bound. Evaluating
coefficients at the core in these differentiated formulas costs
$O(r|\partial U|+|U|)$.

Since $U\perp B$, S6's strain equation gives
$$
 \mathcal L_D U^\flat
   =\mathcal J\big(-\xi+2\langle U,\mathrm d B\rangle
                        -(u/A)K^\flat\big)
$$
with the Cartesian differential of $B$. Take the disk curl. On the left
it is $DG$ because $D$ has constant longitudinal coefficient and zero disk
divergence. In $-\mathrm d(\mathcal J\xi)$ the derivative of $h_\psi$
gives $+\mathcal J(1-f)H$ in the disk. All other terms cost
$O(|U|+|DU|)$ since $\xi=O(|U|+|DU|)$,
$df\wedge d\psi=\xi\wedge d\psi/A$, and $A=A(\psi)$.
The $K^\flat$ term has zero disk coefficients at the core.
To evaluate $\mathcal J\langle U,\mathrm d B\rangle$ differentiate
$DX$ and use $U\perp B$. On the core $\partial_\phi X_y=0$
and $\partial_\phi X_x$ is tangent. This gives the leading disk pair
$(wz,-w(a u/(F\kappa)+\sigma z))$. Its curl multiplied by two
supplies $-2w\sigma z_x$ up to the errors in (2).

## Relative estimate

Put a common radial cutoff on $U,u,z,G,H$, retaining $f$ as a
coefficient. In the following bounds add outer cutoff errors supported
where the cutoff varies. These have weighted norm $O(r_1^{-t})$ if
$r\ge r_1>0$ there. The cutoff commutes with $D$. Let $E$ denote the
norm of the right side of (2). Pair (2) with $H$, using skewness of
$D$, $DH=0$ and $\mathcal J(1-f)>c>0$ on a sufficiently small tube.
Then $\|H\|\lesssim \|G\|+E$. On applying $P$, the constant part
$gH$ vanishes, so
$$
 \|PG\|\lesssim E+\sup r\,\|H\|
$$
by the lower bound for $|i(n+wk)+2w\sigma|$ on $P$.
Equations (1)–(2) now give
$\|\partial z\|+\|H\|\lesssim\|\partial u\|+\|U\|+\|DU\|$
after absorbing the small-radius terms. Finally
$$
 \|DU\|^2\le\|U\|\|D^2 U\|
 \lesssim \|U\|(\|\partial u\|+\|DU\|+\|U\|).
$$
This uses S6 line 576 and $|\partial_\phi u|\lesssim
|DU|+|U|+r|\partial u|$. The radial inequality
$t\|U/r\|\le\|\partial U\|$ absorbs the remaining lower terms.
Thus the proposed bound is
$$
 \|\partial U\|+\|\partial_\theta h_\psi\|
       \lesssim \|\partial u\|+O(r_1^{-t}).
$$
This argument uses no a priori derivative bound on the defect at resonance.
It leaves the elliptic estimate for $u$ open. In particular, a logarithm
of the Boozer radius can have elliptical level sets in the physical
normal plane. The usual circular radial estimate cannot be assumed
in those variables.
