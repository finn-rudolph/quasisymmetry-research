# M148 — invariant threefolds over a position surface: result

Everything is over $\mathbb C$; notation as in `BRIEF.md`.

## 0. Summary

> **Theorem.** Fix the constants with $\delta\neq0$. Let $S\subset U$ be an irreducible $D$-invariant threefold with
> $R_0,\dots,R_7\in I(S)$ on which $t$ is not constant. Then $\pi|_S$ is dominant.

This is the statement of `BRIEF.md`, for all values of the constants with $\delta\ne0$; **no case of the statement
remains open.** What is only partly achieved is the wish for a short proof "with few or no case distinctions": the
proof below is a boundary-direction argument in the spirit of (K4), but there are five boundary types. The three
types with $a=0$ need a second-order analysis of the rows (Props. 2, 3; this is the long part). The two types with
$a\neq0$ — the directions $(Y,0)$, $(0,Y)$ of (K3) — are settled by a short hand argument that uses only the vector
field and a second boundary, $t=\infty$ (§5–§6). §9 says what I would try in order to shorten the rest.

**Structure of the proof.** Assume $\pi|_S$ is not dominant; by (K4) the position image $B$ is a surface and the
generic fibre $\Gamma$ of $S\to B$ is a curve over $K_B=\mathbb C(B)$.

1. *First-order boundary + invariance* (Prop. 1, by hand from (K3)). $hD$ extends to the velocity compactification and
   is tangent to $\{h=0\}$, where it is $D_v$. So the closure of each point at infinity of $\Gamma$ is a
   $D_v$-invariant surface in the boundary of (K3). On the two conics the $D_v$-orbits are transcendental except at
   three points; this leaves **five types** of points at infinity, and each type makes $B$ invariant under an explicit
   vector field: $c\partial_c-d\partial_d$, $d\partial_d$, $c\partial_c$, $\xi_1=-2t\partial_t+Yc\partial_c$,
   $\xi_2=-2t\partial_t+Yd\partial_d$.
2. *The three types with $a=0$ are impossible* (Props. 2, 3). In adapted coordinates the leading forms of the rows at
   these points have one common factor, and comparing two rows at the next order gives a universal relation: for the
   type $(0:1:-1)$ it reads $c+d=0$ on $B$; for the types $(0:0:1),(0:1:0)$ it is a first-order ODE with no algebraic
   solutions, or a quadratic equation with irrational roots for a number that must be rational.
3. *Normal form* (Prop. 4). So all points at infinity have $a\ne0$; by (K3)(3), $u+v-Ya$ is then regular everywhere,
   hence $S$ is a **bundle of lines** $u=Ua+u_0$, $v=Va+v_0$ over (a finite cover of) $B$, $(U,V)=(Y,0)$ or $(0,Y)$.
4. *Three equations on the line bundle, from the vector field alone* (Lemmas 5, 6; no rows). The coefficients of
   $a^1$ in $D(u\pm v)$ and of $a^2$ in $D\eta=E$ give a linear system $\xi w=Mw+b$ for $w=(s_0,m_0,e_1)$ along the
   orbits of $\xi$, which are parametrised by $t$. At $t=\infty$ it has the exponents $\tfrac14,-\tfrac12,-\tfrac54$ and a
   bounded inhomogeneity, so $u_0,v_0=O(t^{1/4})$.
5. *The order-$a^0$ part of $D$ is not tangent to $B$* (Prop. 6; no rows, all $\omega_F$ at once). $D|_{K_B}=a\,\xi+\zeta$,
   and the vector field $\zeta$, which contains $u_0,v_0$, must be tangent to $B$. In the frame
   $t\partial_t,c\partial_c,d\partial_d$, $\zeta=\delta t\,(-t\partial_t+c\partial_c-d\partial_d)+o(t)$ as $t\to\infty$, so
   the leading part must be tangent to $B$ at $t=\infty$: this forces $B=\{cd-\tfrac{\kappa}{2t}=k_1\}$ ($\delta\ne0$). On
   this surface the tangency says $s_0=-\tfrac Y2\tau_0$, and the equation for $s_0$ of step 4 then fails: at $t=\infty$
   it gives $\delta\omega_G=4k_1=-4k_1$ if $k_1\neq0$, and for $k_1=0$ its $t^1$-coefficient is $\mp\tfrac\delta2$.

So after the normal form (step 3) the proof is a one-page hand argument with the vector field; the rows enter only
in steps 1–3 (through (K3), and $R_0,R_1,R_3,R_5$ in step 2).

Appendices A and B contain two further, independent proofs of step 5 that use the rows (my earlier routes): the
coefficients of $a^{d_\ell-1}$ of $R_0,R_1,R_2$ determine $(u_0,v_0,e_1)$ explicitly, and $\zeta$ is not tangent to $B$
for these explicit functions (Appendix A); the compatibility of this second-order system for all rows determines $B$
and forces $\omega_F\in\{\tfrac{109}{22},\tfrac{67}{16}\}$, and $\zeta$ is not tangent to that $B$ either (Appendix B).
The quantities that the three routes share agree (Remark (3) after Prop. 6; the remarks in the appendices).

**Where $\delta\ne0$ is used, and which rows:** §7. **Scripts and commands:** §8 (Singular, exact over $\mathbb Q$,
each under 3 s). The computations of the main line are identities between explicit polynomials (leading forms of
the rows; coefficients of the field); the appendices also use a few small Gröbner bases.

**Caveats.** (i) (K1)–(K4) are used as stated in the brief, (K3) heavily. (ii) The exact computations are done by the
scripts of §8; I checked their output against every formula quoted here, and re-derived the decisive identities a
second time by direct substitution of branches/lines into the rows (the `check_*.sing` scripts); but nobody else has
reviewed them. (iii) The write-up was finished under time pressure; the hand computations are
elementary and are spelled out so that they can be checked line by line. (iv) §5–§6 were found in the last hour of
the time limit. I checked them by hand twice and with `check_s0.sing`, `check_ode.sing`, and their predictions agree
with the independent rows-based computation of Appendix A in both directions; but they have had less time to settle
than §2–§4, which is one reason why the two older proofs of this step are kept as appendices.

## 1. Conventions

- $\tau:=Dt/t=2(c+d-a)-\delta t=-2a+\tau_0$, $\tau_0=2(c+d)-\delta t$; $\sigma=\delta t+2(c-d)$, so $Dc/c=u+\sigma$,
  $Dd/d=v-\sigma$. $s:=u+v$, $m:=u-v$. $G=(\omega_F-4)/(16tcd)$, $Y=\tfrac43G$, $\kappa:=(\omega_F-4)/12$, so
  $Y=\kappa/(tcd)$ (in the scripts $\kappa$ is `k`).
- *Velocity degree:* $a,u,v$ have degree 1, $\eta$ degree 2. By `check_field.sing` (F1, F2) the components
  $Dt,Dc,Dd,Da,Du,Dv,D\eta$ have degree $\le1,1,1,2,2,2,3$ and their top parts are formula (2) of the brief ($D_v$).
  $A$ does not contain $\eta$; $A=A^{(2)}+A^{(1)}+A^{(0)}$ with $A^{(2)}=Ga^2-\tfrac14as-uv$,
  $A^{(1)}=\alpha_aa+\alpha_uu+\alpha_vv$, and (`check_field.sing`, F3)
  $$\alpha_u-\alpha_v=\frac{c-d}{16\,tcd}-\frac{\delta t}{4}.\tag{1.1}$$
- $K_B=\mathbb C(B)$; $\Gamma$ is the generic fibre of $S\to B$, a curve over $K_B$ with function field
  $\mathbb C(S)$; $L$ is the algebraic closure of $K_B$ in $\mathbb C(S)$ (finite over $K_B$). A function in
  $\mathbb C(S)$ without poles at any place of $\mathbb C(S)/K_B$ lies in $L$.
- *The plane.* Let $f$ be a local equation of $B$ and $(\alpha,\beta,\gamma)=(tf_t,cf_c,df_d)|_B\in K_B^3\setminus\{0\}$.
  Applying $D$ to $f=0$ gives on $S$
  $$\alpha\,\tau+\beta\,(u+\sigma)+\gamma\,(v-\sigma)=0 .\tag{1.2}$$
  A vector field $x_1t\partial_t+x_2c\partial_c+x_3d\partial_d$ is tangent to $B$ iff $x_1\alpha+x_2\beta+x_3\gamma=0$.
  For $g\in K_B$: $Dg=g_tDt+g_cDc+g_dDd$; derivations extend uniquely to the finite extension $L$.
- *Places.* A *place at infinity* is a discrete valuation $\nu$ of $\mathbb C(S)$, trivial on $K_B$, with
  $\min(\nu(a),\nu(u),\nu(v))<0$; its residue field $k_\nu$ is finite over $K_B$. Places at infinity exist
  ($\Gamma$ is an affine curve and $\eta$ is integral over $K_B[a,u,v]$ by (K1)). If $x\in\{a,u,v\}$ has minimal
  valuation, then $R_0=-16cdt^2\eta^2+\eta\,p_2(a,u,v)+p_4(a,u,v)$ ($\deg p_i\le i$) gives $\nu(\eta)\ge2\nu(x)$, and
  the *centre* of $\nu$ is the $k_\nu$-point $(a/x:u/x:v/x:\eta/x^2:0)$ (residues) of the weighted projective space
  $\mathbb P=\mathbb P(1,1,1,2,1)\ni(a:u:v:\eta:h)$.
- **(L) Leading forms.** Let $x_1,\dots,x_r$ be coordinates with integer weights $w_i\ge0$ and $F$ a polynomial in
  them with coefficients in $K_B$, $F=F_w+F_{w-1}+\dots$ its decomposition by weight. Let $\nu$ be a valuation,
  trivial on $K_B$, of a field containing $\mathbb C(S)$ and an element $\varepsilon$ with $\nu(\varepsilon)>0$ such
  that all $x_i\varepsilon^{w_i}$ are regular at $\nu$, with residues $x_i^*$. Then $F\varepsilon^{w}$ is regular at
  $\nu$ with residue $F_w(x^*)$. In particular, if $F=0$ on $S$ then $F_w(x^*)=0$.

By (L) with the weights $(1,1,1,2)$ and $\varepsilon=1/x$, the top part of each row vanishes at the centre of every
place at infinity. Hence by (K3) every centre is one of: $a=0$ and $\eta=us$ or $\eta=-vs$; or $a\neq0$ and
$(u/a,v/a,\eta/a^2)=(Y,0,\tfrac Y2)$ or $(0,Y,-\tfrac Y2)$. (The point $(0:0:0:1:0)$ is not on the boundary.)

## 2. Step 1: the boundary components are invariant — five types

**Proposition 1.** Let $\nu$ be a place at infinity. Then its centre is one of the following five points, and
$B$ is invariant under the indicated vector field:

| type | centre $(a:u:v:\eta:h)$ | vector field tangent to $B$ | equivalently $B=$ |
|---|---|---|---|
| (a) | $(0:1:-1:0:0)$ | $c\partial_c-d\partial_d$ | $\{F(t,cd)=0\}$ |
| (b) | $(0:0:1:0:0)$ | $d\partial_d$ | $\{F(t,c)=0\}$ |
| (c) | $(0:1:0:0:0)$ | $c\partial_c$ | $\{F(t,d)=0\}$ |
| (d) | $(1:Y:0:\tfrac Y2:0)$ | $\xi_1=-2t\partial_t+Yc\,\partial_c$ | $\{F(d,\;c-\tfrac{\kappa}{2td})=0\}$ |
| (e) | $(1:0:Y:-\tfrac Y2:0)$ | $\xi_2=-2t\partial_t+Yd\,\partial_d$ | $\{F(c,\;d-\tfrac{\kappa}{2tc})=0\}$ |

*Proof.* (i) *The vector field at infinity.* Away from $(0:0:0:1:0)$, $\mathbb P$ is covered by the three affine
charts $x\neq0$, $x\in\{a,u,v\}$, with coordinates $h=1/x$ and the other coordinates divided by the appropriate power
of $x$. In the chart $x\ne0$ put $\mathcal D:=hD$. By the degree bounds (F1), $\mathcal D$ is a regular vector field
on $(\mathbb C^*)^3\times\mathbb A^4$: e.g. for $x=a$, $\mathcal D(h)=-h\cdot h^2Da$,
$\mathcal D(u/a)=h^2Du-(u/a)h^2Da$, $\mathcal D(\eta/a^2)=h^3D\eta-2(\eta/a^2)h^2Da$, $\mathcal D(t)=hDt$, and
$h^2Da,h^2Du,h^3D\eta,hDt,\dots$ are polynomials in the chart coordinates. Moreover $\mathcal D(h)\in(h)$, so
$\{h=0\}$ is $\mathcal D$-invariant, and on $\{h=0\}$ only the top parts survive: there $\mathcal D$ is given by $D_v$
(formula (2)); e.g. $\mathcal D(t,c,d)=(-2t\cdot a/x,\ c\cdot u/x,\ d\cdot v/x)$.

(ii) Let $\bar S$ be the closure of $S$ in $(\mathbb C^*)^3\times\mathbb P$. In each chart $I(\bar S)$ is the
contraction of $I(S)$, so it is $\mathcal D$-invariant; hence so are $I(\bar S)+(h)$ and (characteristic 0) each of
its minimal primes. So every irreducible component of $\partial\bar S=\bar S\cap\{h=0\}$ is $\mathcal D$-invariant;
these components are surfaces. The closure $\Sigma$ of the centre of $\nu$ is an irreducible closed surface in
$\partial\bar S$ dominating $B$ (the centre is a point with residue field finite over $K_B$). So $\Sigma$ is such a
component; it is generically finite over $B$, and $t$ is not constant on it.

(iii) *Centre with $a\neq0$.* By (K3), $\Sigma$ is the section $\{u/a=Y,\ v/a=0,\ \eta/a^2=Y/2\}$ or its mirror, and
there $\mathcal D(t,c,d)=(-2t,cY,0)$ (resp. $(-2t,0,dY)$). For $g\in I(B)$,
$\mathcal D(g\circ\pi)=\xi_1(g)\circ\pi\in I(\Sigma)$, so $\xi_1g\in I(B)$. The functions $d$ and
$x=c-\kappa/(2td)$ are first integrals of $\xi_1$ ($\xi_1x=Yc-\tfrac{\kappa}{td}=0$), and $\xi_1\neq0$ everywhere, so
$B=\{F(d,x)=0\}$.

(iv) *Centre with $a=0$ on the conic $\eta=us$.* In the chart $u\neq0$ with $\rho=v/u$, the conic bundle
$\mathcal C_1=\{h=0,a=0,\eta=us\}$ has coordinates $(t,c,d,\rho)$. By (2), on $\mathcal C_1$: $D_vu=\eta-us=0$,
$D_vv=-\eta-vs=-s^2$, so
$$\mathcal D|_{\mathcal C_1}=c\,\partial_c+\rho\,d\,\partial_d-(1+\rho)^2\partial_\rho ,$$
with first integrals $t$ and $q=cd(1+\rho)$. Suppose $\Sigma\cap\{u\ne0\}\neq\emptyset$. If $(t,q)|_\Sigma$ were
dominant, $\mathcal D|_\Sigma$ would be a derivation of $\mathbb C(\Sigma)$ vanishing on a subfield over which
$\mathbb C(\Sigma)$ is algebraic, hence $0$; but $\mathcal D(c)=c\neq0$. So the image of $(t,q)$ is a curve ($t$ is not
constant). If it is not contained in $\{q=0\}$, a general fibre of $(t,q)|_\Sigma$ contains an invariant irreducible
curve $Z\subset\{t=t_0,q=q_0\}$, $q_0\ne0$; this is a surface with coordinates $(c,\rho)$, $\rho\ne-1$, on which
$\mathcal D=c\partial_c-(1+\rho)^2\partial_\rho$. On $Z$, $\rho$ is not constant (else $(1+\rho)^2\in I(Z)$), and
$d\log c=-d\rho/(1+\rho)^2$ on $Z$. On the complete curve $\bar Z$ the left side has at most simple poles, the right
side has a pole of order $\ge2$ at every point over $\rho=-1$ (such points exist): impossible. Hence
$\Sigma\subset\{q=0\}=\{\rho=-1\}$: the centre is $(0:1:-1:0:0)$, $\mathcal D(t,c,d)=(0,c,-d)$ on $\Sigma$, and $B$ is
invariant under $c\partial_c-d\partial_d$. If instead $\Sigma\subset\{u=0\}$, the centre is $(0:0:1:0:0)$, and in the
chart $v\ne0$, $\mathcal D(t,c,d)=(0,0,d)$: $B$ is invariant under $d\partial_d$. The conic $\eta=-vs$ is treated
in the same way in the chart $v\ne0$ with $\rho'=u/v$ ($D_vv=0$, $D_vu=-s^2$ there, so
$\mathcal D=\rho'c\partial_c+d\partial_d-(1+\rho')^2\partial_{\rho'}$, first integrals $t$, $cd(1+\rho')$): the centre
is $(0:1:-1:0:0)$ or $(0:1:0:0:0)$, the latter with $B$ invariant under $c\partial_c$. $\square$

*Remark (several types).* If $B=\{tc^2=k_0\}$ (resp. $\{td^2=k_0\}$), all places at infinity are of type (b)
(resp. (c)). Indeed $(c\partial_c-d\partial_d)(tc^2)=2tc^2$, $c\partial_c(tc^2)=2tc^2$, $\xi_2(tc^2)=-2tc^2$ are nowhere
zero, and $\xi_1(tc^2)=2tc^2(Y-1)$ vanishes on $B$ only if $tcd=\kappa$ on $B$, which is false ($d$ is free on $B$).
(For $td^2$: $(c\partial_c-d\partial_d)(td^2)=-2td^2$, $d\partial_d(td^2)=2td^2$, $\xi_1(td^2)=-2td^2$,
$\xi_2(td^2)=2td^2(Y-1)$.)

## 3. Step 2: the three types with $a=0$ are impossible

### 3.1 Type (a)

**Lemma 2 (uses $\delta\neq0$).** Let $\delta\ne0$ and let $B$ be invariant under $c\partial_c-d\partial_d$. Then
$s=\lambda\tau$ with $\lambda\in K_B$, and $m=Q(a)/\beta_m$ with $Q\in K_B[a]$, $\deg Q\le2$, $0\ne\beta_m\in K_B$.
Hence $\mathbb C(S)=K_B(a)$ and $u,v,\eta\in K_B[a]$.

*Proof.* $B=\{F(t,p)=0\}$, $p=cd$, and $Dp/p=s$. Since $t$ is not constant on $B$, $F_p\ne0$ on $B$, and $DF=0$
gives $s=\lambda\tau$, $\lambda=-tF_t/(pF_p)$, a function on the curve $\{F=0\}$ in the $(t,p)$-plane. Hence
$D\lambda=\lambda_1\tau$ with $\lambda_1$ a function on that curve, and
$$Ds=\lambda D\tau+\lambda_1\tau^2,\qquad D\tau=2c(u+\sigma)+2d(v-\sigma)-2(h_F-a^2-2\delta tc)-\delta t\,\tau .$$
On the other hand $Ds=Du+Dv=2A-u^2-v^2=2Ga^2-\tfrac12as-s^2+2A^{(1)}+2A^{(0)}$. Write $u=(s+m)/2$, $v=(s-m)/2$.
Both expressions for $Ds$ are affine in $m$; comparing them, with (1.1),
$$m\,\beta_m=Q(a),\qquad \beta_m=(\alpha_u-\alpha_v)-\lambda(c-d)=(c-d)\Bigl(\frac1{16\,tcd}-\lambda\Bigr)-\frac{\delta t}4,$$
where $Q$ collects the terms without $m$; as $s,\tau$ are affine in $a$ over $K_B$, $Q\in K_B[a]$ has degree $\le2$.
$K_B$ is the field of rational functions in $c$ over the function field of the curve $\{F(t,p)=0\}$ (with $d=p/c$),
and $\beta_m=c\,(\tfrac1{16tp}-\lambda)-\tfrac{\delta t}{4}-\tfrac pc(\tfrac1{16tp}-\lambda)$ has the non-zero
constant term $-\delta t/4$. So $\beta_m\neq0$ and $u,v\in K_B[a]$; $\eta=Du+u^2-A\in K_B[a]$ because $D$ maps
$K_B[a]$ to itself. $\square$

**Proposition 2 (uses $\delta\ne0$; rows $R_3,R_5$).** There is no place of type (a).

*Proof.* If there is one, $B$ is invariant under $c\partial_c-d\partial_d$ (Prop. 1) and Lemma 2 applies.
$\mathbb C(S)=K_B(a)$ has the single place at infinity $a=\infty$. If $\deg Q\le1$ its centre has $a\ne0$; so
$\deg Q=2$: $m=\mu_2a^2+\dots$ with $\mu_2\ne0$, and $s=s_1a+s_0$. The centre is $(0:1:-1:\eta_*:0)$ and lies on a
conic of (K3), where $\eta=us$ or $-vs$, and $s=0$; so $\eta_*=0$, i.e. $\deg_a\eta\le3$: $\eta=e_3a^3+\dots$. Apply
(L) with the coordinates $(a,s,m,\eta)$, weights $(1,1,2,3)$, $\varepsilon=1/a$, residues $(1,s_1,\mu_2,e_3)$: the
leading forms $T_3,T_5$ of $R_3,R_5$ (both of weight 10) vanish there. By `fam_a.sing`
$$64\,t^2\,T_5-384\,T_3=-8\,m^5\,t^3cd\,(c+d).$$
Hence $\mu_2^5\,t^3cd(c+d)=0$ in $K_B$: $B=\{c+d=0\}$. But on this surface $t$ and $cd=-c^2$ are algebraically
independent, contradicting $F(t,cd)=0$. $\square$

*With rows 0-8 only* (added at round 18's merge; M160 REVIEW verdicts 2, 4; M165 REVIEW verdict 6): replace $R_3,R_5$
by $E_3=R_3-(t^2/6)R_5$, which lies in the ideal of $R_0,R_1,R_1',R_2$ (Lemma H″, M145 `hierarchy.md` §5). Its top
form at the weights $(1,1,2,3)$ is $m^5t^3cd(c+d)/48$, and $64t^2T_5-384T_3=-384\,\mathrm{top}(E_3)$; so the proof
goes through with $E_3$ alone, which vanishes on every $D$-invariant $S$ on which $6H_{03},W_{12},W_{21}$ vanish.

### 3.2 Types (b) and (c)

We treat (b) and then say what changes for (c). Let $\nu$ be a place of type (b). By Prop. 1,
$B=C_0\times\mathbb C^*_d$ for a curve $C_0$ in the $(t,c)$-plane, $K_B=\mathbb C(C_0)(d)$, and $t$ is not constant
on $C_0$. Let $\vartheta$ be the derivation of $\mathbb C(C_0)$ with $\vartheta t=t$, and
$$\lambda:=\vartheta c/c,\qquad \lambda_1:=\vartheta\lambda,\qquad u_1:=-2\lambda .$$
For $g\in\mathbb C(C_0)$, $Dg=\vartheta g\cdot\tau$. So $Dc=c\lambda\tau$, i.e. on $S$
$$u=\lambda\tau-\sigma=u_1a+u_c,\qquad u_c\in K_B.\tag{3.1}$$
*The coordinate $\rho:=r_2=A+\eta=Du+u^2$.* From (3.1), $Du=-D\sigma+\lambda D\tau+\lambda_1\tau^2$ with
$D\sigma=\delta t\tau+2c\lambda\tau-2d(v-\sigma)$ and
$D\tau=2c\lambda\tau+2d(v-\sigma)-2(h_F-a^2-2\delta tc)-\delta t\tau$; hence
$$\rho=2d(1+\lambda)\,v+\rho^{(2)}a^2+\rho^{(1)}a+\rho^{(0)},\qquad \rho^{(2)}=4\lambda^2+2\lambda+4\lambda_1,\quad
\rho^{(i)}\in K_B.\tag{3.2}$$
So $\mathbb C(S)=K_B(a,v)$ and $u,\rho,\eta\in K_B[a,v]$.

*The rows in the coordinates $(a,u,v,\rho)$* (substitute $\eta=\rho-A$), with weights $(1,1,2,2)$. By `fam_bc.sing`
(C1) the leading form of **every** row is a multiple of one quadric:
$$R_\ell=\mathrm{cof}_\ell\cdot\Lambda+N_\ell+M_\ell,\qquad \Lambda=9a^2+12au+8u^2+8dv-8\rho,\tag{3.3}$$
with $\mathrm{cof}_0=2t^2cd\,v^2$, $\mathrm{cof}_1=-18\,tcd\,v^3$ (weights $w_0=6$, $w_1=8$), $N_\ell$ of weight
$w_\ell-1$, $M_\ell$ of weight $\le w_\ell-2$. By (3.1), (3.2) the weight-2 part of $\Lambda|_S$ in $(a,v)$ is
$$-8d(1+2\lambda)\,v+\Lambda_2\,a^2,\qquad \Lambda_2=9+12u_1+8u_1^2-8\rho^{(2)}=9-40\lambda-32\lambda_1
=9+20u_1+16\,\vartheta u_1 .\tag{3.4}$$
Let $g_2\in K_B[a,v]$ be $R_0$ with (3.1), (3.2) substituted; it vanishes on $\Gamma$. Its total degree is $\le4$
(the velocity degree of $R_0$), and by (3.3), (3.4)
$$g_2=2t^2cd\bigl(-8d(1+2\lambda)\,v^3+\Lambda_2\,a^2v^2\bigr)+\sum_{(i,j)\in\mathcal N}g_{ij}a^iv^j,\qquad
\mathcal N=\{i+2j\le5,\ i+j\le4\}.\tag{3.5}$$

Put $n=-\nu(v)>0$, $n_a=-\nu(a)<n$ (type (b)).

**Newton polygon of (3.5).** In a sum that vanishes, the minimal valuation is attained by at least two terms; the
valuation of $a^iv^j$ is $-(in_a+jn)$. The points of $\mathcal N$ are: $j=2,i\le1$; $j=1,i\le3$; $j=0,i\le4$.
- *Let $\lambda\neq-\tfrac12$,* so $(0,3)$ is in the support. If $n_a\le0$, then $v^3$ is the unique term of minimal
  valuation ($in_a+jn\le2n$ for the others). So $n_a>0$; put $\theta=n/n_a>1$ and $\phi(i,j)=i+\theta j$; the maximum
  of $\phi$ over the support is attained at least twice. We have $\phi(0,3)=3\theta$, $\phi(2,2)=2+2\theta$,
  $\phi(3,1)=3+\theta$, $\phi(4,0)=4$, and every other point of $\mathcal N$ has
  $\phi\le\max(1+2\theta,\,2+\theta,\,3)<\min(3\theta,\,2+2\theta)$.
  If $\theta>2$: $(0,3)$ is the unique maximum; impossible.
  If $1<\theta<2$: $2+2\theta$ is strictly larger than $3\theta$, $3+\theta$ and $4$, so $(2,2)$ is not in the support:
  $\Lambda_2=0$. Then the maximum is attained twice among $(0,3),(3,1),(4,0)$ (all other points are $<3\theta$), and
  $3+\theta\neq4$; so either $3\theta=3+\theta\ge4$, i.e. $\theta=\tfrac32$, or $3\theta=4$ (and $(3,1)$ is not in the
  support), i.e. $\theta=\tfrac43$. Altogether
  $$\theta\in\{2,\tfrac32,\tfrac43\},\qquad\text{and }\Lambda_2=0\text{ if }\theta\neq2.$$
- *Let $\lambda=-\tfrac12$* (so $\lambda_1=0$, $\Lambda_2=29$, and there is no term $v^3$). If $n_a>0$, then $(2,2)$ is
  the unique maximum of $in_a+jn$ (because $n>n_a$). So $n_a\le0$: **$a$ is regular at $\nu$.**

**Case $\theta=2$.** $v/a^2$ has a residue $\mu\in k_\nu^*$; by (3.1), (3.2) the residues of $(u/a,\rho/a^2)$ are
$(u_1,\rho_2)$, $\rho_2=2d(1+\lambda)\mu+\rho^{(2)}$. By (L) and (3.3), $\Lambda(1,u_1,\mu,\rho_2)=0$, i.e.
$\rho_2=d\mu+u_1^2+\tfrac32u_1+\tfrac98$, which by (3.4) says
$$8(1-u_1)\,\mu d=9+20u_1+16\,\vartheta u_1 .\tag{3.6}$$
*Second order.* On $S$, (3.3) gives for $\ell=0,1$:
$\Lambda/a=-\bigl(N_\ell+M_\ell\bigr)a^{-(w_\ell-1)}\big/\bigl(\mathrm{cof}_\ell\,a^{-(w_\ell-2)}\bigr)$, and by (L)
the right side is regular at $\nu$ with residue $-N_\ell/\mathrm{cof}_\ell$ at $(1,u_1,\mu,\rho_2)$
($\mathrm{cof}_\ell\ne0$ there since $\mu\ne0$). The left side does not depend on $\ell$. By `fam_bc.sing` (C2)
$$\bigl(N_1\mathrm{cof}_0-N_0\mathrm{cof}_1\bigr)(1,u_1,\mu,\rho_2)=-6\,\mu^4t^3c^2d^2\cdot\Theta,\qquad
\Theta=(256u_1+328)\,\mu d+96u_1^2+104u_1-81 .$$
So $\Theta=0$. Multiplying by $(1-u_1)$ and inserting (3.6):
$$16\,(32u_1+41)\,\vartheta u_1=P(u_1),\qquad P(x)=96x^3-632x^2-1293x-288,\tag{3.7}$$
an identity in $\mathbb C(C_0)$. $P$ is irreducible over $\mathbb Q$ (`fam_bc.sing`, C4).
- If $u_1$ is constant, then $P(u_1)=0$, so $u_1\notin\mathbb Q$. But $d\log c=\lambda\,d\log t$ on the complete
  curve $\bar C_0$; at a zero or pole of $t$ the residues give $\lambda=\operatorname{ord}(c)/\operatorname{ord}(t)\in\mathbb Q$.
  Contradiction.
- If $u_1$ is not constant, it is a surjective map $\bar C_0\to\mathbb P^1$ and (3.7) reads
  $d\log t=u_1^*\omega$, $\omega=\dfrac{16(32x+41)}{P(x)}dx=\sum_i\kappa_i\dfrac{dx}{x-x_i}$, with $x_i$ the three roots
  of $P$ and $\kappa_i=16(32x_i+41)/P'(x_i)$; $\sum\kappa_i=0$ because $\omega$ is regular at $\infty$. At a point where
  $u_1=x_i$ with multiplicity $e$, the residue of $d\log t$ is $e\kappa_i\in\mathbb Z$. So all $\kappa_i\in\mathbb Q$;
  they are conjugate over $\mathbb Q$ ($P$ irreducible), hence equal, hence all $0$, i.e. $x_i=-\tfrac{41}{32}$.
  Contradiction.

**Cases $\theta=\tfrac32$ and $\theta=\tfrac43$.** Here $\Lambda_2=0$. Adjoin $\alpha=a^{1/2}$ (resp. $a^{1/3}$),
extend $\nu$, and use the weights $(a,u,v,\rho)=(2,2,3,4)$ (resp. $(3,3,4,6)$) and $\varepsilon=1/\alpha$. The
residues of $(a,u,v,\rho)\cdot\varepsilon^{\text{weights}}$ are $(1,u_1,\mu,\rho^{(2)})$ with $\mu\ne0$. By
`fam_bc.sing` (C3), for these weights the leading form of every row is $\mathrm{cof}_\ell\cdot\Lambda^{(4)}$,
$\Lambda^{(4)}=9a^2+12au+8u^2-8\rho$, with the same cofactors; $\Lambda^{(4)}(1,u_1,\rho^{(2)})=\Lambda_2=0$. The
same second-order comparison of rows 0 and 1 (now for $\Lambda^{(4)}\varepsilon^{2w_a-1}$) gives, by (C3),
$$-6\,\mu^4t^3c^2d^2\,(96u_1^2+104u_1-81)=0 .$$
So $u_1$ is a root of $96x^2+104x-81$, which is irreducible over $\mathbb Q$ (C4): $u_1$ is an irrational constant,
contradicting $\lambda\in\mathbb Q$ as before.

**Case $\lambda=-\tfrac12$ (uses $\delta\ne0$).** Then $\vartheta\log(tc^2)=1+2\lambda=0$: $B=\{tc^2=k_0\}$. By the
Remark after Prop. 1 all places at infinity are of type (b), and by the Newton polygon $a$ is regular at each of
them. So $a\in L$. Extend $\vartheta$ ($\vartheta d=0$) and $\partial_d$ ($\partial_d|_{\mathbb C(C_0)}=0$) from
$K_B$ to $L$; they commute, and for $g\in L$: $Dg=\vartheta g\cdot\tau+d\,\partial_dg\cdot(v-\sigma)$. Now
$\tau,\sigma\in L$, $v$ is transcendental over $L$, and $Da=h_F-a^2-2\delta tc\in L$. Hence $\partial_da=0$ and
$\vartheta a\cdot\tau=h_F-a^2-2\delta tc$. Applying $\partial_d$ ($\partial_d\tau=2$): $\vartheta a=0$. So
$a\in\mathbb C$ and $2\delta\,tc=h_F-a^2$ is constant on $B$; with $tc^2=k_0$ and $\delta\neq0$, $t$ is constant.
Contradiction.

**Type (c).** $B=C_0\times\mathbb C^*_c$, $\lambda=\vartheta d/d$, $v=\sigma+\lambda\tau=v_1a+v_c$, $v_1=-2\lambda$,
$\rho:=s_2=A-\eta=Dv+v^2=2c(1+\lambda)u+\rho^{(2)}a^2+\dots$ with the same $\rho^{(2)}$ (now
$D\sigma=\delta t\tau+2c(u+\sigma)-2d\lambda\tau$). `fam_bc.sing` (side 2) gives (3.3) in the coordinates
$(a,v,u,\rho)$ with $\Lambda'=9a^2+12av+8v^2+8cu-8\rho$, $\mathrm{cof}_0=2t^2cd\,u^2$, $\mathrm{cof}_1=-6tcd\,u^3$,
the same $\Theta$ (with $c$ in place of $d$; prefactor $-2\mu^4t^3c^2d^2$) and the same quadratic. So the Newton
polygon and the cases $\theta\in\{2,\frac32,\frac43\}$ go through verbatim. In the case $\lambda=-\tfrac12$:
$B=\{td^2=k_0\}$, $a\in L$, $Da=\vartheta a\cdot\tau+c\,\partial_ca\cdot(u+\sigma)$ with $u$ transcendental over $L$,
so $\partial_ca=0$; applying $\partial_c$ to $\vartheta a\cdot\tau=h_F-a^2-2\delta tc$ gives $\vartheta a=-\delta t$,
so $a=a_0-\delta t$, $a_0\in\mathbb C$; inserting, $-2\delta\,td=h_F-a_0^2$, so $td$ and $td^2$ are constant and
($\delta\ne0$) $t$ is constant. Contradiction.

**Proposition 3 (uses $\delta\ne0$ only for $\lambda=-\frac12$; rows $R_0,R_1$).** There is no place of type (b) or
(c). $\square$

## 4. Step 3: normal form

**Proposition 4 ($\delta\neq0$).** $\mathbb C(S)=L(a)$, and on $S$
$$u=Ua+u_0,\quad v=Va+v_0,\quad \eta=\tfrac{U-V}2a^2+e_1a+e_0,\qquad (U,V)\in\{(Y,0),(0,Y)\},\quad u_0,v_0,e_1,e_0\in L.$$
$B$ is invariant under $\xi_1$ if $(U,V)=(Y,0)$ ("direction 1"), under $\xi_2$ if $(U,V)=(0,Y)$ ("direction 2").
For $g\in L$:
$$Dg=a\,\xi g+\zeta g,\qquad \xi=\xi_1\text{ resp. }\xi_2,\qquad
\zeta=t\tau_0\,\partial_t+c(u_0+\sigma)\,\partial_c+d(v_0-\sigma)\,\partial_d .\tag{4.1}$$

*Proof.* By Props. 1–3 every place at infinity $\nu$ has a centre with $a\ne0$. Put $h=1/a$, $U_1=u/a$, $V_1=v/a$,
$E_1=\eta/a^2$: all regular at $\nu$, and $\nu(h)>0$. By (K3) the top part of row $\ell$ is $t^{\nu_\ell}cd\,f_\ell$,
and there are $c_\ell\in\mathbb Q[U_1,V_1,E_1,G]$ with $\sum_\ell c_\ell f_\ell(1,U_1,V_1,E_1,G)=3(U_1+V_1)-4G$. On
$S$, $0=h^{d_\ell}R_\ell/(t^{\nu_\ell}cd)=f_\ell(1,U_1,V_1,E_1,G)+h\,r_\ell$ with $r_\ell\in K_B[U_1,V_1,E_1,h]$.
Hence $3(U_1+V_1)-4G=-h\sum c_\ell r_\ell$ has valuation $\ge\nu(h)$; multiplying by $a/3$:
$$s-Ya\ \text{ is regular at every place at infinity, hence everywhere:}\qquad s_0:=s-Ya\in L.$$
*Case A: the linear forms $u+v-Ya$ and $\alpha\tau+\beta(u+\sigma)+\gamma(v-\sigma)$ of (1.2) have non-proportional
linear parts in $(a,u,v)$.* Then on $\Gamma$ the point $(a,u,v)$ satisfies two independent affine equations over
$L$, so it lies on a line; $a$ is not constant on $\Gamma$ (it has a pole), so $u=Ua+u_0$, $v=Va+v_0$ with
$U,V,u_0,v_0\in L$.
*Case B: proportional.* Then $\beta=\gamma$, so $B$ is invariant under $c\partial_c-d\partial_d$ and Lemma 2 gives
$m=Q(a)/\beta_m$. $\deg Q=2$ would give a place with centre $(0:1:-1)$, excluded by Prop. 2. So $\deg Q\le1$ and
again $u,v$ are affine in $a$ (over $K_B$).
In both cases the chain rule with $Dt=t(-2a+\tau_0)$, $Dc=c(Ua+u_0+\sigma)$, $Dd=d(Va+v_0-\sigma)$ shows that $D$ maps
$L$ to $L+La$, hence $L[a]$ to itself ($Da=h_F-a^2-2\delta tc$). So $\eta=Du+u^2-A\in L[a]$ and $\mathbb C(S)=L(a)$;
its only place at infinity is $a=\infty$, with centre $(1:U:V:\cdot)$, so $(U,V)=(Y,0)$ or $(0,Y)$ by (K3), $B$ is
$\xi_1$- resp. $\xi_2$-invariant by Prop. 1, and the chain rule is (4.1). Finally, if $V=0$: $\eta=A-v_0^2-Dv_0$ has
degree $\le2$ in $a$ with $a^2$-coefficient $A^{(2)}(1,Y,0)=G-\tfrac Y4=\tfrac Y2$; if $U=0$: $\eta=Du_0+u_0^2-A$ has
$a^2$-coefficient $-A^{(2)}(1,0,Y)=-\tfrac Y2$. $\square$

**Two consequences of invariance used below.**
- *Tangency.* Let $g$ be a rational function of the positions, regular at the generic point of $B$ and vanishing
  on $B$. Then $Dg=0$ on $S$, and $Dg=a\,(\xi g)|_B+(\zeta g)|_B$ by the chain rule as in (4.1); since $a$ is
  transcendental over $L$,
  $$(\zeta g)|_B=0 .\tag{4.2}$$
  (Equivalently: the $a^0$-coefficient of (1.2), $\alpha\tau_0+\beta(u_0+\sigma)+\gamma(v_0-\sigma)=0$.)
- *The difference.* $D(u-v)=2\eta-u^2+v^2$. In direction 1, $u-v=Ya+m_0$ with $m_0:=u_0-v_0$, and
  $DY=-Y(\tau+s)$; the $a^1$-coefficients give $\xi_1m_0-Y(\tau_0+s_0)=2e_1-2Yu_0$. For $Y=0$:
  $$\xi m_0=2e_1,\qquad \xi=-2t\partial_t .\tag{4.3}$$

## 5. Step 4: three equations on the line bundle, from the vector field alone

From here on **only the field $D$ is used, not the rows.** Let $S$ be in the normal form of Prop. 4, $\xi=\xi_1$
(direction 1) or $\xi_2$ (direction 2), $s_0=u_0+v_0$, $m_0=u_0-v_0$. Write $A^{(1)}=\alpha_aa+\alpha_uu+\alpha_vv$; by
`check_field.sing` (F3), with $\kappa=(\omega_F-4)/12$,
$$\alpha_a=\frac{h_F\omega_G}{8\,tcd}+\frac{3\kappa\delta}{4\,cd}+\frac{\delta\omega_G}8\Bigl(\frac1c-\frac1d\Bigr)
+\frac3{16\,t}\Bigl(\frac1c+\frac1d\Bigr)+\frac{c+d}2,\qquad
\alpha_u=\frac1{16\,td}-\frac{\delta t}4-c-d,\qquad \alpha_v=\frac1{16\,tc}-c-d .$$
Let $E^{(2)}$ be the part of $E=D\eta$ of velocity degree 2 and $b_E:=E^{(2)}(1,U,V,\tfrac{U-V}2)$, a function of the
positions.

**Lemma 5 (field only).** In direction 1:
$$\begin{aligned}
\xi_1s_0&=-\bigl(\tfrac12+Y\bigr)s_0+Y\tau_0+2\alpha_a+2Y\alpha_u,\\
\xi_1m_0&=2e_1-Y\,m_0+Y\tau_0,\\
\xi_1e_1&=\bigl(\tfrac72-Y\bigr)e_1-\tfrac54m_0+\tfrac Y2\tau_0+b_E .
\end{aligned}\tag{5.1}$$
In direction 2: the same with $\xi_2$, with $\alpha_v$ in place of $\alpha_u$ in the first line, with second line
$\xi_2m_0=2e_1-Y\,m_0-Y\tau_0$ and third line $\xi_2e_1=(\tfrac72-Y)e_1-\tfrac54m_0-\tfrac Y2\tau_0+b_E$.
Written with $Y=\kappa/(tcd)$, the functions $Y\tau_0$, $\alpha_a$, $Y\alpha_u$, $Y\alpha_v$ and $b_E$ are Laurent
polynomials in $(t,c,d)$ **without positive powers of $t$** (for $b_E$: `check_ode.sing`; the others are visible).

*Proof* (direction 1; $u=Ya+u_0$, $v=v_0$, $\eta=\tfrac Y2a^2+e_1a+e_0$, $s=Ya+s_0$). By (4.1), $Dg=a\,\xi_1g+\zeta g$
for $g\in L$. From $Y=\kappa/(tcd)$: $DY=-Y(\tau+s)=Y(2-Y)\,a-Y(\tau_0+s_0)$. And $Da=h_F-a^2-2\delta tc$. Hence the
coefficient of $a^1$ in $D(Ya+g)$, $g\in L$, is $\xi_1g-Y(\tau_0+s_0)$, and the coefficient of $a^2$ in
$D(\tfrac Y2a^2+e_1a+e_0)$ is $-\tfrac Y2(\tau_0+s_0)+\xi_1e_1-e_1$.
- $D(u+v)=2A-u^2-v^2=2Ga^2-\tfrac12as-s^2+2A^{(1)}+2A^{(0)}$. Coefficient of $a^1$ on the right:
  $-\tfrac12s_0-2Ys_0+2\alpha_a+2Y\alpha_u$. So $\xi_1s_0-Y(\tau_0+s_0)=-\tfrac12s_0-2Ys_0+2\alpha_a+2Y\alpha_u$: the first
  line. (`check_s0.sing` re-derives this $a^1$-coefficient from the field, in both directions.)
- $D(u-v)=2\eta-u^2+v^2$. Coefficient of $a^1$ on the right: $2e_1-2Yu_0=2e_1-Y(s_0+m_0)$. So
  $\xi_1m_0-Y(\tau_0+s_0)=2e_1-Y(s_0+m_0)$: the second line.
- $D\eta=E=E^{(3)}+E^{(2)}+\dots$ with $E^{(3)}=D_v\eta=\tfrac54a^2(v-u)+\tfrac52a\eta-\eta s$ by (2). On the line bundle
  the coefficient of $a^2$ in $E$ is $dE^{(3)}(p)\cdot(u_0,v_0,e_1)+E^{(2)}(p)$, $p=(1,Y,0,\tfrac Y2)$, i.e.
  $(-\tfrac54-\tfrac Y2)u_0+(\tfrac54-\tfrac Y2)v_0+(\tfrac52-Y)e_1+b_E=-\tfrac54m_0-\tfrac Y2s_0+(\tfrac52-Y)e_1+b_E$
  (`check_ode.sing` confirms this from the field). So
  $\xi_1e_1=e_1+\tfrac Y2(\tau_0+s_0)-\tfrac54m_0-\tfrac Y2s_0+(\tfrac52-Y)e_1+b_E$: the third line.

Direction 2 ($u=u_0$, $v=Ya+v_0$, $\eta=-\tfrac Y2a^2+e_1a+e_0$) is the same computation. $\square$

*Mechanical confirmation.* `check_lemma5.sing` forms $D(u)-(A+\eta-u^2)$, $D(v)-(A-\eta-v^2)$, $D(\eta)-E$ on the line
bundle directly from `rows/field.txt`, with independent symbols for $\xi g$, $\zeta g$ ($g=u_0,v_0,e_1,e_0$), and
checks that the top coefficients in $a$ vanish identically and that the next ones are exactly the three lines of
(5.1), in both directions.

**The orbits of $\xi$.** By Prop. 1, in direction 1, $B=\{F(d,x)=0\}$ with $x=c-\tfrac{\kappa}{2td}$: $B$ is the product
of an irreducible curve $C_F$ in the $(d,x)$-plane with the $t$-line, a point being $(t,\ c=x+\tfrac{\kappa}{2td},\ d)$;
$K_B=\mathbb C(C_F)(t)$ and $\xi_1=-2t\,\partial_t$ on $K_B$, with $\mathbb C(C_F)$ as constants. (Direction 2:
$x'=d-\tfrac{\kappa}{2tc}$ and $C_F$ in the $(c,x')$-plane. For $\omega_F=4$: $\kappa=0$, $x=c$.)

**Lemma 6 (growth at $t=\infty$; field only).** Assume $x\not\equiv0$ on $C_F$. Let $\mathbb K$ be an algebraic closure
of $\mathbb C(C_F)$ and $P=\bigcup_e\mathbb K((t^{-1/e}))$ the field of Puiseux series in $1/t$, with the derivation
$\theta=-2t\,\tfrac{d}{dt}$ ($\theta t^r=-2r\,t^r$). Embed $L$ into $P$ over $K_B$; then $\xi=\theta$ on $L$. In $P$, the
series $s_0,m_0,e_1$ contain no power $t^r$ with $r>\tfrac14$. In particular $u_0,v_0$ contain no power $t^r$ with
$r>\tfrac14$.

*Proof.* $P$ is algebraically closed and $L/K_B$ is finite, so the embedding exists; $\theta$ extends $\xi|_{K_B}$, and
a derivation extends uniquely to an algebraic extension, so $\theta|_L=\xi$. Since $x\ne0$ in $\mathbb K$,
$c=x+\tfrac{\kappa}{2td}$ and $1/c$ lie in $\mathbb K[[1/t]]$; so every Laurent polynomial in $(t,c,d)$ without positive
powers of $t$ lies in $\mathbb K[[1/t]]$, and $Y\in\tfrac1t\mathbb K[[1/t]]$. Hence (5.1) is a system
$$\theta w=M\,w+b,\qquad w=(s_0,m_0,e_1)^{\mathsf T},\quad b\in\mathbb K[[1/t]]^3,\quad
M\in M_0+\tfrac1t\mathbb K[[1/t]]^{3\times3},\quad
M_0=\begin{pmatrix}-\tfrac12&0&0\\0&0&2\\0&-\tfrac54&\tfrac72\end{pmatrix}$$
($b=(Y\tau_0+2\alpha_a+2Y\alpha_u,\ Y\tau_0,\ \tfrac Y2\tau_0+b_E)$ in direction 1).
Let $r$ be the largest exponent occurring in $w$, with coefficient vector $w_r\ne0$, and suppose $r>0$. Comparing the
coefficients of $t^r$: $-2r\,w_r=M_0w_r$. The eigenvalues of $M_0$ are $-\tfrac12,\ 1,\ \tfrac52$
($\lambda^2-\tfrac72\lambda+\tfrac52=(\lambda-1)(\lambda-\tfrac52)$), so $-2r=-\tfrac12$, $r=\tfrac14$. $\square$

## 6. Step 5: the order-$a^0$ part of $D$ is not tangent to $B$

**Proposition 6 (uses $\delta\ne0$; no rows).** The normal form of Prop. 4 is impossible, for every value of
$\omega_F$.

*Proof.* We treat direction 1 and note the changes for direction 2.

*Step A: the tangency at $t=\infty$ (uses $\delta\neq0$). Claim: $B=B_{k_1}:=\{cd-\tfrac{\kappa}{2t}=k_1\}$ for a
constant $k_1$.* If $x\equiv0$ on $C_F$, this holds with $k_1=0$ (this can happen only for $\kappa\ne0$). Otherwise
apply (4.2) to $g=F(d,x)$: with $\zeta d=d(v_0-\sigma)$ and
$\zeta x=c(u_0+\sigma)+\tfrac{\kappa}{2td}(\tau_0+v_0-\sigma)$,
$$F_d\cdot d\,(v_0-\sigma)+F_x\cdot\Bigl[c\,(u_0+\sigma)+\frac{\kappa}{2td}(\tau_0+v_0-\sigma)\Bigr]=0 .\tag{6.1}$$
This is an identity in $L\subset P$, with $F_d,F_x,d,x\in\mathbb K$, $c=x+\tfrac{\kappa}{2td}$,
$\sigma=\delta t+2(c-d)$, $\tau_0=2(c+d)-\delta t$. Take the coefficient of $t^1$: by Lemma 6, $u_0,v_0$ do not
contribute, and $\tfrac{\kappa}{2td}(\tau_0-\sigma)$ has no $t^1$-term. What remains is
$$\delta\,(x\,F_x-d\,F_d)=0\quad\text{on }C_F .$$
As $\delta\neq0$, the curve $C_F$ is invariant under $x\partial_x-d\partial_d$; since $x\not\equiv0$ on it, $dx$ is a
constant $k_1\neq0$ on $C_F$, i.e. $cd-\tfrac{\kappa}{2t}=k_1$ on $B$. (In words:
$\zeta=\delta t\,(-t\partial_t+c\partial_c-d\partial_d)+o(t)$, and the leading part must be tangent to $B$ at
$t=\infty$.) *Direction 2:* the same with $(c,x')$ in place of $(d,x)$; the $t^1$-coefficient is
$\delta\,(cF_c-x'F_{x'})$, so $c\,x'=cd-\tfrac{\kappa}{2t}$ is constant: the same family $B_{k_1}$.

*Step B: $\zeta$ is not tangent to $B_{k_1}$.* Apply (4.2) to $g=cd-\tfrac{\kappa}{2t}-k_1$: $\zeta(cd)=cd\,(u_0+v_0)$
and $\zeta(-\tfrac{\kappa}{2t})=\tfrac{\kappa}{2t}\tau_0$, so
$$s_0=-\frac{\kappa}{2\,tcd}\,\tau_0=-\frac Y2\,\tau_0\quad\text{on }B_{k_1}.\tag{6.2}$$
So the tangency determines $s_0$. Insert this into the first line of (5.1): with $\xi_1Y=Y(2-Y)$ and
$\xi_1\tau_0=2Yc+2\delta t$, the left side is $-\tfrac12\bigl(Y(2-Y)\tau_0+2Y^2c+2Y\delta t\bigr)$ and the right side is
$(\tfrac12+Y)\tfrac Y2\tau_0+Y\tau_0+2\alpha_a+2Y\alpha_u$. Their difference is
$$\Xi:=\tfrac94\,Y\tau_0+Y^2c+Y\delta t+2\alpha_a+2Y\alpha_u=0\quad\text{on }B_{k_1}\tag{6.3}$$
(direction 2: $\Xi=\tfrac94Y\tau_0+Y^2d+Y\delta t+2\alpha_a+2Y\alpha_v$). $\Xi$ is an explicit Laurent polynomial in
$(t,c,d)$.
- *$k_1\neq0$.* On $B_{k_1}$, $(t,d)$ are free coordinates and $c=(k_1+\tfrac{\kappa}{2t})/d\to k_1/d$ for
  $t\to\infty$. Then $Y\tau_0\to-\tfrac{\kappa\delta}{cd}$, $Y^2c\to0$, $Y\delta t=\tfrac{\kappa\delta}{cd}$,
  $2\alpha_a\to\tfrac{3\kappa\delta}{2cd}+\tfrac{\delta\omega_G}4(\tfrac1c-\tfrac1d)+c+d$,
  $2Y\alpha_u\to-\tfrac{\kappa\delta}{2cd}$, so
  $$\lim_{t\to\infty}\Xi=-\frac{\kappa\delta}{4cd}+\frac{\delta\omega_G}4\Bigl(\frac1c-\frac1d\Bigr)+c+d
  \;\overset{c=k_1/d}{=}\;\Bigl(\frac{\delta\omega_G}{4k_1}+1\Bigr)d+\Bigl(k_1-\frac{\delta\omega_G}4\Bigr)\frac1d
  -\frac{\kappa\delta}{4k_1}=0\quad\text{for all }d .$$
  The coefficients of $d$ and $1/d$ give $\delta\omega_G=-4k_1$ and $\delta\omega_G=4k_1$, so $k_1=0$. Contradiction.
  (The constant term gives $\kappa\delta=0$ in addition. In direction 2, $2Y\alpha_v\to0$, so the constant term is
  $+\tfrac{\kappa\delta}{4k_1}$ and the other two coefficients are the same.)
- *$k_1=0$ (then $\kappa\ne0$; uses $\delta\ne0$).* $B_0=\{tcd=\tfrac\kappa2\}=\{Y=2\}$, with free coordinates $(t,d)$
  and $c=\tfrac{\kappa}{2td}$. With $Y=2$ and $\tfrac1{cd}=\tfrac{2t}{\kappa}$:
  $\Xi=\tfrac92\tau_0+4c+2\delta t+2\alpha_a+4\alpha_u$, and the terms containing $\delta t$ are
  $-\tfrac92\delta t+2\delta t+3\delta t-\delta t=-\tfrac12\delta t$ (from $\tfrac92\tau_0$, $2\delta t$,
  $2\cdot\tfrac{3\kappa\delta}{4cd}$, $4\alpha_u$). All other terms of $\Xi|_{B_0}$ are monomials different from
  $t^1d^0$:
  $$\Xi|_{B_0}=-\frac{\delta}2\,t+\frac{\delta\omega_G}{2\kappa}\,td+\Bigl(6+\frac3{4\kappa}\Bigr)d+\frac{h_F\omega_G}{2\kappa}
  -\frac{\delta\omega_G}{4d}+\Bigl(5\kappa+\frac58\Bigr)\frac1{td}.$$
  So the coefficient of $t^1d^0$ is $-\tfrac\delta2\ne0$. Contradiction. (Direction 2: $\Xi|_{B_0}$ has the
  $t^1d^0$-coefficient $+\tfrac\delta2$: there $4\alpha_v$ contains no $\delta t$.) $\square$

`check_s0.sing` re-computes, for both directions, the derivation of $\Xi$ from (6.2) and (5.1), $\lim\Xi$ on
$B_{k_1}$ and $\Xi|_{B_0}$.

*Remarks.* (1) For $\omega_F=4$ nothing changes: $\kappa=0$, $Y=0$, $x=c$, $B=C\times\mathbb C^*_t$; Step A gives
$C=\{cd=k_1\}$ with $k_1\ne0$, and Step B gives $\delta\omega_G=4k_1=-4k_1$, which is impossible. (2) Step B for $k_1\neq0$ uses neither $\delta\neq0$ nor the
value of $\omega_F$. (3) Prop. 6 can also be proved with the rows: the coefficients of $a^{d_\ell-1}$ of
$R_0,R_1,R_2$ determine $(u_0,v_0,e_1)$ explicitly, and the tangency fails for these explicit functions. That was my
first route; it is kept as an independent confirmation in Appendix A (and a third one, for $\omega_F\ne4$, in
Appendix B). The two routes agree: the explicit solution of Appendix A is regular at $t=\infty$ (consistent with
Lemma 6), and for a solution regular at $t=\infty$ one has $\xi w\to0$, so (5.1) predicts its limit: in direction 1,
$s_0\to2\lim(Y\tau_0+2\alpha_a+2Y\alpha_u)=\tfrac{\delta\omega_G}2(\tfrac1c-\tfrac1d)+2(c+d)$,
$e_1\to-\tfrac12\lim Y\tau_0=\tfrac{\kappa\delta}{2cd}$, and
$m_0\to\tfrac45\lim(\tfrac72e_1+\tfrac Y2\tau_0+b_E)=\tfrac{\delta\omega_G}2(\tfrac1c+\tfrac1d)-2(c-d)$ (with $\lim b_E$ from
`check_ode.sing`). These are exactly the values (A.3) computed from the rows; the same holds in direction 2.
For $\omega_F=4$ the agreement is exact, not only at $t=\infty$: the first line of (5.1) is then
$\xi s_0=-\tfrac12s_0+2\alpha_a$, and inserting $s_0=s_{-2}t^{-2}+s_{-1}t^{-1}+s_{00}$ (the form found from the rows in
Prop. A2(ii)) gives $s_{00}=\tfrac{\delta\omega_G}2(\tfrac1c-\tfrac1d)+2(c+d)$,
$\tfrac52s_{-1}=\tfrac{h_F\omega_G}{4cd}+\tfrac{3(c+d)}{8cd}$ and $s_{-2}=0$: the first two are exactly the values found
from the rows, and the third is the compatibility condition $\ell_{FG}=-2\omega_G$ of the rows' system.


**Proof of the Theorem.** If $\pi|_S$ is not dominant, Props. 1–4 give the normal form, and Prop. 6 excludes it.
$\blacksquare$

## 7. Where $\delta\ne0$ and the rows are used

**$\delta\neq0$** is used in exactly four places:
1. Lemma 2: $\beta_m\ne0$ because its constant term in $c$ is $-\delta t/4$. (Used in Prop. 2 and in Prop. 4,
   Case B.) For $\delta=0$, $\beta_m=(c-d)(\tfrac1{16tcd}-\lambda)$ vanishes identically iff
   $\lambda=\tfrac1{16tcd}$ on $B$, i.e. iff $B=\{16\,tcd+1=Ct\}$ for a constant $C$ (from $B=\{cd=\phi(t)\}$,
   $\lambda=t\phi'/\phi$).
2. Prop. 3, case $\lambda=-\tfrac12$ ($B=\{tc^2=k_0\}$ or $\{td^2=k_0\}$): $2\delta tc=h_F-a^2$ resp.
   $2\delta td=a_0^2-h_F$ forces $t$ constant.
3. Prop. 6, Step A: the $t^1$-coefficient of the tangency at $t=\infty$ is $\delta\,(xF_x-dF_d)$.
4. Prop. 6, Step B, case $k_1=0$ ($B=\{Y=2\}$): the $t^1$-coefficient of $\Xi$ is $\mp\tfrac\delta2$.

Prop. 1, the cases $\theta\in\{2,\frac32,\frac43\}$ of Prop. 3, Lemmas 5 and 6, and Step B of Prop. 6 for $k_1\ne0$ do
not use it. (Appendix B does not use it either; so for $\delta=0$ and $\omega_F\neq4$ the normal form of Prop. 4 is
still impossible.)

**Rows.** Props. 1 and 4: only through (K3) (top parts of the eight rows; $R_0$ for the integrality of $\eta$).
Prop. 2: $R_3,R_5$. Prop. 3: $R_0,R_1$. Lemmas 5, 6 and Prop. 6: **no rows**. So the proof uses $R_0,R_1,R_3,R_5$
directly and $R_2,R_4,R_6,R_7$ only inside (K3). Only the two top weights of $R_0,R_1,R_3,R_5$ at the three special
boundary points are used; the level-5 constants $h_{FFFF},m_{\dots}$ never enter. Besides the rows, the proof uses the
field: $Dt,Dc,Dd,Da$; $Du-Dv=2\eta-u^2+v^2$; $Du+Dv=2A-u^2-v^2$ with $A^{(2)}$, $A^{(1)}$; the degree bounds of $D$;
$E^{(3)}=D_v\eta$ and the $t$-degree of $E^{(2)}(p)$. (The appendices use $R_0,R_1,R_2$, resp. also $R_3,R_6$, to order
$a^{d_\ell-1}$; the system (A.1) contains only the constants $\delta,h_F,\omega_F,\omega_G,\ell_{FG},\ell_{GG}$.)

## 8. Scripts (directory `work/`; each: `cd work && Singular -q < NAME`; all at once: `cd work && sh run_all.sh`, about 15 s; outputs of my runs are in `work/out/`)

| script | checks | time |
|---|---|---|
| **main line** | | |
| `check_field.sing` | F1, F2: degrees and top parts (2) of $D$; F3: $Du,Dv$; prints $A^{(1)}$ (the $\alpha_a,\alpha_u,\alpha_v$ of §5) and (1.1) | <1 s |
| `fam_a.sing` | Prop. 2: $64t^2T_5-384T_3=-8m^5t^3cd(c+d)$ | <1 s |
| `fam_bc.sing` | Prop. 3: C1 (3.3) for all rows; C2 ($\Theta$); C3 (weights $(2,2,3,4)$, $(3,3,4,6)$); C4 (irreducibility); both sides | 2 s |
| `check_lemma5.sing` | Lemma 5: all three lines of (5.1), both directions, derived mechanically from the field (symbolic $\xi g,\zeta g$); top coefficients in $a$ vanish; $b_E$ has no positive power of $t$. All differences print `0` | <1 s |
| `check_s0.sing` | Prop. 6, Step B: (1) the $a^1$-coefficient of $Du+Dv$ on the line bundle again; (2) $\lim_{t\to\infty}\Xi$, its three coefficients on $B_{k_1}$, and the six coefficients of $\Xi|_{B_0}$; (3) the derivation of $\Xi$ (6.3) from $s_0=-\tfrac Y2\tau_0$ and (5.1). Both directions | <1 s |
| `check_ode.sing` | Lemma 5, third line: the $a^3$- and $a^2$-coefficients of $E$ on the line bundle, from the field: linear part $(\mp\tfrac Y2-\tfrac54,\ \mp\tfrac Y2+\tfrac54,\ \tfrac52-Y)$, and $b_E$ (with $Y=\kappa/(tcd)$) has degree 0 in $t$; prints its limit at $t=\infty$ | <1 s |
| **cross-checks of §2–§3 by direct substitution** (no weights, no leading-form extraction) | | |
| `check_misc.sing` | the identities for $Dt,Dc,Dd,Du\pm Dv$; Lemma 2 ($\beta_m$, $\deg Q\le2$); the formulas for $s_0$, $n_0$ of Prop. A2(ii), symbolic in $t,c,d$ and all constants. All differences print `0` | <1 s |
| `check_branch.sing` | $D_a$; (3.1), (3.2); $R_0,R_1$ on the branch $u=u_1a+u_c$, $v=\mu a^2+\mu_1a+\mu_0$, $\rho=\rho_2a^2+\rho_1a+\rho_0$: top coefficients $=\mathrm{cof}_\ell\Lambda$, and $\mathrm{cof}_0c_7(R_1)-\mathrm{cof}_1c_5(R_0)=-6\mu^4t^3c^2d^2\Theta$ independently of $u_c,\mu_1,\mu_0,\rho_1,\rho_0$; the identity of Prop. 2 on $s=s_1a+s_0$, $m=\mu a^2+\dots$, $\eta=e_3a^3+\dots$. All differences print `0` | 1 s |
| `check_branch_c.sing` | the same for type (c) (the mirror is not an exact symmetry when $\delta\ne0$): mirrored (3.1), (3.2), $\Lambda'$, $\Theta$. All differences print `0` | <1 s |
| `check_branch2.sing` | the same for the Puiseux branches $a=\alpha^n$, $v=\mu\alpha^{n+1}+\dots$, $n=2,3$ ($\theta=\tfrac32,\tfrac43$): the quadratic $96u_1^2+104u_1-81$. All differences print `0` | <1 s |
| **Appendix A** (second proof of Prop. 6, with the rows $R_0,R_1,R_2$) | | |
| `dir_de.sing` | (A.1) for both directions: top parts vanish, the linear parts, $\Delta$ (A.2). (Also writes `minors_dir1.txt`, `minors_dir2.txt` for Appendix B.) | 1 s |
| `check_tinf.sing` | Lemma A1.2: after $Y=\kappa/(tcd)$, $\Delta_1,\Delta_2,\Delta_3$ have only negative powers of $t$, $\Delta=\mp90720\kappa/(tcd)+\dots$; prints the $1/t$-coefficients, whose quotients are the limit values (A.3) used in Step B (both directions) | <1 s |
| `dir_tan_Bk.sing` | Prop. A2(i), Step B, $k_1\ne0$ (proved by hand from (A.3); this is the exact cross-check): the 29 coefficient conditions of (A.5) on $B_{k_1}$ generate $(k_1\delta,k_1^2)$, i.e. the unit ideal after saturation by $k_1$ (both directions) | <1 s |
| `dir_tan_B0.sing` | Prop. A2(i), Step B, $k_1=0$: prints the 7 coefficients of $\Delta_1+\Delta_2+\tau_0\Delta$ on $B_0$ (among them $-2286144\,\delta$ at $t^1d^0$; the script lists the monomials multiplied by $t^{12}d^{12}$); they generate the unit ideal (both directions) | <1 s |
| `dir_Y0.sing` | Prop. A2(ii): rows of (A.1) for $\omega_F=4$ ($K_0,K_1,K_2$) | <1 s |
| `check_point5.sing` | Lemma A1.2, the limit values (A.3): rows 0,1,2 solved by direct substitution of the line at $t=10^3,10^6,10^9$ (generic constants); $t\cdot(u_0-\lim)$, $t\cdot(v_0-\lim)$, $t\cdot(e_1-\lim)$ stay bounded (they converge), both directions | <1 s |
| `check_point4.sing` | Prop. A2(i), Step B, at rational points with generic constants: on $B_{k_1}$ ($k_1\ne0$) and on $B_0$ the rows 0,1,2 are solved by direct substitution of the line and the tangency expression is evaluated: non-zero | <1 s |
| **Appendix B** (third proof, $\omega_F\ne4$, rows $R_0,R_1,R_2,R_3,R_6$) | | |
| `dir_de2.sing` | Prop. B1: factorisation of $\mathfrak m_5$; conditions for $64\kappa\ne1$ and $64\kappa=1$ (run after `dir_de.sing`) | <1 s |
| `dir_tan.sing` | Prop. B2: sanity checks (rows 3, 6 on $B$; $\Delta$ on $B$); tangency conditions for (E1), (E2), both directions: Gröbner basis `1` | <1 s |
| `dir_tan_gen.sing`, `dir_tan_deg.sing` | the Remark "a second route" in Appendix B: (B.1) for general $\kappa\notin\{0,\frac1{64}\}$ on $\{\Phi_i=0\}$: the conditions force $\kappa=\frac1{32}$, $\delta^2\omega_G=\delta^3\ell_{GG}=0$, i.e. (for $\delta\ne0$) $X\equiv0$; and that case ($B=\{Y=2\}$): Gröbner basis `1` | <1 s |
| `check_point.sing`, `check_point_dir2.sing` | cross-check of (E1) at one rational point by direct substitution (directions 1, 2): for random rational constants satisfying (E1) and a point of $\{\Phi_i=0\}$, the $a^{d_\ell}$-coefficients vanish; rows 0,1,2 at order $a^{d_\ell-1}$ determine $(u_0,v_0,e_1)$ and rows 3–7 then hold; $\xi_i\Phi_i=0$; $\zeta\Phi_i\neq0$ | <1 s |
| `check_point2.sing` | cross-check of the role of $\mathfrak m_5$ at two rational points with generic constants ($\kappa=\tfrac3{10}$): of the five $4\times4$ minors of rows 0,1,2,3,6 exactly one (rows 1,2,3,6) vanishes at a point of $\{\Phi_1=0\}$, none at a random point | <1 s |
| `check_point3.sing` | cross-check of (E2) at one rational point ($\kappa=\tfrac1{64}$, random constants): $v_0-\sigma\ne0$ | <1 s |
| **not relied on** | | |
| `dir_Y0b.sing` | for $\omega_F=4$, $\ell_{FG}=-2\omega_G$ the $a^1$-order invariance conditions for $s_0$, $n_0$ hold identically (order $a^1$ alone does not decide; the tangency (4.2) does). Prints one harmless Singular error message (an index out of range in a print statement) | <1 s |
| `explore_tinf.sing` | numerical exploration of $u_0,v_0,e_1$ along an orbit as $t\to\infty$ (led to Lemma A1.2) | <1 s |
| `dir_de3.sing` | abandoned: an earlier, heavier test (order-$a^1$ invariance on $B$ for (E1)); it was stopped at the time limit without output | — |
| `explore_typeb.sing` | exploration for §9, item 1: the field-only relation $G(a,v)=0$ on a threefold of type (b); prints its support and the coefficients of $a^3$, $a^2v$, $v^2$ (not in `run_all.sh`) | 1 s |
| `explore_typeb2.sing`, `explore_typeb3.sing` | exploration for §9, item 1: remainder $r_1v+r_0$ of $DG$ modulo $G$; the 30 coefficient conditions for $r_1=r_0=0$ generate $(2\lambda+1)$ — with random numerical constants (`2`) and with symbolic constants (`3`) (not in `run_all.sh`) | 1 s, 3 s |
| `explore_delta0.sing`, `explore_delta0b.sing` | exploration for §9, item 4 ($\delta=0$): the symmetric locus $\{c=d,u=v,\eta=0\}$ is $D$-invariant; the rational candidate $u=v=u_0(t,c)$ for $\omega_F=4$ is not invariant (not in `run_all.sh`) | 1 s |
| `initform.py` | exploration tool (initial forms for arbitrary weights) | — |

*Numbering inside the scripts.* Some header comments of the scripts still use the numbering of earlier drafts:
"Prop. 5" there is Prop. B1; "Prop. 6(i)" is Prop. A2(i) resp. Prop. B2; "Prop. 6(ii)" is Prop. A2(ii);
"Lemma 5.2" and "Lemma 7" are Lemma A1.2. The table above is authoritative.

Hand computations in the proofs: the first integrals in Prop. 1; Lemma 2; (3.1), (3.2), (3.4)–(3.7) and the Newton
polygon; Prop. 4; (4.1)–(4.3); Lemma 5 (given $A^{(1)}$, $E^{(3)}$ and the $t$-degree of $b_E$); Lemma 6; all of
Prop. 6. (For §5–§6 the scripts `check_lemma5.sing`, `check_s0.sing`, `check_ode.sing` only confirm the hand
computations; what is taken from the machine is $A^{(1)}$ and the $t$-degree of $b_E$.)

## 9. Ideas not pursued, and what I would try next

1. **Shorten the proof.** In all three regimes with $a=0$ the eight rows have, to leading order, a *single* common
   factor ($\Lambda$, $\Lambda'$, resp. the forms of `fam_a.sing`), and the next order gave a universal relation
   ($c+d=0$; $\Theta$). This suggests a statement of the type (K3) for a weighted blow-up of the three special points
   of the conics (a "second boundary"), from which Props. 2 and 3 would follow without Newton polygons and without
   the ODE (3.7).
   **A concrete start, found at the very end (exploration only; `explore_typeb.sing`, finished, output in
   `work/out/explore_typeb.out`; not used in the proof).** On a threefold of type (b), $u=\lambda\tau-\sigma$ (3.1) and
   $\eta=\rho-A$ (3.2) are known functions of $(a,v)$ from the field alone, so $D\eta=E$ becomes an explicit relation
   $G(a,v)=0$ over $K_B$ that holds on $S$. The script computes it from `rows/field.txt`: $G\neq0$, of degree 3 in $a$
   and 2 in $v$, with support $\{a^3,a^2v,v^2,a^2,av,a,v,1\}$ and
   $$G=-\tfrac14\,v\,\bigl(\Lambda_2a^2-8d(1+2\lambda)\,v\bigr)+g_{30}a^3+g_{11}av+\dots,$$
   i.e. the weight-2 part (3.4) of the same quadric $\Lambda$ as in (3.3), now from the field instead of the rows.
   So the fibre $\Gamma$ is a component of the explicit curve $\{G=0\}$: a double cover of the $a$-line if
   $\lambda\ne-\tfrac12$, a graph $v=v(a)$ if $\lambda=-\tfrac12$. A first experiment (`explore_typeb3.sing`, finished,
   exact, **symbolic constants**; `explore_typeb2.sing` is the same with random numerical constants): let
   $r_1(a)\,v+r_0(a)$ be the remainder of $DG$ modulo $G$ with respect to $v$ (it vanishes on $S$). The conditions
   "$r_1=r_0=0$ identically in $a$ and in the free coordinate $d$" (30 coefficients, polynomials in
   $\lambda,\vartheta\lambda,\vartheta^2\lambda,\vartheta^3\lambda,t^{\pm1},c^{\pm1}$ and the constants) generate the
   ideal $(2\lambda+1)$. So for $\lambda\neq-\tfrac12$ the curve $\{G=0\}$ is not $D$-invariant, for any value of the
   constants. I did not have time to turn this into a proof, but the consequence should be: $r_1\not\equiv0$ (else
   $a$ would be algebraic over $K_B$), so $v=-r_0/r_1$ is a rational function of $a$ on $S$; it cannot have a pole at
   a finite value of $a$ (Newton polygon: $v^2$ would be the only dominant term), so $v$ is a polynomial in $a$, of
   degree 2 at a place of type (b). That is a normal form "bundle of parabolas" $u=u_1a+u_c$,
   $v=\mu a^2+\mu_1a+\mu_0$ for the types (b), (c), analogous to the bundle of lines of Prop. 4. It is the case
   $\theta=2$ of Prop. 3; the cases $\theta=\tfrac32,\tfrac43$ would disappear, because $\theta$ is then an integer.
   What I would do next: write this down (also for type (c)), and then try to exclude the parabola bundle with the
   field alone, as in §5–§6, instead of by $\Theta$ from the rows; the final obstruction will probably still be the
   ODE (3.7), which is transcendental in nature. The same could be tried for type (a), starting from Lemma 2. None
   of this is used in the proof above.
2. **Use the position boundary $t=\infty$ earlier.** Prop. 6 treats $\{1/t=0\}$ as a second boundary: $\zeta/t$ has
   the limit $\delta\,(-t\partial_t+c\partial_c-d\partial_d)$ there, in the same way as $hD$ has the limit $D_v$ on the
   velocity boundary. I would try to run this argument *before* the normal form, for the types (a)–(c) as well
   (in all of them $B$ contains the direction $t\to\infty$ or is cut out by a first integral of a simple vector
   field), with the aim of replacing Props. 2 and 3. I would also check whether Lemma 6 (the exponents
   $\tfrac14,-\tfrac12,-\tfrac54$) has a meaning in the source problem.
3. **The coincidence $\ell_{FG}=-\tfrac12\omega_F\omega_G$** holds in both special cases met at second order
   ($\omega_F=4$: $\ell_{FG}=-2\omega_G$; $\omega_F=\tfrac{109}{22}$: $\ell_{FG}=-\tfrac{109}{44}\omega_G$). I do not
   know its meaning; it may reflect an identity in the source problem.
4. **$\delta=0$.** The uses of $\delta\ne0$ are listed in §7; for $\omega_F\neq4$ the last two can be avoided,
   because Appendix B proves Prop. 6 without $\delta\ne0$. So for $\delta=0$ the line-bundle case with
   $\omega_F\ne4$ is still impossible, and the first candidates for counterexamples are: $B=\{16\,tcd+1=Ct\}$
   (Lemma 2 fails), $B=\{tc^2=k_0\}$, $\{td^2=k_0\}$ with $a$ constant, and $\omega_F=4$ with
   $B=C\times\mathbb C^*_t$, $C\neq\{cd=k_1\}$ (Step A fails) — e.g. the symmetric surface $C=\{c=d\}$, for which the
   two conditions of Prop. A2(ii) become $m_0=0$, $n_0=0$ and are satisfied when $\delta=0$. A quick test of this
   last candidate (`explore_delta0.sing`, `explore_delta0b.sing`, finished; exploration only): for $\delta=0$ the
   symmetric locus $Z=\{c=d,\ u=v,\ \eta=0\}$ is $D$-invariant (dimension 4; $D(c-d)$, $D(u-v)$, $D\eta$ vanish on
   it), and its position image is the surface $\{c=d\}$. A threefold in $Z$ on which the rows vanish can have points
   at infinity only if $\omega_F=4$. For $\delta=0$, $\omega_F=4$ the simplest candidate $u=v=u_0(t,c)$ with $u_0$
   rational is forced by the first line of (5.1) to be $u_0=2c+\bigl(\tfrac{h_F\omega_G}{20c^2}+\tfrac3{20c}\bigr)\tfrac1t$
   (the script confirms that the $a^1$-coefficient of $D(u-u_0)$ then vanishes), but its $a^0$-coefficient does not
   vanish for any value of the remaining constants. So this candidate is not a counterexample; solutions with a
   $t^{1/4}$-term ($u_0\in L\setminus K_B$, allowed by Lemma 6 and not excluded when $\delta=0$) were not tested. I do
   not know whether the statement holds for $\delta=0$.
5. **An independent check** I would do next: a numerical experiment (integrate $D$ from a random point of the
   common zero set of the rows and look at the dimension of the orbit closure's position image) is not a proof but
   would test the Theorem independently of all the algebra above, e.g. at $\omega_F\in\{4,\tfrac{109}{22},\tfrac{67}{16}\}$,
   the values singled out by the second-order system of the rows (Appendix B).
6. The corner regime $d\to0$ with $dv$ finite is a Fuchsian point of $D$ (the pivots $8cd/t$, $32cd$ of (K1)
   vanish); the initial forms of the rows there are multiples of $d(A+\eta)$ (exploration with `initform.py`). Not
   used.


## Appendix A. A second proof of Prop. 6, with the rows $R_0,R_1,R_2$ (second-order system of the rows)

This was my main line before I found the field-only proof of §5–§6. It is independent of Lemmas 5, 6 and of Step B
of §6 (it uses the rows and exact computations instead), and is kept as a confirmation. It treats $\omega_F\ne4$ and
$\omega_F=4$ separately.

For each row, $R_\ell|_S\in L[a]$ vanishes. Write $R_\ell=T_\ell+N_\ell+\dots$ by velocity degree
($\deg T_\ell=d_\ell$, $\deg N_\ell=d_\ell-1$) and $p=(1,U,V,\tfrac{U-V}2)$. Since
$T_\ell(a,Ua+u_0,Va+v_0,\tfrac{U-V}2a^2+e_1a+e_0)=a^{d_\ell}T_\ell\bigl(1,U+\tfrac{u_0}a,V+\tfrac{v_0}a,\tfrac{U-V}2+\tfrac{e_1}a+\tfrac{e_0}{a^2}\bigr)$,
the coefficient of $a^{d_\ell}$ is $T_\ell(p)=0$ and the coefficient of $a^{d_\ell-1}$ is
$$dT_\ell(p)\cdot(u_0,v_0,e_1)+N_\ell(p)=0\qquad(\ell=0,\dots,7),\tag{A.1}$$
a linear system for $(u_0,v_0,e_1)\in L^3$. `dir_de.sing` computes it for both directions (row $\ell$ divided by
$t^{\nu_\ell}cd$; then the linear part is in $\mathbb Q[Y]$; row 5 is $0=0$ and the linear parts of rows 4, 7 are
proportional to those of rows 3, 6). In particular
$$\Delta:=\det\bigl(\text{linear part of rows }0,1,2\bigr)=\pm2016\,Y\,(127Y^3-186Y^2+170Y-45).\tag{A.2}$$

**Lemma A1 (rows $R_0,R_1,R_2$).** Let $\omega_F\neq4$.
1. $\Delta\ne0$ on $B$. Hence $(u_0,v_0,e_1)$ is the Cramer solution of rows 0,1,2 of (A.1):
   $u_0=\Delta_1/\Delta$, $v_0=\Delta_2/\Delta$, $e_1=\Delta_3/\Delta$ — the restrictions to $B$ of explicit rational
   functions $u_0^*,v_0^*,e_1^*$ of the positions.
2. *(Regularity at $t=\infty$; `check_tinf.sing`.)* Written with $Y=\kappa/(tcd)$, the determinants are Laurent
   polynomials in $t,c,d$; $\Delta_1,\Delta_2,\Delta_3$ contain only negative powers of $t$, and
   $\Delta=\mp90720\,\kappa/(tcd)+O(t^{-2})$. Hence $u_0^*,v_0^*,e_1^*$ are regular along $\{1/t=0\}$ for all
   $c,d\in\mathbb C^*$, with the values (quotients of the $1/t$-coefficients printed by the script)
   $$\begin{array}{llll}
   \text{direction 1:}& u_0^*\to\dfrac{\delta\omega_G}{2c}+2d,& v_0^*\to-\dfrac{\delta\omega_G}{2d}+2c,& e_1^*\to\dfrac{\kappa\delta}{2cd};\\[2mm]
   \text{direction 2:}& u_0^*\to\dfrac{\delta\omega_G}{2c}+2d,& v_0^*\to\dfrac{\kappa\delta}{cd}-\dfrac{\delta\omega_G}{2d}+2c,& e_1^*\to-\dfrac{\kappa\delta}{2cd}.
   \end{array}\tag{A.3}$$
   (Cross-checks: `check_point5.sing` confirms (A.3) by direct substitution at $t=10^3,10^6,10^9$; and the values of
   $e_1^*$ agree with the $a^1$-coefficient of $D(u-v)=2\eta-u^2+v^2$, which gives $2e_1\to\pm\kappa\delta/(cd)$ by
   hand.)

*Proof of 1.* If $Y$ is not constant on $B$ this is clear from (A.2). If $Y$ is constant on $B$, then $Y\in\{0,2\}$,
because $B$ is $\xi_i$-invariant and $\xi_iY=Y(2-Y)$; $Y=0$ is excluded by $\kappa\ne0$, and $\Delta(2)=\pm2286144\ne0$.
$\square$


**Proposition A2 (= Prop. 6 again; rows $R_0,R_1,R_2$; uses $\delta\ne0$).** The normal form of Prop. 4 is impossible:
(i) for $\omega_F\neq4$; (ii) for $\omega_F=4$.

*Proof of (i).* We treat direction 1; direction 2 is the mirror image ($c\leftrightarrow d$, $u_0\leftrightarrow v_0$,
$\sigma\to-\sigma$ in the formulas below; the scripts treat both). By Prop. 1, $B=\{F(d,x)=0\}$ with
$x=c-\tfrac{\kappa}{2td}$: $B$ is the product of the curve $C_F=\{F=0\}$ in the $(d,x)$-plane with the $t$-line, a point
being $(t,\ c=x+\tfrac{\kappa}{2td},\ d)$.

*Step A: the tangency at $t=\infty$ (by hand; uses $\delta\ne0$). Claim: $dx$ is a constant $k_1$ on $B$, i.e.*
$$B=B_{k_1}:=\Bigl\{cd-\frac{\kappa}{2t}=k_1\Bigr\}.$$
If $x\equiv0$ on $C_F$ this holds with $k_1=0$. Otherwise fix a general point $(d,x)$ of $C_F$, $x\neq0$. By (4.2) with
$g=F(d,x)$, using $\zeta d=d(v_0-\sigma)$ and $\zeta x=c(u_0+\sigma)+\tfrac{\kappa}{2td}(\tau_0+v_0-\sigma)$,
$$F_d\cdot d\,(v_0-\sigma)+F_x\cdot\Bigl[c\,(u_0+\sigma)+\frac{\kappa}{2td}(\tau_0+v_0-\sigma)\Bigr]=0\tag{A.4}$$
for all $t$. Divide by $t$ and let $t\to\infty$: then $c\to x$, $\sigma/t\to\delta$, $\tau_0/t\to-\delta$, and
$u_0/t,v_0/t\to0$ by Lemma A1.2. The limit is $\delta\,(xF_x-dF_d)=0$. As $\delta\neq0$, the curve $C_F$ is invariant
under $x\partial_x-d\partial_d$, so $dx$ is constant on it. (In words: $\zeta=\delta t\,(-t\partial_t+c\partial_c-d\partial_d)+O(1)$,
and the leading part must be tangent to $B$ at $t=\infty$.)

*Step B: $\zeta$ is not tangent to $B_{k_1}$.* The same argument works in both directions, because Step A gives
the same family of surfaces (in direction 2: $c\,(d-\tfrac{\kappa}{2tc})=k_1$). Apply (4.2) to
$g=cd-\tfrac{\kappa}{2t}-k_1$: $\zeta(cd)=cd\,(u_0+v_0)$ and $\zeta(-\tfrac{\kappa}{2t})=\tfrac{\kappa}{2t}\tau_0$, so
$$cd\,(u_0+v_0)+\frac{\kappa}{2t}\,\tau_0=0\quad\text{on }B_{k_1}.\tag{A.5}$$
- *$k_1\neq0$ (by hand, from (A.3)).* Fix $d\in\mathbb C^*$ and let $t\to\infty$ along $B_{k_1}$:
  $c=(k_1+\tfrac{\kappa}{2t})/d\to k_1/d\in\mathbb C^*$, $\tau_0/t\to-\delta$, and $u_0,v_0$ tend to the values (A.3) at
  $(c,d)=(k_1/d,d)$ (Lemma A1.2). The limit of (A.5) is, in direction 1,
  $$k_1\Bigl(\frac{\delta\omega_G}{2c}-\frac{\delta\omega_G}{2d}+2(c+d)\Bigr)-\frac{\kappa\delta}2
  =\Bigl(\frac{\delta\omega_G}2+2k_1\Bigr)d+k_1\Bigl(2k_1-\frac{\delta\omega_G}2\Bigr)\frac1d-\frac{\kappa\delta}2=0
  \qquad\text{for all }d .$$
  The constant term gives $\kappa\delta=0$: contradiction, since $\kappa\ne0$ and $\delta\ne0$. In direction 2 the
  additional term $\kappa\delta/(cd)=\kappa\delta/k_1$ of (A.3) changes the constant term to $+\tfrac{\kappa\delta}2$:
  the same contradiction. (Without $\delta\ne0$ the other two coefficients give $\delta\omega_G=-4k_1$ and
  $\delta\omega_G=4k_1$, so $k_1=0$ as well.)
  *Cross-check by an exact computation:* on $B_{k_1}$, $(Y,d)$ are coordinates
  ($t=\tfrac{\kappa(2-Y)}{2k_1Y}$, $c=\tfrac{2k_1}{d(2-Y)}$); `dir_tan_Bk.sing` substitutes this into (A.5) (in the
  equivalent form $\zeta(x-\tfrac{k_1}d)=0$, multiplied by $\Delta$:
  $c(\Delta_1+\sigma\Delta)+\tfrac{\kappa}{2td}((\tau_0-\sigma)\Delta+\Delta_2)+\tfrac{k_1}{d}(\Delta_2-\sigma\Delta)=0$),
  clears denominators and collects the 29 coefficients in $(Y,d)$: they generate the ideal
  $(k_1\delta,\ k_1^2)=k_1\cdot(\delta,k_1)$ (the factor $k_1$ comes from clearing denominators), in agreement with
  the hand computation.
- *$k_1=0$ (exact computation):* $B_0=\{tcd=\tfrac\kappa2\}=\{Y=2\}$, with free coordinates $(t,d)$,
  $c=\kappa/(2td)$, and (A.5) reads $\tau_0+u_0+v_0=0$. On $B_0$, $\Delta=\Delta(2)=\pm2286144$ is a constant, so
  $\Delta\cdot(\tau_0+u_0+v_0)=\Delta_1+\Delta_2+\tau_0\Delta$ is a Laurent polynomial in $(t,d)$; `dir_tan_B0.sing`
  prints its 7 coefficients. The coefficient of $t^1d^0$ is $-2286144\,\delta\ne0$ (in both directions).
  Contradiction. (Without $\delta\neq0$: the coefficients of $t^0d^1$ and $t^{-1}d^{-1}$ are
  $\tfrac{719712}{\kappa}+4402944$ and $-653184\kappa+571536$ in direction 1, $-\tfrac{1143072}\kappa+1306368$ and
  $-2201472\kappa-359856$ in direction 2; they have no common zero. The script confirms: the 7 coefficients generate
  the unit ideal.) $\square$

*Proof of (ii).* Let $\omega_F=4$: $Y=0$, $u=u_0$, $v=v_0\in L$, $\eta=e_1a+e_0$, $\xi=-2t\partial_t$, and $B$ is
$\xi$-invariant: $B=C\times\mathbb C^*_t$ for a curve $C$ in the $(c,d)$-plane, $K_B=\mathbb C(C)(t)$, $\alpha=0$,
$(\beta,\gamma)\in\mathbb C(C)^2\setminus\{0\}$. By `dir_Y0.sing`, rows 0, 1, 2 of (A.1) are
$45(u_0+v_0)+K_0=0$, $-396u_0-414v_0-18e_1+K_1=0$, $414u_0+396v_0-18e_1+K_2=0$ with explicit $K_i$; hence
$$s_0=u_0+v_0=-\frac{K_0}{45}=\frac{s_{-2}}{t^2}+\frac{s_{-1}}t+s_{00},\qquad
n_0:=2e_1-m_0=\frac{K_1+K_2}{18}=\frac{n_{-1}}t+n_{00},$$
with $s_j,n_j\in\mathbb C[c^{\pm},d^{\pm}]$, in particular
$s_{-1}=\dfrac{h_F\omega_G}{10\,cd}+\dfrac{3(c+d)}{20\,cd}$. (Explicitly $s_{-2}=\tfrac{2(2\omega_G+\ell_{FG})}{45cd}$,
$s_{00}=\tfrac{\delta\omega_G}2(\tfrac1c-\tfrac1d)+2(c+d)$, $n_{-1}=-\tfrac{\delta(\omega_G^2+\ell_{GG})}{4cd}$,
$n_{00}=-\tfrac{\delta\omega_G}2(\tfrac1c+\tfrac1d)+2(c-d)$.) By (4.3), $\xi m_0=2e_1=m_0+n_0$. By (4.2),
$$\beta(u_0+\sigma)+\gamma(v_0-\sigma)=0,\quad\text{i.e.}\quad(\beta-\gamma)(m_0+2\sigma)+(\beta+\gamma)s_0=0 .$$
*If $\beta\ne\gamma$:* $m_0=-2\sigma-r\,s_0$ with $r=\tfrac{\beta+\gamma}{\beta-\gamma}\in\mathbb C(C)$; so
$m_0\in\mathbb C(C)[t,t^{-1}]$ and its $t^1$-coefficient is $-2\delta$. Compare the $t^1$-coefficients in
$\xi m_0=m_0+n_0$ ($\xi t^j=-2jt^j$, and $n_0$ has no $t^1$-term): $4\delta=-2\delta$. Contradiction with
$\delta\ne0$.
*If $\beta=\gamma$:* then $s_0=0$, so $s_{-1}=0$ on $C$: $c+d$ is constant on $C$. And $\beta=\gamma$ means that $C$
is invariant under $c\partial_c-d\partial_d$, so $cd$ is constant on $C$. Then $C$ is finite. Contradiction. $\square$

## Appendix B. A third proof of Prop. 6 for $\omega_F\ne4$, through the compatibility of the second-order system of the rows

This was my first proof of Prop. 6 for $\omega_F\neq4$. It uses the system (A.1) and Lemma A1.1 of Appendix A, but
not Step A (and not $\delta\ne0$); it uses the rows $R_3,R_6$ in addition. I keep it because it confirms the result
by a different computation.

Since (A.1) is solvable, **every $4\times4$ minor of the $8\times4$ augmented matrix vanishes on $B$**; up to scalars
there are five non-zero ones, $\mathfrak m_1,\dots,\mathfrak m_5$ (written with $Y=\kappa/(tcd)$ and cleared of
denominators in `minors_dir1.txt`, `minors_dir2.txt`).

**Proposition B1 (rows $R_0,R_1,R_2,R_3,R_6$).** Let $\omega_F\ne4$. Put
$C_0^\pm=45\delta\omega_G^2\pm18h_F\omega_G+45\delta\ell_{GG}$ and
$$\begin{aligned}
\Phi_1&=2(1-64\kappa)\Bigl(c-\frac{\kappa}{2td}\Bigr)+27(1-32\kappa)\,d+C_0^++\frac{36\,\kappa\delta\omega_G}{d},\\
\Phi_2&=-2(1-64\kappa)\Bigl(d-\frac{\kappa}{2tc}\Bigr)-27(1-32\kappa)\,c+C_0^-+\frac{36\,\kappa\delta\omega_G}{c}.
\end{aligned}$$
In direction $i\in\{1,2\}$: $\Phi_i=0$ on $B$, and one of the following holds:
- **(E1)** $\kappa=\tfrac7{88}$ (i.e. $\omega_F=\tfrac{109}{22}$), $109\,\omega_G+44\,\ell_{FG}=0$, and $B=\{\Phi_i=0\}$,
  i.e. $B=\{x=X(y)\}$ with $(x,y)=(c-\tfrac{\kappa}{2td},d)$ for $i=1$, $(d-\tfrac{\kappa}{2tc},c)$ for $i=2$, where $X$
  is a Laurent polynomial in $y$ (with exponents $1,0,-1$) whose $y$-coefficient is
  $-\tfrac{27(1-32\kappa)}{2(1-64\kappa)}=-\tfrac{51}{10}$;
- **(E2)** $\kappa=\tfrac1{64}$ (i.e. $\omega_F=\tfrac{67}{16}$) and $B=\{d=d_0\}$ ($i=1$), resp. $B=\{c=c_0\}$ ($i=2$),
  for a constant $d_0$ resp. $c_0$.

*Proof* (direction 1; direction 2 is the same with the second half of the script outputs).
`dir_de2.sing` checks $\mathfrak m_5=\tfrac{441}{4}\kappa^3tc^2d\cdot\Psi\cdot(td\,\Phi_1)$ with
$\Psi=15(tcd)^2-170\kappa\,tcd+34\kappa^2$ (the script's `Phi` is $td\,\Phi_1$, resp. $tc\,\Phi_2$). $B$ is
irreducible, so $\Psi=0$ or $\Phi_1=0$ on $B$. If $\Psi=0$ on $B$, then $Y$ is a constant $Y_0$ on $B$ with
$34Y_0^2-170Y_0+15=0$; but $B$ is $\xi_1$-invariant and $\xi_1(tcd)=tcd\,(Y-2)$, so $Y_0=2$, which is not a root. So
$\Phi_1=0$ on $B$. If $64\kappa\ne1$, $\Phi_1$ is linear in $c$ with non-zero constant leading coefficient, so
$\{\Phi_1=0\}$ is an irreducible surface (a graph over the $(t,d)$-plane) and equals $B$. Substituting $c$ from
$\Phi_1=0$ into $\mathfrak m_1,\dots,\mathfrak m_4$ gives Laurent polynomials in $(t,d)$ that must vanish
identically; the ideal of their coefficients, saturated by $\kappa(64\kappa-1)$, is
$(109\,\omega_G+44\,\ell_{FG},\ 88\kappa-7)$ (`dir_de2.sing`). This is (E1). If $64\kappa=1$, then
$\Phi_1=\tfrac{27}2d+C_0^++\tfrac9{16}\delta\omega_G/d$ depends on $d$ only, so $d$ is a constant $d_0$ on $B$: (E2).
$\square$

*Remarks.* (1) `dir_de2.sing` also prints further conditions on $(d_0,\text{constants})$ in case (E2); they are not
needed. (2) *Sanity check of (E1):* `dir_tan.sing` verifies that for the constants (E1), on $B=\{x=X(y)\}$, the
solution of rows 0,1,2 also solves rows 3 and 6. (3) For $\omega_F=4$ the system (A.1) has rank 2 and its
compatibility is $\ell_{FG}=-2\omega_G$ (`dir_Y0.sing`); this is not needed either.


**Proposition B2.** The cases (E1) and (E2) of Prop. B1 are impossible.

*Proof.* By Lemma A1.1, $(u_0,v_0)$ is the Cramer solution. Apply (4.2).

*(E2), direction 1:* $g=d-d_0$: $\zeta g=d(v_0-\sigma)=0$, i.e. $\Delta_2-\sigma\Delta=0$ on $\{d=d_0\}$. With
$Y=\kappa/(tcd_0)$, $\kappa=\frac1{64}$, this is a Laurent polynomial in the free coordinates $(t,c)$; all its
coefficients must vanish. `dir_tan.sing` computes the 12 coefficients (polynomials in $d_0^{\pm1}$ and the
constants): they generate the unit ideal. (Two of them are $\tfrac{2835}2\delta/d_0$ and
$\tfrac{2835}4\delta\omega_G/d_0^2-2835$.) *Direction 2:* $g=c-c_0$, $\zeta g=c(u_0+\sigma)$, $\Delta_1+\sigma\Delta=0$ on
$\{c=c_0\}$; again the unit ideal.

*(E1), direction 1:* $g=x-X(d)$ with $x=c-\tfrac{\kappa}{2td}$:
$\zeta x=c(u_0+\sigma)+\tfrac{\kappa}{2td}(\tau_0+v_0-\sigma)$ and $\zeta X(d)=dX'(d)\,(v_0-\sigma)$, so (4.2) reads
$$c\,(\Delta_1+\sigma\Delta)+\frac{\kappa}{2td}\bigl((\tau_0-\sigma)\Delta+\Delta_2\bigr)-dX'(d)\,(\Delta_2-\sigma\Delta)=0\quad\text{on }B.\tag{B.1}$$
On $B$, $(Y,d)$ are coordinates: from $Y=\kappa/(tcd)$ and $c=X+\kappa/(2td)$,
$$t=\frac{\kappa(2-Y)}{2\,d\,X(d)\,Y},\qquad c=\frac{2X(d)}{2-Y}$$
($X\not\equiv0$ by Prop. B1). Substituting this and $\kappa=\tfrac7{88}$, $\ell_{FG}=-\tfrac{109}{44}\omega_G$, the left
side of (B.1) becomes a Laurent polynomial in $(Y,2-Y,X,d)$, hence, after clearing denominators and inserting
$X=X(d)$, a polynomial in $(Y,d)$ whose coefficients must all vanish. `dir_tan.sing` computes the 43 coefficients:
they generate the unit ideal (one of them is the non-zero number $-\tfrac{18931701024}{125}$). *Direction 2:* the
mirror formula
$d(\Delta_2-\sigma\Delta)+\tfrac{\kappa}{2tc}((\tau_0+\sigma)\Delta+\Delta_1)-cX'(c)(\Delta_1+\sigma\Delta)=0$ with
$t=\kappa(2-Y)/(2cXY)$, $d=2X/(2-Y)$; again the unit ideal. $\square$

*Remark (a second route for $64\kappa\ne1$, which does not use the constants in (E1)).* From Prop. B1 use only
$B=\{\Phi_i=0\}=\{x=X(y)\}$ (the factorisation of $\mathfrak m_5$ and the exclusion of $\Psi$). `dir_tan_gen.sing`
evaluates (B.1) for general $\kappa\ne0,\tfrac1{64}$ and general constants in the same way; for $\delta\ne0$ the ideal
of the coefficient conditions has only the solutions $\kappa=\tfrac1{32}$, $\omega_G=\ell_{GG}=0$ — exactly the
constants with $X\equiv0$, for which the coordinates $(Y,y)$ on $B$ do not exist and the computation says nothing.
In that case $B=\{tcd=\kappa/2\}=\{Y=2\}$, and (4.2) for $g=tcd-\kappa/2$ reads $\tau_0+u_0+v_0=0$, i.e.
$\Delta_1+\Delta_2+\tau_0\Delta=0$ on $B$; `dir_tan_deg.sing` shows that its coefficients (among them the non-zero
number $27433728$, resp. $-35271936$) generate the unit ideal. So the tangency (4.2) fails on $\{\Phi_i=0\}$ for
every $\kappa\ne0,\tfrac1{64}$ and all constants with $\delta\ne0$; this agrees with the route through (E1).


*Remark (consistency with Step A).* By Step A of Prop. 6, $B=\{dx=k_1\}$, on which $t,d$ are free
coordinates; then $0=\Phi_1|_B=27(1-32\kappa)\,d+C_0^++\bigl(2(1-64\kappa)k_1+36\kappa\delta\omega_G\bigr)/d$ identically
in $d$ gives $\kappa=\tfrac1{32}$, whereas Prop. B1 gives $\kappa\in\{\tfrac7{88},\tfrac1{64}\}$: one more way to the
contradiction (the second order at $a=\infty$ needs $\omega_F\in\{\tfrac{109}{22},\tfrac{67}{16}\}$, the tangency at
$t=\infty$ needs $\omega_F=\tfrac{35}8$).
