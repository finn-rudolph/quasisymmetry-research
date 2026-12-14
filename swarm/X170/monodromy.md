# From rational monodromy to an irrational logarithmic projection

**Update.** [escape.md, Lemma 3](escape.md) deals with moving translates near resonance by proving constancy of a sum in each integer alignment class. [bandwidth.md](bandwidth.md) uses these sums even when the individual residues can be unbounded.

**CLAIM, internal proof.** This removes the simple-ramification and distinct-projected-value requirements of [twosides.md](twosides.md) for another large class. The main application below allows arbitrary finite Laurent bandwidth of the strength or its square, arbitrary changes of the bandwidth at the resonant torus, and arbitrary central multiplicities. The added assumption of algebraicity of the coefficients as functions of the **direction** can be weakened to the explicit no-alignment conditions in §6. All assertions concern the **scalar necessary conditions**, so no restrictions on the Fourier spectrum of the shape enter.

## 1. Results

Use the hypotheses and notation of [twosides.md, §1](twosides.md). Thus pressure is nonconstant in the analytic nonrotational filling, the selected angular QS torus is resonant, $q$ is the field direction in its integral basis, and $P^{-k}=|B|^{-2}$ on a collar with $P$ a positive finite Laurent polynomial in $Z,W$ of uniformly bounded support.

**Theorem 1.** Suppose, under the contrary hypothesis of nonzero shear, the Laurent coefficients of $P$ are algebraic functions of $q$ over $\mathbb C(q)$ in some smooth Boozer origin convention. Suppose the **reduced** affine curve $P=0$ on the punctured collar is smooth except for possible ordinary nodes (two transverse smooth branches). If a node involves branches of higher pole order, assume the logarithmic field direction is transverse to both branches there. Then the sheared collar is impossible.

The last transversality assumption can be omitted when $k=1$ and $P$ is square-free on the punctured collar. The hypotheses allow singular toric boundary, all central degeneracies, algebraic families with arbitrary real constants in their coefficients and any pressure profile satisfying the analytic hypotheses. Algebraicity is only about the angular coefficients in a suitable choice of origin. Translations of the origin preserve all the scalar line means and real-torus nonvanishing used below. If a smooth real branch of an algebraic coefficient is chosen, one may shrink on each side and use Puiseux germs at zero. Smoothness through zero makes these the same analytic germ on the two sides, by the convergent expansion and equality of all Taylor coefficients.

**Additional restriction.** On any open interval of nonzero shear with coefficient algebraicity, if $k=1$ and $P$ is square-free, **every irreducible factor has all its time roots inside or all outside** at sufficiently high rational directions in a smaller subinterval. This assertion needs **no** affine singularity hypothesis and applies to **transverse QH** too. The same holds for higher powers with the nodal hypothesis. Section 6 specifies a version with arbitrary analytic coefficients. The remaining use of nodes in Theorem 1 is to exclude intersections between opposite choices.

## 2. A rational monodromy difference

Choose a small open interval $I$ on one side of the selected leaf, avoiding the finite set of directions orthogonal to any nonzero difference in the support boxes. Work with constant factor supports and multiplicities, analytic branches in $q$, as justified in [twosides.md, §3](twosides.md). Winding vectors are fixed. At a sufficiently high primitive rational direction $m/n$ let $z=Z^n W^{-m}$ and choose $w$ as in twosides.md. Call the roots inside $|w|=1$ over a regular base point $|z|=1$ selected. The assertion that some but not all roots of one fixed irreducible factor are selected, called a **mixed selection** here, is constant on $I$ for these rationals by the winding count there. Every binomial factor has pure selection by its root moduli and absence of real-torus zeros.

Assume the selection on some fixed factor is mixed. At **every** such rational parameter there must be an exceptional value $z_*$ in $\mathbb C^*$ and a continued selection changed on this factor by the local monodromy at $z_*$. Otherwise the conjugates of all the local permutations would preserve this factor's selected subset, as would a loop around the unit circle by separation. These generate the monodromy as in [twosides.md, Lemma 2](twosides.md). This would contradict transitivity on the irreducible factor.

Both continued sums of residues before and after the local permutation are constant by the exact line mean. Subtract them. All unchanged points cancel, leaving the nonempty identity of germs
$$
                      \sum_{\nu}\epsilon_\nu R_{i_\nu}(P_\nu)=0,
                \qquad \epsilon_\nu=\pm1,                         \tag{1}
$$
where $R_i$ is (3) of [clusters.md](clusters.md) with $\alpha=1/q$. Indeed on a time fiber $d\log Z=m\,d\log w$, so all residues in (1) have the same scalar conversion. The points in this sum are **local inverse sheets at a bounded list of geometric points**, not a list growing with the denominator. They are exactly those roots which changed selection. At least one is on the designated factor. Binomials do not occur in this difference.

To specify the finite list, take the singular and intersection points and the logarithmic critical points of each individual component $Q_i$,
$$
              Q_i=0,\qquad (q Z\partial_Z+W\partial_W)Q_i=0.       \tag{2}
$$
All sets here are in $(\mathbb C^*)^2$. For the directions in question the second polynomial is not divisible by the irreducible first one, by comparison of the support and logarithmic weights. Thus the list is finite, uniformly bounded by the fixed degrees. On a smaller interval all distinct point functions $p_j(q)=(Z_j,W_j)$ are analytic, simple as **distinct positions**, allowing persistent multiplicities, and algebraic in the algebraic case. This follows by elimination and square-free parts over the field of coefficient germs, or ordinary finite algebraic root continuation off its exceptional parameters. If (2) has additional points that do not ramify on normalization, including them is harmless.

## 3. Stable logarithmic germs

In a local neighbourhood of $p_j(q)$ use the projection
$$
            \ell_j=\log(Z/Z_j(q))-q\log(W/W_j(q)).
$$
It is a local base parameter for the logarithmic projection, even if the map of the curve to this base ramifies. Indeed $z/z_*=e^{n\ell_j}$ whenever the center projects to $z_*$. Hence in any local monodromy difference all these $\ell_j$ are identified on the small base germ, and
$$
                    d\log W-q^{-1}d\log Z=-q^{-1}d\ell_j .
$$
The unramified inverse germs near a chosen small nonzero $\ell_j$ vary analytically with $q$ after shrinking $I$. Here is one way to see uniformity near any ordinary parameter of our finite list. In local analytic coordinates $\ell_j,\log(W/W_j)$ no component lies on $\ell_j=0$, by the absence of a factor invariant in the logarithmic direction. Use a small vertical disk isolating the roots at zero, and shrink the base and the parameter interval. Weierstrass preparation, or contour continuity of the roots, makes a finite local cover. Its possible branch or intersection points for parameters in this interval all project to zero by the finite list and separation of the geometric positions. For a fixed small nonzero base value there are therefore finitely many simple inverse points with locally fixed labeling, using the reduced factors. Monodromy around zero acts on these finite local sheets. In (1) one can continue the **difference alone** to this common base value, regardless of the locations of projected values of other distant points at high $n$. This avoids any uniform spacing requirement on the projected values.

Fix a real transcendental $q_*\in I$. Along a sequence of rational directions approaching it, one can pass to a subsequence so the contributing positions, inverse sheets and signs in (1) are fixed. Equation (1) then holds at $q_*$ as an identity of germs. The differentials above are all the same with $y=\exp(-\ell_j/q_*)$, so **Lemma 5 of [clusters.md](clusters.md)** applies. Its proof uses only the logarithmic differentials, not equality of absolute projection values. Consequently a nonconstant residue on the designated factor can be canceled only by translates of the **same inverse point germ** on translated components. If the critical positions $p_j$ contributing to the same projected value have been separated on the rational sequence, there are no such other germs at a single position: a coordinatewise translation taking an inverse germ to another at the same limiting position fixes that position and is the identity.

## 4. Separating all but finite torsion

The next step treats coincident projections, including families having a finite group of angular symmetries. For two distinct analytic point functions in the list choose logarithms on the interval and consider
$$
 \log Z_i-\log Z_j-q(\log W_i-\log W_j)
                        \equiv 2\pi i(u+v q),\qquad u,v\in\mathbb Q.      \tag{3}
$$
With algebraic coefficients this is possible only if $Z_i/Z_j,W_i/W_j$ are **constant roots of unity**. Indeed otherwise $\log(W_i/W_j)$ is algebraic by differentiating (3), impossible for a nonconstant algebraic function, as continuation about a zero or pole on its compact curve adds a nonzero multiple of $2\pi i$ on each circuit. The remaining constants are fixed by (3). This argument uses finite algebraic extensions for the roots and the point coordinates, which remain algebraic over $\mathbb C(q)$.

Let $N$ be a common multiple of all torsion orders just found, taking $N=1$ if the list is empty of such pairs. For each congruence class of pairs $(n,m)$ modulo $N$ with $\gcd(n,m,N)=1$, we can approach the chosen $q_*$ by high primitive rational directions for which

* the **kernel** on $G_N=\mu_N^2$ of the character $(c,d)\mapsto c^n d^{-m}$ is that of the specified class,
* all projected coincidences among the listed positions are from constant translations in this kernel.

Here $\mu_N$ denotes the $N$-th roots of unity. For details use the construction of [twosides.md, §5](twosides.md) for the pairs **not** satisfying (3), in arbitrarily small intervals around $q_*$. Take the auxiliary integers $r,s$ in the prescribed classes modulo $N$ and take the subsequence of $h$ to consist of multiples of $N$. In the counting step use coordinate ratios raised to the $N$-th power, avoiding orders up to $K$ after that power, which is possible exactly as there. There are still $K$ available choices per coordinate. Distinctness for non-torsion pairs follows on the unreduced sequence. Reducing to primitive $m,n$ divides by a number coprime to $N$, leaving the kernel unchanged and preserving all these noncoincidences. This gives the stated sequences for every kernel.

For any chosen kernel $H\subset G_N$, apply §3 on such a sequence. Choose a changed germ on the designated component $Q_0$ and use its limiting position to identify it. In the independence lemma the only possible other members of its group are now translations by $g\in H$ such that $g Q_0$ is also a component. Indeed the translation must take its limiting point to the other one, and this determines $g$; if a pair of positions coincided in projection on the sequence, their ratio was a fixed element of $H$. Shrink $I$ and choose $q_*$ away from isolated specializations so that all component coincidences under the finitely many translations of $G_N$ hold throughout $I$ or nowhere. This is just comparison of coefficients after translation and choice of units. In particular the translated components at $q_*$ are the same list as on the rational sequence.

Conversely **every** such translation contributes to the group, with the **same sign**. At rational directions of the sequence it acts within every projection fiber and multiplies the time variable $w$ by a root of unity. It preserves inside selection and intertwines continuation along any path. It therefore preserves both the initial and the final selected subsets in the monodromy difference, wherever it maps one component to another. It carries the entire changed inverse germ to its translate, including all sheets when it stabilizes a component. Distinct translations give distinct points since the torus action on itself is free. This observation handles possible permutation of components without requiring a symmetry of the whole polynomial.

We conclude from Lemma 5 of clusters.md that **on $Q_0$ at $q_*$**, for each allowed kernel,
$$
       \sum_{g\in H} R_g=\text{constant},\qquad
       R_g(p)=
         \begin{cases}
           R_{g Q_0}(g p)&\text{if }g Q_0\text{ is a component},\\
           0&\text{otherwise}.
         \end{cases}                                               \tag{4}
$$
This is a rational function identity on $Q_0$, so the different choices of a changed inverse germ for different sequences do not matter.

A small qualification about torsion is important. The primitive characters modulo $N$ give the maximal cyclic kernels in $G_N$; (4) for these kernels **alone** need not give the term at the identity. One can obtain the needed extra identities by using orthogonality of the logarithmic residue sum on the **whole translated orbit** as follows. For each $g_0\in G_N$ with $g_0 Q_0$ a component, designate that component instead. Its selection is mixed as well, since translation by roots of unity preserves its winding vector and support. The argument leading to (4) for it, translated back by $g_0$, says that the sum on the coset $g_0 H$ is constant. A coset containing no component has sum zero. Thus every coset sum is constant for every allowed $H$.

Pass to the vector space of rational functions modulo constants. The finite Fourier transform of $g\mapsto[R_g]$ vanishes on all characters trivial on one of these kernels. This covers **all** characters: every pair of residues $(a,b)\bmod N$ is a multiple of a primitive pair modulo $N$. To see this prime power by prime power remove the highest common power of the prime, complete the quotient to a primitive pair modulo that prime power, and combine the pairs and multipliers by the Chinese remainder theorem. The zero character also factors. Fourier inversion now gives $[R_1]=0$. In particular the designated factor's residue is constant.

## 5. The contradiction and opposite intersections

For $k=1$ and a simple factor, a constant residue is impossible on a non-binomial component by [clusters.md, §5](clusters.md). There is no need for any smoothness assumption in this case. For higher order under the nodal hypothesis, the normalization of a non-binomial component has a zero of the logarithmic differential away from the punctures, by the degree argument in that same section. A smooth tangency off the nodes suffices to make the residue nonconstant, of any ramification order. If a simple-pole component passes through a node, its residue cannot be constant since $\mathcal D P$ vanishes there. Higher pole orders in Theorem 1 exclude tangency at nodes by hypothesis. This proves the pure-selection assertion in all stated cases.

Next suppose opposite selections meet at an ordinary node. For nonzero finite $z$ the **sum over the entire selected component** of the residue germs is meromorphic as a function of $z$, by symmetric functions or local finite pushforward. Ramification away from intersections between opposite selections does not produce singularities in the sum: use a small circle around the full local cluster of poles. At a node of opposite signs, with both branches transverse to projection, the argument of twosides.md, §2 gives a nonzero pole for the selected contribution. If the reciprocal poles are simple, even tangency of the projection at a node of opposite signs causes a nonzero simple pole of the selected pushforward, by the residue of the logarithmic two-form on the selected branch as in [trace.md, §4](trace.md). Poles of the pushforward at different nodes can cancel only when their projected locations agree.

For simple poles the [alignment lemma of trace.md, §5](trace.md) immediately excludes this cancellation throughout the analytic interval: its weights here are the nonzero node residues with signs, and an alignment with **integer** $u,v$ in (3) would imply identical positions. For completeness the following argument handles higher pole orders too. Take the largest order occurring generically among such nodes on the interval. Express each principal part using the local base coordinate $\ell=\log(Z/Z_j)-q\log(W/W_j)$ as in §3 and residues (3) of clusters.md. At a given projected value the sum of the coefficients at that order is zero by (1) of twosides.md. In fact $z/z_*=e^{n\ell}$ and $d\log Z=m\,d\log w$ on a time fiber, so the factors converting leading coefficients to the common coordinate and original residues depend only on $m,n$ and the order. Each local leading coefficient is analytic in $q$ after shrinking, by simple branch inversion and differentiation of the rational integrand. Apply that same alignment lemma with these weights. Again there is no integer alignment between distinct positions. This contradicts the nonzero leading coefficient, proving disjointness.

Hence the winding and opposite-disjointness conclusions of [twosides.md, §2](twosides.md) apply on sufficiently small intervals on either side, at arbitrarily close rational directions. Its §§3–4 now give exactly the same contradiction using the resultant. This proves Theorem 1.

## 6. What needs to be algebraic

The argument uses coefficient algebraicity only to turn every rational alignment (3) of the point list into a translation by constant roots of unity. Thus **Theorem 1 remains valid with analytic coefficients** if this implication is assumed on sufficiently small intervals on each side, including the case of no rational alignments. Analytic algebraic root continuation on those intervals in the remaining arguments uses the field of meromorphic germs in the parameter, not algebraicity over $\mathbb C(q)$.

Another useful case for the pure-selection step alone: suppose $P$ is square-free, $k=1$, and no distinct non-binomial components at a generic real parameter are translates under any constant multiplication in $(\mathbb C^*)^2$. In using §3 without separation, a possible stabilizer of a component can still be finite. Include all its orders in $N$. The logarithmic germs at different positions might now be related by translations in this stabilizer, but such a relation at a generic parameter is a torsion relation. A persistent torsion ratio of positions is detected on rational sequences precisely by the kernel in §4. Choosing $q_*$ away from accidental torsion ratios at isolated parameters and using the coset argument for the stabilizer gives the same contradiction. This does not remove the separate issue of aligned opposite intersections in §5.

The remaining scalar cases include deliberately moving alignments, higher singularity collisions and unrestricted infinite spectra. This argument supplies neither a general scalar exclusion nor a toroidal equilibrium from a scalar solution.
