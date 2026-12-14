# High rational directions and the Newton polygon of strength

**CLAIM, internal proof.** A nonlocal obstruction including transverse QH in an analytic filling with nonconstant pressure. It applies to families where strength squared, or strength itself, has a finite Boozer spectrum on a collar. A real positive two-variable polynomial with simple edge polynomials already violates the required line means. More generally at least two distinct irreducible factors with unequal inside fractions must collide **at infinity**. A second, independent test restricts collisions in the affine torus. Section 6 records a sharp limitation of scalar arguments.

## 1. Application to the brief

Let $P$ be $|B|^2$ or $|B|$, and write $k=1$ or $2$ respectively, so $L=1/|B|^2=P^{-k}$. Suppose $P$ is a Laurent polynomial in two joint Boozer characters with bounded support on a collar of the given surface. We allow **any** fixed integral change of angular basis. Assume Cartesian analyticity and nonconstant pressure in the nonrotational filling of the [brief](BRIEF.md), any QS helicity or resonance. If there is nonzero shear at the given torus, then on a smaller punctured collar

1. The Newton polygon of $P$ is two-dimensional.
2. On every sufficiently high primitive rational field direction, the factor and edge collision test of §3 holds. In particular $P$ is reducible over the complex Laurent ring, has a non-self-reciprocal pair of factors, and has a multiple root in some edge polynomial even after taking the reduced product of distinct factors.
3. On any subinterval with analytic factors and ordinary distinct intersections, the affine alignment test of §§4–5 holds for a square-free $P$ with $k=1$.

Thus nonzero shear is excluded if, for example, the polygon in the neighbouring family has all edges of primitive lattice length one, or its edge polynomials have only simple roots generically. It is also excluded if $P$ is irreducible up to a power, or more generally if every factor is self-reciprocal up to units, throughout any open subinterval of the sheared collar. This treats large families of symmetry-breaking spectra even when the conditions on the central torus itself hold automatically. No bound as a function of the central bandwidth is needed. An example is an arbitrary positive strength squared with only the central mode pair $(1,0)$, an entering independent pair $(0,1)$ and a constant in a marked basis. Another is a full rectangular spectrum with arbitrary degrees and generic boundary coefficients, even when the trace itself collapses to a single row.

Indeed [poles.md, §2](poles.md) gives analytic angles and a direction label, active pressure on the punctured collar, and constant mean of $L$ along each closed line there. Each non-identically zero Fourier coefficient is nonzero on a sufficiently small punctured collar, so the polygon is fixed. If it were a segment, reality places it on a line through zero and yields an angular shell, excluded by [da88e81d](../../knowledge/graph/da88e81d.md). Otherwise it is centrally symmetric with zero in its interior. The high primitive directions are dense in every open subinterval of the sheared collar. More precisely only finitely many primitive directions are exceptional for a given support in §§2–3. Shrinking a punctured collar about a single direction removes all of them except possibly the selected torus itself.

## 2. A rational trace identity

Take a positive nonconstant Laurent polynomial $P$ in $(Z,W)$ on the angular torus, $P^*=P$ with $*$ denoting conjugation of coefficients and inversion of both variables. Write the primitive field direction $(m,n)$ and introduce unimodular characters $(z,t)$ with $z=Z^nW^{-m}$ constant along the lines, $t=Z^a W^b$ with $ma+nb=1$, so $Z=z^b t^m$, $W=z^{-a} t^n$. Thus the exponent of $t$ for a Fourier index $v$ is $v\cdot(m,n)$. Suppose both extrema occur at unique vertices, as they do off a finite set of directions. They are strictly negative and positive, respectively. Each Laurent factor also has unique extreme vertices and positive width, by multiplication of leading faces.

Let $P$ be a unit times $\prod_i Q_i^{e_i}$ with distinct irreducible Laurent factors over $\mathbb C$. Let $d_i$ be the width in $t$ of $Q_i$, and let $N_i$ be the number of its $d_i$ roots in $|t|<1$ for generic $|z|=1$. Put $\rho_i=N_i/d_i$. The counts are independent of $z$ on the unit circle by absence of zeros on the real torus and the nonzero monomial highest and lowest coefficients. If $v_i^\pm$ are the extreme vertices of $Q_i$ and $w_i$ denotes the two winding numbers of $Q_i$ on the angular torus, the argument principle gives
$$
 \rho_i=\frac{(w_i-v_i^-)\cdot(m,n)}
              {(v_i^+-v_i^-)\cdot(m,n)}.                         \tag{1}
$$
Multiplication of $Q_i$ by a unit does not change the answer. Reciprocal factors have complementary fractions and a self-reciprocal factor has fraction $1/2$, by reflection of the roots.

For the differential $\mu=dt/(t P^k)$ let $T_i(z)$ denote the sum of its residues on **all** sheets of $Q_i=0$ over $z$. There are no residues at $t=0,\infty$. The sums $T_i$ are rational functions of $z$ (symmetric functions of roots), including when the differential has poles of higher order. If the line mean of $L=P^{-k}$ is a constant $C$, then
$$
 C=\sum_i\rho_i T_i(z),\qquad \sum_i T_i(z)=0.                     \tag{2}
$$
Indeed at a regular base point on $|z|=1$ the line mean is the sum of residues over the inside sheets, hence so is the corresponding holomorphic germ. Continue it around the finite monodromy group of the combined roots. On each $Q_i$ the permutations are transitive, by irreducibility over $\mathbb C(z)$ after the monomial change and clearing the lowest $t$ power. Equivalently the smooth parts of the irreducible curves with finitely many exceptional fibers removed give connected covers. Averaging the constant germ proves (2), with no independence assumption on the permutations in different factors. The second identity is the residue theorem. In particular equality of all fractions is impossible since $C>0$.

## 3. A necessary collision at the toric boundary

Suppose the Newton polygon has interior. **At least two distinct factors $Q_i,Q_j$ with $\rho_i\ne\rho_j$ must have a common nonzero root of their face polynomials in the same outward normal direction.** For the definition, take terms maximizing the indicated linear form, factor out any one monomial and write the remainder as a Laurent polynomial in the primitive character parallel to the edge. Units do not affect common nonzero roots. The condition holds for arbitrary powers and multiplicities in (2).

To prove this, let $z\to0$ through positive reals, avoiding finitely many critical values. In coordinates $(z,t)$ write the exponent pairs as $(A,B)$. The edges of the lower envelope correspond to rationals $\sigma$ where $A+\sigma B$ attains its minimum $h$ on an edge. Here $h<0$ since zero is interior. In the scale $t=z^\sigma y$,
$$
 P=z^h(P_\sigma(y)+o(1))
$$
on compact subsets of $\mathbb C^*$, and likewise for the factors with their own minima. Small fixed circles about the nonzero roots of $P_\sigma$ capture all the corresponding $t$ roots with their factor counts by the argument principle. These clusters over all $\sigma$ account for all roots, since the differences of the extreme $B$ coordinates on the consecutive lower edges sum to the full width, and the two extreme vertices are unique. A common root in this scale is exactly a common nonzero face root as above, since the primitive edge character on this scale is a nonzero power of $y$.

The **sum** of the residues of $\mu$ in any cluster is $O(z^{-k h})=o(1)$ by the contour integral. This estimate needs no simplicity or separation within the cluster. If all factors in each cluster have equal fractions, its weighted contribution to (2) also tends to zero. This contradicts $C>0$. The same argument applies at $z\to\infty$. Thus an ordinary singularity of just one irreducible component at infinity does not suffice. The collision must involve different factors with unequal fractions.

## 4. Affine intersections

For the rest of this section take $k=1$, all $e_i=1$, and suppose the affine curves in $(\mathbb C^*)^2$ are smooth with only pairwise transverse intersections. At any intersection $p$ of $Q_i,Q_j$, put
$$
 \delta_p=\operatorname{Res}_p\eta_i,\qquad
 \eta_i=\left.\frac{d\log Z}{W\partial_W P}\right|_{Q_i=0}
       =-\left.\frac{d\log W}{Z\partial_Z P}\right|_{Q_i=0}.
$$
Use either formula at a generic point and continue meromorphically. By the local expression of $P$ as two transverse coordinates times a unit, the pole is simple, $\delta_p\ne0$, and $\operatorname{Res}_p\eta_j=-\delta_p$. The choice of $i$ fixes the sign. In the determinant-one basis $(z,t)$ these equations say
$$
 T_i(z)\,d\log z=(z|_{Q_i=0})_*\eta_i .
$$
This is the sum over the inverse branches at regular values, using $d\log Z\wedge d\log W=d\log z\wedge d\log t$. At any nonzero finite value, the residue of the sum of inverse pullbacks is the sum of residues over the preimages, by integration on a small circle, even at ramification. No missing boundary point maps there because $t$ has monomial extreme coefficients and all roots stay in a compact subannulus locally. Thus (2) requires at each projected value $c\in\mathbb C^*$,
$$
 \sum_{p:\,Z_p^n W_p^{-m}=c} (\rho_i-\rho_j)\delta_p=0.           \tag{3}
$$
In particular an isolated projected intersection forces equality of the fractions.

This criterion does not use any real-torus crossing. Every intersection here is complex. Smoothness can be weakened by taking the residue of the meromorphic form on the normalization and summing over preimages. For instance for a smooth graph component with a higher intersection one may still use (3) on its pushforward when the other weighted terms have already been eliminated, as in [oneband.md](oneband.md).

## 5. Analytic alignment in the direction parameter

Equation (3) imposed at all rational directions in an open interval is substantially stronger than its pointwise statement. Write $q=m/n$, $n>0$. On a smaller interval with analytic nonzero positions $(Z_j(q),W_j(q))$ and analytic weights $a_j(q)$ suppose
$$
 \sum_{j:\,Z_j(q)^n W_j(q)^{-m}=c}a_j(q)=0
        \quad\text{for every }c\ne0,\text{ every rational }q=m/n. \tag{4}
$$
The assumption for primitive pairs implies it also for their positive multiples by grouping equal powers. One may drop finitely many exceptional slopes by shrinking the interval. The sum here is a finite one.

**Alignment lemma.** Take continuous analytic logarithms along the interval and put
$$
 L_j(q)=\log Z_j(q)-q\log W_j(q).
$$
Group indices by $L_i-L_j\equiv 2\pi i(u+v q)$ on the entire interval for some $u,v\in\mathbb Z$. Then the sum of the weights in **each such class** vanishes identically. The converse holds as well.

*Proof.* Fix a rational $q_0=m_0/n_0$ in the interval. For any two fixed integers $r,s$ use
$$
 n=h n_0+r,\qquad m=h m_0+s,\qquad h\to+\infty .
$$
Write $A_j=\exp(L_j-q L'_j)$, $B_j=\exp L'_j$. The projected values admit the expansion
$$
 \exp(n L_j(m/n))=
   \exp(n_0 L_j(q_0))^h A_j(q_0)^r B_j(q_0)^s (1+O_{r,s}(1/h)).
$$
Terms with distinct moduli of $\exp(n_0 L_j(q_0))$ cannot coincide for large $h$. Within each group of equal modulus, (4) implies that the sum of the projected values times their weights is zero. Divide out the common modulus to the $h$-th power and separate the distinct unit phases by Cesàro averaging. Thus within each fixed complex value of $\exp(n_0L_j(q_0))$, the sum $\sum a_j(q_0)A_j(q_0)^r B_j(q_0)^s$ vanishes for all $r,s$. Polynomial interpolation in the two variables gives vanishing for every subgroup with equal pair $(A_j(q_0),B_j(q_0))$. Summing also over the previous groups gives the same assertion for each pair alone.

Outside a finite union of discrete sets, those pairs coincide only when the two analytic functions coincide identically. Such rationals are dense. Identical pairs mean the derivatives of the $L$'s differ by $2\pi i v$ and the integration constants by $2\pi i u$, exactly the asserted relation. Continuity finishes the proof. $\,\square$

Apply this with weights $(\rho_i-\rho_j)\delta_p$ using (1), with extreme vertices and winding fixed on the subinterval. Each nonzero weight must have a partner satisfying this analytic alignment. In particular if there are no such alignments between distinct positions, the intersection graph can have edges only between factors of equal fractions. A connected intersection graph then contradicts (2). One can take any subinterval where the analytic data are supplied or obtained by simple root continuation. This is an additional necessary condition independent of the tests at infinity.

A useful endpoint consequence holds when a finite set of positions is defined for $q\downarrow0$ with convergent Puiseux expansions, allowing poles. The weights must cancel separately in each group having the **same leading monomial of $Z_j$**, since $q\log W_j(q)\to0$ and an aligned pair satisfies $Z_i/Z_j\to1$. No coprimality or phase assumption on the leading constants is needed.

## 6. Sharp limitation away from resonance

Here is an exact scalar family evading even all the line-mean obstructions on an interval of directions. In characters $(Z,W)$ define, for a small real parameter $\tau$,
$$
 A=2+\tau Z,\qquad B_1=1+2\tau Z,\qquad
 P=|A+W B_1|^2,\qquad
 |A|^2-|B_1|^2=3(1-\tau^2).
$$
At $\tau=0$ this is a nonconstant single phase in $W$. For $\tau\ne0$ small it has full-dimensional spectrum. Since $-B_1/A$ is holomorphic on the disk and has modulus less than one on the circle, the Poisson expansion gives
$$
 P^{-1}=\frac{1}{3(1-\tau^2)}
       \left[1+\sum_{j\ge1}(-B_1/A)^jW^j+
                  \overline{\sum_{j\ge1}(-B_1/A)^jW^j}\right]
$$
on the real torus. Its nonconstant frequencies lie in the positive quadrant with strictly positive second coordinate and its negative. Every field direction with both components positive therefore has constant line mean, even if the direction varies analytically with nonzero shear across $\tau=0$. The radial covector equation alone is also analytically solvable there by division by the directional frequencies after setting the mean. The edges of the two conjugate factors share roots and the affine factors are disjoint, in accord with the tests above. A primitive transverse QS angle may be used for $W$, with a complementary integral angle for $Z$ made positive along the field by adding a multiple of the first. Thus this limitation includes transverse QH.

This is a scalar compatibility example only. No flat Euclidean metric, magnetic embedding or full equilibrium is provided by the Poisson expansion. It shows why arguments using the radial force equation alone may need extra hypotheses even for very low spectral complexity.
