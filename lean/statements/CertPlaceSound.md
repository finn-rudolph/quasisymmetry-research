# Soundness of the place checkers: series at a place and weighted leading forms (kinds 10 and 11)

**Exact source.** The [certificate inventory](../../rounds/R19/formalization_plan/certificates.md), kinds 10
("truncated series at a place: valuation, uniformizer, ramification, unknown coefficients, checked by substitution to
a stated order (M152 Lemma C1; congruence charts, clause R; twisted jets, clause T)") and 11 ("weighted leading forms
(static charts, clause S; `expect` against stored forms)"), and its Requirements; [plan](../../rounds/R19/formalization_plan/plan.md),
track C, item 4. The format: [M152/1](../../swarm/M152/FORMAT.md), Charts, Steps (`expect`), What the checker does not
check, Negative controls; [M155/1](../../swarm/M155/FORMAT_M155.md) §§1, 2, 4, 5. The clauses:
[M152's place lemma](../../swarm/M152/lemma.md) Lemma C1 and clauses S, C, R; [M155's addendum](../../swarm/M155/lemma_addendum.md)
clause T; in Lean, K2's statements ([PlaceLemma](PlaceLemma.md): `PlaceStatic`, `PlaceCurve`, `PlaceRegular`,
`PlaceTwisted`). The polynomial encoding is M169's ([CertSound](CertSound.md), Objects).

## Objects

**Polynomials.** A certificate polynomial is M169's list of (integer coefficient, monomial code), the code's base-256
digits being the exponents of the variables $x_0,x_1,\dots$, divided by a positive integer denominator. It *uses $n$
letters* if its codes increase strictly, its coefficients are nonzero and every code is below $256^n$. Its value at
an assignment $x$ of the letters in a field of characteristic 0 is the numerator's value divided by the denominator.

**Inverse pairs.** A list of pairs $(i,j)$ of distinct letters, no letter in two pairs, declares $x_ix_j=1$.
*Laurent normalization* cancels, in every monomial, the common power of $x_i$ and $x_j$ of each pair, and collects
equal monomials. Products formed by the checker are normalized; the value is unchanged at any assignment with
$x_ix_j=1$.

**Series data (kind 10).** A *window* is a finite list of pairs (order $i\in\mathbb Z$, coefficient polynomial) and a
*precision*: an integer $P$, or "exact". A Laurent series $f$ in a parameter $p$ *realizes* a window at $x$ if, for
every order $i$ below $P$ (every $i$ if exact), the coefficient of $p^i$ in $f$ is the sum of the listed coefficients
of order $i$ at $x$. Above the precision nothing is claimed: an unknown tail.

An *expression* is built from the inputs (series given by windows), the parameter $p$, coefficient polynomials, $-$,
$+$, $\times$, natural powers, the reciprocal (carrying a proposed expansion of it), the derivation $D$, a *cut* (an
order beyond which precision is forgotten), and the *twisted derivative* $f\mapsto (D\mp\sigma)^kf$ for an expression
$\sigma$ (clause T: $c_{[k]}=(D-\sigma)^kc$, $d_{[k]}=(D+\sigma)^kd$, $\sigma=\delta t+2(c-d)$). Its value in a
differential field is the obvious one; a cut does not change the value. A *series certificate* gives the number of
letters, the input windows, an expression for $Dp$ (without $D$), the residual expression, a first order $m$ and a
list of expected coefficients for the orders $m, m+1,\dots$.

There are two modes. In a **curve chart** (clauses C, E; M152's Laurent charts) every input has a finite precision,
$p$ is a uniformizer, the letters are complex numbers and $D=V\,d/dp$ with $V=Dp$. In a **congruence chart** (clause R)
$p$ is an element $T\ne0$ of positive valuation at a $D$-regular place, every input is exact, inverse pairs are
declared, and each letter $x_j$ has a declared derivative $Dx_j$ (a polynomial in the letters) or none; then all
expressions are exact Laurent polynomials in $T$, and $D$ acts on them by the chain rule with $DT$ and the declared
$Dx_j$.

**What the checker computes** (Lemma C1). It evaluates the expression on windows: sums have the smaller precision,
products the precision $\min(P_a+v_b,P_b+v_a)$ ($v$ a lower bound of the valuation: the first listed order, or the
precision if none), $d/dp$ lowers orders and precision by one, $D$ is $d/dp$ times the window of $Dp$ (plus, in a
congruence chart, the coefficient derivative), a cut lowers the precision. A reciprocal is never divided out: the
certificate proposes a window $b$, and the checker accepts it if the argument $a$ has a first coefficient that is a
nonzero number, at order $v$, and $ab-1$ is zero below (precision of $b$) $+\,v$ (exactly zero if $b$ is exact). A
coefficient derivative is needed for every letter on which a coefficient depends; if it is missing the check fails.
In a congruence chart a cut and an inexact reciprocal fail. Every product of monomial codes is guarded against carries.

**Weighted forms (kind 11).** Integer weights $w_0,\dots,w_{n-1}$ on $n$ letters, inverse pairs, a polynomial $P$, an
integer $N$ and a polynomial $L$. Let $\tilde P$ be the Laurent normalization of $P$. The *leading form* of a nonzero
$\tilde P$ is the sum of its terms of greatest weight. The checker accepts if $L$ is nonzero, every term of $\tilde P$
has weight at most $N$, and the terms of weight $N$ sum to $L$. In blocks: $P$ is given as a list of polynomials (its
summands), each with the part of weight $N$ of its normalization; the checker checks each block and that the parts
sum to $L$. With 24 letters in X91's order ($t,c,d,a,u,v,\eta,t^{-1},c^{-1},d^{-1}$, the 14 constants) and the pairs
$(t,t^{-1}),(c,c^{-1}),(d,d^{-1})$ this is `TStarGradings`' Laurent normalization and weighted leading form.

**Clearing in twisted jets (clause T).** Letters: X91's 24, then $Dt$, $Da$, then $J$ pairs ($J\ge2$) of jets. In the
*source* the pair $k$ is $(r_k,s_k)$, the true jets ($r_{k+1}=Dr_k+ur_k$, $r_0=1$, so $r_1=u$; the same for $s$ with
$v$). In the *result* the pair $k$ is $(c_{[k]},d_{[k]})$. A clearing gives a source $B$, powers $m,n,g\ge0$, a nonzero
rational scale $\lambda$ and a result $C$ free of $u,v,\eta,t^{-1},c^{-1},d^{-1}$. The checker substitutes
$u=c_{[1]}c^{-1}$, $v=d_{[1]}d^{-1}$, $\eta=(c_{[2]}c^{-1}-d_{[2]}d^{-1})/2$, $r_k=c_{[k]}c^{-1}$, $s_k=d_{[k]}d^{-1}$ in
$B$, multiplies by $\lambda c^md^nt^g$, normalizes, and compares with $C$.

## Statements

**Statement 1 (curve coefficients; `QS.CertCurveCoeffSound`).** Let a series certificate pass the check in a curve
chart. Let $x$ be any complex values of the letters, $V$ and the inputs any Laurent series in $\mathbb C((p))$ that
realize the input windows at $x$, with $V$ the value of the certificate's expression for $Dp$. Let $f$ be the value of
the residual with $D=V\,d/dp$. Then every coefficient of $f$ below order $m$ is zero and the coefficient at order
$m+j$ is the $j$-th expected polynomial at $x$. If moreover a field check at precision $P$ (or "exact") passes, every
coefficient of $f$ below $P$ (every coefficient) is zero.

*In use:* at a place of a curve, `PlaceCurve` embeds $F'$ into $\mathbb C((p))$ with $D=Dp\,d/dp$; the images of the
chart's functions are such series. No genericity of the letters is assumed: the conclusion holds at every value.

**Statement 2 (congruence at a regular place; `QS.CertRegularCoeffSound`).** Let $F$ be a field over $\mathbb C$ with a
place $\nu$ and a derivation $D$ for which $\nu$ is $D$-regular; $T\in F$, $T\ne0$, $\nu(T)>0$, $\nu(DT)\ge\nu(T)$. Let
$x$ assign elements of $F$ to the letters, of nonnegative valuation except for the second letter of each inverse pair,
with $x_ix_j=1$ for every pair and $Dx_j$ equal to its declared derivative at $x$. Let the inputs be the values at
$x$ and $T$ of their (exact) windows, and $DT$ the value of the expression for $Dp$. Let $f$ be the value of the
residual. If the series certificate passes in the congruence chart, with one expected coefficient $E$ at order $m$,
then $\nu(T^{-m}f-E(x))\ge\nu(T)$; in particular, if $f=0$ then $\nu(E(x))>0$ (the residue of $E(x)$ is zero). If a field
check passes (always exact here), $f=0$.

The check demands what clause R (iii) demands: every coefficient below $m$ cancels identically (as a polynomial after
Laurent normalization), and *no* coefficient of the residual, also above $m$, contains the second letter of an inverse
pair; so every coefficient lies in the valuation ring.

**Statement 3 (clearing; `QS.CertTwistClearSound`).** If a clearing passes, then at all complex constants, in the chart
ring, $C$ at the twisted jets equals $\lambda\,c^md^nt^g$ times $B$ at the true jets: $C(t,c,d,a,\text{constants},Dt,Da,
c_{[k]},d_{[k]})=\lambda c^md^nt^g\,B(t,\dots,\eta,t^{-1},\dots,Dt,Da,r_k,s_k)$, with $D$ the chart's derivation.

*In use:* by `IsInduced`, the identity maps to every place; with $B$ a row (or $D(y)-D_y$) it gives $C$ at the place's
twisted jets, which are expressions of Statement 1 (twisted derivatives of $c$ and $d$), so the residual of a
twisted-jet chart needs no division by $c$ or $d$.

**Statement 4 (leading forms; `QS.CertWeightedSound`).** If a weighted check passes, then (a) the normalization
$\tilde P$ has weighted total degree exactly $N$ and its weight-$N$ component is $L$ (as polynomials over $\mathbb Q$);
(b) at a place $\nu$ of a field over $\mathbb C$ with $\nu(z)=1$, for $y$ with $y_iy_j=1$ on the pairs, $\nu(y_i)\ge-w_i$,
and $b_i$ with $\nu(z^{w_i}y_i-b_i)>0$: $\nu(z^NP(y))\ge0$ and $\nu(z^NP(y)-L(b))>0$ (clause S: if $P(y)=0$ the
residue of $L(b)$ is zero). (c) With X91's 24 letters and pairs, `TStarGradings`' weighted leading form of $P$ is $L$.

**Statement 5 (blocks; `QS.CertWeightedBlocksSound`).** If a check in blocks passes, (a) of Statement 4 holds for the
sum of the blocks.

The zero polynomial has no greatest weight: no form is accepted for it.

## Witnesses

Data from `lean/gen/cert_place.py`, which pins every input by sha256; all checks by the kernel.
- `CertPlace_witness_static`: `static_M146_6.4_scaling.json`, residual L0 = R0_Xi (768 terms): the stored form
  $-a^3(2\lambda_{FG}+\omega_F\omega_G)$ at top weight 3 is accepted (in X91's alphabet and in 8 blocks), and so is the
  closing identity; a changed form, R0_Xi with a term $\omega_Fa^3$ of top weight added (M152's `--mutate-row`),
  top weights 2 and 4, a block sum with a changed form, $a$ as the form of
  $tt^{-1}a+a$, and the forms $1$ and $tt^{-1}-1$ for $tt^{-1}-1$ are rejected.
- `CertPlace_witness_regular`: `dreg_a5f03b8f_first.json`: the lowest coefficients of Da, Dv (order 0) and Q (order 1),
  the closing identity and the four field checks are accepted; a changed coefficient, Q read one order too high, and
  a coefficient containing $c_0^{-1}$ are rejected.
- `CertPlace_witness_curve`: `curve_ii_full.json`, $D(a)-D_a$ with $t$ cut at $p^{10}$: orders $-1$ (zero) and $0$
  (the stored $x_0^2+x_1-h_F$) are accepted; a changed coefficient, and the same request with $t$ cut at $p^1$ (order 0
  beyond the computed precision), are rejected. In the same chart the twisted derivatives $c_{[1]},c_{[2]}$ agree with
  $D$ and $\sigma$ written out to the computed precision ($p^6$, $p^5$), and with the wrong sign they do not.
- `CertPlace_witness_clearing`: `alt1_R2_sqrt_finite_W0p1.json`: R0_Xi (no clearing), R1_W12 (cleared by $t$) and
  C3 $=-cdt\,(D(u)-D_u)$ are accepted; a changed coefficient, R1_W12 without the factor $t$ and C3 without the factor
  $c$ are rejected.

## Not stated here

The hand steps of the source stay hand steps (M152/1, What the checker does not check; M155/1 §5): the chart's normal
form, ramification and normalizations, that a residual is a row of the stratum, the case split. The header rules
(genericity, M155's precision cut as a rule, aliases, coverage of field components) are not part of these checkers:
a residual is whatever expression the certificate gives, and the precision cut is a `cut` the certificate writes.
First-exponent charts (clause P, kind 12) are out of scope.
