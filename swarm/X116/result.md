# Cell (ii) on a formal germ

**Result.** Let $t,x,\ell,z$ denote the images of `coord .t`, `xMean k`, `ell k` and `spin k` under the map in `QS.GermCellII`. If $\delta\ne0$, $t$ has positive order, $x$ is bounded and $\ell$ has a pole, the seven field equations imply
$$
2\operatorname{ord}\ell+\operatorname{ord}t=0,\qquad
\operatorname{ord}(t\ell^2+1)>0,\qquad
\operatorname{ord}z\ge0 .
$$
This gives the frozen statement, including $x=0$, $z=0$ and $t\ell^2+1=0$. The proof also applies at $h_F=0$ and to field germs without the differential-ideal hypothesis.

**Grade.** Complete written proof submitted as **CLAIM pending independent review**. The finite polynomial identities and the cover are **exact, internally checked**. The replay checked 866 whole-cell order comparisons. It gave 16 exclusions, one cross-chart implication, one surviving cell and one empty sign branch. [Replay output](check.txt) · [Checker](check.py)

## 1. Inputs and hypotheses

The definition is frozen at SHA-256 `df932668822deb2830b6aca4207a700c78a570abe43a0e5f4554a0afb0e9065a`. The chart and field are definitional inputs. The checker compares every term of all seven components in `field.txt` with the decoded rational Lean tables, in their actual 24-symbol alphabet. It also checks the small field identities in §3. The computation uses exact polynomials over $\mathbb Q$. [Frozen statement](../../lean/QS/Statements/GermCellII.lean) · [Chart](../../lean/QS/Defs/TStarChart.lean) · [Field](../../lean/QS/Defs/TStarSystem.lean) · [Source terms](../M146/attach/rows/field.txt) · [Reconstruction](field_faces.py)

Fix $K,\psi,V,k$ from the statement. Write $\partial=V\,d/d\tau$ on $K((\tau))$. The inputs from `IsGerm` are $\psi(D k\,f)=\partial\psi(f)$ on the chart and $\operatorname{ord}t>0$. The chart inverse relations imply $t,c,d\ne0$. Scalars go to constant series because $\psi$ is a $\mathbb C$-algebra map. The polar hypothesis gives $\ell\ne0$, hence $V\ne0$ also follows from $\ell=-Vt'/t$. Only $\delta\ne0$ is used from the constant guard, in the two slope cases in §4. Neither injectivity of $\psi$ nor any vanishing of $J k$ enters. [Germ](../../lean/QS/Defs/IsGerm.lean) · [Chart functions](../../lean/QS/Defs/Places.lean)

The earlier M137 and M158 classifications of curve places are ACCEPTED background. The proof below is directly over the frozen field. It takes no transfer theorem or fan decision as input. [Curve case review](../M158/REVIEW.md) · [Earlier germ transfer, accepted in outline](../M176/REVIEW.md)

## 2. Formal differentiation and the face lemma

Let $n=\operatorname{ord}_\tau t$, a positive integer. In $\tau$-coefficients write $t=a_n\tau^n+\cdots$, $a_n\ne0$. Choose $\kappa\in K$ with $\kappa^n=a_n$ by algebraic closedness. Then $s=\kappa\tau$ is a uniformizer. Define
$[f]_e=\kappa^{-e}\operatorname{coeff}_\tau(f,e)$ for integer $e$, so $[t]_n=1$. This only normalizes a leading coefficient. All calculations take place in the given Laurent field, with the original constant parameters.

Define the derivation
$$
\theta=-\frac2\ell\,\partial
       =\frac{2t}{\tau t'}\,\tau\frac{d}{d\tau}.
$$
Indeed $\ell=-Vt'/t$, and $t'$ has leading term $na_n\tau^{n-1}$ in characteristic zero. Consequently $\theta t=2t$, $\partial=-\ell\theta/2$, and the multiplier of $\tau\,d/d\tau$ in $\theta$ has order zero and constant term $2/n$.

**Euler jet lemma.** If $\operatorname{ord}f\ge e$, then for every $j\ge0$
$$
\operatorname{ord}(\theta^j f)\ge e,\qquad
[\theta^j f]_e=(2e/n)^j[f]_e .
$$
In fact $\tau f'$ has coefficient $i\operatorname{coeff}_\tau(f,i)$ at $i$, and vanishes below $e$. Multiplication by the above unit takes its coefficient at $e$ to $2/n$ times that coefficient. Iteration proves both assertions, also for a strict bound or the zero series. In particular all positive Euler jets of a bounded series have zero constant term.

**Face lemma.** Give each variable in a polynomial identity $H=0$ an integral lower order bound $e_i$, together with its coefficient at that bound. For a monomial take the sum of the bounds of its factors, with multiplicity. Its coefficient there is the product of their coefficients there. This follows from Laurent multiplication, since obtaining the sum of the bounds forces every factor to use its bound. Constants, including a zero specialization, have bound zero. Take the smallest monomial bound in $H$. Reading the coefficient at that index gives zero as the sum of the products from *all* tied monomials. The same argument works after first grouping equal affine bounds. Keep the group even when its coefficient vanishes. Equivalently maximize the normalized pole bound $-2e/n$. All order comparisons are in $\mathbb Q$. The resulting polynomial equalities hold in $K$, using its characteristic-zero embedding of $\mathbb Q$.

## 3. Chart identities and the three residuals

Omit $\psi$ on the coordinate images. From the frozen definitions and the $t,c,d,a$ components,
$$
 a=x-\delta t/2,\quad c+d=x-\ell/2,\quad z=2(c-d)+\delta t/2,\quad
 \sigma=\delta t+2(c-d),\quad \partial x=h_F-x^2-\delta tz/2 .
$$
For example the second equality follows by dividing the $t$-component by $t$. The last follows by adding $\delta\,\partial t/2$ to $\partial a=h_F-a^2-2\delta tc$.
Write $A$ and $E$ for the polynomials `A` and `D_e` of the field. Set
$$
 u=\partial c/c-\sigma,\quad v=\partial d/d+\sigma,\quad
 r=\partial u+u^2,\quad h=\partial v+v^2,\quad \eta=(r-h)/2.
$$
These are the true $u,v,\eta$ of the germ, by the $c,d$ equations and the two identities $D_u=A+\eta-u^2,\ D_v=A-\eta-v^2$. Consequently each of the following residuals vanishes.
$$
 S=-\ell\,\theta x/2-h_F+x^2+\delta tz/2,\qquad
 F=tcd\big((r+h)/2-A\big),\qquad
 G=(tcd)^2(\partial\eta-E).
$$
Here $A,E$ are evaluated at the listed coordinates and their true inverses. In particular `A`, an auxiliary row in the export, is determined by the frozen velocity tables. These are the only residuals used.

To reproduce the polynomials of the proof, use ordinary jets $y_j=\theta^j y$, $0\le j\le3$. Apply $\partial=-\ell_0\theta/2$ by the product rule, $\theta t=2t$, $\theta y_j=y_{j+1}$, and the inverse rule. Differentiate before collecting orders. In $F,G$, combine powers of $t,c,d$ and their inverses. The displayed factors are exactly the common denominators of the uncleared residuals. The computation differentiates $u,v,\eta$ before inserting the frozen $A,E$, and never takes a derivative of an unspecified jet. This gives polynomials in $t,x,\ell_j,c_j,d_j$ and the constants. [Polynomial construction](field_faces.py)

Use $p=z,c,d$ as the additional primary in charts $Z,C,D$ respectively. Let $s_j=x_j-\ell_j/2$, so that $d_j=s_j-c_j$. Substitute
$$
 \begin{array}{c|c}
 \text{chart}&c_j\\ \hline
 Z&s_j/2+p_j/4-\delta 2^jt/8\\
 C&p_j\\
 D&s_j-p_j .
 \end{array}
$$
These are exact identities obtained by applying $\theta^j$ to $c+d=x-\ell/2$ and, in $Z$, to the formula for $z$. Clearing $F,G$ before this substitution makes them valid even when the candidate leading coefficient of $c$ or $d$ in the $Z$ chart vanishes.

Write $b=-2\operatorname{ord}\ell/n>0$ and $L=[\ell]_{\operatorname{ord}\ell}\ne0$. Give $x$ bound zero and coefficient $X=[x]_0$, which may vanish. In $Z$ take $q=0$ if $z$ is bounded, including $z=0$, and otherwise $q=-2\operatorname{ord}z/n>0$. In $C,D$ take the actual pole exponent $q=-2\operatorname{ord}p/n$ of the nonzero primary. Write $P=[p]_{-nq/2}$. Thus $P\ne0$ in $C,D$ and in $Z$ whenever $q>0$.

For a monomial containing $t^h$, $i$ factors of $\ell_j$ and $j'$ factors of $p_j$, its affine pole bound is
$$
                         i b+j' q-2h .
$$
Its coefficient is evaluated by $t\mapsto1,\ x_0\mapsto X,\ x_{j>0}\mapsto0,\ \ell_j\mapsto(-b)^jL,\ p_j\mapsto(-q)^jP$, with $0^0=1$. This follows from §2, and the candidate Laurent indices are integers by construction. For each row the certificate lists every triple $(i,j',-2h)$ in the exact polynomial and the summed coefficient for that triple. This includes the identically zero coefficient on the $\ell\,\theta x$ group of $S$.

## 4. Exhaustive cover and its decisions

Start **every** germ in $Z$, where $b>0,\ q\ge0$. Split by the sign of $q-b$, then by $b-1$ on $q\le b$ and by $q-1$ on $q>b$. The two further splits are shown in the table. Each single-row entry in the right column is the actual face on that cell. The four two-row formulas (three in $Z$, one common to $C,D$) are evaluated below. [Full spin certificate](certificate_Z.json)

| Relation | Further conditions | Face or decision |
|---|---|---|
| $q<b$ | $b<1$ | $F=L^2 b/64\ne0$ |
| $q<b$ | $b=1,\ q=0$ | $F=L^2(L^2+1)/64$, so $L^2=-1$ |
| $q<b$ | $b=1,\ q>0$ | $F,G$ give $q(q+2)(q+3)=0$, impossible |
| $q<b$ | $b>1$ | $F=L^4 b(3b-2)/64\ne0$ |
| $q=b$ | $b<1$ | $F=L^2 b/64\ne0$ |
| $q=b$ | $b=1$ | $F,G$ give $12=0$ |
| $q=b$ | $b>1$ | $F=L^2 b(3b-2)(L^2-P^2)/64$, so $P=\pm L$ |
| $q>b$ | $q<1$ | $F=L^2 b/64\ne0$ |
| $q>b$ | $q=1$ | $F,G$ give $3(b+3)=0$, impossible |
| $q>b$ | $1<q<b+2$ | $F=-L^2P^2 q(b+2q-2)/64\ne0$ |
| $q>b$ | $q=b+2$ | $S=\delta P/2\ne0$, with zero contribution from the tied $\ell\,\theta x$ group |
| $q>b$ | $q>b+2$ | $S=\delta P/2\ne0$ |

**Cross-chart implication.** At $q=b>1$ the coefficients at the pole of $\ell$ in $c,d$ are $(-L+P)/4,(-L-P)/4$, by §3 and boundedness of $x$. If $P=L$, $c$ has strictly smaller pole exponent than $b$. If $P=-L$, $d$ does. The chart inverse makes either new exponent finite even if the corresponding quadrupole tends to zero. Pass respectively to $C$ or $D$, reusing $q,P$ for that coordinate. Both charts prove impossibility on their entire domain $b>0,\ q<b$, which includes every image of the transfer. [Smaller $c$ certificate](certificate_C.json) · [Smaller $d$ certificate](certificate_D.json)

| Additional condition in $C,D$ | Face or decision |
|---|---|
| $b+q<2$ | $F=L^2 b/64\ne0$ |
| $b+q=2$ | $F,G$ give $2b(b+1)(b+2)=0$, impossible |
| $b+q>2$ | $F=-L^3P(b+q)(2b+q-2)/16\ne0$ |

For the last entry, $2b+q-2=b+(b+q-2)>0$. All other strict sign tests in these tables follow from the indicated conditions and $b>0$. Positivity tests apply to rational exponents. The leading coefficients are elements of the field $K$.

**Two-face calculations.** Denote the faces by $F_*,G_*$. In this table put $R=L^2,\ U=P^2,\ M=LP,\ Y=R-U$. Each row gives nonzero factors $a,s_0$, then $f=F_*/a,\ g=G_*/s_0$. The last column is $g$ after solving the linear equation $f=0$ in the displayed quantity. The polynomial cofactors in the JSON files verify these substitutions directly in $L,P,b,q$.

| Cell | $a,\ s_0$ | $f$ | $g$ | Consequence |
|---|---|---|---|---|
| $Z,\ b=1,\ 0<q<1$ | $R/64,\ -RP/2048$ | $R+1$ | $R^2(q^3+6q^2+5q-6)+R(q^2-q-7)-1$ | $q(q+2)(q+3)$ |
| $Z,\ b=q=1$ | $R/64,\ -RP/2048$ | $Y+1$ | $6Y^2-7Y-1$ | $12$ |
| $Z,\ q=1,\ 0<b<1$ | $Rb/64,\ -RP/2048$ | $1-U$ | $6bU^2+(9-2b)U-b$ | $3(b+3)$ |
| $C,D,\ b+q=2,\ q<b$ | $Rb/64,\ \mp L^3/2048$ (minus for $C$) | $1-8M$ | $128M^2(b^3+4b^2+2b-4)+M(-16b^2+8b+64)-b$ | $2b(b+1)(b+2)$ |

For example at the double tie, $g-(6Y-13)f=12$. This is a unit-ideal identity after dividing by the two displayed guards and 12. At the smaller-quadrupole tie, $M=1/8$, which gives the last exponent polynomial by direct substitution. Every exponent obstruction here already factors into affine forms with strict sign on the cell.

**Conclusion.** In $Z$ the sole surviving leaf is $b=1,\ q=0,\ L^2=-1$. By definition this gives $2\operatorname{ord}\ell+n=0$ and $\operatorname{ord}z\ge0$. The product $t\ell^2$ has order zero and coefficient there $[t]_n L^2=-1$. Thus $t\ell^2+1$ has positive order, including order $\top$ if its series vanishes. Applying the homomorphism laws recovers exactly the three chart expressions of `QS.GermCellII`. $\square$

## 5. Checking the finite calculation

From the repository root, run

~~~
SW_CORES=4-7 swarm/sw run X116 swarm/X116/check.py
~~~

The checker reads the stored data and recomputes the polynomial rows, their exact supports and the coefficients at every affine bound. The three trees use charts with 23, 85 groups in $F,G$ for each of $C,D$, and 24, 104, 3 groups in $F,G,S$ for $Z$. Rows that already close a cell suffice, so only the used rows need comparisons on that cell. The standalone generator `make_certificate.py` can reproduce the data with the same invocation in place of `check.py`. The checker does not import it or either earlier fan engine. [Checker](check.py) · [Source-to-group arithmetic](field_faces.py) · [Linear certificate arithmetic](affine.py) · [Generator](make_certificate.py)

The certificate format implements the sign subdivision requested by X114. The following rules justify each verification step. [X114 fan design](../X114/result.md)

1. A node stores an affine form as its three coefficients in $(b,q,1)$. The three ordered children inherit the parent and respectively add its negative strictly positive, its equality to zero, or its strict positivity. Rational trichotomy gives their union, including unbounded cells and every boundary. The single empty branch combines $q\ge0$ with $-q>0$ to give $0>0$.
2. For each used row, `top` lists the tied groups. For each support key in lexicographic order the data prove equality to the first top key or strict dominance by it. The premises are the constant $1>0$ followed by the cell constraints, expanding each equality into its two weak inequalities. A proof is a list of indices with positive rational multipliers. The checker adds the corresponding triples exactly. Strictness requires a strict premise with a positive multiplier. A tie has two opposite weak proofs. Thus all 866 comparisons hold throughout their indicated cells.
3. Summing the recomputed coefficient polynomials on the top keys gives the face. Solving only the inherited rational affine *equalities* gives its `on_hull` expression. On the cell, the checker verifies the polynomial identity $\sum_r C_r\,r_* = H T$, using the stored `cofactors`, `guard` $H$, and `target` $T$. Each guard comes with its nonzero rational scalar and factorization. Factors are $L,P,\delta$ or affine exponent factors with strict positivity certificates. Use of $P\ne0$ in $Z$ itself requires a certificate for $q>0$. There is no guard on $X$ or $h_F$.
4. On an exclusion leaf $T$ also has a certified nonzero factorization. Dividing the identity by $HT$ supplies cofactors of 1 in the corresponding localization. The other permitted targets are $L^2+1$ on $b=1,q=0$ and $L^2-P^2$ on $b=q$ in $Z$. Both smaller-coordinate trees must close completely. A sample used to select a candidate face during generation supplies no premise to the checker.

## 6. Handoff to the Lean proof lane

Use `K`, `k`, `ψ : ChartRing →ₐ[ℂ] LaurentSeries K`, `V` and `hg : IsGerm k ψ V` from the frozen binder. The following lemmas suffice, in dependency order.

1. Put `t := ψ (coord .t)`, `l := ψ (ell k)`, `x := ψ (xMean k)` and `z := ψ (spin k)`. Project the three chart inverse relations to obtain nonzero images of `coord .t`, `coord .c`, `coord .d`. Prove $l=-Vt'/t$ by `hg` on $t$. Obtain $n:\mathbb N,\ n>0$ with `t.orderTop = (n : ℤ)` in `WithTop ℤ`. Get $\kappa^n=t.\mathrm{coeff}(n)$ from `IsAlgClosed.exists_pow_nat_eq`. The scaled coefficient operator $\kappa^{-e} f.\mathrm{coeff}(e)$ avoids any series reparametrization API.
2. As an operator on `LaurentSeries K` set $\theta=(-2V/l)\,d/d\tau$. For $e:\mathbb Z$, `(e : WithTop ℤ) ≤ f.orderTop` implies the same bound for every iterate and the scaled coefficient formula of §2. Prove the product-at-a-bound lemma for any two such inequalities by coefficient convolution, or by splitting each bound into equality and strict inequality. The coefficient characterization of `orderTop` handles zero series. Available pieces include `LaurentSeries.derivative_coeff`, `QS.laurentDerivation`, `QS.derivative_orderTop_of_ne_zero_exponent`, `HahnSeries.le_orderTop_iff_forall`, `HahnSeries.orderTop_mul` and `HahnSeries.coeff_mul_order_add_order`. Transfer positivity of an exponent factor in $\mathbb Q$ to nonvanishing in $K$ by injectivity of rational casts. [Laurent parameter](../../lean/QS/Lib/LaurentParameter.lean) · [Derivative](../../lean/QS/Lib/LaurentDerivative.lean) · [Derivative order](../../lean/QS/Lib/LaurentPrimitive.lean)
3. Prove, for these evaluated chart coordinates, `ψ (D k (coord i)) = V * LaurentSeries.derivative K (ψ (coord i))` from `hg` and the polynomial evaluations of §3 from `chartDerivation_coord` and `fieldTable`. From those evaluations derive $S=F=G=0$. A small polynomial interpreter can differentiate the Euler jet indeterminates, clear inverses using the three unit relations, and perform the linear $Z,C,D$ substitutions. Its soundness is just the derivation product rule and evaluation of polynomial identities. In Lean, start directly with the frozen term lists. The auxiliary $A$ can equivalently be reconstructed as $D_u-\eta+u^2$.
4. Prove the face lemma once for a finite sum of monomials with assigned integer lower bounds and boundary coefficients. Normalize comparisons by $2/n>0$ into rational $b,q$. The actual coefficient extraction always uses the integer index from a top monomial. Use the bounded-primary rule at $q=0$ and at $x$, even when the boundary coefficient vanishes. The kernel can check the monomial groups and the finite polynomial and affine identities as data over $\mathbb Q$. Each sign node is an application of trichotomy, each affine witness a nonnegative sum, and each leaf identity specializes into $K$.
5. Prove the transfer lemma on `ψ (coord .c)` and `ψ (coord .d)` from their coefficients at the order of $l$ as in §4. A zero at that bound improves the order strictly. Nonvanishing of the coordinate supplies the finite next order. Finally cast $b=1$ back to `2 • (ψ (ell k)).orderTop + (ψ (coord .t)).orderTop = 0` and use the coefficient-zero and boundedness arguments at the end of §4.

The analytic content for formalization lies in Sections 2–3 and this transfer. The affine triples, source groups, tied supports, cofactors and signs are rational data in the three certificates. No Lean file was part of this research lane.

## 7. Consequences, scope and remaining work

**Theorem $B_N$.** This supplies M176 REVIEW §1 item 5 directly, at its stated scope $\delta\ne0,\ h_F$ arbitrary. In M176's argument Lemmas T and L give a germ with bounded $x$ of transcendental residue and polar $\ell$. The result above gives the type-(ii) orders and bounded $c-d=(z-\delta t/2)/2$. The already ACCEPTED Lemmas A and I then give $2X^2=h_F$ for that residue, a contradiction. The uniformizer normalization, field residuals and proof over $K$ are explicit above. Independent grading of this replacement for item 5 is pending. For the frozen Lean consumer, X111 also identifies the two downstream local lemmas for `GermTypeIIFirst`. [M176 §6](../M176/b400eeac_place.md) · [Review, items 5–6](../M176/REVIEW.md) · [X111 dependency table](../X111/REVIEW.md) · [Lean consumer](../../lean/QS/Proofs/NoTransversalTX.lean)

**Structure.** The field forces this classification before any ideal equations or transcendence assumption on $X$. Collapsing the bounded spin to a zero-order bound deliberately retains all bounded series together. The surviving leaf gives necessary conditions on a germ.

**Limits and next work.** The brief's sampled cover alone left exhaustiveness unverified, and its elimination output lacked polynomial cofactors. The sign tree and localized identities above resolve both issues for the whole frozen region. No mathematical branch or run is unfinished and there are no cluster requests. The full fan for other pole regions and the finer orders within bounded spin are outside this problem. Next for this statement is an independent referee replay and derivation from the chart (workstation, one core suffices for the checker, estimate 1–2 hours for the mathematical review), followed by the Lean formalization in §6 (a separate proof lane).
