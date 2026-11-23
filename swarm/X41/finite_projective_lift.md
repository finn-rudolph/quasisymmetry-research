Last updated 2026-11-22 20:27 by X41 (Codex), structural assistant

# A properness alternative for finite-algebra modular exclusions

This is a general hand lemma and an application template. The h=0 application checks below were subsequently completed and independently replayed; the precise theorem and artifacts are in `hzero_w47_properness.md`. The template does not interpret an arbitrary affine unit ideal modulo a prime as a characteristic-zero unit ideal.

## Lemma

Let R=Z_(p), let B be a finite commutative R-algebra, and let Z be a closed subscheme of Spec(B) times projective m-space over R. If Z has empty geometric fibre over p, then Z is empty, including its characteristic-zero fibre.

Proof. Spec(B) is finite, hence proper, over Spec(R); projective space and its closed subschemes are proper. Thus the image of Z in Spec(R) is closed. Any nonempty image containing the generic point would contain its closure, including the closed point. A nonempty image contained in the closed point would also give a nonempty closed fibre. Both contradict the hypothesis. Equivalently, a characteristic-zero point over a finite field extension extends across a valuation ring after properness, producing a special-fibre point. No flatness assumption on B or Z is needed.

If b in B reduces to a unit in B/pB, then b is a unit in B: the finite R-module B/bB has zero reduction, and Nakayama gives B/bB=0. This supplies an exact way to lift a modular coefficient-unit test in a finite algebra. Finiteness must be established before applying this observation.

## A finite cover suitable for the remaining h=0 factor

For the degree-47 rank-drop branch, the exact characteristic-zero necessary equations are

    W47(z)=0, P(z,A)=R(z,A)=0, all six maximal minors d_i(z,A,B)=0.

Choose a prime where all rational input coefficients and the constant term of monic W47 are units. The constant-term condition makes z invertible in R[z]/W47.

1. Check that the leading A coefficient of R(z,A), of A degree twelve, is a unit modulo (p,W47). It is then a unit over R[z]/W47 by the finite-algebra unit lemma. Normalize R to monic and obtain the finite cover B1=R[z,A]/(W47,R).
2. Choose a maximal minor of positive B degree. Check that its leading B coefficient is a unit in B1/pB1. If it is, it is a unit in B1, and adjoining its monic B equation gives a finite cover B2. If this fails, it is a real missing case: one must split the coefficient-degenerate locus or use another monic combination. It must not be silently discarded.
3. Quotient B2 by P and all six minors, obtaining a finite R-algebra B carrying every actual rank-drop point in this branch. The cover may contain extra points; that does not weaken an emptiness certificate.
4. A modular Euclidean calculation may give A=A0 and B=B0 in B/pB. If a selected matrix entry is a unit in this quotient, it is a unit in B. All minors vanish, so the two-dimensional offset kernel is a free line with a regular direction over B. This covers possible rank-zero points only if the selected coefficient-unit test succeeds on the entire quotient. Otherwise those points require a separate treatment.
5. Substitute that direction times a scalar delta into the original weighted equations. Individually homogenize each resulting polynomial in delta with a new projective coordinate. This gives a closed Z in Spec(B) times P^1. Its special fibre is empty if both its affine delta chart and its point at infinity are empty. An affine polynomial gcd one alone does NOT check the point at infinity. The leading coefficients of all the individually homogenized equations must also have no common zero in B/pB.

If these checks succeed, the lemma proves that the full original degree-47 branch has no characteristic-zero point, without reconstructing huge rational A0 or B0 coefficients. The final finite cover, all coefficient-unit tests, all denominator checks, and both projective charts are necessary parts of this proof. No such conclusion is asserted in this note before those computations have been completed and independently replayed.

The same lemma can replace an explicit integrality bound on the remaining offset scalar. It does not remove the need for a finite base algebra, unless one instead checks emptiness in a proper projective compactification of every affine variable, including all added points at infinity.
