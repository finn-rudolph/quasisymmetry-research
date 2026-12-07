# The place lemma: weighted leading forms at a place of a differential function field

M152, S2-5 item 1. Notation of `statements/N_proof_nodes.md` Secs. 4-5. Everything is over $\mathbb C$, at fixed
complex constants. The lemma has one preliminary statement (Lemma 0) and six clauses: **E** (extension and
ramification), **S** (static leading forms), **G** (leading forms of the derivation), **C** (curve places: the full
recursion), **R** (D-regular places: the recursion as congruences, without a lift and without logs), **F** (the Taylor
flow, for the one leaf that uses log terms). Each leaf cites the clauses it uses (table in Sec. 8); a certificate
(`FORMAT.md`) names them in its field `lemma_clause`.

## 0. Setting and the graded derivation

$S\subset U$ is irreducible and $D$-invariant with $R_0,\dots,R_7\in I(S)$, $F=\mathbb C(S)$ with the induced
derivation $D$; $F'\supseteq F$ is a finite extension (then $D$ extends uniquely to $F'$, characteristic 0). A *place*
is a discrete valuation $\nu$ of $F'$, trivial on $\mathbb C$, normalized $\nu(F'^\times)=\mathbb Z$, which is
divisorial (its residue field $\kappa$ has transcendence degree $\dim S-1$ over $\mathbb C$). $\mathcal O,\mathfrak m$,
$z$ (a uniformizer) and $\kappa$ are its ring, ideal, uniformizer and residue field; the *coefficient of $f$ at order
$n$*, for $\nu(f)\ge n$, is the residue of $z^{-n}f$; the *leading coefficient* $\operatorname{lc}(f)$ is the coefficient
at order $\nu(f)$. All places over $t=0$ of Sec. 5 of the statements, the places of curves, and the places at infinity
of M148 (over $K_B$) are of this kind.

**Definition.** $D$ has *shift $\ge k$* at $\nu$ ($k\in\mathbb Z$) if $\nu(Df)\ge\nu(f)+k$ for all $f\in F'^\times$.
Since $\nu$ is divisorial, $\mathcal O$ is essentially of finite type, $\operatorname{Der}_{\mathbb C}(\mathcal O)$ is
finitely generated and spans $\operatorname{Der}(F')$, so $D=z^{k}D'$ with $D'\mathcal O\subseteq\mathcal O$ for some
$k$ (M146 Remark 2.3), and then $D$ has shift $\ge k-1$: every derivation has *some* shift.

**Lemma 0 (graded derivation).** Let $D$ have shift $\ge k$ at $\nu$.

(a) $\bar\partial:\kappa\to\kappa$, $\bar f\mapsto$ (coefficient of $Df$ at order $k$), $f\in\mathcal O$, is well
defined and is a $\mathbb C$-derivation of $\kappa$.

(b) Put $\phi:=$ coefficient of $Dz/z$ at order $k$. If $\nu(f)=n$ and $\operatorname{lc}(f)=f_0$, the coefficient of
$Df$ at order $n+k$ is $\bar\partial f_0+n\phi f_0$. Equivalently: on the graded ring
$\operatorname{gr}_\nu F'=\kappa[\bar z^{\pm1}]$, $\bar D(\alpha\bar z^n)=(\bar\partial\alpha+n\phi\alpha)\bar z^{n+k}$ is
a homogeneous derivation of degree $k$ and $\operatorname{in}(Df)$ is $\bar D(\operatorname{in}f)$ whenever the latter
is nonzero.

(c) *Transversal of order $k+1$* (M146 Sec. 1.2) $\iff$ shift $\ge k$, $\bar\partial=0$, $\phi\neq0$. M146's
"multiplier $\phi_0$" is $\phi$.

(d) *$D$-regular* ($D\mathcal O\subseteq\mathcal O$, $D\mathfrak m\subseteq\mathfrak m$) $\iff$ shift $\ge0$.

(e) *Tangent to the flow* (M146 Remark 2.3: $D=z^kD'$, $D'(z\mathcal O)\subseteq z\mathcal O$, $D'$ inducing
$\bar D'\ne0$ on $\kappa$) $\implies$ shift $\ge k$ with $\bar\partial=\bar D'\ne0$.

*Proof.* (a) For $f\in\mathcal O$, $\nu(Df)\ge k$; for $g\in\mathfrak m$, $\nu(Dg)\ge\nu(g)+k\ge k+1$. So the coefficient
depends only on $\bar f$; additivity and the Leibniz rule pass to residues; $D\mathbb C=0$. (b) Write $f=z^ng$, $g$ a unit
with residue $f_0$: $z^{-n-k}Df=z^{-k}Dg+n\,g\,z^{-k}Dz/z$; take residues. (c) "$\Rightarrow$": (T) gives
$\nu(Df)\ge\nu(f)+k$ for all $f$ (shift $\ge k$), $\nu(Dg)\ge k+1$ for units $g$ ($\bar\partial=0$), and
$\nu(Dz)=k+1$ ($\phi\ne0$). "$\Leftarrow$": by (b), $\operatorname{lc}$ of $Df$ is $n\phi f_0\neq0$ at order $n+k$ when
$n=\nu(f)\ne0$; for units $\nu(Df)\ge k+1$ since $\bar\partial=0$. (d) "$\Leftarrow$" is the definition at $f\in\mathcal
O$ and $f\in\mathfrak m$; "$\Rightarrow$": $Dz\in\mathfrak m=z\mathcal O$, so $Dz/z\in\mathcal O$, and for $f=z^ng$,
$Df=z^n(Dg+ngDz/z)$. (By M151, $D\mathfrak m\subseteq\mathfrak m$ alone suffices.) (e) For $f=z^ng$:
$Df=z^{k+n}(D'g+ng\,D'z/z)$ with $D'z/z\in\mathcal O$; $\bar\partial\bar g=\overline{D'g}$. $\square$

So every place is one of: **transversal** ($\bar\partial=0$, $\phi\neq0$ at the exact shift), **tangent**
($\bar\partial\ne0$ at the exact shift), and the two may be combined (both nonzero) only on surfaces. On a curve
$\kappa=\mathbb C$, $\bar\partial=0$ and every place is transversal (M146 Fact 1). $D$-regular means "shift $\ge0$",
whatever the type.

## 1. Clause E: extension and ramification (any index)

**E.** Let $\nu$ be a place of $F$ with shift $\ge k$, and $\nu'$ a place of a finite extension $F'$ over $\nu$ with
ramification index $e$ (any $e\ge1$; $\nu'$ normalized). Then $D$ has shift $\ge ek$ at $\nu'$; if the shift at $\nu$
is exactly $k$, the shift at $\nu'$ is exactly $ek$ ($\nu'=e\nu$ on $F$). $D$-regular places stay $D$-regular. A transversal
place of order $k+1$ stays transversal, of order $ek+1$: the residue derivation at $\nu'$ is $0$ (it extends
$\bar\partial=0$ to the finite extension $\kappa'/\kappa$), and $\phi'=\phi\,\bar\varepsilon^{\,-k}/e\ne0$ (as $z^k=w^{ek}\varepsilon^{-k}$) by the next formula.
For $k=0$ (order 1) the order does not change; for type (ii) the chart is already on the curve ($\nu(t)=2$, order 0).
If $w\in F'$ with $w^e=z\varepsilon$, $\varepsilon\in\mathcal O_{\nu'}^\times$, then $Dw/w=\frac1e(Dz/z+D\varepsilon/\varepsilon)$.

*Proof.* Pass to completions: $\hat F'$ is finite over $\hat F=\kappa((z))$, $\hat{\mathcal O}'=\hat{\mathcal O}[\beta][w]$
with $\hat{\mathcal O}[\beta]$ étale over $\hat{\mathcal O}$ ($\beta$ a root of a monic $g$ with $g'(\beta)$ a unit,
lifting a primitive element of the residue extension) and $w^e=z\varepsilon$ (characteristic 0: every extension is tame).
$D$ extends by continuity ($\nu(Df)\ge\nu(f)+k$). $D\beta=-g^D(\beta)/g'(\beta)$, where $g^D$ applies $D$ to the
coefficients, so $\nu(D\beta)\ge k$ in $\nu$-units, i.e. $\nu'(D\beta)\ge ek$; and $\nu'(Dw/w)\ge ek$ by the displayed
formula. For $f=\sum_{i,j}a_{ij}\beta^iw^j$ ($a_{ij}\in\hat{\mathcal O}$, $0\le j<e$) the terms with different $j$ have
different valuations mod $e$ and, for fixed $j$, $\nu'(\sum_ia_{ij}\beta^i)=e\min_i\nu(a_{ij})$; so
$\nu'(f)=\min\nu'(a_{ij}\beta^iw^j)$, and each $D(a_{ij}\beta^iw^j)$ has $\nu'\ge\nu'(a_{ij}\beta^iw^j)+ek$ by the
Leibniz rule. $\square$

In use: the leaves adjoin $t^{1/e}$ or a square root of $-4t$ (type (ii): $t=-p^2/4$), and on a curve the residue field
is $\mathbb C$, so a uniformizer can be normalized by Hensel's lemma ($p:=\sqrt{-4t}\in\mathbb C[[z]]$ when $\nu(t)=2$).
Ramification is therefore never a separate case in a certificate: it is the choice of the uniformizer in the chart.

## 2. Clause S: static leading forms

**S.** Let $y_1,\dots,y_r\in F'$ with integer weights $w_i$ and $\nu(y_i)\ge-w_i$; put $\eta_i:=$ coefficient of $y_i$
at order $-w_i$ (possibly $0$). Let $K_0\subseteq\mathcal O$ be a subring with $\nu=0$ on $K_0\setminus0$ (here
$\mathbb Q[\text{constants}]$ at fixed constants, or $\mathbb C$; in M148, $K_B$). For
$P\in K_0[Y_1,\dots,Y_r]$ write $P=\sum_mP_m$ by weight and let $N\ge\max\{m:P_m\ne0\}$. Then $z^NP(y)\in\mathcal O$
and its residue is $\bar P_N(\eta)$. In particular $P(y)=0$ implies $\bar P_N(\eta)=0$. Laurent variables are allowed:
if $\nu(y_i)=-w_i$ exactly, $y_i^{-1}$ may be used with weight $-w_i$ and value $\eta_i^{-1}$.

*Proof.* A monomial $y^a$ of weight $|a|_w\le N$ has $z^Ny^a=z^{N-|a|_w}\prod_i(z^{w_i}y_i)^{a_i}\in\mathcal O$, with residue
$\prod\eta_i^{a_i}$ if $|a|_w=N$ and $0$ otherwise. $\square$

This is M148's (L) (with $\varepsilon=z^{-1}$, after E), M146 Lemma 4.2 (first half) and Fact 2. The weights may be
negative or zero and need not be the valuations: a coordinate with $\nu(y_i)>-w_i$ simply has $\eta_i=0$, which is how
a certificate covers a whole closed cone of valuation vectors with one weight vector (the faces of a Newton polygon).

## 3. Clause G: leading forms of the derivation

Let the coordinates satisfy $Dy_i=\Phi_i(y)$, $\Phi_i\in K_0[Y]$ with $DK_0=0$ (the field of Sec. 4 of the statements,
with positions among the $y_i$), and suppose every $\Phi_i$ has weight $\le w_i+\sigma$ (for the weights (R2), (R5),
Lemma 4.1 of M146 and the positions-of-weight-0 grading of M148, $\sigma=1$). Let $\Phi_i^{\rm top}$ be the part of
weight $w_i+\sigma$ and $D_{\rm top}=\sum_i\Phi^{\rm top}_i\partial_{Y_i}$.

**G.** Let $D$ have shift $\ge k$ at $\nu$, with $\bar\partial,\phi$ of Lemma 0. Then for every $i$,
$$\bar\Phi_i^{\rm top}(\eta)=\begin{cases}0,&k>-\sigma,\\ \bar\partial\eta_i-w_i\phi\,\eta_i,&k=-\sigma,\end{cases}
\qquad\text{and}\qquad \bar\partial\eta_i=w_i\phi\,\eta_i\ \text{ if }k<-\sigma,$$
and for every $G\in I(S)$ and $j\ge0$: $\overline{(D_{\rm top}^jG_N)}(\eta)=0$ for $N\ge\operatorname{wt}G$
(the top forms of all prolongations vanish at the leading data).

*Proof.* The coefficient of $Dy_i$ at order $-w_i+k$ is $\bar\partial\eta_i-w_i\phi\eta_i$: by Lemma 0(b) if
$\nu(y_i)=-w_i$, and it is $0$ (as is the right side) if $\nu(y_i)>-w_i$, since then $\nu(Dy_i)>-w_i+k$. By S the
coefficient of $Dy_i=\Phi_i(y)$ at order $-w_i-\sigma$ is $\bar\Phi_i^{\rm top}(\eta)$. Compare at the smaller of the two
orders. For the second part, $D^jG\in I(S)$, $D^jG=\sum$ (polynomial in $y$) has weight $\le N+j\sigma$ with top part
$D_{\rm top}^jG_N$ (Leibniz), and apply S. $\square$

Cases. $k=-\sigma$ with $\bar\partial=0$ is M146's "ray solution" $F(X_0)=\mu\mathcal E(X_0)$ (Prop. C, $\mu=-\phi$
up to the sign convention of $w_i$); $k>-\sigma$ is "$\eta$ is a zero of the top vector field" ((K3), M148 Prop. 1 at
the hyperplane at infinity); $k<-\sigma$ says the leading data are eigenvectors of the graded derivation, which is the
"slow" (tangent) case of M146 Remark 2.3 and of the $D$-regular divisors with poles ($k=0$, $\sigma=1$:
$\bar\Phi^{\rm top}(\eta)=0$ is the face equation of X84, X83 and X78 5(b)).

## 4. Clause C: curve places, the full recursion

**C.** Let $\dim S=1$, $D\ne0$, and let $p$ be a uniformizer of a place of $F'$ (any finite extension, any
ramification). Then $\hat F'=\mathbb C((p))$, $D=V(p)\,\frac{d}{dp}$ with $V=Dp\in\mathbb C((p))$, $\nu(V)=k+1$ for the
transversal order $k+1$ of the place, and $F'\to\mathbb C((p))$ is an injective differential homomorphism. Hence for any
coordinates with Laurent expansions $y_i=\sum_{j\ge0}y_{i,j}p^{v_i+j}$, every row and every field residual vanishes
**coefficient by coefficient**, and the coefficient at a given order is a polynomial in finitely many $y_{i,j}$ and
coefficients of $V$ (Lemma C1). So: if the coefficient equations of finitely many orders, with the hypotheses as
inequations, generate the unit ideal in the polynomial ring of these coefficients and the constants, no such place
exists.

*Proof.* The completion of the local ring of a smooth point of a curve is $\mathbb C[[p]]$, and a continuous derivation of
$\mathbb C((p))$ killing $\mathbb C$ is $Dp\cdot d/dp$ (M146 Fact 1). The rows lie in $I(S)$, so their images vanish. $\square$

**Lemma C1 (precision).** Give each series an exact lower bound $v$ of its valuation and an absolute precision $P$
(coefficients below $P$ are known polynomials in the unknowns; beyond $P$ nothing is claimed). Then sums have precision
$\min$, products $\min(P_a+v_b,P_b+v_a)$, inverses of series with a nonzero *numerical* leading coefficient have
relative precision $P-v$, and $d/dp$ lowers $P$ and $v$ by one. All coefficients below the computed precision are exact.
(This is the bookkeeping of `check.py`, class `Ser`; it is the "truncate one order above" rule of `rules/COMMON.md`
made automatic.)

*Recursion, resonances and free parameters.* The coefficient equations at relative order $n$ are linear in the new
coefficients, with the Kovalevskaya matrix shifted by $n\phi$; at a resonance the new coefficient is free and the
equation becomes a condition. A certificate needs no special treatment of either: all coefficients are unknowns, *unit
pivots* (an equation linear in one unknown with a nonzero rational, or declared-unit monomial, coefficient) substitute
the non-resonant ones, and free parameters stay variables of the final identity.

*Normalizations.* The scale of $p$ and the value $V(0)$ are fixed by the type of the place (type (ii): $t=-p^2/4$,
$V(0)=1$ after a choice of sign, from $\ell^2/k\to-1$); they are recorded in the certificate's chart and enter the
checker as the substitution itself. The dilation of (R2) (all equations weighted homogeneous) normalizes one nonzero
coordinate to 1; the checker verifies the homogeneity before it allows the substitution.

C covers every curve leaf: [58f63063] pole types (i)-(iii), [c398917b] alternatives 1-3, [90f798f4] (places over
$x=\infty$ of a curve with $t$ constant: a curve place with $t$ a unit), and the Newton-polygon step of X89 (a place of a
plane curve branch, where only S is used).

## 5. Clause R: $D$-regular places, the recursion as congruences (no lift, no logs)

Let $\nu$ be $D$-regular (shift $\ge0$) and $t\in\mathfrak m$, $t\ne0$ with $L:=Dt/t\in\mathcal O$ (for a place over
$t=0$: $L=-\ell=2(c+d-a)-\delta t$). Let $A=K_0[T][Y_i^{(j)}]$ be the free differential algebra with
$\partial Y_i^{(j)}=Y_i^{(j+1)}$, $\partial T=T\cdot\Lambda$ for a fixed $\Lambda\in A$, $\partial K_0=0$.

**R.** (i) $t^n\mathcal O$ and $\mathfrak m^n$ are differential ideals for every $n$; $\bar\partial$ is the induced
derivation of $\kappa=\mathcal O/\mathfrak m$.
(ii) For $y_i\in\mathcal O$ with $\Lambda(t,y)=L$, the evaluation $\mathrm{ev}:A\to\mathcal O$,
$T\mapsto t$, $Y_i^{(j)}\mapsto D^jy_i$, is a homomorphism of differential rings.
(iii) Let $P\in A[T^{-1}]$ with $\mathrm{ev}(P)=0$, and write $P=\sum_{m\ge m_0}T^mP_m$ ($P_m\in K_0[Y^{(\cdot)}]$). If
$P_{m_0},\dots,P_{m-1}$ are **zero in $A$**, then $\overline{P_m}(\bar y,\bar\partial\bar y,\dots)=0$ in $\kappa$; so
$1\in(P_m\text{'s},\ \text{their }\partial\text{-prolongations},\ \text{inequations})$ in the free polynomial ring
excludes the place.
(iv) (Recursion.) If $\overline{f}=0$ for some $f=\mathrm{ev}(F)$, then $f=t\,g$ with $g\in\mathcal O$ only if
$\nu(f)\ge\nu(t)$; a certificate introduces $g$ as a new symbol only after showing $f\in t\mathcal O$ by (iii) applied to a
row that is $T\cdot$(unit)$\cdot f$ modulo $T^2$, as X78 `regular_center.md` does for $S=c+d$.

*Proof.* (i) $D(t^nf)=t^n(nLf+Df)$, and Lemma 0(d). (ii) Both sides are derivations agreeing on generators. (iii)
$0=\mathrm{ev}(P)=t^m\,\mathrm{ev}(P_m+T(\dots))$ and $\mathcal O$ is a domain, so $\mathrm{ev}(P_m)\in t\mathcal
O\subseteq\mathfrak m$; the residue of $\mathrm{ev}(Y_i^{(j)})=D^jy_i$ is $\bar\partial^j\bar y_i$ by (i). The coefficients
$P_m$ of *higher* $m$ are not equations by themselves: the decomposition of an element of $\mathcal O$ in powers of $t$
with coefficients in $\mathcal O$ is not unique. (iv) is the definition. $\square$

R is what X78 5(b) and [a5f03b8f] use ("relations without a choice of a leading-coefficient lift", "congruences mod
$t^j\mathcal O$"), and it is the $D$-regular step of [1acb4528] and of [0e11e0c0] (iii). The checker implements R with
the same series class as C: the uniformizer slot holds $T$, $D(T)=T\Lambda$, and the coefficient derivation shifts jet
symbols (`chart.kind = "congruence"`; only the lowest nonzero coefficient of a residual may be used, as (iii) demands).

## 6. Clause F: the Taylor flow (log terms)

**F.** Let $\nu$ be $D$-regular and $\hat{\mathcal O}$ its completion. Then
$\mathcal T(f)=\sum_{j\ge0}\frac{v^j}{j!}D^jf$ defines an injective ring homomorphism
$\hat{\mathcal O}\to\hat{\mathcal O}[[v]]$ with $\mathcal T\circ D=\partial_v\circ\mathcal T$; composed with any
identification $\hat{\mathcal O}=K[[p]]$ by a coefficient field it is X78's map into $K[[p]][[v]]$.

*Proof.* $D^n(fg)=\sum_j\binom njD^jfD^{n-j}g$ gives multiplicativity; $\partial_v\mathcal T(f)=\mathcal T(Df)$ termwise;
$v=0$ recovers $f$. $\square$

**Are log terms needed?** Three leaves use F (corrected 7 Dec after M153's referee, `swarm/M153/REVIEW.md`; the
first version said "only 5(a)"): [0d12eb98] 5(a) (X78 `bounded_speed_divisor.md`), [0d12eb98] 5(b) (X78
`logarithmic_unbounded.md` l. 43, on the finite cover of 5(a)'s Taylor-flow proof) and C8 (X78 `stationary_wall.md`
l. 23, 51: the Taylor flow of $E=-2D/\ell$ into $K[[v]][[p]]$, and induction on $p$-order in it). C8 is not needed in
the closure of (N): there [1acb4528] is used only through [0e11e0c0](i), at the generic prime over $t=0$ of the
$(t,x)$-projection, where the constant-centre case C8 does not arise (M153 REVIEW). In 5(a), F supplies a formal
solution $v$ of $\bar\partial v=1$ and the grading by $q=e^v$-exponents that separates the homogeneous modes of the
constant-coefficient operators in its table; in $\kappa$ alone such a primitive need not exist, and R's congruences
give the same equations but not the separation by exponents. So I keep F as a separate, short clause. It is the only
clause that a formalization needs beyond S, G, C, R, and it is elementary (the binomial Leibniz rule). Whether 5(a) can
be rewritten with R (adjoining a differential indeterminate $v$ with $\partial v=1$ to $\kappa$ and working in
$\kappa(v)$) is open; I did not try.

## 7. What each clause needs (hypotheses to check per leaf)

| Clause | Hypotheses a leaf must check | Checked by |
|---|---|---|
| E | the uniformizer and its relation to $t$ (index $e$); for curves the Hensel normalization | hand (one line), recorded in the chart |
| S | weights; $\nu(y_i)\ge-w_i$; the top weight $N$ of each row | checker computes the top forms (static charts) |
| G | $Dy_i=\Phi_i$ with $\operatorname{wt}\Phi_i\le w_i+\sigma$; the shift $k$ and which of the three cases | checker verifies the field identities in the chart |
| C | $\dim S=1$; the type of the place (valuations of the coordinates, $V(0)$) | hand (the case split), chart by checker |
| R | $D$-regularity; which elements lie in $\mathcal O$; only lowest coefficients used | hand; checker enforces (iii) |
| F | $D$-regularity | hand |

## 8. Which leaves use which clause

| Leaf | Clauses | Place |
|---|---|---|
| [58f63063] poles (i), (ii), (iii) | E, S, C | curve, $\nu(t)=1$ (i), $2$ (ii), (iii); transversal order 1 (i), 0 (ii), (iii) (brief's reading) |
| [c398917b] $h_F\ne0$: alt. 1, 2, 3 | E, C (S for the leading stage) | curve, as above; alt. 2 = type (ii), ramification 2 |
| [90f798f4] | E, S, C | curve with $t$ constant, places over $x=\infty$ |
| [0e11e0c0] (i), (iii); one-slope theorem | E, S, G (and R for the transverse layer) | surface, generic prime over $t=0$ (tame ramification), prime over $s=\infty$ |
| [1acb4528] | E, G, R | surface, $D$-regular prime over $t=0$, moving centre, any ramification |
| [0d12eb98] 5(a) | E, G, R, **F** | surface, $D$-regular prime, $c,d$ bounded |
| [0d12eb98] 5(b), C8 | E, G, R, **F** | surface, $D$-regular prime, square-root wall (C8 not needed for (N); M153 REVIEW) |
| [a5f03b8f] | E, G, R | surface, $D$-regular prime, $c,d$ bounded |
| [5d4db2d5] dominance (M148) | S (Props. 2, 3, (L)), G ($k>-\sigma$: Prop. 1's vector field at infinity) | places of the generic fibre over $K_B$ |
| [866bc8b6] step at $q$ (X89) | S | Newton polygon of a plane curve branch |

M148's Prop. 3 ("compare two rows one order below a common leading factor") is S applied to the combination
$R_a\cdot\operatorname{lc}(R_b)-R_b\cdot\operatorname{lc}(R_a)$ (a `lincomb` step of the format): the leading forms
cancel by construction and S applies to the next weight.
