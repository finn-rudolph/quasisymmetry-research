Last updated 2026-11-27 12:25 by X48

# Regular augmented rank on the I105 rank divisor

In the notation of theorem.md and k0.md, let $C'=[J'\mid S'_1]$ be the eleven-row system after 23 unit steps. Set $\alpha=(n^*_{e_{3,2}},n^*_{e_{3,3}},n^*_{e_{4,4}},R)$. For every triple of rows $I$ set $d_I=\det(J'_I)/R$. The signed maximal-minor vector of $C'_I$ equals $d_I\alpha$. These are exact identities over the Laurent base with $p$-integral coefficients. Let $q$ be the reduced quadratic column evaluated along the full exact tangent $(n^*,R)$.

For four rows $I$ put $B_I=\sum_{i\in I}(-1)^{\operatorname{pos}(i,I)}d_{I\setminus i}q_i$. Every four-minor of $[C'\mid q]$ using the quadratic column equals a signed product of $B_I$ by some $\alpha_j$. Away from $K_0$, at least one $\alpha_j$ is a unit and $C'$ has rank three. Therefore vanishing of all $B_I$ is equivalent to full second-order compatibility. This uses one projection for all tangent charts. If a subset of the $B_I$ excludes every residue, the other minors are redundant for that exclusion. The first-order identity on the ambient graph allows the base to drift transversally to $R=0$ and $D=0$ in the Hensel proof.

## On D a unit

Eliminate $c=e_{6,4}$ by $R_c=-8D$. Clear the resulting denominators, which are units under $hsD$. The three active components of $\alpha$ have a common 70-term factor $G$. The descended quotient guards are $hsD$ and $G$, expressing the original guards via $u=h^2$, $S=s/h$, $A=e_{3,1}/h$, $B=e_{5,1}/h$. Each of the selected projected coefficients is exactly divisible modulo 65521 by $G^2$ after substitution and clearing. Dividing by $G^2$ preserves zeros on the open. The common-sign descent is checked monomial by monomial, and $u$ remains explicitly guarded.

Using the three triples $(8,24,27),(8,26,27),(8,24,26)$ gives 19 coefficients of degrees 16–29. Their ideal is a unit at 65521 with g16 in 0.1 s and 0.17 GB, with a separate Singular unit on $h=3$. The prior calculation in k0.md shows that $G=0$ cuts out $K_0$ on this chart. Thus this excludes the whole regular augmented-rank part with $D$ a unit. See i105_R2D_g16.txt and i105_R2D_singular.txt.

## On D = 0

Here $D=3s(16h^2+1)+32h^3(h^2+1)=0$ is X49's base curve $C_V$ on the common sheet. On $hs$ units the factors $h^2+1$ and $16h^2+1$ are units. Substitute the rational expression for $s$ and then solve each of the two affine factors of $R$ for $a=e_{3,1}$. Descend by $u=h^2$, $B=e_{5,1}/h$, $C=e_{6,4}/h$ as before. For each branch all three active tangent components have a common factor $G_i$, so every regular point has $G_i$ a unit. Divide the projected coefficients by $G_i^2$ after substitution.

The first branch gives a unit with g1 weights in both exact msolve and Singular. On the second branch the augmented projection with 12 selected triples has a non-unit exact basis of 10 polynomials, independent of $B$. Its section at $B=0$ has length six. Singular verifies that the sixth powers of all three normalized tangent coordinates vanish in this algebra. Since the ideal is extended from the length-six algebra by free $B$, these powers vanish over the entire support. Thus every projected point on the second branch lies in $K_0$, including any locus with $G_i$ a unit but with all three remaining tangent quotients zero. Taken together, these computations exclude the regular augmented-rank part over $C_V$ with CLAIM grade. See i105_R2D0_0.txt, i105_R2D0_0_singular.txt, i105_R2D0_1_t12.txt and i105_R2D0_1_analysis.txt.

## Simplifying the K0 pencil

Write the reduced quadratic column as $q_i(x)=Q_i(x;\alpha(x))$, where the full tangent includes the 23 eliminated coordinates and where $Q_i$ is homogeneous of degree two in the tangent. At a point of $K_0$, the full tangent is zero, by back-substitution through the unit steps. For base derivatives $\partial_j,\partial_k$, the kernel includes $\partial_j\alpha$ and $\partial_k\alpha$, by differentiating the exact first-order syzygy. The quadratic pencil along these directions has coefficients $\frac12\partial_j^2q_i$, $\partial_j\partial_kq_i$, $\frac12\partial_k^2q_i$ evaluated on $K_0$. Terms involving derivatives of the coefficient tensors disappear there because the exact tangent vanishes at the residue. This permits computing the coefficients from the existing polynomial cache by differentiation.

On $D\ne0$, take $j=b=e_{5,1}$ and $k=c=e_{6,4}$. The first kernel vector is purely relative, since $R_b=0$, and is nonzero because the affine coefficient of $G$ in $b$ is a unit. The other has g component $R_c=-8D$ a unit. The derivative $(\partial_c J')(\partial_b n^*)$ gives the common linear row column modulo the two pivot columns, as in k0.md. On $D=0$ use the split graph and pick transverse derivatives of the tangent that span the kernel, with explicit checks at exceptional values. Alternatively use the original divided minors and an augmented pivot where the transverse derivatives lose rank.
