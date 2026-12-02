## 4. The near-axis hierarchy; Theorem 3 (first order)

From here on $b=1$ (Section 1).

### 4.1 Bishop coordinates and multipoles

Let $s$ be arclength on $\Gamma_0$ (oriented by $\mathbf B$) and $(T,e_1,e_2)$ a positively oriented parallel frame:
$e_j'=-\kappa_jT$, $T'=\kappa_1e_1+\kappa_2e_2$. Put
$$K=\kappa_1+i\kappa_2=\kappa\,e^{i\Theta},\quad \Theta'=\tau,\qquad x=\gamma(s)+y_1e_1(s)+y_2e_2(s),\quad \zeta=y_1+iy_2 .$$
($n=\cos\Theta\,e_1+\sin\Theta\,e_2$; Frenet normal coordinates are $x_1+ix_2=e^{-i\Theta}\zeta$.) The frame is unique up to
a constant rotation, under which a quantity "of weight $k$" is multiplied by $e^{-ik\theta}$; $K$ has weight 1.
The Euclidean metric is $h^2ds^2+|d\zeta|^2$ with $h=1-\rho$, $\rho=\tfrac12(\bar K\zeta+K\bar\zeta)$, so for functions $f,k$
$$\nabla f\cdot\nabla k=\frac{f_sk_s}{h^2}+2(f_\zeta k_{\bar\zeta}+f_{\bar\zeta}k_\zeta),\qquad
\Delta f=\frac1h\Big[\partial_s\frac{f_s}{h}+4hf_{\zeta\bar\zeta}-Kf_\zeta-\bar Kf_{\bar\zeta}\Big],$$
$$\det(\nabla f_1,\nabla f_2,\nabla f_3)=\frac1h\frac{\partial(f_1,f_2,f_3)}{\partial(y_1,y_2,s)},\qquad
\{f,k\}:=f_{y_1}k_{y_2}-f_{y_2}k_{y_1}=2i(f_{\bar\zeta}k_\zeta-f_\zeta k_{\bar\zeta}).$$
Since $\nabla\chi=T$ on $\Gamma_0$, the potential has a convergent expansion $\chi=s+\sum_{n\ge2}\chi_n$, with $\chi_n$
homogeneous of degree $n$ in $(\zeta,\bar\zeta)$ and coefficients analytic in $s$.

**Lemma 4.1 (Laplace).** $\chi_n=P_n+\tfrac12(c_n\bar\zeta^{\,n}+\bar c_n\zeta^n)$, where $c_n(s)$ is a complex function
(weight $n$) and $P_n$ is divisible by $\zeta\bar\zeta$ with coefficients that are differential polynomials in
$K,c_2,\dots,c_{n-1}$ and conjugates. $P_2=0$, $P_3=\tfrac18(A\zeta^2\bar\zeta+\bar A\zeta\bar\zeta^2)$,
$A=K\bar Q-\tfrac12\bar K'$. Notation: $Q=c_2$ (quadrupole), $C=c_3$ (sextupole), $O=c_4$ (octupole).
In the Frenet frame $\tilde c_n:=c_ne^{-in\Theta}$; $\tilde Q=Q\bar K/K=\tfrac12(\chi_{nn}+i\chi_{nm})$.

*Proof.* The degree-$(n-2)$ part of $h\Delta\chi=0$ reads $4\partial_\zeta\partial_{\bar\zeta}\chi_n=R_{n-2}$ with
$R_{n-2}$ built from $\chi_k$, $k<n$, and $K$. Integrating monomials gives $P_n$; the kernel of
$\partial_\zeta\partial_{\bar\zeta}$ on real homogeneous polynomials of degree $n$ is spanned by $\zeta^n,\bar\zeta^n$. $\square$

**Lemma 4.2 (the $W$-equation determines every multipole of order $n\ge3$).** For a QS germ and $n\ge3$, the coefficient of
$\bar\zeta^{\,n-2}$ in the degree-$(n-2)$ part of $W$ is
$$-2i\,n(n-1)\,\bar K^2c_n+R_n ,$$
where $R_n$ is a differential polynomial in $K,c_2,\dots,c_{n-1}$ and conjugates. The degree-$(n-2)$ part of $w(F,G)$
does not contain $c_n$. Hence $c_n$ is determined by $K$, $c_2,\dots,c_{n-1}$, their derivatives, and the Taylor
coefficients of $w$ at $(1,0)$ of order $\le n-2$; the formula is a polynomial in these and $1/\bar K$, of weight $n$.

*Proof.* $F=\chi_s^2/h^2+4\chi_\zeta\chi_{\bar\zeta}$ contains $c_n$ only in degree $\ge n$.
$G=\chi_sF_s/h^2+2(\chi_\zeta F_{\bar\zeta}+\chi_{\bar\zeta}F_\zeta)$ contains $c_n$ in degree $\ge n-1$, and in degree
$n-1$ only through $2(\partial_\zeta\chi_n\,\partial_{\bar\zeta}F_1+\partial_{\bar\zeta}\chi_n\,\partial_\zeta F_1)$ with
$F_1=\bar K\zeta+K\bar\zeta$, i.e. through $n(K\bar c_n\zeta^{n-1}+\bar Kc_n\bar\zeta^{\,n-1})$.
$W=h^{-1}[F_s\{G,\chi\}-G_s\{F,\chi\}+\chi_s\{F,G\}]$. A bracket lowers the degree by 2, $F_s,G_s$ have degree $\ge1$, so in
degree $n-2$ the only term containing $c_n$ is $\{F_1,G_{n-1}\}$, whose $\bar\zeta^{\,n-2}$-coefficient is
$2i\cdot(-\bar K)\cdot n(n-1)\bar Kc_n$. On the right side, $w(F,G)$ in degree $n-2$ involves $F_k,G_k$ with
$k\le n-2$. $\square$

*The hierarchy.* "Level $n$" is the set of conditions that $H-h(F,G)$ vanishes to order $n-1$ and $W-w(F,G)$ to order
$n-2$ along $\Gamma_0$. By Lemma 4.2 the unknown at level $n\ge3$ is eliminated, so *all conditions of all levels are
ordinary differential equations for the complex function $Q(s)$* (given $K$ at one point and the constants).

### 4.2 Theorem 3: level 2

**Theorem 3.** Let $(\mathbf B,\mathbf u)$ be a QS germ, $b=1$.

(a) $F=1+F_1+\dots$, $G=G_1+\dots$, $H=H_1+\dots$ with $F_1=\bar K\zeta+K\bar\zeta$, $G_1=\bar g\zeta+g\bar\zeta$,
$H_1=(\bar g'+2g\bar Q)\zeta+(g'+2\bar gQ)\bar\zeta$, where $g:=K'+2\bar KQ$ (weight 1). The germ satisfies
$$K'=g-2\bar KQ,\qquad g'=h_FK-2\bar g\,Q,\qquad 4\operatorname{Im}(\bar Kg)=w_0:=W|_{\Gamma_0}\ne0 \ \text{(a constant)}. \tag{L2}$$

(b) *(hyperbolic form.)* Put $\omega_0=w_0/4$ and $z:=-\bar g/(\omega_0\bar K)=a+i\,y$. Then $y=\kappa^{-2}>0$,
$\nabla G=2\omega_0(m/\kappa-a\kappa\,n)$, and (L2) is equivalent to
$$z'=\omega_0z^2-\frac{h_F}{\omega_0}+4i\,y\,\overline{\tilde Q},\qquad\text{i.e.}\qquad
a'=-\frac{2\tau}{\kappa^2}+\omega_0\Big(\frac1{\kappa^4}+a^2\Big)-\frac{h_F}{\omega_0},\quad
\operatorname{Re}\tilde Q=-\tfrac12\Big(\frac{\kappa'}\kappa+\omega_0a\Big),\quad
\operatorname{Im}\tilde Q=\tfrac12\Big(\frac{\omega_0}{\kappa^2}-\tau\Big).$$
Thus level 2 imposes no condition: an arbitrary curve $z(s)$ in the upper half plane and two constants
$\omega_0\ne0,h_F$ determine $\kappa=y^{-1/2}$, $\tau$ and $\tilde Q$, and conversely.

(c) *(strain.)* On $\Gamma_0$, in the Frenet frame,
$$S=-\frac{\kappa'}{\kappa}\,(n\otimes n-m\otimes m)+\tfrac12\kappa^2a'\,(n\otimes m+m\otimes n),\qquad
|S|^2=\tfrac12\,\frac{|z'|^2}{y^2}.$$
So $\sqrt2\,|S|$ is the speed of $z(s)$ in the hyperbolic metric $|dz|/y$, and $S|_{\Gamma_0}=0$ iff $z$ is constant.

(d) *(elliptic case, $h_F<0$.)* Put $\Omega=\operatorname{sgn}(\omega_0)\sqrt{-h_F}$, $\tilde z=(\omega_0/\Omega)z=\tilde a+i\tilde y$ and
$d=\operatorname{dist}_{\mathbb H}(\tilde z,i)$, $\cosh d=(1+|\tilde z|^2)/(2\tilde y)$. Then
$$\Delta\psi|_{\Gamma_0}=-(2\tau+\kappa^2a')=-2\Omega\cosh d,\qquad S_{nm}=\tfrac12\kappa^2a'=\Omega\cosh d-\tau ,$$
the eigenvalues of the normal Hessian of $\psi$ are $-\Omega e^{\pm d}$, and the cross-sections of the flux surfaces
are, to leading order, ellipses with axis ratio $e^{d}$.

(e) *(Floquet form, $h_F<0$.)* With $\lambda=\tfrac12(K+ig/\Omega)$, $\mu=\tfrac12(K-ig/\Omega)$ (weight 1), (L2) is the linear system
$$\lambda'=-i\Omega\lambda-2Q\bar\mu,\qquad \mu'=i\Omega\mu-2Q\bar\lambda,\qquad K=\lambda+\mu,\qquad
|\mu|^2-|\lambda|^2=\omega_0/\Omega>0 .$$
$Z:=\Omega(F-1)+iG=2\Omega(\bar\mu\zeta+\lambda\bar\zeta)+O(2)$ satisfies $\mathbf B(Z)=-i\Omega Z+O(2)$, i.e. $(\lambda,\bar\mu)$
is a Floquet solution of the adjoint of the linearised field-line flow $\dot\zeta=2Q\bar\zeta$. The point
$\varsigma:=\bar\lambda/\bar\mu$ of the unit disc is the same hyperbolic point: $\tilde z=i(1-\varsigma)/(1+\varsigma)$,
and $\kappa^2=(\omega_0/\Omega)\,|1+\varsigma|^2/(1-|\varsigma|^2)$.

*Proof.* (a) With $\chi_2=\tfrac12(Q\bar\zeta^2+\bar Q\zeta^2)$: the degree-1 part of $\chi_s^2/h^2$ is $2\rho=F_1$.
For a degree-1 function $f$, the degree-1 part of $\mathbf B(f)$ is $f_s+2(\bar Q\zeta f_{\bar\zeta}+Q\bar\zeta f_\zeta)$. Applied
to $F_1$ and then $G_1$ this gives $G_1$ and $H_1$ as stated. By (S2), $H=h(F,G)$ with $h(1,0)=h_G(1,0)=0$, so
$H_1=h_FF_1$: $g'+2\bar gQ=h_FK$. On $\Gamma_0$, $W=\{F_1,G_1\}=2i(K\bar g-\bar Kg)$, and $W=w(F,G)$ is constant on
$\Gamma_0$ (also directly: $(\bar Kg)'=\bar K'g+\bar Kg'$ has zero imaginary part by (L2)).
(`code/theorem4_check.py`, part 1, re-derives $F_1,G_1,H_1,W|_{\Gamma_0}$ symbolically.)

(b) $\operatorname{Im}z=\operatorname{Im}(\bar Kg)/(\omega_0\kappa^2)=\kappa^{-2}$. $G_1=2\operatorname{Re}(\bar g\zeta)$ means that
$\nabla G$ has complex coordinate $2g$ in the Bishop frame, $2ge^{-i\Theta}=2\bar Kg/\kappa=-2\omega_0\kappa\bar z$ in the Frenet
frame. From $\bar z=-g/(\omega_0K)$ and (L2),
$$\bar z'=-\frac{g'K-gK'}{\omega_0K^2}=-\frac{h_F}{\omega_0}+\omega_0\bar z^2-\frac{2\bar KQ}{K}(z-\bar z),$$
which is the displayed equation. Its real and imaginary parts, with $y'=-2y\kappa'/\kappa$ and
$\kappa^2\tau=\operatorname{Im}(\bar KK')=\omega_0-2\kappa^2\operatorname{Im}\tilde Q$, are the three scalar relations.
Conversely, given $z(s)$, $\omega_0$, $h_F$, define $\kappa,\tau,\tilde Q$ by them; then $K=\kappa e^{i\int\tau}$,
$g=-\omega_0K\bar z$, $Q=\tilde QK/\bar K$ satisfy (L2).

(c) As in `notes/torsion-obstruction.tex`: the vector fields $X=2\partial_F$ and $Y=\tfrac{w_0}{2}\partial_G$ commute with
$\mathbf u$ and are normal along $\Gamma_0$; $dF(X)=2$, $dG(X)=0$, $dF(Y)=0$, $dG(Y)=w_0/2$. With $\nabla F=2\kappa n$ and
$\nabla G$ from (b): $Y=\kappa m$, $X=n/\kappa+a\kappa m$ with the same $a=\operatorname{Re}z$. As $\mathbf u=T$ on $\Gamma_0$
and $[\mathbf u,X]=[\mathbf u,Y]=0$: $D_X\mathbf u=X'$, $D_Y\mathbf u=Y'$ (derivatives in $s$). Hence
$D_m\mathbf u=\tfrac{\kappa'}\kappa m-\tau n$, $D_n\mathbf u=-\kappa T-\tfrac{\kappa'}{\kappa}n+(\tau+\kappa^2a')m$,
$D_T\mathbf u=\kappa n$, and symmetrising gives $S$. $|S|^2=2(\kappa'/\kappa)^2+\tfrac12\kappa^4a'^2$ and
$y'/y=-2\kappa'/\kappa$, $a'/y=\kappa^2a'$.

(d) $\Delta\psi=-\mathbf B\cdot\operatorname{curl}\mathbf u=-(\langle D_n\mathbf u,m\rangle-\langle D_m\mathbf u,n\rangle)=-(2\tau+\kappa^2a')$
on $\Gamma_0$. By the Riccati equation $2\tau+\kappa^2a'=(\omega_0^2|z|^2-h_F)/(\omega_0y)=\Omega(|\tilde z|^2+1)/\tilde y$.
In the basis $(X,Y)$, which has unit area, the Hessian of $\psi$ is $\operatorname{diag}(h_F/\omega_0,-\omega_0)$ by (S3), so
the product of its eigenvalues with respect to the Euclidean metric is $-h_F=\Omega^2$ and their sum is $\Delta\psi$.

(e) Direct substitution; $|\mu|^2-|\lambda|^2=\operatorname{Im}(\bar Kg)/\Omega$. $\square$

*Numerical checks* (`code/check_firstorder.py`): on the exact helical field
$\chi=z+\epsilon I_1(kr)\sin(\phi-kz)$ the Hessian of $\psi$ computed by finite differences gives
$\tau/\Omega=\cosh d$ and $\operatorname{tr}=-2\tau$, $\det=\Omega^2$ to $10^{-6}$; (b)–(d) are checked to $10^{-11}$ on
synthetic non-Killing data.

**Corollary 3.1 (Killing on the axis).** If $S=0$ on an arc of the axis of an elliptic QS germ (in particular if $\mathbf u$ is
Killing), then $\kappa$ and $\tau=\Omega\cosh d\ne0$ are constant there: the axis is a circular helix. Hence for a pair as in
(N) (closed axis) $S\not\equiv0$ on $\Gamma$; this re-proves the Killing case of the brief on the axis alone. Without the
ellipticity assumption: if $S=0$ on an arc then $\kappa$, $a$ and $\tau$ are constant with
$2\tau/\kappa^2=\omega_0|z|^2-h_F/\omega_0$ (Riccati equation with $a'=0$); a Killing germ whose axis is a circle has
$\tau=0$, hence $h_F=\omega_0^2|z|^2>0$ (hyperbolic). In the variables of Lemma 6.1 this is $h_F=4|Q|^2-\tau^2$.

**Corollary 3.2 (how far from Killing; Mercier-type formula).** For a pair as in (N), with axis length $L$:
$$\oint_\Gamma\tau\,ds=\Omega\oint_\Gamma\cosh d\,ds-\tfrac12\mathcal A,\qquad
\mathcal A:=\oint\frac{d\tilde a}{\tilde y}\ \ (\text{signed hyperbolic area enclosed by the closed curve }\tilde z),$$
$$\oint_\Gamma|S|\,ds\ \ge\ \sqrt2\,\Big|\,\Omega\oint_\Gamma\cosh d\,ds-\oint_\Gamma\tau\,ds\Big| .$$

*Proof.* Integrate $\tau=\Omega\cosh d-\tilde a'/(2\tilde y)$ ((d), with $\kappa^2a'=\tilde a'/\tilde y$); $d(d\tilde a/\tilde y)$
is the hyperbolic area form. $|\tilde a'|/\tilde y$ is at most the hyperbolic speed $\sqrt2|S|$. $\square$

(The identity $\oint(\Delta\psi+2\tau)/\kappa^2=-\oint a'=0$ of the torsion note is the real part of (b).)

---

## 5. Theorem 4: second order in the distance (level 3), and level 4

Constants (Taylor coefficients at the axis point $(F,G)=(1,0)$; all are invariants of the germ):
$$h_F,\ h_{FF}=\partial_F^2h,\qquad \omega_F=\partial_F\log w,\ \ \omega_G=\partial_G\log w,\qquad
h_{FFF},\ \ \ell_{FF},\ell_{FG},\ell_{GG}=\text{second derivatives of }\log w .$$
Differentiating (D) at the axis point gives the remaining derivatives of $h$:
$h_{FG}=h_F\omega_G$, $h_{GG}=\omega_F$, $h_{FFG}=h_{FF}\omega_G+2h_F\ell_{FG}$,
$h_{FGG}=\ell_{FF}+h_{FG}\omega_G+h_F\ell_{GG}$, $h_{GGG}=2\ell_{FG}+h_{GG}\omega_G$.

**Theorem 4 (level 3).** Let $(\mathbf B,\mathbf u)$ be a QS germ, $b=1$, with data $K,g,Q$ as in Theorem 3. Then

1. *(the sextupole is algebraic)* $\bar K^2C=c$, where, with $w_0=4\operatorname{Im}(\bar Kg)$,
$$c=\tfrac13\bar K\big(|K|^2Q-Q''-8|Q|^2Q\big)+\tfrac43K(|Q|^2)'+\tfrac13Q'\bar g-\tfrac23|Q|^2g-\tfrac16K^3\bar Q
+\tfrac{17}{24}K^2\bar g-\tfrac34|K|^2g+\tfrac{i\,w_0}{12}(\omega_FK+\omega_Gg).$$
2. *(one real constraint)* After substituting $C=c/\bar K^2$, the degree-2 part of $H-h(F,G)$ equals
$$\frac{\mathcal C_3}{2K^2}\,\zeta^2+\frac{\mathcal C_3}{|K|^2}\,\zeta\bar\zeta+\frac{\mathcal C_3}{2\bar K^2}\,\bar\zeta^2 ,$$
with the **real** differential polynomial (35 monomials; $A_1=K\bar Qg+\bar KQ\bar g$, $A_2=K^3\bar Q\bar g+\bar K^3Qg$,
$A_3=K^2\bar Q+\bar K^2Q$)
$$\begin{aligned}
\mathcal C_3={}&8|K|^2(|Q|^2)''+16A_3(|Q|^2)'-|K|^2(\bar K^2Q'+K^2\bar Q')+4(K\bar Q\bar g\,Q'+\bar KQg\,\bar Q')\\
&+4|K|^2|Q|^2(|K|^2-h_F)-8|Q|^2A_1-2(K^4\bar Q^2+\bar K^4Q^2)+\tfrac{17}2A_2-\tfrac{23}2|K|^2A_1+4|K|^2|g|^2+5h_F|K|^4\\
&-h_{FF}|K|^4-\omega_F\big[|K|^2|g|^2-2|K|^2A_1+2A_2\big]
-\omega_G\big[h_F|K|^2(\bar Kg+K\bar g)-2|K|^2(Q\bar g^2+\bar Qg^2)+2|g|^2A_3\big].
\end{aligned}$$
Hence the germ satisfies $\mathcal C_3=0$ identically in $s$, and levels $\le3$ are equivalent to (L2), 1. and $\mathcal C_3=0$.
3. *(no rigidity at this order)* $\mathcal C_3=0$ is one real ODE, of second order in $Q$ (it contains second derivatives only through
$(|Q|^2)''$), for the two real unknown functions in $Q$. Its solutions depend on one arbitrary real function.
Explicitly: for $Q\equiv0$, $\mathcal C_3=|K|^2[(4-\omega_F)|g|^2-\omega_Gh_F(|K|^2)'+(5h_F-h_{FF})|K|^2]$, and (L2) reads
$K''=h_FK$. So for every $\alpha,\beta\in\mathbb C$, $|\alpha|\neq|\beta|$, $\Omega\ne0$,
$$Q\equiv0,\qquad K=\alpha e^{i\Omega s}+\beta e^{-i\Omega s},\qquad h_F=-\Omega^2,\ \ \omega_F=4,\ \omega_G=0,\ h_{FF}=5h_F$$
satisfies levels 2 and 3. For $\alpha\beta\ne0$ it is not Killing ($|K|=\kappa$ is not constant, Theorem 3(c)), and the three
constants are forced. This family does **not** survive level 4 (for $\alpha=1,\beta=\tfrac12,\Omega=1$ the level-4
equations at five points are an inconsistent linear system for the four level-4 constants).

*Proof.* 1. and 2. are identities in the differential ring generated by $K,g,Q$ and conjugates, with derivation defined
by (L2); they are verified by exact computer algebra: `code/level4.py` builds $\chi$ by Lemma 4.1, then
$F,G,H,W$ to the required degree from the formulas of 4.1, solves the $\bar\zeta$-coefficient of $W_1-w_0(\omega_FF_1+\omega_GG_1)$
for $C$ (Lemma 4.2, $n=3$), and asserts the three coefficient identities of 2.; `code/theorem4_check.py` asserts that
$c$ and $\mathcal C_3$ are the displayed expressions, the formula for $Q\equiv 0$, and the inconsistency at level 4
(rank 4 against augmented rank 5, exact over $\mathbb Q(i)$, at $e^{is}\in\{1,\tfrac{3+4i}5,\tfrac{5+12i}{13},\tfrac{8+15i}{17},\tfrac{7+24i}{25}\}$).
That the constants are forced when $\alpha\beta\ne0$: $|g|^2=\Omega^2(A-2R)$, $|K|^2=A+2R$ with $A=|\alpha|^2+|\beta|^2$,
$R=\operatorname{Re}(\alpha\bar\beta e^{2i\Omega s})$; $1,\cos2\Omega s,\sin2\Omega s$ are independent, which gives
$\omega_G=0$, $(4-\omega_F)\Omega^2=\pm(5h_F-h_{FF})$ with both signs, hence both sides vanish. $\square$

*Independent validation of the computer algebra.* (i) `code/test_helical.py`: the series for $F,G,H$ through degree 3
produced by the same code agree with the exact helical field $\chi=z+\epsilon I_1(kr)\sin(\phi-kz)$ to $2\cdot10^{-9}$
(all 27 coefficients; this tests every $s$-derivative term, since in the Bishop frame the data rotate).
(ii) `code/test_level4.py`: for that field the level-3 and level-4 equations hold with residual $2\cdot10^{-16}$
(8 real equations, 4 fitted constants). (iii) `code/check_complex_solution.py`: the explicit solution of Theorem 2
satisfies levels 2–4 exactly and returns $h_{FF}=\tfrac32$, the value computed by hand in Section 3.

**Proposition 5.1 (level 4; computed, not displayed).** With $C$ eliminated, the $\bar\zeta^2$-coefficient of
$W_2-w(F,G)_2$ is $-24i\bar K^2O+\dots$ and determines the octupole $O$. The remaining level-4 conditions are
the real equation $w_{11}=0$ (the $\zeta\bar\zeta$-coefficient of the $W$-equation; 126 monomials, third order in $Q$,
containing third derivatives only through $\operatorname{Im}(\bar QQ''')$) and the complex equations $e_{03}=0$, $e_{12}=0$
(the $\bar\zeta^3$- and $\zeta\bar\zeta^2$-coefficients of $H-h(F,G)$; 363 and 331 monomials, fourth order in $Q$).
They are produced by `code/level4.py` (0.3 s). At Killing data they are 5 real linear equations of rank 2 for the 4
new constants (exact, `code/rigidity_cert.py`), in agreement with the count "$n-2$ new real conditions at level $n$".

**Remark 5.2 (structure of all levels).** Every condition says that a Taylor coefficient of $h$ or $\log w$, computed in
the invariant coordinates $(F,G)$ from the multipoles at the point $s$, does not depend on $s$. At level 3 the single
condition is "$h_{FF}$ is constant" ($\mathcal C_3$ is affine in $h_{FF}$ with coefficient $-|K|^4$). By
Proposition 2.2 the other components of the $H$-equation of each order follow from the $W$-equations of that order;
this was verified at level 3 (item 2) and is consistent with the ranks found at level 4.

**What Theorem 4 excludes.** No argument that uses the field only through second order in the distance from the
axis (first and second order of Garren–Boozer) can prove (N) or force $\mathbf u$ to be Killing, even locally near a Killing
solution: there the solution set is infinite dimensional. The first possible rigidity is at third order (level 4).
It does hold there, near the Killing solutions of Theorem 5.

**Theorem 6 (quadrupole-free axes; proved by hand from the level-3 and level-4 polynomials).** Let $(\mathbf B,\mathbf u)$ be an
elliptic QS germ whose potential has no quadrupole on the axis: $Q\equiv0$ on an arc, i.e. the Hessian of $\chi$
restricted to the normal planes of the axis vanishes there. Then $\mathbf u$ is a Killing field and the axis is a circular
helix with torsion $\pm\sqrt{-h_F}$ (units $b=1$). In particular **(N) and (N$_\sigma$) hold for pairs with $Q\equiv0$**.

*Proof.* (L2) gives $K'=g$, $g'=h_FK=-\Omega^2K$, so $K=\alpha e^{i\Omega s}+\beta e^{-i\Omega s}$, $|\alpha|\ne|\beta|$ because
$w_0=4\Omega(|\alpha|^2-|\beta|^2)\neq0$. If $\alpha\beta=0$, then $\kappa=|K|$ and $\tau=\pm\Omega$ are constant and $\tilde Q=0$:
$\mathbf u$ is Killing by Lemma 6.1(ii). Suppose $\alpha\beta\ne0$. By Theorem 4.3, $\omega_F=4$, $\omega_G=0$, $h_{FF}=5h_F$. For
these values and $Q\equiv0$ the level-4 polynomials reduce to (exact identities, `code/theorem4_check.py`, part 5)
$$w_{11}=-\tfrac{w_0}{2}\big[(8+2\ell_{FF})|K|^2+h_F+2\ell_{GG}|g|^2+2\ell_{FG}(|K|^2)'\big],$$
and, when $\ell_{FG}=0$ and $\ell_{FF}=-4-h_F\ell_{GG}$,
$$8\bar K\,e_{12}=(44h_F-4h_{FFF})|K|^4-(K\bar g-\bar Kg)^2=(44h_F-4h_{FFF})|K|^4+\tfrac14w_0^2 .$$
With $|K|^2=A+2R$, $|g|^2=\Omega^2(A-2R)$, $(|K|^2)'=2R'$, where $A=|\alpha|^2+|\beta|^2$ and
$R=\operatorname{Re}(\alpha\bar\beta e^{2i\Omega s})$, and since $1,R,R'$ are linearly independent functions, $w_{11}=0$ forces
$\ell_{FG}=0$ and $8+2\ell_{FF}=2\Omega^2\ell_{GG}=-2h_F\ell_{GG}$. Then $e_{12}=0$ says that $|K|^4$ is constant, which
contradicts $\alpha\beta\ne0$. $\square$

(Theorem 6 covers the degenerate Killing jets of Theorem 5(c)(i) inside the class $Q\equiv0$. At a Killing jet with
$Q=0$ the two-mode direction $\delta K=\delta\beta\,e^{-i\Omega s}$ satisfies the linearised level 3 only if $\omega_F=4$, $\omega_G=0$:
$\delta\mathcal C_3=|\alpha|^2\Omega^2[-4(4-\omega_F)R+2\omega_GR']$ with $R=\operatorname{Re}(\alpha\overline{\delta\beta}e^{2i\Omega s})$.)

---

## 6. Theorem 5: third order in the distance (level 4) is rigid near the Killing solutions

### 6.1 Killing germs

**Lemma 6.1.** (i) If $(\mathbf B,\mathbf u)$ is a QS germ ($b=1$) with $\mathbf u$ Killing, then $\kappa=\kappa_0$, $\tau=\tau_0$ and all
Frenet multipoles $\tilde c_n$ are constant; in a Bishop frame
$$K=\kappa_0e^{i(\tau_0s+\theta)},\quad c_n=\tilde c_ne^{in(\tau_0s+\theta)},\quad g=i\tau_0K+2\bar KQ,\quad
h_F=4|Q|^2-\tau_0^2,\quad w_0=4\kappa_0^2(\tau_0+2\operatorname{Im}\tilde Q).$$
(ii) Conversely, if $\kappa,\tau,\tilde Q$ of a QS germ are constant on an arc, then $\mathbf u$ is a Killing field.
(iii) For all $\kappa_0>0$, $\tau_0\in\mathbb R$, $\tilde Q,\tilde C,\tilde O\in\mathbb C$ with $\tau_0+2\operatorname{Im}\tilde Q\ne0$
there is a QS germ with $\mathbf u$ Killing and these values of $\kappa,\tau,\tilde c_2,\tilde c_3,\tilde c_4$.

*Proof.* (i) $\mathbf u=T$ on $\Gamma_0$, so $\Gamma_0$ is an orbit of the one-parameter group $\Phi_t$ of rigid motions generated by
$\mathbf u$: $\kappa,\tau$ are constant and $\Phi_t$ maps Frenet frames to Frenet frames, i.e. it is $s\mapsto s+t$ in Frenet
coordinates $(s,x_1,x_2)$. $\mathbf u(\chi)=1$ gives $\chi\circ\Phi_t=\chi+t$, so the expansion of $\chi-s$ in $(x_1,x_2)$ has
constant coefficients. Then $K'=i\tau_0K$, $g'=i\tau_0g$, and (L2) gives
$h_FK=i\tau_0(i\tau_0K+2\bar KQ)+2(-i\tau_0\bar K+2K\bar Q)Q=(4|Q|^2-\tau_0^2)K$; $\bar Kg=\kappa_0^2(i\tau_0+2\tilde Q)$.

(ii) By Lemma 4.2 and induction on $n$, $c_n=\tilde c_ne^{in\Theta}$ with $\tilde c_n$ constant on the arc for all $n$: the
formula for $c_n$ has weight $n$, and functions of the form $\text{const}\cdot e^{ik\Theta}$ with $\Theta'=\tau_0$ constant are
stable under products, conjugation and $d/ds$. So in Frenet coordinates $\chi=s+f(x_1,x_2)$, hence
$\chi\circ\Phi_t=\chi+t$ for the screw motions (rotations if $\tau_0=0$) $\Phi_t$ along the helix through the arc. Their
generator $\mathcal Z$ is a Killing field with $\mathcal Z(\chi)=1$; so $\operatorname{div}\mathcal Z=0$, $[\mathcal Z,\mathbf B]=0$,
$\mathcal Z\cdot\mathbf B=1$, $\mathcal Z(F)=\mathcal Z(G)=0$, and $\mathcal Z=\mathbf u$ because $W\ne0$.

(iii) In Frenet coordinates along a helix with curvature $\kappa_0$ and torsion $\tau_0$, the equation $\Delta(s+f(x_1,x_2))=0$
is a linear second-order equation for $f$ with analytic coefficients, elliptic near $x=0$ (principal symbol
$h|\xi|^2+\tau_0^2h^{-1}(x_2\xi_1-x_1\xi_2)^2$, $h=1-\kappa_0x_1$). By Cauchy–Kovalevskaya there is an analytic solution with
arbitrary polynomial Cauchy data $f(x_1,0)$, $\partial_{x_2}f(x_1,0)$. By Lemma 4.1 the degree-$n$ part of $f$ is
$\tilde P_n+\operatorname{Re}(\tilde c_n(x_1-ix_2)^n)$ with $\tilde P_n$ determined by lower degrees, so the coefficients of
$x_1^n$ in $f(x_1,0)$ and of $x_1^{n-1}$ in $\partial_{x_2}f(x_1,0)$ are $\operatorname{Re}\tilde c_n$ and
$n\operatorname{Im}\tilde c_n$ plus known terms: every $(\tilde c_2,\tilde c_3,\tilde c_4)$ is attained, with $f=O(|x|^2)$. Then
$\chi=s+f$, $\mathbf B=\nabla\chi$, $\mathbf u=\partial_s$ (the screw field) satisfy items 1–2, $\mathbf B=T=\mathbf u$ on the axis,
and $W=w_0\ne0$ there. $\square$

### 6.2 The theorem

*Jet space.* $J_m=\{(K,g,Q_0,\dots,Q_m;\ h_F,h_{FF},\omega_F,\omega_G,h_{FFF},\ell_{FF},\ell_{FG},\ell_{GG})\}
=\mathbb C^*\times\mathbb C^{m+2}\times\mathbb R^8$, of real dimension $2m+14$. For a QS germ, an axis point $s$ and a
Bishop frame, $j_m(s)\in J_m$ is the point $(K,g,Q,Q',\dots,Q^{(m)})(s)$ together with the eight constants of the germ; it is
a rational function of the $(m+2)$-jet of $\chi$ (the $(m+1)$-jet of $\mathbf B$) at the axis point, regular where
$\kappa\ne0$, $W\ne0$. Let $D$ be the total derivative on functions on $J_m$:
$DK=g-2\bar KQ_0$, $Dg=h_FK-2\bar gQ_0$, $DQ_j=Q_{j+1}$, so that $(D\phi)(j(s))=\tfrac{d}{ds}\phi(j(s))$ along every germ.
$$\mathcal F_m=\{D^j\mathcal C_3\ (j\le m-2),\quad D^jw_{11}\ (j\le m-3),\quad D^je_{03},\ D^je_{12}\ (j\le m-4)\}$$
is a set of $6m-15$ real functions on $J_m$ ($e_{03},e_{12}$ count twice); $Z_m$ is its zero set. By Theorem 4 and
Proposition 5.1, $j_m(s)\in Z_m$ for every QS germ. $\mathcal K_m\subset Z_m$ denotes the set of jets of QS germs with
Killing $\mathbf u$ (Lemma 6.1).

**Theorem 5.** (a) Let $p_0\in J_{11}$ be the Killing jet with
$$K=1,\ \tau_0=1,\ Q_j=(2i)^j\tfrac{1+2i}{10},\ g=\tfrac{1+7i}5,\ h_F=-\tfrac45,\ h_{FF}=-\tfrac{616}{125},\ \omega_F=\tfrac3{10},\
\omega_G=-\tfrac15,\ h_{FFF}=\tfrac{1424911}{21875},\ \ell_{FF}=-\tfrac{11241}{700},\ \ell_{FG}=\tfrac25,\ \ell_{GG}=\tfrac12$$
(an elliptic helical axis; $W|_{\Gamma}=\tfrac{28}5$). The differential of $\mathcal F_{11}$ at $p_0$ has rank
$27=\dim J_{11}-9$, and $\mathcal K_{11}$ is a 9-dimensional submanifold near $p_0$.
The same holds at three further Killing jets: a second elliptic helix, a helix with hyperbolic axis, and an
axisymmetric datum ($\tau_0=0$, $K=1$, $Q=\tfrac{1+2i}{10}$, $h_F=\tfrac15$: a circle that is a hyperbolic axis).

(b) Call a Killing jet $p\in\mathcal K_{11}$ *nondegenerate* if the two properties in (a) hold at $p$. Then there is a
neighbourhood $U$ of $p$ in $J_{11}$ such that $Z_{11}\cap U=\mathcal K_{11}\cap U$, and
**every QS germ with $j_{11}(s_0)\in U$ for some axis point $s_0$ and some frame has $\mathbf u$ Killing**
(it is helically symmetric or axisymmetric).

(c) The nondegenerate Killing jets form an open subset of $\mathcal K_{11}$. It is not all of $\mathcal K_{11}$:
(i) at the Killing jet with $K=1,\tau_0=1,Q=0$ the differential of $\mathcal F_m$ has rank $\dim J_m-11$ for
$m=11,12,14,16,18$. Here the two extra kernel directions are $\partial_{Q_m},\partial_{\bar Q_m}$, the top jet
(`code/q0_kernel.py`, $m=11,12,14$): the top jet enters every prolonged constraint with a coefficient that vanishes
with $Q_0$ (for $D^{m-2}\mathcal C_3$ it is $8|K|^2\bar Q_0$), i.e. the ODEs (I)–(III) of Section 7 are singular at $Q=0$.
The image of $\ker d\mathcal F_{m+1}$ in $TJ_m$ is the 9-dimensional Killing tangent space, so there is no genuine
first-order deformation; but the argument of (b) does not apply there; (ii) **at stellarator-symmetric Killing jets the rank is
$\dim J_m-10$** (one extra infinitesimal deformation, itself stellarator-symmetric; Section 7b, T4; proved for all
symmetric elliptic Killing jets with $Q\ne0$ in Lemma 7.2; second-order analysis in Theorem 7). In 12
further random rational Killing jets (`code/rigidity_random.py`) the rank was $\dim-9$ every time.

*Proof.* (a) Exact computation over $\mathbb Q(i)$, `code/rigidity_cert.py` (2 s). It checks: the four polynomials are
homogeneous for the weights (0, 0, 3, 1), so that they and all $D^j$ of them vanish along the helical solution through
$p_0$; $\mathcal C_3=w_{11}=e_{03}=e_{12}=0$ and (L2) hold exactly at $p_0$; the Jacobian matrix
($51\times36$ over $\mathbb C$, with $K,\bar K,\dots$ as independent variables, which has the same rank as the real
Jacobian) has rank 27; its kernel contains the nine tangent directions of the Killing family. The Jacobian is computed
as follows: a tangent vector is a variation of $K(s_0),g(s_0)$, of the Taylor polynomial of $Q$ of degree 11 at $s_0$, and
of the constants; $\delta K(s),\delta g(s)$ are obtained from the linearised (L2) as power series; the entries are the
Taylor coefficients in $s$ of the linearised polynomials (for a family of functions,
$\tfrac{d}{d\epsilon}(D^j\phi)(j(s_0))=\tfrac{d^j}{ds^j}\delta\phi(s_0)$). The exact ranks for $m=5,\dots,13$ are
$9,12,15,18,21,24,27,29,31$, i.e. $3m-6$ for $5\le m\le 11$ and $2m+5=\dim J_m-9$ for $m\ge11$. For $5\le m\le10$
the same ranks were obtained independently from the symbolically prolonged polynomials $D^j\phi$, evaluated in
floating point (`code/rigid_jet_probe.py`, `code/rigid_jet_probe2.py`).

$\mathcal K_{11}$ near $p_0$: by Lemma 6.1 the Killing jets are the points with $g=i\tau_0K+2\bar KQ_0$,
$Q_j=(2i\tau_0)^jQ_0$, $h_F=4|Q_0|^2-\tau_0^2$ whose remaining constants are those of a Killing germ with data
$(K,\tau_0,Q_0,C_0,O_0)$. These constants satisfy the affine equations $c=\bar K^2C_0$, $\mathcal C_3=0$ (3 real equations for
$\omega_F,\omega_G,h_{FF}$) and $O=O_0$, $w_{11}=e_{03}=e_{12}=0$ (7 real equations for
$h_{FFF},\ell_{FF},\ell_{FG},\ell_{GG}$). At $p_0$ the two coefficient matrices have ranks 3 and 4 (certificate), hence also
nearby; so the constants are uniquely determined analytic functions of $(K,\tau_0,Q_0,C_0,O_0)\in\mathbb C^*\times\mathbb R\times\mathbb C^3$,
solutions exist by Lemma 6.1(iii), and $p_0$ itself is a Killing jet (its constants solve the two systems). Conversely
$(K,\tau_0,Q_0,C_0,O_0)$ are continuous functions of the jet. So $\mathcal K_{11}$ is an embedded 9-dimensional submanifold near $p_0$.

(b) Choose 27 functions in $\mathcal F_{11}$ with independent differentials at $p$. Near $p$ their common zero set $Z'$ is
a 9-dimensional submanifold, and $\mathcal K_{11}\subset Z_{11}\subset Z'$. A 9-dimensional submanifold of a 9-dimensional
manifold is open in it, so $Z'\cap U=\mathcal K_{11}\cap U=Z_{11}\cap U$ for a neighbourhood $U$, which we may take invariant
under frame rotations. Let a QS germ have $j_{11}(s_0)\in U$. For $s$ near $s_0$, $j_{11}(s)\in Z_{11}\cap U$ is a Killing
jet, with some $\tau_0(s)$; hence $K'(s)=(DK)(j(s))=i\tau_0(s)K(s)$, $K''(s)=(D^2K)(j(s))=-\tau_0(s)^2K(s)$ and
$Q'(s)=2i\tau_0(s)Q(s)$. Differentiating the first relation and comparing with the second gives $\tau_0'K=0$. So
$\tau_0$ is constant, $K=K(s_0)e^{i\tau_0(s-s_0)}$, $Q=Q(s_0)e^{2i\tau_0(s-s_0)}$: $\kappa,\tau,\tilde Q$ are constant near $s_0$, and
$\mathbf u$ is Killing by Lemma 6.1(ii) and analyticity.

(c) The rank of a differential is lower semicontinuous and is at most $\dim J_{11}-9$ on $\mathcal K_{11}$ where the latter is a
9-dimensional manifold; the ranks 3 and 4 in the proof of (a) are also stable. The degenerate example is the output of
the same program at $Q=0$ (command in Section 9). $\square$

**Corollary 5.1 (an open class for (N)).** Let $(\mathbf B_0,\mathbf u_0)$ be a helically symmetric or axisymmetric QS germ whose
axis jet is nondegenerate (for instance any germ with the jet $p_0$; it exists by Lemma 6.1(iii)). There is
$\varepsilon>0$ such that: if $(\mathbf B,\mathbf u)$ satisfies items 1–2 of the brief near a field line arc on which
$\mathbf u\parallel\mathbf B$, and at one point $x$ of that arc the 12-jet of $\mathbf B$ (normalised to $|\mathbf B(x)|=1$) is
$\varepsilon$-close to the 12-jet of $R_*\mathbf B_0$ at $x$ for some rigid motion $R$ taking an axis point of $\mathbf B_0$ to $x$,
then $\mathbf u$ is a Killing field. In particular **no pair as in (N) or (N$_\sigma$) has an axis point with this
property**: (N) holds on the open set of tubes that, at some axis point, are $C^{12}$-close to a nondegenerate
Killing germ. (For such tubes the conclusion is stronger than (N): the field is symmetric.)

*Proof.* $W\ne0$ at $x$ for small $\varepsilon$, so $(\mathbf B,\mathbf u)$ is a QS germ near $x$, and $j_{11}$ depends continuously
on the 13-jet of $\chi$. Apply Theorem 5(b); if $\mathbf u$ is Killing near $x$ it is Killing on the tube, and a pair as in (N)
with $\mathbf u$ Killing does not exist (brief; or Corollary 3.1). $\square$

**Remark 6.2 (sharpness and meaning).** (1) *Order.* By Theorem 4.3 the statement is false if only levels $\le3$
are used. Level 4 is the third order in the distance from the axis, the order at which Garren and Boozer found the
near-axis equations overdetermined; Theorem 5 turns that count into a theorem near the symmetric solutions.
(2) *Why jet order 11.* At a nondegenerate Killing jet the rank of $d\mathcal F_m$ is $3m-6$ for $5\le m\le11$: the
chains $D^j\mathcal C_3$ ($j\le m-2$), $D^jw_{11}$ ($j\le m-3$) and one real equation from $D^j(e_{03},e_{12})$ ($j\le m-4$),
cf. Proposition 7.1, for the two real unknowns in $Q$. Each new order brings two unknowns and three
equations, i.e. one new compatibility condition, until at $m=11$ only the 9-dimensional Killing family is left.
(3) *The axisymmetric case.* Axisymmetric vacuum fields have hyperbolic axes ($h_F>0$). Theorem 5 at the axisymmetric
datum says: a QS vacuum field that is $C^{12}$-close, at a point of a nondegenerate hyperbolic axis circle, to an
axisymmetric one is axisymmetric. This is a nonperturbative version, at nondegenerate X-point axes, of the statement
that exact quasisymmetry cannot be reached by deforming axisymmetry. **Caution:** up–down symmetric axisymmetric fields
are stellarator-symmetric and therefore degenerate (Section 7b, T4); the statement covers only axisymmetric fields
without that symmetry. For the symmetric ones Theorem 7(d) gives the same conclusion within the class of
stellarator-symmetric perturbations (jet order 12). For analytic families of pairs through axisymmetric fields, a
different (global) argument is given in Section 7e: Theorems 8, 8′ for the degenerate axes, and Remark (vi) there
for three sample X-point axes including an up–down symmetric one.
(4) *What it does not give.* Theorem 5 says nothing about germs whose jets stay away from the Killing family, and
by Corollary 5.1 the jets of a hypothetical pair as in (N) do stay away from $U$. It shows that the Killing solutions form
an isolated part of $Z_{11}$ near nondegenerate points; other components of $Z_{11}$ are not excluded.

---

## 7. The reduced problem

By Theorem 3(b) the level-2 data of a QS germ are an arbitrary curve $z(s)$ in the upper half plane together with
$\omega_0,h_F$ ($Q$ contains $z'$). Killing germs are exactly the constant curves (Lemma 6.1, Theorem 3(c)).
By Theorem 4 and Proposition 5.1, levels 3 and 4 are the ODEs $\mathcal C_3=w_{11}=e_{03}=e_{12}=0$.

**Proposition 7.1 (levels $\le4$ are three real ODEs; exact computer algebra, `code/reduce4.py`).** In the differential
ring of Section 5 localised at $K$ and $Q$, modulo $\mathcal C_3,D\mathcal C_3,D^2\mathcal C_3,w_{11},Dw_{11}$:
$$e_{12}=3\frac{\bar K}{K}\,e_{03},\qquad \mathcal E_4:=\bar K^3e_{03}\ \text{ is real},\qquad
\mathcal E_4=\frac{8|K|^2}{3|Q|^2}\,J^2+\mathcal E_{41}J+\mathcal E_{40}-\frac{|K|^6}{6}\,h_{FFF},\qquad J:=\operatorname{Im}(\bar QQ''),$$
where $\mathcal E_{41}$ (34 monomials) and $\mathcal E_{40}$ (766 monomials) are polynomials in $K,g,Q,Q'$, $1/K$, $1/Q$,
conjugates, and the constants $h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}$. Hence, where $Q\ne0$, levels $\le 4$ are
equivalent to (L2) and

* (I) $\mathcal C_3=0$: gives $\operatorname{Re}(\bar QQ'')=\tfrac12(|Q|^2)''-|Q'|^2$ in terms of $K,g,Q,Q'$ ("$h_{FF}$ is constant");
* (II) $w_{11}=0$: gives $\operatorname{Im}(\bar QQ''')$ in terms of $K,g,Q,Q',Q''$;
* (III) $\mathcal E_4=0$: a quadratic equation for $J=\operatorname{Im}(\bar QQ'')=\tfrac{d}{ds}\operatorname{Im}(\bar QQ')$
  ("$h_{FFF}$ is constant"). On Killing data $J=0$.

So on the 9-dimensional space $\mathcal W=\{(K,g,Q,Q',J)\}$ there is a vector field $X$ ((L2), (I) and $J$ give $K',g',Q''$;
(II) gives $J'$), depending on the 7 constants $h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}$, and a function
$\Xi_4=6|K|^{-6}(\tfrac{8|K|^2}{3|Q|^2}J^2+\mathcal E_{41}J+\mathcal E_{40})$ such that:
**the QS germs through level 4 are the integral curves of $X$ along which $\Xi_4$ is constant** ($=h_{FFF}$).
Equivalently they lie in $\{X^k\Xi_4=0,\ k\ge1\}\subset\mathcal W\times\mathbb R^7$ (dimension 16). At a nondegenerate Killing
jet seven independent conditions cut out the 9-dimensional Killing family ($16-7=9$); this matches
the rank pattern $3m-6$, $m=5,\dots,11$, of Remark 6.2(2), one new condition per jet order.

**Problem (R4).** Does $X$ have an integral curve, other than the Killing ones, along which $\Xi_4$ is constant?
In terms of the curve $z(s)$: (I) and (III) are a third-order system $z'''=\Phi(z,z',z'')$ (two branches), and (II) is then
one scalar constraint of second order.

* If (R4) has no solution with $h_F<0$, then every elliptic QS germ is Killing, and (N), (N$_\sigma$) follow from
  Corollary 3.1. (This would be local rigidity of all elliptic axes at third order in the distance.)
* Theorem 5 says that near a nondegenerate Killing solution, in $C^{11}$, there are no others; Theorem 6 says
  there are none with $Q\equiv0$.
* What is missing is a global statement about the algebraic set $\{X^k\Xi_4=0\ \forall k\}$: that it has no component
  other than the Killing family (or none containing a closed elliptic axis). Deciding it is a finite elimination
  problem in 16 variables with polynomials of $10^3$–$10^5$ terms; I did not attempt it (the brief excludes Gröbner
  computations).

So the brief's "$\mathbf u$ must be Killing" is reduced, as a *sufficient* condition, to a problem about one polynomial
vector field and one function in dimension $9+7$. I have no proof that (R4) is *equivalent* to (N): if (R4) has
non-Killing solutions, level 5 and higher (and closedness of the axis) must be used. (Added later: Propositions 7.8, 7.9
show that near a circle with small $W$ on the axis, with constants of the natural size, (R4) has formal
closed-axis solutions with elliptic axis through second order in the deviation from the circle; but these do not
survive: by Propositions 7.11–7.13 and Theorem 9 the next orders of the same expansion exclude them. So in the one
regime where I could analyse (R4) globally, it does decide (N).)

---

## 7b. The test of 22:11 (INBOX): does (R4) have non-constant solutions over $\mathbb C$?

Time box: 22:13–23:10. **Result: not decided.** No non-Killing solution of levels $\le4$ was found, and no
evidence of one, except at first order in one special class: *the stellarator-symmetric Killing solutions are not
infinitesimally rigid* (exact computation, T4 below). Status of each item is stated; nothing in T1–T3, T5 is a proof.

**Set-up.** The reduced system of Proposition 7.1 is complexified ($K,\bar K,g,\bar g,Q,\bar Q,Q',\bar Q',J$ independent
complex variables, 7 complex constants). For a point $x$ of this 16-dimensional space, $\Phi_k(x)$ is the $k$-th Taylor
coefficient in $s$ of $\Xi_4$ along the solution of the reduced ODE through $x$ (power series in $s$, floating point).
$x$ lies on a solution of levels $\le4$ iff $\Phi_k(x)=0$ for all $k\ge1$. Put $\mathcal I_N=\{\Phi_1=\dots=\Phi_N=0\}$,
of dimension $\ge16-N$. A non-Killing solution family has dimension $\ge3$ (parameter $s$, frame phase, scaling), so it
would be a component of $\mathcal I_{13}$ on which all further $\Phi_k$ vanish.
*Validation* (`code/r4_test.py`): at the Killing jet $p_0$, $\Phi_0=h_{FFF}$ to 10 digits and $|\Phi_k|\le2\cdot10^{-11}$, $k\le16$.

**T1 (walk down the chain $\mathcal I_1\supset\mathcal I_2\supset\dots$; evidence).** From 24 random complex points,
Gauss–Newton onto $\mathcal I_1$, then $\mathcal I_2$, … (`code/r4_chain.py`, `code/r4_fast.py`). Every chain reached
non-Killing points of $\mathcal I_N$ for $N$ up to between 7 and 10 (non-Killing measure $0.3$–$2$). At every such point
the next four conditions are far from zero (scaled values $0.1$–$10^2$) and the Jacobian of $(\Phi_1,\dots,\Phi_{N+4})$
has numerically full rank: the conditions are independent there and $\dim\mathcal I_N=16-N$. No chain got beyond
$N=10$ within the time box (each stage is a new ill-conditioned nonlinear solve, about 2 s per Jacobian). **The range
$N\ge13$, where the question is decided, was not reached.**

**T2 (direct solves; inconclusive).** Newton on the square system $\Phi_1=\dots=\Phi_{14}=0$ with a normalisation
excluding Killing points: 16 random complex starts, none converged. On the stellarator-symmetric slice
(`code/r4_sym.py`; 9 real unknowns, conditions $\Phi_2,\Phi_4,\dots,\Phi_{16}$): 8 random starts, none converged.

**T3 (complex Killing solutions with closed axis; exact).** At complexified Killing jets with $\tau_0=0$ (closed
axis), $Q\bar Q<0$, $h_F<0$ and generic constants the Jacobian of Theorem 5 has rank $\dim-9$
(`python3 code/rigidity_cert.py 11 cx2`, `cx3`; also `cx4` with $\tau_0\ne0$). So Theorem 5(b) holds verbatim over
$\mathbb C$ at these jets: the complex solutions with closed elliptic axis of Theorem 2 are, generically, isolated among
complex solutions of levels $\le4$.

**T4 (stellarator-symmetric Killing jets are degenerate; exact).** A Killing jet is stellarator-symmetric at its base
point iff, in the frame with $K$ real, $Q_0$ is imaginary and $\omega_G=\ell_{FG}=0$ (then $C,O$ are imaginary).
At such jets the Jacobian of $\mathcal F_m$ has rank $\dim J_m-10$, for $m=11,13,15,17,19$ (helical, elliptic),
$m=11$ (axisymmetric, hyperbolic) and $m=11,12,14$ (the complex jet of Theorem 2):
`python3 code/sym_cert.py`, `python3 code/rigidity_cert.py 11 cx`. The kernel splits under the symmetry
involution into a symmetric part of dimension **6** (the symmetric Killing directions have dimension 5) and an
antisymmetric part of dimension 4 (all Killing). If any one of the three symmetry conditions is violated at the same
base point, the rank is again $\dim-9$. Hence:

> every stellarator-symmetric Killing solution tested has exactly one first-order deformation, through level 4, that is
> not Killing; this deformation is itself stellarator-symmetric, and it exists to every jet order tested (up to 19).

In this deformation (`code/sym_extra.py`) the five symmetric constants $h_F,h_{FF},\omega_F,\ell_{FF},\ell_{GG}$ can be kept
fixed (only $h_{FFF}$ varies); $\delta Q^{(j)}$ has the Killing pattern $\delta[(2i\tau)^jQ_0]$ with real $\delta\tau$, but
$\delta g\ne\delta[i\tau K+2\bar KQ]$: to first order the quadrupole still rotates rigidly, at a rate detuned from the
rotation of the Frenet frame of the axis, and $h_F\ne4|Q|^2-\tau^2$ for the detuned rate.
*Why symmetric jets are special:* see S2 in Section 7c (the deformation is tangent to an explicit family of level-2
solutions, and parity removes half of its first-order conditions).

**T5 (does the deformation of T4 integrate? inconclusive).** Continuation from a symmetric Killing jet along the
extra direction (`code/r4_symcont.py`, `code/r4_symcont2.py`) was numerically ill-conditioned and gave no clean
$\delta^2$ scaling of the residual in either direction. The exact answer needs the second-order obstruction
(the quadratic term of the prolonged constraints on the extra kernel vector, modulo the image of the Jacobian);
this is a finite exact computation with the present code which I did not do within the time box.
*Done afterwards (Section 7d, Theorem 7):* the deformation is unobstructed at second order on 11-jets and
**obstructed at second order on 12-jets**.

**What this means for the reduction.**

1. Nothing found contradicts "all solutions of levels $\le4$ are Killing", over $\mathbb R$ or $\mathbb C$; but the test
   did not reach the decisive range, so (R4) is open, with weaker evidence than I hoped for.
2. Theorem 5 cannot be extended to all Killing solutions by linearisation: its hypothesis fails exactly on the
   stellarator-symmetric ones (and at $Q=0$). **For (N$_\sigma$) this is the relevant class.** If the deformation of T4
   is unobstructed, the symmetric class contains non-Killing germs through level 4 near every symmetric Killing germ,
   (R4) has non-constant solutions, and (N$_\sigma$) needs level 5, or the closedness of the axis together with the
   positivity discussed in Section 7c. If it is obstructed at second order, symmetric Killing germs are isolated
   after all, but only by a second-order argument. **Theorem 7 shows that the second alternative holds** (within the
   symmetric class, at the jets tested and on an open set of symmetric Killing jets): (R4) has no non-constant
   stellarator-symmetric solutions near them.
3. The up–down symmetric axisymmetric vacuum fields with an X-point axis are stellarator-symmetric, hence
   degenerate: Remark 6.2(3) applies only to axisymmetric fields without that symmetry.

---

