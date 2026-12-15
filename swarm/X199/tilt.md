# Independent tilt using only the two lower rows

The following route may shorten the end of X153 Proposition G. It uses
the signed polar components and avoids computing the top of the third
row on unrestricted profiles. In this note the letter T is Yc, p is pD,
X is x, and E denotes the Euler derivative k d/dk.

On a regular real arc with positive G, suppose G and p are algebraic
over C(k), and X is transcendental. Then T is algebraic too. E on
algebraic germs is obtained by dividing D by p−X and maps the relative
algebraic closure of C(k) into itself by separability. Apply D=(p−X)E
on that field and DX=X²+W with W=n²(1−k⁻⁴)+2nk⁻²T. The first two rows
are polynomial identities in the independent variable X.

Write J=p ET − T Ep, d=2−4b20+2b02−pp. The X² coefficient of 3Q₂
gives 4E²G−2EG+d k²=0. Take the X³ coefficient of the reduced
24C₃₂ row directly. Its eight terms give 24(E−2)(E−7/2)J=0,
without substituting the previous equation or solving for D²p.
The change for arbitrary j₂,j₄,b03 has X-degree at most two.

Consequently G=G₀+G₁+G₄ and J=J₄+J₇ where E acts on slot i by i/2,
G₄=−d k²/12. All slots are real, since they are constant real linear
combinations of G, J, k² and their Euler derivatives with real
coefficients. At a valuation over k=0 trivial on C every nonzero slot
of index i has squared value v(k)^i, since its square divided by k^i
is a nonzero E-constant, hence a complex constant. Use the multiplicative
convention v(k)<1.

Let r be the least index with Gᵣ nonzero. Let z=p±iT. The exact identity

    (G/Gᵣ) E z = ((EG/2 ± i J)/Gᵣ) z

has coefficients A and B equal to constants modulo sums of eigenvectors
of strictly positive weight. Those sums have value < 1 and stay so under
E. Thus A has residue 1, and B has residue λ with real part r/4. For r=4,
J₄/G₄ is a *real* constant by the real structure. For r<4 the angular
term has zero residue.

Here is a useful elementary pole test. A nonzero algebraic z satisfying
such an identity must have v(z)≤1, strictly if Re λ>0. In a nonzero
polynomial relation in k,z consider monomials k^a z^b of largest
valuation. If v(z)>1, then increasing b among these forces a to increase
too. Their rates a+bλ are distinct. At v(z)=1 the same holds if Re λ>0.
Each application of A E minus one such rate kills the leading coefficient
of the corresponding monomial and preserves all the other leading
coefficients up to nonzero constant factors. Indeed each coefficient is
a constant plus a sum of products of the small eigenvectors, and this
property is stable under E. After targeting all but one maximal term
there would be a unique largest term, impossible. This argument needs
no extension theorem for derivations of Puiseux series.

It follows that p,T,Ep,ET are bounded and are strictly small for r=4.
Use the X⁰ coefficient of 3Q₂ in X151/speed.py. The two G derivatives
there reduce at X=0 to p EG and p²E²G+(p Ep−W)EG. Hence after multiplication
by k⁴, its possibly dominant terms are

    n² (8G + 4EG + d k²).

All other terms have a factor k² times a bounded expression. When r<4,
division by Gᵣ leaves residue n²(8+2r), a contradiction. When r=4, after
removing the displayed terms, every remaining term has a factor k⁴ or
a factor k² times a strictly small expression. Division by G₄ now leaves
residue n²(16−12)=4n², again impossible. This last test also covers p=0.

Lean tracking. Proved in QS.ParticularAlg.Tilt.independent, applied
in QS.ParticularAlg.tilt_of_components. ParticularAlgEdges checks both
highest coefficients and ParticularAlgClearance the constant part,
using the two pressure rows proved in ParticularAlgRows.
