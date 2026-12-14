# A two-sided obstruction with arbitrary finite strength spectrum

**CLAIM, internal proof.** This is the main nonlocal resonant test here. Compared with [poles.md](poles.md), [oneband.md](oneband.md) and [clusters.md](clusters.md), it allows **any** increase of the two bandwidths, any central multiplicities, and poles escaping to infinity. Instead it uses a regularity assumption on the geometry of the algebraic curves at arbitrarily close rational surfaces. The proof combines the monodromy of the full line integral, stability of factor windings through the central degeneration, and a strict inequality for a resultant. It does not use any hypothesis on the Cartesian embedding spectrum, axis shape or pressure profile beyond nonconstant pressure.

## 1. Statement and the projection test

Take a nonrotational analytic filling as in the [brief](BRIEF.md), with **nonconstant pressure** and one resonant angular QS torus of nonconstant strength. As in [poles.md, §2](poles.md) use an integral Boozer basis $(x,t)$ with $x$ the primitive QS angle, characters $Z=e^{ix}, W=e^{it}$, and direction $\partial_t+q\partial_x$, where $q=0$ at the selected leaf. Assume $P=|B|^2$ or $|B|$ is a Laurent polynomial of fixed finite support bound on a collar. More generally allow $1/|B|^2=P^{-k}$ with $P$ positive and $k$ any positive integer.

For a primitive rational $q=m/n$ with $n>0$ the projection of interest from the **reduced complex** curve $P=0$ in $(\mathbb C^*)^2$ is
$$
                               z=Z^n W^{-m}.
$$
We say the projection passes the following test:

1. The reduced affine curve is smooth apart from possible ordinary nodes (two smooth transverse local branches).
2. At a node neither branch is tangent to the field direction $(m,n)$ in logarithmic coordinates. At smooth points all ramification of the projection is simple (local degree two).
3. All nodes and ramification points have distinct projected values from one another in $\mathbb C^*$.

Multiplicities of factors are allowed. There is **no test at the toric boundary**. These hypotheses concern complex singularities, not magnetic nulls or singularities of the real surface. Empty exceptional sets are allowed.

**Theorem 1.** If the shear is nonzero, on at least one of the two sides of the selected torus **every** sufficiently close rational projection fails the test. Equivalently the existence of rational surfaces passing it arbitrarily close on **both** sides of resonance in direction space is incompatible with nonzero shear. This applies to all resonant windings and does not require simple central roots. The two sequences need not be related. In particular a family for which every sufficiently high nearby projection passes the test cannot have shear there.

An auxiliary restriction, valid **also for transverse phases**, is that a single passing high rational projection forces the irreducible factors to admit a very special one-sided support and disjointness (§2). For a sheared collar this gives a spectral gap of fixed angular size in the Fourier expansion of $P^{-k}$ under suitable nonresonance of the central direction (§6). The counterexample to scalar sufficiency in [trace.md, §6](trace.md) illustrates why the special central direction in Theorem 1 matters.

## 2. One rational projection

Assume nonzero shear. Analyticity and the line-mean condition hold on the punctured collar as in [poles.md, §2](poles.md). Use either branch with active pressure on the nearby torus. At $q=m/n$ use unimodular coordinates $(z,w)$ with $Z=z^b w^m,\ W=z^{-a}w^n,\ ma+nb=1$. The constant line mean is the identity
$$
           \frac1{2\pi i}\oint_{|w|=1} \frac{dw}{w P^k}
                                    = C>0\qquad (|z|=1).          \tag{1}
$$
For all sufficiently high primitive directions each extreme $w$ degree occurs at just one vertex of the support of $P$ and similarly for every factor. Indeed the factor widths in both original variables are bounded by those of $P$, since extreme faces multiply. No nonzero index difference in these finite boxes can be orthogonal to $(m,n)$ at arbitrarily high primitive height. We may and do take $P$ of dimension two on the small punctured interval, since otherwise its constant support there gives an excluded angular shell. Thus $P$ has strictly negative and positive extreme $w$ degrees by reality. The differential in (1) has no pole at zero or infinity. Each factor defines a finite cover of the $z$ cylinder after normalization, with no boundary points over finite nonzero $z$, by the two monomial extreme coefficients.

**Lemma 2.** At a passing high rational projection, on each irreducible component either all or none of its $w$ roots are inside the unit circle over a generic $|z|=1$. Moreover components of opposite choices do not intersect anywhere in the affine torus.

*Proof.* At a regular base point take the subset of the distinct roots inside. Equation (1) states that the sum of their residues, including actual multiplicities of the poles, is constant as a holomorphic germ. Continue this germ along any path avoiding the finitely many exceptional values. Near a simple ramification the continued selection must contain either **both** of the two joining roots or neither. Indeed at a smooth point with local $z-z_0=h(w-w_0)$ vanishing to order two, the residue for one branch with pole order $l$ has a nonzero leading singularity proportional to $(z-z_0)^{1/2-l}$. This follows by substituting $s=h(w-w_0)$ and taking $l-1$ derivatives of a unit times the inverse derivative $dw/ds$, as in [clusters.md, §5](clusters.md). All other terms are analytic there by the test. The same argument works for every continued selection, so all conjugates of the local transposition preserve the original subset.

Over a node with pole orders $l_1,l_2$ the two analytic roots must likewise be both selected or both omitted. In fact in a chart with distinct crossing graphs $w_1(z),w_2(z)$ the singular part is a unit divided by $(w-w_1)^{l_1}(w-w_2)^{l_2}$. At either point the leading residue is a nonzero constant times $(w_1-w_2)^{1-l_1-l_2}$, obtained by differentiating the other power. A single selected branch would give a pole with nothing to cancel it. The local permutation here is trivial.

The loops around finite nonzero exceptional values normally generate the kernel of the map of the punctured base fundamental group to $\pi_1(\mathbb C^*)$. A loop going once around zero may be taken on the unit circle with small detours around any exceptional values there. It preserves the subset by separation from $|w|=1$ (take detours sufficiently small). Hence the entire monodromy group preserves it. The cover of each irreducible factor is connected after removing the exceptional fibers, so its roots are either all selected or all omitted. The node argument gives the disjointness assertion. $\square$

For a Laurent factor $Q$ let $w_Q\in\mathbb Z^2$ be its winding vector on the real torus. It lies within its two coordinate ranges by the one-variable argument principle. If $v^-,v^+$ are its minimizing and maximizing vertices in the direction $(m,n)$, the inside count and the width are respectively
$$
               (w_Q-v^-)\cdot(m,n),\qquad (v^+-v^-)\cdot(m,n).
$$
By the same finite-box nonresonance as above, Lemma 2 implies $w_Q=v^-$ or $v^+$ **as vectors**. Normalize by a monomial to set the winding zero. For a factor with no inside roots all exponents except zero now have strictly positive pairing with $(m,n)$. For a factor with all roots inside they have strictly negative pairing. The zero coefficient is nonzero. Opposite signs cannot intersect in the affine torus. Reciprocal conjugation interchanges the signs. These conclusions are independent of any assumption at the central torus.

## 3. Comparing the two sides

Assume there are passing rational projections arbitrarily close to $q=0$ of both signs. We need to compare the **same** factors at parameters of opposite signs. The following details address possible splittings at zero.

The coefficients of $P$ are analytic in the direction parameter through zero by the pressure and shear argument of poles.md. In a small complex punctured disk the support is fixed and the polynomial is nonvanishing on the real angular torus, by uniform closeness to $P_0>0$ there. After passage to a finite cover all irreducible factors can be taken holomorphic with constant supports and multiplicities on this punctured disk. Here is one justification. Shift the coordinate minima of $P$ to zero and divide by the coefficient of a fixed leading monomial in a monomial order. Factor the resulting ordinary polynomial over the algebraic closure of the field of meromorphic germs at zero, making every factor monic in that order. Finite many coefficients lie in a finite algebraic extension, thus are meromorphic on a common finite root cover by Puiseux expansion. Nonzero coefficients stay nonzero off zero after shrinking. Absolute irreducibility persists at all sufficiently small nonzero parameters: for fixed total degree homogenize, and the reducible locus is closed algebraic, a finite union of images of multiplication maps of projective coefficient spaces. The total degree and lack of a homogenizing-variable factor persist. Alternatively one can use the nonvanishing of one defining polynomial of the reducible locus evaluated on the coefficient germs for each factor. Distinct normalized factors stay distinct by one differing coefficient. Coordinate monomials were removed by taking the minima first. This proves the assertion for the Laurent factors.

Windings remain fixed by continuity on the connected punctured cover, since there are no real-torus zeros there. In particular the windings can be compared across either continuation path, even in the presence of permutations. Normalize every factor to winding zero. For any nonvertical factor, i.e. one with nonconstant dependence on $W$ after this normalization, the sign in §2 must be the **same** at both a sufficiently small passing positive and a sufficiently small passing negative parameter: an exponent $(a,b)$ with $b\ne0$ determines it by the sign of $q a+b$. Thus **all** other nonzero exponents of this factor have strictly the same sign of $b$. Indeed there can be no $(a,0)$ with $a\ne0$ since it would reverse sign. A vertical factor, depending on $Z$ alone, necessarily flips sign between sides.

This proves the strict support statement on the constant supports throughout the punctured cover. It also gives on a passing positive torus disjointness of the positive and negative nonvertical components. We only need disjointness of a vertical factor with the **opposite** sign components on that same torus, already given by Lemma 2. No assumption of persistence of disjointness through the central degeneration is needed.

## 4. A resultant of modulus at most one

On each passing sufficiently small positive torus collect the positive nonvertical factors with their multiplicities into $Q$, normalizing their constant coefficients to one. Reality and the winding normalization give
$$
 P=A(Z)\,Q(Z,W) Q^*(Z,W),\qquad
 Q=1+\sum_{j=1}^N B_j(Z) W^j,\qquad
 Q^*=\overline{Q(1/\bar Z,1/\bar W)} .                             \tag{2}
$$
The Laurent unit left over can depend only on $Z$ after including the vertical factors in $A$, since the total winding is zero. Each $B_j$ is Laurent polynomial. The factor $A$ is positive on $|Z|=1$. For every $|Z|=1$ the polynomial $Q$ has no zero in $|W|\le1$ by its zero winding and constant term one. Thus
$$
             \frac1{2\pi}\int_0^{2\pi}\log P(Z,e^{it})\,dt
                                     =\log A(Z).                   \tag{3}
$$
The left side tends uniformly to $\log P_0(Z)$, which is nonconstant. Thus $A$ is nonconstant on every such sufficiently close torus. It has a zero in $\mathbb C^*$, necessarily on a vertical component. Also $N>0$ since $P$ is two-dimensional.

Consider the Laurent polynomial in $Z$
$$
              \mathcal R(Z)=\prod_{G_Z(\xi)=0} Q(Z,\xi),
                            \qquad G_Z(W)=W^N Q^*(Z,W) .          \tag{4}
$$
This is a resultant since $G_Z$ is monic. It is nowhere zero for $Z\in\mathbb C^*$: a common root cannot have $W=0$ by $Q(Z,0)=1$, and any finite nonzero one is an excluded opposite-sign intersection. Thus it is a unit (a single monomial). On $|Z|=1$ write $Q=\prod_{i=1}^N(1-r_i W)$, allowing zero $r_i$ when the degree drops. Stability gives $|r_i|<1$ and $G_Z$ has roots $\bar r_i$. Hence
$$
          \mathcal R(Z)=\prod_{i,j}(1-r_i\bar r_j)
                 =\exp\left(-\sum_{l\ge1}
                         \frac{|\sum_i r_i^l|^2}{l}\right) .
$$
It is real positive, so the Laurent unit is constant. It is strictly less than one, since equality would require every power sum zero, hence every $r_i=0$, and $Q$ has positive degree at generic $Z$.

On the other hand take a vertical component $Z=Z_0$ of $A=0$ having the **negative** sign in §2, available by reciprocal conjugation. It cannot meet $Q=0$. Because $Q(Z_0,0)=1$, the fundamental theorem of algebra forces $Q(Z_0,W)=1$ identically. Consequently $\mathcal R(Z_0)=1$, a contradiction. This proves Theorem 1.

## 5. How restrictive is distinct projection?

One can check it before forming the high-degree projections. The finite intersection and critical points in $(Z,W)$ are given by the components, their singularities and the logarithmic directional derivative for direction $(q,1)$. Suppose they are distinct ordinary points of the specified types on one small side, with analytic branches in $q$ (finite root covers at zero are harmless). Choose logarithms there. One sufficient condition is that no distinct pair satisfies
$$
 \log Z_i(q)-q\log W_i(q)-\log Z_j(q)+q\log W_j(q)
                      \equiv2\pi i(u+v q),\qquad u,v\in\mathbb Q, \tag{5}
$$
then passing rational projections exist arbitrarily close on this side.

To verify this, choose a rational $q_0=m_0/n_0$ in an arbitrarily small interval. Put $L_i=\log Z_i-q\log W_i$, $\mathcal A_i=\exp(L_i-q L_i')$, $\mathcal B_i=\exp L_i'$. We can require the pairs $(\mathcal A_i,\mathcal B_i)$ to be distinct at $q_0$ by avoiding finitely many discrete sets, since identical pairs would give (5). At $m=h m_0+s$, $n=h n_0+r$,
$$
 \exp(n L_i(m/n))=
    \exp(n_0 L_i(q_0))^h
                 \mathcal A_i(q_0)^r \mathcal B_i(q_0)^s (1+O_{r,s}(1/h)).
$$

By the condition, for every pair of branches the ratio of the pairs $(\mathcal A_i,\mathcal B_i)/(\mathcal A_j,\mathcal B_j)$ is **not identically a pair of roots of unity** on the interval. Indeed near a suitable point each pair has a coordinate ratio unequal to one after every power $1,\ldots,K$, where $K$ can be taken larger than twice the number of pairs. This is an open condition achievable off finitely many discrete sets. Choose a rational $q_0$ there. By compactness take a subsequence of $h$ so the unit phases of all the leading values to power $h$ tend simultaneously to one (successive differences of a convergent subsequence of powers suffice). Choose $0\le r,s<K$ so every ratio $\mathcal A_i^r\mathcal B_i^s/(\mathcal A_j^r\mathcal B_j^s)$ differs from one. For each pair, in the coordinate with order greater than $K$, at most one index is forbidden for a fixed other index. Counting in the square gives such a pair, even avoiding $(r,s)$ parallel to $(n_0,m_0)$ by taking $K$ sufficiently large. Along the chosen subsequence different moduli or these limiting ratios separate all values. Reduction to primitive $m,n$ preserves distinctness, since a coincidence would also hold after taking a common power. The slopes approach $q_0$ nontrivially and have arbitrarily large primitive height. This works in arbitrarily small intervals. The actual Theorem 1 requires only the projection test itself.

## 6. A transverse corollary

Suppose the selected direction is irrational and the hypotheses about a finite strength spectrum and active neighbouring pressure hold, with a passing high rational projection sufficiently near the selected leaf. Use the same constant-support continuation on a punctured neighbourhood as in §3, with the direction translated to the selected value as analytic parameter. Normalize factors as in §2. All exponent differences are in fixed finite boxes, so at the irrational central direction every nonzero normalized exponent is strictly on the positive or strictly on the negative side for its factor, with a uniform open cone of directions preserving all signs. For a family statement assume that passing rational projections occur arbitrarily close, so all the support and height requirements above hold. Opposite-sign disjointness also holds generically on the neighbourhood: existence of an affine intersection is constructible in the coefficients by eliminating the torus variables (include inverses). Applied to the meromorphic germs of the finite cover, the truth of this constructible condition is fixed on a sufficiently small punctured disk. Alternatively use the following argument at just the passing leaves and then analytic continuation.

At a passing leaf write $P=c\,Q Q^*$ with $Q$ the normalized product of positive-sign factors and $c>0$. Since $Q,Q^*$ are disjoint in the affine torus, Laurent polynomial Bézout gives
$$
                   P^{-k}=U/Q^k+V/(Q^*)^k
$$
with Laurent polynomial numerators. The support of $Q^{-k}$ on the real torus lies in the additive semigroup of the nonzero exponents of $Q$. To verify this, use the same passing direction in its unimodular variables. The constant term of $Q$ in $w$ is one, the other terms have positive $w$ powers, and there are no zeros for $|z|=1,|w|\le1$. The Taylor expansion in $w$ converges on the angular torus and its coefficients are exactly the finite formal geometric expansion coefficients at each degree. The reciprocal conjugate gives the opposite cone.

One may take a uniform finite bound on the supports of $U,V$ throughout the passing sequence. For example construct the Bézout identity first over the algebraic closure of the meromorphic germ field as above. Existence follows from disjointness there, since if the opposite polynomials had a common point over that closure, its coordinates would have convergent Puiseux expansions giving intersections on all sufficiently close passing leaves. The finite representation then specializes on a finite cover. This avoids a numerical degree bound.

Consequently there is an open cone of directions about the central irrational direction and an integer $L_0$ such that every frequency of $P^{-k}$ with norm $>L_0$ pairs **strictly with one sign throughout that cone**. Equivalently there is an open gap around the perpendicular direction in the large-frequency spectrum. This conclusion holds identically in the family by analyticity of each omitted Fourier coefficient and the accumulating sequence. The same conclusion holds at a transverse rational central direction if the normalized nonzero exponents have strict nonzero pairing with it. This condition is additional, in contrast with the resonant proof. A spectral gap is not the same as angular QS and is not a contradiction for transverse data.
