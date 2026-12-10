# The place lemma: a derivation at a place of a differential function field (`QS.PlaceInduced`, `QS.PlaceShift`, `QS.PlaceGraded`, `QS.PlaceRamified`, `QS.PlaceStatic`, `QS.PlaceLeading`, `QS.PlaceCurve`, `QS.PlaceRegular`, `QS.PlaceTaylor`, `QS.PlaceTwisted`)

**Exact source.** Graph fact b3997828, "The place lemma: weighted leading forms at a place of a differential
function field (M152, M155)"; its text is [M152's `lemma.md`](../../swarm/M152/lemma.md) (Lemma 0 and the clauses E,
S, G, C, R, F) and [M155's `lemma_addendum.md`](../../swarm/M155/lemma_addendum.md) (the clauses T, P). Stated here:
the setting's claim that $D$ extends uniquely, Lemma 0, the clauses E, S, G, C, parts (i) to (iii) of clause R, clause F on the valuation ring, and part (i) of
clause T. Their sources, word for word:

Setting and definition (`lemma.md` §0):

> $S\subset U$ is irreducible and $D$-invariant with $R_0,\dots,R_7\in I(S)$, $F=\mathbb C(S)$ with the induced
> derivation $D$; $F'\supseteq F$ is a finite extension (then $D$ extends uniquely to $F'$, characteristic 0). A
> *place* is a discrete valuation $\nu$ of $F'$, trivial on $\mathbb C$, normalized $\nu(F'^\times)=\mathbb Z$, which
> is divisorial (its residue field $\kappa$ has transcendence degree $\dim S-1$ over $\mathbb C$). [...]
>
> **Definition.** $D$ has *shift $\ge k$* at $\nu$ ($k\in\mathbb Z$) if $\nu(Df)\ge\nu(f)+k$ for all
> $f\in F'^\times$. Since $\nu$ is divisorial, [...] $D=z^{k}D'$ with $D'\mathcal O\subseteq\mathcal O$ for some $k$
> (M146 Remark 2.3), and then $D$ has shift $\ge k-1$: every derivation has *some* shift.

Lemma 0 (a), (b):

> **Lemma 0 (graded derivation).** Let $D$ have shift $\ge k$ at $\nu$.
>
> (a) $\bar\partial:\kappa\to\kappa$, $\bar f\mapsto$ (coefficient of $Df$ at order $k$), $f\in\mathcal O$, is well
> defined and is a $\mathbb C$-derivation of $\kappa$.
>
> (b) Put $\phi:=$ coefficient of $Dz/z$ at order $k$. If $\nu(f)=n$ and $\operatorname{lc}(f)=f_0$, the coefficient of
> $Df$ at order $n+k$ is $\bar\partial f_0+n\phi f_0$.

with, from §0, "the *coefficient of $f$ at order $n$*, for $\nu(f)\ge n$, is the residue of $z^{-n}f$; the *leading
coefficient* $\operatorname{lc}(f)$ is the coefficient at order $\nu(f)$".

Lemma 0 (c), (d), (e) and the sentence after its proof:

> (c) *Transversal of order $k+1$* (M146 Sec. 1.2) $\iff$ shift $\ge k$, $\bar\partial=0$, $\phi\neq0$. [...]
>
> (d) *$D$-regular* ($D\mathcal O\subseteq\mathcal O$, $D\mathfrak m\subseteq\mathfrak m$) $\iff$ shift $\ge0$.
>
> (e) *Tangent to the flow* (M146 Remark 2.3: $D=z^kD'$, $D'(z\mathcal O)\subseteq z\mathcal O$, $D'$ inducing
> $\bar D'\ne0$ on $\kappa$) $\implies$ shift $\ge k$ with $\bar\partial=\bar D'\ne0$.
>
> [...]
>
> So every place is one of: **transversal** ($\bar\partial=0$, $\phi\neq0$ at the exact shift), **tangent**
> ($\bar\partial\ne0$ at the exact shift), and the two may be combined (both nonzero) only on surfaces.


The two notions of M146 that (c) and (e) cite ([`swarm/M146/lane/result.md`](../../swarm/M146/lane/result.md) §1.2
and Remark 2.3):

> *Definition.* $\nu$ is **transversal of order $k\in\mathbb Z$** (for $D$) if for all $f\in F^\times$
> $$\nu(Df)=\nu(f)+k-1\ \text{ if }\nu(f)\neq0,\qquad \nu(Df)\ge k\ \text{ if }\nu(f)=0.\tag{T}$$

> [...] so $D=z^kD'$ with $D'(O)\subseteq O$, $D'(O)\not\subseteq zO$. Either $D'z$ is a unit [...] or
> $D'(zO)\subseteq zO$ and $D'$ induces a nonzero derivation $\bar D$ of $\kappa$ [...]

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

Clause G (`lemma.md` §3):

> Let the coordinates satisfy $Dy_i=\Phi_i(y)$, $\Phi_i\in K_0[Y]$ with $DK_0=0$ [...], and suppose every $\Phi_i$
> has weight $\le w_i+\sigma$ [...]. Let $\Phi_i^{\rm top}$ be the part of weight $w_i+\sigma$ and
> $D_{\rm top}=\sum_i\Phi^{\rm top}_i\partial_{Y_i}$.
>
> **G.** Let $D$ have shift $\ge k$ at $\nu$, with $\bar\partial,\phi$ of Lemma 0. Then for every $i$,
> $$\bar\Phi_i^{\rm top}(\eta)=\begin{cases}0,&k>-\sigma,\\ \bar\partial\eta_i-w_i\phi\,\eta_i,&k=-\sigma,\end{cases}
> \qquad\text{and}\qquad \bar\partial\eta_i=w_i\phi\,\eta_i\ \text{ if }k<-\sigma,$$
> and for every $G\in I(S)$ and $j\ge0$: $\overline{(D_{\rm top}^jG_N)}(\eta)=0$ for $N\ge\operatorname{wt}G$
> (the top forms of all prolongations vanish at the leading data).

(with $y_i$, $w_i$, $\eta_i$, $K_0$ as in clause S).

Clause C (`lemma.md` §4):

> **C.** Let $\dim S=1$, $D\ne0$, and let $p$ be a uniformizer of a place of $F'$ (any finite extension, any
> ramification). Then $\hat F'=\mathbb C((p))$, $D=V(p)\,\frac{d}{dp}$ with $V=Dp\in\mathbb C((p))$, $\nu(V)=k+1$ for
> the transversal order $k+1$ of the place, and $F'\to\mathbb C((p))$ is an injective differential homomorphism.

Clause R, parts (i) to (iii) (`lemma.md` §5):

> Let $\nu$ be $D$-regular (shift $\ge0$) and $t\in\mathfrak m$, $t\ne0$ with $L:=Dt/t\in\mathcal O$ (for a place over
> $t=0$: $L=-\ell=2(c+d-a)-\delta t$). Let $A=K_0[T][Y_i^{(j)}]$ be the free differential algebra with
> $\partial Y_i^{(j)}=Y_i^{(j+1)}$, $\partial T=T\cdot\Lambda$ for a fixed $\Lambda\in A$, $\partial K_0=0$.
>
> **R.** (i) $t^n\mathcal O$ and $\mathfrak m^n$ are differential ideals for every $n$; $\bar\partial$ is the induced
> derivation of $\kappa=\mathcal O/\mathfrak m$.
> (ii) For $y_i\in\mathcal O$ with $\Lambda(t,y)=L$, the evaluation $\mathrm{ev}:A\to\mathcal O$,
> $T\mapsto t$, $Y_i^{(j)}\mapsto D^jy_i$, is a homomorphism of differential rings.
> (iii) Let $P\in A[T^{-1}]$ with $\mathrm{ev}(P)=0$, and write $P=\sum_{m\ge m_0}T^mP_m$ ($P_m\in K_0[Y^{(\cdot)}]$). If
> $P_{m_0},\dots,P_{m-1}$ are **zero in $A$**, then $\overline{P_m}(\bar y,\bar\partial\bar y,\dots)=0$ in $\kappa$ [...]

Clause F (`lemma.md` §6):

> **F.** Let $\nu$ be $D$-regular and $\hat{\mathcal O}$ its completion. Then
> $\mathcal T(f)=\sum_{j\ge0}\frac{v^j}{j!}D^jf$ defines an injective ring homomorphism
> $\hat{\mathcal O}\to\hat{\mathcal O}[[v]]$ with $\mathcal T\circ D=\partial_v\circ\mathcal T$; composed with any
> identification $\hat{\mathcal O}=K[[p]]$ by a coefficient field it is X78's map into $K[[p]][[v]]$.

Clause T, part (i) (`lemma_addendum.md`, Clause T):

> On $U=\{tcd\ne0\}$ put $\sigma=\delta t+2(c-d)$. [...] For functions $t,c,d,a$ on a $D$-invariant $S\subset U$ (in
> any chart) define
> $$c_{[0]}=c,\quad c_{[j+1]}=Dc_{[j]}-\sigma c_{[j]},\qquad d_{[0]}=d,\quad d_{[j+1]}=Dd_{[j]}+\sigma d_{[j]} .$$
> **T.** (i) On $S$: $u=c_{[1]}/c$, $v=d_{[1]}/d$, the true jets $r_{j+1}=Dr_j+ur_j$, $s_{j+1}=Ds_j+vs_j$ ($r_1=u$,
> $s_1=v$) are $r_j=c_{[j]}/c$, $s_j=d_{[j]}/d$, and $\eta=(r_2-s_2)/2$, $A=(r_2+s_2)/2$.

(In the source $\mathcal O$, $\mathfrak m$, $z$, $\kappa$ are the valuation ring of $\nu$, its maximal ideal, a
uniformizer and the residue field; below the valuation ring is written $\mathcal O_\nu$, and $\mathcal O$ is the
chart ring.)

**The rows are not assumed (this changes what the statements say).** The source's setting has
$R_0,\dots,R_7\in I(S)$. No step of the proofs of Lemma 0, E, S, G, C, R, F and T (i) uses the rows, and the statements
below are made without them: for every $D$-stable prime ideal $I$ of the chart ring. So they are stronger than the source
as written, and equal to what its proofs prove. With the rows they would follow at once; and with the rows no
witness could exist at $\delta h_F\ne0$, because the theorem these lemmas serve says that there is no such $S$ with
$D\ne0$ on it.

**Readings fixed.** (1) "Every derivation has some shift" is stated for the derivation $D$ of the setting (the
one the definition is made for), not for every derivation of $F'$. (2) In Lemma 0 (e), "tangent to the flow" is
read with M146's $D'(O)\subseteq O$ (without it $D'$ induces no map of $\kappa$), and "$D'$ inducing
$\bar D'\ne0$" as: $D'g\notin\mathfrak m$ for some $g\in\mathcal O$. (3) In clause G, "for every
$G\in I(S)$" is read as: for every polynomial $G\in K_0[Y]$ with $G(y)=0$ in $F'$ (a function of $I(S)$ written in
the coordinates $y$); the proof uses only $G(y)=0$. (4) In clause R the element called $t$ is any nonzero
$\tau\in\mathfrak m_\nu$ with $D\tau/\tau\in\mathcal O_\nu$ (the source's proof uses nothing else); $K_0$ is as in
clause S, with $DK_0=0$; in (iii), $P\in A[T^{-1}]$ with $P_{m_0}=\dots=P_{m-1}=0$ is $T^m(P_m+TP')$ with $P'\in A$,
and since $\mathrm{ev}(T)=\tau\ne0$ the factor $T^m$ is dropped; the conclusion is stated as "the residue of
$\mathrm{ev}(P_m)$ is $0$", which is the source's $\overline{P_m}(\bar y,\bar\partial\bar y,\dots)=0$ by (i) (the
residue of $D^jy_i$ is $\bar\partial^j\bar y_i$). (5) **Clause F is stated on the valuation ring
$\mathcal O_\nu$, not on its completion (this changes what the statement says: it is weaker).** The completion with
the extended derivation is not built here. The source's proof (the binomial Leibniz rule) is the same for every
commutative $\mathbb Q$-algebra with a derivation, so it gives the statement on $\hat{\mathcal O}$ as soon as $D$
is extended to it. The last part of F (the identification with X78's map) is not stated. (6) Clause T (i) is stated
as identities in the chart ring
$\mathcal O$, where the coordinates $u,v,\eta$ exist; they hold then on every $S$. With $A$ defined by
$Du=A+\eta-u^2$ ([the proof nodes, §4](../../statements/N_proof_nodes.md)), the formula $A=(r_2+s_2)/2$ says the
same as $\eta=(r_2-s_2)/2$ and is not stated separately.

## The statements

Fix fourteen complex constants (no guard), and form the chart ring $\mathcal O$ and its derivation $D$ at these
constants. Let $I$ be a prime ideal of $\mathcal O$ that is $D$-stable, $F$ the field of fractions of
$\mathcal O/I$, and $F'$ a finite field extension of $F$. $D$ denotes also the derivation it induces on $F'$ (see
Objects). "Place" means place of $F'$ in the sense defined under Objects, unless a field is named.

**Statement 0 (the setting, `QS.PlaceInduced`).** There is exactly one $\mathbb C$-derivation of $F'$ that induces
$D$ (in the sense defined under Objects).

**Statement 1 (Lemma 0: some shift, (d), the two kinds of places; `QS.PlaceShift`).** Let $\nu$ be a place of $F'$.

1. There is an integer $s$ such that $D$ has shift at least $s$ at $\nu$.
2. If $D\ne0$ on $F'$, then $D$ has an exact shift $s$ at $\nu$, and at it either $\nu$ is transversal of order
   $s+1$, or there is a unit $g$ of the valuation ring with $\nu(Dg)=s$ (the residue derivation is not zero: the
   place is tangent).
3. $\nu$ is $D$-regular if and only if $D$ has shift at least $0$ at $\nu$.

**Statement 1b (Lemma 0 (a), (b), (c), (e), `QS.PlaceGraded`).** Let $\nu$ be a place of $F'$ with valuation
ring $\mathcal O_\nu$, maximal ideal $\mathfrak m_\nu$, residue field $\kappa$ and residue map
$\mathcal O_\nu\to\kappa$, $g\mapsto\bar g$. Let $s$ be an integer and $z$ a uniformizer.

(a), (b) If $D$ has shift at least $s$ at $\nu$, then there are a derivation $\bar\partial:\kappa\to\kappa$
(additive, with the Leibniz rule) and an element $\phi\in\kappa$ such that

1. $\bar\partial\bar g=\overline{z^{-s}Dg}$ for every $g\in\mathcal O_\nu$;
2. $\phi=\overline{z^{-s-1}Dz}$;
3. for every $f\in F'$ with $\nu(f)=n\in\mathbb Z$, with $f_0=\overline{z^{-n}f}$:
   $\overline{z^{-n-s}Df}=\bar\partial f_0+n\,\phi f_0$.

(The elements $z^{-s}Dg$, $z^{-s-1}Dz$, $z^{-n}f$, $z^{-n-s}Df$ lie in $\mathcal O_\nu$ because the shift is at least
$s$. By 1, $\bar\partial$ vanishes on the residues of the constants, so it is $\mathbb C$-linear. A pair
$(\bar\partial,\phi)$ with the properties 1 to 3 is called *a graded derivation of $D$ at $(\nu,s,z)$*; 1 and 2
determine it.)

(c) $\nu$ is transversal of order $s+1$ for $D$ if and only if $D$ has shift at least $s$ at $\nu$ and has a graded
derivation $(\bar\partial,\phi)$ at $(\nu,s,z)$ with $\bar\partial=0$ and $\phi\ne0$.

(e) Let $D':F'\to F'$ be a map with $D=z^sD'$, $D'\mathcal O_\nu\subseteq\mathcal O_\nu$,
$D'\mathfrak m_\nu\subseteq\mathfrak m_\nu$ and $D'g\notin\mathfrak m_\nu$ for some $g\in\mathcal O_\nu$. Then $D$
has shift at least $s$ at $\nu$, and every graded derivation $(\bar\partial,\phi)$ of $D$ at $(\nu,s,z)$ has
$\bar\partial\ne0$ and $\bar\partial\bar g=\overline{D'g}$ for every $g\in\mathcal O_\nu$.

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

**Statement 3b (clause G, `QS.PlaceLeading`).** Let $\nu$ be a place of $F'$, $z$ a uniformizer, $D$ of shift at
least $s$ at $\nu$, and $(\bar\partial,\phi)$ the graded derivation of $D$ at $(\nu,s,z)$. Let $y_1,\dots,y_r\in F'$ and
integers $w_1,\dots,w_r$ with $\nu(y_i)\ge-w_i$, and put $\eta_i=\overline{z^{w_i}y_i}\in\kappa$. Let $K_0$ be a subring
of $F'$ with $\nu(a)=0$ and $Da=0$ for every nonzero $a\in K_0$; its elements have residues in $\kappa$, and for a
polynomial $Q$ over $K_0$, $\bar Q$ is the polynomial over $\kappa$ with the residues of the coefficients. Let
$\Phi_1,\dots,\Phi_r\in K_0[Y_1,\dots,Y_r]$ with $Dy_i=\Phi_i(y)$, and $\sigma$ an integer such that, with the weight
$w_i$ for $Y_i$, $\Phi_i$ has no part of weight above $w_i+\sigma$; $\Phi_i^{\rm top}$ is its part of weight
$w_i+\sigma$. Then:

1. for every $i$: if $s>-\sigma$, then $\bar\Phi_i^{\rm top}(\eta)=0$; if $s=-\sigma$, then
   $\bar\Phi_i^{\rm top}(\eta)=\bar\partial\eta_i-w_i\phi\eta_i$; if $s<-\sigma$, then $\bar\partial\eta_i=w_i\phi\eta_i$;
2. for every $G\in K_0[Y_1,\dots,Y_r]$ with $G(y)=0$, every integer $N$ such that $G$ has no part of weight above
   $N$, and every $j\ge0$: $\overline{D_{\rm top}^jG_N}(\eta)=0$, where $G_N$ is the part of $G$ of weight $N$ and
   $D_{\rm top}$ is the $K_0$-derivation of $K_0[Y]$ with $D_{\rm top}Y_i=\Phi_i^{\rm top}$.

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

**Statement 5 (clause T, part (i), `QS.PlaceTwisted`).** Fix fourteen complex constants. In the chart ring
$\mathcal O$ define, with $\sigma=\delta t+2(c-d)$,
$$r_0=1,\ r_{j+1}=Dr_j+u\,r_j;\qquad s_0=1,\ s_{j+1}=Ds_j+v\,s_j;\qquad c_{[0]}=c,\ c_{[j+1]}=Dc_{[j]}-\sigma c_{[j]};\qquad
d_{[0]}=d,\ d_{[j+1]}=Dd_{[j]}+\sigma d_{[j]} .$$
Then for every $j\ge0$: $c\,r_j=c_{[j]}$ and $d\,s_j=d_{[j]}$; and $2\eta=r_2-s_2$.

(So $r_1=u$, $s_1=v$, and the $r_j,s_j$ are the jets of [the proof nodes, §4](../../statements/N_proof_nodes.md);
$j=1$ gives $u=c_{[1]}/c$, $v=d_{[1]}/d$. This statement involves no prime ideal and no place.)

**Statement 6 (clause R, parts (i) to (iii), `QS.PlaceRegular`).** Let $\nu$ be a $D$-regular place of $F'$ and
$\tau\in F'$ nonzero with $\nu(\tau)>0$ and $\nu(D\tau)\ge\nu(\tau)$. Then:

(i) for every integer $n\ge0$, $D$ maps $\{f:\nu(f)\ge n\}$ ($=\mathfrak m_\nu^n$) into itself and
$\tau^n\mathcal O_\nu$ into itself;

(ii) let $K_0$ be a subring of $F'$ with $\nu(a)=0$ and $Da=0$ for every nonzero $a\in K_0$, let
$y_1,\dots,y_r\in\mathcal O_\nu$, let $A=K_0[T,\,Y_i^{(j)}:1\le i\le r,\ j\ge0]$ be the polynomial ring,
$\Lambda\in A$, $\partial$ the $K_0$-derivation of $A$ with $\partial T=T\Lambda$ and
$\partial Y_i^{(j)}=Y_i^{(j+1)}$, and $\mathrm{ev}:A\to F'$ the ring homomorphism that is the inclusion on $K_0$, with
$T\mapsto\tau$ and $Y_i^{(j)}\mapsto D^jy_i$. If $D\tau=\tau\,\mathrm{ev}(\Lambda)$, then $\mathrm{ev}(P)\in\mathcal O_\nu$
and $\mathrm{ev}(\partial P)=D(\mathrm{ev}P)$ for every $P\in A$;

(iii) in the setting of (ii): if $Q\in K_0[Y_i^{(j)}]$ (a polynomial free of $T$) and $P'\in A$ satisfy
$\mathrm{ev}(Q+TP')=0$, then $\nu(\mathrm{ev}Q)>0$.

(The last sentence of the source's (i), "$\bar\partial$ is the induced derivation of $\kappa$", is Statement 1b (a)
at $s=0$.)

**Statement 7 (clause F on the valuation ring, `QS.PlaceTaylor`).** Let $\nu$ be a $D$-regular place of $F'$.
Then $D^jf\in\mathcal O_\nu$ for $f\in\mathcal O_\nu$ and $j\ge0$, and
$$\mathcal T:\mathcal O_\nu\to\mathcal O_\nu[[v]],\qquad \mathcal T(f)=\sum_{j\ge0}\frac{v^j}{j!}\,D^jf,$$
is an injective ring homomorphism with $\mathcal T(Df)=\partial_v\mathcal T(f)$ for every $f\in\mathcal O_\nu$.

**Not stated in Lean** (reasons in `swarm/M174/result.md`): the graded-ring form of Lemma 0 (b) ("Equivalently
...") and the remark "M146's multiplier $\phi_0$ is $\phi$" of (c); in clause E, the formulas for $\phi'$ and for
$Dw/w$; in clause S, the sentence on Laurent variables; in clause C, everything after the first sentence (how a
certificate uses the expansion) and Lemma C1; part (iv) of clause R (a rule for certificates); clause F on the
completion; parts (ii), (iii) of T; clause P.

## Objects in the statement

The constants, the chart $U$, the chart ring $\mathcal O=\mathbb C[t^{\pm1},c^{\pm1},d^{\pm1},a,u,v,\eta]$ and its
$\mathbb C$-derivation $D$: [`TStar4.md`](TStar4.md), Objects in the statement. "$D$-stable", "moving", the
transcendence degree of a prime: [`TCore.md`](TCore.md), Objects in the statement. A prime ideal $I$ of $\mathcal O$
is $I(S)$ for the irreducible closed $S=V(I)\subset U$; $F=\operatorname{Frac}(\mathcal O/I)$ is the function field
$\mathbb C(S)$, and its transcendence degree over $\mathbb C$ is $\dim S$.

- **A derivation of $F'$ that induces $D$.** A $\mathbb C$-derivation $\delta$ of $F'$ with
  $\delta(\bar f)=\overline{Df}$ for all $f\in\mathcal O$, where $\bar f$ is the image of $f$ in $F'$. (If $I$ is
  $D$-stable, $D$ induces a $\mathbb C$-derivation of $\mathcal O/I$, which extends uniquely to $F$ and to every
  finite extension $F'$ of $F$: Statement 0 says that there is exactly one such $\delta$.) The other statements
  quantify over the derivations $\delta$ of $F'$ with this property.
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
- **Residue map.** $\mathcal O_\nu\to\kappa$, $g\mapsto\bar g$, the quotient map; for $f\in F'$ with
  $\nu(f)\ge n$ and a uniformizer $z$, the source's "coefficient of $f$ at order $n$" is $\overline{z^{-n}f}$.
- **Shift.** A map $\delta:F'\to F'$ has *shift at least $s$* at $\nu$ ($s\in\mathbb Z$) if
  $\nu(\delta f)\ge\nu(f)+s$ for all $f\in F'$. The *exact shift* is the largest such $s$: shift at least $s$, and
  not at least $s+1$.
- **Transversal of order $s+1$** (M146's (T) at the order $k=s+1$). $\nu(\delta f)=\nu(f)+s$ for every $f$ with
  $\nu(f)\ne0,\infty$, and $\nu(\delta g)>s$ for every unit $g$.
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

- **`QS.PlaceLemma_witness`**: the hypotheses of Statements 1, 1b, 2, 3 and 3b can be met, with $D\ne0$ and a
  place over $t=0$. At some constants with $\delta h_F\ne0$ the zero ideal $I=0$ (so $S=U$,
  $F=\mathbb C(t,c,d,a,u,v,\eta)$) is prime, $D$-stable and moving, $F'=F$ carries the induced derivation, and $F$
  has a place $\nu$ with $\nu(t)>0$ (the order of vanishing along $t=0$) at which $D$ has some shift. For
  Statement 2 take $\nu'=\nu$, $e=1$; for Statement 3, $r=1$, $y_1=t$, $w_1=-1$, $K_0=\mathbb C$; for Statement 3b,
  the ten functions $t^{\pm1},c^{\pm1},d^{\pm1},a,u,v,\eta$ with the weights $\mp1$ for $t^{\pm1}$ and $0$ for
  the others, $K_0=\mathbb C$ and the components of $D$ as the $\Phi_i$ (this choice is not part of the Lean
  witness).
- **`QS.PlaceLemma_witness_transversal`**: a transversal place exists (the left side of Lemma 0 (c), and the
  hypothesis "transversal" of Statement 2). At some constants with $\delta h_F\ne0$, $F=\mathbb C(U)$ has a place
  that is transversal of some order. Expected: the order of vanishing along $a=0$, of order $0$ ($s=-1$), because
  $Da=h_F-a^2-2\delta tc$ is a unit there and $D$ maps $\mathcal O$ into itself.
- **`QS.PlaceLemma_witness_regular`**: the hypotheses of Statements 6 and 7 can be met, and $D$-regular places
  (Statements 1 and 2) exist. At some constants, $F=\mathbb C(U)$ with $D\ne0$ has a $D$-regular place and a nonzero $\tau$ of
  positive valuation, and the place is tangent: some $g$ with $\nu(g)\ge0$ and $\nu(Dg)=0$ (Lemma 0 (e) with
  $D'=D$, $s=0$). Expected: at $\delta=0$, the order of vanishing along $a=a_0$ with $a_0^2=h_F$, because then
  $D(a-a_0)=-(a+a_0)(a-a_0)$; and $Dt=2t(c+d-a)$ is a unit there (its residue $2t(c+d-a_0)$ is not zero). No $D$-regular place at $\delta\ne0$ is recorded in the sources (with the rows, at
  $\delta h_F\ne0$ and over $t=0$, (P3.2) says there is none).
- **`QS.PlaceCurve_witness`**: the hypotheses of Statement 4 can be met. At some constants a prime $I$ is
  $D$-stable and moving, of transcendence degree 1, and its function field has a place. Expected (M174's referee,
  `swarm/M174/REVIEW.md` §3): at all fourteen constants zero the field is weighted homogeneous (weights $t$ $-2$;
  $c,d,a,u,v$ $1$; $\eta$ $2$), and the scaling orbit $(t,c,d,a,u,v,\eta)=(-1/(4\lambda^2),-\lambda/2,-\lambda/2,0,
  \lambda,\lambda,0)$ is invariant, lies in $U$, and has $D\ne0$; its ideal $(a,\eta,c-d,u-v,2c+u,4tu^2+1)$ is prime.
