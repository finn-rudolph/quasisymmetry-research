# Lemma 1: structure of the surface-free test (L4)

Notation: $B$ a $C^\infty$ field on an open set $\Omega\subset\mathbb R^3$ with $\operatorname{div}B=0$;
$F=|B|^2$, $G=B(F)$, $H=B(G)$, $K=B(H)$ (here $B(f)=B\cdot\nabla f$);
$T(a,b,c)=\det(\nabla a,\nabla b,\nabla c)$, $T:=T(F,G,H)$; $e:=\nabla F\times\nabla G$.
Weak quasisymmetry (RHB) near a point: a field $u$ with $\operatorname{div}u=0$, $[u,B]=0$, $u(F)=0$ and
$B\times u=\nabla\psi$, $\nabla\psi\ne0$.

**Lemma 1.**
(a) $T(F,G,K)=B(T)+(\operatorname{div}B)\,T$, so for $\operatorname{div}B=0$: $T(F,G,K)=B(T)$.
    On the set where $dF\wedge dG\ne0$, all $3\times3$ minors of the gradients of $F,G,H,K,B(K),\dots$ vanish
    iff $T=0$. The "higher determinants" add no condition there.
(b) Let $U\subset\Omega$ be open with $dF\wedge dG\ne0$ and $B\times e\ne0$ on $U$ ($G\ne0$ suffices for the
    latter, since $B(F)=G$ and $e(F)=0$). Then $T\equiv0$ on $U$ iff each point of $U$ has a neighbourhood
    carrying a weak quasisymmetry $u$ (and then $u=\lambda e$).
(c) For a vacuum field ($B=\nabla\chi$, analytic) on a connected domain: $T\equiv0$ on one open set implies
    $T\equiv0$ everywhere; weak QS on one open set of the generic stratum implies $T\equiv0$ on the domain.

**Proof.** (a) $T\,\mathrm{vol}=dF\wedge dG\wedge dH$. Apply $L_B$; $L_B$ commutes with $d$:
$L_B(dF\wedge dG\wedge dH)=dG\wedge dG\wedge dH+dF\wedge dH\wedge dH+dF\wedge dG\wedge dK=T(F,G,K)\,\mathrm{vol}$,
and $L_B(T\,\mathrm{vol})=(B(T)+T\operatorname{div}B)\,\mathrm{vol}$. Second claim: where $dF\wedge dG\ne0$ and
$T=0$, $dH=a\,dF+b\,dG$, so locally $H=h(F,G)$ (constant on the connected fibres of the submersion $(F,G)$);
then $K=h_F G+h_G H$ and inductively every $B^jF$ is a function of $(F,G)$, so every minor vanishes.
Exact check of (a) and of $T(F,H,K)=B(T(F,G,K))+\operatorname{div}B\,T(F,G,K)-T(F,G,B(K))$ for random
polynomial fields, with and without $\operatorname{div}B=0$: `check_identity.py` (residuals 0).

(b) "If": $u(F)=0$ and $[u,B]=0$ give $u(G)=B(u(F))=0$, $u(H)=0$; $u\ne0$ (as $\nabla\psi\ne0$) is a common
null vector of $dF,dG,dH$, so $T=0$.
"Only if": $i_e\mathrm{vol}=dF\wedge dG$. With $dH=a\,dF+b\,dG$:
$L_B(i_e\mathrm{vol})=dF\wedge dH=b\,i_e\mathrm{vol}$, and $L_B(i_e\mathrm{vol})=i_{[B,e]}\mathrm{vol}+(\operatorname{div}B)\,i_e\mathrm{vol}$,
so $[e,B]=\mu e$ with $\mu=-b$. Look for $u=\lambda e$, $\ell=\ln|\lambda|$:
$[u,B]=(\lambda\mu-B(\lambda))e=0\iff B(\ell)=\mu$; $\operatorname{div}u=\lambda\operatorname{div}e+e(\lambda)=0\iff e(\ell)=-\operatorname{div}e$.
The distribution $\mathrm{span}(B,e)$ has rank 2 ($B\times e\ne0$) and is involutive, and the two equations prescribe
$d\ell$ on its leaves; they are compatible iff $[e,B](\ell)=e(\mu)+B(\operatorname{div}e)$, i.e.
$e(\mu)+\mu\operatorname{div}e+B(\operatorname{div}e)=0$. This holds identically:
$\operatorname{div}[e,B]=e(\operatorname{div}B)-B(\operatorname{div}e)=-B(\operatorname{div}e)$ and
$\operatorname{div}(\mu e)=e(\mu)+\mu\operatorname{div}e$. So $\ell$ exists on each leaf (Frobenius), smoothly in
the leaf (data on a transversal). Then $\operatorname{curl}(B\times u)=B\operatorname{div}u-u\operatorname{div}B+[u,B]=0$,
so locally $B\times u=\nabla\psi$, with $\nabla\psi=\lambda B\times e\ne0$, and $u(F)=\lambda e(F)=0$. $\square$

(c) $T$ is analytic. $\square$

**Consequences.**
- Plan step 2 of the brief ("higher determinants") is void on the generic stratum: locally, weak QS of a
  divergence-free field *is* the single scalar equation $T=0$. For vacuum fields the whole local problem is
  $\Delta\chi=0$, $T(\chi)=0$ (one 4th-order equation; $T$ contains 4th derivatives of $\chi$).
  Global content (compact tori, single-valued $u$) must come from elsewhere.
- In a linearised test at a seed with $T_0\equiv0$: $\delta T(F,G,K)=B_0(\delta T)$, so the next determinant
  only adds the $B$-derivative of the first response (consistent with ORCH: 8e-6 vs 3e-6).
- Not covered: the degenerate stratum $dF\wedge dG\equiv0$ with $G\not\equiv0$ (then $G=g(F)$ locally; the test is
  empty). It is not excluded by recurrence alone: $F=\sin(\theta+a(\psi))$ with constant $\iota$ has
  $dF\wedge dG=0$, $G\ne0$.
- C7 stated the $\psi$-version of (b) (any first integral of $\dot F=G$, $\dot G=h$ is a flux function); (b) adds
  the symmetry field $u$ itself (div-free, commuting), i.e. full weak QS in the RHB sense.
