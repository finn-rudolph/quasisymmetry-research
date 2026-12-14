# A first-scale obstruction on the original strength coefficients

**CLAIM, internal proof.** This is a main result of this lane. No spectral factorization test or generic-projection hypothesis is needed to apply Theorems 1 and 2. The assumptions concern the original angular support and orders of entry in the radial coordinate. The result uses the exact field-line integrals on the accumulating rational surfaces at fixed nonzero shear. It works even for analytic coefficients with moving alignments, arbitrary central multiplicities, arbitrary pole order and arbitrary neighbouring algebraic singularities.

## 1. Statements

Use the nonrotational analytic filling with nonconstant pressure and one **resonant** angular QS torus. In the coordinates of [poles.md, §§1–2](poles.md) assume $P=|B|^{2/k}$ for any positive integer $k$ has a bounded finite Fourier spectrum on a collar. Thus $k=1$ tests strength squared and $k=2$ strength. Put $Z=e^{ix},W=e^{it}$ with $x$ the resonant phase on the selected torus, $t$ complementary, and $P_0(Z)$ its nonconstant central Laurent polynomial with absolute degree $d>0$. The test is made in any one such marking. Assume nonzero shear for the contradiction and use the analytic field direction $(q,1)$ as in poles.md, $q=0$ on the selected torus. Use the side $q>0$.

Write $c_{aj}(q)Z^a W^j$ for each nontrivial term, $\nu_{aj}$ for the order of $c_{aj}$ at zero and $b_{aj}$ for its nonzero leading coefficient. These orders can be computed in any regular radial label. For $j\ne0$ the orders are positive. Use reality $c_{-a,-j}=\overline{c_{aj}}$ for real $q$.

**Theorem 1 (one entering pair).** Form the list of pairs of terms $(a,j),(b,h)$ with $j,h>0$ and
$$
        \Delta=(a-d)/j-(b+d)/h>0 .
$$
Suppose the list is nonempty and the minimum
$$
       \lambda=\min\frac{\nu_{aj}/j+\nu_{bh}/h}{\Delta}             \tag{1}
$$
is realized by a unique ordered pair. Suppose also that $\nu_{a0}>(a-d)\lambda$ whenever $a>d$ in the mean row. This last condition is automatic for a degree-stable mean row. Then shear vanishes.

**Theorem 2 (an entering column).** Take $\lambda>0$ and suppose
$$
                    \nu_{aj}\ge(a-d)\lambda
$$
for all terms. Apart from $(d,0)$, suppose all terms of equality have the same $Z$ index $D>d$, with at least one strictly positive and one strictly negative $W$ index there. Then shear vanishes. An additional term of equality $(D,0)$ is allowed. This includes an arbitrary rectangular spectrum with outer column $D>d$ entering at order one in **both** signs of $W$. Other terms at lower $Z$ indices may enter at arbitrary positive orders apart from the central profile.

Neither statement bounds $D/d$ or the complementary bandwidth. In particular the second theorem handles some large ties in (1) with entirely arbitrary leading coefficients. These tests are complementary to [triple.md](triple.md), which has no hypotheses on entry orders but uses simple roots of the squared strength trace. A collar with both ends of each off-line row already present at its leading order, fixed mean degree and all central squared strength roots simple, necessarily has some $\Delta>0$ under shear: the row width is at least $4d$ by poles.md. Theorems 1–2 still need their respective minimizer or column condition.

The proof below includes a general lemma on **sums over time translations** of mixed components. It narrows the gap left by [monodromy.md, §6](monodromy.md).

## 2. Time translations in a mixed selection

Factor the full family into irreducible Laurent polynomials over a finite cover of the punctured parameter disk as in [twosides.md, §3](twosides.md), with fixed supports and multiplicities. The coefficients and the finite lists of distinguished positions below have convergent Puiseux expansions, allowing poles. At small primitive rational $q=m/n>0$ the time roots are over the base character $Z^n W^{-m}$. A factor is called mixed when some but not all of its roots are selected inside the unit time disk over the base circle. This property is constant on the small side by the support and winding formula of [trace.md, (1)](trace.md).

Let $Q$ be one mixed irreducible factor. It is non-binomial, since on a translated one-dimensional subtorus all the roots have the same modulus over the base circle. For a component $Q_i$ put
$$
 R_i(p)=\operatorname{Res}_{s=0}
              P(q,Z e^{q s}, W e^s)^{-k}\,ds,\qquad p=(Z,W)\in Q_i .
                                                                    \tag{2}
$$
This is rational on the curve, defined at generic points by the finite derivative formula even at higher pole order.

**Lemma 3.** Consider the finite list of coordinatewise translations $g=(c(q),e(q))$ carrying $Q$ to a component $gQ$ and satisfying
$$
                 \log c-q\log e\equiv 2\pi i(u+v q),
                         \qquad u,v\in\mathbb Z .                 \tag{3}
$$
Include the identity. At generic small real transcendental $q>0$ the following is constant as a rational function on $Q$:
$$
                              \sum_g R_{gQ}(g p) .                 \tag{4}
$$
In particular these are **sums with the same sign**. The coordinate multipliers satisfy $c\to1$ and $e\to e_0\ne0,\infty$.

*Proof.* First enlarge the list to $\mathcal T$ by allowing $u,v\in\mathbb Q$. A non-binomial component has rank-two exponent differences in a defining polynomial. Matching coefficients after translation determines two independent monomials in the multipliers, hence leaves only finitely many possibilities, all Puiseux by taking finite roots. This also shows that the list of translations to any of the components is stable after shrinking. For each $g$ satisfying the rational version of (3) record its class
$$
                   \pi(g)=(u,v)\pmod{\mathbb Z^2}
                              \ \in G=(N^{-1}\mathbb Z/\mathbb Z)^2
$$
for a common denominator $N$. Changing logarithms does not change the class. Exponentiating shows $c$ tends to a root of unity since $q\log e\to0$. Taking the regular logarithm of $c$ shows $e$ must have order zero: otherwise a nonzero $q\log q$ term would equal a convergent Puiseux expansion. Thus both multipliers and inverses are bounded, and $|c|=|e|^q$ on real parameters.

Every such translation preserves the distinction between inside and outside time roots at the nearby rational parameters. Indeed it takes one base circle point to another since $|c|^n=|e|^m$. For roots over this circle $|Z|=|W|^q$ and $|W|$ is the $n$-th power of the time modulus. A change of selection would require $|W|$ in a fixed compact subannulus of $\mathbb C^*$ and $|Z|$ tending to one. There are no such roots, by uniform convergence to the strictly positive central profile near the $Z$ unit circle on this subannulus (nonvanishing on the circle and compactness suffice). In particular every $gQ$ is also mixed. When $n u+m v=0\bmod\mathbb Z$, the translation acts within each fiber and intertwines every continuation of the selected subsets between the two components.

We detail how to apply [monodromy.md, §§2–4](monodromy.md) here. Fix a generic small real transcendental $q_*$, and a primitive character $(n,m)\bmod N$ of $G$, with kernel $H$. Use primitive rational directions tending to $q_*$ with that kernel for which all coincidences among the finite list of affine singular, intersection and logarithmic critical positions satisfy the rational version of (3) for their position ratios. These sequences exist by [twosides.md, §5](twosides.md) and the congruence construction of monodromy.md, §4. Only the pairs **not** satisfying a persistent rational alignment need to be separated. The construction works in arbitrarily small intervals and does not require coefficient algebraicity.

At each direction, mixing on $Q$ forces a local monodromy changing a continued selection on $Q$. Otherwise the conjugates of the finite local permutations together with the circle loop preserve the subset, contradicting transitivity on $Q$. The exact line mean gives a constant sum of the selected residues. Subtract the two continuations before and after this permutation. Only the changed germs remain, all in a bounded list at the stated positions, with signs $+1$ or $-1$. In the relative logarithmic base coordinates of monodromy.md, §3 the changed germs continue on fixed small disks off their centers independently of distant critical values. Passing to a subsequence gives the same signed relation at $q_*$ between inverse germs of logarithmic projections. The common conversion from (2) to unimodular time is immaterial. By [clusters.md, Lemma 5](clusters.md) the relation separates into **constant sums within translation groups**. All components occurring in the difference are non-binomial.

Choose a changed germ on $Q$. Any translation to a germ in its group must be the ratio of the two limiting geometric positions, by continuation back to the centers. The finite coefficient comparisons saying this translation carries the components into one another hold identically if they hold at generic $q_*$ (avoid isolated specializations). The coincidence on the sequence implies that this ratio belongs to $\mathcal T$ with $\pi(g)\in H$. Conversely every such $g$ takes the given changed germ to a changed germ with **the same sign**: it acts within every fiber of the sequence, preserves the initial selection by the annulus argument, and intertwines continuation. Different translations give different points. Thus
$$
                   \sum_{g\in\mathcal T:\,\pi(g)\in H}R_{gQ}(gp)
$$
is constant on $Q$. The identity is rational on the whole curve, independent of which changed germ was used.

For every $g_0\in\mathcal T$ repeat this argument with $g_0 Q$ as the mixed component. Its enlarged list is exactly $\mathcal T g_0^{-1}$, and the classes subtract $\pi(g_0)$. Pulling the result back gives the same constancy on **every coset** of $H$ that occurs, the other sums being zero. Treat the rational functions modulo constants. The finite Fourier transform of their class sums on $G$ vanishes for all characters trivial on one of the primitive kernels. Every character is a multiple of a primitive one, prime power by prime power followed by the Chinese remainder theorem, as in monodromy.md. Thus every class sum is constant. The zero class gives (4) and the asserted limits. This proves Lemma 3. $\square$

## 3. A criterion on one rescaled polynomial

More generally, for rational $\lambda>0,\sigma$ suppose
$$
      \nu_{aj}\ge (a-d)\lambda-j\sigma
$$
for all terms. Then the scaled limit on compact subsets of the algebraic torus is
$$
    q^{\lambda d}P(q,q^{-\lambda}\xi,q^\sigma y)
                    \longrightarrow F(\xi,y)
                  =\sum_{\rm equality} b_{aj}\xi^a y^j .           \tag{5}
$$
In the linear weight $\lambda a-\sigma j$, its unique least term is $b_{d0}\xi^d$, since the other terms of equality have positive order. Factor $F$ up to a scalar and that monomial by normalizing all irreducible factors to have least term one in this weight.

**Proposition 4.** Suppose one normalized irreducible factor $R$ of $F$ has all the following properties:

* It occurs simply, and it has some positive and some negative $y$ exponents.
* There is a point on it smooth for $F=0$ at which $\partial_y F=0$, with $\xi y\ne0$.
* Whenever $(\xi,y)\mapsto(\xi,e_0 y)$ carries $R=0$ to a component of $F=0$, it preserves $F$ as a polynomial.

Then nonzero shear is impossible. This includes an irreducible limit up to a monomial with the indicated smooth point, since its least monomial has $y$ degree zero.

*Proof.* Normalize each actual Laurent factor of $P$ to have order zero in its coefficients and nonzero limit at $q=0$. These limiting factors have only one $W$ row by additivity of widths, and we move that row to zero by monomial shifts. Their $W$ windings on the real torus are zero, since their nonzero limits in $Z$ have no unit-circle zeros. For each actual factor also take the scaled limit in (5), multiplying by its own power of $q$ to make the leading polynomial finite and nonzero. The scaled limits multiply to $F$ up to the corresponding scalar and monomial, since the Laurent ring is a domain.

The least monomial of each scaled factor still has $y$ index zero. Indeed multiply $(\lambda,\sigma)$ by a scalar $0<r<1$. For the full polynomial the unique leading term is then $(d,0)$, by strict inequality for all positive orders and strict ordering of the central terms. Consequently on each factor just one term leads at every such $r$, since a product of leading polynomials can be a Laurent unit only if each is one. It is the same term throughout $0<r<1$ by continuity of the finite weight comparisons. At small $r$ it is the largest $Z$ index of the limiting row $W^0$. At $r=1$ it remains the unique least-weight term among the tied leading terms.

The actual factor $Q$ whose scaled limit contains $R$ is now mixed. Its support contains both signs in $W$ by adding the extrema of normalized factors with constant least terms. Its winding in $W$ is zero, so the winding lies strictly between the two time extremes at all sufficiently small positive rational directions. Apply Lemma 3 at a sequence of generic real transcendental parameters tending to zero.

Near any point of $R$ smooth on $F=0$ with $F_y\ne0$, take the unique nearby time root in the scaled variables at fixed $\xi$ by the implicit function theorem in $y$. It belongs to $Q$ since $R$ occurs simply. For each translation in (4) the translated point tends to $(\xi,e_0 y)$. The translation by $e_0$ takes the entire limiting component into $F=0$ by this convergence on an open subset, so preserves $F$ by hypothesis. Multiply (4) by $q^{-k\lambda d}$ and let $q\to0$. Each term has the same limit
$$
                     \operatorname{Res}_{s=0} F(\xi,y e^s)^{-k}\,ds ,
                                                                    \tag{6}
$$
by integration on a fixed small circle in the time variable $s$, since the scaled magnetic direction tends to $(0,1)$. In particular there is no cancellation from a non-unit phase of a translating multiplier. Comparing two generic points in this argument shows (6) must be constant on $R$.

At the smooth critical point in the second hypothesis the projection to $\xi$ has finite local degree at least two. The component is not vertical. The local residue has a pole by [clusters.md, §5](clusters.md), or by [collisions.md, Lemma 2](collisions.md) applied at that point to the ordinate $\log y$ with base $\log \xi$. This contradicts constancy. $\square$

## 4. Applying the criterion

In Theorem 1 set $\sigma$ to the common value of
$$
             \max_{(a,j):\,j>0}\frac{(a-d)\lambda-\nu_{aj}}j,
             \qquad
             \min_{(b,h):\,h>0}\frac{(b+d)\lambda+\nu_{bh}}h ,
$$
where only $j,h$ are required positive and $a,b$ can have either sign. Equality is precisely (1). Each extremum is unique by uniqueness in (1). Thus after removing the least monomial, $F$ is a trinomial
$$
                  1+u\,\xi^{a-d} y^j+v\,\xi^{-b-d} y^{-h},
                         \qquad uv\ne0 .
$$
The two nonconstant exponent vectors are independent by $\Delta>0$. This trinomial is irreducible in the Laurent torus. Indeed the monomial map to the two nonconstant terms is a finite unramified covering of complex tori. The punctured line $1+X+Y=0$ has loops winding once in each coordinate separately, from the two punctures $X=0,Y=0$. Hence its pullback cover is connected by transitivity of the deck action, and smooth, giving irreducibility. The point on the line with $jX=hY$ has both coordinates nonzero and has a preimage, giving the required critical point. Proposition 4 applies.

In Theorem 2 take $\sigma=0$. After removal of the least monomial the polynomial is
$$
                       1+\xi^r L(y),\qquad r=D-d>0 ,
$$
with $L$ a Laurent polynomial of both signs. It is reduced and smooth on the algebraic torus by differentiation in $\xi$. Each normalized irreducible component has the form
$$
                       1+\eta\,\xi^{r/g} H(y)
$$
where $L=H^g$ and $g$ is the largest divisor of $r$ allowing this power over the complex Laurent ring. The constants $\eta$ run through the $g$ choices giving the product. For a direct verification, over the field $\mathbb C(y)$ the splitting field obtained by adjoining one $r$-th root is cyclic with automorphisms acting by roots of unity. If the degree is $l$, the $l$-th power of that root is in the field, making $L$ an $(r/l)$-th power. Conversely a $g$-th power gives degree at most $r/g$. A rational root of a Laurent polynomial power equation is Laurent by unique factorization. Primitivity with constant row in $\xi$ then gives the stated factors.

Thus each component has both signs in $y$, and any $y$ translation between two of them preserves $L$ by raising the comparison to the $g$-th power. There is a finite nonzero $y$ with $L'(y)=0$ and $L(y)\ne0$: if the extreme exponents are $-h,j$ with $h,j>0$, then $yL'$ has $h+j$ roots in the punctured plane counting multiplicity. At the zeros of $L$ it uses only $h+j$ minus the number of distinct zeros of $L$. This leaves a critical point as asserted. Taking any solution in $\xi$ above it gives the required smooth critical point. This proves Theorem 2.

The least-term requirement in (5) matters. A bidirectional entering column which also contains a leading order-zero central monomial does not automatically give a mixed factor. Nor does the argument preclude a scaled limit already split into two factors of opposite one-sided $y$ support. For the latter situation see [scale.md](scale.md), which uses a sum over all limiting crossings in place of an individual critical point. Neither test addresses a general infinite spectrum.
