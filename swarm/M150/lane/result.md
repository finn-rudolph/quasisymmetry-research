# M150 result: what the literature has for the steps of the non-existence proof

**State of this file.** The run was stopped early. Groups 1 and 2 were searched in part, Group 4 was read in part and
has a hand-computed dictionary, Groups 3 and 5 were **not reached**. No statement of the brief was found false or in
contradiction with a published result. No machine computation was run; everything marked "mine" is a hand argument.

**How sources were read.** Direct downloads were blocked, so every web source was read through the fetch tool, which
returns a summary with short quotations made by a small model, not the page itself. "Statement seen" below means
seen in that form. PDFs could not be read at all. Of the attached files, only `refs/landreman_sengupta_2019_high_order.tex`
was read, and only lines 255-295 and 484-528; the Garren-Boozer PDF and the Burby-Kallinikos-MacKay source were not opened.

## 1. Table

| Statement | Verdict | Best reference | Decisive hypothesis, status |
|---|---|---|---|
| (T\*) form (b): finitely many prolongations suffice | REPLACE in principle, useless in practice | D'Alfonso, Jeronimo, Solernó, arXiv:1305.6298 (abstract only) | System over a field of constants of characteristic 0: holds. The bound on the order is doubly exponential, so it gives no usable number. |
| (T\*) by strong-minimality criteria | RELATED | Freitag, Jaoui, Moosa, arXiv:2110.08123, Thm B, Cor. 4.2(b), Thm 3.9 (statements seen) | They concern the generic type of $(V,s)$ and invariant subvarieties of $V^2$ that dominate both factors, not proper invariant subvarieties of $V$ inside a closed set $Z$. Does not apply. |
| (T\*) by finiteness of invariant hypersurfaces | RELATED | Hrushovski's theorem as stated in Moosa's survey arXiv:1911.02959, Thm 3.1 (statement seen) | Codimension one only, and needs no rational first integral; says nothing about subvarieties inside $Z$. |
| (T\*) for generic constants | RELATED, not read | Coutinho and Pereira, J. Reine Angew. Math. 594 (2006) 117-135 (citation only) | Density statements; exceptional set not explicit, so excluded by the brief. |
| (R4) form | NONE | none found | Same as (T\*): constancy of $\Xi_4,\Phi$ on $S$ is vanishing of their derivatives on $S$. |
| (P1) | not searched | none | Not reached. |
| (P2.2), irrational exponents | RELATED | Yoshida 1983 as recalled in arXiv:2603.07210; Tsygvintsev arXiv:math/0010197 Thm 2 (statements seen) | All theorems seen are for first integrals or tensor invariants of (semi-)quasi-homogeneous systems, not for invariant subvarieties. |
| (P2.1), (P2.3) | RELATED, not read | Umemura and Watanabe, Nagoya Math. J. 148 (1997) 151-198 (search summary only) | Method template (invariant principal ideals of a derivation); statements not seen. |
| (P4)(ii), exponents $-1,0,0,1,1,2,2,3,4$ | PART | Chiba, arXiv:1407.1511, Lemma 2.3, Thm 2.5 (statements seen) | $-1$ is always an exponent; $0$ is one iff the balance is not isolated; exponents are invariant under quasi-homogeneous coordinate changes. His assumptions (A1), (A2) not checked here. |
| (P3.1), (P3.2) | not searched | none | Not reached. Pointers from memory only, in Section 3.3. |
| (L2), $\mathcal C_3=0$ | PART | Landreman and Sengupta 2019 (attached source, lines 255-295, 484-528) | Published condition: $B_{20}$ independent of $\varphi$, with $B_{2c},B_{2s}$ constant. One direction argued (mine); the converse is open. |
| (L3), (L4) | PART | same | That source counts equations against unknowns at second order; what it writes for higher orders was not read. |
| (F1)-(F3), (L6) | not searched | none | Not reached. |

## 2. Recommendations, ranked

1. **Finish the Group 4 equivalence.** With the dictionary of 3.4, check whether $\mathcal C_3=0$ equals the condition
   $B_{20}'=0$ of Landreman and Sengupta. Cost: one symbolic computation (described in 3.4). This is the only place
   where a citation looks within reach.
2. **For form (b), use a stabilisation certificate, not a general bound.** If $I_k=(D^jR_i:\ j\le k)$ satisfies
   $I_{N+1}=I_N$, then $I_N$ is $D$-stable and equals $J$ (mine, one line: $D(I_N)\subseteq I_{N+1}=I_N$). Cost: a
   Gröbner computation on rows of up to 9443 terms, probably out of reach; not attempted.
3. **Cite Chiba for the Kovalevskaya exponents in (P4)(ii)**, after checking his assumptions against the balance.
4. **Do not expect Yoshida-type theorems to replace (P2.2).** Read Goriely 1996 and Llibre and Valls 2017 in full
   first; they are the only candidates found that treat Darboux polynomials rather than first integrals.
5. **Do Groups 3 and 5 from scratch.** Nothing in this file covers them.

## 3. Details

### 3.1 Group 1: the core as a whole

**Effective differential Nullstellensatz.** D'Alfonso, Jeronimo, Solernó, "Effective differential Nullstellensatz for
ordinary DAE systems with constant coefficients", arXiv:1305.6298 (abstract only; the fetched page gave no journal
reference). The abstract states: if a differential polynomial $f$ vanishes on all solutions of a system, then $f^M$
lies in the ideal generated by the derivatives of the equations of order at most $L=(n\epsilon d)^{2^{c(n\epsilon)^3}}$,
with $M=d^{n(\epsilon+L+1)}$ and $c$ a universal constant. I did not see the definitions of $n,\epsilon,d$.
Hypotheses here (mine): the system $P'=D(P)$, $R_j(P)=0$, with $t\,ti=1$, $c\,ci=1$, $d\,di=1$ added to stay
polynomial, is over $\mathbb C$ with constant coefficients, so the hypothesis holds at each fixed value of the
constants. Consequence: (b) is equivalent to a membership statement with finitely many prolongations, but $L$ is far
too large to compute with. Later bounds exist (Gustavson, Kondratieva, Ovchinnikov, arXiv:1411.1000; Ovchinnikov,
Pogudin, Vo, arXiv:1610.04022), known to me only from a search summary.

**Chains of ideals of consecutive derivatives.** Novikov and Yakovenko, "Trajectories of polynomial vector fields and
ascending chains of polynomial ideals", Ann. Inst. Fourier 49 (1999) 563-609, DOI 10.5802/aif.1683 (abstract only).
The abstract says the intersection problem is closely related to an explicit bound for the length of chains of
ideals spanned by consecutive derivatives. I did not see the bound.

**Two remarks of mine.**
- Stabilisation of the radicals at one step is not enough. For $D=d/dx$ and $R=x^2$: $DR=2x\in\sqrt{(R)}$, yet
  $D^2R=2$, so the chain reaches the unit ideal only at $k=2$.
- All constants at once: add the constants as coordinates with $D(\text{constant})=0$. An invariant irreducible
  subvariety of the enlarged space has a generic fibre defined over a field of finite transcendence degree, which
  embeds in $\mathbb C$. So (T\*) for all complex constants with $\delta h_F\neq0$ is one statement about one vector
  field, and a certificate over $\mathbb Q[\text{constants}]$ localised at $\delta h_F$ would have no exceptional set.

**Largest invariant set inside a given set.** Boreale, "Complete algorithms for algebraic strongest postconditions and
weakest preconditions in polynomial ODEs", Sci. Comput. Program. 193 (2020) 102441, arXiv:1708.05377 (abstract only):
the abstract says the algorithm can find the largest algebraic invariant included in a given set, under assumptions
I did not see. Ghorbal and Platzer's "differential radical invariants" is known to me only from a search summary.
Verdict: RELATED; these are algorithms, with the same cost problem as recommendation 2.

**Model theory.** Freitag, Jaoui, Moosa, "When any three solutions are independent", arXiv:2110.08123 (Inventiones
2022 according to a search summary). Statements seen: Theorem B and Corollary 4.2(b): if $\delta$ is trivial on $k$
and $(V^2,s^2)$ has no proper $D$-subvarieties over $k$ projecting dominantly onto each coordinate other than the
diagonal, the same holds for all $(V^m,s^m)$; Theorem 3.9: such a type is minimal and completely disintegrated.
Why it does not apply (mine): these control the generic type of $(V,s)$. (T\*) asks about every invariant
subvariety of $U$ lying in $Z$, of any dimension, and minimality of a generic type says nothing about non-generic
solutions. Applying them to a hypothetical $S$ would need knowledge of $S$.
Freitag and Moosa, arXiv:2106.02537 (abstract only): defines the degree of nonminimality. "The degree of
nonminimality is at most 2": search summary only.
Moosa, "Model theory and the DME: a survey", arXiv:1911.02959 (statements seen): Theorem 3.1 (Hrushovski; published
proof attributed there to Freitag and Moosa, Theorem 5.7 of their paper on finiteness theorems, arXiv:1606.08492):
without nonconstant rational first integrals there are finitely many invariant hypersurfaces over $k$. Codimension
one only.

**Answer to the brief's question.** Nothing found applies to $(U,D)$ with the rows at every value of the constants.
The only reduction to finitely many prolongations is the effective Nullstellensatz, with an unusable bound. Nothing
found reduces (T\*) to low dimensions or to generic constants with explicit exceptions.

### 3.2 Group 2: Painlevé-Kovalevskaya and Yoshida-type arguments

- Yoshida, Celestial Mechanics 31 (1983) 363-379 and 381-399: seen only as recalled in the introduction of Zhao, Shi,
  Li, Xu, Huang, "Necessary conditions for existence of tensor invariants for general nonlinear dynamical systems",
  arXiv:2603.07210: a weighted-homogeneous first integral of weighted degree $M$ of a similarity-invariant system
  makes $\rho=M$ a Kovalevskaya exponent.
- Tsygvintsev, arXiv:math/0010197, Theorem 2 (statement seen): for a homogeneous polynomial first integral of degree
  $M$ and exponents $\rho_1=-1,\rho_2,\dots,\rho_n$ there are non-negative integers $k_i$ with $\sum k_i\rho_i=M$,
  $\sum k_i\le M$, without Yoshida's condition on the gradient.
- arXiv:2603.07210, Definition 3.2 and Theorem 3.9 (statements seen): a system $g=g_m+\tilde g$ is
  semi-quasihomogeneous if $\tilde g$ consists of quasi-homogeneous parts of degrees all larger, or all smaller, than
  $m$; an analytic tensor invariant then forces a quasi-homogeneous tensor invariant of the truncated system and a
  resonance among the exponents. The paper states nothing on invariant manifolds or Darboux polynomials.
- Llibre and Valls, "Darboux polynomials, balances and Painlevé property", Regul. Chaotic Dyn. 22 (2017) 543-550
  (search summary only): a condition on the cofactor of a Darboux polynomial at a balance when the exponents are
  independent over $\mathbb Z$. Goriely, J. Math. Phys. 37 (1996) 1871-1893 (search summary only): relates degrees of
  first integrals to the exponents. Statements not seen.
- Demina, "The method of Puiseux series and invariant algebraic curves", arXiv:1810.01241 (search summary only):
  planar systems only.
- Chiba, "Kovalevskaya exponents and the space of initial conditions of a quasi-homogeneous vector field",
  arXiv:1407.1511 (statements seen): Lemma 2.3, Theorem 2.5 as in the table; assumption (A2) allows a perturbation
  small with respect to the weights; Theorem 2.9 gives convergence of the formal series under (A1), (A2), (S).

**Can the hypotheses hold here?** (mine, from (R2) and (R5) as stated, not checked on the files.) In the grading of
(R2) restricted to the chart, a term carrying a constant of weight $\omega$ has degree shifted by $-\omega$. $D$
contains $\delta$ (weight 3), $h_F,h_{FF}$ (2) and $\omega_G,\ell_{FG}$ ($-1$), $\ell_{GG}$ ($-2$), so if constants
of both signs occur with nonzero value, $D$ is neither positive nor negative semi-quasihomogeneous in that grading.
In the velocity grading of (R5), $D=D_v+{}$lower terms, which has the negative semi-quasihomogeneous shape, but
with weight 0 on the positions; whether Definition 3.2 and Theorem 3.9 allow zero weights I did not check. Even
then the conclusion would be about first integrals and tensor invariants, not about invariant subvarieties in $Z$.
Verdict: no theorem found excludes invariant curves or varieties of codimension above one by exponents.

### 3.3 Group 3: foliations, for (P3)

**Not reached; no search was made.** From memory only, statements not seen in this run, so not citations: Brunella's
"Birational geometry of foliations" for the Camacho-Sad and tangency formulas on surfaces; and the notion of a valued
differential field with small derivation in Aschenbrenner, van den Dries, van der Hoeven, which I believe is the
brief's "$D$-regular". Both must be verified before use.

### 3.4 Group 4: the near-axis literature against Section 3

**What the source says** (Landreman and Sengupta 2019, attached LaTeX, section "Near-axis expansion" and "Numerical
formulation"). At second order nine new functions of $\varphi$ appear ($X_{20},X_{2s},X_{2c},Y_{20},Y_{2s},Y_{2c},
Z_{20},Z_{2s},Z_{2c}$), "constrained by 10 new $\varphi$-dependent equations", so "there is a net loss of one
$\varphi$-dependent degree of freedom", attributed to Garren and Boozer. The new constants are $p_2$, $B_{20}$,
$B_{2s}$, $B_{2c}$; the global shear does not enter at this order. Their construction keeps $B_{2s},B_{2c}$ constant
and obtains $B_{20}(\varphi)$ as an output; quasisymmetry at this order is the condition that $B_{20}$ be independent
of $\varphi$. They write: "we have not proved rigorously that solutions exist in which $B_{20}$ is exactly constant".

**Dictionary of constants** (mine, by hand, not machine-checked; vacuum, $B_0=1$, $\psi=r^2/2$, orientation signs
taken positive). Put $x=r\cos\vartheta$, $y=r\sin\vartheta$, $\lambda=(\iota_0-N)/G_0$, and
$B=1+\bar\eta x+r^2(B_{20}+B_{2c}\cos2\vartheta+B_{2s}\sin2\vartheta)+O(r^3)$. In vacuum $\mathbf B=G_0\nabla\varphi$,
so on functions of $(\psi,\vartheta)$: $\mathbf B\cdot\nabla=\lambda F\,\partial_\vartheta$, and
$W=F\,(F_xG_y-F_yG_x)$. Expanding $F=B^2$, $G=\lambda F\partial_\vartheta F$, $H=\lambda F\partial_\vartheta G$:
$$
h_F=-\lambda^2,\qquad w_0=-4\bar\eta^2\lambda,\qquad \omega_F=3+\frac{3B_{2c}+B_{20}}{\bar\eta^2},\qquad
\omega_G=-\frac{3B_{2s}}{\bar\eta^2\lambda},\qquad h_{FF}=-\lambda^2\Big(\frac92+\frac{3B_{2c}-B_{20}}{\bar\eta^2}\Big).
$$
Two checks passed by hand: the $y^2$ and $xy$ coefficients of $H-h(F,G)$ vanish with $h_{GG}=\omega_F$ and
$h_{FG}=h_F\omega_G$, as (F2) requires. The map $(B_{20},B_{2c},B_{2s})\mapsto(h_{FF},\omega_F,\omega_G)$ is
invertible when $\bar\eta\lambda\neq0$. $h_F<0$ agrees with (F2), and $\omega_G=0$ iff $B_{2s}=0$.

**One direction** (mine). If $B$ is a function of $(r,\vartheta)$ up to $O(r^3)$, then $F$, $G$, $H$ are functions
of $(x,y)$ up to $O(r^3)$ and $W$ up to $O(r^2)$, since $\mathbf B\cdot\nabla$ keeps the order of the error. As
$(F-1,G)$ is a local diffeomorphism of the $(x,y)$-plane when $\bar\eta\lambda\neq0$, $(H-h(F,G))_m=0$ for $m\le2$
and $(W-w(F,G))_m=0$ for $m\le1$ with the constants above. So second-order quasisymmetry in their sense implies
level 3, hence the sextupole relation and $\mathcal C_3=0$.

**The converse is open.** Both sides are one real scalar condition on the same first-order data with three new
constants, but I have not shown that level 3 forces $B_{20},B_{2c},B_{2s}$ constant. A check would need: allow
$B_{20},B_{2c},B_{2s}$ to depend on $\varphi$, use $\mathbf B\cdot\nabla=F(G_0^{-1}\partial_\varphi+\lambda\partial_\vartheta)$,
and show that the five conditions of level 3 force the three derivatives to vanish; or translate $(K,g,Q)$ into
$(\kappa,\tau,\sigma,X_{20},Y_{20})$ and compare $\mathcal C_3$ with their two equations for $X_{20},Y_{20}$.

**Secondary question.** In the lines read, that source gives explicit equations through second order and counts
equations against unknowns. What it or Garren and Boozer write at higher orders was not read.

### 3.5 Group 5

**Not reached.** The attached Burby-Kallinikos-MacKay source was not opened.

## 4. Searches that found nothing

- "maximal invariant subvariety" / "largest invariant subvariety" of a polynomial vector field inside a variety: only
  program-verification algorithms, no theorem.
- Kovalevskaya exponents with "invariant algebraic manifold", "invariant algebraic curve", "invariant variety",
  "semi-quasihomogeneous": only first integrals and tensor invariants.
- Hrushovski and Itai, "On model complete differential fields": no statement retrieved.

## 5. Not pursued, and what I would try next

- Groups 3 and 5 entirely; (P1); the Garren-Boozer paper; Umemura, Nishioka, Nagloo and Pillay; Briot-Bouquet and
  Fuchs theory for (P3.2).
- Next: the computation of recommendation 1; then full-text reading of Goriely 1996 and Llibre and Valls 2017; then
  a search for Camacho-Sad counts on a surface with a logarithmic boundary, stating the local data needed over $t=0$.
- A note on the brief: Section 4 calls "the first seven after $\delta$" the lower constants, but in the listed order
  that would include $h_{FFF},h_{FFFF}$, which `rows/README.md` says do not occur in `A` and `D_e`. I read the lower
  constants as $h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}$, as in (L5).
