# J2 (shear at the flat frontier) at Lean-ready detail

M286, 20 December 2026. An independent re-derivation of
[M280 B4.5_shear.md](../M280/proofs/B4.5_shear.md), from the equations on. Where I keep M280's
argument I say so and give the lemma form. Where I change it (§0.4, L0, A.3–A.5, Step C's Θ, the
t-form of Lemma T with an explicit boundary term, D-shape by the inverse function theorem, the
transfer), the change is written out in full.

**Evidence level.** Hand derivation, internally checked. The orchestrator ran my check script
[j2_check.py](j2_check.py) once ([j2_check.txt](j2_check.txt)). Run 1 confirmed three things:
* the exact identities of Part A, including Step B's coefficients, C′, Lemma T, D4 and D5;
* the GS 2-jet statement B1;
* Step C against a direct return angle, in general strength (rel ≤ 9.2e-23).

Run 1's failures were all script bugs. They are explained in [result.md](result.md) and fixed. B2 and D4(ii) at full
precision await run 2 (`j2_check_2.txt`). The identities used below were also checked exactly by the brief's
[first_test.txt](brief/first_test.txt) and M280's [shear_algebra.txt](../M280/shear_algebra.txt). M280's referee
rechecked them in [REVIEW.md](../M280/REVIEW.md) (J2 ACCEPTED).

---

## 0. Conventions, hypotheses, one transfer principle

**0.1 Coordinates** (as in Lean's `Meridian`, `ZeroJoinMeridian.lean:23`). Origin $o$, unit axis $e$,
$R=$ `rotationField o e` $=e\times(x-o)$, $\rho=|R|$, $E=R/\rho$ (the unit $e_\phi$), $x=\rho^2$,
height $z=\langle x-o,e\rangle$, $e_\rho$ the unit radial vector. $T_v=$ `rotatePoint o e v`, with
$\frac{d}{dv}T_vx=R(T_vx)$, so the azimuth $\phi$ increases along $R$. For a rotation-invariant $f$:
$\partial_\rho f:=Df\cdot e_\rho$ and $\partial_zf:=Df\cdot e$. Since $De_\rho\,e_\rho=De_\rho\,e=0$, we get
$\partial_\rho\partial_\rho f=D^2f(e_\rho,e_\rho)$ and $\partial_z\partial_\rho f=D^2f(e_\rho,e)$.

**0.2 Band data** (B4.1, B4.5 §1). $V,B,p,s,I$, the family $\mathcal X(t,u)=X_t(u)$, the rows
$b_i,c_i$, the primitive vector $\mathbf k=(N,M)$ (bold, to separate it from the curvature $k$), and
$Z$, $A$, $w$ from B4.1a. Normalizations of B4.5 §1: the known side is
$U_-=\{x\in V:s(x)<t_0\}$, with $Z=R$ on every $S_t$, $t<t_0$; and $w>0$ on $I$. Put
$\tau(t)=\int_{t_0}^tw$ and $\Psi=\tau\circ s$, so $\nabla\Psi=B\times Z$ and $\Psi\circ\mathcal X(t,u)=\tau(t)$.
The profiles as functions of $\Psi$: $\hat A=A\circ\tau^{-1}$ and $\hat p=p\circ\tau^{-1}$, smooth near $0$
($p$ is constant on leaves), and $a=\hat A^2$. Primes on profiles are $d/d\Psi$. I drop the hats.

**0.3 Frame.** On $\overline{U_-}$ near $S_0$: $G=|\nabla\Psi|$, $N_\perp=\nabla\Psi/G$, $X=\nabla\Psi/G^2$,
$\ell=1/G$, $T=E\times N_\perp$, $k=\langle DT\,T,N_\perp\rangle$, $b=G/\rho$, $\omega=A/(\rho G)$. Lean
has the same objects for `Meridian.reference o e Ψ A` (orbit mean $\psi$ of $\Psi$), which is defined and
rotation-invariant on a two-sided invariant neighbourhood $U_0$ of $S_0$. On $\overline{U_-}\cap U_0$
it equals $\Psi$, because $\Psi$ is invariant there (B4.1c), so all values and jets on $S_0$ agree.
The sign conventions are fixed once: $\nabla_TT=kN_\perp$ and $\nabla_TN_\perp=-kT$ (`Meridian.dT_T`,
`dN_T`). Since $R\times\nabla\Psi=\rho G\,T$, the field on the known side is
$B=(R\times\nabla\Psi+AR)/\rho^2=bT+(A/\rho)E$, with $b>0$, and in cylindrical components
$$B=(\Psi_z/\rho,\ A/\rho,\ -\Psi_\rho/\rho),\qquad xF=\Psi_\rho^2+\Psi_z^2+a(\Psi).\tag{F}$$
So $T$ is the direction of the poloidal field. $k$ does not depend on the orientation of $T$.

**0.4 Lemma Cl (closure transfer).** Let $W\supseteq S_0$ be open and $g,h\in C^\infty(W)$ with
$g=h$ on $W\cap U_-$. Then $D^jg=D^jh$ on $S_0$ for every $j$.
*Proof.* $D^jg=D^jh$ on the open set $W\cap U_-$. $S_0\subseteq\overline{W\cap U_-}$ because
$\mathcal X(t,u)\to\mathcal X(t_0,u)$ as $t\uparrow t_0$. Then use continuity of $D^jg-D^jh$
(Mathlib `Set.EqOn.of_subset_closure`). $\square$
Every "limit from the known side" below is an instance of Cl, so **no one-sided calculus is needed in
Lean**: $\Psi$, $F$, $r$, $\kappa$ and the reference objects are smooth on two-sided sets, and identities
proved on $U_-$ pass to $S_0$ with all their derivatives.

**0.5 Hypotheses.**
* (H1) $(\operatorname{curl}B)\times B=\nabla p$ on $V$. Hence $\nabla_BB=\nabla(p+F/2)$ (vector identity
  $B\times\operatorname{curl}B=\nabla(F/2)-\nabla_BB$).
* (H2) `HasFluxStrengthJet B X t₀ 2`. B4.5 assumes it for every $n$; only $n=2$ is used.
* J1 items 1–7 and (N) of [B4.5_J1.md](../M280/proofs/B4.5_J1.md) (ACCEPTED by M280's referee). They
  use (H2) at order 1 only.

---

## 1. L0: from `HasFluxStrengthJet` to a flux polynomial with a flat remainder

**L0.** Under (H2) there are constants $\Phi_0>0$, $\Phi_1$, $\Phi_2$ such that
$r:=F-\Phi(\Psi)$, with $\Phi(q)=\Phi_0+\Phi_1q+\Phi_2q^2/2$, satisfies $r=0$, $Dr=0$, $D^2r=0$ at every
point of $S_0$.

*Proof.*
1. Put $\varphi_j=\partial_t^jF(X_tu)|_{t_0}$, $j\le2$. These are independent of $u$ by (H2).
   `iteratedDeriv` at the interior point $t_0$ is local.
2. Choose $\Phi_0=\varphi_0$, $\Phi_1=\varphi_1/\tau'(t_0)$ and
   $\Phi_2=(\varphi_2-\Phi_1\tau''(t_0))/\tau'(t_0)^2$, with $\tau'(t_0)=w(t_0)>0$. Then
   $\partial_t^j[\Phi(\tau(t))]_{t_0}=\varphi_j$ for $j\le2$.
3. $\varrho(t,u):=r(\mathcal X(t,u))=F(X_tu)-\Phi(\tau(t))$ has $\partial_t^j\varrho(t_0,u)=0$ for
   $j\le2$ and all $u$. Differentiating these identities in $u$ gives
   $\partial_t^j\partial_u^\alpha\varrho(t_0,u)=0$ whenever $j\le2$ (any $\alpha$). So every partial
   derivative of $\varrho$ of total order $\le2$ vanishes on $\{t_0\}\times\mathbb R^2$.
4. Near $x_0\in S_0$, $r=\varrho\circ(\tau_{\rm loc},\upsilon)$ with the smooth local inverse of B4.1 L1.
   By the chain rule ($Dr(x_0)=0$ and $D^2r(x_0)=0$): use `iteratedFDeriv_comp`
   (Mathlib/Analysis/Calculus/ContDiff/Comp.lean, Faà di Bruno form), or `fderiv_comp` twice. $\square$

$\Phi_0>0$ because $F>0$. **This answers the brief's question (3):** the definition gives exactly
the zero 2-jet that Step A uses. The coefficient $\Phi_2$ is not $\varphi_2/w^2$; the $\tau''$ term
matters but drops out of everything below, since only $P_1=p''(0)+\Phi_2/2$ enters.

Notation: $P(q)=p'(q)+\Phi'(q)/2$, so $\nabla(p+F/2)=P(\Psi)\nabla\Psi+\tfrac12\nabla r$,
$P_0=P(0)=p'(0)+\Phi_1/2$ and $P_1=P'(0)=p''(0)+\Phi_2/2$.

---

## 2. Step A: the first integral to first order

Let $\kappa:=\Psi_\rho/\rho+P(\Psi)\,x/2$, smooth on $V$ near $S_0$ (off the axis).

**A.1 (vertical force balance).** On $U_-$: $B\cdot\nabla\kappa=-\tfrac12\partial_zr$.
*Proof.* $\langle\nabla_BB,e\rangle=B\cdot\nabla B_z$ ($e$ constant), with $B_z=-\Psi_\rho/\rho$, so
$B\cdot\nabla(\Psi_\rho/\rho)=-\partial_z(p+F/2)=-P\Psi_z-\tfrac12\partial_zr$. Also
$B\cdot\nabla x=2\rho B_\rho=2\Psi_z$ and $B\cdot\nabla\Psi=0$, so $B\cdot\nabla(Px/2)=P\Psi_z$. The
identity $B\cdot\nabla\kappa+\tfrac12\partial_zr+\langle\nabla_BB-\nabla(p+F/2),e\rangle=0$ holds for every
axisymmetric field of the form (F). Checked symbolically in [j2_check.py](j2_check.py) Part A
(OK in run 1); it is three lines by hand. $\square$

**A.2.** $\mathcal E:=B\cdot\nabla\kappa+\tfrac12\partial_zr$ is smooth on $V$ and $0$ on $U_-$. By Cl,
$\mathcal E=0$ and $D\mathcal E=0$ on $S_0$. By L0, $\partial_zr=\langle\nabla r,e\rangle$ has
$\partial_zr=0$ and $D(\partial_zr)=D^2r(e,\cdot)=0$ on $S_0$. Hence
$$B\cdot\nabla\kappa=0\quad\text{and}\quad D(B\cdot\nabla\kappa)=0\quad\text{on }S_0. \tag{A.2}$$

**A.3 ($\kappa=K_0$ on $S_0$).** $\kappa$ is $R$-invariant on $U_-$ (B4.1c), so $R\cdot\nabla\kappa=0$ on
$U_-$, and on $S_0$ by Cl. At $x\in S_0$, $B(x)$ and $R(x)$ span $T_xS_0=\operatorname{range}DX_{t_0}(u)$:
$B\times R=\nabla\Psi\ne0$ there. So $D_u[\kappa(X_{t_0}u)]=D\kappa\circ DX_{t_0}(u)=0$ on $\mathbb R^2$,
and $u\mapsto\kappa(X_{t_0}u)$ is constant (`is_const_of_fderiv_eq_zero`). Call the constant $K_0$; it is
J1.4's $K_0$. This replaces "constant on the connected $S_0$" by a statement in the chart.

**A.4 (the commutator, no explicit formula needed).** On $U_-$: $[X,B]\Psi=X(B\Psi)-B(X\Psi)=0-B(1)=0$.
So $[X,B]$ is tangent to the leaves, and $[X,B]=\mu B+\nu R$ with $\mu,\nu$ smooth near $S_0$
(solve with the Gram matrix of $(B,R)$, invertible near $S_0$). Since $R\kappa=0$ on $U_-$:
$$B(X\kappa)=X(B\kappa)-[X,B]\kappa=X(B\kappa)-\mu\,B\kappa\qquad\text{on }U_-.$$
Lean: `fderiv_apply_lieBracket` (as in `Meridian.bracket_XT_flux`), with the convention
`lieBracket 𝕜 V W x = fderiv W x (V x) - fderiv V x (W x)`. Alternatively the explicit
$\mu=X\log b+\ell k$, which follows from `Meridian.bracket_XT` ($[X,T]=\ell k\,T$) and `commute_RX`
($[X,R]=0$), using $B=bT+(A/\rho^2)R$ with invariant coefficients. M280 states this form; it is right
but not needed.

**A.5 ($X\kappa=K_1$ on $S_0$).** By Cl and (A.2), at $S_0$:
$B(X\kappa)=D(B\kappa)\cdot X-\mu\,B\kappa=0$. Also $R(X\kappa)=0$ on $U_-$: $\kappa\circ T_v=\kappa$ and
$X\circ T_v=DT_v\,X$ ($\Psi\circ T_v=\Psi$ on $U_-$, and $T_v$ is an isometry), so $(X\kappa)\circ T_v=X\kappa$
and the $v$-derivative at $0$ is $R(X\kappa)$. By Cl, also on $S_0$. As in A.3,
$u\mapsto(X\kappa)(X_{t_0}u)$ is constant; call it $K_1$.

**A.6 ($\Xi$ has zero 1-jet).** Put $h=\kappa-K_0-K_1\Psi$ and
$$\Xi:=\Psi_\rho-\rho\big(K_0+K_1\Psi-(P_0+P_1\Psi)x/2\big)=\rho\,h-\tfrac12\rho x\big(P(\Psi)-P_0-P_1\Psi\big).$$
On $S_0$: $h=0$; $D(h\circ\mathcal X)(t_0,u)$ has $u$-part $0$ ($h(X_{t_0}u)\equiv0$) and $t$-part
$Dh\cdot\partial_t\mathcal X=w\,Xh+Dh\cdot(\text{tangent})=0$, because $\partial_t\mathcal X=wX+(\text{tangent})$
($D\Psi\,\partial_t\mathcal X=w$) and $Xh=K_1-K_1=0$. $D\mathcal X$ is bijective (B4.1 L1), so $Dh=0$.
The second term is $O(\Psi^2)$, so its 1-jet is zero too. Product rule. $\square$

This is the only place where order three is needed: A.2 uses $D^2r=0$.

---

## 3. Step B: the profile equations at the join

**B.1.** $\Upsilon:=\Psi_\rho^2+\Psi_z^2-x(\Phi_0+\Phi_1\Psi)+a(\Psi)$ equals $x(\Phi_2\Psi^2/2+r)$ on $U_-$ by
(F). By Cl and L0, $\partial_\rho\Upsilon=0$ on $S_0$.

**B.2 (pointwise algebra).** Fix $x_0\in S_0$ and write $\rho,x$ for its values. At $x_0$:
* $\Psi=0$, $\Psi_\rho=f:=\rho U_0$ with $U_0=K_0-P_0x/2$ (A.3), and $\Psi_z^2=c(x)$, where
  $c(x):=x\Phi_0-a_0-xU_0^2$ (by (F) and $F=\Phi_0$);
* $\partial_z\Xi=0$ gives $\Psi_{\rho z}=\rho(K_1-P_1x/2)\Psi_z$, and $\partial_\rho\Xi=0$ gives
  $\Psi_{\rho\rho}=K_0-\tfrac32P_0x+\rho(K_1-P_1x/2)f$;
* $\partial_\rho\Upsilon=2\Psi_\rho\Psi_{\rho\rho}+2\Psi_z\Psi_{\rho z}-2\rho\Phi_0-(x\Phi_1-a_1)\Psi_\rho$, with
  $a_1=a'(0)$.

Substituting (only $\Psi_z^2$ occurs) and dividing by $\rho$: $0=\mathcal B(x)$, where
$$\mathcal B(x)=2U_0(K_0-\tfrac32P_0x)+2(K_1-\tfrac12P_1x)(x\Phi_0-a_0)-2\Phi_0-(x\Phi_1-a_1)U_0=q_0+q_1x+q_2x^2,$$
$$q_2=\tfrac32P_0^2-P_1\Phi_0+\tfrac12\Phi_1P_0,\quad q_1=-4K_0P_0+2K_1\Phi_0+P_1a_0-\Phi_1K_0-\tfrac12a_1P_0,\quad q_0=2K_0^2-2a_0K_1-2\Phi_0+a_1K_0.$$
These are exactly M280's three lines (B), all with the sign shown (by hand; j2_check Part A). Lean:
`ring` after `field_simp`.

**B.3.** $\mathcal B(x(x_0))=0$ for all $x_0\in S_0$, and $x(S_0)=[x_-,x_+]$ with $x_-<x_+$ (J1.5). A
quadratic with infinitely many roots is zero (`Polynomial.eq_zero_of_infinite_isRoot`, or three
points and Vandermonde). So $q_0=q_1=q_2=0$: this is **(B)**.

**B.4 (B′, unit strength).** If $\Phi_0=1$ and $\Phi_1=0$: $q_2=0$ gives $P_1=\tfrac32P_0^2$. $q_0=0$ gives
$K_1=(2K_0^2-2+a_1K_0)/(2a_0)$ ($a_0\ne0$ by J1.3). Then $a_0q_1=0$ is
$a_1(a_0P_0-2K_0)=4K_0^2-4-8a_0K_0P_0+3a_0^2P_0^2$. Unit (B) is $-2\times$, $1\times$, $-1\times$ M181's three
ODEs $aK'-\tfrac12a'K=K^2-1$, $2K'+aP'-\tfrac12a'P=4KP$, $P'=\tfrac32P^2$.

**Assessment.** Sound as it stands. M280's commutator form of A.4 is correct (it is Lean's
`bracket_XT`); A.4–A.5 above are the version with fewer inputs.

---

## 4. Step C: the shear formula for the actual field

**C.0 (the object).** Let $\chi$ be the product chart of B4.5 §1 for the reference $\psi$,
$\gamma_\psi(m):=\chi(\psi,m,0)$, $m\in\mathbb R/L\mathbb Z$, and
$$\Theta(\psi):=\int_0^L\omega(\gamma_\psi(m))\,|\partial_m\gamma_\psi(m)|\,dm,\qquad\psi\in[-\epsilon_0,\epsilon_0].$$
The integrand is smooth on $[-\epsilon_0,\epsilon_0]\times[0,L]$, so $\Theta\in C^\infty$ (two-sided). For
$\psi\le0$, $\gamma_\psi$ is the meridian of $S_{\tau^{-1}(\psi)}$ in the half-plane $\phi=0$,
traversed once ($\chi$ is a diffeomorphism and $\psi\circ\chi=\psi$). So $\Theta(\psi)$ is the actual
azimuthal advance per poloidal circuit there, and $\Theta'(0^-)=\Theta'(0)$.
(M280 says "Θ is smooth in ψ on the known side up to S_0". This is the precise form.)

**C.1 (transport).** $\Theta'(\psi)=\int_0^L(X\omega-\ell k\,\omega)(\gamma_\psi)\,|\partial_m\gamma_\psi|\,dm$.
*Proof.* Differentiate under the integral (smooth integrand on a compact set:
`intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le`). $\partial_\psi\gamma=X\circ\gamma$,
so $\partial_\psi\partial_m\gamma=DX(\partial_m\gamma)$. $\partial_m\gamma=\pm|\partial_m\gamma|T$, since it lies
in the half-plane and is tangent to a level. Then
$\partial_\psi|\partial_m\gamma|=|\partial_m\gamma|\,\langle DX\,T,T\rangle=|\partial_m\gamma|\,\ell\langle DN_\perp T,T\rangle
=-\ell k|\partial_m\gamma|$ (`dN_T`). $\square$

**C.2 (three facts on $S_0$; J1 §3).** With $G^2=x\Phi_0-a_0$ on $S_0$:
* (F1) $Xx=2\rho\Psi_\rho/G^2=2xU_0/G^2$;
* (F2) $X(G^2)=\Phi_0Xx+x\Phi_1-a_1$: $G^2=xF-a(\Psi)$ on $U_-$, so by Cl
  $X(G^2)=F\,Xx+x\,XF-a'$, and $XF=\Phi'(\Psi)+Xr=\Phi_1$ on $S_0$ (L0);
* (F3) $\ell k=P_0x/G^2+a_0U_0/G^4$: from (N), $b^2(k-\eta z_*)=P_0G$, with $b^2=G^2/x$, $\eta=a/G^2$ and
  $z_*=U_0/G$.

*Remark (M286).* (N) needs no more than the 1-jet of $\Psi$ on $S_0$. On $S_0$, $\nabla_BB$ involves
only derivatives of $B$ along $B$, which is tangent to $S_0$. $B\cdot\nabla_BB=\tfrac12B\cdot\nabla F=0$,
the $E$-component is $bTA/\rho=0$, and the $e$-component is $P_0\Psi_z$ (from $\kappa=K_0$). So
$\nabla_BB=\lambda N_\perp$ with $\lambda N_z=P_0GN_z$, and $\lambda=P_0G$ because the zeros of $N_z$
(the two turns) are isolated. M280's referee observed the same numerically ("the family curve
satisfies the order-two condition").

**C.3 (algebra).** $X\log\omega=A'/A-Xx/(2x)-X(G^2)/(2G^2)$. With (F1)–(F3) and $a'=2AA'$:
$$X\log\omega-\ell k=\frac{x}{AG^4}\Big[(A'\Phi_0-\tfrac12\Phi_1A)(x\Phi_0-a)+A(aP_0-2\Phi_0K_0)\Big].$$
Unit strength: $\frac{x}{AG^4}\big(A'(x-a)+A(aP_0-2K_0)\big)$, M280's line. Lean: `field_simp; ring`.

**C.4 (from arclength to the cubic).** On $S_0$ ($\psi=0$, $|\partial_m\gamma_0|=1$) the integrand
$\omega(X\log\omega-\ell k)$ is a function of $x$ alone. By J1.6, $\gamma_0$ is two open arcs plus the two
turns (a null set). On each arc $x$ is strictly monotone with $|dx/dl|=2\rho\sqrt{c(x)}/G$, so each
arc contributes the same $\int_{x_-}^{x_+}\cdots\,G\,dx/(2\rho\sqrt c)$. (Lean: the change of variables
on an open interval, `MeasureTheory.integral_image_eq_integral_abs_deriv_smul`, for an
integrable integrand.) Hence
$$\Theta'(0)=\int_{x_-}^{x_+}\frac{(A'\Phi_0-\tfrac12\Phi_1A_0)(x\Phi_0-a_0)+A_0(a_0P_0-2\Phi_0K_0)}{(x\Phi_0-a_0)^2\sqrt{c(x)}}\,dx.\tag{C$_\Phi$}$$
Then substitute $x=m(1+e\cos t)$ (§6.1). With $dx/\sqrt c=\lambda_0(\sqrt m/L)\,dt/\sqrt{u+v}$ the integrand
in $t$ is smooth on $[0,\pi]$, so no improper integral remains.

**Assessment.** Sound. Two points are made precise: the definition of Θ in C.0, and the fact that
every input of C.2 is an S₀-value of a two-sided smooth function (Cl). The formula uses (H2) at order 1
only.

---

## 5. Step C′: reduction to unit strength

With $\lambda_0=\Phi_0^{-1/2}$ and $r_\Phi=\Phi_1/(2\Phi_0)$, the tilde variables are
$\tilde K_0=\lambda_0K_0$, $\tilde P_0=\lambda_0P_0$, $\tilde a_0=\lambda_0^2a_0$, $\tilde A_0=\lambda_0A_0$,
$\tilde K_1=K_1-r_\Phi K_0$, $\tilde P_1=P_1-r_\Phi P_0$, $\tilde a_1=\lambda_0(a_1-2r_\Phi a_0)$, and
$\tilde A'=A'-r_\Phi A_0$, which equals $\tilde a_1/(2\tilde A_0)$.

* (a) $\Phi_0\,q_i^{\rm unit}(\tilde\cdot)=q_i$ for $i=0,1,2$.
* (b) $\tilde c(x):=x-\tilde a_0-x(\tilde K_0-\tilde P_0x/2)^2=\lambda_0^2c(x)$. So the cubics have the same roots,
  $\tilde a_0<x_-$ iff $a_0<\Phi_0x_-$, and $\tilde I=\int\tilde U\,dx/\sqrt{\tilde c}=I=0$.
* (c) The integrand of (C$_\Phi$) equals the unit integrand of (C) in tilde variables, and
  $dx/\sqrt c=\lambda_0\,dx/\sqrt{\tilde c}$. So $\Theta'(0)=\lambda_0\,(\text{C})[\tilde\cdot]$.

I checked (a), (b) and (c) by hand: they are `field_simp; ring` with $\lambda_0^2\Phi_0=1$. The brief's
first test and M280's script checked them exactly.

**Orientation lemma** (numbers only). The map
$\sigma:(K_0,P_0,a_0,A_0;K_1,P_1,a_1)\mapsto(-K_0,-P_0,a_0,A_0;K_1,P_1,-a_1)$ preserves unit (B) and $c$. It
sends $I\mapsto-I$ and $(\text{C})\mapsto-(\text{C})$. The map $A_0\mapsto-A_0$ (with $a_1$ fixed, so
$A'\mapsto-A'$) also sends $(\text{C})\mapsto-(\text{C})$. So Claim D (§6) for $P_0>0$, $A_0>0$ implies it in
general. This is a statement about 7-tuples; no field is reflected.

**Assessment.** Sound as it stands.

---

## 6. Step D: the inequality, in the variable t throughout

**Claim D.** Let $\theta_0=(K_0,P_0,a_0)$ with $P_0>0$, $a_0>0$, and let $c(x;\theta)=x-a-x(K-Px/2)^2$ have
simple roots $x_0<0<a_0<x_-<x_+$ at $\theta_0$. Let closure $I(\theta_0)=0$ hold, let
$\theta_1=(K_1,P_1,a_1)$ satisfy unit (B), and let $A_0=\sqrt{a_0}$, $A'=a_1/(2A_0)$. Then
$A'I_1+A_0(a_0P_0-2K_0)I_2\ne0$.

**6.1 Shape coordinates by the inverse function theorem.** Define
$\mathcal V(m,e,v)=(K,P,a)$ by (V): $L=(e^2+v+v^2/4)^{-1/2}$, $P=2L/m$, $K=L(1-v/2)$, $a=mL^2v(1-e^2)$. For
$m>0$, $0<e<1$, $v>0$ the cubic $c(\cdot;\mathcal V(m,e,v))$ has roots $-mv,\ m(1\mp e)$ (coefficient
comparison, `ring`). $\det D\mathcal V\ne0$ there. It is the product of three nonzero factors:
* $\partial(\text{roots})/\partial(m,e,v)=-2m^2$;
* the Vandermonde of the roots, $\pm\prod(r_i-r_j)$;
* $\partial(K,P,a)/\partial(\sigma_1,\sigma_2,\sigma_3)=(-128/P^6)^{-1}$, from $\sigma_1=4K/P$,
  $\sigma_2=4(K^2-1)/P^2$, $\sigma_3=-4a/P^2$.

So $\mathcal V^{-1}$ is smooth near $\theta_0$ (`ContDiffAt.to_localInverse`). This replaces "roots
depend smoothly on coefficients". From here on $(m,e,v)=\mathcal V^{-1}(\theta)$, $u=1+e\cos t$,
$x=mu$, $\rho=\sqrt x$, $t\in[0,\pi]$, and
$$w(t;\theta):=\frac{\sqrt m}{2L\rho\sqrt{u+v}}\quad(=c^{-1/2}\,|\partial_t\rho|\ \text{for }0<t<\pi),\qquad
\mathcal I_g(\theta):=\int_0^\pi g(\rho)\,w\,dt .$$
$w$ is smooth and positive on $[0,\pi]\times(\text{nbhd of }\theta_0)$. **Definitions in Lean:**
$I(\theta):=2\mathcal I_f$ with $f=\rho(K-P\rho^2/2)$, which gives
$I=\sqrt m\int_0^\pi(1-\tfrac v2-u)\frac{dt}{\sqrt{u+v}}$; $\Theta_{\rm fam}(\theta):=2\mathcal I_{\sqrt a/\rho}$;
$I_i:=\int_0^\pi\frac{\sqrt m}{L}\frac{dt}{(x-a)^i\sqrt{u+v}}$. These equal M280's $x$-integrals by one
change of variables on $(0,\pi)$, which is needed only to connect with C.4.

**6.2 D0 (covariance).** As M280 states it. For a probability measure $\mu$ on $[-1,1]$ with
$\phi\uparrow$ and $\chi\downarrow$: $2\operatorname{Cov}=\iint(\phi(z)-\phi(z'))(\chi(z)-\chi(z'))\,d\mu\,d\mu'\le0$. The
inequality is strict if both are strictly monotone and $\mu$ has a positive continuous density in $t$
($z=\cos t$): then the integrand is $<0$ off the diagonal. Lean: `MeasureTheory.integral_prod`, and
`integral_pos_iff_support_of_nonneg` for strictness. **Library gap:** Chebyshev's integral inequality,
about 30 lines. The derivative of an average:
$\partial_\epsilon\langle\phi\rangle=\operatorname{Cov}(\phi,\partial_\epsilon\log w_\epsilon)$ for a smooth positive
density (quotient rule under the integral).

**6.3 D1, D2, D3.** As M280 states them; all three re-derived by hand, no change. The pairing
$t\leftrightarrow\pi-t$ gives $\langle z\rangle<0$ at $v=0$; $\mathcal C(e,2e)>0$; $\partial_v\mathcal C>1$. D2 is
$\Theta_{\rm fam}=\sqrt{v(1-e^2)}\int_0^\pi dt/(u\sqrt{u+v})$, independent of $m$. D3.1–D3.3 hold
(I checked $\partial_e\log u\le1/(1+e)$ at the maximum $\cos\vartheta=1$). For Lean, D3.2 is best done as
the substitution $t=t(\vartheta)$ with $t'(\vartheta)=\sqrt{1-e^2}/(1-e\cos\vartheta)$, $\cos t=(\cos\vartheta-e)/(1-e\cos\vartheta)$,
$\sin t=\sqrt{1-e^2}\sin\vartheta/(1-e\cos\vartheta)$. Use `intervalIntegral.integral_comp_mul_deriv''`
(continuous on $[0,\pi]$, derivative on $(0,\pi)$). The integrand becomes $(1+u/v)^{-1/2}$ because
$u\circ t=(1-e^2)/(1-e\cos\vartheta)$.

**6.4 Lemma T in t-form, with an explicit boundary term.** Let $\theta(s)=\theta_0+s\theta_1$ with
unit (B). Let $(m,e,v)(s)=\mathcal V^{-1}(\theta(s))$, $\rho(t,s)$, $w(t,s)$ as in 6.1, and let
$(m_1,e_1,v_1)$ be the derivative at $0$. Put $f,G^2=\rho^2-a,\ c=G^2-f^2,\ \xi_0=f/G^2$ at $s=0$, and for
$g(\rho,s)$ smooth near $[\rho_-,\rho_+]\times\{0\}$
$$\mathcal Tg:=\partial_sg+\partial_\rho(\xi_0g)+\frac{a_1}{2G^2}g\quad(\text{at }s=0).$$
**T.** $s\mapsto\mathcal I_g(s)=\int_0^\pi g(\rho(t,s),s)w(t,s)\,dt$ is differentiable at $0$, and
$\mathcal I_g'(0)=\int_0^\pi(\mathcal Tg)(\rho(t,0))\,w(t,0)\,dt$.

*Proof.*
1. (∗) $G^2\partial_sf+f\partial_\rho f+\tfrac12a_1f-\rho=\tfrac\rho2\mathcal B^{\rm unit}(\rho^2)=0$. Hence
   $\partial_sc+\xi_0\partial_\rho c=-a_1c/G^2$ (as M280; `ring`).
2. $\mathcal I_g'(0)=\int_0^\pi\partial_s[gw](t,0)\,dt$: smooth integrand on a compact set.
3. **Root velocity.** $\xi(t):=\partial_s\rho(t,0)$ satisfies $2\rho\xi=(\tfrac{m_1}m+\tfrac{e_1}e)x-\tfrac{me_1}e$,
   affine in $x$. At $t=0,\pi$, $\rho(t,s)$ is a root for all $s$, so $\xi=-\partial_sc/\partial_\rho c$ there.
   By step 1 at $c=0$, $\xi_0=-\partial_sc/\partial_\rho c$ at the roots too ($\partial_\rho c=2\rho\,c'(x)\ne0$).
4. **New: the boundary term is explicit.** $\mathcal N(x):=2\rho(\xi-\xi_0)(x-a_0)
   =\big[(\tfrac{m_1}m+\tfrac{e_1}e)x-\tfrac{me_1}e\big](x-a_0)-2K_0x+P_0x^2$ is a quadratic polynomial in $x$
   vanishing at $x_\pm$ (step 3). So $\mathcal N=\kappa_\eta(x-x_-)(x-x_+)$ with the constant
   $\kappa_\eta=\tfrac{m_1}m+\tfrac{e_1}e+P_0$. With $\sqrt c=\tfrac{P_0}2\sqrt{(x+mv)(x-x_-)(x_+-x)}$ and
   $\sqrt{(x-x_-)(x_+-x)}=me\sin t$:
   $$Q_g(t):=\big((\xi-\xi_0)\,g\,c^{-1/2}\big)(\rho(t,0))=-\frac{\kappa_\eta\,\sqrt m\,e\,\sin t\;g(\rho(t,0),0)}{P_0\,\rho\,(x-a_0)\sqrt{u+v}}\Big|_{s=0},$$
   a smooth function on $[0,\pi]$ with $Q_g(0)=Q_g(\pi)=0$. This replaces M280's estimates
   $|\eta|\le C|\rho-\rho_\pm|$ and $c\ge c'|\rho-\rho_\pm|$.
5. **Pointwise identity.** For $0<t<\pi$, by the chain rule through $\rho(\cdot,0)$ (M280 steps 2 and 4):
   $\partial_s[gw](t,0)=(\mathcal Tg)\,w-Q_g'(t)$. Both sides are continuous on $[0,\pi]$, so the identity holds
   there.
6. Integrate: $\int_0^\pi Q_g'=Q_g(\pi)-Q_g(0)=0$ (`intervalIntegral.integral_eq_sub_of_hasDerivAt`). $\square$

No improper integral and no estimate near the roots is used.

**6.5 D4.**
* (i) $g=f$: $\mathcal Tf=\sqrt c\,\partial_\rho(-\sqrt c/G^2)$ (identity on (B); `ring`). So
  $(\mathcal Tf)w=\partial_t\big[(\sqrt c/G^2)(\rho(t,0))\big]$. Here
  $\sqrt c(\rho(t,0))=L\sqrt m\,e\sin t\sqrt{u+v}$ is smooth and vanishes at $0,\pi$. So
  $DI(\theta_0)\theta_1=2\mathcal I_f'(0)=0$.
* (ii) $g=\sqrt{a(s)}/\rho$: $\mathcal Tg=A'\rho/G^2+A_0\rho(a_0P_0-2K_0)/G^4$, identically, no (B) needed
  (`field_simp; ring`). So $D\Theta_{\rm fam}(\theta_0)\theta_1=A'I_1+A_0(a_0P_0-2K_0)I_2$. In t-form,
  $2\rho w=\frac{\sqrt m}{L}\frac1{\sqrt{u+v}}$, which matches 6.1's $I_i$.

**6.6 D5.** As M280 states it (re-derived: $P_1=\tfrac32P_0^2$, $a_1=-\tfrac32a_0P_0$, $a_0P_0=\tfrac{16}9K_0$,
$-\tfrac23K_0^2-2=0$). Two inputs are used: $v_1=\dot v\,e_1$ from D4(i), D1 and $W>0$; and $K$, $aP$ as
functions of $(e,v)$, which is (V).

**6.7 Conclusion.** $(\text{C})[\theta_0,\theta_1]=D\Theta_{\rm fam}(\theta_0)\theta_1=\frac{d}{de}\widetilde\Theta(e,v(e))\,e_1\ne0$
(D4(ii), D2, chain rule, D1, D3, D5). With Step C′:
$\Theta'(0)=\lambda_0(\text{C})[\tilde\theta_0,\tilde\theta_1]\ne0$.

**Assessment.** Lemma T and D4: sound as they stand. The t-form above is a Lean simplification, not a
repair. Its new ingredient, the explicit boundary term $Q_g$ in step 4, follows from M280's steps 1 and 3
by a degree count. D0, D1, D3, D5 are used under the hypotheses they were proved under: unit
strength, $P>0$, simple roots, closure, and θ₁ satisfying unit (B). C′ and the orientation lemma
supply these.

---

## 7. The transfer from the rows, and the consequences

**7.1** $y=(c_2,-c_1)/D$ with $D=b_1c_2-b_2c_1\ne0$ (B4.1 L2, L4). So
$\det(y,y')=(c_1c_2'-c_2c_1')/D^2$ (`field_simp; ring`).

**7.2** $\mathbf k$ is primitive, so there is $\mathbf k'\in\mathbb Z^2$ with $\det(\mathbf k',\mathbf k)=1$ (Bézout).
Put $\tau_0:=\det(y,\mathbf k)$ and $\beta:=\det(\mathbf k',y)$, so $y=\tau_0\mathbf k'+\beta\mathbf k$; both are smooth on $I$.
$\tau_0\ne0$ on $I$: if $y=\lambda\mathbf k$, then $0=c\cdot y=\lambda w$, so $\lambda=0$, against $b\cdot y=1$. Put
$q_B:=\beta/\tau_0$. Then $\det(y,y')=\tau_0^2q_B'$.

**7.3 (the advance along a Y-line, in the family parametrization).** Fix $u_0$ and $t<t_0$ in $I$. Put
$\Gamma(t,\vartheta):=\pi X_t(u_0+\vartheta\mathbf k')$, with $\pi(x)=(\rho(x),z(x))$, smooth off the axis. Then:
* $\vartheta\mapsto X_t(u_0+\vartheta(\mathbf k'+q_B\mathbf k))$ is an integral curve of $Y/\tau_0$ (L4), and it equals
  $T_{\vartheta q_B}X_t(u_0+\vartheta\mathbf k')$ (B4.1a Step 2 and B4.1c: $\Phi_\beta=T_\beta$ on $U_-$). So its
  projection is $\Gamma(t,\cdot)$, which is $2\pi$-periodic.
* Its azimuth $\varphi(\vartheta)$ (continuous lift) has $\varphi'=\langle Y,E\rangle/(\tau_0\rho)=A/(\tau_0F\rho^2)$.
  The projection has speed $|\partial_\vartheta\Gamma|=b/(F|\tau_0|)$. So $\varphi'=\varsigma\,\omega(\Gamma)|\partial_\vartheta\Gamma|$ with
  $\varsigma=\operatorname{sign}\tau_0$.
* At $\vartheta=2\pi$ the point is $T_{2\pi q_B}$ of the starting point. So
  $\varsigma\,\Theta_\Gamma(t)\in2\pi q_B(t)+2\pi\mathbb Z$, where
  $\Theta_\Gamma(t):=\int_0^{2\pi}\omega(\Gamma)|\partial_\vartheta\Gamma|\,d\vartheta$.

$\Theta_\Gamma$ and $q_B$ are continuous, so $\Theta_\Gamma=\varsigma2\pi q_B+2\pi j$ on the known part of $I$,
with $\varsigma$ and $j$ constant.

**7.4 (one lemma M280 leaves implicit).** M280's Step 4 compares the advance along a Y-line with
$\Theta(\psi)$ of Step C, the integral over the X-flow parametrization $\gamma_\psi$. For $t<t_0$ that
needs $\Theta_\Gamma(t)=\Theta(\tau(t))$, that is, **reparametrization invariance** of $\int\omega|\gamma'|$
between two regular parametrizations of the same simple closed curve. Mathlib does not have it; it would
take 150–300 lines. The write-up uses it silently ("Θ smooth up to S₀", "comparing with Step 3"). The
lemma below avoids it and also makes the X-flow chart unnecessary for J2 itself.

**Lemma FV (first variation of the advance, recommended route).** Let $H$ be the half-plane
$\phi=0$ and $\Gamma:(t_0-\delta,t_0+\delta)\times\mathbb R\to H$ smooth and $2\pi$-periodic in $\vartheta$.
Suppose $\partial_\vartheta\Gamma(t_0,\vartheta)\ne0$, and $\Gamma(t_0,\cdot)$ has image in $\gamma_0=S_0\cap H$.
Let $\psi(\Gamma(t,\vartheta))=\lambda(t)$ for $t\le t_0$, with $\lambda$ smooth, and let $\hat\omega$ be smooth near
$\gamma_0$. Then
$$\frac{d}{dt}\Big|_{t_0}\int_0^{2\pi}\hat\omega(\Gamma)\,|\partial_\vartheta\Gamma|\,d\vartheta=\lambda'(t_0)\int_0^{2\pi}(X\hat\omega-\ell k\,\hat\omega)(\Gamma(t_0,\vartheta))\,|\partial_\vartheta\Gamma(t_0,\vartheta)|\,d\vartheta .$$
*Proof.* Differentiate under the integral. At $t_0$ write $\sigma=\langle\partial_\vartheta\Gamma,T\rangle$: it is
nonzero and of constant sign, because $\partial_\vartheta\Gamma$ is tangent to the level and lies in $H$.
Write also $\partial_t\Gamma=\alpha N_\perp+\beta T$, with $\alpha=D\psi\cdot\partial_t\Gamma/G=\lambda'/G$; this holds at
$t_0$ by continuity from $t<t_0$. With `dN_T`:
* $\partial_t|\partial_\vartheta\Gamma|=\operatorname{sign}\sigma\,\langle\partial_\vartheta(\alpha N_\perp+\beta T),T\rangle=-\alpha k|\sigma|+\operatorname{sign}\sigma\,\partial_\vartheta\beta$;
* $D\hat\omega\cdot\partial_t\Gamma\,|\sigma|=\alpha(N_\perp\hat\omega)|\sigma|+\operatorname{sign}\sigma\,\beta\,\partial_\vartheta(\hat\omega\circ\Gamma)$.

The $\beta$-terms sum to $\operatorname{sign}\sigma\,\partial_\vartheta(\beta\hat\omega)$, which has zero integral over a period.
What remains is $\alpha(N_\perp\hat\omega-k\hat\omega)|\sigma|=\lambda'(X\hat\omega-\ell k\hat\omega)|\sigma|$. $\square$

C.1 is the special case $\Gamma=\gamma_\psi$, $\beta=0$, $\lambda=\mathrm{id}$.

**7.5 (the transfer in one line).** Take $\Gamma$ of 7.3, which is smooth on a two-sided interval
because $X_t$ is. Take $\hat\omega=A(\psi)/(\rho|\nabla\psi|)$ with the orbit-mean reference $\psi$: it is
smooth two-sided and equals $\omega$ on $\overline{U_-}$. Then $\lambda=\tau$ for $t\le t_0$
($\psi\circ\pi=\psi$, and $\psi=\Psi$ on $\overline{U_-}$). $\Theta_\Gamma$ is smooth and equals
$\varsigma2\pi q_B+2\pi j$ on $(t_0-\delta,t_0)$, so by Cl (in one variable)
$$\varsigma\,2\pi\,q_B'(t_0)=\Theta_\Gamma'(t_0)=w(t_0)\oint_{\gamma_0}(X\omega-\ell k\,\omega)\,dl,$$
with $\oint$ taken in the parametrization $\Gamma(t_0,\cdot)$. C.2–C.4 turn this integral into
(C$_\Phi$). C.4 needs only that $\Gamma(t_0,\cdot)$ is injective on a period with image $\gamma_0$, which
is M280's transfer Step 3. Then split $[0,2\pi)$ at the two turn parameters; $x$ is strictly
monotone on each piece (J1.6), and change variables to $x$ piece by piece. No reparametrization
lemma is needed. With §6, $\Theta_\Gamma'(t_0)\ne0$, so $q_B'(t_0)\ne0$ and
$c_1c_2'-c_2c_1'=D^2\tau_0^2q_B'\ne0$ at $t_0$. **This is J2.**

**7.6 Consequences of B4.5 §2.**
* $q_B'\ne0$ on $(t_0-\delta,t_0+\delta)$ by continuity. $q_B'$ is independent of the choice of $\mathbf k'$:
  another choice shifts $q_B$ by an integer.
* $|\Theta'|\ge\theta_-:=|\Theta'(0)|/2$ on $[-\epsilon_0,\epsilon_0]$ after shrinking $\epsilon_0$. Here Θ is the
  reference advance of B4.5 §1 (C.0), which is two-sided smooth. By C.1, $\Theta'(0)$ is the same
  $S_0$-integral as in 7.5, so it is nonzero.
* Irrational leaves are dense: $q_B$ is strictly monotone near $t_0$, so $q_B^{-1}(\mathbb Q)$ is countable.
  For $q_B(t)\notin\mathbb Q$ the $Y$-lines on $S_t$ are dense (Kronecker in the basis $(\mathbf k',\mathbf k)$).

**Assessment.** The mathematics is sound. 7.4 is a Lean-level gap in M280's write-up: it silently
identifies two parametrizations of the meridian. Lemma FV closes it and merges Step C with the
transfer, about 100 lines, against 150–300 for a reparametrization lemma.

---

## 8. Library gaps and Mathlib names

| Need | Mathlib / project | Status |
|---|---|---|
| derivatives of identities on $U_-$ at $S_0$ (Cl) | `Set.EqOn.of_subset_closure`, `ContDiff.continuous_fderiv` | available |
| zero derivative on $\mathbb R^2$ ⇒ constant | `is_const_of_fderiv_eq_zero` | available |
| Lie bracket, frame calculus | `VectorField.lieBracket`, `fderiv_apply_lieBracket`; `Meridian.bracket_XT`, `commute_RX`, `dN_T`, `dT_T`, `vanishing_deriv` (ZeroJoinMeridianCalculus.lean) | available |
| second-order chain rule (L0.4) | `iteratedFDeriv_comp` (Faà di Bruno) or two `fderiv_comp` | available |
| quadratic with infinitely many roots | `Polynomial.eq_zero_of_infinite_isRoot` | available |
| product chart, smooth flow | B4.5 §1 χ; `flow_smooth` (JointBoozerFlow.lean:30), `QS.Lib.SmoothFlowGlobal` | project |
| differentiation under ∫ | `intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le` | available |
| FTC, change of variables | `intervalIntegral.integral_eq_sub_of_hasDerivAt`, `intervalIntegral.integral_comp_mul_deriv''`, `MeasureTheory.integral_image_eq_integral_abs_deriv_smul` | available |
| inverse function theorem (shape map) | `HasStrictFDerivAt.localInverse`, `ContDiffAt.to_localInverse` | available |
| covariance inequality (D0) | Fubini `MeasureTheory.integral_prod` | **gap**, about 30 lines |
| reparametrization of a closed curve (7.4) | none | **avoided** by Lemma FV (7.4–7.5), about 100 lines with `dN_T` |
| Kronecker density (7.6) | Mathlib/Topology/Instances/AddCircle/DenseSubgroup.lean (density of irrational rotations) | available; pick the lemma there |
| symmetric second derivative (if A.4 is done by hand) | `ContDiffAt.isSymmSndFDerivAt` (FDeriv/Symmetric.lean) | available |

No Cauchy–Kovalevskaya theorem, analytic continuation, contour integral or elliptic function is
used. **The orbit mean is needed only to apply the `Meridian` lemmas on a two-sided open set.** All of
J2's quantities are evaluated on $\overline{U_-}$, where it equals $\Psi$.

## 9. Changes against M280, in one list

1. L0 written out (t-jets to Ψ-jets; Φ₂ has a τ'' term; harmless).
2. A.3, A.5: "constant on S₀" by the chart, not by connectedness. A.4: the commutator by $[X,B]\Psi=0$
   (M280's explicit form is Lean's `bracket_XT`). A.6: zero 1-jet by $D\mathcal X$ bijective.
3. C.0: Θ defined by the two-sided chart; all one-sided derivatives removed by Cl.
4. C.2 remark: (N) follows from the 1-jet alone.
5. 6.1: shape map by the inverse function theorem on the explicit (V), with the Jacobian factored.
6. 6.4: Lemma T in t with the explicit boundary term $Q_g$ (new degree argument); no improper integrals.
7. 7.3–7.5: the transfer through the family parametrization Γ, with Lemma FV, which replaces the
   implicit reparametrization of the meridian. For J2 the X-flow chart is then not needed at all; it
   is needed only for the consequence about the reference advance Θ(ψ).

**Suggested order for a J2 Lean lane:**
1. L0 and Cl;
2. A.1–A.6 and B.1–B.4 (pointwise algebra);
3. C.2–C.3 (`field_simp; ring`);
4. Lemma FV and 7.1–7.3, 7.5;
5. C.4 (two arcs, change of variables);
6. C′ and the orientation lemma;
7. §6: the shape map, D0, D1–D3, Lemma T (t-form), D4, D5.

Sizes as M280 estimates (2,500–4,000 lines). Lemma FV saves the reparametrization lemma.
