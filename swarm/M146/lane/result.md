# M146 — result

**Status in one paragraph.** The statement is **not** fully proved here. Proved, with complete arguments:
(1) *no surface over a position curve*: there is no $S$ of the statement with $\dim S=2$ whose image in the positions
is a curve — for **all** values of the constants (neither $\delta\neq0$ nor $h_F\neq0$ is used);
(2) *finite positions*: at a place of a curve $S$ (more generally at any valuation transversal to $D$) where $t,c,d$
are units, the velocities $a,u,v,\eta$ are regular — again for all constants; so a curve $S$ is finite over its
position curve and all its points at infinity lie over the boundary of the position torus;
(3) *a second parameter-free boundary* (uses $\delta\neq0$ only): in the grading where $t,c,d,a,u,v$ have degree 1 and
$\eta$ degree 2 the leading forms of the field and of all eight rows contain no constant except $\delta$, and only
through $T=\delta t$; no place of a curve $S$ has $t,c,d$ with poles of the same order $n$ and $a,u,v$ ($\eta$) with
poles of order $\le n$ ($\le 2n$) (Proposition C; the version for all valuations, hence for surfaces, is Proposition D,
whose computation is certified modulo a prime only — see §4.4).
**Open:** every $S$ that is generically finite over its position image ($\dim S=\dim B\in\{1,2\}$). The first case I
could not close is a pole of $t$ of "inflection" type (a simple zero of $\bar K$). Exact, for all constants (with $\delta\neq0$): along every formal
solution crossing this stratum the eight rows vanish identically through order 2 (their leading forms are multiples of
the one leading constraint $\Lambda$ coming from (1)); the third order is a single condition $\Theta_3=0$, an explicit
irreducible polynomial which is linear in the constant $\ell_{FF}$, with coefficient a number times
$\delta(20y_0+\delta)x_0^3y_0^2\phi^2$, so that (off $20y_0+\delta=0$) it only fixes $\ell_{FF}$. Orders 4 and 5 give only two and three further conditions (on a numeric slice; order 4 exact, order 5 modulo
32003), so that for generic constants a two-parameter family of leading data survives order 4. On two numeric slices
(the eight constants $\delta,h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}$ and the leading values
$(x_0,y_0)$ of $(tc,d/t)$ numeric, all other constants arbitrary) **nothing survives order 6 — proved over $\mathbb Q$** (Proposition F, §6.2a). By a count an exclusion for
all constants needs the orders up to 7 at least, with thirteen constants symbolic: the stratum behaves like a regular
point, and I found no low-order local obstruction (§6, exact data). $h_F\neq0$ is used nowhere in what is proved.

Everything below is over $\mathbb C$; notation as in `BRIEF.md`. Scripts are in `proof/`; §9 lists the commands.

---

## 1. Notation and two elementary tools

**1.1 Standing notation.** $S\subset U$ is irreducible, closed, $D$-invariant, with $R_0,\dots,R_7\in I(S)$;
$F=\mathbb C(S)$ with its induced derivation $D$. Since $D(I(S))\subseteq I(S)$, all $D^jR_\ell$ lie in $I(S)$, so the
24 generators of (K2) vanish on $S$. $B$ is the closure of the image of $S$ in the positions $(t,c,d)$,
$K_B=\mathbb C(B)\subseteq F$. Put $\sigma=\delta t+2(c-d)$ and $b=a+\delta t$. On $S$, by (1):

- (E1) $Dt/t=2(c+d-a)-\delta t$, (E2) $Dc/c=u+\sigma$, (E3) $Dd/d=v-\sigma$,
- (E4) $Da=h_F-a^2-2\delta tc$, (E5) $Du=A+\eta-u^2$, (E6) $Dv=A-\eta-v^2$, (E7) $D\eta=E$.

Two facts read off the files (checked by `proof/structure_check.py`):

- (F1) $A$ is free of $\eta$ and is a polynomial of degree $\le2$ in $(a,u,v)$ with coefficients in
  $\mathbb C[t^{\pm1},c^{\pm1},d^{\pm1}]$.
- (F2) $R_0=-16\,cdt^2\,\eta^2+\beta_1\eta+\beta_0$ with $\beta_1,\beta_0$ polynomials in $(a,u,v)$ of degree $\le2$ and
  $\le4$, coefficients in $\mathbb C[t^{\pm1},c^{\pm1},d^{\pm1}]$ (this is (K1) with the degree bound $d_0=4$ of (K2)).

**1.2 Valuations.** A *valuation* means a discrete valuation $\nu$ of $F$ (or of a finite extension of $F$), trivial on
$\mathbb C$, with valuation ring $O$, uniformizer $z$, residue field $\kappa$. For $f$ with $\nu(f)\ge -m$ the
*coefficient of $f$ at order $-m$* is the residue of $z^mf$ in $\kappa$.

*Definition.* $\nu$ is **transversal of order $k\in\mathbb Z$** (for $D$) if for all $f\in F^\times$
$$\nu(Df)=\nu(f)+k-1\ \text{ if }\nu(f)\neq0,\qquad \nu(Df)\ge k\ \text{ if }\nu(f)=0.\tag{T}$$

**Fact 1 (curves).** If $\dim S=1$ and $D\neq0$ on $F$, every place $p$ of $F$ is transversal, of order $k=\nu_p(Dz)$.

*Proof.* $F$ is finite separable over $\mathbb C(z)$, so a derivation of $F$ is determined by its value on $z$:
$Df=\frac{df}{dz}\,Dz$, and $Dz\ne0$ because $D\neq0$. In the completion $\mathbb C((z))$,
$\nu(df/dz)=\nu(f)-1$ if $\nu(f)\ne0$ and $\ge0$ if $\nu(f)=0$. $\square$

(The same holds for a curve over any algebraically closed field of constants of $D$, e.g. for a surface $S$ with a
rational first integral, viewed as a curve over the algebraic closure of the field of first integrals. On a surface
without first integral a divisorial valuation is transversal exactly when the reduced field $D'=z^{-k}D$ is not tangent
to the divisor; see §2.3 for the other divisors.)

**Fact 2 (leading coefficients over finite positions).** Let $\nu$ be a valuation with
$\nu(t)=\nu(c)=\nu(d)=0$ and suppose some velocity has a pole at $\nu$. Extend $\nu$ to $F(w)$, $2w^2=\eta$
(same letters for the extension, uniformizer $z$), put $n=-\min(\nu(a),\nu(u),\nu(v),\nu(w))>0$ and let
$V_0=(a_0,u_0,v_0,w_0)\in\kappa^4\setminus\{0\}$ be the coefficients at order $-n$, $P_0\in(\kappa^\times)^3$ the residue
of $(t,c,d)$. Then $(V_0:0)\in X_{P_0}\cap\{h=0\}$.

*Proof.* For a generator $\mathcal F$ of nominal degree $e$, $\tilde{\mathcal F}(P,V,h)$ is homogeneous of degree $e$ in
$(V,h)$ with coefficients in $\mathbb Q[\text{constants}][t^{\pm1},c^{\pm1},d^{\pm1}]$, and
$\tilde{\mathcal F}(P,V,1)=0$ on $S$. Hence $\tilde{\mathcal F}(P,z^nV,z^n)=0$ in $O$; reduce modulo $z$. $\square$

By (K3), $(V_0:0)$ lies on one of the two conics (and then $a_0=0$) or $a_0\neq0$ and
$(u_0/a_0,v_0/a_0)\in\{(Y_0,0),(0,Y_0)\}$, $Y_0=(\omega_F-4)/(12\,t_0c_0d_0)$. In both cases $(a_0,u_0,v_0)\ne0$.

---

## 2. Finite positions: the velocities do not blow up along the flow

**Lemma A.** Let $\nu$ be a valuation of $F$, transversal of order $k$, with $\nu(t)=\nu(c)=\nu(d)=0$.
Then $a,u,v,\eta\in O$. (All constants; of the rows only $R_0$ is used.)

*Proof.* (a) *$a$ is regular.* Suppose $\nu(a)=-n<0$. In (E1) the left side has $\nu\ge k$ by (T) ($t$ is a unit) and the
right side has $\nu=-n$ ($t,c,d$ regular); so $k\le-n$. In (E4) the left side has $\nu(Da)=-n+k-1\le-2n-1$ by (T), the
right side has $\nu\ge-2n$. Contradiction.

(b) *$\eta$ is controlled by $a,u,v$.* Let $m=\max(0,-\nu(a),-\nu(u),-\nu(v))$. Then $\nu(\eta)\ge-2m$: otherwise, with
$\nu(\eta)=-q<-2m$, in (F2) $\nu(cdt^2\eta^2)=-2q$ while $\nu(\beta_1\eta)\ge-2m-q>-2q$ and $\nu(\beta_0)\ge-4m>-2q$,
which contradicts $R_0=0$ on $S$.

(c) *$u,v$ are regular.* Let $m=\max(-\nu(u),-\nu(v))$ and suppose $m>0$; by (a), $a\in O$. Suppose first
$-\nu(u)=m$. In (E2) the left side has $\nu\ge k$ and the right side has $\nu=-m$ ($\sigma$ is regular), so $k\le-m$.
In (E5), $\nu(Du)=-m+k-1\le-2m-1$, whereas $\nu(A)\ge-2m$ by (F1), $\nu(\eta)\ge-2m$ by (b), $\nu(u^2)=-2m$.
Contradiction. If $-\nu(v)=m>-\nu(u)$, use (E3) and (E6) in the same way.

(d) Now $a,u,v\in O$, hence $\eta\in O$ by (b). $\square$

**Corollary A1 (curves).** Let $\dim S=1$, $D\ne0$ on $F$. A place of $F$ at which one of the coordinate functions
$t^{\pm1},c^{\pm1},d^{\pm1},a,u,v,\eta$ has a pole satisfies $(\nu(t),\nu(c),\nu(d))\neq(0,0,0)$. Equivalently: the image
of $S$ in the positions is a closed curve $B\subset(\mathbb C^\times)^3$, $S\to B$ is finite, and every point at infinity
of $S$ lies over the boundary of the position torus. In particular the velocity boundary of (K3) is never reached by a
curve $S$.

*Proof.* Fact 1 and Lemma A. $\square$

**2.3 Remark (surfaces, the divisors tangent to the flow).** Let $\dim S=2$ and $\nu$ be divisorial. Then $O$ is a
regular local ring essentially of finite type over $\mathbb C$, $\operatorname{Der}_{\mathbb C}(O)$ is free of rank 2 and
spans $\operatorname{Der}_{\mathbb C}(F)$; so $D=z^kD'$ with $D'(O)\subseteq O$, $D'(O)\not\subseteq zO$. Either $D'z$ is a
unit — then $\nu$ is transversal of order $k$ and Lemma A applies — or $D'(zO)\subseteq zO$ and $D'$ induces a nonzero
derivation $\bar D$ of $\kappa$; then $\nu(Df)\ge\nu(f)+k$ and, for a unit $f$, the coefficient of $Df$ at order $k$ is
$\bar D\bar f$. In the second case let $t,c,d$ be units with residues $t_0,c_0,d_0\in\kappa^\times$. By (E1)–(E3),
$\nu(a),\nu(u),\nu(v)\ge\min(k,0)$, and the coefficients of $(-2a,u,v)$ at order $k$ are
$(\bar Dt_0/t_0,\bar Dc_0/c_0,\bar Dd_0/d_0)$ if $k<0$. Hence:

- if $k\ge0$, then $a,u,v\in O$ and (by (b) above) $\eta\in O$;
- if $k<0$ and some velocity has a pole, let $n$ be as in Fact 2. If $n<-k$, then $\bar D$ kills $t_0,c_0,d_0$, so they
  are constants ($\kappa$ has transcendence degree 1 and $\bar D\ne0$): the divisor lies over one position. If $n=-k$,
  Fact 2 and (K3) give: either $a_0=0$, i.e. $t_0\in\mathbb C$; or $(u_0/a_0,v_0/a_0)=(Y_0,0)$, i.e. $d_0\in\mathbb C$ and
  $\bar D\bigl(c_0-\tfrac{\omega_F-4}{24d_0t_0}\bigr)=0$, so that the divisor lies over the curve
  $d=d_0,\ c=\gamma+\frac{\omega_F-4}{24d_0t}$; or the mirror case $c_0\in\mathbb C$, $d=\gamma+\frac{\omega_F-4}{24c_0t}$.

So on a surface $S$ the velocities can have poles over finite positions only along divisors tangent to the flow, and
these lie over a point, over a curve $t=\text{const}$, or over one of the explicit curves just described. §3 treats
the case in which such a divisor dominates $B$. This remark is not used in §3–§4.

---

## 3. Theorem 1: no surface over a position curve

**Theorem 1.** For every value of the fourteen constants there is no irreducible $D$-invariant surface $S\subset U$
with $R_0,\dots,R_7\in I(S)$, $t$ not constant on $S$, and $\dim B=1$.

(Hypothesis 2 of the statement and $\delta h_F\ne0$ are not used. Together with the bound $\dim S\le2\dim B$ of (K4)
this leaves exactly the $S$ with $\dim S=\dim B$.)

*Proof.* **Step 1 (the velocity curve is a line).** $t$ is not constant on $B$, so $K_B$ is a finite extension of
$\mathbb C(t)$; write $f'=df/dt$ for $f\in K_B$. The restriction of $D$ to $K_B$ is a derivation $K_B\to F$ which
agrees with $Dt\cdot\frac{d}{dt}$ on $\mathbb C(t)$, hence on $K_B$: $Dc=c'\,Dt$, $Dd=d'\,Dt$. With (E1)–(E3),
$$u=-\sigma+\frac{tc'}{c}\bigl(2(c+d)-\delta t\bigr)-\frac{2tc'}{c}\,a,\qquad
  v=\sigma+\frac{td'}{d}\bigl(2(c+d)-\delta t\bigr)-\frac{2td'}{d}\,a.\tag{3.1}$$
So $u,v\in K_B(a)$, and $\eta$ is algebraic over $K_B(a)$ by (F2). As $\operatorname{trdeg}_{K_B}F=1$, $a$ is
transcendental over $K_B$.

**Step 2 (the point at infinity, as in (K4)).** Let $P=(t,c,d)$ be the generic point of $B$ and $\Omega$ an algebraic
closure of $K_B$. Let $\Gamma$ be an irreducible component, over $\Omega$, of the generic fibre of $S\to B$ pulled back
to the cover $\eta=2w^2$; it is an affine curve in $\mathbb A^4_{(a,u,v,w)}$ contained in the chart $h=1$ of $X_P$, and
its projective closure $\bar\Gamma$ lies in $X_P$ (K2). The function $a$ is not constant on $\Gamma$ (it is
transcendental over $K_B$ and the components are conjugate), so it has a pole at some point $q$ of the normalization of
$\bar\Gamma$; the image of $q$ lies in $\{h=0\}$. Let $\nu_q$ be the valuation at $q$ (trivial on $\Omega$),
$n=-\min\nu_q(a,u,v,w)>0$, and $(a_0:u_0:v_0:w_0:0)$ the image of $q$, i.e. the coefficients at order $-n$. By (3.1),
$u_0=-\frac{2tc'}{c}a_0$ and $v_0=-\frac{2td'}{d}a_0$. If $a_0=0$ the point is $(0:0:0:1:0)$, which lies on neither
conic $2w^2=u(u+v)$, $2w^2=-v(u+v)$ — impossible by (K3). So $a_0\neq0$, and (K3),(3) gives
$$\Bigl(-\frac{2tc'}{c},-\frac{2td'}{d}\Bigr)\in\{(Y,0),(0,Y)\},\qquad Y=\frac{\omega_F-4}{12\,tcd}.$$
*Case I:* $d'=0$ and $c'=-\frac{\omega_F-4}{24\,d\,t^2}$. Then $d=d_0\in\mathbb C^\times$ on $B$ and
$\bigl(c-\frac{\omega_F-4}{24d_0t}\bigr)'=0$, i.e.
$$B=\Bigl\{d=d_0,\ c=c_0+\frac{\kappa}{t}\Bigr\},\qquad \kappa=\frac{\omega_F-4}{24d_0},\quad c_0\in\mathbb C .$$
*Case II:* the same with $c$ and $d$ exchanged: $c=c_0\in\mathbb C^\times$, $d=d_0+\kappa/t$, $\kappa=\frac{\omega_F-4}{24c_0}$.

**Step 3 (the explicit surface is not invariant).** Case I. On $S$: $d=d_0$, hence $0=Dd=d_0(v-\sigma)$ and $v=\sigma$;
$u=\frac{Dc}{c}-\sigma$ with $Dc=-\kappa t^{-2}Dt$; and $D(v-\sigma)=0$ gives with (E6)
$\eta=A-\sigma^2-\delta\,Dt-2\,Dc$. Thus $c,d,u,v,\eta$ are explicit elements $c_S,d_S,u_S,v_S,\eta_S$ of
$\mathbb Q(\text{constants},c_0,d_0,\kappa)(t,a)$ with denominators products of $t$, $d_0$ and $c_0t+\kappa=tc$, and
$\omega_F=4+24d_0\kappa$. Since $t,a$ are algebraically independent on $S$ (Step 1), $F=\mathbb C(t,a)$ and $D$ is the
derivation $D_S$ with $D_St=t(2(c_S+d_0-a)-\delta t)$, $D_Sa=h_F-a^2-2\delta tc_S$. Equations (E5) and (E7) become
identities in $\mathbb C(t,a)$:
$$C_1:=D_S(u_S)-(A+\eta-u^2)|_S=0,\qquad C_2:=D_S(\eta_S)-E|_S=0 .$$
`proof/fam21.sing` computes $C_1,C_2$ with all constants and $c_0,d_0,\kappa$ symbolic; the denominators are
$16\,d_0t^2(c_0t+\kappa)$ and $256\,d_0^2t^3(c_0t+\kappa)$. Every coefficient of the two numerators, as polynomials in
$(t,a)$, must vanish. These 27 coefficients generate an ideal $I_1\subset\mathbb Q[c_0,d_0,\kappa,\delta,h_F,h_{FF},
\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}]$, and the script exhibits cofactors $g_i$ with
$$d_0^{\,4}=\sum_i g_i\,(I_1)_i ,$$
and checks this identity by multiplying out (residual $0$). Hence $d_0=0$, contradicting $d\ne0$ on $U$.
Case II is the same computation with $v_S=\frac{Dd}{d}+\sigma$, $u_S=-\sigma$, $\eta_S=u_S^2-A-D\sigma$ (from
$D(u+\sigma)=0$ and (E5)), the identities (E6) and (E7), and the certificate $c_0^{\,4}\in I_2$. $\square$

*Remarks.* (i) The script also shows $d_0^2\delta^2\in I_1$ and $c_0^2\delta^2\in I_2$; the fourth powers above hold
without any hypothesis on $\delta$. (ii) Of the rows, the proof uses only (K3) (the boundary at $a\ne0$ and the conics)
and $R_0$ (through (F2)); in Step 3 only (1) is used. (iii) In the language of §2.3, Step 2 says that the divisor at
infinity of the velocity curve is tangent to the flow, has $n=-k$ and $a_0\neq0$.

---

## 4. A second boundary: everything large (uses $\delta\neq0$)

The velocity boundary of (K3) is never reached by a curve (Corollary A1), so one has to go to infinity in the
positions. There is one further grading in which the leading forms are free of the constants.

**4.1 The grading.** Give $t,c,d,a,u,v$ degree 1 and $\eta$ degree 2 (so $t^{-1},c^{-1},d^{-1}$ have degree $-1$);
constants have degree 0. For $G\in\mathcal O$ and $N\ge\deg G$ let $G_N$ be its part of degree $N$ (possibly $0$).
Write $T=\delta t$.

**Lemma 4.1** (`proof/alllarge_top.py`; exact, all constants symbolic).

(a) $D$ raises the degree by at most one, and the degree-raising part of $D$ is the derivation $D_\infty$ of
$\mathbb Q[T^{\pm1},c^{\pm1},d^{\pm1},a,u,v,\eta]$ with
$$\begin{aligned}
&D_\infty T=F_T=T\,(2(c+d-a)-T),\quad D_\infty c=F_c=c\,(u+T+2c-2d),\quad D_\infty d=F_d=d\,(v-T-2c+2d),\\
&D_\infty a=F_a=-a^2-2Tc,\quad D_\infty u=F_u=A_\infty+\eta-u^2,\quad D_\infty v=F_v=A_\infty-\eta-v^2,\\
&A_\infty=-uv-\tfrac14a(u+v)-(c+d)(u+v)-\tfrac14Tu+\tfrac12a(c+d)+\tfrac12Tc,
\end{aligned}$$
and $D_\infty\eta=F_\eta$, a cubic form with 28 terms (`proof/Ftop.txt`). No constant occurs. Precisely: for
$G\in\mathcal O$ and $N\ge\deg G$, $\deg DG\le N+1$ and $(DG)_{N+1}=D_\infty(G_N)$ (after $t=T/\delta$).

(b) For $\ell=0,\dots,7$, with $\nu_\ell=2,1,0,3,2,1,0,-1$ and $d_\ell=4,5,5,6,6,6,6,6$ as in (K2),(K3):
$$\deg R_\ell=d_\ell+\nu_\ell+2,\qquad (R_\ell)_{\deg R_\ell}=\delta^{-\nu_\ell}\;T^{\nu_\ell}\,c\,d\;P_\ell(T,c,d,a,u,v,\eta),$$
where $P_\ell\in\mathbb Q[T,c,d,a,u,v,\eta]$ is weighted homogeneous of degree $d_\ell$ and **contains no constant**
(127, 277, 273, 576, 573, 513, 571, 574 terms; `proof/Ptop.txt`). $P_0$ contains $\eta^2$ only in the term $-16\eta^2$.

*Proof.* (b) is what the script checks, monomial by monomial. For (a) the script checks that $Dx$ has degree
$\deg x+1$ for the seven coordinates and that the leading forms are the $F_x$ (with $\delta^{-1}F_T$ for $x=t$); the
general statement follows from the Leibniz rule (also for $t^{-1},c^{-1},d^{-1}$). $\square$

**Lemma 4.2 (the leading point).** Let $\delta\neq0$ and let $\nu$ be a valuation of $F$ with
$$\nu(t)=\nu(c)=\nu(d)=-n<0,\qquad \nu(a),\nu(u),\nu(v)\ge-n,\qquad \nu(\eta)\ge-2n. \tag{H}$$
Let $X_0=(T_0,c_0,d_0,a_0,u_0,v_0,\eta_0)\in\kappa^7$ be the coefficients of $\delta t,c,d,a,u,v$ at order $-n$ and of
$\eta$ at order $-2n$; so $T_0c_0d_0\neq0$. Then for every $G\in I(S)$ and $N\ge\deg G$,
$G_N(X_0)=0$ and $(D_\infty G_N)(X_0)=0$. In particular $P_\ell(X_0)=0$ and $(D_\infty P_\ell)(X_0)=0$ for
$\ell=0,\dots,7$.

*Proof.* A monomial $m$ of degree $e$ has $\nu(m)\ge-ne$, with coefficient $m(X_0)$ at order $-ne$ (the Laurent
variables $t,c,d$ have exact order $-n$). So the coefficient of $G$ at order $-nN$ is $G_N(X_0)$, and $G=0$ in $F$.
Apply this to $DG\in I(S)$ and $N+1$, using Lemma 4.1(a). For $G=R_\ell$:
$D_\infty(T^{\nu}cd\,P_\ell)=T^{\nu}cd\,\bigl(D_\infty P_\ell+(\nu F_T/T+F_c/c+F_d/d)P_\ell\bigr)$ and $T_0c_0d_0\ne0$.
$\square$

*Remark.* In (H) the condition on $\eta$ follows from the others: if $-\nu(\eta)=q>2n$, the monomial
$-16\,cdt^2\eta^2$ of $R_0$ has order $-4n-2q$, and every other monomial of $R_0$ has larger order (degree $\le8$,
$\eta$-degree $\le2$, and by Lemma 4.1(b) no other monomial of degree 8 contains $\eta^2$).

**Proposition C (transversal valuations; curves).** Let $\delta\ne0$. Call a valuation transversal of order $k$ *with
multiplier* $\phi_0\in\kappa^\times$ if, in addition to (T), the coefficient of $Df$ at order $\nu(f)+k-1$ is
$\nu(f)\,\phi_0\,f_0$ ($f_0$ the leading coefficient of $f$); every place of a curve is of this kind ($\phi_0$ = leading
coefficient of $Dz$), and so is every transversal divisorial valuation of a surface ($\phi_0$ = residue of $D'z$).
**No such valuation satisfies (H).** In particular a curve $S$ of the statement has no place at which $t,c,d$ have
poles of the same order $n$ and $a,u,v$ have poles of order at most $n$. Of the rows, only $R_0$ is used.

*Proof.* Let $x$ run over $T,c,d,a,u,v,\eta$, of weight $w_x\in\{1,2\}$, with coefficient $x_0$ at order $-nw_x$.
As in Lemma 4.2, the coefficient of $Dx$ at order $-n(w_x+1)$ is $F_x(X_0)$. On the other hand, by transversality the
coefficient of $Dx$ at order $-nw_x+k-1$ is $-nw_x\phi_0x_0$ (if $x_0=0$ then $\nu(Dx)>-nw_x+k-1$, also when
$\nu(x)=0$). For $x=T$, $x_0\ne0$, so $-n+k-1\ge-2n$. If $k-1>-n$, all $F_x(X_0)$ vanish; if $k-1=-n$,
$F_x(X_0)=-nw_x\phi_0x_0$. In both cases
$$F(X_0)=\mu\,\mathcal E(X_0),\qquad \mathcal E(X)=(T,c,d,a,u,v,2\eta),\quad \mu\in\{0,-n\phi_0\}:\tag{4.1}$$
$X_0$ is a "ray solution" of $D_\infty$. Solve (4.1) on $Tcd\neq0$: the $T,c,d$ components give
$a=c+d-\tfrac12(T+\mu)$, $u=\mu-T-2(c-d)$, $v=\mu+T+2(c-d)$; the difference of the $u$ and $v$ components gives
$2\eta=(u-v)(u+v+\mu)$. The remaining equations are polynomial in $(T,c,d,\mu)$, and `proof/alllarge_fix.sing`
(exact, over $\mathbb Q$) shows that on $Tcd\ne0$ they are equivalent to
$$58\,(c+d)=-59\,\mu,\qquad 37\,T=16\,(d-c),\qquad 116\,d^2+118\,\mu d-29\,\mu^2=0 ,$$
so $\mu\neq0$ and there are exactly two ray solutions up to scaling (exchanged by $(T,c,d)\mapsto(-T,d,c)$). The same
script shows that the ideal generated by the seven equations (4.1), $P_0$ and $w\,Tcd-1$ is the unit ideal of
$\mathbb Q[T,c,d,a,u,v,\eta,\mu,w]$ (the same holds with any single $P_\ell$ in place of $P_0$). So $P_0(X_0)\ne0$,
against Lemma 4.2. $\square$

**4.4 Proposition D (all valuations; curves and surfaces together) — status: certified modulo a prime only.**
*Claim.* The sixteen forms $P_\ell$, $D_\infty P_\ell$ ($\ell=0,\dots,7$) have no common zero with $Tcd\ne0$.
*Consequence (by Lemma 4.2, with no transversality assumption):* if $\delta\neq0$, no valuation of $F$ whatsoever
satisfies (H), for curves and for surfaces; equivalently, the closure of $S$ in the weighted projective space with
coordinates $(T:c:d:a:u:v:\eta:h)$ of weights $(1,1,1,1,1,1,2,1)$ meets the hyperplane at infinity $h=0$ only inside
$\{Tcd=0\}$. This is the analogue of (K3) for this boundary, and it is the kind of statement that treats curves and
surfaces together.
*What is established.* In the chart $T=1$, with $w\,cd=1$, the ideal generated by the sixteen forms is the unit ideal
**over $\mathbb F_{32003}$** (`explore/bopen.sing`, 113 s). This does not prove the claim over $\mathbb Q$ (a zero in
characteristic 0 could reduce into $\{Tcd=0\}$). The exact computation over $\mathbb Q$ is `proof/alllarge_open.sing`;
its outcome is recorded in §9.

---

## 5. What is proved about the statement, and where the hypotheses are used

Let $S$ be as in the statement (any constants unless said otherwise). By (K4), $\dim S\le2\dim B$, so
$(\dim S,\dim B)\in\{(1,1),(2,1),(2,2)\}$.

| case | result | hypotheses on the constants |
|---|---|---|
| $\dim S=2$, $\dim B=1$ | **impossible** (Theorem 1) | none |
| $\dim S=1$ ($\dim B=1$) | open. Proved: $S\to B$ finite, $B$ closed in the torus, all places at infinity over the torus boundary (Cor. A1); no place with (H) (Prop. C); at an inflection place the leading data satisfy $\tilde\Lambda=\Theta_3=0$ and nothing else through order 3 (Prop. E, §6.2a); no inflection place with the leading values of two numeric slices (Prop. F, §6.2a) | none; $\delta\ne0$ for Prop. C and Prop. E; Prop. F is for two numeric choices of $\delta,h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}$ (both with $\delta h_F\ne0$) |
| $\dim S=2$, $\dim B=2$ | open. Proved: velocities have poles over finite positions only along divisors tangent to the flow, lying over a point, a curve $t=\mathrm{const}$ or an explicit curve (§2.3); no transversal divisor with (H) (Prop. C) | none; $\delta\neq0$ for Prop. C |

- **$h_F\neq0$ is used nowhere** in §2–§4. Theorem 1 and Lemma A hold for all constants.
- **$\delta\neq0$** is used only in §4: to pass from $t$ to $T=\delta t$ (for $\delta=0$ the leading forms of
  Lemma 4.1 degenerate: e.g. the degree-2 part of $Dt$ loses its $T^2$ term). In the analysis of the open case it
  appears once more, as a unit: the coefficient $\tfrac54\delta x_0y_0$ of the $\lambda$-equation (§6.2a).
- I did not find where $\delta h_F\ne0$ must enter in the open cases. The first place where $h_F$ shows up at all
  is at the infinite-time zeros of $t$ (§6.3: $a(0)^2=h_F$ there); §7 records the structural fact which, I believe,
  is behind the hypothesis.
- Hypothesis 2 ($D\ne0$ on $F$) is used only through Fact 1 (curves). Hypothesis 3 ($t$ not constant) is used in
  Theorem 1 (Step 1) and is what forces the open cases to have a place with $\nu(t)<0$ and one with $\nu(t)>0$.

I did not obtain "one argument" for the whole statement. What treats curves and surfaces together here is the
method: a valuation of $F$, its leading point, and a boundary on which the leading forms of the rows do not depend
on the constants ((K3) for finite positions, §4 for the hyperplane at infinity).

---

## 6. The first case I could not close (exact data)

**6.1 Where one is forced to look.** Let $\dim S=\dim B$. Since $t$ is not constant, there is a valuation with
$\nu(t)<0$ (and one with $\nu(t)>0$); for a curve these are places, transversal (Fact 1), over the boundary of the
position torus (Cor. A1). By Prop. C a pole of $t$ on a curve is not of type (H). So it suffices to exclude all other
types of poles of $t$ (or all types of zeros). I could not: the first one already has no obstruction at leading order.

**6.2 The inflection stratum.** A place, transversal of order $k=0$ (so $z$ is a local time), with
$$\nu(t)=\nu(d)=-1,\qquad \nu(c)=+1,\qquad a,u,v,\eta\ \text{regular}.$$
In the variables of (K1) this is a simple zero of $\bar K$ with $K,Q,\bar Q,g$ regular and nonzero (zero curvature of
the complexified axis). Then $x:=tc$ is a unit. Let $T_0,d_0$ be the coefficients of $T=\delta t$ and $d$ at order
$-1$, $x_0,a_0,u_0,v_0$ the values of $x,a,u,v$, and $\phi_0$ the multiplier. At leading order (E1), (E2), (E3) all
say $\phi_0=T_0-2d_0$ (so $T_0\neq2d_0$), and (E4) says nothing. `proof/inflection_lead.py` and
`proof/inflection_lead.sing` (exact, all constants symbolic) compute, for the weights "pole order"
$(t,c,d,a,u,v,\eta)=(1,-1,1,0,0,0,0)$, the leading forms of $Du,Dv,D\eta$ and of the eight rows:

| | $Du$ | $Dv$ | $D\eta$ | $R_0$ | $R_1$ | $R_2$ | $R_3$ | $R_4$ | $R_5$ | $R_6$ | $R_7$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| leading pole order | 1 | 1 | 2 | 5 | 5 | 4 | 8 | 7 | 6 | 5 | 4 |
| terms | 8 | 8 | 8 | 20 | 20 | 14 | 26 | 26 | 19 | 26 | 26 |

They contain only the constants $\delta,\omega_F,\omega_G$, and **each of the eleven is a multiple of the single
polynomial**
$$\Lambda=4d+T\,(4\Omega-17)-8x\,(T+4d)\,u-32\,xd\,v+16\,xd\,a,\qquad T=\delta t,\quad x=tc,\quad
\Omega=\omega_F+a\,\omega_G ,$$
the cofactors being, up to a monomial in $t,x,d,\delta$ and a rational number: $1$ for $Du,Dv,D\eta$;
$(T-2d)(T-4d)$ for $R_0$ and $R_7$; $(T-2d)(3T-4d)$ for $R_1$; $(T-2d)$ for $R_2$ and $R_5$; $(T-2d)(3T-8d)$ for
$R_3$ and $R_4$; $(T-2d)(T^2-4Td+8d^2)$ for $R_6$. Since $Du,Dv,D\eta$ are regular at the place, (E5)–(E7) force
$\Lambda(T_0,d_0,x_0,a_0,u_0,v_0)=0$, and then the leading forms of all eight rows vanish. **So at leading order the
rows impose nothing on this stratum, for any value of the constants**: the leading data are subject only to
$\phi_0=T_0-2d_0\ne0$ and $\Lambda=0$. To exclude the stratum one needs the next orders of the Laurent expansion (a
resonance analysis), in which the other constants enter. This is the first case I could not close. (The mirror
stratum — a simple zero of $K$: $\nu(t)=\nu(c)=\nu(a)=-1$, $\nu(d)=+1$, $b=a+\delta t$ regular — is its image under the
bar symmetry of (K1); I did not compute it separately.)

**6.2a The same stratum at the next orders.** Use the coordinates adapted to the stratum,
$$\zeta=1/t,\quad x=tc,\quad y=d/t\qquad(t=1/\zeta,\ c=x\zeta,\ d=y/\zeta),$$
in which a monomial $t^ic^jd^k$ becomes $\zeta^{-(i-j+k)}x^jy^k$ and, by (1),
$$D\zeta=\delta-2y+2a\zeta-2x\zeta^2,\quad Dx=x\,(u-2a+4x\zeta),\quad Dy=y\,(v+2a-4x\zeta),\quad Da=h_F-a^2-2\delta x .$$
Here $\Lambda=\zeta^{-1}\tilde\Lambda$ with
$\tilde\Lambda=4y+\delta(4\Omega-17)-8x(\delta+4y)u-32xyv+16xya$. At a place of the stratum on a curve $S$, $\zeta$ is
a uniformizer, $F\subset\mathbb C((\zeta))$, $Df=f'(\zeta)\,D\zeta$ (Fact 1), the six functions $X=(x,y,a,u,v,\eta)$ are
power series in $\zeta$ with $x(0)y(0)\ne0$, and $\phi:=D\zeta(0)=\delta-2y(0)\neq0$ because $k=0$. Put $P_0=X(0)$;
by 6.2, $\tilde\Lambda(P_0)=0$; write $\tilde\Lambda(X(\zeta))=\lambda_1\zeta+O(\zeta^2)$. Split
$f=\zeta^{-N_f}(L_f+\zeta M_f+\dots)$ for $f=Du,Dv,D\eta,R_0,\dots,R_7$ (layers in $\zeta$; $N_f$ is the pole order of
the table in 6.2); $L_f=K_f\tilde\Lambda$ by 6.2, so the coefficient of $\zeta^{-N_f+1}$ in $f(X(\zeta))$ is
$K_f(P_0)\lambda_1+M_f(P_0)$.

*First order — exact, all constants symbolic* (`proof/inflection_sub.py`, `proof/inflection_sub.sing`; the constants
are ring variables, so the identities hold for every value of them). Only $\delta,h_F,\omega_F,\omega_G$ occur.

1. The equations for $x',y',a'$ at order $\zeta^0$ and for $u',v'$ at order $\zeta^0$ determine
   $X'(0)$ in terms of $P_0$ and $\lambda_1$; inserting this in $\lambda_1=d\tilde\Lambda_{P_0}(X'(0))$ gives one
   equation, the *$\lambda$-equation*, which modulo $\tilde\Lambda$ reads
   $$\tfrac54\,\delta\,x_0y_0\,\lambda_1+\theta(P_0)=0,$$
   with $\theta$ a polynomial (19 terms) in $P_0$ and $\delta,h_F,\omega_F,\omega_G$. So for $\delta\ne0$, $\lambda_1$ is
   determined by $P_0$.
2. The nine first-order equations $K_f\lambda_1+M_f=0$ — for $f=D\eta$ (the coefficient of $\zeta^{-1}$ must vanish,
   $D\eta$ being regular) and for $f=R_0,\dots,R_7$ — impose nothing more: each of them (for $R_0$ after
   multiplication by $xy\,\phi\,\delta$) lies in the ideal generated by $\tilde\Lambda$ and the $\lambda$-equation in
   $\mathbb Q[\delta,h_F,\omega_F,\omega_G][x,y,a,u,v,\eta,\lambda_1]$.

So, for every value of the constants with $\delta\neq0$, the rows impose nothing at the first two orders: the
admissible leading data are all $P_0$ with $x_0y_0\phi\ne0$, $\tilde\Lambda(P_0)=0$ (a 5-parameter family).

*Orders 2 and 3 — exact, all constants symbolic* (`proof/inflection_layers.py`, `proof/inflection_sym.sing`). The
power series solution $X(\zeta)$ through the generic point of the stratum is computed over the field
$\mathbb Q(\text{constants})(x_0,y_0,a_0,u_0,\eta_0)$ ($v_0$ is eliminated by $\tilde\Lambda(P_0)=0$, which is linear in
$v_0$ with coefficient $-32x_0y_0$). At each order $n\ge2$ the unknowns $(x_n,y_n,a_n,u_n,v_n,\eta_{n-1})$ satisfy six
linear equations (at $n=1$: five unknowns, five equations, and the equation of $D\eta$ at order $\zeta^{-1}$ is a
consequence, as above). The determinants of these linear systems are
$$5\,\delta\,x_0^2y_0^2\phi^4\ (n=1),\qquad 16\,x_0^4y_0^4\phi^6\ (n=2),\qquad 324\,x_0^4y_0^4\phi^6\ (n=3),$$
units on the stratum when $\delta\ne0$, and the solved coefficients have only $x_0,y_0,\phi$ in their denominators.
**So for $\delta\neq0$ the power series solution through any point $P_0$ of the stratum is unique through order 3, and
the following identities hold at every point of the stratum and for all values of the constants.** With
$\zeta^{N_\ell}R_\ell(X(\zeta))=\sum_q\rho_{\ell,q}\,\zeta^q$:

- $\rho_{\ell,0}=\rho_{\ell,1}=\rho_{\ell,2}=0$ for all eight rows, and $\rho_{7,3}=0$, **identically** in the point and
  the constants;
- $\rho_{\ell,3}=c_\ell\,\Theta_3$ for $\ell=0,\dots,6$, where
  $\Theta_3\in\mathbb Q[\delta,h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}][x_0,y_0,a_0,u_0,\eta_0]$ is one
  irreducible polynomial (684 terms, total degree 13; written to `proof/inflection_theta3.txt`),
  $$c_0=\frac{1}{2^{18}\,5\;x_0^3y_0^2\phi^2},$$
  and for $\ell=1,\dots,6$ the factor $c_\ell$ is a rational number times a Laurent monomial in $x_0,y_0,\phi$ times
  $\gamma_\ell$, with $\gamma_1=5\delta-4y_0$, $\gamma_3=\gamma_4=5\delta-16y_0$, $\gamma_2=\gamma_5=\gamma_6=1$
  (the script prints them for the rows cleared of denominators, $x^py\,\zeta^{N_\ell}R_\ell$ with $p=1,2,2,3,3,3,3,3$).
  So the third order imposes exactly one condition, $\Theta_3(P_0)=0$. (Cross-check: `inflection_series.py`, an
  independent implementation modulo 32003, reproduces $\rho_{0,3}\cdot2^{18}5\,x_0^3y_0^2\phi^2=\Theta_3(P_0)$ at
  random points and constants.)
- $\Theta_3$ has degree 2 in $\eta_0$, degree 4 in $a_0$ and in $u_0$, and is affine in
  $(h_{FF},\ell_{FF},\ell_{FG},\ell_{GG})$ jointly (`proof/theta_info.sing`); it is homogeneous of weight 15 for the
  scaling weights of §8, item 6 (with $x_0:-1$, $y_0:3$), as it must be; its coefficient of $\ell_{FF}$ is
  $-163840\,\delta\,(20y_0+\delta)\,x_0^3y_0^2\phi^2$. Hence, for $\delta\ne0$ and $20y_0+\delta\neq0$, the condition
  $\Theta_3=0$ just **determines the constant $\ell_{FF}$** from $P_0$ and the other constants: no obstruction arises at
  order 3 either.

In particular this proves, for curves:

> **Proposition E (necessary conditions at an inflection place).** Let $\delta\neq0$ and let $S$ be a curve of the
> statement with a place, of order $k=0$, at which $\nu(t)=\nu(d)=-1$, $\nu(c)=1$ and $a,u,v,\eta$ are regular. Let
> $P_0=(x_0,y_0,a_0,u_0,v_0,\eta_0)$ be the values of $(tc,\ d/t,\ a,\ u,\ v,\ \eta)$ at the place. Then
> $\tilde\Lambda(P_0)=0$ and $\Theta_3(P_0)=0$, and through order 3 in $\zeta=1/t$ the equations (1) and
> $R_0=\dots=R_7=0$ impose nothing else on $P_0$.

(Proof: $X(\zeta)$ is a power series solution with $X(0)=P_0$; by uniqueness it is the computed one through order 3,
and $c_0$ is a unit.)

*Order 4 and beyond — exploration modulo 32003, not a proof* (`proof/inflection_series.py`: an independent
implementation of the series with random constants and a random point, orders up to 9; `proof/inflection_rank.py`;
`proof/inflection_o2pt.sing` for orders 1, 2 in Singular). It reproduces the vanishing pattern and $\Theta_3$ above.
To count the conditions of the next orders I fixed the constants and $x_0,y_0$, took sample points on
$\Theta_3=0$ differing in $(a_0,u_0,\eta_0)$, and computed the rank of the vectors $(\rho_{\ell,q})_{\ell}$ over the
sample (so cofactors depending on $x_0,y_0$ are allowed, as in $\rho_{\ell,3}=c_\ell\Theta_3$):

| order $q$ | all eight rows | $R_0,R_1,R_3,R_4,R_5,R_6$ | $R_2,R_7$ | $R_0$ alone |
|---|---|---|---|---|
| 4 | 2 | 1 | 2 | 1 |
| 5 | 7 | 5 | 2 | 1 |
| 6 | 8 | 6 | 2 | 1 |

So at order 4 the eight coefficients amount to **two** conditions: one, $\Theta_4=0$, is already given by $R_0$ and is
free of the level-5 constants; the other involves $m_{FGG},m_{GGG}$ (which first occur here, in $R_2$ and $R_7$).
Consequently, for fixed generic constants a two-parameter family of leading data $P_0$ (five coordinates, three
conditions $\Theta_3,\Theta_4$ and the one with $m_{FGG},m_{GGG}$) survives order 4: **the stratum is not excluded at
order 4 even for generic constants.** This is confirmed by an **exact** computation over $\mathbb Q$ on a slice
(`proof/inflection_o4slice.sing`, using the exact order-4 numerators of `proof/inflection_sym.sing`, each with
2223 to 2654 terms): for the constants
$(\delta,h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG},m_{FGG},m_{GGG})=(3,5,7,2,11,13,17,19,23,29)$ and
$x_0=2$, $y_0=5$, in $\mathbb Q[a_0,u_0,\eta_0]$: $\rho_{\ell,4}\in(\Theta_3,\rho_{0,4})$ for $\ell=1,3,4,5,6$;
$\rho_{2,4},\rho_{7,4}\notin(\Theta_3,\rho_{0,4})$, and $\rho_{7,4}\in(\Theta_3,\rho_{0,4},\rho_{2,4})$; the ideal
$(\Theta_3,\rho_{0,4})$ defines a curve (degree 19) and $(\Theta_3,\rho_{0,4},\rho_{2,4})$ a nonempty finite scheme of
length 49. So for these constants there are leading data satisfying every condition through order 4, for (at
least) this value of $(x_0,y_0)$. At orders 5 and 6 the ranks 7 and 8 are upper bounds for the number of new
conditions (they were measured on $\Theta_3=0$, not on the locus of the order-4 conditions); the actual numbers on
a slice are computed next.

*Orders 5 and 6 on a slice* (`proof/inflection_slice.sing`, `proof/inflection_slice_test.sing`). For the same numeric
field constants $(\delta,h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG})=(3,5,7,2,11,13,17,19)$ and
$x_0=2,y_0=5$, the series is computed exactly to order 6 with $a_0,u_0,\eta_0$ **and the five constants
$m_{FGG},m_{GGG},m_{FFG},h_{FFF},m_{FFF}$ symbolic** (these are all the further constants that occur up to order 7;
$h_{FFFF}$ enters at order 8). In the 8-dimensional space of $(a_0,u_0,\eta_0;m_{FGG},m_{GGG},m_{FFG},h_{FFF},m_{FFF})$
the zero set of the numerators of all $\rho_{\ell,q}$ with $3\le q\le q_{\max}$ has dimension

| $q_{\max}$ | 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| dimension | 7 | 5 | 2 | empty (unit ideal) |

(Status: the columns $q_{\max}=3,4$ are computed over $\mathbb Q$ and modulo 32003, the column $q_{\max}=5$ modulo
32003 only, and the last column is **proved over $\mathbb Q$**, see below.) So the orders 3, 4, 5 give 1, 2, 3 new
independent conditions, and **on this slice nothing survives order 6, whatever the values of the five constants.**
This is an exclusion only for the chosen field constants and the chosen $(x_0,y_0)$; it shows at which order the
overdetermination of the rows begins to bite. A second slice (field constants $(2,-3,4,7,-5,1,6,-9)$, $x_0=3$,
$y_0=-4$; `proof/inflection_slice_b.sing`) gives the same four numbers modulo 32003, and the same proof of the last
column over $\mathbb Q$.

*Proof of the last column over $\mathbb Q$* (`proof/inflection_slice_cert3.sing`, 3 s). Of the numerators of the
$\rho_{\ell,q}$, $3\le q\le6$, on the slice, 16 do not contain the five constants $m=(m_{FFF},m_{FFG},h_{FFF},m_{FGG},m_{GGG})$
— call them $\mathrm{FREE}\subset\mathbb Q[a_0,u_0,\eta_0]$; they cut out a curve — and the 15 others are affine in
$m$: $\mathrm{REST}=Mm+b$ with $M$ ($15\times5$) and $b$ in $\mathbb Q[a_0,u_0,\eta_0]$ (the script checks this
decomposition; the rows have the orders $4,4,5,5,5,5,5,6,\dots,6$, and $m_{FFF}$ occurs in the rows of order 6 only).
If a point $(a_0,u_0,\eta_0)\in\mathbb C^3$ satisfies $\mathrm{FREE}=0$ and $Mm+b=0$ for some $m\in\mathbb C^5$, then
$(m,1)$ is in the kernel of $[M\,|\,b]$, so every $6\times6$ minor of $[M\,|\,b]$ vanishes at the point. Let $\mu_1,\mu_2$
be the minors of the rows $(1,3,4,5,8,9)$ and $(1,3,4,5,9,10)$ (106 terms, degree 9 each). Claim:
$(\mathrm{FREE},\mu_1,\mu_2)=(1)$ in $\mathbb Q[a_0,u_0,\eta_0]$. The script computes over $\mathbb Q$ the reduced
Gröbner basis $G_2$ of $(\mathrm{FREE},\mu_1)$: it is zero-dimensional, with 89 standard monomials. Adding $\mu_2$ over
$\mathbb Q$ is slow (coefficient growth; for the first slice the direct computation did finish, in 508 s, and gives
the unit ideal — `proof/inflection_slice_minors3.sing`, §9), so the last step is done modulo $p=32003$ and lifted by
the following elementary lemma.

> **Lemma (finishing modulo $p$).** Let $G\subset\mathbb Q[x_1,\dots,x_n]$ be a Gröbner basis of a zero-dimensional
> ideal, consisting of monic polynomials with coefficients in $\mathbb Z_{(p)}$, and let $g\in\mathbb Z_{(p)}[x]$. If
> $(\bar G,\bar g)=(1)$ in $\mathbb F_p[x]$, then $(G,g)=(1)$ in $\mathbb Q[x]$.
>
> *Proof.* Let $A=\mathbb Z_{(p)}[x]/(G)$. Division by the monic elements of $G$ works over $\mathbb Z_{(p)}$, so the
> finitely many standard monomials span $A$ over $\mathbb Z_{(p)}$; they are linearly independent, because a
> $\mathbb Z_{(p)}$-combination of standard monomials lying in $(G)\mathbb Z_{(p)}[x]\subseteq(G)\mathbb Q[x]$ is zero
> ($G$ is a Gröbner basis over $\mathbb Q$). So $A$ is a free $\mathbb Z_{(p)}$-module of finite rank,
> $A\otimes\mathbb Q=\mathbb Q[x]/(G)$ and $A/pA=\mathbb F_p[x]/(\bar G)$. Multiplication by $g$ is an endomorphism of $A$ with a
> determinant $\Delta\in\mathbb Z_{(p)}$. By hypothesis $\bar g$ is a unit of $A/pA$, so multiplication by $\bar g$ is
> bijective there and $\Delta\not\equiv0\pmod p$. Hence $\Delta\ne0$, multiplication by $g$ is bijective on
> $\mathbb Q[x]/(G)$, and $g$ is invertible modulo $(G)$ over $\mathbb Q$. $\square$

The script checks the hypotheses: the leading coefficients of the denominator-cleared (integer, primitive) forms of
the 24 elements of $G_2$ are not divisible by 32003, i.e. the monic basis is $p$-integral (as a consistency check, its
reduction has again 89 standard monomials and the same leading monomials); and $(\bar G_2,\bar\mu_2)$ is the unit
ideal of $\mathbb F_p[a_0,u_0,\eta_0]$. By the lemma $(\mathrm{FREE},\mu_1,\mu_2)\supseteq(G_2,\mu_2)=(1)$ over
$\mathbb Q$. On both slices the determinants of the linear systems of the orders $1,\dots,6$ are nonzero integers
(first slice: $900375$, $18823840000=16x_0^4y_0^4\phi^6$, $381182760000=324x_0^4y_0^4\phi^6$, $2710632960000$,
$11764900000000$, $38118276000000$), so the formal solution through every point of the slice exists and is unique to
order 6, and the denominators of all $\rho_{\ell,q}$, $3\le q\le6$, are nonzero integers (both printed by
`proof/inflection_slice.sing`, `inflection_slice_b.sing`), so the numerators vanish exactly where the
$\rho_{\ell,q}$ do. So:

> **Proposition F (two slices, exact).** Let $(\delta,h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG})$ be
> $(3,5,7,2,11,13,17,19)$ and $(x_0,y_0)=(2,5)$, or $(2,-3,4,7,-5,1,6,-9)$ and $(x_0,y_0)=(3,-4)$, and let the other
> constants be arbitrary complex numbers. Then no formal solution through a point
> $P_0=(x_0,y_0,a_0,u_0,\eta_0)$ of the inflection stratum annihilates the eight rows through order 6; in particular
> no curve $S$ of the statement has an inflection place with these leading values $(x_0,y_0)$ of $(tc,d/t)$.

(The same lemma would finish any unit-ideal computation in which a zero-dimensional intermediate ideal has a cheap
exact Gröbner basis; a weighted-homogenization variant — if the homogenized generators have only the trivial common
zero modulo $p$, then $1$ is in the ideal over $\mathbb Q$, by Nakayama — fails here because of common zeros at
infinity modulo $p$; `proof/inflection_slice_cert.sing`, `inflection_slice_cert2.sing`.)


The constants enter as follows ($q$ = order at which the constant first occurs in $\zeta^{N}f$; exact, read off the
files): $\delta,\omega_F,\omega_G$ at $q=0$; $h_F$ at $q=1$; $h_{FF},\ell_{FG},\ell_{GG}$ at $q=2$; $\ell_{FF}$ at $q=3$;
$m_{FGG},m_{GGG}$ at $q=4$ (in $R_2,R_7$; $q=5,6$ in the other rows); $m_{FFG}$ at $q=5$; $h_{FFF}$ at $q=5$ (in $R_0$);
$m_{FFF}$ at $q=6$; $h_{FFFF}$ at $q=8$.

*What this means.* Along the solutions that cross the stratum the polar parts of the rows cancel, as they would at a
regular point of the equations of (K1) (where a simple zero of $\bar K$ is nothing special, except that the pivot
$8cd/t$ of the third-order condition vanishes, which is the origin of $\tilde\Lambda=0$). The conditions are
$\Theta_3=0$ at order 3 and the coefficients $\rho_{\ell,q}$, $q\ge4$. The counts above show how far one has to go. For fixed generic
constants the five coordinates of $P_0$ meet $1+2+3=6$ conditions through order 5, so the stratum should be excluded
at order 5 for generic constants (and it is not excluded at order 4). For **all** constants the unknowns up to order 7 are the five
coordinates of $P_0$ and thirteen constants ($h_{FFFF}$ enters at order 8 only), up to the scaling symmetry (§8,
item 6): 17 dimensions, against $1,2,3$ new conditions at the orders $3,4,5$ and at most eight per order afterwards,
i.e. at most 14 through order 6. So an exclusion of this stratum for all constants needs the conditions of all orders
up to 7 at least, with thirteen constants symbolic, and an elimination of $P_0$ from them. The symbolic computation
here stops at order 4 (order 6 on a slice); I did not carry out this elimination.
**This is the exact place where the argument stops.**

**6.3 How many such cases (a survey, not a proof).** `explore/trop1.py`, `explore/trop2.py`: for random rational
constants, pole orders of $(t,c,d,a,u,v)$ in $[-3,3]$ with $1\le-\nu(t)\le3$, of $\eta$ in $[-6,6]$, and
$1-k\in[-3,4]$, I imposed the leading-order consequences of (1) under (T) and of the eight rows (no prolongations,
no subleading terms), and solved the leading systems modulo 32003. Of 3617 distinct leading systems 3407 are
inconsistent and 210 are consistent, among them the inflection stratum. This suggests the size of the case tree that a
stratum-by-stratum exclusion of the poles of $t$ needs; nothing in this paragraph is used above.

The same survey for **zeros of $t$** ($1\le\nu(t)\le3$, `python3 trop1.py -1; python3 trop2.py zero`,
`explore/trop2_zero.res`): of 2326 distinct leading systems 2292 are inconsistent and 34 are consistent. The 34 are of
two kinds. (i) Eighteen have $k=1$ (an infinite-time place): $t\to0$ together with $c\to0$ and $d$ a unit, or with
$d\to0$ and $c$ a unit (orders of vanishing 1, 2, 3 each), and $a,u,v$ of order 0. At such a place (T) gives
$\nu(Da)\ge1$, so (E4) reads $a(0)^2=h_F$: **this is the first place where $h_F$ enters**, and for $h_F\ne0$ it forces
$a(0)=\pm\sqrt{h_F}\neq0$. (ii) In the sixteen others $c,d,u,v$ all have poles of one and the same order
$m\in\{1,2,3\}$, with $t$ vanishing to order 1, 2 or 3 and $a$ of pole order between $-3$ and $2$; the leading terms
of (1) cancel there, so that these need adapted coordinates before anything can be said. Zeros of $t$ thus leave
fewer leading types than poles (34 against 210) in this range of orders.

**6.4 A zero of $t$ of scaling type (exact data).** For the weights $(t,c,d,a,u,v,\eta)=(-2,1,1,1,1,1,2)$
(`python3 lead_w.py -2 1 1 1 1 1 2 8` in `proof/`) the leading forms are
$$\operatorname{lead}R_0=-a^3\,(2\ell_{FG}+\omega_F\omega_G),\qquad
\operatorname{lead}R_{3+j}=-\tfrac1{24}\tbinom4j\,t^{-j}a^4\,
\bigl(3m_{FGG}+2\omega_G\ell_{FG}+3\omega_F\ell_{GG}+\omega_F\omega_G^2\bigr)\quad(j=0,\dots,4).$$
So at a valuation with $\nu(t)=2n$, $\nu(c)=\nu(d)=-n$, $\nu(a)=-n$, $\nu(u),\nu(v)\ge-n$, $\nu(\eta)\ge-2n$ ($n>0$)
the constants satisfy $2\ell_{FG}+\omega_F\omega_G=0$ and $3m_{FGG}+2\omega_G\ell_{FG}+3\omega_F\ell_{GG}+\omega_F\omega_G^2=0$
(same monomial estimate as in Lemma 4.2). This shows how conditions on the other constants appear as soon as one
leaves the two parameter-free boundaries; here the leading forms are not robust.

---

## 7. Structure behind $\delta h_F\neq0$ (verified identities; not used above)

`proof/structure_check.py` verifies, with all constants symbolic:

1. With $b=a+\delta t$: $Db=h_F-b^2+2\delta t\,d$, the mirror of (E4); (E1) is the difference of the two Riccati
   equations. For $\delta\ne0$, (E4) and its mirror *define* $c$ and $d$ from $a,b$ ($t=(b-a)/\delta$): the first four
   lines of (1) contain no constraint, and $(t,a)$ are "positions" with "velocities" $(c,d)$.
2. $D\bigl(\tfrac{ab-h_F}{t}\bigr)=-\tfrac2t\bigl(c\,(b^2-h_F)+d\,(a^2-h_F)\bigr)$. In the variables of (K1) (where
   $DK/K=a-2c$, $D\bar K/\bar K=b-2d$ follow from $t=1/(K\bar K)$, $c=\bar KQ/K$, $u=DQ/Q$): $K'=g-2\bar KQ$,
   $g'=h_FK-2Q\bar g$ and the mirror equations, and for $s^2=h_F$ the two pairs
   $(G_\pm,\bar G_\pm)=(g\pm sK,\ \bar g\pm s\bar K)$ both solve $\phi_1'=\pm s\phi_1-2Q\phi_2$,
   $\phi_2'=\pm s\phi_2-2\bar Q\phi_1$, with $G_+\bar G_--G_-\bar G_+=2s\delta$. So **$\delta h_F\neq0$ says exactly that
   these two solutions of one $2\times2$ linear system are independent**; the quadratic invariants are
   $N_3=(ab-h_F)/t$, $N_1N_2=(a^2-h_F)(b^2-h_F)/t^2$, with $N_3^2-N_1N_2=h_F\delta^2$. (The (K1) part of this item is
   a hand computation from the brief's description of the chart; only the displayed chart identity is
   script-checked.)
3. $16\,cdt\,A$ is a polynomial in $(a,b,c,d,u,v)$ and the constants: $t$ enters $A$ only through $cdt$ and
   $\delta t=b-a$ (formula in the script). So in the coordinates $(a,b,c,d,u,v,\eta)$ the first six components of $D$
   are quadratic polynomials plus $\frac{\delta}{16\,cd\,(b-a)}$ times a quadratic polynomial; the grading of §4 is the
   natural degree in these coordinates.

---

## 8. Ideas not pursued, and what I would try next

1. **The inflection stratum beyond order 3** (§6.2a). `proof/inflection_sym.sing` computes the formal solution with
   the constants and the point symbolic; orders $\le3$ take a minute, order 4 takes 21 minutes and is at the limit of this
   implementation (rational function arithmetic in 15 parameters; §9). To go on: (a) a fraction-free version — the denominators are powers of $x_0,y_0,\phi$ only and the
   determinants of the linear systems are units, so one can work in
   $\mathbb Q[\text{constants}][P_0][x_0^{-1},y_0^{-1},\phi^{-1}]$ and solve each order with the adjugate matrix;
   (b) the elimination of $P_0$ from $\Theta_3$ and the coefficients of orders 4, 5 (by the count of §6.2a nothing
   less can exclude the stratum for all constants). The rows $R_1,\dots,R_7$ are affine in the five level-5 constants
   and $R_0$ in $h_{FFF}$, and $\Theta_3$ is affine in $\ell_{FF},\ell_{FG},\ell_{GG},h_{FF}$; these can be eliminated
   linearly first (rank conditions) — this is how Proposition F is proved on the slices, where the $6\times6$ minors
   of the $15\times6$ matrix of the rows of orders 4–6 have only 106 terms. (c) The lemma "finishing modulo $p$" of
   §6.2a makes the last, expensive step of such an elimination cheap whenever an intermediate ideal is
   zero-dimensional with an exact Gröbner basis. The next step I would take: the slice computation with $x_0,y_0$
   symbolic as well (ten parameters, order 6; the eight-parameter version takes 21 s, the version with all of $P_0$
   symbolic and numeric constants solved order 5 in 325 s but did not finish the residuals in 16 minutes) — that
   would exclude the whole stratum for one numeric choice of the eight constants; then the constants
   $\ell_{FF}$ (linear in $\Theta_3$), $h_{FF},\ell_{FG},\ell_{GG}$ symbolic.
   I expect the outcome "excluded, but only by a long elimination": the stratum is
   a regular point in disguise, and what excludes it is the overdetermination of the eight rows along the flow, not
   a local obstruction. If so, a treatment of the poles of $t$ stratum by stratum is necessarily long, and a short
   proof has to exclude the **zeros of $t$** instead (every $S$ of the statement has one):
   finite-time zeros ($k\le0$: $Q$ or $\bar Q$ blows up) and infinite-time zeros ($k\ge1$), where $a\to\pm\sqrt{h_F}$
   (§6.3). For a curve one more global relation is available: if $\tau$ is the meromorphic differential with
   $df=Df\cdot\tau$, then $\nu_p(\tau)=-k_p$, so $\sum_pk_p=2-2g$, with $k_p\ge0$ at all finite places ($D$ preserves the
   local rings of the normalization of $S$).
   For poles of $t$ of maximal order (i.e. $\nu(t)=-n$, all of $c,d,a,u,v$ of pole order $\le n$) at a transversal
   place, (E1), (E4) and its mirror leave, besides the type (H) excluded by Prop. C, only the corners
   $c_0=0$ or $d_0=0$ of the hyperplane at infinity: ($c_0=0$, $a_0=-\mu$, $d_0=\tfrac12(T_0-\mu)$), its mirror, and
   ($c_0=0$, $a_0=0$, $b_0=T_0$, $d_0=\tfrac12(T_0+\mu)$) with its mirror; the inflection stratum is of the last
   kind with $n=1$.
2. **Proposition D over $\mathbb Q$** — try the lemma "finishing modulo $p$" of §6.2a: find a subsystem of the
   $P_\ell,D_\infty P_\ell$ (with the inequation $Tcd\ne0$) that is zero-dimensional and has a cheap exact Gröbner
   basis, check $p$-integrality, and add the remaining generators modulo $p$ only (the full computation modulo 32003
   takes 113 s). Only probed: `proof/alllarge_probe.sing` (modulo 32003, `std`, the ideal $(P_\ell|_{T=1},wcd-1)$ and
   then the prolongations one at a time) did not finish its first step within 150 s, so I do not know a suitable
   intermediate ideal. Also: the corners $\{Tcd=0\}$ of the hyperplane at infinity. `explore/grad1.out`
   lists, for the gradings $(\theta_t,\theta_c,\theta_d,\theta_V)\in[-2,2]^3\times\{0,1\}$, which constants occur in the
   leading forms of the rows: many gradings are constant-free or involve only $\delta$ or only $\omega_F$ (e.g.
   $(0,1,1,1)$: no constant at all). A description of these boundaries like (K3) would give the complete list of
   robust strata.
3. **A second fibration.** For $\delta\neq0$, $(Dt,Da)$ is an invertible affine function of $(c,d)$ over
   $\mathbb C(t,a)$ (§7.1). For a surface whose image in the $(t,a)$-plane is a curve, the $(c,d)$-fibre is dense in a
   line, and the argument of (K4)/Theorem 1 applies with the constant-free grading $(0,1,1,1)$ at $a_0=0$.
4. **A balance argument for curves.** $\sum_p\nu_p(f)=0$ for $f=t,c,d$; it suffices to find a linear form in
   $(\nu(t),\nu(c),\nu(d))$ that is $\ge0$ at all places and $>0$ at one. At inflection places $\nu(cd)=0$,
   $\nu(t/c)=0$, $\nu(td)=0$.
5. **Sharpening (K3) at $a\ne0$**: if the two boundary directions were shown not to be limits of affine points of
   $X_P$ (the boundary there is reduced, so the local ring of $X_P$ is $\Omega[h]/(h^N)$ or a discrete valuation ring),
   §2.3 would exclude all velocity poles with $a_0\ne0$ over finite positions, also on surfaces with $\dim B=2$.
6. The scaling symmetry (weights $t:-2$; $c,d,a,u,v:1$; $\eta:2$; $\delta:3$; $h_F,h_{FF}:2$; $\omega_G,\ell_{FG}:-1$;
   $\ell_{GG}:-2$; $\omega_F,\ell_{FF}:0$) was used only to organise gradings; I did not find a way to turn it into an
   argument.

---

## 9. Files and commands

All commands are run from `proof/`. Times are on this workstation (one core).

| file | what it checks | command | time |
|---|---|---|---|
| `structure_check.py` | (F1), (F2) of §1.1; the identities of §7 | `python3 structure_check.py` | 10 s |
| `fam21.sing` | Theorem 1, Step 3: the identities $C_1,C_2$ on the two explicit families, the coefficient ideals $I_1,I_2$, and $d_0^4\in I_1$, $c_0^4\in I_2$ with cofactors (`lift`) verified by multiplication; also $d_0^2\delta^2\in I_1$, $c_0^2\delta^2\in I_2$ | `Singular -q < fam21.sing` | 0.3 s |
| `alllarge_top.py` | Lemma 4.1; writes `Ptop.txt`, `Ftop.txt` | `python3 alllarge_top.py` | 10 s |
| `alllarge_fix.sing` | Prop. C: the hand elimination, the ray solutions of $D_\infty$ on $Tcd\ne0$, and the unit ideals with each single $P_\ell$ | `Singular -q < alllarge_fix.sing` | 0.3 s |
| `alllarge_open.sing` | Prop. D (the claim of §4.4) | `Singular -q < alllarge_open.sing` (over $\mathbb Q$); `(echo 'int USECHAR = 32003;'; cat alllarge_open.sing) \| Singular -q` (modulo 32003) | see below |
| `inflection_lead.py`, `inflection_lead.sing` | §6.2: leading forms on the inflection stratum, all multiples of $\Lambda$ | `python3 inflection_lead.py; Singular -q < inflection_lead.sing` | 10 s |
| `inflection_sub.py`, `inflection_sub.sing` | §6.2a, first order (exact, all constants): the coefficient $\tfrac54\delta xy$ of the $\lambda$-equation and the membership of the nine first-order equations in $(\tilde\Lambda,\lambda\text{-equation})$ | `python3 inflection_sub.py; Singular -q < inflection_sub.sing` | 5 s |
| `inflection_layers.py`, `inflection_sym.sing`, `theta_info.sing` | §6.2a, orders 2 and 3 (**exact**, all constants and the point symbolic): the formal solution, $\rho_{\ell,q}=0$ for $q\le2$, $\rho_{\ell,3}=c_\ell\Theta_3$; writes `inflection_theta.txt` (a copy of the order-3 result is `inflection_theta3.txt`); `theta_info.sing` prints the degrees of $\Theta_3$ and its coefficient of $\ell_{FF}$ | `python3 inflection_layers.py 5; (echo 'int NO = 3;'; cat inflection_sym.sing) \| Singular -q; Singular -q < theta_info.sing` | 65 s |
| `inflection_layers.py`, `inflection_series.py` | §6.2a, orders 2–9: power series through a random point of the stratum, modulo 32003 (**exploration**) | `python3 inflection_series.py 9 1` (order, seed; an optional third number reseeds $a_0,u_0,\eta_0$ only) | 2 s |
| `inflection_sym.sing` (default `NO = 4`), `inflection_o4slice.sing` | §6.2a, order 4 (**exact**): the numerators of $\rho_{\ell,4}$ with all constants symbolic (written to `inflection_theta.txt`; my copy is `inflection_theta4.txt`, 0.7 MB), and the ideal computations on the slice $x_0=2,y_0=5$ for the numeric constants of §6.2a | `python3 inflection_layers.py 5; Singular -q < inflection_sym.sing` (then copy `inflection_theta.txt` to `inflection_theta4.txt`); `Singular -q < inflection_o4slice.sing` | 21 min (1.5 GB limit); 1 s |
| `inflection_slice.sing`, `inflection_slice_test.sing` | §6.2a, orders 5, 6 on the slice (numeric field constants and $x_0,y_0$; $a_0,u_0,\eta_0$ and five constants symbolic): exact series to order 6 (writes `inflection_slice.txt`), then the dimensions of the table | `python3 inflection_layers.py 8; Singular -q < inflection_slice.sing; (echo 'int USECHAR = 32003;'; cat inflection_slice_test.sing) \| Singular -q` (modulo 32003), `Singular -q < inflection_slice_test.sing` (over $\mathbb Q$) | 21 s; 17 s; see below |
| `inflection_slice_cert3.sing` | §6.2a, **Proposition F** (exact): on the slice, $(\mathrm{FREE},\mu_1,\mu_2)=(1)$ over $\mathbb Q$ — exact Gröbner basis of $(\mathrm{FREE},\mu_1)$, $p$-integrality, unit ideal modulo 32003 (Lemma "finishing modulo $p$"); needs `inflection_slice.txt` (resp. `inflection_slice_b.txt`) | `Singular -q < inflection_slice_cert3.sing`; second slice: `(echo 'string SLICEFILE = "inflection_slice_b.txt";'; cat inflection_slice_cert3.sing) \| Singular -q` | 3 s each |
| `inflection_rank.py` | §6.2a, the table of ranks at orders 4–6 (**exploration** modulo 32003; needs `inflection_theta3.txt`) | `python3 inflection_rank.py 6 1 30 ontheta` (order, seed, number of points; `ontheta`: points on $\Theta_3=0$) | 60 s |
| `inflection_o2pt.sing` | §6.2a, orders 1–2 at random points modulo 32003, independent implementation in Singular (**exploration**) | `python3 inflection_layers.py 5; for k in 1 2 3; do (echo "int trial = $k;"; cat inflection_o2pt.sing) \| Singular -q; done` | 5 s |
| `lead_w.py` | leading forms of the field and the rows for any pole-order weights (§6.4) | `python3 lead_w.py -2 1 1 1 1 1 2 8` | 10 s |

Expected outputs: `fam21.sing` prints the four denominators and
`family 1: 27 generators; d0^4 in I: cofactor check residual = 0`, the same line for family 2 with `c0^4`, and
`d0^2*dl^2 in I1: 1    c0^2*dl^2 in I2: 1`. `alllarge_fix.sing` prints four zeros, the fixed-point ideal
`58*c+58*d+59*mu, 37*T+74*c+42*d+59*mu, 116*d^2+118*d*mu-29*mu^2, …`, `mu = 0 is impossible on them: 1`, and eight
lines `P l : … is the unit ideal: 1`. `inflection_lead.sing` prints `divisible by Lam: 1` eleven times with the
cofactors. `inflection_sub.sing` prints `K_u = K_v: 1`, the factors `5/4, x, y, dl` of the coefficient of
`lam`, and nine lines `… * equation in (Lam, lameq): 1` (exponent 0, except exponent 1 for `R0`).
`inflection_sym.sing` with `NO = 3` prints `the eta-equation at order zeta^(-1), modulo the others: 0`, three lines
`order n solved`, then `R0: rho_q = 0 for q = 0 1 2` … `R7: rho_q = 0 for q = 0 1 2 3`,
`Theta3 := numerator of rho_{0,3}: 684 terms, degree 13`, and for `R1`…`R6` `numerator divisible by Theta3: 1` with
the quotients and denominators that give the $c_\ell$ of §6.2a (my saved output: `inflection_sym3.out`).
`inflection_series.py 9 1` prints, for every row, `rho_q = 0 for q in [0, 1, 2]` (`[0, 1, 2, 3]` for `R7`) and
`first nonzero: q = 3` (`4` for `R7`), then the ratios $\rho_{\ell,3}/\rho_{0,3}$; with the same first two arguments
and different third arguments (e.g. `6 1 11`, `6 1 12`) the first list of ratios is the same.
`inflection_o2pt.sing` prints `order 1 mod flow: 0   order 2 mod flow: 0` for the eight rows. `inflection_series.py` ends with the line
`cross-check with the exact Theta3 … = 0 (mod p)`. `inflection_rank.py 6 1 30 ontheta` prints `17 points on Theta3 = 0`,
ranks `0 0 0 0 2 7 8` for the orders 0–6, and the ranks of the table of §6.2a for the subsets of rows.

`inflection_sym.sing` with `NO = 4` (my saved output: `inflection_sym4.out`) prints the same lines and then
`R0: numerator of rho_4: 2223 terms, degree 17`, … (2605, 2654, 2625, 2625, 2228, 2228, 2256 terms for `R1`…`R7`).
`inflection_o4slice.sing` prints `dim {Theta3 = rho_{0,4} = 0} = 1 , degree 19`, five lines `l = … : 1`,
`rho_{2,4}, rho_{7,4} in that ideal: 0 0`, `dim {Theta3 = rho_{0,4} = rho_{2,4} = 0} = 0 , number of points (with
multiplicity) 49`, and `rho_{7,4} in the ideal (Theta3, rho_{0,4}, rho_{2,4}): 1`.

**Slice computations of §6.2a, outcome.**
- `inflection_slice.sing`: exact series to order 6 (21–45 s); prints the same vanishing pattern, the determinants
  of the six linear systems (`DETN[1]=900375`, …, `DETN[6]=38118276000000`, all `DETD = 1`), the product of the
  denominators of all $\rho_{\ell,q}$ (a nonzero integer), and writes the numerators of all $\rho_{\ell,q}$,
  $3\le q\le6$, to `inflection_slice.txt` (my outputs: `inflection_slice.out`; for the second slice
  `inflection_slice_b_series.out`, with `DETN[1]=3600000`, …, `DETN[6]=671846400000000`).
- `inflection_slice_test.sing` modulo 32003: `dim (8 variables) = 7`, `5`, `2`, `-1` for the orders up to 3, 4, 5, 6
  (17 s). The second slice (`inflection_slice_b.sing`, `inflection_slice_b_test.sing`; output `inflection_slice_b.out`)
  gives the same.
- Over $\mathbb Q$, direct Gröbner bases: `inflection_slice_test.sing` gave `7` and `5` for the orders up to 3 and 4
  and was stopped by its 12-minute limit in the order-5 step (`inflection_slice_test.out`);
  `inflection_slice_exact.sing` (the same ideal, constant-free conditions first) printed
  `conditions of orders 3..6 without the five constants: 16 ; with them: 15 ; … at most 1` and
  `dim (8 variables) = 6` for the constant-free ones, then reached its 11-minute limit (`inflection_slice_exact.out`).
  A third attempt with an elimination ordering for the constants (`inflection_slice_q5.sing`) reproduces the
  dimension 5 for $q_{\max}=4$ over $\mathbb Q$ at once, but for $q_{\max}=5$ it did not finish within 150 s over
  $\mathbb Q$ (nor within 60 s modulo 32003; output `inflection_slice_q5.out`).
  So the column $q_{\max}=5$ of the table is established modulo 32003 only.
- Over $\mathbb Q$, the last column: `inflection_slice_cert3.sing` prints (my outputs: `inflection_slice_cert3.out`,
  `inflection_slice_b_cert3.out`, 3 s each)
  `REST = M*m + b with M, b free of m: 1`, the two minors (`terms 106 , degree 9`),
  `(1) over Q: (FREE, minor_1): dim 0 , number of points with multiplicity (vdim) 89 , basis elements 24`,
  `(2) the leading coefficients … are not divisible by 32003 (so the monic basis is p-integral): 1`,
  `check: modulo p … vdim 89 (over Q: 89 ) and the same leading monomials: 1`,
  `(3) modulo 32003 : (G2, minor_2) has dim -1 ; it is the unit ideal: 1`, and `PROVED over Q: …` — the same lines
  for both slices. This is Proposition F.
- A direct confirmation over $\mathbb Q$, without the lemma (first slice): `inflection_slice_minors3.sing`
  (`Singular -q < inflection_slice_minors3.sing`; the same $\mathrm{FREE},\mu_1,\mu_2$, plain Gröbner bases over
  $\mathbb Q$, step by step) printed `FREE: dim 1 , basis elements 5`, `with minor 1 : dim 0 , vdim 89` (3 s),
  `with minor 2 : dim -1 , vdim 0 ; time 508 581` and `UNIT IDEAL in characteristic 0: …`
  (`inflection_slice_minors3.out`; 508 s CPU). So for the first slice Proposition F is also verified by a plain exact
  Gröbner basis computation.
- Other variants of the last step, **not** relied on: `inflection_slice_minors.sing` (entries reduced modulo
  $\mathrm{FREE}$ first; unit ideal modulo 32003 in under a second; over $\mathbb Q$ it reached its 1000 s limit in
  the first determinant or its reduction), `inflection_slice_minors2.sing` (all generators at once, `slimgb`; unit
  ideal modulo 32003; over $\mathbb Q$ stopped by its 100 s limit); `inflection_slice_cert.sing` (weighted
  homogenization of $\mathrm{FREE}$ and 28 minors: Krull dimension 1 or 2 modulo 32003 for the 14 weight vectors
  tried) and `inflection_slice_cert2.sing` (the same with the exact Gröbner basis of $\mathrm{FREE}$ and the normal
  forms of three minors, weights $(1,1,2)$: Krull dimension 1) — so that criterion does not apply.
- `inflection_num5.sing` (numeric constants, the whole point $P_0$ symbolic, order 5; meant to test the exclusion at
  order 5 for one choice of all constants, with `inflection_num5_test.sing`): **not finished** — the second run solved
  order 5 after 325 s and reached its 16-minute limit before the residuals were written (`inflection_num5.out`); the
  test did not run.

**Proposition D, outcome of the computations.**
- Modulo 32003: unit ideal (Gröbner basis $\{1\}$) in 113 s (`explore/bopen.res`; that run used the chart $T=1$).
- Over $\mathbb Q$: **not finished.** `alllarge_open.sing` (slimgb, chart $T=1$, variables $c,d,a,u,v,\eta,w$) ran out
  of memory at the 1.7 GB limit after about 14 minutes (`proof/alllarge_open.out`). A second formulation — the
  weighted homogeneous ideal, truncated in degree, testing $(Tcd)^N\in(P_\ell,D_\infty P_\ell)$ — shows modulo 32003
  that $N\le4$ does not suffice (degree $\le12$, 102 s) and was stopped at degree 15 (`explore/bhom.sing`).
  What it would need: more memory for the direct computation, or a modular Gröbner basis with rational
  reconstruction followed by a verified membership of $1$ (cofactors). So Proposition D is **not** proved; nothing
  in §2, §3, Prop. C or §5–§6 depends on it.

Exploration only (not relied on): `explore/top1.py`–`top3.sing`, `fix*.sing` (first versions of the above),
`grad1.py`/`grad1.out` (constants occurring in the leading forms for 150 gradings), `trop1.py`, `trop2.py`
(the survey of §6.3; `trop2_pole.res` and `trop2_zero.res` hold the 3617 and 2326 results), `bopen.sing`, `bopen2.sing`,
`bhom.sing`; in `proof/`: `inflection_jet.py` (top layers of the rows in jet form on the inflection stratum),
`fam21b.sing`, `fam21_coeffs.txt` (leftovers of a first version of `fam21.sing`), `inflection_slice5*.sing/.txt/.out`
(a first version of the slice computation, to order 5 with four constants; superseded by `inflection_slice.sing`).
Generated data in `proof/`: `Ptop.txt`, `Ftop.txt`, `inflection_lead.txt`, `inflection_sub.txt`,
`inflection_layers.txt` (as left: generated with argument 8; the commands above regenerate it),
`inflection_theta.txt` (= `inflection_theta4.txt`), `inflection_theta3.txt`, `inflection_slice.txt`,
`inflection_slice_b.txt`, and the saved outputs `*.out`.
