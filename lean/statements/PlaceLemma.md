# The place lemma: a derivation at a place of a differential function field (`QS.PlaceShift`, `QS.PlaceRamified`, `QS.PlaceStatic`, `QS.PlaceCurve`)

**Exact source.** Graph fact b3997828, "The place lemma: weighted leading forms at a place of a differential
function field (M152, M155)"; its text is [M152's `lemma.md`](../../swarm/M152/lemma.md) (Lemma 0 and the clauses E,
S, G, C, R, F) and [M155's `lemma_addendum.md`](../../swarm/M155/lemma_addendum.md) (the clauses T, P). Four parts are
stated here: Lemma 0 and the clauses E, S, C. The sources of these four, word for word:

Setting and definition (`lemma.md` §0):

> $S\subset U$ is irreducible and $D$-invariant with $R_0,\dots,R_7\in I(S)$, $F=\mathbb C(S)$ with the induced
> derivation $D$; $F'\supseteq F$ is a finite extension (then $D$ extends uniquely to $F'$, characteristic 0). A
> *place* is a discrete valuation $\nu$ of $F'$, trivial on $\mathbb C$, normalized $\nu(F'^\times)=\mathbb Z$, which
> is divisorial (its residue field $\kappa$ has transcendence degree $\dim S-1$ over $\mathbb C$). [...]
>
> **Definition.** $D$ has *shift $\ge k$* at $\nu$ ($k\in\mathbb Z$) if $\nu(Df)\ge\nu(f)+k$ for all
> $f\in F'^\times$. Since $\nu$ is divisorial, [...] $D=z^{k}D'$ with $D'\mathcal O\subseteq\mathcal O$ for some $k$
> (M146 Remark 2.3), and then $D$ has shift $\ge k-1$: every derivation has *some* shift.

Lemma 0 (c), (d) and the sentence after its proof:

> (c) *Transversal of order $k+1$* (M146 Sec. 1.2) $\iff$ shift $\ge k$, $\bar\partial=0$, $\phi\neq0$. [...]
> (d) *$D$-regular* ($D\mathcal O\subseteq\mathcal O$, $D\mathfrak m\subseteq\mathfrak m$) $\iff$ shift $\ge0$. [...]
>
> So every place is one of: **transversal** ($\bar\partial=0$, $\phi\neq0$ at the exact shift), **tangent**
> ($\bar\partial\ne0$ at the exact shift), and the two may be combined (both nonzero) only on surfaces.

Here $\bar\partial$ is the residue derivation (the coefficient of $Df$ at order $k$, for $f\in\mathcal O$) and $\phi$
the multiplier (the coefficient of $Dz/z$ at order $k$) of Lemma 0 (a), (b).

Clause E (`lemma.md` §1):

> **E.** Let $\nu$ be a place of $F$ with shift $\ge k$, and $\nu'$ a place of a finite extension $F'$ over $\nu$
> with ramification index $e$ (any $e\ge1$; $\nu'$ normalized). Then $D$ has shift $\ge ek$ at $\nu'$; if the shift at
> $\nu$ is exactly $k$, the shift at $\nu'$ is exactly $ek$ ($\nu'=e\nu$ on $F$). $D$-regular places stay
> $D$-regular. A transversal place of order $k+1$ stays transversal, of order $ek+1$ [...]

Clause S (`lemma.md` §2):

> **S.** Let $y_1,\dots,y_r\in F'$ with integer weights $w_i$ and $\nu(y_i)\ge-w_i$; put $\eta_i:=$ coefficient of
> $y_i$ at order $-w_i$ (possibly $0$). Let $K_0\subseteq\mathcal O$ be a subring with $\nu=0$ on $K_0\setminus0$
> [...]. For $P\in K_0[Y_1,\dots,Y_r]$ write $P=\sum_mP_m$ by weight and let $N\ge\max\{m:P_m\ne0\}$. Then
> $z^NP(y)\in\mathcal O$ and its residue is $\bar P_N(\eta)$. In particular $P(y)=0$ implies $\bar P_N(\eta)=0$.

Clause C (`lemma.md` §4):

> **C.** Let $\dim S=1$, $D\ne0$, and let $p$ be a uniformizer of a place of $F'$ (any finite extension, any
> ramification). Then $\hat F'=\mathbb C((p))$, $D=V(p)\,\frac{d}{dp}$ with $V=Dp\in\mathbb C((p))$, $\nu(V)=k+1$ for
> the transversal order $k+1$ of the place, and $F'\to\mathbb C((p))$ is an injective differential homomorphism.

(In the source $\mathcal O$, $\mathfrak m$, $z$, $\kappa$ are the valuation ring of $\nu$, its maximal ideal, a
uniformizer and the residue field; below the valuation ring is written $\mathcal O_\nu$, and $\mathcal O$ is the
chart ring.)

**The rows are not assumed (this changes what the statements say).** The source's setting has
$R_0,\dots,R_7\in I(S)$. No step of the proofs of Lemma 0, E, S and C uses the rows, and the four statements below
are made without them: for every $D$-stable prime ideal $I$ of the chart ring. So they are stronger than the source
as written, and equal to what its proofs prove. With the rows they would follow at once; and with the rows no
witness could exist at $\delta h_F\ne0$, because the theorem these lemmas serve says that there is no such $S$ with
$D\ne0$ on it.

**Two readings fixed.** (1) "Every derivation has some shift" is stated for the derivation $D$ of the setting (the
one the definition is made for), not for every derivation of $F'$. (2) "Transversal of order $k+1$" is M146's
notion; Lemma 0 (c) says it is equivalent to "shift $\ge k$, $\bar\partial=0$, $\phi\ne0$", and the statements below
use that right-hand side as the definition (in the valuation form given under Objects).

## The statements

Fix fourteen complex constants (no guard), and form the chart ring $\mathcal O$ and its derivation $D$ at these
constants. Let $I$ be a prime ideal of $\mathcal O$ that is $D$-stable, $F$ the field of fractions of
$\mathcal O/I$, and $F'$ a finite field extension of $F$. $D$ denotes also the derivation it induces on $F'$ (see
Objects). "Place" means place of $F'$ in the sense defined under Objects, unless a field is named.

**Statement 1 (Lemma 0, `QS.PlaceShift`).** Let $\nu$ be a place of $F'$.

1. There is an integer $s$ such that $D$ has shift at least $s$ at $\nu$.
2. If $D\ne0$ on $F'$, then $D$ has an exact shift $s$ at $\nu$, and at it either $\nu$ is transversal of order
   $s+1$, or there is a unit $g$ of the valuation ring with $\nu(Dg)=s$ (the residue derivation is not zero: the
   place is tangent).
3. $\nu$ is $D$-regular if and only if $D$ has shift at least $0$ at $\nu$.

**Statement 2 (clause E, `QS.PlaceRamified`).** Let $\nu$ be a place of $F$ and $\nu'$ a place of $F'$ that lies
over $\nu$ with ramification index $e\ge1$. For every integer $s$:

1. if $D$ has shift at least $s$ at $\nu$, it has shift at least $es$ at $\nu'$;
2. if $s$ is the exact shift of $D$ at $\nu$, then $es$ is the exact shift of $D$ at $\nu'$;
3. if $\nu$ is transversal of order $s+1$, then $\nu'$ is transversal of order $es+1$.

And if $\nu$ is $D$-regular, so is $\nu'$.

**Statement 3 (clause S, `QS.PlaceStatic`).** Let $\nu$ be a place of $F'$ and $z$ a uniformizer. Let
$y_1,\dots,y_r\in F'$ and integers $w_1,\dots,w_r$ with $\nu(y_i)\ge-w_i$, and let $\eta_1,\dots,\eta_r\in F'$ with
$\nu(z^{w_i}y_i-\eta_i)>0$ (representatives of the coefficients of $y_i$ at order $-w_i$). Let $K_0$ be a subring of
$F'$ with $\nu(a)=0$ for every nonzero $a\in K_0$. Let $P\in K_0[Y_1,\dots,Y_r]$, give $Y_i$ the weight $w_i$, write
$P_m$ for the part of $P$ of weight $m$, and let $N$ be an integer with $P_m=0$ for all $m>N$. Then
$$\nu\big(z^NP(y)\big)\ge0\qquad\text{and}\qquad\nu\big(z^NP(y)-P_N(\eta)\big)>0 .$$

In the words of the source: $z^NP(y)$ lies in the valuation ring and its residue is $\bar P_N$ at the residues of
the $\eta_i$. In particular, if $P(y)=0$ then $\nu(P_N(\eta))>0$.

**Statement 4 (clause C, `QS.PlaceCurve`).** Suppose in addition that $F$ has transcendence degree 1 over
$\mathbb C$ and that $I$ is moving ($D\ne0$ on $F$). Let $\nu$ be a place of $F'$ and $p$ a uniformizer. Then:

1. there is an injective ring homomorphism $\varphi:F'\to\mathbb C((X))$ into the field of formal Laurent series
   that is the identity on $\mathbb C$, sends $p$ to $X$, satisfies $\operatorname{ord}_X\varphi(f)=\nu(f)$ for all
   $f$, has dense image (for every series $g$ and every integer $n$ there is an $f\in F'$ with
   $\operatorname{ord}_X(g-\varphi(f))\ge n$), and satisfies
   $$\varphi(Df)=\varphi(Dp)\cdot\frac{d}{dX}\varphi(f)\qquad\text{for all }f\in F' ;$$
2. $\nu$ is transversal of order $s+1$ for an integer $s$ (so $\nu(Dp)=s+1$).

Part 1 says $\hat F'=\mathbb C((p))$, $D=V\,d/dp$ with $V=Dp$, and that $F'\to\mathbb C((p))$ is an injective
differential homomorphism. The sentences that follow in the source ("Hence [...] every row and every field residual
vanishes coefficient by coefficient [...]") and Lemma C1 describe how a certificate uses part 1; they are not
part of the statement.

**Not stated in Lean** (reasons in `swarm/M174/result.md`): Lemma 0 (a), (b) in their residue-field form and (c),
(e); the clauses G, R, F (used by the surface leaves only); T and P (they are about twisted jets and Puiseux
expansions with formal jets; Mathlib has no Puiseux series).

## Objects in the statement

The constants, the chart $U$, the chart ring $\mathcal O=\mathbb C[t^{\pm1},c^{\pm1},d^{\pm1},a,u,v,\eta]$ and its
$\mathbb C$-derivation $D$: [`TStar4.md`](TStar4.md), Objects in the statement. "$D$-stable", "moving", the
transcendence degree of a prime: [`TCore.md`](TCore.md), Objects in the statement. A prime ideal $I$ of $\mathcal O$
is $I(S)$ for the irreducible closed $S=V(I)\subset U$; $F=\operatorname{Frac}(\mathcal O/I)$ is the function field
$\mathbb C(S)$, and its transcendence degree over $\mathbb C$ is $\dim S$.

- **The induced derivation.** If $I$ is $D$-stable, $D$ induces a $\mathbb C$-derivation of $\mathcal O/I$, which
  extends uniquely to $F$ and to every finite (algebraic) extension $F'$ of $F$. It is the only
  $\mathbb C$-derivation $\delta$ of $F'$ with $\delta(\bar f)=\overline{Df}$ for all $f\in\mathcal O$, where
  $\bar f$ is the image of $f$ in $F'$. The statements quantify over the derivations $\delta$ of $F'$ with this
  property.
- **Valuation.** A map $\nu:F'\to\mathbb Z\cup\{\infty\}$ with $\nu(0)=\infty$, $\nu(1)=0$,
  $\nu(fg)=\nu(f)+\nu(g)$ and $\nu(f+g)\ge\min(\nu(f),\nu(g))$; on a field, $\nu(f)=\infty$ only for $f=0$. Its
  *valuation ring* is $\mathcal O_\nu=\{\nu\ge0\}$, with maximal ideal $\mathfrak m_\nu=\{\nu>0\}$, *units*
  $\{\nu=0\}$ and *residue field* $\kappa=\mathcal O_\nu/\mathfrak m_\nu$. A *uniformizer* is an element with
  $\nu=1$.
- **Place** of $F'$. A valuation $\nu$ of $F'$ that is *trivial on $\mathbb C$* ($\nu(c)=0$ for
  $c\in\mathbb C^\times$), *normalized* (some element has $\nu=1$, so $\nu(F'^\times)=\mathbb Z$) and *divisorial*:
  the residue field has transcendence degree $n-1$ over $\mathbb C$, where $n\ge1$ is the transcendence degree of
  $F'$ over $\mathbb C$. The residues of $f_1,\dots,f_r\in\mathcal O_\nu$ are algebraically independent over
  $\mathbb C$ if and only if $\nu(P(f_1,\dots,f_r))=0$ for every nonzero polynomial $P$ with complex coefficients;
  "transcendence degree $r$" means that some $r$ elements of $\mathcal O_\nu$ have this property and no $r+1$
  elements do.
- **Shift.** A map $\delta:F'\to F'$ has *shift at least $s$* at $\nu$ ($s\in\mathbb Z$) if
  $\nu(\delta f)\ge\nu(f)+s$ for all $f\in F'$. The *exact shift* is the largest such $s$: shift at least $s$, and
  not at least $s+1$.
- **Transversal of order $s+1$.** $\delta$ has shift at least $s$ at $\nu$, $\nu(\delta g)>s$ for every unit $g$
  (the residue derivation $\bar\partial$ at shift $s$ vanishes), and $\nu(\delta z)=s+1$ for every uniformizer $z$
  (the multiplier $\phi$ at shift $s$ does not vanish).
- **$D$-regular** ([the proof nodes, §5](../../statements/N_proof_nodes.md)). $\delta$ maps $\mathcal O_\nu$ into
  itself and $\mathfrak m_\nu$ into itself.
- **Lying over, ramification index.** For valuations $\nu$ of $F$ and $\nu'$ of $F'\supseteq F$: $\nu'$ *lies over
  $\nu$ with ramification index $e$* if $e\ge1$ and $\nu'(f)=e\,\nu(f)$ for all $f\in F$.
- **Weights.** With integer weights $w_i$ for the variables $Y_i$, a monomial $Y^a$ has weight $\sum_ia_iw_i$, and
  $P_m$ is the sum of the terms of $P$ of weight $m$.
- **Laurent series.** $\mathbb C((X))$ is the field of formal Laurent series $\sum_{n\ge n_0}a_nX^n$,
  $\operatorname{ord}_X$ the order (the least $n$ with $a_n\ne0$; $\infty$ for the zero series), $d/dX$ the formal
  derivative.
- **The functions $k$, $x$, $\ell$, $\sigma$, $z$** ([the proof nodes, §§4-5](../../statements/N_proof_nodes.md);
  [M158 §1](../../swarm/M158/result.md)), used by the curve statements of this lane: $k=1/t$,
  $x=a+\tfrac12\delta t$, $\ell=Dk/k=-Dt/t$, $\sigma=\delta t+2(c-d)$, $z=2(c-d)+\tfrac12\delta t$, all elements of
  $\mathcal O$.

## Witnesses

- **`QS.PlaceLemma_witness`**: the hypotheses of Statements 1 to 3 can be met, with $D\ne0$ and a place over
  $t=0$. At some constants with $\delta h_F\ne0$ the zero ideal $I=0$ (so $S=U$,
  $F=\mathbb C(t,c,d,a,u,v,\eta)$) is prime, $D$-stable and moving, $F'=F$ carries the induced derivation, and $F$
  has a place $\nu$ with $\nu(t)>0$ (the order of vanishing along $t=0$). For Statement 2 take $\nu'=\nu$, $e=1$;
  for Statement 3, $r=1$, $y_1=t$, $w_1=-1$, $K_0=\mathbb C$.
- Not stated: a witness for Statement 4. Its hypotheses ask for a $D$-invariant curve in $U$ on which $D\ne0$; none
  is recorded in the sources ([`TCurve.md`](TCurve.md), Witnesses). `QS.PlaceLemma_witness` meets all its
  hypotheses but "transcendence degree 1".
