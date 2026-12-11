# The pole cells of a formal germ

**Result and grade.** Every germ in `QS.GermPoleCells` of the supplied bridge satisfies one of the four frozen alternatives. This is a complete written proof, submitted as **CLAIM pending independent review**. The source identities, face decisions and exhaustive subdivisions below are **exact, internally checked**. The replay verified 63 faces, 4,855 whole-cell group comparisons, four empty sign branches, 25 exclusions, five conclusions and one transfer. It reads the frozen tables and the saved certificates and uses no fan enumerator or Gröbner solver. [Replay](check.txt) · [Checker](check.py) · [Frozen target](../../lean/QS/Statements/CurvePoleCells.lean) · [Germ statement and bridge](brief/germ_bridge.lean)

The useful reduction concerns a polar mean $x$. When $\ell$ has at most its pole order, give $\ell$ the **same lower order bound as $x$**, allowing its boundary coefficient to be zero. Except at the high-spin slope tie, the slope equation then forces that coefficient to be nonzero and determines it. This reduces the main polar calculation to two exponents. For the higher rows, eliminate derivatives of $x$ by the slope field, and form the polynomial jets $c r_j,d s_j$ **before** substituting the spin chart. The resulting largest spin-chart row has 902 monomials and 211 affine groups. One family requires a change to a smaller quadrupole.

## 1. Germs, normalized coefficients and the face rule

Fix the constants and germ of the statement. Write $h=h_F$, $\partial=V\,d/d\tau$ and use chart names for their images under $\psi$. The inverse relations give $t,c,d\ne0$. Put $n=\operatorname{ord}t>0$. The coefficient of $t'$ at $n-1$ is $n$ times the nonzero coefficient of $t$ at $n$. Since $V\ne0$ and $\ell=-Vt'/t$, we have $\ell\ne0$ even on the bounded-$\ell$ branch. Here and below the characteristic is zero through the field map from $\mathbb C$. The residue field $K$ can be any field allowed by the germ statement. [IsGerm](../../lean/QS/Defs/IsGerm.lean) · [Chart functions](../../lean/QS/Defs/Places.lean)

Choose $\kappa\in K$ with $\kappa^n=\operatorname{coeff}_\tau(t,n)$. For $e\in\mathbb Z$ put $[f]_e=\kappa^{-e}\operatorname{coeff}_\tau(f,e)$. Thus $[t]_n=1$. Define
\[
 \theta=\frac{2t}{t'}\frac{d}{d\tau},\qquad
 \theta t=2t,\qquad \partial=-\frac{\ell}{2}\theta .
\]
For $e\le\operatorname{ord}f$, all $\theta^j f$ have order at least $e$, and
\[
             [\theta^j f]_e=(2e/n)^j [f]_e .
\]
Indeed the unit multiplying $\tau\,d/d\tau$ in $\theta$ has constant term $2/n$. The derivative formula and induction give the assertion for any $j$, any sign of $e$, and a zero series. At a lower bound on a product the boundary coefficient is the product of the boundary coefficients of the factors. This follows from the Laurent convolution since every factor has its indicated lower bound. Reading the coefficient at the least monomial bound in a polynomial identity therefore sums all tied monomials, including those evaluating to zero. These are X116's accepted lemmas, already proved for arbitrary integral indices in Lean. [X116 §§1–2](../X116/result.md) · [Referee](../X116/REVIEW.md) · [LaurentBoundary](../../lean/QS/Lib/LaurentBoundary.lean)

In all tables $(m,b,q)$ denote normalized **pole bounds** for $(x,\ell,p)$. A bound $v$ means $\operatorname{ord}f\ge -nv/2$, with boundary coefficient $[f]_{-nv/2}$. Denote the three coefficients by $X,L,P$. Thus a strictly positive **actual** pole exponent implies a nonzero boundary coefficient. At a chosen lower bound the coefficient can vanish. We specify each choice in §3. All boundary indices used there are integers. In particular the type-(ii) input gives $n=-2\operatorname{ord}\ell$, so that $n/2$ is an integer in its two refinements.

## 2. The five vanishing rows and their link to the frozen data

From the $t,c,d,a$ equations and the definitions,
\[
 c+d=x-\ell/2,\quad a=x-\delta t/2,\quad
 z=2(c-d)+\delta t/2,\quad \sigma=\delta t+2(c-d),\quad
 \partial x=h-x^2-\delta tz/2.
\]
For example the last equality follows by adding $\delta\,\partial t/2$ to $\partial a$. Write $A_f,E_f$ for `A,D_e` of `field.txt`. The checker compares the seven field components term by term to the frozen Lean tables, and verifies $\partial u=A_f+\eta-u^2$, $\partial v=A_f-\eta-v^2$ and the positional identities used here. [Field and rows](../M146/attach/rows/README.md) · [Field table comparison](../X116/field_faces.py) · [Frozen definitions](../../lean/QS/Defs/TStarSystem.lean)

Let $r_1=u,\ s_1=v,\ r_{j+1}=(\partial+u)r_j,\ s_{j+1}=(\partial+v)s_j$. Then $\eta=(r_2-s_2)/2$. Define
\[
 C_3=(r_2+s_2)/2-A_f,\quad
 G=(r_3-u r_2-s_3+v s_2)/2-E_f,\quad
 \beta=-2\{(c-d)/t-64cd(c-d)+20\delta cdt\}.
\]
Both $C_3$ and $G=\partial\eta-E_f$ vanish. In the certificate files the five rows are exactly
\[
\begin{array}{ll}
 S=-\ell\,\theta x/2-h+x^2+\delta tz/2,&F=tcd\,C_3,\\
 W=t(32cd\,G+\beta C_3),&
 A=t(R_1+tR_2),\qquad B=t(R_1-tR_2).
\end{array}
\]
The symbol $A$ in the certificates denotes the positive polarization. $A_f$ always denotes the field polynomial. The displayed combination for $W/t$ is the brief's raw $W_{11}$ identity. We form this combination directly from the frozen field. Its use requires only that the two displayed field residuals vanish. For $A,B$ take $R_1,R_2$ in `rows_jet.txt` at the true jets. [Row construction](rows.py) · [Earlier raw identity](brief/w11_identity.txt)

The jet-to-chart link is an exact symbolic check with **all fourteen constants free**. In the chart Laurent ring the checker applies the frozen field derivation to $r_j,s_j$ recursively through $j=5$, including the derivatives of $t^{-1},c^{-1},d^{-1}$. Substitution in the 840- and 818-term jet rows gives exactly the two `rows_chart.txt` polynomials after collecting inverse powers. Their 2,902 and 2,895 terms agree, with rational scale, with the decoded Lean `Data.R1_W12` and `Data.R2_W21`. The map intertwines derivations, so the same equalities hold in the germ. The generators at $(0,1),(0,2)$ of `J k` then give $R_1=R_2=0$. [Jet link checker](link.py) · [Replay](check.txt)

For chart $Z$ put $p=z$. For chart $C$ put $p=c$, and for $D$ put $p=d$. Write $s=x-\ell/2$. In chart $Z$ use $c=s/2+p/4-\delta t/8$ and $d=s-c$. In $C$ use $c=p,d=s-p$, and in $D$ use $d=p,c=s-p$. Work in the polynomial alphabet
\[
         t,\ x,\ x_1,\ \ell_0,\ldots,\ell_5,\ p_0,\ldots,p_5,\ \text{constants},
\]
where $x_1=\theta x$, $\ell_j=\theta^j\ell$ and $p_j=\theta^j p$. Use $x_1$ in $S$. Inside the higher rows the polynomial derivation on the differentiated letters is given by
\[
 \widehat\partial t=-\ell_0 t,\quad
 \widehat\partial x=h-x^2-\delta tz/2,\quad
 \widehat\partial y_j=-\ell_0 y_{j+1}/2 \quad(y=\ell,p),\qquad
 \widehat\partial k_i=0.
\]
Evaluation at the germ commutes with this derivation by the chart equations and the definition of $\theta$. No differentiation is applied to $x_1,\ell_5,p_5$. Starting from $U_0=c,H_0=d$, set
\[
 U_{j+1}=\widehat\partial U_j-\sigma U_j,\qquad
 H_{j+1}=\widehat\partial H_j+\sigma H_j .
\]
Since $\partial c=c(u+\sigma)$ and $\partial d=d(v-\sigma)$, these evaluate to $c r_j,d s_j$ for $j\ge1$. In each source monomial replace $r_j$ by $U_j/c$ and $s_j$ by $H_j/d$, including $u,v$ at $j=1$. Collect its powers of $c,d,t$ before inserting their chart polynomials. For $F$ the displayed $tcd$ suffices. For $W/t,A/t,B/t$ one extra $t$ suffices and no extra $c,d$ factors are needed. The resulting polynomial identities therefore hold also at cancellation of the boundary coefficient of either quadrupole. This calculation gives the stored tables. [Chart Z](rows_Z.json) · [Chart C](rows_C.json) · [Chart D](rows_D.json)

A table monomial with total $x,x_1$ degree $i$, $\ell$-jet degree $j$, $p$-jet degree $k$, and $t$ degree $a$ has affine pole bound $im+jb+kq-2a$. Its coefficient there follows by replacing $t,x,x_1,\ell_j,p_j$ by $1,X,-mX,(-b)^jL,(-q)^jP$. Constants specialize as given. The stored groups contain every key of the expanded row, including groups whose coefficients vanish on a cell. Section 1 proves that for each row the sum at **maximum** pole bound is zero in $K$.

## 3. Root cover and refinements

First split by boundedness of $x$.

* For bounded $x$ and bounded $\ell$, use **regular** with $m=b=0$. Here $X,L$ are allowed to be zero. Give $z$ bound $q=0$ when bounded, including $z=0$, and its actual exponent otherwise. Thus $q\ge0$ with $P\ne0$ if $q>0$.
* For bounded $x$ and polar $\ell$, the Lean-proved `GermCellII.of_field` gives $b=1,\ L^2+1=0$ and bounded $z$. Refine $x$ and $z$ separately as below. [GermCellII](../../lean/QS/Proofs/GermCellII.lean)
* For polar $x$ let $m=-2\operatorname{ord}x/n>0$ be actual. Set $q$ for $z$ as in **regular**. If the actual exponent of $\ell$ is bigger than $m$, take it for $b$ in **fast**. In the other case take $b=m$ in **polar**, with $L$ allowed to vanish. This is exhaustive because $\ell\ne0$.
* A **polar** transfer uses the **C** or **D** domain proved below. There $p$ is the smaller quadrupole and $q$ is its actual exponent, which may be arbitrarily negative. The normalized $x,\ell$ coefficients are preserved.

These are exact order splits. The two refinements in (ii) are conjunctive. All seven domains and their sign trees are replayed. Statements about cells below hold on their entire indicated ranges by the arithmetic in §4.

### Bounded mean and bounded logarithmic slope

| Spin exponent | Rows | Consequence |
|---|---|---|
| $q=0$ | $S,B$ | $X^2=h$ and $(L-X)(L-2X)^2=0$ |
| $0<q<1$ | $S,W,A,B$ | $q(q-1)=0$, impossible |
| $q=1$ | $S,W,A,B$ | $X^2=h$, $(L-2X)(3L-4X)=0$ and $(L-2X)(P^2-4)=0$ |
| $1<q<2$ | $S,F,W,A$ | Exclusion |
| $q=2$ | $S,F,W,A$ | $S$ gives $\delta P+2X^2=2h$. The other three rows force its square to vanish |
| $q>2$ | $S$ | The face is $\delta P/2\ne0$ |

For instance at $q=0$, after $S$ sets $h=X^2$, the face of $B$ is exactly $(L-X)(L-2X)^2$. At the wall the certificate proves both products by individual cofactor identities. As $h\ne0$, $X\ne0$ and each permitted ratio $L/X$ is nonzero. This proves the two exact unit orders even though the root supplied only bounds. If $L\ne2X$ both $3L=4X$ and $P^2=4$ follow. The normalized coefficient of $tz^2$ at zero is $P^2$. These are the first and second disjuncts of the frozen conclusion. [Regular certificate](cert_regular.json)

### The two remaining conditions in (ii)

The spin clause holds for a unit, for a nonzero series of order greater than $n/2$, and for the zero series of order $\top$. The remaining possibility has actual exponent $-1\le q<0$ and $P\ne0$. In chart $Z$ use $m=0,b=1$ with bounded $x$. Modulo $L^2+1$ the face of $W$ is $P/2$ at $q=-1$ and $-Pq(q+2)(q+3)/4$ on $-1<q<0$. Both are nonzero. Thus the entire forbidden interval is excluded. [Spin refinement](cert_iiSpin.json)

If $x$ is a unit, the mean clause holds. Otherwise $x$ has positive or infinite order. Give it the bound $\min(\operatorname{ord}x,n/2)$, so $-1\le m<0$, with $X\ne0$ when $m>-1$. Use $q=0$ for the bounded spin. At $m>-1$ the sole top slope term is $mLX/2\ne0$. At $m=-1$ the slope gives $-LX/2-h=0$. Since $L^2=-1$, $X=2hL\ne0$. The bound is exact and the coefficient of $x-2h\,t\ell$ at $n/2$ vanishes. This gives $2\operatorname{ord}x=n$ and $n<2\operatorname{ord}(x-2h\,t\ell)$, including an identically zero difference. Together with `GermCellII` this proves the third disjunct. [Mean refinement](cert_iiX.json)

### Polar mean

In **fast**, $b>m>0$ and both $X,L$ are nonzero. Compare $q$ to $m+b+2$. Below it the slope face is $mLX/2$, above it the face is $\delta P/2$. At equality the $F$ face is
\[
 -L^2P^2(b+m+2)(3b+2m+2)/64 .
\]
Each is nonzero on its stated domain. [Fast chart](cert_fast.json)

In **polar** first compare $q$ to $2m+2$. Above it the slope face is $\delta P/2$. At equality the slope is $X^2+mLX/2+\delta P/2=0$. The $F,W,A$ faces exclude the tie with $X,P\ne0$, even allowing $L=0$. Below it the slope gives $mL+2X=0$. Hence $L\ne0$ and the bound $b=m$ is the actual exponent of $\ell$. The following table covers the whole remaining domain $m>0,\ 0\le q<2m+2$. The row column lists the rows used after $S$. [Polar certificate](cert_polar.json)

| Mean exponent | Spin exponent | Rows | Consequence |
|---|---|---|---|
| $0<m<1$ | $q<1$ | $B$ | Exclusion |
| $0<m<1$ | $q=1$ | $W,A,B$ | $(2m+1)(2m+3)=0$, impossible |
| $0<m<1$ | $q>1$ | $W$ | Exclusion |
| $m=1$ | $q=0$ | $B$ | $(9X^2+1)(583X^2-5)=0$ |
| $m=1$ | $0<q<1$ | $W,B$ | $(q-4)(q+4)(8q^2+43q+14)(40q^2+1163q+4326)=0$, impossible |
| $m=1$ | $q=1$ | $W,B$ | $57904X^2+3711=14476P^2+119795=0$ |
| $m=1$ | $q>1$ | $W$ | Exclusion |
| $m>1$ | $q<m$ | $F$ | Exclusion |
| $m>1$ | $q=m$ | $F$ | $P^2=(2X-L)^2$, transfer |
| $m>1$ | $q>m$ | $W$ | Exclusion |

For all three large-spin $W$ exclusions the exponent factor is $3m^2+m(7q-2)+8q(q-1)>0$ on $q>\max(1,m)$. At $m=1,q=0$ the $B$ face after $L=-2X$ is $8X^3(9X^2+1)(583X^2-5)$. At $m=q=1$, $W$ divided by $PX^2$ is $4P^2-64X^2+29$. After substituting $P^2=16X^2-29/4$ in $B/(-X^3/8)$ one obtains $-45(57904X^2+3711)/16$. Back substitution gives $14476P^2+119795=0$. Both surviving rows of this table give $2\operatorname{ord}x+n=0$ and $\operatorname{ord}x<\operatorname{ord}(\ell+2x)$. At $q=0$ the spin is bounded. At $q=1$ the boundary coefficients of $tx^2,tz^2$ at zero are $X^2,P^2$. The field has no zero divisors, so the product condition in the bounded-spin case gives the frozen disjunction. This proves the fourth disjunct.

### The transfer closes in either quadrupole chart

At $m=b=q>1$ the boundary coefficients of $c$ and $d$ at the $x$ index are $(2X-L+P)/4$ and $(2X-L-P)/4$. Their product vanishes by the transfer equation. Pick the corresponding primary $p=c$ or $p=d$ of strictly greater Laurent order. It is nonzero by the chart inverse. Its finite actual pole exponent, now called $q$, satisfies $q<m$. The inherited equation is $mL+2X=0$. This gives exactly the hypotheses supplied to **C** and **D**.

Both certificates split only on $m+q-2$. For $q<2-m$, the $W$ face after $L=-2X/m$ is, up to sign, $2X^3(m+1)(5m^2+16m+8)/m^3$, a nonzero element. For $q>2-m$ the $F$ face is $PX^3(m+1)(3m+2q)(q-m-2)/(4m^3)$, nonzero since $q<m$, $m+q>2$ and $P\ne0$. At equality the $W,B$ cofactor identity after cancelling guarded factors forces
\[
                   m^2(7m+4)(11m^2+28m+8)/77=0 .
\]
It is strictly positive in the rational exponent field for $m>1$. These two chart proofs use no further transfer. They exclude the entire image, including quadrupoles vanishing to arbitrarily high order. This finishes the germ classification. [Chart C proof](cert_C.json) · [Chart D proof](cert_D.json)

## 4. Certificate replay and soundness

Run from the repository root. The explicit core setting assigns the requested workstation block also in a checkout lacking the local `.cores` file.

```sh
SW_CORES=12-15 swarm/sw run X128 swarm/X128/check.py
```

The seven `cert_*.json` files are trees. The three `rows_*.json` files contain the exact rational Euler polynomials, their full affine supports and their boundary-coefficient polynomials. A row has one common denominator. Each term is an integer numerator and a bijective base-alphabet-length monomial code, using the stored alphabet in order. The field and polarized row identities in §2 are the recipes for reconstructing this data from the frozen objects. To regenerate, run `row_data.py` and then `make.py` through the same wrapper. Only generation uses sample points to propose top keys, and only generation uses Singular to find cofactor witnesses. [Table encoding](row_data.py) · [Generator](make.py) · [Linear witness search](linear_search.py)

1. **Cover.** Each split stores an integer affine form in $(m,b,q,1)$. Its three children respectively inherit its negative strictly positive, its equality to zero and its strict positivity. Rational trichotomy covers the parent. Every leaf stores signed rational combinations of the inherited equalities that solve for its eliminated affine coordinates. The checker sums the specified vectors, checks the pivot coefficients and performs those substitutions. Each empty leaf exhibits $0>0$ as a positive sum of inherited premises, with a strict summand. The constant $1>0$ is a premise. This proves coverage at unbounded regions, edges and vertices. [Order arithmetic](geometry.py)
2. **Faces.** For every used row the checker traverses *every* recomputed group in sorted key order. Its difference from the listed reference top must reduce to zero on the certified hull for a tie. For every other key, reference minus key must be strictly positive by the stored nonnegative combination of cell premises. It sums the recomputed coefficients of the tied groups and checks the supplied polynomial on the hull. The lemma in §1 makes it a true equation in $K$. [Face checker](check.py)
3. **Guarded algebra.** A division record checks $f=g f'$ coefficient by coefficient and proves $g\ne0$. Each guard factor divides a previously known nonzero polynomial, with explicit quotient, or is an exponent factor of certified sign. An affine sign uses Farkas weights. A higher-degree sign expands the indicated polynomial in translated **strictly positive** exponent variables and checks every nonzero coefficient has the same strict sign. These are signs in $\mathbb Q$ followed by the injective cast into $K$. All seven certificates use just these guard rules.
4. **Solving and lifting.** A solve record uses an equation $av+d=0$ with a certified nonzero $a$. For any polynomial $f=\sum f_i v^i$ of degree $j$, the re-evaluation is $\sum f_i(-d)^i a^{j-i}$. This preserves vanishing and nonvanishing because it equals $a^j f(-d/a)$. The single permitted residue rescaling sets a fresh $R=L/X$ after proving $X\ne0$. Final identities have the form $\sum C_i f_i=T^e$ with stored polynomial cofactors and $e\ge1$. Thus $T=0$. An exclusion additionally proves $T\ne0$. Every other leaf has fixed semantic targets in the checker, with certified exponent conditions for its action. [Algebra and target rules](algebra.py)

Relative to X116, this stores the affine-hull witnesses explicitly and factors a guarded cofactor proof into small verified steps. The substitutions in item 4 avoid large expanded cofactors. The type-(ii) relation and the transfer relation are initial equations only in the domains justified in §3. No sign or nonzero-primary assumption is taken from a sample. In particular the **polar** root supplies $X\ne0$ and may have $L=0$, and **regular** supplies neither $X\ne0$ nor $L\ne0$. The checker asserts the frozen statement's SHA-256 `732df071c46d348159c19ea203eaf42ca25a43b57475cca1f20dd0ec42fb3264`. [Replay transcript](check.txt)

## 5. Inputs, scope and Lean handoff

* **Frozen definitions and exact inputs.** The chart, seven field tables, rows 1 and 2 of the four-generator system and the germ chain rule are used. Only $D^0R_1,D^0R_2$ are taken from the differential ideal. The jet recurrences and differentiation of field identities through jet order five are given in §2. They require no $D^jR_i$ with $j>0$. Profile constants besides $\delta,h_F$ remain arbitrary, even when their appearances in a particular face cancel.
* **Prior results and grades.** The boundary rules have an ACCEPTED written proof from X116 and Lean proofs from X122. The field-only classification used at the (ii) root is kernel-proved. M158’s ACCEPTED classification at curve places supplies a comparison for the survivors. Every new germ-fan decision is certified by the files in this lane. [X116 review](../X116/REVIEW.md) · [GermCellII proof](../../lean/QS/Proofs/GermCellII.lean) · [M158 review](../M158/REVIEW.md)
* **Nonzero hypotheses.** The $\delta$ guard enters the `GermCellII.of_field` input and the strict spin-dominated slope exclusions. The $h_F$ guard gives $X\ne0$ from $X^2=h_F$ in the regular range below $q=2$, rules out the square obstruction at $q=2$, and gives the exact $x$ order when $X=2h_F L$ in (ii). All additional divisions along the fan are checked per leaf. $V\ne0$ ensures $\ell\ne0$ for classifying its order. Algebraic closedness supplies the leading scale $\kappa$ and the existing GermCellII input. No transcendence-degree hypothesis or injectivity of $\psi$ was used.

### Formalization steps

1. Start with `ofChart_solves` and the three unit lemmas in `GermCellOrbit`. The state has `sum_cd`, `eq_a`, `eq_z`, `dx`, the remaining field equations and `base_values` for each chart. Extend its row-vanishing argument with `hg.1` applied to the two order-zero generators of `J`. Use `jetR` and `jetS` for the map from jet to chart rows. [Orbit](../../lean/QS/Proofs/GermCellOrbit.lean) · [State](../../lean/QS/Proofs/GermCellState.lean) · [Jet definitions](../../lean/QS/Defs/Places.lean)
2. Use `exists_scale`, `At.of_bound`, `At.lower`, `At.mul`, `At.strict`, `At.eq_order` and `At.euler_iterate`. They already handle arbitrary indices and arbitrary numbers of Euler iterations. Extend the group weight to include the $x$ degree and allow a boundary coefficient at the common $x,\ell$ bound to be zero. The type-(ii) root uses `GermCellII.of_field` directly. [Leading coefficients](../../lean/QS/Proofs/GermCellLeading.lean) · [Boundary arithmetic](../../lean/QS/Lib/LaurentBoundary.lean)
3. The row-vanishing data are the bulk. Chart $Z$ has terms/groups $4/4,\ 55/34,\ 142/65,\ 902/211,\ 849/198$ for $S,F,W,A,B$. Charts $C,D$ each need only $F,W,B$ with $60/34,\ 198/78,\ 1395/244$. In all there are 5,258 monomial records and 1,224 groups. The three row files occupy 201,699 bytes. Reify the $\widehat\partial$ rule and $U_j,H_j$ recurrence once, verify the two frozen jet substitutions, then compare the resulting coefficient lists. The source and target alphabets are explicit. The equality of field evaluation with polynomial differentiation is a soundness lemma. The row, group, order and cofactor comparisons are arithmetic data. [Row reconstruction](rows.py) · [Jet link](link.py)
4. Use a generic trichotomy, affine-combination and guarded polynomial evaluator for §4. Hand lemmas supply the dispatch in §3, the quadrupole change using $c+d=x-\ell/2$ and the conversion from boundary coefficients to the `WithTop ℤ` conclusions. A coefficient equality at a lower bound gives strict improvement even for an identically zero difference. Nonzero boundary coefficients give exact order. These observations also account for the two inequalities multiplied by $2$ in the (ii) mean clause.
5. Apply `curvePoleCells_of_germ` with $K=\mathbb C$ as the final step. The supplied bridge uses `PlaceInduced.proof` and `PlaceCurve.proof` and has already kernel-checked on `propext`, `Classical.choice` and `Quot.sound`. The new fan itself has the written-and-exact grade above. [Bridge](brief/germ_bridge.lean) · [Kernel transcript](brief/germ_bridge.txt)

**What failed and its scope.** A nominal leading quadrupole in the spin chart can vanish on $m=b=q>1$. The spin-chart rows there yield the transfer equation rather than an exclusion from those faces. The two true-quadrupole charts close it. The earlier test using the solved $\partial\eta-E_f$ in the four-primary chart left two extra type-(iii) pieces. This proof uses the displayed raw combination in three-primary charts. There is no unresolved cell and no observed mismatch with the frozen target. [Earlier test](BRIEF_NOTES.md)

**Structure, graded as interpretation.** The exact cover locates the only transfer in this proof at a cancellation visible already in the $F$ face. The rational exponent obstructions on its two images have strict signs. The two order refinements in (ii) reduce to a single slope face for $x$ and a single $W$ face for $z$ after the existing field theorem. The surviving leaves give necessary boundary data for the separate curve closings.

**Status and unpursued work.** No unfinished workstation run or cluster request. Independent review and Lean formalization remain. A referee can replay the exact data on one workstation core block in under a minute, then audit the root choices, algebra instructions and transfer separately. For a Lean implementation, budget one proof lane, initially a day for the two frozen jet identities, row evaluator and generic sign/face replay, then reassess on the 1,395-term quadrupole row. No closing of the individual pole cells was attempted in this lane.

**Delivery.** The proof, certificates and replay output are in the X128 worktree. Both required sync attempts failed to create the shared Git worktree index lock on a read-only filesystem. Automatic approval for the final commit request failed, leaving these lane files uncommitted.

