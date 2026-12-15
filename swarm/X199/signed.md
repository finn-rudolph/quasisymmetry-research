# Signed endpoint shortcuts

In X153 G the first table over k=∞ and exclusion of X≫p show x=X/p
has zero residue, g=G/k² tends to −1/4 and w=Dp/p² tends to 0, −1 or −2.
This is the table with the transported N multipliers in X158 §2.
Here are two simplifications after that calculation.

## Force the norm using only the same end

Write E=k d/dk and A=4EG+2k². At x=0 equation (1) cleared of its
denominator becomes w A = 8 EG − 4 E²G = 2A − EA.
If A≠0 this makes w algebraic over ℂ(k). Thus B=A/k²=4Eg+8g+2
satisfies E B=−w B. But B tends to zero, so E log B must have strictly
negative limit at infinity. This contradicts the list for w.
Consequently G=H−k²/4. In particular there is no need to exclude
finite nonzero k poles of G, nor to use Proposition P for that step.

ParticularAlgReverse uses the reverse Euler derivation D=−E and
the negative of w above. It only requires limiting comparisons at
k=∞ stable under D. The proof is by differentiating a polynomial
relation for 1/B over ℂ(1/k), as in ParticularAlgBounded.

## The three slope cases by a small polynomial certificate

On the x=0 boundary of Gboundary.txt write y=k²/(4G), and put
a=EG/(2G), b=−jβ/p, s=−j D_s β/p² in the residue field. Here D_s
is arclength differentiation, j²=−1 and T/p tends to −j. We have
a=−y, Ey=2y(y+1). Set q=b−2 and t=Eq−2q(y+1). The boundary
field and M equation give

    Et = 2(q(y²−q²)+2t(q+y+1)),
    m = q(q−y)(q+y)(y−q−6) − t² + t(2q²−qy+5q−y²−y−6) = 0.

The second expression is the boundary residual divided by four.
There is an identity ∑ hᵢ Eⁱ m = 2906528439402706421726373862656 t y
for i from 0 through 5, with 101 monomials in all six multipliers.
Reproduce them from the repository root with

    swarm/sw run X199 swarm/X199/slopes.py

Since y ≠ 0, t vanishes, and so does Et. Hence q is 0, y or −y.
This avoids the Puiseux recurrence, order-ten basis, and uniqueness
argument at k=0. Only the equations on the boundary are needed.
